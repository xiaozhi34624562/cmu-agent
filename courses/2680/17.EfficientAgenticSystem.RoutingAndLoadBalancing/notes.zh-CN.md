# 给 Agent 提供系统服务：路由、调度、前缀缓存与沙箱

Harvard CS2680 · 2026-12-02 · Juncheng Yang。官网课题为 *Systems for agents: routing, scheduling, prefix caching, and sandboxes*，讲义封面为 *Systems for Agents*。本文按 PDF 第 1 页起数。全篇共 59 页，末两页页脚分别印为 59 和 60。开头的海报安排留在原讲义，提纲提到延续量化，本份 PDF 的技术正文从 Agent 服务展开。指定阅读网页中的选目来自教师，“Why read it”是辅助导读，下面的实验数字回到作者原文核对。[课程讲义](14_agent_serving.pdf) · [官方阅读](../site/readings/dec-02.html) · [本课来源](SOURCES.md)

## 1. 为什么把一次模型请求跑快，还不够

假设一个代码 Agent 要修复报表程序中对空日期的处理。它先定位代码，读两个文件，再改一处逻辑、跑测试、读结果并生成说明。各轮都由同一个任务驱动。第一轮带系统指令和任务。第二轮还带工具调用及返回。到测试阶段，新增输入可能只有一段日志，历史已经积累了几万 token。工具运行时 GPU 可以继续服务别的请求，代码工作区却要保留。

