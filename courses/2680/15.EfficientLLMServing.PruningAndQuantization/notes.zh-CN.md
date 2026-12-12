# Harvard CS2680 第 15 课 · LLM Serving 中的模型量化

2026 年 11 月 30 日 · Juncheng Yang · 官网课名 Efficient LLM serving: quantization。目录 15 沿用本地稳定编号。所有讲义链接均按 PDF 实际页序计数。原件第 23 页起，部分页脚编号大于实际页序。[主讲义](13_llm_serving_quantization.pdf) · [本课来源](SOURCES.md) · [官网阅读](../site/readings/nov-30.html)

## 1. 同一张 GPU 上，为什么模型装得下，服务还是可能跑不起来

设想要在一张 48 GB GPU 上试跑一个 70B 模型。先算权重。每个参数 16 bit 时，70B 个参数约占 140 GB。换成 4 bit 时，纯权重约占 35 GB。如果每 128 个权重再存一个 FP16 scale，平均位数是 $4+16/128=4.125$ bit/weight，70B 的估算升到约 36.1 GB。实际还要为 KV cache、算子工作区、部分高精度张量、对齐和运行时留空间。这个算例回答的是权重占多少，能撑多少上下文要另算。[讲义第 6、18、60 页](13_llm_serving_quantization.pdf#page=6)

下一步问权重少了，解码为什么可能变快。小批量生成一个 token 时，GPU 往往要从 HBM 搬运大量权重。讲义用 4.8 TB/s 和 140 GB 估算 BF16 只有约 34 tokens/s 的带宽上限，8-bit 的 70 GB 对应约 69，4-bit 的 35 GB 对应约 137。这是按十进制单位、batch 1、只算权重流量的上限。实际延迟还受 KV 读取、访存效率、反量化和 kernel 调度影响。长 prompt 的 prefill 或较大 batch 会重用同一批权重，瓶颈可能转向矩阵乘法。讲义第 8 页对照 H200 和 B200，硬件支持的低精度格式不同，峰值算力也只描述特定数据类型的矩阵计算。[讲义第 7–8 页](13_llm_serving_quantization.pdf#page=7)

![三种权重位宽对应的单请求解码带宽上限](figures/lecture-p007-decode-bandwidth-ceiling.png)

三条横柱对应同一 70B 模型、同一 HBM 带宽和 batch 1。柱长读作 tokens/s 的估算上限，适合看位宽和权重流量怎样改变上限。[讲义第 7 页](13_llm_serving_quantization.pdf#page=7)

## 2. 四位能存什么，scale 又解决什么

### 2.1 INT 和 FP 把有限的码放到哪里

整数格式的码彼此等距。对称 INT4 的一种常见选法用 $[-7,7]$ 表示实数，$\Delta=\max |w|/7$。把 $w/\Delta$ 舍入并裁剪到码域，读取时用 $\hat w=\Delta q$ 还原。若权重的范围偏向一侧，可以选无符号码 $[0,15]$，令 $\Delta=(w_{\max}-w_{\min})/15$，再用 zero-point $z$ 平移整数码，得到 $\hat w=\Delta(q-z)$。此时写入 $q=\operatorname{clip}(\operatorname{round}(w/\Delta)+z,0,15)$。同一组的舍入误差取决于步长，发生裁剪时还会引入越界误差。举例来说，absmax 从 0.4 被一个值拉到 2.4 后，INT4 步长从约 0.057 变成约 0.343。原来能保住的 0.10，现在会舍入到 0。[讲义第 10、17、27 页](13_llm_serving_quantization.pdf#page=10)

浮点把码分给符号、指数和尾数。对于正规数，E4M3 的示例 `0 1001 010` 用指数偏置 7，指数是 $9-7=2$，尾数是 $1.010_2=1.25$，所以值为 5。指数多能覆盖更大的范围，尾数多能在同一区间分出更多格。FP16 和 BF16 都是 16 bit，前者用 5 位指数、10 位尾数，后者用 8 位指数、7 位尾数。FP8 E4M3 和 E5M2 也有这一取舍。讲义列出 E4M3 常用于权重或激活，E5M2 可承受反向梯度所需的更大范围。该分配是常见实践，具体实现仍要看训练和硬件路径。[讲义第 11–12 页](13_llm_serving_quantization.pdf#page=11) · [《FP8 Formats for Deep Learning》，第 2–4 页](readings/FP8_Formats_for_Deep_Learning.pdf#page=2)

HiF8 把分配进一步推到每个数值。以讲义的 `0 | 10 | 100 | 10` 为例，符号位为正，前缀 `10` 告诉解码器接下来有三位指数。指数 `100` 还原为 $-4$，尾数 `10` 还原为 1.5，结果 $1.5\times2^{-4}=0.09375$。前缀定好指数长度，剩余位数自然留给尾数，因此大小不同的数可在同样 8 位里采用不同的范围与精度。[讲义第 13–14 页](13_llm_serving_quantization.pdf#page=13) · [HiFloat8，第 2–4 页](readings/Ascend_HiFloat8_Format_for_Deep_Learning.pdf#page=2)

![用前缀读出 HiF8 的指数和尾数边界](figures/lecture-p014-hif8-decoding.png)

先读橙色 Dot，确定深色、灰色方块各有几位，再分别解码。最左的红色符号位控制整个数的正负，指数还有自己的符号位。[讲义第 14 页](13_llm_serving_quantization.pdf#page=14)

### 2.2 一个离群值应当影响多大范围

第 15 页的小例子里，八个值包含 $-24$。整张量共享 scale 时，FP4 最大码值 6，把 scale 拉到 4。小值 0.3 归一化为 0.075，会量成 0。把前四个数分成一块、用示例中的 scale 0.125 后，0.3 归一化为 2.4，映射到 FP4 的 2，还原为 0.25。另一块仍有 $-24$，其中的 0.5 依然量成 0。把 scale 分小块会缩小离群值的影响范围，代价是多存 scale、更多读取和可能增加计算 scale 的开销。[讲义第 15–17 页](13_llm_serving_quantization.pdf#page=15)

![同一组 FP4 处理整张量与按块缩放的结果](figures/lecture-p015-fp4-block-scales.png)

从第一列的 0.3 顺着往下看，再到含 $-24$ 的后一块确认哪一个小值仍归零。这个例子从 5 个归零降到 1 个。[讲义第 15 页](13_llm_serving_quantization.pdf#page=15)

MXFP4 的每 32 个 FP4 元素共享一个 8-bit E8M0 scale，按元素摊是 $4+8/32=4.25$ bit。NVFP4 每 16 个 FP4 元素配一个 8-bit E4M3 scale，块内摊为 4.5 bit，实际实现还可使用张量级 scale。E8M0 只能提供二次幂的尺度，E4M3 在范围内更细。模型格式报告的“4 bit”、文件大小和 GPU 实际驻留字节分别核算。[讲义第 16、18、60 页](13_llm_serving_quantization.pdf#page=16) · [Microscaling Data Formats，第 2–3 页](readings/Microscaling_Data_Formats_for_Deep_Learning.pdf#page=2) · [NVFP4 预训练论文，第 1–3 页](readings/Pretraining_Large_Language_Models_with_NVFP4.pdf#page=1)

![MXFP 与 NVFP4 块内共享 scale 的方式](figures/lecture-p016-shared-scale-overhead.png)

蓝框中一段对应一个 block。比较 32 个值配一个 scale 与 16 个值配一个 scale，便能解释表中 4.25 和 4.5 的差值。[讲义第 16 页](13_llm_serving_quantization.pdf#page=16)

## 3. 量化权重、激活和 KV cache，能分别省什么

一次解码中，权重 $W$ 固定。输入激活 $X$ 来自这批新 token，低比特激活通常在运行时量化。注意力的 K、V 会在每步追加到缓存，随后被将来的 token 读取。同一层可能采用低比特权重、高精度累加和另外一种 KV 格式。读 W4A16 时，先问权重的 kernel 如何加载、解包、做乘法。读 W4A8KV4 时，还要问这个实现在哪些张量上使用 8 位激活和 4 位 KV，有多少算子仍以 BF16 或 FP32 执行。[讲义第 18、23–24、40 页](13_llm_serving_quantization.pdf#page=18)

![一次解码经过权重、运行时激活和 KV cache](figures/lecture-p023-quantization-targets.png)

沿左侧的当前输入 $x$ 走到 QKV 投影和 attention。投影产出的 K、V 与缓存交互，旧 K、V 的读取量随上下文变长。灰色附近的注释示意一些高精度路径，例如归一化和累加。[讲义实际第 23 页](13_llm_serving_quantization.pdf#page=23)

| 起点 | 优先看什么 | 要核对的实际代价 |
|---|---|---|
| 模型装不下或小 batch 解码慢 | 权重占多少、解码每步搬多少，先比较 W4A16 或 W8A16 | 权重解包是否与矩阵乘法融合，实际文件和显存占用 |
| 大批 prefill 算得慢 | W8A8 或相应的低精度浮点路径 | 激活 scale 的计算、低精度输入是否真正进了目标 kernel |
| 同一模型只能支撑很短的上下文或很少的并发 | KV bytes/token、缓存实际驻留，先比较 BF16/FP8 KV | 真实上下文分布、高精度残留窗口、长上下文任务退化 |
| 训练显存或训练迭代吃紧 | 权重、梯度、优化器状态和暂存激活分别算 | 量化用于存储、参与反向，还是低比特 GEMM 真的覆盖训练步骤 |

以 W8A8 的简单整数核为例，$W\approx s_w W_q$、$X\approx s_x X_q$，先算整数积并用 INT32 累加，最后乘回 $s_ws_x$。真实实现可能按行、按 token 或按组存 scale，反量化与输出重缩放也随之改变。QServe 进一步把 4-bit 权重按渐进量化方案组织给 W4A8 GEMM，并通过 SmoothAttention 控制 4-bit KV 的误差。论文在 Llama-3-8B 上相对 TensorRT-LLM 报告 A100 约 1.2 倍、L40S 约 1.4 倍服务吞吐。对 Qwen1.5-72B 是约 2.4 倍和 3.5 倍，对应各自的 GPU、模型及论文测法。这是整套实现的对照，个位宽本身无法给出这些增益。[讲义第 40、60 页](13_llm_serving_quantization.pdf#page=40) · [QServe，摘要与第 7–11 页](readings/QServe_W4A8KV4_Quantization_and_System_Co-design_for_Efficient_LLM_Serving.pdf#page=7)

### 3.1 先用便宜指标定位，再用任务决定能不能发

量化后先看存储还原偏了多少，比如 $\|W-\hat W\|_F$。再拿同一批输入看 $\|WX-\hat WX\|_F$，定位误差集中在哪一层。输入分布固定时，再用困惑度比较每个真实下一 token 的平均负对数概率，或用 $D_{KL}(p_{\text{ref}}\|p_{\text{quant}})$ 比较整条输出分布。困惑度与 tokenizer、测试语料和上下文窗口有关，最好对同一模型、同一语料报告相对基线的差异。KL 需要相同词表和相同前缀，适合查哪类输入使量化分布移开。[讲义第 20–21 页](13_llm_serving_quantization.pdf#page=20)

部署决策看同一 harness、工具预算和采样设置下的任务通过率。以有长表格和工具调用的学习助手为例，短问答大体不变时，仍要测长文证据定位、严格参数格式和多步流程的最终结果。否则在大量普通 token 上算出来的平均值，可能盖住某个工具参数或少数关键步骤的错误。这个例子是验证设计，指定阅读也单独考察了整体准确率相近时的推理失败模式。[《Silent Failures in Quantized LLM Reasoning》，摘要与第 2–5 页](readings/Silent_Failures_in_Quantized_LLM_Reasoning_A_Taxonomy-Based_Analysis_of_Hollow_Convergence_and_Failure_Mode_Shifts.pdf#page=2)

## 4. 训练完的权重，怎样舍入更划算

训练后量化（PTQ）先看手头有什么数据。只有权重时，挑网格、比例和舍入规则，让权重尽可能接近。能拿到少量校准数据时，允许不同输入通道的误差代价不一样。如果进一步学习比例、裁剪阈值或旋转，可用一层或一整个 block 的输出误差做优化，要多跑前向和梯度计算。讲义用秒到分钟、分钟、小时表示相对成本，具体耗时还随模型规模、校准 token 数和设备变化。[讲义第 25–26、33、47 页](13_llm_serving_quantization.pdf#page=25)

![只读权重、用输入校准、用梯度优化的三种 PTQ 流程](figures/lecture-p025-ptq-families.png)

三栏都输出量化结果。从左到右看加入的输入 $X$、输出重建和梯度优化，以及它们分别给哪一步提供额外信息。[讲义实际第 25 页](13_llm_serving_quantization.pdf#page=25)

**NF4 改变网格。** 4 bit 仍是 16 个索引。指数与尾数格式在硬件上各有定义，NF4 则有一张按正态分布分位数设计、包含精确零点的查找表。讲义示例中，一块的 absmax 为 0.60。权重 0.31 先除以 0.60 得 0.517，查表后选 0.5626，写入索引 13，读取时还原为约 0.338。每字节打包两个索引。QLoRA 还会再量化 scale。论文的 64 值块本来每权重摊 $32/64=0.5$ 位 scale，再量化后约 $8/64+32/(64\cdot256)=0.127$ 位。若实际权重分布偏离码表设计假设，要用输出或任务指标确认。[讲义第 28–29 页](13_llm_serving_quantization.pdf#page=28) · [QLoRA，第 4–5 页](readings/QLoRA_Efficient_Finetuning_of_Quantized_LLMs.pdf#page=4)

![NF4 从小数到索引再还原的五步](figures/lecture-p029-nf4-codebook.png)

跟第一行的 0.31 走过归一化、查码表、保存索引和还原。下方另算 scale 的占用，因此文件大小不能只拿 4 bit 乘权重数量。[讲义实际第 29 页](13_llm_serving_quantization.pdf#page=29)

**HQQ 和 HIGGS 先改变误差的处理方式。** HQQ 的讲义版本先用组的 min-max 定 scale，再拟合 zero-point。它降低少数大重建误差对整体拟合的牵引，并用半二次分裂求解。HQQ+ 再为极低位宽加入低秩补偿，成本从纯权重压缩扩展到校准或训练。HIGGS 在分组内先做随机符号与 Hadamard 旋转，让集中在少量元素上的尖峰更分散，再用适合近似正态输入的标量或向量码本量化。权重可以离线旋转，推理时还要按实现对输入做对应变换。HIGGS 的权重误差和整网困惑度关系依赖论文给的误差区间，位宽继续压到极低时要重做验证。[讲义第 30–32 页](13_llm_serving_quantization.pdf#page=30) · [HQQ 作者说明](readings/Half-Quadratic_Quantization_of_Large_Machine_Learning_Models.html) · [HQQ+ 作者说明](readings/Towards_1-bit_Machine_Learning_Models.html) · [HIGGS，第 4–7 页](readings/Pushing_the_Limits_of_Large_Language_Model_Quantization_via_the_Linearity_Theorem.pdf#page=4)

**每个权重只能选 4 个值，和 8 个权重一起选一个向量，有何不同？** [讲义第 24、31、62 页](13_llm_serving_quantization.pdf#page=24)还列出 QuIP#。若每个权重单独用 2 bit，8 个加起来是 16 bit，可以表示 $4^8=65536$ 种组合。向量量化也可以给 8 个权重共同一个 16 位索引，却能把 65536 个候选放到更常遇到的区域，不必在每个轴上都重复那四个取值。代价是一个权重不能再靠自己的两位独立解码。

![QuIP# 先用随机 Hadamard 变换分散权重，再按向量选格点，最后微调](figures/quip-codebook.png)

从左往右看[QuIP# 第 2 页图 2](readings/QuIPSharp_Even_Better_LLM_Quantization_with_Hadamard_Incoherence_and_Lattice_Codebooks.pdf#page=2)。随机 Hadamard 变换把少数方向上的尖峰分散，使小组权重更接近球状分布。BlockLDLQ 在舍入下一组时计入前面各组的误差，组内用八维格点构成的 E8P 码本选向量。最后还可微调，不能把完整模型的质量变化全算到码本上。

**大码本会不会挤掉节省的空间？** E8P 利用对称性。16 位中的 8 位选择基本向量的绝对值，7 位记录符号翻转，最后一个符号可由奇偶约束推回。剩下 1 位选择平移方向。这样只需查 $2^8=256$ 项的基本表，再做符号和平移运算。实际部署仍要测解码内核、分组和额外元数据。[QuIP#，实际第 5–6 页 §4.1–4.2](readings/QuIPSharp_Even_Better_LLM_Quantization_with_Hadamard_Incoherence_and_Lattice_Codebooks.pdf#page=5)

![相同位宽下多元高斯样本的逐元素均方误差，纵轴为对数刻度](figures/quip-gaussian.png)

在[第 6 页图 3](readings/QuIPSharp_Even_Better_LLM_Quantization_with_Hadamard_Incoherence_and_Lattice_Codebooks.pdf#page=6)固定横轴为 2 bit，比较黄色菱形和蓝色方块。黄色 E8 Padded 的均方误差更低。这里量化的是标准多元高斯样本，图能检验格点怎样利用位数，无法直接回答 70B 模型的困惑度或每秒生成量。若旋转后仍有少数方向主导误差，就要回到校准输入，估计这一组误差对线性层输出的影响。

### 4.1 GPTQ 让还没量化的邻居补偿已经发生的舍入

设一行权重是 $(0.7,0.2)$，采样显示两个输入通道常一起变化。拿一次输入 $(1,1)$ 来看，原输出 0.9。码本只有 ${0,0.5,1}$。独立就近舍入后权重为 $(0.5,0)$，输出 0.5，差 $-0.4$。GPTQ 在第一个权重被锁到 0.5 后，根据同一批输入把丢掉的 0.2 分给尚未锁定的第二个权重。第二个权重从 0.2 变成 0.4，再被量成 0.5。最终输出 1.0，差 $+0.1$。补偿量是在读校准数据后决定的，若两个输入常反向或无关，调整方向和大小都会改变。[讲义第 33–36 页](13_llm_serving_quantization.pdf#page=33)

![GPTQ 依次舍入并更新余下权重的示例](figures/lecture-p035-gptq-compensation.png)

看左图第三列。它在前两步仍可吸收误差，直到被选中舍入。右表的误差是权重点积后的输出差，使用两个输入同向的教学设置。[讲义实际第 35 页](13_llm_serving_quantization.pdf#page=35)

写成矩阵就是 $E=\|\delta w^TX\|_2^2=\delta w^TXX^T\delta w$，$H=2XX^T$。对角线反映某通道的输入能量，交叉项反映两个通道怎样一起出现或抵消。GPTQ 对已量化位置施加约束，再用剩余位置的二阶信息联合补偿。实现还要处理逆矩阵的稳定性、分块及排序。校准样本过窄会漏掉真实输入分布中的高能量通道。可以从校准集和独立测试的分层重建误差差异查起。[讲义第 34、36 页](13_llm_serving_quantization.pdf#page=34) · [GPTQ，第 3–5 页与算法 1](readings/GPTQ_Accurate_Post-Training_Quantization_for_Generative_Pre-trained_Transformers.pdf#page=3)

### 4.2 AWQ 先找哪些输入把舍入误差放大

同一个权重舍入误差 0.1，遇到输入 10 时会在输出上偏 1，遇到输入 1 时只偏 0.1。AWQ 先根据校准输入的绝对激活统计找重要通道。论文的探针实验把 OPT-6.7B 的 INT3-g128 权重分组，对 WikiText-2 评困惑度。全 INT3 的 RTN 约 23.5，随机保留约 1% 的权重通道为 FP16 约 24.2，按激活选约 11.4，FP16 基线约 10.9。这里的混合精度是验证通道是否重要的对照。[讲义第 37–39 页](13_llm_serving_quantization.pdf#page=37) · [AWQ，表 1–3](readings/AWQ_Activation-aware_Weight_Quantization_for_LLM_Compression_and_Acceleration.pdf#page=4)

![按激活选高精度通道时 OPT-6.7B 的困惑度变化](figures/lecture-p037-awq-salient-channels.png)

困惑度越低越好。按激活选出的组接近 FP16 基线，随机组选法没有类似收益。横柱读结论前要记下模型、3 bit 和 group 128，这些数据是敏感性实验。[讲义实际第 37 页](13_llm_serving_quantization.pdf#page=37)

实际 AWQ 把重要输入对应的权重列乘 $s$，把输入那一行除以 $s$，因此浮点下 $WX=(WS)(S^{-1}X)$，$S$ 是对角矩阵。随后对 $WS$ 量化，同一通道的权重舍入残差只乘较小的 $X/s$。讲义的简化搜索用 $s_j$ 与平均绝对激活的幂相关，试几组指数后选校准输出误差小的版本。放大太多会把组的 scale 拉大，伤及同组其他权重。前一层能吸收反向 scale 时可把这一步折叠进原计算；有分支或后端不支持时，融合条件要查实现。[讲义第 38–39 页](13_llm_serving_quantization.pdf#page=38) · [AWQ，第 3–5 页](readings/AWQ_Activation-aware_Weight_Quantization_for_LLM_Compression_and_Acceleration.pdf#page=3)

同一目标还有三条路径。AutoRound 把权重舍入方向当作可优化的选择，用校准输出和符号梯度迭代。SpQR 把少数对输出特别敏感的权重单独高精度保存，其余走低比特编码，账单要同时算稀疏索引和高精度离群值。LoRC、LQER 则为量化误差增加低秩分支。若误差集中在少数方向，小分支可以覆盖其中一部分。部署中既要算低秩参数，也要观察是否多一次矩阵乘法或能否融合。[讲义实际第 62 页](13_llm_serving_quantization.pdf#page=62) · [AutoRound，第 2–4 页](readings/Optimize_Weight_Rounding_via_Signed_Gradient_Descent_for_the_Quantization_of_LLMs.pdf#page=2) · [SpQR，第 2–5 页](readings/SpQR_A_Sparse-Quantized_Representation_for_Near-Lossless_LLM_Weight_Compression.pdf#page=2) · [LoRC](readings/ZeroQuant-V2_Exploring_Post-training_Quantization_in_LLMs_from_Comprehensive_Study_to_Low_Rank_Compensation.pdf#page=1) · [LQER，第 2–5 页](readings/LQER_Low-Rank_Quantization_Error_Reconstruction_for_LLMs.pdf#page=2)

## 5. 连激活一起量化时，离群通道怎么处理

激活常见的麻烦是少数隐藏维度在不同 token 上反复出现大幅值。讲义给了一批绝大多数值约在 $[-1.3,1.3]$、一个通道却达到 40 的激活。整张量为 40 让出最大的 INT8 码后，普通值大量挤进约 $-4$ 到 4 的整数码。这会让同一线性层的输入误差积累，规模大时尤其值得先核对激活统计。[讲义第 40–41 页](13_llm_serving_quantization.pdf#page=40) · [LLM.int8()，第 5–9 页](readings/LLM.int8_8-bit_Matrix_Multiplication_for_Transformers_at_Scale.pdf#page=5)

**LLM.int8() 用两条路径。** 先根据本次输入找出离群通道集合。常规通道经 INT8 计算，离群通道对应的激活及权重保留在 FP16，最后把两边结果加起来。它保住了高影响通道，节省权重存储。每步筛选、拆分和相加也有代价，速度应在目标批量上实测。[讲义实际第 42 页](13_llm_serving_quantization.pdf#page=42)

![LLM.int8() 将常规和离群通道分别计算后相加](figures/lecture-p042-llm-int8-two-paths.png)

图中红色列和行是同一输入通道在权重、激活上的位置。顺着两个乘法分支再汇到加号，便能看出为何只保留少数位置的高精度也需要额外 kernel 工作。[讲义实际第 42 页](13_llm_serving_quantization.pdf#page=42)

**SmoothQuant 把同一个通道的一部分量化难度移到权重。** 沿第 44 页的第三通道看，激活幅值 40、权重幅值 0.1。选 $s=\sqrt{40/0.1}=20$，输入除以 20、权重乘 20，两边幅值都变成 2，原来的乘积仍是 4。整层同样满足 $(WS)(S^{-1}X)=WX$。量化后的目标是 W8A8 两边都能用好有限码域。同样的乘除在 AWQ 中主要保护权重的敏感列，在 SmoothQuant 中缓和激活离群值带来的位宽抉择。真实模型按校准统计得到各通道的 scale，参数 $\alpha$ 决定迁移力度，模型换了仍需复核。[讲义实际第 43–44 页](13_llm_serving_quantization.pdf#page=43) · [SmoothQuant，第 3–5 页](readings/SmoothQuant_Accurate_and_Efficient_Post-Training_Quantization_for_Large_Language_Models.pdf#page=3)

![SmoothQuant 通道缩放前后的激活和权重](figures/lecture-p044-smoothquant-channel-scales.png)

左上红柱从 40 降为右上红柱的 2，左下同通道的 0.1 同时升到右下的 2。其余通道各有自己的比例，因此也发生了不同幅度的变化。[讲义实际第 44 页](13_llm_serving_quantization.pdf#page=44)

**QuaRot 和 SpinQuant 把尖峰分散到不同通道。** 对 $(8,1,1,1)$ 用讲义中的归一化 Hadamard 矩阵，第一项是 $(8+1+1+1)/2=5.5$，后三项都是 3.5。最大分量比其他分量从 8 倍变成约 1.6 倍。只要 $R$ 正交，浮点下 $WX=(WR)(R^TX)$。把旋转插到实际模型还须尊重残差连接、归一化和注意力等约束，量化后仍有舍入误差。QuaRot 使用结构化旋转，SpinQuant 学习旋转。对需要在线做的变换，Fast Walsh–Hadamard 用分阶段的加减把复杂度从 $O(n^2)$ 降到 $O(n\log n)$，仍要计入内存读写与 kernel 时间。[讲义实际第 31–32、45–46 页](13_llm_serving_quantization.pdf#page=45) · [QuaRot，第 3–7 页](readings/QuaRot_Outlier-Free_4-Bit_Inference_in_Rotated_LLMs.pdf#page=3) · [SpinQuant，第 3–5 页](readings/SpinQuant_LLM_Quantization_with_Learned_Rotations.pdf#page=3)

![Hadamard 旋转把一个尖峰分散成四个分量](figures/lecture-p045-hadamard-rotation.png)

先把中间每行的正负号乘左侧四个输入，再乘 $1/2$。这个例子平滑的是极值比例，右图各分量的平方和仍与左图一致。[讲义实际第 45 页](13_llm_serving_quantization.pdf#page=45)

## 6. 从训练后量化到低精度预训练，多出来的预算花在哪里

当快速 PTQ 的独立测试还达不到要求，可先试学习型 PTQ。用一小段校准数据重建 block 输出，学习更合适的缩放或裁剪。OmniQuant 和在校准数据上学习旋转的 SpinQuant 属于这条路线。再向前一步，量化感知训练（QAT）把量化误差放进训练前向，使权重或附加参数在优化中适应这项损失。训练常用模拟量化，反向和累加仍可留高精度，所以训练可能比 BF16 更慢，得到的低比特模型用于节省部署空间和成本。[讲义实际第 25、47 页](13_llm_serving_quantization.pdf#page=47) · [OmniQuant，第 3–5 页](readings/OmniQuant_Omnidirectionally_Calibrated_Quantization_for_Large_Language_Models.pdf#page=3)

![PTQ、QAT 和低精度预训练的成本与目的](figures/lecture-p047-training-and-ptq.png)

从表格第一行找出每一阶段在优化部署、恢复质量还是缩短训练，然后再读「哪些张量量化」一行。训练时存了压缩权重，仍要查看实际计算的数据类型。[讲义实际第 47 页](13_llm_serving_quantization.pdf#page=47)

- **QLoRA** 冻结量化到 4 bit 的底座，将反向梯度传给小的低秩适配器。它省的是微调时的模型和相关训练状态占用，乘法通常在反量化后的计算类型中进行。PV-Tuning 的低位补偿路线还交替调整连续量和离散码，额外花校准或优化预算。[QLoRA，第 3–5 页](readings/QLoRA_Efficient_Finetuning_of_Quantized_LLMs.pdf#page=3) · [PV-Tuning，第 3–6 页](readings/PV-Tuning_Beyond_Straight-Through_Estimation_for_Extreme_LLM_Compression.pdf#page=3)
- **真低精度预训练** 要看前向、反向和梯度各自使用哪些格式、算子以及累加精度。DeepSeek-V3 把 FP8 GEMM 用在主要计算路径，同时留高精度的敏感操作。NVFP4 论文在一个 12B 的混合 Mamba–Transformer 上给出对照，通过两级尺度、随机旋转、随机舍入和保留敏感张量的精度控制数值风险。只在支持相应 kernel 的硬件上才有相应算力收益，通信、归一化和优化器状态还要单独记账。[DeepSeek-V3 技术报告，§3.3](readings/DeepSeek-V3_Technical_Report.pdf#page=14) · [NVFP4 预训练论文，第 1–5 页](readings/Pretraining_Large_Language_Models_with_NVFP4.pdf#page=1)
- **更低位宽与剪枝** 出现在本课指定阅读的延伸组。BitNet b1.58 使用三值权重，$\log_2 3\approx1.585$ 描述单个符号的信息量，实际文件、对齐和张量支持另计。SparseGPT 用层重建补偿剪掉的权重，Wanda 结合权重与输入激活统计选出要剪的元素。[LLM-Pruner，第 4 页](readings/LLM-Pruner_On_the_Structural_Pruning_of_Large_Language_Models.pdf#page=4)则把有依赖的结构放在一组里同时裁剪。例如删掉一层的输出通道时，下一层对应的输入列也要对齐。只把参数置零时，普通密集 GEMM 仍会按旧矩阵形状做乘法。要验证服务提速，需看压缩表示和稀疏 kernel，或核实实际矩阵维度是否缩小，再在同质量约束下计时。[BitNet b1.58，摘要及第 2–4 页](readings/The_Era_of_1-bit_LLMs_All_Large_Language_Models_are_in_1.58_Bits.pdf#page=2) · [SparseGPT](readings/SparseGPT_Massive_Language_Models_Can_be_Accurately_Pruned_in_One-Shot.pdf#page=3) · [Wanda](readings/A_Simple_and_Effective_Pruning_Approach_for_Large_Language_Models.pdf#page=3) · [剪枝真实推理对照，第 2–6 页](readings/Beyond_FLOPs_Benchmarking_Real_Inference_Acceleration_of_LLM_Pruning_under_a_GEMM-Centric_Taxonomy.pdf#page=2)

### 6.1 短跑正常的 FP8，为什么练到后面突然发散？

[讲义第 62 页](13_llm_serving_quantization.pdf#page=62)把 Smooth-SwiGLU 放在训练阶段预防离群值这一类。先看前馈网络里的一个通道。取两个投影 $a=x^\top w_1$、$b=x^\top w_2$，门控输出为 $z=a\,\mathrm{Swish}(b)=ab\,\sigma(b)$，其中 $\sigma$ 是 sigmoid。若两个权重方向逐渐一致，使同一输入同时把 $a,b$ 推到很大的正数，$\sigma(b)$ 接近 1。两个投影从 10 同时变成 20 时，乘积从约 100 增到约 400。若只有一个投影翻倍，乘积只增长约一倍。这个教学例子解释了为何要追踪两个分支的相关性。[Scaling FP8 training to trillion-token LLMs，第 4 页 §4](readings/Scaling_FP8_training_to_trillion-token_LLMs.pdf#page=4)

![Llama2 7B 长训练中的损失、单个离群通道的权重范数和两个分支的相关性](figures/smooth-outliers.png)

沿[第 5 页图 2](readings/Scaling_FP8_training_to_trillion-token_LLMs.pdf#page=5)左半边的时间轴读。横轴的 200 表示已处理 2000 亿个 token。下方同一通道里，绿色虚线对应右轴的相关系数，两条实线对应左轴的权重范数。在处理约 1250 亿至 2100 亿个 token 期间，权重越来越大，两个方向也越来越接近。上方 FP8 与 BF16 的损失起初重合，约 2000 亿 token 后逐渐分离。右上图的点也从早期的一团变成沿斜线分布。若量化尺度依赖前几步的数值范围，突发大值就可能超出当前表示范围。只测开头的几千步可能完全看不见这个问题。

![把 SwiGLU 输出留在 BF16 的对照与原 FP8、BF16 训练曲线](figures/smooth-ablation.png)

[第 6 页图 3](readings/Scaling_FP8_training_to_trillion-token_LLMs.pdf#page=6)进一步改变一个关键位置。保留其他 FP8 路径，把 SwiGLU 输出、即下一个线性层的输入留在 BF16，绿线又能跟随蓝线继续下降。这比只看相关性更能定位故障。若自己的训练出现相似问题，可以从同一检查点恢复，在相同数据顺序下对照这一个精度开关，同时记录通道峰值和损失尖峰。

![原 SwiGLU 与 Smooth-SwiGLU 对照，绿色是新增的通道缩放和逆缩放](figures/smooth-channel.png)

在[第 7 页图 4、式 3](readings/Scaling_FP8_training_to_trillion-token_LLMs.pdf#page=7)的右图，沿下方线性分支走。每个通道乘自己的正数 $s_i$，再和上方门值相乘，先把乘积控制到量化器能处理的范围。若只写出该处量化 $Q$，通道对下一层的贡献从 $w_{3,i}Q(z_i)$ 变成 $(w_{3,i}/s_i)Q(s_i z_i)$。逆缩放可以吸收到输出投影对应的权重中。若 $z_i=400$、$s_i=1/4$，量化器看到 100，投影权重相应乘 4。实数乘积相同，舍入和溢出的风险发生了变化。因此这里要削弱的是**量化点上的极端幅值**，无需假设训练会让两条权重向量停止对齐。

![Smooth-SwiGLU 与 FP8 优化器组合的长程训练损失](figures/smooth-training.png)

[第 9 页图 6](readings/Scaling_FP8_training_to_trillion-token_LLMs.pdf#page=9)绿色曲线在原来失稳处继续下降，纵轴仍是训练损失。它同时用了 Smooth-SwiGLU 和 Adam 一、二阶矩的 FP8 量化。长训练采用 256 张 Intel Gaudi2，这幅图检验的是组合方案。

![8 张 Gaudi2 的训练吞吐与收敛状态，最快一行标记为发散](figures/smooth-speed.png)

[第 10 页表 3](readings/Scaling_FP8_training_to_trillion-token_LLMs.pdf#page=10)换到 8 张 Gaudi2、微批大小 1 的性能测量。先读 Status，再比每秒样本数。原 FP8 的 17.34 最快却发散。保留 BF16 输出为 16.07，Smooth-SwiGLU 为 16.89，后者比前者约快 5.1%。表内 33.52% 的分母是 12.65 的 BF16 基准。这里测量训练样本吞吐，不能拿来预测解码速度。

### 6.2 写着 NVFP4 的训练任务，哪些层保留更高精度？

![Nemotron 3 Super 对线性层、注意力、Mamba 和网络末段使用的训练格式](figures/nem-layer-format.png)

读[讲义第 24 页](13_llm_serving_quantization.pdf#page=24)列出的 [Nemotron 3 Super，第 8 页表 3](readings/Nemotron_3_Super_Open_Efficient_Mixture-of-Experts_Hybrid_Mamba-Transformer_Model_for_Agentic_Reasoning.pdf#page=8)，先看首行默认设置，再逐行找例外。大部分线性层使用 NVFP4，网络最后 15%、注意力投影和多 token 预测层等保留 BF16。Mamba 输出投影改用 MXFP8，作者在规模较小时观察到该处用 NVFP4 会频繁下溢。这里担心小数变成零，与上一节大值超出范围的排查方向不同。检查新模型时可按层记录本应非零的值转成零的比例，以及超出可表示范围的比例，再决定哪些矩阵值得牺牲一点速度保留精度。

## 7. 为什么压小权重之后，长上下文还会把显存吃光

对 Llama-3-70B，以 80 层、8 个 KV heads、每头 128 维、BF16 每值 2 字节计，一个 token 的 K、V 是 $2\times80\times8\times128\times2=327680$ 字节，即 320 KiB。在此口径下，单序列 128 Ki tokens 的 BF16 KV 要 40 GiB，8 个 32 Ki tokens 序列则是 80 GiB，超过约 65 GiB 的 FP8 权重。所以从 140 GB 权重换成 35 GB 量化权重，长上下文仍可能成为主导。KV 有效共享会减少物理分配，scale、元数据和高精度残留区会增加占用，要用实测补全公式。[讲义实际第 49 页](13_llm_serving_quantization.pdf#page=49)

![Llama-3-70B 单序列在不同 KV 位宽下的缓存容量](figures/lecture-p049-kv-cache-memory.png)

先固定图里的单序列和 128k token，柱高读 GiB。右下的 80 GiB 改成了 8 条 32k 序列，解释了为什么总体 token 数翻倍时 BF16 KV 也翻倍。[讲义实际第 49 页](13_llm_serving_quantization.pdf#page=49)

从 16 bit 降至 FP8 时，可先以 E4M3 的最大有限值 448 设 $s=\max|v|/448$，除以 $s$ 后转换，读时乘回。具体的 scale 可以按张量或按 head 等粒度设定，取决于实现。另一个做法是同时旋转 Q 和 K，让原点积保持 $QK^T=(QR)(KR)^T$，再量化较平滑的 K，降低极端通道对范围的影响。[讲义实际第 50 页](13_llm_serving_quantization.pdf#page=50) · [FP8 Formats，第 2–4 页](readings/FP8_Formats_for_Deep_Learning.pdf#page=2) · [QuaRot，第 5–7 页](readings/QuaRot_Outlier-Free_4-Bit_Inference_in_Rotated_LLMs.pdf#page=5)

继续压到 2–4 位时，量化的轴很关键。KIVI 观察到在所测模型中，K 的大值反复落在少数通道。让每个通道沿多个 token 分别取 scale，离群通道不会拖累别的通道。V 的高幅值没有同样稳定的列分布，作者采用每 token 跨通道量化。可把下面的示意图当成两张矩阵，一行是一个 token，一列是一个通道。[讲义实际第 51 页](13_llm_serving_quantization.pdf#page=51) · [KIVI，第 3–5 页](readings/KIVI_A_Tuning-Free_Asymmetric_2bit_Quantization_for_KV_Cache.pdf#page=3)

![K 和 V 在不同行列上共享量化尺度](figures/lecture-p051-key-and-value-outliers.png)

左图沿竖列看 K 的离群位置，同一列跨若干 token 用一个 scale。右图的虚线框横跨一行，表示 V 的同一个 token 各通道一起定 scale。[讲义实际第 51 页](13_llm_serving_quantization.pdf#page=51)

线上不断来新 token，若每次来一个数就重算老通道所有历史值，开销难以控制。KIVI 把最近的一段保为高精度残留区，积够一组就量化，注意力读取时同时使用旧的压缩组与较新的高精度 K、V。KVQuant 解决另一处损失，RoPE 会旋转成对通道，使某些原本固定列的离群值在位置变化后分散。它缓存量化的 pre-RoPE Key，读取时先反量化再按历史位置应用 RoPE，kernel 要承担这部分工作。论文还叠加非均匀码本和离群值处理，因此整篇论文的容量或质量结果不能只归给 RoPE 变动。[讲义实际第 52 页](13_llm_serving_quantization.pdf#page=52) · [KIVI，第 5–6 页](readings/KIVI_A_Tuning-Free_Asymmetric_2bit_Quantization_for_KV_Cache.pdf#page=5) · [KVQuant，第 4–6 页](readings/KVQuant_Towards_10_Million_Context_Length_LLM_Inference_with_KV_Cache_Quantization.pdf#page=4)

![KIVI 的高精度残留区与 KVQuant 的 RoPE 位置](figures/lecture-p052-streaming-kv-quantization.png)

左图看底部红虚线的新 token 何时并成一个压缩组。右图跟着下方流程确认先量化 Key、在读时才旋转。两边分别处理流式分组和旋转破坏通道分布的问题。[讲义实际第 52 页](13_llm_serving_quantization.pdf#page=52)

## 8. GGUF 如何把量化表示变成能加载的文件

GGUF 把模型权重、配置和 tokenizer 等信息组织在二进制容器中。加载器先读 header 和类型化元数据，再查某个 tensor 的形状、量化类型、数据偏移，最后按相应规则读打包的数。张量数据能按对齐要求映射到内存，具体启动时间仍受页缺失、GPU 搬运和转换影响。容器格式可相同，CPU、GPU 和混合部署能执行的 tensor 类型、kernel 及速度取决于后端。[讲义实际第 53–55 页](13_llm_serving_quantization.pdf#page=53) · [GGUF 格式规范归档](readings/GGUF_file_format_specification.html)

看两个具体类型。Q4_0 每 32 个 4-bit 权重存一个 FP16 scale，平均为 4.5 bit/weight。Q4_K 把 256 个权重分成八个 32 元素子块。每子块有 6-bit scale 和 6-bit min 参数，超级块有两个 FP16 因子。读取某个码 $q$ 时用 $w=(\Delta s)q-\Delta_{\min}m$ 恢复。只算这种块的数据，位数是 $(256\times4+8\times2\times6+2\times16)/256=4.5$。两种方式都能平均为 4.5，误差分布和 kernel 实现可以不同。Q4_K_M 一类模型预设还会把部分敏感张量分配给更高位宽，整个文件须按各张量的类型重新计量。[讲义实际第 55–56 页](13_llm_serving_quantization.pdf#page=55) · [llama.cpp 的 K-quants 实现说明](https://github.com/ggml-org/llama.cpp/pull/1684)

![GGUF Q4_K 的超级块、子块尺度和权重重建](figures/lecture-p056-gguf-k-quant.png)

蓝色大框的两个浮点因子在超级块内共享，子块再各自存较小的整数。用右侧公式把两层尺度乘起来，再应用到每个存下的权重码。[讲义实际第 56 页](13_llm_serving_quantization.pdf#page=56)

I-quant 的非均匀码表把更多等级放到权重密集处。讲义用 IQ4_NL 的 16 项表与低位 IQ 系列的向量码本说明两种组织方法。后者能用一个编号表示一小段权重模式，再补必要的符号码和比例。极低位宽时还可在一组校准文本上记录 $I_j=\sum_t x_{jt}^2$，量化器按 $\sum_j I_j(w_j-\hat w_j)^2$ 分配误差。若通道 A 的 $I$ 是 100、B 是 1，都舍入偏 0.1，目标的代价分别是 1 与 0.01。这个做法近似考虑了输入能量，GPTQ 还会考虑通道间的交叉项。imatrix 在量化阶段使用，部署仍读标准 GGUF。校准语料是否贴近真实输入，也需要验证。[讲义实际第 57–58 页](13_llm_serving_quantization.pdf#page=57) · [llama.cpp 的 imatrix 实现](https://github.com/ggml-org/llama.cpp/pull/4861)

![从校准数据生成 GGUF 量化的 imatrix](figures/lecture-p058-gguf-importance-matrix.png)

沿校准文本、模型输入激活、累计平方和直到量化器看数据流。左下浅红标注的是误差代价高的通道，量化器会优先压低这些列的舍入误差。[讲义实际第 58 页](13_llm_serving_quantization.pdf#page=58)

## 9. 怎么在部署前确认省下来的资源真的有用

讲义的三个检查点是实际位数、kernel 和端到端。模拟量化把权重先四舍五入、再反量化后跑现有高精度矩阵乘法，能评质量。要知道显存与速度，需加载真实打包的权重、走实际后端，并看 profiler 有没有落回其他 kernel。做容量计划时给权重主体、scale、zero-point、混合精度权重、稀疏离群值、码本和对齐分别留账。比如 W4 g128 同时存一个 FP16 scale 和一个 16-bit zero-point 时，至少 $4+(16+16)/128=4.25$ bit/weight，还没加其它开销。[讲义实际第 59–60、62 页](13_llm_serving_quantization.pdf#page=60)

![模拟量化、真实低位 kernel 与位数成本的检查](figures/lecture-p060-simulated-kernels-and-bpw.png)

沿左侧两条线确认算前是否把张量恢复成了高精度，再把右侧两个 0.125 算进总位数。这个例子假设两个附加字段均是 16 bit。[讲义实际第 60 页](13_llm_serving_quantization.pdf#page=60)

同样，计算更快的作用只限于占总耗时的那一段。若基线每步 10 ms，其中 GEMM 6 ms，GEMM 加速 4 倍，剩下的 4 ms 照旧，则新时间 $4+6/4=5.5$ ms，整体约 1.82 倍。有了输入缩放和额外转换，实际还可能慢一点。若任务本来消耗在 KV 读写、通信或调度，GEMM 即使有更大的收益，也很难改变端到端结果。[讲义实际第 61 页](13_llm_serving_quantization.pdf#page=61)

![BF16、FP8、FP4 的示意步耗时分解](figures/lecture-p061-step-time-breakdown.png)

红段是随低精度加速的 GEMM。蓝色通信与灰色非 GEMM 段大致不变，黄色是新增缩放开销。图的 1.4 倍、1.6 倍是该讲义的示意值，和上面忽略额外开销的算例采用不同口径。[讲义实际第 61 页](13_llm_serving_quantization.pdf#page=61)

**验证设计，未执行 GPU 或模型实验。** 如果要为前面的 70B 学习助手选型，先用同一模型精度和真实业务样本建立可信基线，再一次改变一项。硬件不足以跑 BF16 同卡基线时，可以在能容纳 BF16 的独立机器上测质量，服务性能另外在目标 GPU 上比较能运行的两个配置。这两组结果分别报告。

| 阶段 | 只改变什么 | 记录什么 | 失败后先查哪里 |
|---|---|---|---|
| 先保证能启动和输出 | 权重量化格式、组大小或后端，同样的 KV 配置和请求 | 文件字节、峰值显存、模型加载、实际量化 kernel | 真实位数、权重回退精度、工作区或算子支持 |
| 再隔离 prefill 和 decode | 固定输入/输出 token 数，分别改 batch 与上下文长度 | 首 token 延迟、逐 token 延迟、吞吐、P95/P99 | prefill 的低比特 GEMM，decode 的带宽、KV 读写和转换 |
| 最后只改 KV 格式 | 权重和调度保持同一配置，对比相同的长短输入与并发 | KV 峰值、残留区、长文定位和工具调用正确率 | K、V 分组轴、RoPE 顺序、scale 粒度、缓存内存是否真按目标格式驻留 |
| 上线前回归 | 使用独立样本，对任务类和长度分桶 | 真实任务成功率、结构化输出合法率、成本与尾延迟 | 遇到短任务稳定而长任务退化，暂用较高精度 KV 并定位波动来源 |

讲义最后把方法归到两类决策。若普通值分隔不够，考虑码本、学习舍入或低秩补偿。若少量极端值拉大整组步长，试局部 scale、高精度旁路、等价缩放或旋转。训练时还可以像 Smooth-SwiGLU 那样，在量化前缩小尖峰通道的幅值。权重、激活和 KV 在服务中的生命周期不同，先确认问题落在哪个张量，再决定把额外校准、算力或精度花在哪里。[讲义实际第 62–64 页](13_llm_serving_quantization.pdf#page=62)

## 10. 自测和参考答案

1. 70B 的 W4 权重每组 128 个参数、每组一个 FP16 scale，仅这一项占多少空间？如果也有 16-bit zero-point，数量如何变？
2. 在 $(0.7,0.2)$ 的讲义算例里，为什么 GPTQ 可以用第二个权重补第一个？如果校准输入总是反向，余下权重还应上调吗？
3. SmoothQuant 为什么同时缩小激活、放大权重？当激活量化无收益，总延迟却增加时可以先查什么？
4. 一条 Llama-3-70B 请求从 32 Ki tokens 增到 128 Ki tokens，BF16 KV 多用了多少 GiB？试把同一请求改为 FP8 KV，说出还缺哪些数据才能给部署承诺。
5. 把 10 ms 的一步改成 FP4，只有 6 ms 的 GEMM 达到理想 4 倍提速。若另外增加 0.8 ms 的缩放开销，整体提速多少？
6. 低位权重量化后困惑度变化很小，复杂请求仍出错。如何判断是否量化导致？
7. 一张 65536 项的八维码本给每个向量一个 16 位索引，每个权重平均几位？只看码本误差能判断服务提速吗？
8. 表 3 中的 33.52% 能否解释成 Smooth-SwiGLU 相对把输出保留为 BF16 的提速？如何在长训练中定位差异？

<details>
<summary>参考答案</summary>

1. 一个 FP16 scale 时是 $4.125$ bit/weight，总计约 36.1 GB。加同样 16 位的 zero-point 时是 $4.25$ bit/weight，约 37.2 GB。两者都只是在参数与组编码方面的估算，未计 KV 和运行时。
2. 两个通道常同向，第二个通道增大能补偿第一个通道缩小的输出差。反向时交叉项可能为负，补偿方向可能改为下调。输入越接近不相关，交叉项对调整的作用越小。
3. 同一通道乘除 $s$ 在原乘积中抵消，同时把一边的离群幅值分摊到另一边。测目标 batch 下后端是否走真 INT8 kernel、scale 是否可融合、以及基线耗时主要在带宽还是在矩阵乘法。
4. 32 Ki tokens 是 10 GiB，128 Ki tokens 是 40 GiB，多 30 GiB。换 FP8 后的理想 KV 是 20 GiB。需要量化后的实际内存开销和长上下文任务的质量数据，以及符合业务延迟要求的压力测试。
5. 新时间 $4+6/4+0.8=6.3$ ms，所以端到端约 $10/6.3=1.59$ 倍。
6. 固定原始模型、harness、解码设置与任务，拿同一输入对照。先按长短、结构化参数、多步工具链等分桶，定位第一处分歧，再只恢复一项精度，例如 KV，复跑同一组任务。平均困惑度用来发现分布变化，最终用任务证据判定影响。
7. 索引部分是 $16/8=2$ 位。查表、恢复符号与平移、旋转、元数据和内核效率都可能改变实际速度，还要对照相同质量下的吞吐。
8. 33.52% 对比的是全 BF16 基线。与仅将 SwiGLU 输出保留在 BF16 的方案相比是 $16.89/16.07-1\approx5.1\%$。固定优化器精度等设置，从同一检查点比较激活峰值、超出量化范围的次数和损失轨迹。

</details>
