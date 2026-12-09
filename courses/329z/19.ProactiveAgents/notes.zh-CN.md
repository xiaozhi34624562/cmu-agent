# 第 19 课：Proactive Agents（主动式智能体）

Stanford CS329Z · 2026-12-02 · Diyi Yang · [讲义（59 页）](slides/lecture19.pdf) · [来源和录像](SOURCES.md)

## 1. 什么时候值得抢在用户开口之前？

一位基金研究员明早九点要讨论某家公司的最新公告。今晚公告来了，他正在开另一个会。对话 Agent 等他回来问“帮我看公告”。主动式 Agent 可以自己注意到公告与明早会议有关，先准备一份带出处的私人草稿，再判断现在值不值得提示。即使判断他肯定需要材料，向同事发送草稿仍要单独确认授权。这个场景是本文用于分析工程取舍的例子。[讲义第 5–8、12–16 页](slides/lecture19.pdf#page=5)

![同一封会议邮件触发的两种交互](figures/lecture-19-p007-reactive-vs-proactive.png)

同一封会议邀请，左边由用户要求安排，右边由 Agent 先建议，用户仍决定是否安排。比较两边是谁先发起，以及动作何时得到准许。[讲义实际 PDF 第 7 页](slides/lecture19.pdf#page=7)

讲义先回顾用户模型、描述熟练操作过程的 GOMS/KLM、从过往行为学习的界面 Agent，以及 Horvitz 的**混合主动性**。它们分别解释了建模用户、识别操作过程、从观察中学习和分配主动权。混合主动性允许用户发起、打断、撤回和修正，也允许系统在证据和收益充分时先提议。它早于 LLM。现在模型可以理解多种上下文，工具可以触及日历和文件，跨会话记忆保留线索，注意力、权限和运行成本也成为设计的一部分。[讲义第 4–13 页](slides/lecture19.pdf#page=4) · [Horvitz，CHI 1999 原文](../../11-768/19.HumanAgentInteraction/references/Principles_of_Mixed-Initiative_User_Interfaces.pdf#page=1)

## 2. 感知：服务常驻，每一轮运行可以很短

把课堂第 15 页的四步顺着案例走一遍。**感知**收到公告发布事件，**建模**从用户明确启用的日历取得明天的讨论主题，**预测**用户之后可能需要整理公告依据，**行动**先生成草稿，再判断合适的提示时机。系统要能回答三个问题。什么事件值得唤醒它，为什么现在值得打断，反馈如何影响下一次。[讲义第 14–16 页](slides/lecture19.pdf#page=14)

![传统 Agent 架构中新增的触发、提示门与反馈](figures/lecture-19-p016-components.png)

三条橙色是触发、提示门和反馈。一条公告可以唤醒系统，提示门仍可以选择只保存草稿，用户反馈再用于下次判断。[讲义实际 PDF 第 16 页](slides/lecture19.pdf#page=16)

讲义中的事件驱动常驻设计把工作拆成短轮次。外部事件或计时器向收件箱投递，运行读取本轮所需的记忆，通过权限检查后调用工具，更新状态，按需把结果交给发件箱。用户的回应可以成为下一次事件。会话在轮次结束后可停止，持久状态包括事件、记忆和结果。连续观察型方案仍有采样、过滤和持久化成本。[讲义第 17–20 页](slides/lecture19.pdf#page=17) · [Anthropic，Building always-on agents](https://claude.com/resources/articles/building-always-on-agents)

![事件收件箱、记忆、权限和发件箱的运行回路](figures/lecture-19-p020-always-on-loop.png)

从左侧收件箱追踪一次运行。中央的记忆与权限各管一件事，右侧发件箱也可以没有需要送出的消息。下方的回路是用户响应重新进入收件箱。[讲义实际 PDF 第 20 页](slides/lecture19.pdf#page=20)

讲义对照了三种侧重点。OpenClaw 的示意由消息和定时自动化唤醒，网关运行在设备端，可接云端模型，技能、插件与 MCP 给它动作能力。Anthropic 把收件箱、计时器、记忆、权限和发件箱拆为运行部件。GUM 的关键是把观察变成带置信度的用户命题，再支持建议。三列可以组合。网关在哪运行、数据在哪推理需要分别核对。[讲义第 17–22 页](slides/lecture19.pdf#page=17) · [固定提交的 OpenClaw 官方 README](references/OpenClaw_Your_assistant_on_your_devices_in_your_chats.md)

![三种常驻设计的触发、持久状态和动作](figures/lecture-19-p022-always-on-three-designs.png)

横向比较同一行。先确认是什么唤醒系统，再确认会话结束留下什么，以及下一轮从哪里继续。[讲义实际 PDF 第 22 页](slides/lecture19.pdf#page=22)

**工程例。** 公告源可能重推同一条消息。用事件 ID 和资料版本合并重复项，记录`待处理 → 已出草稿 → 已提示或延期`。每个状态保留本轮用到的会议和原文页码。服务重启时，根据已保存的状态恢复，用发件箱中的投递记录防止重复发送。可先查有没有收到事件，再查为什么被合并、为何未过提示门、是否拿到了实际投递回执。

## 3. 建模：GUM 把看见的事情变成可修订的命题

一条日志说明“用户此次先看现金流量表”，命题则是“读定期报告时，他通常先核对现金流”。前者是一次观察，后者把多次证据组织起来，能在下一次任务里复用，也需要可撤回。GUM 的观察器收集视觉或消息更新，审计模块先判断数据流是否符合当时的用途和共享规则。合适的观察进入构建命题阶段，再经过三步。

1. **提出**候选命题及置信度，保留它从什么观察推出来。
2. **检索**语义相关的旧命题，避免看到一条新线索就另存一段互不相干的摘要。
3. **修订**命题集合。新证据可以提高或降低既有置信度，也可以合并重复项、更新内容或跳过这次写入。

在投研例中，不同报告日的新证据可以帮助判明是稳定偏好还是临时目标。当用户说明这周需要改看负债期限结构，应将临时条件保留在当前任务中，并允许他纠正旧命题。这是基于 GUM 的工程推导。[讲义第 23–26 页](slides/lecture19.pdf#page=23) · [GUM 原文 §5，图 4](readings/Creating_General_User_Models_from_Computer_Use.pdf#page=10)

![GUM 审计观察并生成、检索、修订命题](figures/lecture-19-p025-gum-update.png)

先看左上被挡住的敏感输入，再沿下方看候选命题如何找到旧记录。右侧的置信度更新和重复合并表明这份记忆可以被改写。[讲义实际 PDF 第 25 页](slides/lecture19.pdf#page=25)

**阅读证据。** 邮件实验覆盖 18 人及 3,600 封邮件，约 76.2% 指参与者判为正确的命题所占比例。校准关心的是“模型对一组命题报出约 70% 置信度时，最后约有多少命题真的正确”。第 28 页图中，多数橙点在理想对角线上方，表示该实验里模型给出的置信度往往低于实际正确率。GUM 原文表 1 对照完整方法和消融，命题准确率差异未达到显著，完整方案的 Brier 分数约 0.17，无检索时约 0.36。Brier 是预测概率与二元观察结果之间的均方差，越小越好。命题用于某次任务是否恰当需要另验。[讲义第 28 页](slides/lecture19.pdf#page=28) · [GUM 原文 §§6.2–6.4，表 1、图 6](readings/Creating_General_User_Models_from_Computer_Use.pdf#page=12)

![命题置信度与实际正确比例的校准曲线](figures/lecture-19-p028-gum-calibration.png)

横轴是置信度，纵轴是对应分组的实际正确比例。看橙点离理想虚线有多远以及位于哪一侧，两者分别回答偏差多大和偏乐观还是偏保守。[讲义实际 PDF 第 28 页](slides/lecture19.pdf#page=28)

GUMBO 是建立在用户模型上的主动助手，能生成和提前准备建议。讲义第 29 页报告 7 分量表中约 10% 的建议得到 7 分，约 46% 得到至少 5 分。论文另报告，5 位参与者先经历 24 小时不显示建议的积累期、再主动使用 4 天，约 25% 的建议获 6 或 7 分。用户也会拒绝一些虽然准确、却显得武断或越界的推断。命题正确率、建议有用率和用户选择分享的信息各有独立证据。[讲义第 26、29 页](slides/lecture19.pdf#page=29) · [GUM 原文 §§4.3、8.1–8.4](readings/Creating_General_User_Models_from_Computer_Use.pdf#page=14)

## 4. 预测：LongNAP 试着预测一串接下来的事件

设 $E_{t-k:t}$ 是当前时刻之前可见的一段操作历史，$E_{t+1:t+h}$ 是紧随其后的 $h$ 个事件。Next Action Prediction 学的是如何根据第一段预测第二段。原论文主实验使用 16 个过去事件预测 8 个未来事件。事件可以是“打开文件”“翻到某个区段”这样的语义动作。对照实验前先把时间切开，预测时只允许检索在当时已出现的记忆。[讲义第 31–38 页](slides/lecture19.pdf#page=31) · [LongNAP 原文 §§4.1–4.2](readings/Learning_Next_Action_Predictors_from_Human-Computer_Interaction.pdf#page=9)

![NAPsack 从截图和输入事件生成动作标注](figures/lecture-19-p034-napsack-labeling.png)

一帧截图和一次按键可以被整合为一条语义动作。讲义所列约 1,800 小时屏幕使用、190 万截图和 36 万条标注动作对应三种不同单位。[讲义实际 PDF 第 34 页](slides/lecture19.pdf#page=34)

原论文的两阶段设计可以类比投研案例。先根据用户刚看到的公告形成检索线索，查询其既有同类工作历史。LongNAP 用模型根据当前观察生成的推理文本做 BM25 查询，取回相关观察和以前生成的推理记录。第二阶段把这些结果与近期观察合用，再预测未来动作序列，例如先定位上期同口径，再把关键差异放到小组草稿。训练时用后续**真实发生的轨迹**评分并通过 GRPO 优化，论文在训练阶段把候选中评价较好的预测推理写回记忆。产品部署时无法立刻看见未来得分，更新可能影响决策的记忆要有可用的反馈或验证路径。[讲义第 35–38 页](slides/lecture19.pdf#page=35) · [LongNAP 原文 §§4.1–5.2，图 4](readings/Learning_Next_Action_Predictors_from_Human-Computer_Interaction.pdf#page=8)

![LongNAP 先检索再预测的两阶段流程](figures/lecture-19-p036-longnap-retrieve-predict.png)

顺着右侧从当前观测产生查询、找回记忆、再推断未来动作。左侧四行分别写了查询、检索、融合和输出的条件。[讲义实际 PDF 第 36 页](slides/lecture19.pdf#page=36)

![LongNAP 对照实验与不同用户之间的训练曲线](figures/lecture-19-p037-longnap-results.png)

左侧竖轴是预测与真实未来动作的评委相似度，右侧各条灰线反映不同用户的效果。先固定指标，再看均值和个体差距。[讲义实际 PDF 第 37 页](slides/lecture19.pdf#page=37)

**阅读证据。** 论文表 3 对 20 个单用户模型按时间留出，LongNAP 平均相似度相对最强 Gemini few-shot RAG 提高约 39.4%。这是 0–1 相似度评分的相对变化。以约 0.5 相似度为门槛，单次预测的 `pass@1` 为 17.1%，抽 20 条有任一条超过门槛时为 36.3%。后一个指标需要多次采样和事后对照，线上无法凭它选中没有真值时的正确输出。相似度高说明猜得接近用户下一步，用户可能仍想自己做。同一论文还用不同参与者切分测试新用户，并保持每人独立记忆，跨用户效果应查看另一组结果。[LongNAP 原文 §§5.1–5.4，表 3、图 9](readings/Learning_Next_Action_Predictors_from_Human-Computer_Interaction.pdf#page=12)

## 5. 行动：概率、收益和打扰成本要一起算

会猜到用户下一步也可能不该弹窗。GUMBO 按第 27 页比较现在提示与继续保持安静的期望效用。记 $p$ 是建议有用的概率，$B$ 是有用时得到的净收益，$C_{\mathrm{FP}}$ 是不需要却被打扰的代价，$C_{\mathrm{FN}}$ 是错过帮助的代价，两个代价都用非负数表示。此简化模型把“现在安静且确实不需要”的收益设为 0。[讲义第 27 页](slides/lecture19.pdf#page=27) · [GUM 原文 §4.3.2](readings/Creating_General_User_Models_from_Computer_Use.pdf#page=8)

$$
E[U_{\mathrm{notify}}]=pB-(1-p)C_{\mathrm{FP}},\qquad
E[U_{\mathrm{quiet}}]=-pC_{\mathrm{FN}}.
$$

在 $B+C_{\mathrm{FP}}+C_{\mathrm{FN}}>0$ 时，提示的条件可写成 $p>C_{\mathrm{FP}}/(B+C_{\mathrm{FP}}+C_{\mathrm{FN}})$。

![GUMBO 比较打断与保持安静的效用](figures/lecture-19-p027-when-to-interrupt.png)

用同一个概率分别算两个选项。被误打扰和错过帮助是两种不同代价，前者放在主动提示的一边，后者放在安静的一边。[讲义实际 PDF 第 27 页](slides/lecture19.pdf#page=27)

**教学算例。** 草稿已生成，估计 $p=0.6$、$B=3$、$C_{\mathrm{FP}}=4$、$C_{\mathrm{FN}}=1$。提示期望为 $0.6\times3-0.4\times4=0.2$，保持安静为 $-0.6$，阈值为 0.5，提示有利。用户正在开会时把 $C_{\mathrm{FP}}$ 提到 10，阈值变为 $10/14\approx0.714$，提示期望降到 $-2.2$，就可以先留在私人待办里，到了合适时间重新判断。两种情况下都还没有获得发送草稿的授权。实际系统可用默认安静时段、冷却期和主题限制表达这些取舍。GUMBO 论文也发现独立评估每条建议会允许一批建议一起涌入，因此额外限流。[GUM 原文 §4.3.2](readings/Creating_General_User_Models_from_Computer_Use.pdf#page=8)

## 6. 评测：把时机、内容、边界和结果分别记录

讲义第 40 页给了四个观察点。记录**何时说或不说**，检查**内容是否贴合当时任务**，判断**数据和动作是否在允许的边界内**，再追踪**有没有真实完成或减少用户负担**。只问“用户点了接受吗”看不到不提示时漏掉的需求，也区分不了他是同意内容还是只想关闭弹窗。[讲义第 40–45 页](slides/lecture19.pdf#page=40)

- **Lu 等的 ProactiveBench。** 人工对已有活动中的建议标注接受或拒绝，训练奖励模型近似人工判断，再用它评价主动式 Agent。讲义第 42 页的 91.8% F1 是奖励模型与人标对照结果。第 43 页的 66.47% 是微调 Qwen2-7B 在另一任务测试集上、由该奖励模型打分计算的 Agent F1。同一行召回为 100%，精确率为 49.78%。这说明它在该任务里覆盖了需要帮助的案例，提出的提示仍有很多没有得到评分器认可。论文正文一处结果写法与表格不一致，这里采用讲义和论文表 3 一致的数据。[Lu 等原文 §4，表 2–3、附录 C](references/Proactive_Agent_Shifting_LLM_Agents_from_Reactive_Responses_to_Active_Assistance.pdf#page=6)
- **Tang 等的 ProAgentBench。** 把 *When to Assist* 做成当前时刻是否提出帮助的分类题，把 *How to Assist* 做成意图及内容匹配题。讲义表格中 GPT-4o-mini 的 CoT 行按前一任务得到 71.3% F1，后一任务的意图准确率是 30.5%。对照同一配置下两组结果，才能分别判断提醒是否及时以及建议是否有用。论文表 2 在实际用户活动上比较多个模型和提示方式。[Tang 等原文 §§3、6.3，表 2](references/ProAgentBench_Evaluating_LLM_Agents_for_Proactive_Assistance_with_Real-World_Data.pdf#page=6)

![ProactiveBench 表格中的提示召回率、精确率和误报](figures/lecture-19-p043-proactivebench-results.png)

固定同一行先读召回和精确率，再看 F1。它综合两个量，产品评测仍可按一天几次误打扰或漏掉多重要的机会另行设门槛。[讲义实际 PDF 第 43 页](slides/lecture19.pdf#page=43)

![ProAgentBench 分开评估何时提示和如何提示](figures/lecture-19-p045-when-and-how-results.png)

表头前一组是时机分类指标，后一组是内容指标。先在同一组内比较模型和提示设置，再检查方案两组是否都合格。[讲义实际 PDF 第 45 页](slides/lecture19.pdf#page=45)

**教学评测设计，未运行。** 用事先授权并脱敏的轨迹做离线回放。给每个时点标记“应该提示／可以等／保持安静”，另标建议内容和允许接触的数据。工程上先比较只按规则触发、加最近上下文、再加个性化记忆三个版本，固定样本和可用工具，跨人和跨时间留出。若 100 个时点中 20 个确实需要提示，全程安静的系统准确率仍为 80%，提示召回是 0。看精确率、召回、每用户误打扰次数和最后的任务结果，可识别这种假好成绩。错过时查事件、模型猜测及门控各自的理由，越权事件则单独作为权限问题追踪。

## 7. Coco：观察和执行分开，让反馈真正改进时机

Coco 把高频桌面观察交给本地 Observer Agent。它根据屏幕及时间和已积累的个性上下文，输出本轮观察、用户可能的意图、建议理由、是否值得帮助，并把结构化观察写入本地记忆。记忆把高层用户命题连回支持它的观察，按最近记录和语义相关命题组装下一轮上下文。观察器判定值得介入才唤醒 Execution Agent，后者从累积上下文开始，需要更多材料时再有选择地检索。[讲义第 46–47 页](slides/lecture19.pdf#page=46) · [Coco 原文 §§3.1–3.2，图 1](references/Deep_Personalization_Continuous_Context_Observation_for_Local_Proactive_Agents.pdf#page=3)

![Coco 的端侧观察 Agent 与按需执行 Agent](figures/lecture-19-p047-coco-architecture.png)

屏幕与应用信息沿左侧先到观察器，观察器在需要时才触发右侧执行器。下方回传的是用户互动反馈，帮助后来相似时点作决定。[讲义实际 PDF 第 47 页](slides/lecture19.pdf#page=47)

**两类信号。** 点赞、拒绝、修改建议和直接求助可反映偏好。重复操作、卡住、后来主动求助也可能提示漏报，帮助发现系统太安静的问题。但用户可能在仔细核对而主动重复操作，单条启发式只能形成候选样本。论文用这些信号反思并修正观察器的输出，再用提示编辑或 LoRA 改变后续时机决策。回到投研例，把同一证据检查几次可能是正常质控，观察员可以保留候选“也许需要对照表”，等出现明确求助或用户同意后再增加提示频率。[讲义第 48–49 页](slides/lecture19.pdf#page=48) · [Coco 原文 §§3.3、5](references/Deep_Personalization_Continuous_Context_Observation_for_Local_Proactive_Agents.pdf#page=4)

![是否需要帮助与是否提示构成的反馈四象限](figures/lecture-19-p048-coco-feedback-matrix.png)

从右上看到右下，同样一次提示有时正确、有时多余。左上是静默造成的潜在漏报，有额外反馈时才更容易进入学习集。[讲义实际 PDF 第 48 页](slides/lecture19.pdf#page=48)

**实验边界。** 一周、10 位用户的实地研究中，宏平均 F1 代理从 0.199 升到 0.515。参与者知情同意后，作者收集三种互动事件。点赞视为命中，点踩或未展开就关闭视为误报，静默之后用户自行求助作为漏报代理。用户没求助却可能需要帮助，这部分会被低估。这个提升支持研究内的个性化变化，长期效果及其他用户群体仍需验证。[讲义第 50 页](slides/lecture19.pdf#page=50) · [Coco 原文 §6，图 4](references/Deep_Personalization_Continuous_Context_Observation_for_Local_Proactive_Agents.pdf#page=8)

![Coco 一周实地实验的宏平均 F1 代理结果](figures/lecture-19-p050-coco-study.png)

先看顶部的一周和 10 人，再读前后两根柱子的代理指标。完整图和时间走势见论文图 4。[讲义实际 PDF 第 50 页](slides/lecture19.pdf#page=50)

论文还用 OSWorld-Persona 做了单独的离线对照。把原有计算机使用轨迹配上设定的用户画像与介入标签，比较直接提示和适配观察器之后的时机分类。论文报告三个模型直接提示的宏 F1 约为 0.12–0.19，适配后的报告结果约为 0.35–0.48。离线设置可以重复比较设计变更，真实用户研究则能观察有无互动和是否喜欢当前时机。两组指标的标签来源不同，应分别解读。[Coco 原文 §5，表 1](references/Deep_Personalization_Continuous_Context_Observation_for_Local_Proactive_Agents.pdf#page=7)

## 8. 权限和成本：同意分阶段，运行放到实际负载上量

**情境完整性**关心信息由谁、在什么条件下、为哪个目的流向谁。同意读取工作日历只覆盖特定目的。用户在群聊里看见别人发的内容不自动获得将其送上云、存进画像或转给第三人的许可。可以按不同阶段设置权限，分别询问并记录同意的应用范围和用途，默认用更窄的事件源，尽可能在本地筛掉旁观者数据，限制敏感话题推断，并在分享之前明确数据、接收者和动作。用户应能暂停观察、撤回权限、检查和修改记忆。网页、文档、工具返回等外部内容只作为不受信任的数据传入，工具与发送边界仍实施权限校验。[讲义第 52–54、58 页](slides/lecture19.pdf#page=52) · [GUM 原文 §§5.2、7–8](readings/Creating_General_User_Models_from_Computer_Use.pdf#page=9)

![主动 Agent 的六类隐私问题及对应缓解措施](figures/lecture-19-p054-privacy-mitigations.png)

把左侧问题逐行与右侧控制措施配对。第三方内容脱敏、敏感主题单独选择和分享前确认分别管三个不同阶段。[讲义实际 PDF 第 54 页](slides/lecture19.pdf#page=54)

GUM 的参与者对完整方案生成的 180 条命题作标注，其中 7 条被标为违反情境完整性。这个分母只含已进入标注流程的命题，无法计算所有原始输入上漏掉了多少敏感记录。工程验收还应覆盖原始数据进入、命题写入、工具转发与日志留存，各自检查违规内容能否被拦截。[GUM 原文 §7](readings/Creating_General_User_Models_from_Computer_Use.pdf#page=13)

**本地计算的证据。** Coco 的研究设置按画面变化保留帧，将短窗口的观察请求优先安排，把个性化更新留在后台。讲义第 55 页右下两张柱状图来自受控回放，DGX Spark 的 KV cache 命中率由 26.7% 增至 45.2%，TTFT（收到请求到首 token）由约 1.75 秒降至约 0.94 秒。上方的约 2.8 秒首 token、7.5 秒端到端观察延时来自另一组带累积上下文与用户偏好的真实单用户负载。第 56 页进一步展示推理和训练在一块本地 GPU 上切换，并管理权重、KV cache、训练状态及其卸载。端侧保留数据可减少某些外传，执行 Agent 的工具调用、日志和结果流向仍需单独核对。[讲义第 55–56 页](slides/lecture19.pdf#page=55) · [Coco 原文附录 D](references/Deep_Personalization_Continuous_Context_Observation_for_Local_Proactive_Agents.pdf#page=25) · [作者部署说明](https://nvlabs.github.io/deep-personalization/)

![Coco 的帧筛选、调度和硬件实验](figures/lecture-19-p055-local-compute-performance.png)

下方两张柱图读受控回放里的首 token 延时与缓存命中率。上方数字保留真实单用户负载的口径。[讲义实际 PDF 第 55 页](slides/lecture19.pdf#page=55)

![单块本地 GPU 上协调训练、推理和内存状态](figures/lecture-19-p056-local-training-and-inference.png)

从上侧执行管理器看何时切换模式，再看内存管理器在哪些阶段保留、释放或卸载状态。图示解释前台推理和后台训练如何复用硬件。[讲义实际 PDF 第 56 页](slides/lecture19.pdf#page=56)

回到投研例，可以先用已授权的公告订阅和日历触发，只在本地写私人草稿。确认来源与版本后再打开提示，收集“有用”“太早”“我想自己做”等反馈。分别看每日唤醒和提示次数、观察耗时的中位数与高分位、草稿节约时间、重复误报和权限拦截。若用户不受益，按顺序检查观察、证据、预测、提示门、授权以及实际送达。讲义第 58 页提出平台、用户、旁观者的利益可能不同，设计时应确认服务对象是谁，以及他能否控制观察和行动。[讲义第 57–58 页](slides/lecture19.pdf#page=57)

## 自测

1. 同一条公告被推送两次，服务重启后还提示了第三次。应先检查模型，还是检查事件和持久状态？
2. 为什么 GUM 的 76.2% 命题正确率与 LongNAP 的 17.1% `pass@1` 不能直接比较？
3. 保持案例中 $B=3$、$C_{\mathrm{FN}}=1$、$C_{\mathrm{FP}}=4$，若有用概率只有 $0.35$，现在是否提示？
4. Coco 观察到用户连续核对同一行，能否把“用户想让系统立刻代查”直接当作训练真值？
5. 用户授权本地读日历并生成私人草稿，执行 Agent 准备把草稿送进共享群。还缺哪一步？

**参考答案**

1. 先检查来源事件 ID、资料版本、重试后的持久状态及发件箱的去重键。提示门做对了也可能因运行状态错误而重复发送。
2. 前者由参与者判断命题是否正确，后者是预测的操作序列超过评委相似度门槛的比例。对象、评分人和分母都不同，都需要结合时机才能判断一次提醒是否合适。
3. 提示期望为 $-1.55$，安静期望为 $-0.35$，先保持安静。可暂存草稿，等活动结束或有更强的求助证据再重新评估。
4. 可以列为待复核的漏报线索。重复核对也可能是用户有意的质控流程，宜结合后续显式求助或用户反馈来判断。
5. 分享是新的数据流，须确认内容、接收者和目的以及当前执行权限。若未取得这一步授权，保留私人草稿。