一个只收独立请求的服务通常看到的是不同时间进来的几个长提示。它不知道哪些请求在等同一份测试结果，哪个短任务只剩最后一轮，也不知道现在看起来最旧的一份缓存下一秒就会用上。讲义第 4–9 页用四个变化引出后面四个决策。[讲义第 4–9 页](14_agent_serving.pdf#page=4)

| Agent 的运行特征 | 服务层要决定什么 | 决策错了会看到什么 |
|---|---|---|
| 每轮重送大部分历史 | 把续轮送去哪个有 KV 的副本，是否值得为它排队 | 空闲副本多，系统仍反复预填充旧历史 |
| 生成与工具执行交替 | 等待中的程序何时返回队列，新的任务何时能进入 | 短任务最后一轮被堵，或者在途任务都很久不完成 |
| 调用有依赖，会分叉和合流 | 哪个就绪节点决定交付时间 | GPU 先把不在关键路径上的工作跑完，用户仍在等 |
| 文件、进程和依赖位于 GPU 之外 | 工作区与执行环境要保留、收回还是预热 | GPU 指标正常，工具启动或环境恢复却吃掉大部分时间 |

![一次 Agent 轮次内的四个系统决策](figures/lecture-p05-turn-decisions.png)

**读图。** 顺着箭头走一轮。路由选执行位置，调度定运行顺序，缓存决定续轮要补算多少历史，工具在沙箱执行。工具结果回到同一个任务，下一轮会重新经过这些决策。图中按层排列，具体平台可以将部分环节并行做。[讲义，实际 PDF 第 5 页](14_agent_serving.pdf#page=5)

**TTFT** 从请求进入到首个输出 token 出现，通常包括排队、未命中输入的预填充，以及实际系统中的传输等开销。**TPOT** 观察首 token 之后每个输出 token 的平均生成时间。**任务耗时** 从 Agent 接单到交付，包含多轮模型服务、工具、沙箱、编排等待和验证。对照实验还会看吞吐和 **goodput**。后者只数满足指定延迟约束或完成条件的任务，使用时要给出确切定义。一次调用的 TTFT 更低，任务耗时仍可能被同步排队或依赖工具主导。[讲义，第 11、21–22、43 页](14_agent_serving.pdf#page=11) · [LMetric，论文 §1](references/Simple_Is_Better_Multiplication_May_Be_All_You_Need_for_LLM_Request_Scheduling.pdf#page=2)

**阅读补充。** *Agentic AI Workload Characteristics* 的研究在 ReAct 式执行中分别测 LLM 和工具，比较不同模型及基准。图 8 显示有效上下文缓存让绝大部分历史输入得以复用，图 9 接着看预填充和解码用时。有效复用时，解码可主导模型执行。若缓存压力使历史经常丢失，预填充的占比可能重新上升。先按任务类型测输入 token、命中 token、生成长度、工具空档和任务耗时，再决定扩预填充节点还是保护缓存。[Agentic AI Workload Characteristics，图 8–9](readings/Agentic_AI_Workload_Characteristics.pdf#page=7)

## 2. 路由：省一次历史重算，值得多排多久

### 2.1 同模型副本：比较等待、重算和搬运

模型的自回归生成会保留每层注意力里的 key/value 张量，简称 KV。相同模型及兼容的执行配置下，**实际分词序列相同的前缀**可以直接重用 KV。对报表任务，A 副本保有前 30,000 个 token，续轮再附上 2,000 token 的测试结果。去 A 只需对这 2,000 token 计算新的 KV。去没有缓存的 B 要从头处理 32,000 token。A 若已经堆了许多任务，排队时间可能抵消这项节省。系统还要看是否能从别处取回 KV、队列数据的时效，以及搬运占用的网络或内存带宽。[讲义，第 6、11–12 页](14_agent_serving.pdf#page=6)

![所有热门前缀请求集中到一个副本与分流到多个副本的对照](figures/lecture-p12-cache-affinity.png)

**读图。** 左边红色请求集中到实例 1，命中多却形成长队。右边三个实例分摊负载，各自要付一次前缀计算并保留副本。两边把不同的成本付在队列、GPU 计算和显存上。[讲义，实际 PDF 第 12 页](14_agent_serving.pdf#page=12)

**教学算例。** 假设 A 排队 210 ms、补算 40 ms，B 排队 30 ms、重算 160 ms。忽略其他相同开销时，A 首 token 约 250 ms，B 约 190 ms。如果 A 的排队降为 100 ms，A 约 140 ms，选择就反过来。若首 token 目标为 200 ms，第一组数据下只有 B 符合。数字用于手算。真实预填充时间受上下文长度、硬件、同批请求和内核影响。

### 2.2 逐请求的三种折中

**Preble 先判断前缀是否足够长。** 全局前缀树追踪哪些 GPU 有哪些 token。对一个新请求，找到最长匹配的 GPU。完整提示 8,000 token，若该处命中 6,000、只缺 2,000，倾向在这里利用已有结果。有多个同样长的命中时，论文会比较负载。若只命中 1,000、缺 7,000，就探索其他 GPU，比较负载、缓存逐出和预填充代价。GPU 内部再按命中比例分组调度。论文在多种工作负载和 2–8 GPU 规模上，与其分布式 SGLang 基线对比报告平均请求时延改善 1.5–14.5 倍、p99 改善 2–10 倍。范围来自不同设置。[讲义，第 14 页](14_agent_serving.pdf#page=14) · [Preble，本地论文 §3–4](readings/Preble_Efficient_Distributed_Prompt_Scheduling_for_LLM_Serving.pdf#page=5)

**LMetric 把预填充和解码信号相乘。** $P_i$ 表示将请求路由到实例 $i$ 后要预填充的 token 工作量，论文还把原先已排队的待预填充算进去。$B_i$ 是该实例的当前批大小，作为解码负载的近似。选 $P_i B_i$ 最小者。乘积是排序分数，单位并非毫秒。讲义的 4,000-token 示例中，实例 1 命中后 $P_1=500$、$B_1=40$，得 20,000。实例 2 不命中，$P_2=4{,}000$、$B_2=4$，得 16,000，选 2。若实例 1 的批大小变成 20，分数降到 10,000，改选 1。在其他数字固定时，$B_1=32$ 是平手。[讲义，第 15 页](14_agent_serving.pdf#page=15) · [LMetric，论文 §5.1](references/Simple_Is_Better_Multiplication_May_Be_All_You_Need_for_LLM_Request_Scheduling.pdf#page=10)

![LMetric 在不同前缀命中和批大小下选副本的原始算例](figures/lecture-p15-lmetric-scores.png)

**读图。** 先看两行各自的 $P$ 和 $B$，再看两者乘积。少算 3,500 个 token 仍可能输给更轻的解码批。两个量的定义和统计时点保持一致，这个手算才代表该排序器的决定。[讲义，实际 PDF 第 15 页](14_agent_serving.pdf#page=15)

**乘法也会看错热点。** 假设 8 个实例中仅 2 个持有一段热门前缀，而带该前缀的请求占流量 70%。若命中令 $P_i$ 一直很低，持有者的 $B_i$ 增大也可能不足以将请求引开。论文在 BAILIAN 生产子集看到这样的突发，提出两阶段检测，先看前缀流量集中程度，再看连续路由决策是否真的集中，随后干预。原文 §6 在真实聊天和代码 Agent 负载比较 vLLM-v1 策略及生产路由策略，TTFT 分别报告降低 92% 和 39%，TPOT 分别降低 24% 和 51%。实验把策略统一放在同一套 Rust 路由器里比较。[LMetric，论文 §5.2–6、图 21](references/Simple_Is_Better_Multiplication_May_Be_All_You_Need_for_LLM_Request_Scheduling.pdf#page=11)

![LMetric 原论文中的生产缓存热点及其延迟对照](figures/lmetric-p11-hotspot.png)

**读图。** (a) 对照请求类别流量与缓存所在实例的份额，橙色时段标出潜在偏载。(b) 与 (c) 分别比较 TTFT 和 TPOT。注意有热点的时段与其他时段结论不同，近期命中更高仍可能出现尾部代价。[LMetric 论文图 21，实际 PDF 第 11 页](references/Simple_Is_Better_Multiplication_May_Be_All_You_Need_for_LLM_Request_Scheduling.pdf#page=11)

**DualMap 给同一前缀两个落脚点。** 两个独立哈希将相同的前缀稳定映射到同一对候选。系统可以优先选择命中较多的一端，预测 TTFT 会越过 SLO 时转向更轻的候选，持续偏载还可调整等待中的请求。允许为一段热门前缀多留一个副本，用额外显存换可调配的负载。两个候选同时繁忙时仍受限。论文报告在其真实工作负载和 TTFT SLO 下，有效请求容量最多为对照的 2.25 倍，衡量的是满足约束的承载能力。[讲义，第 16 页](14_agent_serving.pdf#page=16) · [DualMap，本地论文 §3–4](readings/DualMap_Enabling_Both_Cache_Affinity_and_Load_Balancing_for_Distributed_LLM_Serving.pdf)

![同一前缀被 DualMap 映射到两个候选](figures/lecture-p16-dualmap-candidates.png)

**读图。** A 的缓存恰好在实例 2，另一个候选 5 还可接流量。前缀 B 的候选集合不同。两次哈希使候选稳定，运行时才按状态从这对候选中选。[讲义，实际 PDF 第 16 页](14_agent_serving.pdf#page=16)

**补充阅读 Llumnix。** 前面是在请求排队或到达时选位置。若请求已在解码，还能移动 KV 并在别处继续，问题就成了在线迁移。把大部分状态在源端继续执行时搬到目标，最后交接剩余状态，有助于把长输出和显存挤压从热点副本转开。先对照复制时间、链路带宽、目标显存与能省的排队或抢占。短请求临近结束时，迁移收益可能很小。DualMap 的等待队列重分配和 Llumnix 的运行中迁移维护的是不同状态。[Llumnix，本地论文 §3–4](readings/Llumnix_Dynamic_Scheduling_for_Large_Language_Model_Serving.pdf)

### 2.3 先给会话分家，再让续轮回家

**SMetric 把决策移到会话首轮。** 报表修复刚开始时还没有私有历史，把新会话分给负载更轻的实例。后续请求带着同一轨迹的历史，尽量交给已有最长本地命中的副本。必要时用全局 CPU KV 层支持在别处恢复。论文的首轮决策可以兼顾共享提示和负载，讲义伪代码用 LMetric 打分。讲义以消息数来估计首轮。工业协议可能有系统消息、导入历史、压缩和分叉，工程上优先使用能识别变化的会话与轨迹标识。同一会话标识也不能替代 token 前缀匹配。[讲义，第 17 页](14_agent_serving.pdf#page=17) · [SMetric，本地论文 §3–5](readings/SMetric_Rethink_LLM_Scheduling_for_Serving_Agents_with_Balanced_Session-centric_Scheduling.pdf)

作者的 BAILIAN 生产 traces 中复用量可超过 80%。若每次输入 20,000 token，命中率从 70% 上升到 80%，待算由 6,000 降到 4,000，少三分之一。若只有 1–2 轮、相邻轮大幅改写历史、单个会话特别重，黏性会话收益较小，甚至让最初的分配长期失衡。论文在全局存储条件下报告合置部署的集群吞吐增加 10–16%，分离场景的 **prefill** 吞吐增加 2–34%。两组指标的分母不同。[SMetric，本地论文 §3、§6](readings/SMetric_Rethink_LLM_Scheduling_for_Serving_Agents_with_Balanced_Session-centric_Scheduling.pdf)

**PPD 在预填充池与解码池之间处理相同的局部性问题。** 标准 P/D 分离先在 P 节点处理输入，再把 KV 发到 D 节点解码。第二轮来时，第一轮生成的历史就在 D。若 P 端没有这些缓存而第二轮仍先去 P，未命中的历史要重算，再将 KV 传至 D。PPD 保留首轮的传统路径，对续轮比较两条路。若命中在 D、增量较短且 D 的 TPOT 预算允许，让 D 做 append-prefill，只补上新的输入。若增量很长、D 拥堵或保不住旧历史，再走 P/D。论文利用离线测得的干扰规律，按 TTFT 与 TPOT 目标和当前工作负载选路。[讲义，第 18 页](14_agent_serving.pdf#page=18) · [PPD，论文 §4–5](readings/Not_All_Prefills_Are_Equal_PPD_Disaggregation_for_Multi-turn_LLM_Serving.pdf#page=4)

![预填充和解码分离时第二轮请求的传统路径与 PPD 路径](figures/lecture-p18-ppd-timeline.png)

**读图。** 上行先算后搬。下行把新输入追加在已持有历史的位置，省掉重复处理及相应 KV 传输。蓝块短的前提是续轮确实能复用前一轮历史。[讲义，实际 PDF 第 18 页](14_agent_serving.pdf#page=18)

![PPD 原论文的全量预填充和追加预填充对解码的干扰曲线](figures/ppd-p04-interference.png)

**读图。** 红色和绿色两条线各与一个 1,024-token 预填充操作并行，蓝线只运行解码。作者在同一 H100 用 Llama-3.1-8B，解码 batch size 为 200 时，full prefill 使解码 TPOT 增加约 48%，append-prefill 增加约 2%。这是共置干扰的微基准。论文另在 4 张 H100 上以 ShareGPT、WildChat 对传统 P/D 评估，后续轮 TTFT 平均降低约 68%。两组数字分别解释局部干扰与系统指标。[PPD 论文图 2，实际 PDF 第 4 页](readings/Not_All_Prefills_Are_Equal_PPD_Disaggregation_for_Multi-turn_LLM_Serving.pdf#page=4) · [PPD 论文 §6](readings/Not_All_Prefills_Are_Equal_PPD_Disaggregation_for_Multi-turn_LLM_Serving.pdf#page=7)

### 2.4 另外一种路由：改变模型

讲义第 10–19 页主讲同模型副本和执行位置。官方阅读另分了模型路由组。模型路由要为某项任务选哪一个模型作答，优化对象转成正确性、成本和延迟。更换模型通常也要重新建立相容的 KV 历史。RouteLLM 用答案的人工偏好训练一个判断器，在请求到来时预测哪些请求值得使用强模型，运行时阈值控制成本与质量曲线。Hybrid LLM 将任务难度与部署所需质量分开。AutoMix 先让小模型作答，再根据验证信号决定是否升级。RouterBench 将同一批问题在多模型上的结果预先计算，避免直接比较依据不同题集与计费口径的曲线。[官方阅读，Model routing](../site/readings/dec-02.html) · [RouteLLM，本地论文 §2–4](readings/RouteLLM_Learning_to_Route_LLMs_with_Preference_Data.pdf) · [Hybrid LLM，本地论文](readings/Hybrid_LLM_Cost-Efficient_and_Quality-Aware_Query_Routing.pdf) · [AutoMix，本地论文 §3](readings/AutoMix_Automatically_Mixing_Language_Models.pdf) · [RouterBench，本地论文](readings/RouterBench_A_Benchmark_for_Multi-LLM_Routing_System.pdf)

**教学算例。** 对报表 Agent 先用小模型做可验证的短代码定位。小模型 1 成本单位、自检 0.2、升级强模型 4。若升级比例 30%，平均成本为 $1+0.2+0.3\times4=2.4$。若 80% 都要升级，成本为 4.4，超过始终使用强模型的 4，且升级请求串行付了两段时间。比较之前先固定结果核验标准，再看各类错误中有多少被门控漏过。

## 3. 调度：让服务层知道调用属于哪个程序

模型服务只看到一条“请根据测试结果定位下一步”的请求。报表任务的编排器还知道，这次请求读的是哪个工具的输出，哪些步骤可并行，哪一条链控制最后交付，已有多少 GPU 时间花在同一个任务上。课件第 21–22 页列举了上下文丢失后的四类损失。优先级、工具暂停期间的状态、调用依赖和可提前重叠的工具工作，需要不同的信息。[讲义，第 20–22 页](14_agent_serving.pdf#page=21)

![真正的程序有分叉合流，而引擎的独立请求入口看不到关系](figures/lecture-p21-engine-blindness.png)

**读图。** 左侧从规划到工具，再分三支调用、最后合流。右侧这些调用成了没有来源标签的队列项。引擎因此只能按到达顺序或局部估计处理，无法判断哪个请求拖住整条任务。[讲义，实际 PDF 第 21 页](14_agent_serving.pdf#page=21)

### 3.1 Agentix 用已获得的服务做排序，Pythia 用剩余工作做排序

**Agentix。** 长任务每一轮产生新请求。如果每次都重新按请求计数，已经用了大量 GPU 的程序下一轮仍像一个新来的小请求。PLAS 将串行程序已经获得的模型服务时间累积起来，新来的短任务从较低的累计值开始，通常优先。分叉后直接把所有线程的 GPU 服务相加会惩罚并行。ATLAS 沿调用依赖累计已获得的模型服务，在合流等结构取已获服务关键路径上的最大值。实现用多级反馈队列按服务量分桶。工程上还应跟踪等待过久的程序，处理持续有新任务到达时的公平性。[讲义，第 23 页](14_agent_serving.pdf#page=23) · [Agentix，论文 §4–5](references/Agentix_An_Efficient_Serving_Engine_for_LLM_Agents_as_General_Programs.pdf#page=7)

![Agentix 按程序已获得的服务量重新排队](figures/lecture-p23-agentix-order.png)

**读图。** 关注 A 的第六次调用、B 的第四次调用和 C 的第一次调用。按单请求，三者都是新条目。按同一程序已经得到的服务，C 得到提前处理的机会。图中调用轮数用于标识，原文排名使用服务时间，而非简单数调用次数。[讲义，实际 PDF 第 23 页](14_agent_serving.pdf#page=23)

**如何读“吞吐最高 15 倍”？** 先定纵轴。[Agentix 第 11 页 §6.2 和脚注 4](references/Agentix_An_Efficient_Serving_Engine_for_LLM_Agents_as_General_Programs.pdf#page=11)先对每个程序算响应时间除以生成 token 数，再在程序之间取平均，单位为秒/token。多线程时用关键路径响应时间除以所有线程生成的 token 总数。假设程序 A 用 10 秒生成 100 个 token，程序 B 有两支并行线程，关键路径 20 秒，合计生成 200 个 token。两者都是 0.1 秒/token，用户等待整项任务的时间却相差一倍。这是教学算例。

![四类工作负载和三组模型与 GPU 配置下的到达率和程序级每 token 时延](figures/agentix-program-latency.png)

固定[第 11 页图 12](references/Agentix_An_Efficient_Serving_Engine_for_LLM_Agents_as_General_Programs.pdf#page=11)的一格，例如左下角的混合负载、Llama 3.1 8B、单 GPU。沿同一时延水平向右看，曲线更靠右表示能承受更高的程序到达率。这里混合的是 ShareGPT、BFCL 和 LATS，按程序等比例抽样。[第 12 页 §6.3](references/Agentix_An_Efficient_Serving_Engine_for_LLM_Agents_as_General_Programs.pdf#page=12)给出的混合负载吞吐增益上限，相对 vLLM 为 15 倍，相对启用分块预填充、前缀缓存和多步调度的 vLLM-opt 为 5 倍，相对 MLFQ 为 5.5 倍。这些峰值有各自的对照，不能用来推算线上任务会提速 15 倍。面向用户的验收还要单独看整项任务的尾延迟。

**教学算例。** A 已沿一条链完成 160 ms 模型服务，再等下一轮。B 先花 20 ms 规划，随后两支分别花 50 和 90 ms，二者都要完成才合流。B 的最长已获服务路径为 $20+\max(50,90)=110$ ms，若把两支相加会变成 160 ms。刚进来的 C 目前是 0 ms。这三个数用于解释调度信号，不代表余下时间。新来的 C 也可能是长任务，运行一段时间之后会降到更低优先级。

**Pythia。** 假设规划、改代码、测试、复核是重复出现的角色图，同一时刻可能有四个任务，分别等在四个不同阶段。关键信号是每个节点从这里开始到结束，通常还有多少模型工作，而非给同一个任务颠倒先后。网关在关键路径之外对历史角色和输出长度做 profiling，给请求附上工作流位置与预计输出长度，据此估计余下耗时。能提前知道某角色要使用哪个模型，也可为它预热缓存或调配资源。若流程会频繁回滚到未知节点，估计会变差。预期只剩一步、但这步通常要生成数千 token 的任务，也未必比另一个更快结束。[讲义，第 26 页](14_agent_serving.pdf#page=26) · [Pythia，论文 §4](readings/Pythia_Exploiting_Workflow_Predictability_for_Efficient_Agent-Native_LLM_Serving.pdf)

### 3.2 把程序状态、数据依赖和推测分别交给合适的层

**ThunderAgent 合并跨资源的程序状态。** 报表 Agent 正在读测试日志时，即使没有 LLM 请求，它仍占有一条会话的 KV 和一个工具环境。从程序视角记录 ID、上下文长度、阶段、位置和工具环境，在显存容纳不下在途程序时成组准入和暂停，优先让一部分程序前进并完整退出。恢复时尽量回到靠近 KV 的位置，可以提前准备工具环境。这样解决的是一边从头开始大量任务、一边在每次工具返回时为它们重算历史的循环。若运行状态只有孤立的调用记录，引擎无法可靠决定应该一起暂停或恢复哪些工作。[讲义，第 24 页](14_agent_serving.pdf#page=24) · [ThunderAgent，论文 §3–4](readings/ThunderAgent_A_Simple_Fast_and_Program-Aware_Agentic_Inference_System.pdf)

**Parrot 把调用间的数据依赖交给服务端。** 报表 Agent 先从异常日志抽取要点，复核步骤将这段抽取结果和补丁一起送给模型。使用 semantic variable，第一步输出和第二步输入绑定在同一个变量上。输出就绪后服务器可以直接满足依赖，减少将中间文本返回客户端再发一遍的等待。已有变量边界也能让引擎发现两路请求共享同一段固定文本。变量绑定表达确定的依赖，尤其适合稳定流程或编排器能显式声明的部分。[讲义，第 25 页](14_agent_serving.pdf#page=25) · [Parrot，论文 §4](references/Parrot_Efficient_Serving_of_LLM-based_Applications_with_Semantic_Variable.pdf#page=5)

![Parrot 通过语义变量声明输入输出依赖和共同提示](figures/lecture-p25-parrot-variable.png)

**读图。** Call 1 产生的摘要是 Call 2 的输入，两者依赖同一个变量。下面两路只是共享一段固定系统指令，所以能复用提示前缀，但仍可分别开始。这是两种不同的关联。[讲义，实际 PDF 第 25 页](14_agent_serving.pdf#page=25)

**PASTE 提前做可安全复用的工具工作。** 例如日志读取器返回了固定的本地报表文件路径，后续通常会读该文件。系统从过往轨迹学习工具之间的关联和参数来源，把预测的只读操作与当前生成重叠。只有模型真正发出的调用与工具、参数及有效状态匹配，才能接纳结果。否则丢弃，继续按正式请求执行。在教学案例中，删除、提交以及外部写入不进入推测队列。如果 100 ms 生成后串行跑 80 ms 读取，总耗时 180 ms。在生成开始后第 40 ms 启动读取且命中时，读取在第 120 ms 完成，约节省 60 ms。若猜错，队列至少多花一次读取资源，返回集中也可能挤压 GPU。[讲义，第 27 页](14_agent_serving.pdf#page=27) · [PASTE，论文 §4–6](readings/Parallelizing_Tool_Execution_and_LLM_Generation_for_Low-Latency_Agent_Serving.pdf#page=6)

![PASTE 将有机会复用的工具运行与模型生成重叠](figures/lecture-p27-paste-overlap.png)

**读图。** 上行位置把工具耗时全部放进串行路径。下行的工具块和左侧 LLM 块重叠，只有真实调用确认后才接入这份提前计算的结果。比较端到端收益时，还要看错误预测和返回后的排队。[讲义，实际 PDF 第 27 页](14_agent_serving.pdf#page=27)

工程上可以先明确诊断对象。短任务等不到末轮，检查每个程序的累计等待和公平性，再看 Agentix。工具期间丢 KV 与工具环境使续轮很贵，优先暴露阶段和资源占用，再看 ThunderAgent。工作流已声明依赖而中间结果总在客户端往返，可以从 Parrot 的数据流入手。稳定图且各角色时长差很多时，才有足够信息估计 Pythia 的剩余开销。工具确定性强又是关键路径，才测试 PASTE 一类重叠。一次 rollout 较快也未必提升 Agent RL 训练节拍。若更新要等同一批轨迹齐备，最慢轨迹和可提交的有效样本数更关键。后者是官方阅读延伸，讲义本段没有给出训练对照。[讲义，第 21–28 页](14_agent_serving.pdf#page=21) · [官方阅读，Scheduling 和 Inference scaling](../site/readings/dec-02.html)

## 4. 前缀缓存：空档保多久、逐出哪一段、放多少会话进来

### 4.1 从一次 LRU 表现失常开始

在报表修复中，Agent A 开始跑测试，8 秒后就会回来。等待期间 B、C 持续解码，显存逐渐占满。LRU 按最近使用程度排序，A 可能恰好成为最旧项。A 回来带着相同历史却被迫重算，再占 prefill 资源。问题同时涉及未来何时复用、失去多少重算工作和允许并发多少个任务。[讲义，第 8、30–32 页](14_agent_serving.pdf#page=8)

![Agent 跑工具暂停时 LRU 把它将要用到的前缀逐出](figures/lecture-p08-tool-pause-lru.png)

**读图。** 左边缓存使用与下一次命中几乎紧邻。右边 A 虽然正在运行任务，却在 GPU 看来最久没用。红色虚线连接 A 的被逐出项与返回后的重算。工具耗时增加的影响由此传到了下一轮 TTFT。[讲义，实际 PDF 第 8 页](14_agent_serving.pdf#page=8)

缓存条目通常按 token 块或 radix tree 节点组织。当前缀有公共部分时，A 和 B 可以共享同一块物理 KV。逐出叶子之后，仍可保留它的祖先。跨会话的释放、统计和预算要避免重复计算共享块。在同一部署中应验证模型版本、分词、模板、适配器与租户隔离边界。单纯修改空格、工具定义顺序或插入动态时间戳，都可能在高层看起来内容相同、实际却从很早的 token 分叉。KV 是中间计算状态。更新任务文件的结果、模型最终回答缓存和工具结果的幂等记录，都需要各自的时效和正确性契约。[讲义，第 30、35 页](14_agent_serving.pdf#page=30) · [SGLang，RadixAttention](readings/SGLang_Efficient_Execution_of_Structured_Language_Model_Programs.pdf)

### 4.2 工具暂停：保留、丢弃、换出或定时预留

**InferCept 把三种动作放在一起比较。** 保留使用 GPU 页块，恢复快。丢弃立即释放，返回时重新预填充。换出把 KV 移到次级内存，回归时需搬回。原文比较这些选择造成的 **memory waste**，除了空档，还包括换入换出或重算恢复期间关联的内存占用。讲义把保留写成 KV 大小乘以工具时间，便于直观理解，比较时应化成同一目标，或显式加入延迟限制。不能把 GB·秒直接同毫秒比。[讲义，第 33 页](14_agent_serving.pdf#page=33) · [InferCept，论文 §3](readings/InferCept_Efficient_Intercept_Support_for_Augmented_Large_Language_Model_Inference.pdf)

![InferCept 对工具空档的三种选择](figures/lecture-p33-keep-drop-swap.png)

**读图。** 看三条路径把成本付在哪里。保留在这段时间占着显存，丢弃到返回时花计算，换出要用双向传输和下一轮恢复窗口。[讲义，实际 PDF 第 33 页](14_agent_serving.pdf#page=33)

**教学算例。** A 独占的 KV 为 2 GB，预计工具跑 6 s，全程保留占用 12 GB·s。若 SSD 或其他次级层的实际有效双向传输均为 4 GB/s，则换出约 0.5 s、换入约 0.5 s。若整段重算约 0.8 s，工具自身足以掩盖换出的 0.5 s，返回端关键路径就主要比较换入的 0.5 s 与重算的 0.8 s。再加上链路争用、实际存储成本和 GPU 内存能否先留给别的任务，才能做决定。若工具只跑 0.2 s，此缓存通常更值得短暂保留。示例只用于比较成本，不对应论文设备测量。

**Continuum 既管缓存 TTL，也管程序队列。** 按历史工具时长估计下一次返回时间，权衡保留期间别人排队的成本和过早回收的重载成本。短空档内给 KV 一次保护，超出 TTL 可释放。返回轮次按程序级 FCFS 保留原程序顺序，以免每次调用结束再到所有新程序之后。TTL 太短，系统在 6 秒工具调用的第 5 秒就丢 KV。TTL 太长，工具卡住的会话会持续占显存。工程上记录工具类型、预测误差、到期和恢复原因，并考虑被取消任务立即解除保护。[讲义，第 34 页](14_agent_serving.pdf#page=34) · [Continuum，论文 §3–4](readings/Continuum_Efficient_and_Robust_Multi-Turn_LLM_Agent_Scheduling_with_KV_Cache_Time-to-Live.pdf)

**KVFlow 用将来要运行的步数排序。** 周期是 Planner → Searcher → Coder → Reviewer。当前 Planner 活跃，Searcher 是下一步，Reviewer 还有三步。若 Searcher 的 KV 最久未触碰，LRU 会先逐出它，KVFlow 更倾向先拿掉 Reviewer 的节点。共享前缀取所有依赖者最早使用的步数，后续任务可异步从 CPU 预取。前置条件是工作流结构能提供合理的 next-use 近似。数据依赖、工具失败、动态跳转使路径漂移时，保留历史基线来验证是否值得引入图信息。[讲义，第 35 页](14_agent_serving.pdf#page=35) · [KVFlow，论文 §3](https://papers.neurips.cc/paper_files/paper/2025/file/b7971d31a7d5eb0f1eed2f8f6f368195-Paper-Conference.pdf)

![KVFlow 用循环工作流的下次运行步数决定优先保留的前缀](figures/lecture-p35-kvflow-next-use.png)

**读图。** 当前在 Planner。沿箭头看 Searcher 在 Reviewer 之前会被调用。两种逐出结果的差异来自排序依据，LRU 看过去，KVFlow 根据工作流估计下一次运行。[讲义，实际 PDF 第 35 页](14_agent_serving.pdf#page=35)

### 4.3 逐谁、逐多少、逐哪一段是三个问题

**When Fancy Eviction Fails 先检验复杂策略。** 作者在两个组织的生产 trace 上回放 14 类逐出策略，覆盖超过 200 亿 token。活动会话经常按一定节奏返回，最近使用时间本身有预测力。把 Web 缓存的流行度策略直接搬过来，收益往往有限。仍有三个针对性的改进空间。很少重用的条目应更早退出，重建很便宜的块可优先释放，会话长度偏斜时逐出单位要与缓存规模匹配。离线最优策略通常知道未来，本段的在线系统没有这类信息。讲义以此为 LRU 设定合理的强基线。[讲义，第 36 页](14_agent_serving.pdf#page=36) · [When Fancy Eviction Fails，论文 §3–6](readings/When_Fancy_Eviction_Fails_Rethinking_Cache_Replacement_For_LLM_Prefix_Reuse.pdf)

**如果时间相近，能从对话内容推断谁还会回来吗？** [Learned Prefix Caching（LPC），NeurIPS 正式版第 4–6 页](readings/Learned_Prefix_Caching_for_Efficient_LLM_Inference.pdf#page=4)使用当前与此前最多四轮的用户提示等特征，冻结文本嵌入模型，只训练小型分类器预测会话是否继续。完成一轮后，空闲块进入按概率排序的最小堆。新请求命中就移回活动 KV，空间不足就从堆顶回收。多个会话共享前缀时，最后一个用户即将离开，其他用户却可能马上回来。先用旧记录算出该块衰减到当前时刻的概率，再与新会话此刻的概率取较大值，并更新最近访问时间。[论文第 6 页 §3.5](readings/Learned_Prefix_Caching_for_Efficient_LLM_Inference.pdf#page=6)

**手算一次。** 令初始概率为 $p$，间隔为 $t$ 秒，取论文中的衰减率 $0.01$ 每秒。先算 $d=\exp(-0.01t)$，再算 $p_t=pd/(pd+1-p)$。A 的 $p=0.8$，100 秒后仍约为 0.60。B 刚完成一轮，$p=0.3$。若两个块都空闲且互不共享，LRU 先逐出 A，LPC 先逐出 B。若 A 等了 300 秒而 B 仍是新近请求，A 只剩约 0.17，选择就会翻转。这一设计让错误的高分也能随时间消退。

![LPC 与 LRU 在三种对话数据上达到相同命中率需要的缓存容量](figures/lpc-cache-capacity.png)

在[第 8 页图 4](readings/Learned_Prefix_Caching_for_Efficient_LLM_Inference.pdf#page=8)右图，从约 30% 命中率水平向右看，LPC 曲线较早达到目标。论文正文估计，Chatbot-Arena 上 LPC 需要约 85K token 容量，LRU 需要约 150K。图中只画了离散容量下的测量点，这两个估计值不能当作直接测出的精确阈值。实验按预测器开销从 LPC 的缓存预算扣除了 1 GB。这里衡量的是相同命中率下能省多少容量，尚未回答用户等待多久。

![左图用预填充微基准看命中率和吞吐，右图比较命中和未命中的首 token 时延](figures/lpc-throughput.png)

[第 9 页图 6–7](readings/Learned_Prefix_Caching_for_Efficient_LLM_Inference.pdf#page=9)换了实验。左侧用 1,000 token 上下文加 50 token 新提示模拟独立预填充服务。横轴命中率从 35% 到 42%，纵轴吞吐从 10.01 到 11.11 请求/秒。右侧在同一组上下文长度、同一新提示长度下比较橙蓝两柱，命中后新提示仍需计算。不能把左边的吞吐变化直接换算为整个 Agent 的完成时间。若把对话预测器用于长时间等待工具的任务，先在同一条请求序列上与 LRU 回放比较，检查长等待后又返回的会话是否被系统性低估。

**RR-Evict 将回收分给多个空闲会话。** 假设 A–D 各有四块私有历史，显存必须释放四块。传统 LRU 在图示中一次拿走 A 的四块，A 返回要重算全段。RR-Evict 各从尾巴拿一块，保留每个会话的连续前缀，若四个都回来各补一块。论文实现示例中的回收粒度是 1,024 token，并将已结束会话的私有缓存优先释放。看 p95/p99 或各会话重算量。假如最终只有 A 回来，逐出的分布与其余会话马上全部回来时会产生不同总成本。[讲义，第 37 页](14_agent_serving.pdf#page=37) · [RR-Evict，论文 §3、§5](readings/RR-Evict_Fine-Grained_Prefix_Cache_Eviction_beyond_LRU_for_Agentic_LLM_Serving.pdf)

![按 LRU 回收整段会话与 RR-Evict 均匀截断的对照](figures/lecture-p37-round-robin-eviction.png)

**读图。** 两行都腾出四块。上行集中牺牲 A，下行从每个空闲 Agent 的末尾各取一块。被逐出的总量相同，单个 Agent 在返回时面对的重算量不同。[讲义，实际 PDF 第 37 页](14_agent_serving.pdf#page=37)

**Penelope 比较同一条历史的不同位置。** 在标准全量因果注意力中，前面 token 较少，补算早期位置的注意力遍历长度通常更短。假设公共提示后，私有历史从 2K 长到 64K。如果要释放同样多的私有 token，靠前位置重建的注意力成本可能低于尾部。Penelope 先按 LRU 选要缩减的历史，保留公共前缀并从早期私有位置挖出缺口。未来收到相同历史时只补缺口，后缀仍用已经为**该历史及原位置**计算的 KV。常规最长连续前缀命中只认到缺口之前，原文为跨缺口查询、缺块补算和非连续 KV 可见做了引擎改造。若中间文字本身改了，须重新验证后续 KV，不能把偶然一样的结尾通用作缓存。[讲义，第 38 页](14_agent_serving.pdf#page=38) · [Penelope，论文 §2–4](readings/Rethinking_KV_Cache_Eviction_for_Agentic_LLM_Serving.pdf#page=2)

![尾部逐出和 Penelope 保留昂贵后缀的对照](figures/lecture-p38-penelope-gap.png)

**读图。** 红框分别在上行历史末端、下行公共提示之后。注意下行旧后缀在原序列的位置不变。它成立的原因是原前缀 token 重新算出来仍相同，同时服务端支持跨缺口找回缓存。[讲义，实际 PDF 第 38 页](14_agent_serving.pdf#page=38)

官方阅读把这件事继续扩大到混合注意力的状态、跨 GPU/CPU 的内存池以及非前缀片段复用。RadixAttention 关注精确的共用前缀，LMCache 等关注旧 KV 放在哪里、怎样传回，而 CacheBlend 等要处理相同文档出现在不同上下文中引起的跨段注意力差异。后者带来的正确性、近似及恢复问题，比同一条历史的缺口更强。读这组论文时应先找命中判据、所需重复计算及评价质量的指标，再看吞吐。[官方阅读，Indexing shared prefixes 至 Approximate reuse](../site/readings/dec-02.html) · [CacheBlend，论文 §2–4](readings/CacheBlend_Fast_Large_Language_Model_Serving_for_RAG_with_Cached_Knowledge_Fusion.pdf)

### 4.4 先限制并发，再谈什么时候能从冲击中恢复

**CONCUR 管一批已交来的任务。** 设有一批修复任务，开始时每个对话都很短。到中段，几个 Agent 在等工具，其他 Agent 还在生成。两边的历史都已很长，放不下时就互相逐出。刚等到工具结果的 Agent 要重新计算自己的前缀，又挤掉别人的历史。批次快结束时，部分任务彻底退出，压力才会自然消退。CONCUR 让一部分 Agent 在生成和工具调用之间的边界暂停，保留执行进度，等有余量再允许它们发下一次请求。[讲义第 39 页](14_agent_serving.pdf#page=39) · [CONCUR，第 4 页图 3](readings/CONCUR_High-Throughput_Agentic_Batch_Inference_of_LLM_via_Congestion-Based_Concurrency_Control.pdf#page=4)

讲义把控制器简化成健康时加一，否则按比例缩小。[论文第 6 页式 1 与实验配置](readings/CONCUR_High-Throughput_Agentic_Batch_Inference_of_LLM_via_Congestion-Based_Concurrency_Control.pdf#page=6)还有第三种选择，**维持窗口不动**。令 $W$ 是允许同时推进的 Agent 数，$U$ 是 KV 缓存使用率，$H$ 是命中率。每次收到一组反馈后，按论文实验参数更新窗口。

| 本轮读到的状态 | 下轮窗口 | 当前 $W=16$ 时的教学例子 |
|---|---|---|
| $U<0.2$ | $W+2$ | 使用率 10%，增加到 18 |
| $U>0.5$ 且 $H<0.2$ | $W/2$ | 使用率 90%，命中 10%，收缩到 8 |
| 其他 | $W$ | 使用率同为 90%，命中 85%，保持 16 |

高使用率可能说明缓存正被有效利用。若只要使用率高就收缩，就会在第三行白白放弃并发。反过来，刚开始的一批新任务没有旧历史可命中，单看低命中也可能误判。这里的阈值只对应论文设置。

![CONCUR 与三种 SGLang 配置在不同批次和并行度下的离线整批时延](figures/concur-batch.png)

读[第 7 页表 1](readings/CONCUR_High-Throughput_Agentic_Batch_Inference_of_LLM_via_Congestion-Based_Concurrency_Control.pdf#page=7)第一行。固定 Qwen3-32B、batch 256、8 张 H100 做 8 路张量并行。默认 SGLang 完成整批用 1480 秒。给并发请求设固定上限反而要 2049 秒，HiCache 用 976 秒，按 Agent 调窗口用 362 秒。$1480/362\approx4.09$ 描述整批处理同一批任务的加速。换成下半部 DeepSeek-V3 的 batch 32、16 路并行，按默认基线算只有 $1226/1018\approx1.20$ 倍。表 2 的 DeepSeek-V3 命中率来自 8 路并行，不能直接和表 1 的 16 路结果逐行配对。

**BASIN 管持续到达的在线会话。** 离线批次最终会清空，在线服务却会持续接到新会话。一次高峰让更多活跃历史同时占缓存，逐出使重算增加，任务变慢，活跃会话更久不退出。即使到达率已经回落，之前积累的会话仍在挤压缓存。怎样区分看到了这种退化、提出了控制办法、验证了办法奏效这三件事？[讲义第 40 页](14_agent_serving.pdf#page=40) · [BASIN，论文第 3 页](readings/When_Cache_Pressure_Becomes_a_Trap_Metastability_in_Agent_Serving.pdf#page=3)

![BASIN 与基线在 10 分钟流量突增后的恢复对照](figures/lecture-p40-basin-surge.png)

**读图。** 10 分钟流量突增结束后，上行的尾部长时间仍是退化状态。下行在入口处理过量会话，让已经进入系统的任务继续出清。讲义是示意图。先看论文图 4 里原系统怎样陷入退化，再用论文图 12–13 检查干预效果。[讲义，实际 PDF 第 40 页](14_agent_serving.pdf#page=40)

![BASIN 论文中无突增及两档突增后的在线服务走势](figures/basin-p03-surge-experiment.png)

**读图。** 四个分图依次看窗口内的 TTFT、前缀命中、每分钟完成调用数、按开始时间计算的会话减速比。灰色是第 15–25 分钟的突增窗口，曲线区分无突增、增加 33% 和增加 100%。基线到达率 3.3 会话/分钟，同一录制 trace 在 Qwen3.6-35B-A3B FP8、一个 P 和一个 D 实例上重放，每个实例配一张 H100 NVL。增加 100% 后，回到基线到达率，TTFT 中位数仍一度约为 60 s，命中由 0.95 降到 0.27。这里对照的是同一系统的三档流量，还没有切换准入策略。[BASIN 论文图 4，实际 PDF 第 3 页](readings/When_Cache_Pressure_Becomes_a_Trap_Metastability_in_Agent_Serving.pdf#page=3)

**先决定给谁留空间。** [论文第 8–9 页 §6.1–6.5](readings/When_Cache_Pressure_Becomes_a_Trap_Metastability_in_Agent_Serving.pdf#page=8)的完整控制器从任务文本、首轮提示长度等估计每个会话的峰值上下文。开启预算控制时，将驻留会话的预留量求和，队首会话能放下再接纳。会话保留自己的优先次序，减少互相反复抢占。命中率反馈调整总预算，空闲的解码侧显存可以借给前缀缓存，持续超载才需要拒绝部分等待会话。

假设预算为 100k token，两个驻留会话当前只占 15k 和 20k，预计各自峰值为 40k 和 45k。新会话起步只要 5k，却可能长到 30k。只看当前量，$15+20+5=40$，可以放行。按峰值预留，$40+45+30=115$，它得先等。这是教学推导。若多个会话共享长前缀，或各自的峰值错开，直接相加又会偏保守。线上要同时检查空闲量、等待时间和拒绝数。

**再确认机器上实际跑了哪套决策。** [第 9 页 §6.6](readings/When_Cache_Pressure_Becomes_a_Trap_Metastability_in_Agent_Serving.pdf#page=9)明确区分实现。实机原型按到达时间排序，用当前上下文做准入，支持借用空闲内存和过载拒绝。完整的峰值预测和按预测大小确定优先级在模拟器里评估。不能用实机结果声称上例中的峰值预测本身带来多少收益。

![BASIN 与各基线在四种五倍突增场景中的有效吞吐和新会话首次等待](figures/basin-admission.png)

[第 10 页图 12、§7.1](readings/When_Cache_Pressure_Becomes_a_Trap_Metastability_in_Agent_Serving.pdf#page=10)换到四张 H200，一个预填充实例加三个解码实例（1P3D）。每组都经历五倍到达率。前三组依次是 Terminal-Bench 默认场景、只用 GPU 缓存、工具耗时变为三倍，最后是 SWE-bench Pro。左图看每小时有多少会话完成且同时满足两条限制。

* 含首次等待在内的总用时不超过低负载参考用时的 4 倍。参考用时按工具空档、调用开销、后缀预填充和单请求解码等校准成本计算。
* 至少 95% 的解码步满足 50 ms 的 token 间隔目标。被拒绝或过载丢弃的会话计作失败。

对照红色 BASIN 和绿色 Continuum，四组实机有效吞吐比为 1.20–1.70。右图用对数轴画新会话首次等待中位数，越低越好。前三个场景中 BASIN 均不超过 18 秒，最后一个场景为 68 秒。换工作负载后，性能目标是否仍能满足要单独判断。[第 11 页 §7.2](readings/When_Cache_Pressure_Becomes_a_Trap_Metastability_in_Agent_Serving.pdf#page=11)

![H200 的五倍突增结束后，命中率与新会话等待时间沿不同路径恢复](figures/basin-recovery.png)

[第 11 页图 13](readings/When_Cache_Pressure_Becomes_a_Trap_Metastability_in_Agent_Serving.pdf#page=11)按到达时间分成 5 分钟一组。灰带是第 15–35 分钟的五倍突增，持续 20 分钟，与前面的 10 分钟实验不同。先看左图，红线的命中率始终较高。再看右图，红线在高峰中也曾大幅上升，到约第 75 分钟才清完积压。一次高命中不能证明用户已经等得很短。比较策略时要标出突增何时结束、等待何时恢复，并把拒绝量并排报告。

## 5. 沙箱：任务的工作区要持续，执行环境可以变化

### 5.1 把三种状态分开

报表 Agent 一边等 GPU 写补丁，一边保留已经修改的文件和测试工作目录。一个沙箱可以是给工具使用的容器或轻量虚拟机，隔离的对象是文件、进程、内存和网络等运行资源。多数时间模型在生成或用户在看结果，沙箱没有运行工具，但内存仍被保留。批量 Agent 或 RL rollout 同时运行时，工具峰值又可能刚好重合。全程按峰值预留浪费容量，从首次调用等启动会延长关键路径，无条件超卖则增加 OOM 和任务重试。[讲义，第 43–45 页](14_agent_serving.pdf#page=43)

![Agent 的工具只在部分时间运行，沙箱内存却一直占用](figures/lecture-p43-sandbox-residency.png)

**读图。** 上条时间轴是 LLM、工具和用户等待，下条蓝线是随任务保持的沙箱内存。灰色和深灰时段分别在等用户或模型，沙箱只在红色时段运行工具。先辨认占内存的大块是可再生的进程与缓存，还是不能丢的工作区和记录。[讲义，实际 PDF 第 43 页](14_agent_serving.pdf#page=43)

**工程拆分。** 报表任务的对话和执行控制状态保存任务标识、目前阶段、工具调用标识与确认情况。持久工作区保存代码、补丁、测试输出与版本。沙箱暂驻状态保存进程、热页、连接和缓存等。模型 KV 属于第四种状态，由推理服务管理。回收 GPU KV 不应删除文件。释放沙箱时要判断工作区已持久化且后续确实能重建环境。权限面还要单独校验谁能读写哪个工作区、调用哪个外部系统、提交什么修改。资源隔离和执行预算解决谁使用哪台机器及多少资源，业务授权决定工具能否落下某个结果。[讲义，第 43–44、48、50 页](14_agent_serving.pdf#page=43) · [TenonAgent，论文 §4](readings/TenonAgent_Virtualizing_Execution_Residency_for_Memory-Oversubscribed_LLM_Agents.pdf#page=5) · [YoloFS，论文 §4](readings/Don_t_Let_AI_Agents_YOLO_Your_Files_Information_and_Control_in_Agent-Native_Filesystems.pdf)

### 5.2 冷启动：提早启动，或少做启动中的工作

**SpecBox 把启动挪到生成期间。** 代码 Agent 正在生成工具调用时，流式输出中已经可能露出测试工具或环境类别。系统于是提前预热匹配的沙箱，在请求完整产生且经过正常验证后把工具交给它。还可从以前的工具轨迹得到跨步骤的沙箱依赖图，提前暖下一个可能用到的环境。假如模型要写 900 ms，预测在第 300 ms 足够明确，启动需 500 ms，沙箱会在第 800 ms 就绪，工具可在第 900 ms 开始。按需启动会在第 1,400 ms 才就绪。若预测到第 700 ms 才出现，只能盖住 200 ms。实验应一并统计预热命中、误启、资源时间和取消回收。论文还包含语义结果缓存与传输优化，整系统结果不能全部归因给预热。[讲义，第 46 页](14_agent_serving.pdf#page=46) · [SpecBox，论文 §3–5](readings/SpecBox_Speculative_Sandbox_Scheduling_for_Efficient_LLM_Agent_Serving.pdf)

![SpecBox 把沙箱启动放进模型生成的可重叠区间](figures/lecture-p46-specbox-prewarm.png)

**读图。** 在按需路径，boot 在 LLM 后。预热路径中 boot 放在 LLM 下面并与之重叠。工具动作仍从确认的调用开始，提前发生的只是环境准备。[讲义，实际 PDF 第 46 页](14_agent_serving.pdf#page=46)

**Readie 缩短启动本身。** 预先从常见脚本的包需求选一组较小的启动快照。执行时优先选覆盖需求且恢复代价低的快照，剩余依赖另装。一个面面俱到的大快照会把启动 IO 放大，快照太细又会增加长尾依赖的回补。原文图 3(a) 测的是含 pandas、PyTorch 和 NLTK 的定制镜像在无本地缓存、1 Gbit/s 链路下的首次就绪，耗时 17.4 s。图 3(b) 单独比较各包的导入路径，克隆启动快照在 0.29–0.42 s 就绪。这是两项相关的启动成本测量，具体数字依赖镜像、依赖和启动条件。离线包规划评估使用约 15,000 个公共和 LLM 合成脚本。报表项目的快照宜绑定运行时版本与依赖锁。可跨任务复用的启动镜像应排除任务私有文件及凭据。[讲义，第 47 页](14_agent_serving.pdf#page=47) · [Readie，论文 §2.1、§5](readings/Readie_Low-Latency_Code_Sandboxes_for_AI_Agents.pdf#page=3)

![Readie 对比拉取安装镜像与克隆已准备快照](figures/lecture-p47-readie-snapshot.png)

**读图。** 上行的大块包含抓取镜像和准备环境。下行变成克隆已有快照，两条示意条形的长度无法直接当成真实比例，原文给了各阶段的计时。[讲义，实际 PDF 第 47 页](14_agent_serving.pdf#page=47)

### 5.3 空闲期：重建工作环境，还是保存它并迁到慢层

**TenonAgent 将逻辑 Agent 与物理执行驻留分开。** 报表工具结束后，已保存的工作区和控制状态继续存在。若到达确认过可重启的边界，物理沙箱可以在压力下被回收。下一次需要操作时，从声明的环境与持久工作区重新物化。存在必要但不可重建的常驻进程时，例如前一步启动了供下一步调用的测试服务，则保留驻留。论文在动作边界选择是否驻留，执行期间用内核调度对超出内存判断的活动加以节制。降低一段时间的内存争用与能否安全丢掉进程是两项独立判断。[讲义，第 48 页](14_agent_serving.pdf#page=48) · [TenonAgent，论文 §4–5](readings/TenonAgent_Virtualizing_Execution_Residency_for_Memory-Oversubscribed_LLM_Agents.pdf#page=5)

![TenonAgent 保留 Agent 的身份和工作区，按阶段释放与重建沙箱](figures/lecture-p48-tenon-residency.png)

**读图。** 上方的身份与工作区一直存在。下方缓存标为 warm 后仍可能被释放，下一次工具到来再重建。虚线间隔说明可在工具之间移除驻留，工程上先确保该边界满足重建条件。[讲义，实际 PDF 第 48 页](14_agent_serving.pdf#page=48)

**Ambar 让状态还在，只把暂时用不到的页搬到别处。** 执行中的页尽量保持在本地 DRAM。短空档可能适合压缩或较近内存层，等用户的长空档才容许较慢层。系统对压缩、搬运和恢复做性能 profiling，从 Agent 所处阶段估计可用空档，提前恢复即将使用的热页。举个假设的例子，下一次测试预计在 3 秒后启动。把页迁到近层再恢复共需 0.7 秒，换到较慢的层则需 4 秒。前者还有 2.3 秒余量，后者可能让测试多等 1 秒。实际选型时还要测恢复耗时的第 95 百分位，为负载波动留余量。[讲义，第 49 页](14_agent_serving.pdf#page=49) · [Ambar，论文 §4–6](readings/Ambar_Memory_Management_for_Agentic_AI_Sandboxes_at_Scale.pdf)

![Ambar 的 Agent 阶段与内存分层对应](figures/lecture-p49-ambar-tiers.png)

**读图。** 从上往下预计空档变长。工具运行时需快速取页，等模型时只适合能较快恢复的层，等待人的空档才可能覆盖慢层成本。分层决策要同时关注回收和恢复。[讲义，实际 PDF 第 49 页](14_agent_serving.pdf#page=49)

**可接纳多少，最慢的一批要等多久？** [Ambar 第 9 页 §5](readings/Ambar_Memory_Management_for_Agentic_AI_Sandboxes_at_Scale.pdf#page=9)在回放时固定模型的回复和推理耗时，工具仍在各自沙箱执行。到达与空闲间隔来自生产轨迹，模型回复来自基准运行。主机有 128 GB 本地 DRAM、128 GB CXL 内存和 NVMe SSD，IAA 压缩使用实测参数模拟。基线为每个沙箱在整个生命周期保留内存。

![同一服务器在两类任务下接纳的 Agent 数](figures/ambar-agent-density.png)

先看[第 9 页图 20](readings/Ambar_Memory_Management_for_Agentic_AI_Sandboxes_at_Scale.pdf#page=9)两组的首尾两根柱。基线只能接纳 163 个，Ambar 接纳了到达序列中的全部 965 个。965 是这批实验提供的数量，图上无法读出再来一个是否仍能接纳。

![两种工作负载的任务完成时间第 99 百分位，左右纵轴刻度不同](figures/ambar-tail-time.png)

再看[第 10 页图 22](readings/Ambar_Memory_Management_for_Agentic_AI_Sandboxes_at_Scale.pdf#page=10)。在各自面板内对照同一对柱子。SWE-agent 的 P99 任务时间增加 6.3%，DABStep 没有增加。工具开始前能否及时恢复需要的页会影响等待时间。迁移到自己的系统时，先联合记录工具空档长度、恢复完成时间和下一次访问时间，查清哪些恢复落在了关键路径上。

### 5.4 检查点分别保护文件、运行状态和多条分支

**YoloFS 先暂存文件改动并留下可核查的变化。** 在报表工作区里，Agent 跑一次工具，系统将改动放入暂存层，记录快照，并呈现变更范围。用户确认后才提交到基础文件。若测试生成了错误数据，可回到改动前的快照。权限授权还在敏感动作时独立评估。文件系统快照不能自动撤回事务已提交的数据库、对外发出的通知或远程程序已经完成的动作。那些工具要有自己的预提交授权与幂等或补偿设计。[讲义，第 50 页](14_agent_serving.pdf#page=50) · [YoloFS，论文 §3–5](readings/Don_t_Let_AI_Agents_YOLO_Your_Files_Information_and_Control_in_Agent-Native_Filesystems.pdf)

![YoloFS 将命令的文件变化保存在暂存层，确认后再改基础文件](figures/lecture-p50-yolofs-staging.png)

**读图。** 命令 1、2、3 产生各自可检查的暂存状态。右侧基础文件的更新通过提交发生。沿这条路径可以看清“Agent 已改了一份副本”与“业务文件已正式改动”之间的授权点。[讲义，实际 PDF 第 50 页](14_agent_serving.pdf#page=50)

**Crab 关心哪些轮次有恢复价值。** Agent 连续读日志与配置的轮次可能只需重新获取现有文件，改变文件或产生后续仍需使用的运行状态的轮次应保存。论文在观察到的任务中，超过 75% 的轮次没有需要恢复的额外状态，用 OS 可见效果作为分类信号，再把有价值的检查点挪进等待 LLM 的时间。讲义第 54 页总表写“按轮次保存”，第 51 页和论文正文的机制是**在轮次边界判断，只保存有意义的轮次**。工程实现要验证如何辨认不可重复的状态，评估误判和恢复后结果的一致性。[讲义，第 51、54 页](14_agent_serving.pdf#page=51) · [Crab，论文 §2–4](readings/Crab_A_Semantics-Aware_Checkpoint_Restore_Runtime_for_Agent_Sandboxes.pdf)

**DeltaBox 关心已有很多检查点时怎样节省复制。** 报表修复先尝试方案 A，发现测试仍有两例失败，返回上一状态试方案 B。若每一步复制完整文件和进程状态，树搜索会花大量时间做复制和还原。DeltaFS 在文件系统里冻结当前可写层，再叠一层保存新写入。DeltaCR 增量保存进程状态并用冻结的模板恢复。回滚按对应版本切换文件层和进程状态，才能让测试读到与模板匹配的文件。讲义以毫秒级恢复机制为主题，具体常数取决于工作负载、运行环境和实际变更量，检查点也需生命周期管理。该段机制参照作者线上 v3，课程阅读目录仍保留 v2 旧归档。[讲义，第 52 页](14_agent_serving.pdf#page=52) · [DeltaBox，论文 §3–5](https://arxiv.org/abs/2605.22781v3)

![DeltaBox 记录各分支修改并从匹配的检查点回滚](figures/lecture-p52-deltabox-rollback.png)

**读图。** 1、2、3 对应薄的增量层。试过第三步后退到第二步时，文件层和恢复的进程模板需一起对齐。重复试验的收益来自复用不变部分，差异越多，增量越接近整体。[讲义，实际 PDF 第 52 页](14_agent_serving.pdf#page=52)

**BunshinRL 将活的工作区分叉给 rollout。** 同一个任务的多条 rollout 初始文件、依赖和许多内存页相同，分叉可共享这些页，写入时分支各自获得私有副本，即写时复制。256 个环境每个 4 GiB，独占约需 1 TiB。如果纯教学模型中每个分支只改 0.25 GiB、其余 3.75 GiB 都能共享，只计这些页则约为 $3.75+256\times0.25=67.75$ GiB。真实开销还包括独立页、进程与元数据、写放大和回收过程，随着分支改动增加共享收益会下降。作者在其测试配置中报告峰值内存最多降 43%，总内存消耗降至多 51%，端到端 rollout 时延降低 23%。这些数字使用论文定义的不同统计口径，不能从上面的纯共享算例推出。它还复用重复工具前缀的快照，该类复用要求工作区初始状态与工具语义匹配。[讲义，第 53 页](14_agent_serving.pdf#page=53) · [BunshinRL，论文 §2、§5–6](readings/BunshinRL_Whole-Workspace_Forking_for_Agentic_Reinforcement_Learning_Rollouts.pdf#page=7)

![BunshinRL 将同一次有状态的执行环境通过写时复制分给多条 rollout](figures/lecture-p53-bunshinrl-fork.png)

**读图。** 左边多条分支起于同一个任务，中间共享可用页面，右侧把已出现的工具前缀用于恢复。独立分支的验证要在各自文件和进程状态上运行。共享模板不能包含某一分支新增的凭据、授权或外部写入结果。[讲义，实际 PDF 第 53 页](14_agent_serving.pdf#page=53)

## 6. 把四层放回一条真实的任务链

**工程推导。** 在报表修复任务定义一个从接单、完成补丁和验证到用户可看到交付物的端到端 span。子 span 记录模型请求及副本、队列与预填充、命中和换入、工具执行、沙箱就绪与回收、业务写入确认。至少能用任务 ID、轮次 ID、调用 ID 和工作区版本把它们串在一起。不要把每层的 p95 直接相加。同一条链可以有并发，独立分位数也可能来自不同任务。应在实际慢任务样本上按依赖时间线定位关键路径。[讲义，第 21–22、43、55、58 页](14_agent_serving.pdf#page=55)

| 从慢轨迹看到的现象 | 第一处要核对的数据 | 按机制选择下一步 |
|---|---|---|
| 同一长历史在不同副本反复预填充 | token 前缀身份、路由候选、命中 token、排队时长、KV 跨节点传输 | 先看会话黏性或选两候选。P/D 架构再看是否可只在 D 追加 |
| 平均 TTFT 不高，短工作流却等很久 | 每个程序的累计等待、最后一步在队列的时长、依赖的合流点 | 看能否提供程序 ID、已获服务、已知数据依赖或稳定的剩余工作估计 |
| 工具结束后的 TTFT 跳高，显存一直满 | 工具空档长度、过期或逐出记录、被删 token、重算与回填 | 按工具恢复代价处理保留、换出或 TTL，稳定工作流可增加下一步信号 |
| 流量降了，系统还在低吞吐、高预填充状态 | 活跃会话、每个会话历史量、完成率、入口排队、拒绝量 | 先找重算和长驻留是否形成正反馈，做会话级准入和过载回放 |
| GPU 用量平稳，工具开始前时延和内存猛增 | 冷启动与恢复耗时、驻留状态、页恢复、工具实际工作时长与 OOM | 按瓶颈做预热、快照启动、空闲分层或重建，并核查能否忠实恢复 |
| 多个候选补丁大多相同，分支重试慢 | diff 量、复制与检查点开销、分支共享率、恢复后的测试结果 | 固定可复现的基线状态，评估增量快照、写时复制和回滚边界 |

**实验设计，未运行。** 固定模型、分词与任务集版本，记录同一批带工具空档的请求序列。给路由分别上最轻队列、仅缓存亲和、亲和加负载三个对照，再比较首轮与后续轮的 TTFT/TPOT。给缓存比较基线 LRU、短保护与会话准入，观察突增前、期间、结束后是否恢复。给沙箱比较按需启动、有预算预热和快照恢复，同时核对固定测试与最终补丁仍一致。增加一组短会话和一组工具暂停长且有方差的任务，报告 p50/p95/p99 任务耗时、SLO 内完成量、单位成功任务资源消耗、拒绝和重试。如果重放仅按录制时间发送离散模型请求，任务后续轮不会因前一轮变慢而自动后移，会漏掉依赖与拥塞的反馈。用固定负载对照时保留依赖图与外部到达过程。这个问题是官方测量、trace 和模拟阅读组提供的补充视角。[官方阅读，Workloads, traces, and evaluation](../site/readings/dec-02.html) · [XPerf，论文](readings/Benchmarking_LLM_Serving_Systems_for_Agentic_AI_Workloads_with_XPerf.pdf) · [BASIN，论文 §3、§7](readings/When_Cache_Pressure_Becomes_a_Trap_Metastability_in_Agent_Serving.pdf#page=3)

讲义末尾把学期前半的上下文预算、编排、复用和评测与后半的 KV 容量、调度、投机执行和性能测量连起来。本课的设计问题是跨层共享什么信息。把程序阶段、资源和依赖显式化，路由器就知道什么会回来，调度器知道它在哪个节点，缓存层知道保留多久，沙箱知道哪份状态可释放。共享信号仍应保留可观测的误差和回退路径。作业关联按讲义包括 Mads-Lens、Mads-Loop、Mads-Opt、Mads-Serve、Mads-Stack；截止和要求以各官方入口为准。[讲义，实际 PDF 第 55–59 页](14_agent_serving.pdf#page=55) · [课程总入口](../README.md)

## 7. 自测与参考答案

1. **路由选哪个。** A 命中 9,000/10,000 token、排队 450 ms，补算 30 ms。B 不命中、排队 20 ms、补算 200 ms，其他时间一样。最小化 TTFT 选谁？若 A 排队降到 150 ms，答案会变吗？
2. **同样按程序调度，Agentix 与 Pythia 为什么不一定选同一个任务？** A 已获 200 ms 服务，只剩约 20 ms。B 已获 60 ms 服务，还有约 150 ms。
3. **PPD 为什么能在 D 上算 1,024 token 却较少挡住解码？** 新一轮传入的 1,024 token 都是新输入，怎样判断它是否是 append-prefill？
4. **切哪个位置。** 两个会话共享系统提示。A 私有历史的一段原文被改了，两个历史的最后 4,000 token 字面相同。能否直接用 Penelope 的思想复用 A 修改前的后缀？
5. **为什么高峰过后还是慢？** 新会话到达率已恢复，缓存持续低命中、重算增多、活跃会话数偏高。在准入时只盯平均请求数会漏掉什么？
6. **有快照的沙箱能撤销什么？** 报表 Agent 在本地生成补丁，并通过外部系统提交了一条通知，随后测试失败。系统回滚工作区后，哪些可以恢复？
7. **使用率 90%、命中率 85% 就要砍半并发吗？** 能否拿 BASIN 的实机增益说明预测下次峰值一定准确？

**参考答案**

1. 最初 A 约 480 ms，B 约 220 ms，选 B。A 排队降到 150 ms 后约 180 ms，选 A。命中省下的补算须与排队放到同一时间口径。
2. Agentix 的 least-attained-service 觉得 B 已拿到的服务较少。Pythia 若相信剩余估计，倾向先结束 A。需要给延迟和公平规定优先级，再考虑是否让短任务长期被新程序插队。
3. D 持有历史 KV，新输入可以在连续历史上追加。原论文观察的干扰差异还依赖上下文长度、内核和当前解码 batch。仅知新增长度不够，还需确认实际历史命中、模型兼容、传输和当前 TPOT 目标。
4. 不能直接复用。后缀的 KV 在旧历史与原位置下得到，前文内容变了，后缀的内部状态也可能变。Penelope 的缺口恢复前提是原历史在需求中仍一致，改变历史需按新前缀重新判断。
5. 平均到达率说明入口速度，活跃会话数和历史总量说明现在有多少会话状态要占缓存。重算延长退出时间，退出慢又进一步积压，准入应同时观察总历史占用、会话完成率和峰值预估。
6. 工作区快照覆盖的补丁和文件内容可以回滚。若保存了相容的进程检查点，可恢复受支持的运行状态。外部通知需要调用前授权、幂等记录和外部服务自己的补偿动作，文件回滚不会撤回它。
7. 在 CONCUR 的论文参数下保持窗口，因为收缩还要求命中率低于 20%。BASIN 的实机原型使用当前上下文。要分离预测器的贡献，需固定其余策略，对照当前量与预测量，并检查预测误差、新会话等待和被拒比例。
