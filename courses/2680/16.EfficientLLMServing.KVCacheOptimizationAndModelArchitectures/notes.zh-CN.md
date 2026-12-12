# 第 16 课　KV 缓存与模型架构：少存一半，解码会快一倍吗？

2026 年 11 月 16 日，Harvard CS2680 论文讨论课。官网原题为 *Efficient LLM serving: KV-cache optimization and model architectures*，本课没有教师讲义 PDF。[官网日程](../site/index.html#schedule)点名 MQA、GQA、MLA、NSA 和 Mamba。[分组阅读](../site/readings/nov-16.html)把它们与另外八篇放进四个问题。教师选文，网页的 “Why read it” 短评由 AI 生成。下面用本地论文核对机制、图表和数字，页码从 PDF 第 1 页起算。[来源与原文](SOURCES.md) · [讨论要求](../site/discussion.html) · [本课代码与实测输出](examples/RUN.json)

## 1. 同一个线上事故，三种完全不同的改法

假设你维护一个分析 Java 订单服务的助手。它读了接口、补偿任务和日志，共 32 Ki 个 token。现在要继续写修复方案，并回答“最早的那条退款规则允许重试几次”。夜间批量任务有三个症状。

* 第 17 个会话进不去，GPU 放不下更多历史。
* 会话进得去，生成后半段却越来越慢，性能分析显示大部分时间在搬历史数据。
* 部分请求跑得快了，却把第 2 页的规则和最后一页的例外混在一起。

第一种要算**存量**，第二种要查**每一步读多少、算多少**。第三种要看模型还有没有查到远处原证据的路径。带着三个问题读每篇论文，先画出用户刚输入的那个 token 在哪儿留下状态，再画出下次生成时谁来读它。

### 1.1 一次注意力计算怎样变成一笔内存开销

先看一层里的一个查询头。历史位置 $i$ 留下一对向量 $k_i,v_i$，分别叫键和值。当前查询 $q$ 与每个键做点积，再将分数转换为权重。若能访问的位置集合是 $\mathcal A$，键维度为 $d_k$，输出为

$$
s_i = q^\top k_i/\sqrt{d_k},\qquad
p_i = \frac{e^{s_i}}{\sum_{j\in\mathcal A} e^{s_j}},\qquad
o = \sum_{i\in\mathcal A}p_i v_i .
$$

例如只看两处证据，得分分别为 $0,\ln 3$，权重就是 $1/4,3/4$。若用标量 $v=(2,6)$ 演示，加权输出是 $5$。删掉前一处再归一化，输出会变成 $6$。现在改一下存储方式。把同一组键值从连续数组搬到几个物理页，只要逻辑顺序和掩码不变，上式仍给出 $5$。直接删位置会改变可用集合和分母。换模型架构还可能改变 $k,v$ 的生成方式，不能拿旧模型的缓存原样续跑。[MQA，第 1–5 页](readings/Fast_Transformer_Decoding_One_Write-Head_is_All_You_Need.pdf#page=1) · [第 12 课的分页与共享](../12.EfficientLLMServingBasicsIII.BatchingPagingAndParallelism/notes.zh-CN.md)

**为什么保存 K、V？** 在纯因果解码器里，追加新 token 时，过去位置看不到未来，已经算好的旧 K、V 通常可以继续用。旧查询完成自己的计算后，后面的位置用的是自己的查询。预填充（prefill）已知一整段输入，能把许多查询一起算。逐 token 解码（decode）每条序列通常只有一个新查询位置，需要反复访问前面的 K、V。长文本生成时，少算旧位置的投影换来了长时间占用显存和重复读取。模型参数、分词结果、位置编号、掩码、适配器等都得兼容才谈得上复用。

### 1.2 三个量要分别写单位

以下为教学推导，先假设各层同形，$L$ 个使用注意力的层，$L_s$ 份独立缓存，$H$ 个查询头，$G$ 组键值头，键和值的维度都为 $d$，每个数占 $b$ 字节。历史有 $T$ 个位置，每份保留 $T_s$ 个，每层每组本轮查看 $T_r$ 个。同组的查询共用一次读取。先忽略当前 token 自身、跨层硬件缓存命中、写入、页对齐及选择器。

| 量 | 一条序列的估计式 | 能回答的问题 |
|---|---|---|
| 常驻容量 $S$ | $2bL_sGdT_s$ 字节 | 还能放多少并发？固定格式时，每个新位置的存储斜率是多少？ |
| 每步逻辑读量 $R$ | $2bLGdT_r$ 字节/生成 token | 每层读一遍要搬多少 KV？ |
| 注意力主要算术量 $F$ | $4LHdT_r$ FLOPs/生成 token | 计算分数与加权求和要做几次乘加？ |

容量和读量都乘 2，因为一个位置要放一份键和一份值。算术量里，算一次 $q^\top k$ 约 $2d$ FLOPs，再乘权重并累加值约 $2d$。这里一次乘加算两次浮点运算，未计 softmax、投影和前馈层。$R$ 数的是层的逻辑请求，读同一块可能命中片上缓存，也可能因分片、展开或不连续访问多搬几次。到底有多少字节穿过显存接口，得看性能计数器。若同一组查询选择不同块，还要从各头访问集合的**并集**重新估算读取，第 5.1 节用 NSA 说明原因。

**把订单服务代进去。** 取 $L=32,H=32,d=128,b=2,T=32768$，先让每层各存一份。若 $G=8$，每个历史位置全模型占 $2\times 2\times32\times8\times128=131072$ 字节，即 128 KiB。一条历史共 4 GiB。如果可分给 KV 的池子恰好有 64 GiB，理想上限为 16 条等长历史。第 17 条就超过了。实际还要给生成增长留余量。

| 只改一件事 | 容量 $S$ | 每步逻辑读量 $R$ | 每步 $F$，十进制 GFLOPs |
|---|---:|---:|---:|
| MHA，每个查询头各有 K、V | 16 GiB | 16 GiB | 17.18 |
| GQA，8 组 | 4 GiB | 4 GiB | 17.18 |
| 8 组，再让相邻两层共享 | 2 GiB | 4 GiB | 17.18 |
| 8 组，每层只留最近 4096 个 | 512 MiB | 512 MiB | 2.15 |
| 8 组，全留，每层每组只读 2048 个 | 4 GiB | 256 MiB | 1.07 |

第三、四、五行分别从第二行出发。窗口那一行按最多读取 4096 个旧位置计，用的是逻辑读量上界。最后一行仅计算选中后的注意力，不包含找到这 2048 个位置的成本。表由[标准库示例](examples/kv_budget.py)计算，原始字节数见[运行记录](examples/RUN.json)。它没有度量 GPU 时间。如果某次运行的有效读取带宽恰为 1 TiB/s，且上述 4 GiB 全要从显存搬来，仅此一项就约需 3.91 ms。换用共享层后，若各层仍要从显存读一遍，这个估计保持不变。训练一个能让缓存容量减半的模型，完全可能让更多会话准入，却没有缩短单会话的每步耗时。

## 2. 第一组　让每个位置留下更少的键和值

### 2.1 哪些查询头可以共用键和值？

![GQA 图 2 中八个查询头与不同数量的键值头](figures/gqa-heads-p02.png)

从底下的蓝色查询往上看。左图八个查询各有一份 K、V，中图相邻两个查询共用一份，右图八个查询只用一份。图中间是 **4 组**，下文实验表里的 GQA-8 是 **8 组**。即使共用 K、V，两个查询也可以对退款规则打出不同分数，各自计算自己的输出。[GQA 图 2，实际第 2 页](readings/GQA_Training_Generalized_Multi-Query_Transformer_Models_from_Multi-Head_Checkpoints.pdf#page=2)

**MQA（Multi-Query Attention）把 $G$ 设成 1。** 对同一个位置，所有查询头共用一套键投影和值投影。再来一个查询时，可把一个历史块载入片上内存供多头复用。按上表配置从 32 组压到 1 组，容量降至 512 MiB。分数矩阵仍有 32 行，每一行的权重都要算。把 1 个 KV 头复制成 32 份再交给普通内核，会损失原本希望得到的带宽收益。[MQA，实际第 4–6 页](readings/Fast_Transformer_Decoding_One_Write-Head_is_All_You_Need.pdf#page=4)

![MQA 表 2 中训练、贪心增量推理、束搜索的每 token 摊销成本](figures/mqa-time-p08.png)

看表的中间列，前后两项分别是编码和解码。WMT14 英译德实验在一台 8 核 TPUv2 上，贪心推理一次处理 1024 条序列，输入、输出各 128 个 token。单个解码步从 47 ms 到 3.9 ms，摊到每个输出 token 从 46 到 3.8 微秒。训练列却只从 13.2 到 13.0。固定形状的实现把缓存补到 128，早期步骤也按最大长度处理。训练时很多查询能并行使用同一段上下文，增量推理则要反复读。这组结果不能用来预测今天单用户聊天的首字延迟。[MQA，实际第 7 页 §4.3 与脚注 1](readings/Fast_Transformer_Decoding_One_Write-Head_is_All_You_Need.pdf#page=7) · [第 8 页表 1–3](readings/Fast_Transformer_Decoding_One_Write-Head_is_All_You_Need.pdf#page=8)

质量也要读。为近似固定参数量，表 1 的两行把前馈层宽度从 4096 调到 5440。束宽 4 的测试 BLEU 从 28.4 到 28.5，贪心从 27.7 到 27.5。表 3 的另一项语言建模任务上，验证困惑度从 29.9 到 30.2，越低越好。共享程度是需要检验的模型选择。只凭一个翻译分数，看不出代码助手会不会漏掉早期权限条件。

### 2.2 怎样把现有多头模型改成 GQA？

GQA（Grouped-Query Attention）在两个极端之间选 $1<G<H$。取四个头分两组，组内键投影、值投影分别求均值。例如用单个系数演示，旧键投影为 $[1,3,6,10]$，转成 $[2,8]$。输入 $x=2$ 时，前两个头以前各看 $2,6$，现在都看 $4$。查询投影不需要合并。即使平均数没变，后面还有 softmax，不能据此保证输出相同。论文先转权重，再沿原预训练目标补训，最后微调下游任务。第 3–4 页还比较了均值、选一个头和随机初始化。[GQA，实际第 1–4 页](readings/GQA_Training_Generalized_Multi-Query_Transformer_Models_from_Multi-Head_Checkpoints.pdf#page=1)

![GQA 表 1 的每样本时间和七个开发集得分](figures/gqa-time-quality-p03.png)

横着看 MHA-XXL、MQA-XXL、GQA-8-XXL。表 1 的时间列单位为秒，三个数为 1.51、0.24、0.28。七项均分依次为 47.2、46.6、47.1。摘要的 ROUGE-1、翻译的 BLEU 和问答的 F1 混在一个均分里，不能把 47.1 当成统一准确率。作者对 T5.1.1 的解码端自注意力和交叉注意力做转换，额外预训练步数为原步数的 5%。采用贪心解码，用 8 颗 TPUv4 分别优化并行方式，每芯片尽可能放下最多 32 条样本，报告按样本、芯片计的时间。表 1 有明确单位，文中图 3 横轴却印为 ms，使用上表时保留表头单位。这样的对比把更大可用批量和算法变化放在了一起。[GQA 表 1、图 3 和 Timing，实际第 3 页](readings/GQA_Training_Generalized_Multi-Query_Transformer_Models_from_Multi-Head_Checkpoints.pdf#page=3) · [转换代价，第 2 页](readings/GQA_Training_Generalized_Multi-Query_Transformer_Models_from_Multi-Head_Checkpoints.pdf#page=2)

**工程取舍。** 已有 MHA 检查点而没有进一步训练的预算时，先看服务端能否做无损前缀复用或改进内核。若有训练预算，测多个 $G$，同时看长距离定位和吞吐。张量并行把头分给多张卡时，只有一个 KV 头可能使每个分片都要留副本。能均匀分片的 GQA 可能比纸面更小的 MQA 更便于部署。先查运行时的每卡形状，再算总存量。

### 2.3 MLA 给一段历史存一份短表示，怎样让多个头都能读？

![DeepSeek-V2 图 3 的四种缓存布局，阴影表示推理期间保存的量](figures/mla-cache-p07.png)

前三列缩减 KV 头数。最右列换一个问题，若各头的键和值都能从同一短向量线性生成，能否只存短向量？沿最右的阴影块往左看，投影还原的是内容部分。图为简图，位置分量还需要另外存。[DeepSeek-V2 图 3，实际第 7 页](readings/DeepSeek-V2_A_Strong_Economical_and_Efficient_Mixture-of-Experts_Language_Model.pdf#page=7) · [位置分支，第 8 页](readings/DeepSeek-V2_A_Strong_Economical_and_Efficient_Mixture-of-Experts_Language_Model.pdf#page=8)

MLA（Multi-head Latent Attention）令 $c_i=W_Dh_i$，将历史隐藏状态 $h_i$ 压到潜向量 $c_i$。对某个头，记内容键和值的上投影分别为 $U_K,U_V$。最直接的写法是逐个还原 $k_i^C=U_Kc_i,v_i=U_Vc_i$。每一步都还原全历史又要占带宽。矩阵结合律给出另一种顺序。

$$
q^\top(U_K c_i)=(U_K^\top q)^\top c_i,\qquad
\sum_i p_i (U_Vc_i)=U_V\left(\sum_i p_i c_i\right).
$$

左式让当前查询先变换一次，随后与各条历史的短向量直接点积。右式先把潜向量按注意力权重汇总，再做一次变换，可继续与输出投影合并。用标量键演示，$U_K=(2,1),c_i=(3,4)^\top,q=5$。还原的键为 $10$，打分为 $50$。先变换查询得到 $(10,5)^\top$，点积仍为 $50$。等式只说明给定 MLA 权重时两种计算顺序等价，不能证明把任意 MHA 压到低维后仍无损。

**位置是这一步的难点。** 旋转位置编码 RoPE 给每个位置施加不同旋转。若把任意位置的旋转插在 $q$ 和 $U_K$ 之间，等式左侧的变换就依赖历史位置 $i$，同一个当前查询无法只算一次。DeepSeek-V2 分出一支携带位置的查询和各头共享的位置键 $k_i^R$，将内容点积与位置点积相加，再按联合维度缩放，最后一起做 softmax。点积分解来自拼接向量，不能给两支各做 softmax 再等权平均。[DeepSeek-V2，实际第 7–9 页，式 9–19、表 1](readings/DeepSeek-V2_A_Strong_Economical_and_Efficient_Mixture-of-Experts_Language_Model.pdf#page=7)

按原文 $d_c=512,d_h^R=64$，每层每个 token 共存 $576$ 个数。一个头维 128、8 个 KV 组的 GQA 存 $2\times8\times128=2048$ 个数，前者约为后者的 28.1%。这是相同精度、相同层数的结构比较。吸收投影后，每个查询头要在 512 维潜空间上做内容打分和值累加，另有位置分支。相较于 128 维头，算术量可能上升，内核有没有复用同一份潜向量会改变结果。[DeepSeek-V2，实际第 12 页配置](readings/DeepSeek-V2_A_Strong_Economical_and_Efficient_Mixture-of-Experts_Language_Model.pdf#page=12)

论文首页的 KV 降低 93.3% 是整套方案相对 DeepSeek 67B 的结果。部署使用平均 6 bit 的 KV，参数转换为 FP8，并在单节点 8 张 H800 上按原服务的长度分布测得峰值生成吞吐为对照的 5.76 倍。此前算出的 $2048/576$ 既没改精度，也没涉及模型稀疏激活、批量和内核，无法推出这两个数。[DeepSeek-V2，第 1 页](readings/DeepSeek-V2_A_Strong_Economical_and_Efficient_Mixture-of-Experts_Language_Model.pdf#page=1) · [第 16 页 Inference Efficiency](readings/DeepSeek-V2_A_Strong_Economical_and_Efficient_Mixture-of-Experts_Language_Model.pdf#page=16)

### 2.4 CLA 用实验证明了什么？要选哪个对照？

![相邻两层分别产生 K、V 与 CLA 两层共用 K、V 的连线](figures/cla-pair-p03.png)

右图从底下红框开始，沿红线先后到两次 Attention。第二层没有自己的 K、V 投影，仍有自己的查询投影、注意力、输出投影和前馈层。第二层用自己的查询读取第一层的键和值，得到的结果通常不同。若每两层这样共享一次，$L_s=L/2$，同一份历史在两个层中仍各参与一次计算。CLA（Cross-Layer Attention）可以和 GQA 或 MQA 组合。[CLA 图 1，实际第 3 页](readings/Reducing_Transformer_Key-Value_Cache_Size_with_Cross-Layer_Attention.pdf#page=3)

![CLA 表 3 中等头宽和等缓存预算的两种比较](figures/cla-matched-budget-p09.png)

**先用手盖住第三行。** 1B 规模、16 位缓存、两者均为 MQA、头维均为 128。第 1 行每个 token 的 KV 为 10240 字节，第 2 行变成 5120。验证困惑度由 12.39 变为 12.43，退化 0.04。这里是在问同一头宽下能省多少。

**再盖住第一行。** 现在两种模型都只给 5120 字节。第 3 行不跨层共享，改为把头宽减到 64，验证困惑度为 12.74。在这个预算下，保留头宽再跨层共享表现更好。更换预算约束改变了结论。表 3 分别调整了学习率，别把它与第 6 页表 1 的初筛结果混用。作者在 H100 上训练，1B 模型的上下文长度是 2048，训练量 300 亿 token。这里没有验证 32 Ki 订单助手能否跨文件找到每条例外，也没有给出每步显存实测流量。[CLA，实际第 5–6 页训练设置](readings/Reducing_Transformer_Key-Value_Cache_Size_with_Cross-Layer_Attention.pdf#page=5) · [第 8–9 页表 3](readings/Reducing_Transformer_Key-Value_Cache_Size_with_Cross-Layer_Attention.pdf#page=9)

### 2.5 YOCO 能不能让整个上半部共用一份记忆？

若把最浅层的 K、V 直接给所有深层使用，深层将只能从非常早的特征里查历史。YOCO（You Only Cache Once）先用一组层编码上下文，再让另一组层反复查这份编码。

![YOCO 图 2 中 self-decoder 输出通向一次构造的全局 KV](figures/yoco-routing-p03.png)

从下往上，self-decoder 的每一层使用有界状态，例如滑动窗口或门控保持机制（gated retention）。它的最终输出投影成左边那份全局 KV。上面的 cross-decoder 各层分别生成查询，以因果掩码读取这份 KV。对过去的输入位置，上半部不会留下下一步要用的逐层新 KV，所以建立提示缓存时，可以在构造完全局 KV 后停止处理这些位置。要输出下一 token 的分数，仍需让相应查询走完上半部。论文第 2 页一处写成进入 self-decoder 前退出，按图 2、图 3 和 §2.3 的依赖，应理解为进入 **cross-decoder 前**结束历史缓存构造。[YOCO 图 2，实际第 3 页](readings/You_Only_Cache_Once_Decoder-Decoder_Architectures_for_Language_Models.pdf#page=3) · [图 3 与 §2.3，第 4–5 页](readings/You_Only_Cache_Once_Decoder-Decoder_Architectures_for_Language_Models.pdf#page=4)

把单层的局部状态上界折合为 $C$ 个位置，忽略宽度差异，存量从 $O(TL)$ 改成 $O(T+CL)$。上半部的每层依旧要查询长度为 $T$ 的全局 KV。于是 $T$ 加倍时，长历史的存量和读量仍可能一起上升。

![YOCO 的总体推理显存和百万 token 时的构成](figures/yoco-memory-p10.png)

左图看两个大点之间的红色箭头，右图看紫色 KV 所占高度。论文用 3B 规模的 YOCO-gRet 与带 GQA、Flash-Decoding、融合内核的 Transformer 比，在 H100-80GB 平台上考察 32K 到 1M 长度，末 1024 个 token 作为生成部分。1M 时报告 YOCO **总推理内存**约 12.4 GB，Transformer 为它的约 9.4 倍。图中总量包括权重和中间量，不能据此断言 KV 本身恰好缩小 9.4 倍。紧随的图 8 随规模变化比较的是每 token KV 容量，也不能把 65B 的容量推算当作同场吞吐实测。[YOCO，实际第 9 页 §4.4](readings/You_Only_Cache_Once_Decoder-Decoder_Architectures_for_Language_Models.pdf#page=9) · [第 10 页图 7–8](readings/You_Only_Cache_Once_Decoder-Decoder_Architectures_for_Language_Models.pdf#page=10)

**回到事故。** 如果系统只差并发容量，CLA 的共享或 YOCO 的全局 KV 都有研究价值。若已经有足够空闲显存，瓶颈是每一层要读全部历史，下一步应该问“必须让每一层都查这么远吗”。

## 3. 第二组　先规定可见范围，再决定保留什么

### 3.1 Mistral 7B 的环形缓冲区

滑动窗口注意力（SWA）约定位置 $t$ 只访问 $\max(0,t-W+1)$ 至 $t$，这里把当前位置算入 $W$。已经越界的键值，以后也不会重新进入本层任何查询的可见集合。现在才有理由直接覆盖它们。[Mistral 7B，实际第 2 页 §2](readings/Mistral_7B.pdf#page=2)

![Mistral 图 2 连续三步中环形缓存的覆盖位置](figures/mistral-ring-p03.png)

从第三行读，前四个槽依次装下 The、cat、sat、on，新来的 the 覆盖第 0 槽，再来的 mat 覆盖第 1 槽。以位置编号演示，$i$ 写入 $i\bmod 4$。写完 $0$ 至 $5$，物理顺序为 $[4,5,2,3]$，按时间取出是 $[2,3,4,5]$。掩码和位置编码需要的是逻辑位置。原文第 2 页末写示意窗口为 3，而第 3 页图注和画出的槽数均为 4，这里按图走。[Mistral 7B 图 2，实际第 3 页](readings/Mistral_7B.pdf#page=3)

**长提示有个容易写错的地方。** 若一次填入 4 个新 token 时先把旧 4 个全覆盖，块内第一个查询会丢掉它本来可见的 3 个旧位置。要在旧缓存和新块上共同构造局部因果掩码，等所需读操作都安全结束再复用槽位。这是第 3 页图 3 的分块预填充给实现者的提示。

论文表 1 是 32 层、32 个查询头、8 个 KV 头，窗口 4096，列出的 context_len 为 8192。在假设相同宽度、相同精度、所有层都采用此窗口时，32 Ki 历史最多只留 $4096/32768=1/8$。由层叠传播，第一层位置 4096 读到的信息可以继续传到第二层更晚的位置，论文按每层约 $W$ 的传播距离，估计理论跨度约为 $32\times4096$。严格按本节的含当前位置约定，每层最多向前看 $W-1$ 个旧位置，32 层最多跨 $32\times4095$ 个位置。这是依赖图上的可达范围。能否精确说出第 2 页的重试次数，还需要测。[Mistral 7B 表 1 与图 1，实际第 2 页](readings/Mistral_7B.pdf#page=2)

尤其要分别验证以下两种场景。

1. 模型本来按 SWA 训练，环形存储能否与显式局部掩码给出相同结果？这验证实现。
2. 把一个全注意力模型强行改成相同窗口后，远处原文的抄录和多条款合并是否退化？这检验改模型的代价。窗口比例或理论跨度都不能替代这一对照。

## 4. 第三组　让状态大小与序列长度脱钩

### 4.1 Mamba 如何决定该记住哪一步？

![Mamba 图 2 的固定间隔复制、选择性复制和关联回忆](figures/mamba-copy-p06.png)

左侧有用色块出现在固定位置，一个固定延迟器就能把它们依次送到输出端。右上插入任意多空白，要根据输入内容决定何时写、何时保留。右下是关联回忆，看到之前出现过的线索，需要找回它后面紧跟的内容。订单规则的位置会随日志量变化，固定“回看前 200 行”就有同样的问题。[Mamba 图 2、算法 1–2，实际第 6 页](readings/Mamba_Linear-Time_Sequence_Modeling_with_Selective_State_Spaces.pdf#page=6)

对单个通道先把选择性状态空间模型写成离散递推，$x_t$ 为当前输入，$h_t$ 是长度固定的状态，$y_t$ 是读出。

$$
h_t=\bar A_t h_{t-1}+\bar B_t x_t,\qquad y_t=C_t h_t.
$$

在 Mamba 里，步长 $\Delta_t$、输入系数 $B_t$ 和读出 $C_t$ 由输入产生。连续系统参数 $A$ 在训练后对不同输入保持不变，离散后的 $\bar A_t=\exp(\Delta_t A)$ 仍会变。取一维 $A=-1$，让 $x_t$ 的有效注入量按 $1-e^{-\Delta_t}$ 缩放。旧状态为 2，新输入为 10。若 $\Delta_t=\ln 2$，两个权重都是一半，新状态为 6。若这一步是无关日志，$\Delta_t$ 近零时保留的主要还是 2。这个标量例子说明步长怎样控制信息流。实际网络有多通道、多维状态、输入相关的读写与局部卷积。[Mamba，实际第 3 页式 1–4](readings/Mamba_Linear-Time_Sequence_Modeling_with_Selective_State_Spaces.pdf#page=3) · [第 6–8 页算法与实现](readings/Mamba_Linear-Time_Sequence_Modeling_with_Selective_State_Spaces.pdf#page=6)

**既然有前后依赖，如何并行预填充？** 时间不变的卷积核难以表示输入相关的系数。但一段序列可以先写成一次仿射变换。令 $f_i(h)=a_i h+b_i$，两步合成后得到 $(a_2a_1,\ a_2 b_1+b_2)$。先合成前两步或后两步不会改变最终函数，因而可以做并行前缀扫描。预填充时所有输入已知，能提前构造每步系数。生成时输入逐个到来，只更新当前状态。论文融合离散化和扫描，让展开的大张量尽量留在片上存储中，训练反向时可重算部分中间量，避免在高带宽显存 HBM 中反复读写。[Mamba，实际第 7 页 §3.3.2](readings/Mamba_Linear-Time_Sequence_Modeling_with_Selective_State_Spaces.pdf#page=7) · [附录 E.5，第 35–36 页](readings/Mamba_Linear-Time_Sequence_Modeling_with_Selective_State_Spaces.pdf#page=35)

![Mamba 图 8 左侧内核运行时间与右侧端到端生成吞吐](figures/mamba-throughput-p15.png)

左图是核心运算耗时，右图才是端到端推理。右图固定 A100 80GB PCIe、2048 token 提示、生成 128 个 token，横轴批量从 1 到 128，每种情况测三次取平均。柱顶 OOM 表示显存不足。作者比较了 1.4B 与 1.3B、6.9B 与 6.7B，其中 6.9B Mamba 未经训练，Transformer 使用 Hugging Face 的标准 GPT-3 架构实现。文中 4–5 倍的吞吐结论包含更大可用批量的贡献，无法直接解释成同等质量、同等批量下单条延迟降到五分之一。[Mamba 图 8，实际第 15 页](readings/Mamba_Linear-Time_Sequence_Modeling_with_Selective_State_Spaces.pdf#page=15) · [附录 E.5，实际第 36 页](readings/Mamba_Linear-Time_Sequence_Modeling_with_Selective_State_Spaces.pdf#page=36)

**服务端要换一种复用方式。** 假设先读了规则 A，后面有 5000 行日志，再来一条纠正 A 的规则。完整 KV 可以让查询取回某个旧位置，递推模型只能读累积后的状态。重复使用相同前缀时，可以在边界保存递推状态和卷积所需的短历史，分叉时复制它们。若要回到边界之前某个位置，没有快照就得从更早处重算。固定大小消除了每个位置一份 KV 的增长，没消除精确检索和任意回滚的成本。

### 4.2 Kimi Linear 怎样兼顾状态更新和远处查找？

Kimi Linear 在多数层使用 Kimi Delta Attention（KDA），周期性加入全局 MLA 层。先看 KDA 一个头里保存的矩阵 $S$。把键想成查找方向，值是希望沿该方向读出的内容。作者的更新式可以等价地拆成三步。

$$
\widetilde S=\operatorname{Diag}(\alpha_t)S_{t-1},\qquad
e_t=v_t-\widetilde S^\top k_t,\qquad
S_t=\widetilde S+\beta_t k_t e_t^\top .
$$

$\alpha_t$ 按通道控制忘掉多少，$\beta_t$ 控制写入幅度，$e_t$ 是实际值与已有预测的差。拿 $S=(2,5)^\top$、$\alpha=(1,0.8)^\top$，遗忘后得到 $(2,4)^\top$。新键 $(1,0)^\top$ 的目标是 6，当前却读到 2。若 $\beta=1/2$，第一行增加 2，第二行不变，得到 $(4,4)^\top$。这展示了纠正旧值与无条件累加新值的差异。现实中的键并不总是正交，写一条也可能干扰另一条。[Kimi Linear，实际第 4 页式 1](readings/Kimi_Linear_An_Expressive_Efficient_Attention_Architecture.pdf#page=4) · [第 16 页表 7](readings/Kimi_Linear_An_Expressive_Efficient_Attention_Architecture.pdf#page=16)

更新后，查询 $q_t$ 用 $S_t^\top q_t$ 读出结果。上例若沿第一轴查，读到的是 4。矩阵有 $d_k$ 行、$d_v$ 列，分别对应键和值的维度，每头只需保存 $d_k d_v$ 个状态元素。为了让预填充也能并行，作者先把一块内的更新重写成“旧状态经变换后的贡献 + 这一块的新写入”，跨块递推，块内用带下三角掩码的矩阵运算，防止早期位置读到后写的数据。[Kimi Linear，实际第 4–5 页式 2、9](readings/Kimi_Linear_An_Expressive_Efficient_Attention_Architecture.pdf#page=4)

模型按 3 层 KDA 接 1 层全局 MLA 的节奏配置。KDA 每头维护固定形状的状态，全局层仍保留随长度增长的潜表示。所以“最多节省 75%”可以从长序列时的全局层占比理解，短序列还有固定状态、工作空间等开销。第 8 页表 1 的混合比例消融中，3:1、7:1、15:1 的验证困惑度分别为 5.65、5.70、5.82。把全局层越减越少不能保证质量不变。这一比例在训练架构里确定，服务端不能随时拔掉一层。[Kimi Linear，实际第 6 页图 3](readings/Kimi_Linear_An_Expressive_Efficient_Attention_Architecture.pdf#page=6) · [第 8 页表 1](readings/Kimi_Linear_An_Expressive_Efficient_Attention_Architecture.pdf#page=8)

![Kimi Linear 图 7 同一批量下的预填充延迟与逐 token 延迟](figures/kimi-prefill-decode-p13.png)

这是一次核对宣传数字的好机会。第 12 页说比较基于 48B 设置，层数和注意力头数相同，图 7 固定 batch 为 1。横轴到 1M，左边预填充时延标为 2.9 倍差距，右边每输出 token 耗时（TPOT）标为 2.2 倍。右图比较的对象是全局 MLA、混合 GDN-H 与 Kimi Linear。短上下文三条曲线更接近。[Kimi Linear，实际第 12 页 §5.6](readings/Kimi_Linear_An_Expressive_Efficient_Attention_Architecture.pdf#page=12) · [第 13 页图 7](readings/Kimi_Linear_An_Expressive_Efficient_Attention_Architecture.pdf#page=13)

**同一 PDF 的三处说法需要分开。** 第 16 页谈图 7(b) 时写 2.3 倍，与图上的 2.2 倍略有出入，因此单条解码只取“约两倍”这个量级。第 13 页正文说 6 倍时又引用首页图 1(b)，那里用到释放显存后可增大的批量。第 16 页明确把最高 6.3 倍称为理论收益。给单个开发者承诺响应速度，应看相同批量的 TPOT 分布。给批处理系统做容量计划，再看给定延迟约束下能完成多少请求。[Kimi Linear，实际第 1 页图 1(b)](readings/Kimi_Linear_An_Expressive_Efficient_Attention_Architecture.pdf#page=1) · [第 16 页讨论](readings/Kimi_Linear_An_Expressive_Efficient_Attention_Architecture.pdf#page=16)

## 5. 第四组　由当前问题决定读哪些位置

订单助手刚才找的是退款规则，下一步要找一笔异步入账日志。两次查询关心的证据不同。只保留最近一段很便宜，却会删掉不知道何时再用的旧条款。反过来，先把旧条款保留下来，需要时决定去哪儿读，能节省每步访存，但会引入选择成本。

### 5.1 NSA 为何先压缩、再读原块，还单留一条近邻路径？

![NSA 图 2 的三条并行注意力路径以及右侧的访问掩码](figures/nsa-branches-p03.png)

看左侧输入序列，按同一次“退款重试几次”查询走一遍。压缩分支用滑动的、可学习的块压缩函数生成概要。用查询对概要打分，可以知道哪些区域可能与重试有关。选择分支将这些粗粒度分数映射到候选块，取分数靠前的块，再读未压缩的细节。近邻分支独立看最近一段，让“上面说的这条规则”之类的局部关系有直接路径。右边三个掩码分别画出了三种访问模式。[NSA 图 2，实际第 3 页](readings/Native_Sparse_Attention_Hardware-Aligned_and_Natively_Trainable_Sparse_Attention.pdf#page=3) · [第 6–8 页 §3.2–3.3](readings/Native_Sparse_Attention_Hardware-Aligned_and_Natively_Trainable_Sparse_Attention.pdf#page=6)

三支使用各自的键和值，各自产生注意力输出 $o_c$。输入经小网络和 sigmoid 生成各分支的门 $g_c$，最终 $o=\sum_c g_c o_c$。各门无须加起来等于 1。允许局部分支承担局部任务，压缩和选择分支才有机会学会发现更远的依赖。该架构在训练时就面对这种注意力模式。直接给一个稠密模型换掩码，会让它突然依赖从未训练过的选择器。

**最难的地方是让少算真正变成少读。** 同一 KV 组里有四个查询头，历史分成 A、B、C、D 四块。若每头挑一块，恰好四头各挑不同的块，算术上只剩四分之一的配对，但 KV 并集覆盖全部四块。NSA 将同组查询头的块重要性聚合后选共同的块，让连续的 KV 能被组内的头复用。代价是某个头独自关心的稀有线索可能被另外几个头淹没。那条只出现一次的退款例外正适合拿来检验。[NSA，实际第 4 页 §2.1](readings/Native_Sparse_Attention_Hardware-Aligned_and_Natively_Trainable_Sparse_Attention.pdf#page=4) · [第 7 页式 9–10、第 8–9 页内核设计](readings/Native_Sparse_Attention_Hardware-Aligned_and_Natively_Trainable_Sparse_Attention.pdf#page=7)

![NSA 图 6 在 8K 到 64K 的前向和反向内核耗时](figures/nsa-kernel-p13.png)

横轴是长度，蓝柱为 Triton 版 FlashAttention-2，另一根柱子把稀疏选择内核与压缩和窗口部分叠起来。8 张 A100、4 个 KV 组、每组 16 个查询头，查询/键维度 192，值维度 128。64K 时报告前向 9.0 倍、反向 6.0 倍，8K 时分别为 2.1、1.1 倍。后面的 **11.6 倍属于另一种证据**。[NSA 图 6，实际第 13 页](readings/Native_Sparse_Attention_Hardware-Aligned_and_Natively_Trainable_Sparse_Attention.pdf#page=13)

第 14 页表 4 估算解码时的访问量。块长 32、步长 16，64 Ki 历史对应约 4096 个压缩条目。另读 16 个 64-token 原块和 512 个近邻位置，共约 $4096+1024+512=5632$ 个等价位置。$65536/5632\approx11.6$。表头标为 Expected Speedup，前提是读取主导、耗时近似按访问量缩放。不能把这个估计写成实测端到端解码加速。未选的原块下一步仍可能被访问，保存原块及压缩状态也要空间。[NSA 表 4，实际第 14 页](readings/Native_Sparse_Attention_Hardware-Aligned_and_Natively_Trainable_Sparse_Attention.pdf#page=14)

### 5.2 MoBA 的路由器不需要训练参数，代价在哪里？

![MoBA 图 1 由查询、历史块均值选出要参与注意力的块](figures/moba-route-p03.png)

左图两个查询经过同一套路由规则，却能走到不同历史块。右图由键按块取均值得到门控代表，结合查询打分，再将选中的块送到变长注意力内核。对已完成的历史块 $B_j$，分数为 $q^\top\bar k_j$，$\bar k_j$ 是块内键向量的均值。当前块强制入选，块内仍做因果掩码，未来块被屏蔽。当前块若也先算全块均值并用于路由，未来信息就可能通过选择结果泄露。[MoBA 图 1，实际第 3 页](readings/MoBA_Mixture_of_Block_Attention_for_Long-Context_LLMs.pdf#page=3) · [第 4–6 页算法 1 与脚注 3](readings/MoBA_Mixture_of_Block_Attention_for_Long-Context_LLMs.pdf#page=4)

**把一次失败算出来。** 令查询是标量 1。已结束的块 A 含键 $[10,-10]$，B 含 $[2,2]$。若除当前块外只许再读一块，路由分数 0 和 2 使它挑了 B。全注意力原本会给 A 的第一个位置很大权重。减小块长能减少均值掩盖的情况，却增加候选数与路由开销。当一行异常码决定答案时，均值能否代表它，比稀疏比例更值得先验证。

**两个块的输出也不能简单平均。** 设历史块有两个得分均为 0、值均为 0 的 token。当前块仅有一个可见 token，得分为 0、值为 9。三个位置共同归一化得到 3。分开归一化后两个块等权平均却是 4.5。对每个块要保留归一化因子 $Z_j=\sum_{i\in B_j}e^{s_i}$，再按 $Z_j/\sum_r Z_r$ 合并块输出。实现用在线 softmax 处理减最大值后的数值尺度。NSA 的三支是独立注意力加学习到的门，MoBA 的分块实现要恢复选中集合内的联合 softmax。[MoBA，实际第 5 页算法 1 第 10–16 行](readings/MoBA_Mixture_of_Block_Attention_for_Long-Context_LLMs.pdf#page=5)

论文比较两种 Llama-8B-1M 模型的**注意力层前向时间**。1M 预填充最高 6.5 倍。另一个长度扩展实验固定 64 块、top-3，块长随上下文增大，10M 测试把张量并行扩到查询头级别，报告 16 倍。$1-3/64\approx95.31\%$ 是按块数计算的名义稀疏度。不要把第 6 页另一组最高 75% 稀疏度下的验证损失差约在 $10^{-3}$ 内，直接嫁接到这项 10M 测速上。更不能把注意力层的 16 倍当成整个助手运行快了 16 倍。[MoBA，第 5 页图 2 与第 6 页缩放实验](readings/MoBA_Mixture_of_Block_Attention_for_Long-Context_LLMs.pdf#page=5) · [第 10 页 §3.4](readings/MoBA_Mixture_of_Block_Attention_for_Long-Context_LLMs.pdf#page=10)

### 5.3 DeepSeek-V3.2 先把稠密模型训练成会选 token 的模型

![DeepSeek-V3.2 图 2 中独立的索引路径和主注意力路径](figures/dsa-indexer-p04.png)

图上右边的绿色支路先决定读谁，左边主分支处理被选中的潜表示。DSA（DeepSeek Sparse Attention）的轻量索引器给每个历史位置 $s$ 留一个共享的索引键。当前 token $t$ 产生多个小查询和相应权重。索引分数为

$$
I_{t,s}=\sum_j w_{t,j}\operatorname{ReLU}\left((q^I_{t,j})^\top k_s^I\right).
$$

对历史位置做 top-$k$，再把这些位置的主 KV 交给 MLA。索引器打分只负责筛选，主注意力仍要自己计算精细权重。一次检索漏掉关键规则后，主注意力不会因为更强就能把那条未读的原文找回来。[DeepSeek-V3.2，实际第 3 页式 1–2](readings/DeepSeek-V3.2_Pushing_the_Frontier_of_Open_Large_Language_Models.pdf#page=3) · [第 4 页图 2](readings/DeepSeek-V3.2_Pushing_the_Frontier_of_Open_Large_Language_Models.pdf#page=4)

**索引器从哪儿学？** 作者从 DeepSeek-V3.1-Terminus 延续训练。前 1000 步冻结主模型，仍做稠密注意力，把各头注意力聚合、归一化后作为教师分布，用 KL 散度训练索引器。随后每个查询选 2048 个键值位置，再训练 15000 步。对齐损失改在已选集合内计算，索引器输入断开梯度，主体用语言模型损失，索引器用对齐损失。这样避免要求梯度直接穿过离散的 top-$k$。两阶段用量分别约 21 亿和 9437 亿个 token，已有检查点也不等于可以免训练地开这个功能。若只从零开始训练已选集合，就没有完整分布告诉早期索引器它漏掉了谁。[DeepSeek-V3.2，实际第 4 页式 3–4](readings/DeepSeek-V3.2_Pushing_the_Frontier_of_Open_Large_Language_Models.pdf#page=4)

**把索引本身算进去。** 设主缓存每位置 $m$ 字节，索引另占 $a$ 字节，一层原来每步读 $Tm$。现在常驻 $T(m+a)$，理想顺序访问下每步约读 $Ta+\min(T,k)m$。以教学假设 $a=m/5,T=131072,k=2048$ 代入，存量增加 20%，每步读量约是原来的 $0.2+1/64$，比值约 4.64。这解释了官网导读中量级的来历，不能用来代替实测。$T$ 再增大，光是扫描索引就让这组假设下的比值趋近于 5。若每个输入位置都要索引此前所有位置，整段预填充的索引计算仍有二次项。[官网导读](../site/readings/nov-16.html) · [DeepSeek-V3.2，实际第 5 页 §2.3](readings/DeepSeek-V3.2_Pushing_the_Frontier_of_Open_Large_Language_Models.pdf#page=5)

![H800 集群中 DeepSeek-V3.1-Terminus 与 V3.2 的预填充和解码成本曲线](figures/dsa-cost-p06.png)

横轴为 token 在序列中的位置，纵轴为每百万 token 成本，两幅图的纵轴范围不同。作者按部署基准、每 GPU 小时 2 美元的假设折算。在靠近 128K 处，橙色 V3.2 解码成本曲线比蓝色对照平得多。短序列预填充另有掩码 MHA 实现。这里是特定 H800 集群的估算成本，不能拿曲线高度反推每个 KV 条目占几字节，也不能直接当作面向用户的 API 报价。[DeepSeek-V3.2 图 3，实际第 6 页](readings/DeepSeek-V3.2_Pushing_the_Frontier_of_Open_Large_Language_Models.pdf#page=6)

### 5.4 DeepSeek-V4 把索引要查的候选也压短

继续问一步。索引器查一百万条候选仍然很贵，如果先把候选压成二十五万条，目录和主历史都可以缩短。但压缩后还能读到原来的那行退款规则吗？

![DeepSeek-V4 图 3 的 CSA 压缩、索引挑选和本地窗口](figures/csa-compress-p09.png)

左下输入进入压缩器。右侧索引分支给压缩条目打分，选中的摘要和最左边的未压缩局部窗口一起进入核心注意力。以 V4-Pro 为例，CSA（Compressed Sparse Attention）每推进 4 个位置形成一个摘要。它会用相邻两组各 4 个位置的投影，在每个特征维度分别归一化权重，再做加权和。因而相邻摘要的来源有重叠。**压缩步长为 4，与每个摘要只看 4 个原位置是两回事。** 首组缺失的历史还需屏蔽。压缩后挑最多 1024 个条目，不再像 NSA 选择分支那样回去读选中区域的原始块。[DeepSeek-V4 图 3，实际第 9 页](readings/DeepSeek-V4_Towards_Highly_Efficient_Million-Token_Context_Intelligence.pdf#page=9) · [第 10 页式 9–12](readings/DeepSeek-V4_Towards_Highly_Efficient_Million-Token_Context_Intelligence.pdf#page=10) · [第 25 页 Pro 配置](readings/DeepSeek-V4_Towards_Highly_Efficient_Million-Token_Context_Intelligence.pdf#page=25)

HCA（Heavily Compressed Attention）走另一条路，每 128 个位置压成一条，再在这些摘要上做稠密注意力。两种层都补一条最近 128 个 token 的未压缩窗口。查询只能访问已完成且在它之前的压缩块，当前未完成块里的细节靠本地窗口传递。以恰好有 1048576 个已完成历史位置估算，CSA 主摘要约 262144 条，要先扫索引再取 1024 条，HCA 主摘要只有 8192 条，可以全读。两者都要另算窗口和状态。Flash 的前两层是纯滑窗，Pro 的前两层是 HCA，此后才交错使用 CSA 和 HCA。[DeepSeek-V4，实际第 11–13 页](readings/DeepSeek-V4_Towards_Highly_Efficient_Million-Token_Context_Intelligence.pdf#page=11) · [第 24–25 页](readings/DeepSeek-V4_Towards_Highly_Efficient_Million-Token_Context_Intelligence.pdf#page=24)

![V4 图 6 的请求级状态与按块组织的压缩缓存](figures/deepseek-cache-layout-p22.png)

左边按请求保存滑窗和未凑齐压缩组的状态。右边长期块里，同样一段原文在不同层对应不同数量的摘要，CSA 还要留索引键。实现前缀复用时，若只复制了右边的完整块，漏掉边界处未压缩的状态，接下来的摘要就会不同。可以在压缩组的前一位、边界和后一位分别截断，用一次性预填充与分段恢复的后续 logits 做对照。[DeepSeek-V4 图 6，实际第 22–23 页](readings/DeepSeek-V4_Towards_Highly_Efficient_Million-Token_Context_Intelligence.pdf#page=22)

论文在 1M 上下文下报告，V4-Pro 的单 token 推理量按等效 FP8 FLOPs 计约为 V3.2 的 27%，KV 约为其 10%。这是两代模型的整体比较，涉及层结构、维度和实现，无法单独归因给 top-$k$。在第 39 页表 7 中，Pro 的 MRCR 1M（MMR）指标由 Non-Think 的 44.7 到 Max 的 83.5，同一架构更换推理模式也会变。选型时应让对照使用可比的推理预算，并专门构造“摘要相似、关键数字不同”的输入。[DeepSeek-V4，实际第 5 页](readings/DeepSeek-V4_Towards_Highly_Efficient_Million-Token_Context_Intelligence.pdf#page=5) · [第 39 页表 7](readings/DeepSeek-V4_Towards_Highly_Efficient_Million-Token_Context_Intelligence.pdf#page=39)

### 5.5 The Sparse Frontier 怎样设计一组能让方法失败的题？

前四篇都在设计架构。最后这篇换了实验问题。已经有一个训练好的模型，能否只改变推理时看哪些位置？如果只测“找到这条退款规则”，大概会高估收益。把问题换成“对照每个版本，列出**所有没限定次数**的分支”，模型可能漏掉一条过期但仍在执行的补偿路径。

作者固定推理引擎 vLLM 和 BF16 精度，考察 Qwen 2.5（7B 到 72B）、Llama 3.1（8B、70B）、Gemma 3（4B 到 27B）的指令模型。前两家改所有层，Gemma 3 原有的局部窗口层不动，只改全局层。要区分两个阶段。[The Sparse Frontier，实际第 5–6 页表 1、2](readings/The_Sparse_Frontier_Sparse_Attention_Trade-offs_in_Transformer_LLMs.pdf#page=5)

* 预填充时，Vertical-Slash 找一批重要的列和斜线，可以理解为许多查询都依赖的固定位置和特定相对距离。FlexPrefill 通过阈值调预算。Block-Sparse 以块为单位分配工作。
* 解码时，SnapKV 淘汰一部分历史 token，Ada-SnapKV 允许不同头用不同预算。两者都可能把下一轮问题恰好需要的证据提前丢掉。Quest 保留全量缓存，每步再选择页。这会多留一条找回过去的路径，同时失去淘汰带来的容量节省。

![九项任务中预填充和解码各三种方法随预算改变的表现](figures/sparsity-by-task-p08.png)

按行读这幅图。左边是预填充，右边是解码，纵轴越高越好，任务间的刻度不同。横轴最左的 0 代表零稀疏的稠密基线，后面的分数表示**留下的预算比例**，往右读得越来越少。每个点汇总三个模型家族、16k、32k 和 64k 的结果，误差棒是标准误。[The Sparse Frontier 图 3，实际第 8 页](readings/The_Sparse_Frontier_Sparse_Attention_Trade-offs_in_Transformer_LLMs.pdf#page=8)

* 最上面三个单问答任务，在 $1/20$ 预算下仍相当平稳。向下移到 Story Retrieval，针对一篇故事问 16 个事实，右图的统一淘汰曲线已经明显下降。Quest 在这个任务上占优，换成干扰键值对里找四个值的 Ruler NIAH，页粒度却会输给更细的 Ada-SnapKV。
* 再看后四行。统计最高频的词或找出没有购买记录的章节，难在**需要处理的信息量大**（scope）。沿变量赋值链反查或还原跨章节的先后关系，难在**下一条必要信息不好定位**（dispersion）。即使只需少量证据，第一跳找到之前也可能不知道第二跳该去哪里。订单服务的全量排查和跨服务追踪恰好对应这两种难点。

![三种长度在不同预算下的相对误差](figures/sparsity-by-length-p09.png)

沿最右端竖着看，16k、32k、64k 在 $1/20$ 预算下，相对误差约为 0.33、0.26、0.20。这里算的是 $(\bar p_{\rm dense}-\bar p_{\rm sparse})/\bar p_{\rm dense}$，$\bar p$ 表示平均成绩。再沿纵轴 0.20 附近横着看，三种长度分别需要约 $1/10,1/15,1/20$。按 16,000、32,000、64,000 粗估，预算其实从 1600 变成约 2133 再到 3200。长度翻倍后沿用原来的 1600 个位置，32k 已经会落到误差 0.26 的点。[The Sparse Frontier 图 4 与 §4.3，实际第 9 页](readings/The_Sparse_Frontier_Sparse_Attention_Trade-offs_in_Transformer_LLMs.pdf#page=9)

**两处外推风险。** [官网短评](../site/readings/nov-16.html)提到 7B 在 16k 到 128k 间可用的解码压缩倍数。图 4 合并了任务、方法、模型，主图只到 64k，不能从这里推出那个单模型结论。归档 v3 的附录还发现，按模型大小分组的平均曲线大量重叠，细分任务后才看出差异。其次，这六种都是免训练方法，不能把曲线当成 NSA、MoBA 或 DeepSeek 的准确率保证。[第 25–26 页 §D.4、图 20–21](readings/The_Sparse_Frontier_Sparse_Attention_Trade-offs_in_Transformer_LLMs.pdf#page=25)

## 6. 回到订单服务，怎样找出值得做的改动？

先区分控制权。维护模型服务时，如果权重不能变，可以调整调度和物理分页，可以测试与模型语义兼容的优化。如果要做有损淘汰，就得把验证质量的成本也算进去。用 GQA 替换 MHA、用 CLA 跨层共享、从稠密层换到递推层通常要选另一份权重或重新训练。没有训练预算时，比较的是可部署的完整模型及其实现。

| 先看到的现象 | 先做一个能排除其他原因的检查 | 哪个结果值得继续追？ |
|---|---|---|
| 长请求进不去 | 固定模型和精度，每增加 1024 个位置，记录已用 KV 块、预留块和额外索引 | 斜率接近理论值且已满，比较 GQA、MLA 或层共享。空块很多却拒绝，查预留、碎片和调度 |
| 首 token 慢 | 首 token 延迟（TTFT）分解成排队和预填充时间，固定前缀命中率，扫描输入长度 | 预填充本身随长度快速增长，测局部、稀疏或分块递推。排队长，先做请求分流和批量调度对照 |
| 生成慢 | 固定批量，逐步增加历史长度，分开看中位数、p95、p99 的每 token 耗时以及显存读量 | 如果选中块少了而读量没降，查按头取块的并集和重复加载。读量降了但耗时不变，查选择、跨卡通信、解压及小矩阵效率 |
| 新版本漏答案 | 同一文本做单问、连续追问、全量排查和跨段推导，轮换证据位置，加入相似的过期配置 | 只在长程任务失败，能切回稠密时先恢复全读。若有确定的证据位置，再强制保留该块，对比“没有找到”和“找到了也没用对” |
| 断点续写错位 | 从共同前缀分出两条不同的续写，对照从头运行的下一步分数 | 错误集中在环形回绕、压缩组末尾或分支撤回时，查位置号、未完成的摘要、共享块写入和递推状态快照 |

**设计一个公平的上线对照。** 下面是待测方案。先固定同一批提示、输出长度上限、采样策略、KV 精度、设备、并行度和调度器。对实现变更，验证短序列的逐步分数和掩码。对架构变更，控制模型和训练预算，无法匹配的参数、训练量和推理模式单独列出。基线用已经优化的稠密内核，另设一个满足相同显存上限的可用配置。再分三轮施压。

1. **上下文翻倍。** 保持并发不变，完整 KV 的 $S$ 与 $R$ 约翻倍，稠密预填充里所有位置两两交互的计算量约变四倍。固定窗口饱和后，单步不再增长。固定 top-$k$ 仍要算随候选增长的索引和路由。
2. **模型变大。** 参数翻倍可能只扩了前馈层，这时 KV 公式没变，空闲显存却变少。若层数翻倍且其余相同，完整 KV 也翻倍。应记录模型形状、每卡分片和有无重复存储。
3. **到达速率翻倍。** 一条请求的公式没变，服务器同时持有的活跃历史和队列却会变。回放长短请求混合及突发流量。比较满足时限且答对的请求数、尾延迟和峰值显存。固定时间窗口内，用 GPU 小时乘单价，除以合格回答数，得出每次有效回答成本。合格数为零的配置直接淘汰。补测另一种带宽或互连的设备，找出性能结论反转的区间。

## 7. 在 CPU 上复算三个容易错的地方

在本课目录运行 `python3 examples/kv_budget.py`。仅用 Python 标准库。[源码](examples/kv_budget.py) · [运行命令、环境、完整输出和校验值](examples/RUN.json)

* `cost` 把独立缓存份数和使用层数分开。在已执行的例子里，GQA8 常驻 4,294,967,296 字节，跨两层共享后变为 2,147,483,648 字节，两者每步逻辑读量仍为 4,294,967,296 字节。若只读 2048 个位置却保留所有历史，读量降到 268,435,456 字节，常驻量仍为 4 GiB。
* `ring(4, 6)` 按时间返回 `[2, 3, 4, 5]`。程序还检查恰好填满、尚未填满和绕回多次。
* `weighted_value` 演示两个块为何需要一起归一化。联合结果为 3，两个块等权平均为 4.5。把两个块长度改成一样，若各块分数不同，分母仍可能不同。

上述断言已在 Python 3.11.10 运行通过。这里只核对整数、索引和标量计算，没有测 GPU 带宽、跑模型或复现论文的训练与服务实验。

## 8. 带去讨论课的发言

[官方讨论要求](../site/discussion.html)要求每个人提前读论文，带来至少一点质疑和一个自己会换用的做法。报告自愿参加。可以先扫每篇的问题、图和结论，再给指定篇目画出一次请求，标出最依赖的假设。准备报告的那篇，再自己推一次数量级，试着让结论失败。

**一份可以被反驳的意见。** 我相信 CLA 减少容量，但怀疑它能缩短单用户的解码时间。第 1 节里按层读的字节数没有变。我会在固定 batch 和固定显存上限下分别测一次，记录真实的显存读量。如果后一层能复用片上数据，就要修正“每层都要从显存重新搬运”的假设。即便读取流量持平，省去部分 K、V 投影也可能缩短时间。反过来，即使单用户没有加速，只要同一时限内能接待更多用户，容量优化仍有价值。

按官网双论文场次的约 20 分钟建议，以 CLA 为例，实际安排由老师确认。

* **5 分钟讲问题。** 用第 17 个会话被拒的例子说明长历史和高并发怎样撞上容量上限。先给出少设 KV 头这个已有做法及其质量代价。
* **8 分钟走设计。** 用第 2.4 节原图跟踪相邻两层，解释后一层怎样使用自己的查询。让听众分别写出容量和逻辑读量。
* **5 分钟查证据。** 对照论文的同头宽和同缓存预算两组结果，说明困惑度与端到端服务指标各能回答什么。展示尚缺的服务测量。
* **2 分钟交给全班。** 如果只允许改变缓存布局，你能保留设计中的哪一部分？一台带宽更高的机器会让哪项收益缩水？如果服务必须准确追溯每次规则修改，会让什么任务决定预算？

## 9. 自测与参考答案

1. 第 1 节还剩 8 GiB 空间，能给两条 32 Ki 历史各追加 1024 个位置吗？假设两条历史本身已经计入已用空间。
2. 32 个查询头配 8 组 KV，每组 4 个查询各选 16 个不相交的块。该组按 16 个块预算带宽，对吗？
3. MLA 的位置键为什么还要另存？如果只算 512 个元素，低估了多少？
4. CLA 和 YOCO 都有跨层共享，为什么不能直接给 CLA 加一个预填充提前退出开关？
5. 四槽环形缓冲已经写过位置 0 到 5，接下来写 6。被覆盖的逻辑位置是谁？位置编码用哪个编号？
6. KDA 有固定大小的状态，为什么 Kimi Linear 在长请求上仍可能耗尽显存？
7. NSA 的门、MoBA 的块合并、DSA 的索引分数都带权重，能否把它们当作同一种注意力概率？
8. 64k 时只读 $1/20$，改成 128k 时保留相同数量的位置，能否沿用图 4 的误差？
9. 某内核快了 4 倍。它原来占每步耗时的 40%，其他耗时不变。总加速会有多少？哪些机制会让这个估计偏乐观？

**参考答案**

1. 按 GQA8，每条新增 $1024\times128$ KiB，即 128 MiB，两条共 256 MiB。理想上可以。若两条都是新进来的请求，单是历史就占满 8 GiB，还要再给增长留空间。
2. 不对。四个集合的并集有 64 个块。若强制同组选相同块，读取才有机会降到 16 个块，同时要验证不同查询头是否失去各自要找的证据。
3. 旋转随位置变化，普通的固定矩阵合并无法直接保留这部分依赖。V2 另存 64 个元素，按真实总量 576 计，漏算了约 11.1%，与每个元素占几字节无关。
4. CLA 的后续缓存仍由更深层的隐藏状态产生，跳过中间计算可能无法生成它。YOCO 把整段共享记忆的来源放在下半部，上半部读这份记忆，依赖关系不同。
5. $6\bmod4=2$，槽 2 里原来是位置 2。新 token 的逻辑位置是 6。若仍有其他分支要读旧槽，需要独立副本或可恢复的状态。
6. KDA 的递推状态固定，全局 MLA 层的历史仍随长度增长。还要计入每条并发请求的状态、临时缓冲及可能的前缀快照。
7. 不能。NSA 用独立门调三种分支输出，MoBA 需要恢复选中 token 的共同 softmax，DSA 的索引器先提名位置，主注意力再给这些位置算权重。
8. 不能。预算比例约变为 $1/40$，长度和该比例都超出了这幅图的主比较范围。还要重新测目标任务、模型和阶段。
9. 新时间是原来的 $0.6+0.4/4=0.7$，总加速约 $1/0.7=1.43$ 倍。若新增路由、索引读取、分散搬运或跨卡同步，实际收益还会更小。

## 10. 本地阅读版本

下表沿官网分组排序。链接指向本次使用的本地全文。图表截自各自 PDF，正文标出的页数均从文件首页起算。理论算例、订单服务故障与压测设计为教学补充。原文下载入口和网页见[来源索引](SOURCES.md)。

| 分组 | 阅读简称 | 本地 arXiv 版本 | PDF 总页数 |
|---|---|---|---:|
| 一，共享或压缩 | [MQA](readings/Fast_Transformer_Decoding_One_Write-Head_is_All_You_Need.pdf) | arXiv:1911.02150v1 | 9 |
| 一，共享或压缩 | [GQA](readings/GQA_Training_Generalized_Multi-Query_Transformer_Models_from_Multi-Head_Checkpoints.pdf) | arXiv:2305.13245v3 | 7 |
| 一，共享或压缩 | [MLA](readings/DeepSeek-V2_A_Strong_Economical_and_Efficient_Mixture-of-Experts_Language_Model.pdf) | arXiv:2405.04434v5 | 52 |
| 一，共享或压缩 | [CLA](readings/Reducing_Transformer_Key-Value_Cache_Size_with_Cross-Layer_Attention.pdf) | arXiv:2405.12981v1 | 16 |
| 一，共享或压缩 | [YOCO](readings/You_Only_Cache_Once_Decoder-Decoder_Architectures_for_Language_Models.pdf) | arXiv:2405.05254v2 | 20 |
| 二，局部窗口 | [SWA](readings/Mistral_7B.pdf) | arXiv:2310.06825v1 | 9 |
| 三，递推状态 | [Mamba](readings/Mamba_Linear-Time_Sequence_Modeling_with_Selective_State_Spaces.pdf) | arXiv:2312.00752v2 | 36 |
| 三，递推状态 | [Kimi Linear](readings/Kimi_Linear_An_Expressive_Efficient_Attention_Architecture.pdf) | arXiv:2510.26692v2 | 28 |
| 四，稀疏访问 | [NSA](readings/Native_Sparse_Attention_Hardware-Aligned_and_Natively_Trainable_Sparse_Attention.pdf) | arXiv:2502.11089v2 | 25 |
| 四，稀疏访问 | [MoBA](readings/MoBA_Mixture_of_Block_Attention_for_Long-Context_LLMs.pdf) | arXiv:2502.13189v1 | 15 |
| 四，稀疏访问 | [DeepSeek-V3.2](readings/DeepSeek-V3.2_Pushing_the_Frontier_of_Open_Large_Language_Models.pdf) | arXiv:2512.02556v1 | 23 |
| 四，稀疏访问 | [DeepSeek-V4](readings/DeepSeek-V4_Towards_Highly_Efficient_Million-Token_Context_Intelligence.pdf) | arXiv:2606.19348v1 | 58 |
| 四，稀疏访问 | [sparse frontier](readings/The_Sparse_Frontier_Sparse_Attention_Trade-offs_in_Transformer_LLMs.pdf) | arXiv:2504.17768v3 | 35 |
