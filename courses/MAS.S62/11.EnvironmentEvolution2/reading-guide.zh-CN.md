# 第 12 周：环境演化（二）——世界怎样变化，结果怎样评分

官方大纲把 **Environment evolution 2** 排在 **2026-11-25**。截至 2026-12-12，公开课表的讲义链接仍为占位，本导学根据该主题的七篇指定阅读编写。所有页码都指各 PDF 从 1 开始的实际页序。[课次来源](SOURCES.md) · [课表冲突记录](../SCHEDULE_OVERRIDES.json)

[第 11 周](../10.EnvironmentEvolution1/notes.zh-CN.md)把环境理解为能够接收 Agent 尝试、观察结果并给出反馈的系统。本周拆开两个容易混在一起的设计问题。第一，Agent 执行动作后，谁决定发生什么？答案可以是数据库代码、人写模拟器或学得的模型。第二，任务结束时，谁决定结果是否符合要求？答案可以是测试、人工量表或模型裁判。状态变化准确，仍可能评错一份开放式回答。评分标准写得细，也无法弥补状态变化不符合真实系统。

## 1. 有规则可执行时，让代码维护事实

**Agent World Model 论文 §3–5。** AWM 先为一个场景生成可通过 API 解决的任务，再据任务生成 SQLite 表结构和初始数据、Python 实现及 MCP 工具接口。数据库维护内部状态，工具定义允许的动作，返回结果只是状态的一部分。这形成部分可观测环境。比如在订单结算任务里，Agent 通过查询和变更 API 工作，余额变动、不合法操作和事务约束由后端实现，不必每一步都让模型猜测订单状态。[AWM，图 2、pp.3–5](readings/Agent_World_Model_Infinity_Synthetic_Environments_for_Agentic_Reinforcement_Learning.pdf#page=3)

![AWM 生成可执行环境的步骤](figures/awm-p003.png)

从场景和任务开始，沿箭头找到数据库、API 和验证环节。[AWM，第 3 页](readings/Agent_World_Model_Infinity_Synthetic_Environments_for_Agentic_Reinforcement_Learning.pdf#page=3)

AWM 的 code-augmented judge 先取数据库执行前后的结构化差异，再结合操作轨迹给出 Completed、Partially Completed、Agent Error 或 Environment Error。正常终止的任务奖励分别为完成 1.0、部分完成 0.1、其余 0.0。训练另有工具调用格式校验，触发提前终止时得负分。区分环境故障和求解器错误有助于诊断，虽然这两类在正常终止时都可得到同样的任务奖励。论文的 8B 模型在 BFCLv3 总分由 53.83 升至 65.94，但幻觉分项由 76.42 降至 70.80。论文讨论了“训练偏向调用工具”这一解释，保留对拒答和无适用工具场景的独立测试。[AWM，奖励 pp.5–6、表 4 p.7](readings/Agent_World_Model_Infinity_Synthetic_Environments_for_Agentic_Reinforcement_Learning.pdf#page=5)

**POET 论文算法 2。** 想象训练池里有两条赛道，一条有台阶，一条有沟壑。每条赛道都配一名正在训练的双足行走者。先让它们各自在自己的赛道上学习。到迁移轮次，去台阶赛道的是沟壑策略及由它得到的候选，比较对象是台阶赛道当前的策略。只有候选在这条目标赛道上得分更高，才把它保留为该赛道的新起点。原来的沟壑赛道还可继续训练。这个教学例子解释了为什么要维护多个配对：在某一条赛道暂时学不到的动作，可能已经在别处学到了。另一个更新周期才负责从现有地形生成新地形，筛去太难和太容易的候选，优先保留新颖的地形。两个周期都沿用同一套物理规则，证据来自论文所测的地形和训练设置。[POET，算法 2、pp.6–8](readings/Paired_Open-Ended_Trailblazer_POET_Endlessly_Generating_Increasingly_Complex_and_Diverse_Learning_Environments_and_Their_Solutions.pdf#page=8)

![POET 配对环境、策略并尝试迁移的主循环](figures/poet-p008.png)

先找逐对优化的部分，再找跨环境测试已有策略的调用。[POET，第 8 页](readings/Paired_Open-Ended_Trailblazer_POET_Endlessly_Generating_Increasingly_Complex_and_Diverse_Learning_Environments_and_Their_Solutions.pdf#page=8)

## 2. 规则难写时，怎样学习动作之后会发生什么

**以下是三篇论文的方法比较。** 令 $o_t$ 为第 $t$ 步观察，$a_t$ 为动作。世界模型可从历史及动作预测下一步观察的分布，例如 $\hat p(o_{t+1}\mid o_{\le t},a_{\le t})$。许多实现会先压缩观察，并在隐空间预测，再把结果解码。一个视觉上可信的预测仍可能把关键状态预测错。对要闭环训练的 Agent，更关键的问题是模型有没有正确响应动作，而且滚动多步之后仍保持因果和状态一致性。

| 论文 | 怎样学习交互 | 怎样检验证据 |
|---|---|---|
| [World Models](readings/World_Models.pdf#page=3)，v4 | 视觉编码器 $V$ 压缩帧，循环模型 $M$ 根据历史和动作预测隐变量变化，小控制器 $C$ 选择动作。Doom 实验用模型的“梦境”训练控制器，再回到原游戏测。 | 论文 §4.3–4.4 观察到控制器会利用训练模型与真实游戏的差异。在表 2 中，温度 0.10 的梦境均分为 2086，原游戏均分仅为 193，温度 1.15 的原游戏均分为 1092。表中是该任务的实验结果，原环境分数来自各温度下的 100 次测试。只看梦境得分会得出不同的选型结论。 |
| [Genie](readings/Genie_Generative_Interactive_Environments.pdf#page=4)，v1 | 视频 tokenizer 压缩帧，latent action model 用帧之间的变化学习离散动作，dynamics model 用历史帧与动作预测下一帧。交互时由用户选择潜动作码。 | 潜动作码在训练视频中没有人工标注。多段轨迹可展示动作的一致性和可控性，评估任务成功仍需定义有效状态和独立奖励。 |
| [Training Agents Inside of Scalable World Models](readings/Training_Agents_Inside_of_Scalable_World_Models.pdf#page=4)，v1 | Dreamer 4 用因果 tokenizer 和可交互 dynamics，从离线数据学习世界模型，再让行为克隆初始化的 Agent 在想象中以 RL 优化。 | Minecraft 结果要回原游戏测。图 3 和 §4.1 报告石镐里程碑约 90%、铁镐 29%、钻石 0.7%。作者用过既有离线游戏数据，另报告用户在模型内主动交互的对照。 |

![World Models 的梦境与真实环境得分](figures/wm-p010.png)

沿同一温度所在行对照两种分数，看在哪个环境评价会改变选型。[World Models，第 10 页](readings/World_Models.pdf#page=10)

![Dreamer 4 的世界模型结构](figures/dreamer4-p004.png)

左图看视频帧怎样通过分词器变成隐变量，右图看时序模块怎样结合动作与历史预测下一状态。[Dreamer 4，第 4 页](readings/Training_Agents_Inside_of_Scalable_World_Models.pdf#page=4)

![Dreamer 4 回到 Minecraft 的里程碑表现](figures/dreamer4-p009.png)

按里程碑逐项看成功率。即使先学会获得石镐，后面的铁镐和钻石仍有很大落差。[Dreamer 4，第 9 页](readings/Training_Agents_Inside_of_Scalable_World_Models.pdf#page=9)

Genie 的训练视频没有记录手柄按键，玩家后来怎么能操控画面？先看训练阶段。模型拿到连续画面，把能解释前后两帧变化的信息压缩成离散的动作编号。图 3 的蓝色分支编码画面，黄色分支推断动作。橙色的动态模型同时使用两者，学习预测下一帧。

![Genie 从无动作标注的视频学习](figures/gen-p004.png)

图 3 展示整个训练过程。下方的图 5 放大了黄色分支。动作编号如果丢掉了“向右移动”这类关键信息，就更难用先前画面和这个编号还原后面的画面。预测误差给了这一分支学习信号。[Genie，图 3、5，第 4 页](readings/Genie_Generative_Interactive_Environments.pdf#page=4)

![Genie 从前后帧推断潜动作的编码器与解码器](figures/lam-p004.png)

交互时，未来的画面还没有发生。看图 8，玩家选择一个动作编号，动态模型用此前画面和这个编号预测下一帧，解码后的新画面接回历史。编号的含义由模型从视频中学到。要检验一个编号是否稳定表示向右，可以固定起始画面，只换编号，看两条轨迹怎样分开，再换一个起始画面复查。最后这一步是教学上的检验设计。[Genie，图 8，第 5 页](readings/Genie_Generative_Interactive_Environments.pdf#page=5)

![Genie 交互时输入动作码并生成下一帧](figures/gen-p005.png)

**工程推导。** 如果有权威状态机，先用它生成转移；若只有历史轨迹且人工模拟成本高，就先比较模型与真实系统在同一动作下的后果。以订单任务为例，一段仿真日志可以看起来合理，却把一笔重复退款建成两笔有效退款。测试应同时检查操作结果和不可见账本，并用同一初始状态比较“无退款”“退款一次”“重复请求”。长序列还要设置多步一致性检查，关注净额、退款去重和不同客户端同时请求时的状态。仿真内部的高分只是进入真实回放检查的依据。

## 3. 当答案好坏含有判断，评分标准能怎样变化

**Rubrics as Rewards（RaR）论文 §2–4。** 开放式问题可以列出每题的评分项，写清裁判能观察的证据、优先级和常见错误。这份评分标准就叫 rubric。显式评分逐项判定是否满足，按权重计算通过比例。隐式评分把条目和重要程度一起交给模型，让它用 1 到 10 的 Likert 量表打一个整体分，再归一化为奖励。前者容易追踪分差，后者能利用条目之间的关联，诊断时更依赖裁判说明。[RaR，式 1–2，第 3 页](readings/Rubrics_as_Rewards_Reinforcement_Learning_Beyond_Verifiable_Domains.pdf#page=3)

**教学算例。** 一份退款解释说对了净额，却没有给出可核查的账本事件。假设两项分别为必需和重要，照论文的权重，显式奖励是 $(1.0×1+0.7×0)/(1.0+0.7)≈0.59$。隐式裁判可能认为没有证据就无法相信净额，给整份解释低分。后一种判断要看裁判实际输出。论文在医疗和科学两个领域分别用 Qwen2.5-7B 做 GRPO 训练，比较直接打分、看参考答案打分、使用通用条目和逐题生成条目。[RaR，§4.1–4.5，第 4–5 页](readings/Rubrics_as_Rewards_Reinforcement_Learning_Beyond_Verifiable_Domains.pdf#page=4)

![RaR 图 2 对比不同训练奖励下的 HealthBench 总分、分项表现和 GPQA-Diamond 准确率](figures/rar-p006.png)

**固定一张通用评分表会怎样？** 左图每组彩柱表示五个维度，读总分要找横虚线。直接给回答打分（Direct-Likert）得到 25.5%，加入参考答案后为 28.9%。用“信息正确”“表述简洁”等通用条目等权评分，反而只有 12.5%。再看这组蓝柱，沟通质量得分接近 60%，单看这根柱子会把整体优劣读反。逐题生成条目后，显式加权和隐式整体打分分别为 29.7% 和 31.2%。这里比较的是用不同奖励训练出的模型在 HealthBench 上的表现，训练时由 GPT-4o-mini 给每题采样的 16 个回答打分，评测另用医生制定的条目。[RaR，图 2，第 6 页](readings/Rubrics_as_Rewards_Reinforcement_Learning_Beyond_Verifiable_Domains.pdf#page=6) · [训练和评测设置，第 4–5 页](readings/Rubrics_as_Rewards_Reinforcement_Learning_Beyond_Verifiable_Domains.pdf#page=4)

右图换成科学选择题，纵轴是 10 次运行的平均准确率，误差线表示 95% 置信区间。带参考答案直接评分、逐题显式和逐题隐式三组分别为 36.5%、36.9%、37.6%。后两组均值只差 0.7 个百分点，不能凭柱高认定隐式方法总是更好。通用条目与逐题显式条目之间还同时改变了权重，若想单独判断“针对题目写条目”有多大作用，可以再加一组逐题生成、等权汇总的对照。这是实验设计建议。[RaR，§4.4–5，第 5–6 页](readings/Rubrics_as_Rewards_Reinforcement_Learning_Beyond_Verifiable_Domains.pdf#page=5)

**DR Tulu 论文 §2–5。** 逐题写好一套条目后，如果训练中出现新的错误，如何修订这道题的评分标准？RLER 为每道训练题维护评分项缓冲区。先从独立检索结果生成一组持久条目；训练时结合一组回答和搜索轨迹补充正向发现与常见错误。对同组候选逐条评分，从活动条目中移除无区分度者，再按标准差保留前 $K$ 条，控制裁判成本。持久条目继续保留。训练还加入格式、搜索和引用反馈。缓冲区改变的是任务的奖励信号，Agent 权重通过在线 RL 更新，搜索工具负责检索证据。论文的跨模型比较应按数据集和预算理解，例如图 1 的查询成本来自 ScholarQA-CSv2，纵轴则用多个长文评测聚合分数。[DR Tulu，图 2、表 1](readings/DR_Tulu_Reinforcement_Learning_with_Evolving_Rubrics_for_Deep_Research.pdf#page=3) · [算法 1](readings/DR_Tulu_Reinforcement_Learning_with_Evolving_Rubrics_for_Deep_Research.pdf#page=18)

![DR Tulu 的动态评分项与训练反馈](figures/drt-p003.png)

沿一组回答追踪怎样补充评分项、评价输出，再把反馈送回训练。[DR Tulu，第 3 页](readings/DR_Tulu_Reinforcement_Learning_with_Evolving_Rubrics_for_Deep_Research.pdf#page=3)

**教学推导。** 保持同一个订单结算工作区，再让 Agent 输出给审计人员看的异常解释。账本结果可用程序验证，异常说明则可用“引用了正确事件”“金额和时区推理能回到数据”“区分确定结果与缺失信息”等条目判断。两份回答都用了标准标题，这条在当前组内没有区分度，却仍可作为发布契约保留。新 rubric 若只因喜欢引用长文而得分分散，分散度也不会让它成为好标准。可以为每条记录来源证据、变更理由、正反例和审阅人，并以独立人工作品复核。

## 4. 用对照定位改进来自哪里

**工程实验设计，尚未执行。** 固定外部测试的订单样本、真实状态机、盲审评分版本和推理预算。先围绕一个变量改动，避免同时换环境、求解模型与评分标准。

1. 测状态变化。记录同一固定动作序列在真实系统与仿真中的结果，观察退款终态、重复动作和跨日归属。按时间跨度、题族与罕见操作切片，测仿真误差和随步数累积的趋势。
2. 测评分质量。用同一批产物对比程序不变量、固定 rubric 和动态 rubric。记录裁判与人工审阅的分歧、裁判版本与费用，按条目追踪分歧来自来源不足还是标准含糊。
3. 测训练收益。条件允许时，在同一基础模型上分别只改任务池、只改奖励和两者都改。保持留出评测和准入预算可比，同时记录训练计算和每个独立认可的有效样本成本。动态 rubric 的版本和训练题归属应随 checkpoint 一起保存，避免回放时误用当前奖励。
4. 设回退条件。若仿真得分提高但真实轨迹的失败率上升，先检查反事实转移和长程状态，再检查评分漂移。固定审计集重复评分漂移时，暂停用新版本训练，保留上一个可比的检查点。

## 5. 自测

1. **为什么 AWM 名为 world model，却和 Genie 的转移实现不同？** AWM 在调用前合成数据库与代码，实际每步由程序改变状态。Genie 从视频学习动态，生成下一帧。它们都提供交互接口，转移的来源与误差不同。
2. **为什么 POET 要尝试跨环境转移？** 一个障碍训练出的技能可能正是另一环境所缺。主动测试已有策略，让分支之间互相提供起点。是否采用由目标环境评分决定。
3. **视频里看起来正确，可以用来直接给长程策略定分吗？** 先测动作确实改变对应对象，接着检查多步关键状态能否保持。用于评价策略时还要在原环境或独立验证器复核。
4. **为什么 DR Tulu 的某个条目零方差，还可能有保留价值？** 对当前这组答案它无法形成相对更新信号，长期输出仍可能需要满足该要求。持久条目、准入规则和独立评测可以保留这个约束。
5. **训练分数升了，两项对照怎样告诉你是环境还是裁判带来的？** 固定裁判比较不同训练环境，再固定环境比较不同训练裁判。最终由同一外部环境和固定评分协议比较求解表现，才能察看两种因素各自和同时变化的结果。
6. **RaR 的通用条目组沟通质量很高，为什么不能据此判断模型整体更好？** 这只是一个维度。图 2 左侧的横虚线给出总分，该组只有 12.5%，低于直接打分组的 25.5%。还应检查任务专属要求有没有进入训练奖励。

七篇原文版本与本地文件见[课次来源](SOURCES.md)。导学中的订单案例和对照均为教学推导，未运行模型、服务或论文实验。
