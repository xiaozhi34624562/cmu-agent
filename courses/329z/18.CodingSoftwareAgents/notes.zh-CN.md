# CS329Z 第 18 课：Coding & Software Agents

2026-11-30，Stanford CS329Z Week 11。[84 页主讲义](slides/lecture18.pdf) · [本课来源](SOURCES.md)。页码指 PDF 实际页序。本课沿“编程任务怎样被定义成可执行评测”解释模型、工具界面和基准为什么共同演进。

## 1. 把写代码改成有环境反馈的决策

**讲义 pp.3–11。** 讲义的研究定义把终端作为环境、Bash 命令作为动作，执行后的观察作为下一轮输入。这个定义从 ReAct 的行动—观察循环而来。模型接收任务和历史，在当轮选择检查、编辑、运行测试或提交。运行时执行后，仓库、当前目录、产物或依赖可能变化。退出码、标准输出、标准错误和实际状态应分别处理。pp.9–11 的连续截图显示同一任务里 Agent 首先定位工作区，再从文件内容了解任务约束。轨迹中每步何时进行，执行后看见什么，都由运行环境和中间层共同决定。产品可以加 IDE、浏览器和代码导航工具。讲义的终端定义便于受控对照。

**贯穿案例（教学设计）。** 内部费用报表把金额 `0` 当成未填写。给 Agent 一份 issue、当时的仓库快照、说明正常入口的 README 与可运行的测试环境。沿解析、导出和表示层定位问题，保留“缺失值”与明确的零金额语义。第一次看到默认值处理时，先检查解析是否已丢失零值，再验证导出和展示是否正确区分它。每次修改都跑能区分零值和空值的测试。最终交付是经过行为验证的仓库补丁，提交消息描述改动，测试报告提供验收证据。

## 2. 自动编程如何从形式化走向语言模型？

**讲义 pp.12–27。** 编译器将已写好的高级语言程序翻译为低级实现。程序合成根据规约或样例寻找实现候选。归纳合成根据输入输出例子搜索，pp.16–18 的树示意展示如何表示程序、评分和变异。许多不同程序可能都符合给定样例。演绎合成由形式规约、约束和不变量出发，通过保持正确性的转换构造结果。能证明哪些性质取决于规约表达了什么。进入自然语言后，系统可接受更易表达但可能不完整的需求。神经 program induction 学习模仿程序处理数据，program synthesis 学习生成可执行程序。code2vec 用代码结构路径表示程序，NL2Bash 做自然语言到命令的映射，CodeBERT 学代码和语言的共享表示，CodeBLEU 给相似度分数加入代码结构等信息。走到 CodeT5、PLBart 等生成模型后，课堂转向一个问题：怎样评测程序的实际行为？

**教学推导。** 两个金额补丁可以用显式判空或去掉上游的默认合并逻辑实现。持久化与运行入口中的行为是目标。格式一致可单独交给 linter，代码相似度只适合做辅助信号。任务规格模糊时，应先明确三类输入（零、空值、正常正数）的可观察结果，避免把某一个实现当成规格。

## 3. 三次评测迁移对应三种能力

### 3.1 执行功能，而后计算多候选成功率

**讲义 pp.28–33 与原论文。** HumanEval 的 164 道原始 Python 题给 docstring，让候选补全函数，再用单元测试验证。不同风格的同义程序可能都通过。同一模型多次采样也会输出不同程序。原论文 §2 使用 $1-\binom{n-c}{k}/\binom nk$，其中 $n$ 是生成数，$c$ 是通过数，$k$ 是可挑选的候选数，然后在任务上平均。它量化候选中至少一次正确的概率，实际使用仍需 verifier 选择。执行型评测的盲区由测试覆盖决定。pp.30–33 中 HumanEval 和取样表反映独立函数层能力，对部署、依赖图和长交互没有直接结论。见 [HumanEval 原论文](references/Evaluating_Large_Language_Models_Trained_on_Code.pdf)。

怎么读第 33 页的 pass@k？假设某题有 5 份候选补丁，2 份能过测试。随机取 1 份，成功率是 2/5。随机不放回地取 2 份，共有 10 种组合；只有从 3 份失败补丁中选出的 3 种组合会全部失败，所以 pass@2 的估计是 7/10。增加尝试让合格补丁有更多机会出现，调用端还要能用测试把它认出来。第 33 页 Codex-12B 的三列分别是 28.81%、46.81%、72.31%，对应每题 1、10、100 次机会。要判断一个只交付一份补丁的服务，应同时问它有多少生成预算、用什么依据选出最终那一份。[讲义第 33 页](slides/lecture18.pdf#page=33) · [HumanEval，§2.1，第 3 页](references/Evaluating_Large_Language_Models_Trained_on_Code.pdf#page=3)

![HumanEval 的候选数量与通过率](figures/lecture-18-p033-humaneval-pass-at-k.png)

固定模型读不同 k，或固定 k 再比较模型。多次采样需要可执行的筛选器才能转成交付收益。 [讲义实际 PDF 第 33 页](slides/lecture18.pdf#page=33)

### 3.2 把一次生成变成观察后修订

**讲义 pp.34–41 与 InterCode 论文。** 人写代码会运行、定位错误、修订并再次检验。InterCode 把代码设为环境动作，把执行结果作为观察。论文 §§3–4 在 Bash 和 SQL 两种环境比较不同交互策略。表 3 对比 Bash 的单轮与最多 10 轮的 `Try Again`，图 4 显示成功率随轮数怎样变化。在表 3 的整体统计中，GPT-4 从 34.0% 到 48.5%，GPT-3.5 从 34.5% 到 46.5%。多轮方案有更多调用预算和观察机会。比较结果时要一起报告环境、交互轮数和预算。[InterCode](references/InterCode_Standardizing_and_Benchmarking_Interactive_Coding_with_Execution_Feedback.pdf)

![InterCode Bash 单轮和最多十轮的成功率](figures/lecture-18-p040-intercode-interactive-results.png)

先固定模型和文件系统列，再比较单轮和允许调试后重试的结果。All 汇总这四个文件系统的数据。 [讲义实际 PDF 第 40 页](slides/lecture18.pdf#page=40)

![InterCode 中成功率随轮数的变化](figures/lecture-18-p041-intercode-success-by-turn.png)

先分清所用环境，再看增加执行轮数后的收益，以及在同一轮数下的模型差异。 [讲义实际 PDF 第 41 页](slides/lecture18.pdf#page=41)

![InterCode 提供执行观察与修订机会](figures/lecture-18-p039-intercode-loop.png)

从模型的代码动作走到执行反馈，再看哪些信息能进入下一轮修订。 [讲义实际 PDF 第 39 页](slides/lecture18.pdf#page=39)

### 3.3 真仓库把上下文、定位、兼容性纳入任务

**讲义 pp.42–50。** 一个孤立函数通常很难测到定位、跨模块依赖、代码风格和对现有用户的影响。SWE-bench 从真实 issue 与合并 PR 中组织任务。在一个冻结的 base commit 上给问题、仓库和依赖。Agent 交补丁。评测使用从真实改动提取的测试观察原有问题是否已改正。F2P（fail-to-pass）验证旧问题转为通过，P2P（pass-to-pass）检查列出的既有行为。pp.45–48 通过 issue、合并 PR、仓库分布、测试与补丁统计解释任务如何得到。p.49 的早期基线里模型通常远比“成功应用补丁”更难“成功解决问题”，两列分母相同但含义不同。版本、数据划分与 shell、RAG 等界面要固定后再做比较。SWE-bench 原论文链接见 [第 16 课来源](../16.GuestLectureSWEBench/SOURCES.md)。

![SWE-bench 早期评测的解决率](figures/lecture-18-p049-swe-bench-early-results.png)

这组对照来自早期系统，读数时保留原任务集和 RAG/SWE-Llama 等条件。 [讲义实际 PDF 第 49 页](slides/lecture18.pdf#page=49)

**工程推导 · 费用报表的四元组。** ① 请求明确零值与缺失的期望行为。② 固定 SHA、依赖锁、临时工作区与无外部状态的输入。③ 设置步数、运行超时、观察预算及提交条件，超时单独记录。④ verifier 从干净环境应用补丁，运行失败转通过与既有行为测试，独立核对终态。保留一种有效替代补丁与一种伪修复的样例，确认测试认可真正的多解。测试集和运行器由评测端维护，Agent 通过自己的可见反馈学习，评测端从独立产物判断最终结果。

## 4. ACI 怎样改变成功率？

**讲义 pp.51–63 与 SWE-agent 指定论文。** 早期 SWE-bench 的 RAG 基线先定位候选文件，再让模型按上下文产补丁。讲义还画了以 Code Llama 为起点、用 issue–PR 数据进行 LoRA 微调的 SWE-Llama。“如何选文件”和“是否微调”是不同变量。直接将终端 stdout 回传更灵活，但命令会静默，搜索输出会很长，文件版本会随编辑更新，格式不合法的修改又会引发连续故障。p.57 在这段历史里把 ACI、harness 和 scaffold 都用来指模型与终端间的接口。实际工程中可以再区分 ACI 的动作/反馈协议与 harness 的整套管理，包括预算、隔离与日志。

SWE-agent 把搜索摘要、带范围和行号的窗口、替换指定范围的编辑动作放到同一界面，拒绝特定 lint 错误并反馈新旧上下文。成功且无输出也会显式说明。近期观测保留较多内容，早期输出折叠为一行，动作史仍可保留。模型调试依旧需要完整的外部轨迹。论文 §§3–5 对比所用接口、上下文与结果。表 1 在 full 的 2,294 道题上，GPT-4 Turbo 的 SWE-agent 解决率为 12.47%，其 RAG 设定为 1.31%。Lite 的 300 道题上同一 ACI 为 18.00%，其 Shell-only 设定为 11.00%。Lite 下平均成本依次为 1.67 美元和 1.46 美元。表 3 在 Lite 上把带 linter 的编辑换成无 linter 变 15.0%，把近 5 次观测改为全历史变 15.0%，文件窗口从 100 行换成全文为 12.7%。这些是各项消融的对照，不能把下降值相加预测另一套系统。p.63 的动作频率和失败类型提示从轨迹追到搜索、定位与实现，单看解决率找不到最该改的环节。[SWE-agent](readings/SWE-agent_Agent-Computer_Interfaces_Enable_Automated_Software_Engineering.pdf)

![SWE-agent 的 Full 与 Lite 主结果](figures/paper-p006-swe-agent-main-results.png)

比较同模型在同一子集上的解决率和平均成本。横跨 Full、Lite 或不同底座时要保留原设置。 [论文实际 PDF 第 6 页](readings/SWE-agent_Agent-Computer_Interfaces_Enable_Automated_Software_Engineering.pdf#page=6)

![SWE-agent 的界面功能消融](figures/paper-p006-swe-agent-ablation.png)

各列分别改变编辑、搜索、文件窗口或上下文。每项与报道的 Lite 基线比较，不能把影响直接相加。 [论文实际 PDF 第 6 页](readings/SWE-agent_Agent-Computer_Interfaces_Enable_Automated_Software_Engineering.pdf#page=6)

第 59 页用同一个仓库问题对照三种搜索界面。Agent 想找 PVSystem 的构造逻辑。普通 shell 先返回目录名，Agent 还得猜该进哪个目录。早期搜索逐项展示 15 个匹配。第一项在一个总长 3,095 行的文件里，第 70 行虽然出现了 PVSystem，却没有直接给出类定义。Agent 得继续翻结果，容易把回合用在无关位置。改进版先搜类定义，把结果缩到一个文件，再打开定义附近的代码。界面把“到哪里看”的证据放在下一步能用的位置。第 63 页左图统计 GPT-4 Turbo 在完整测试集上成功解决的 286 条轨迹。右图取自 Lite 测试集的 248 条未解决轨迹，由 GPT-4o 对失败原因分类，其中 39.9% 被归为实现错误。左图里搜索动作出现得早，不能据此断定失败大多由搜索造成。要选择改搜索还是改编辑反馈，先取失败集，区分定位失败与定位正确后改错。[讲义第 58–63 页](slides/lecture18.pdf#page=59) · [SWE-agent，第 8 页图 7、8](readings/SWE-agent_Agent-Computer_Interfaces_Enable_Automated_Software_Engineering.pdf#page=8)

![同一个 PVSystem 问题的三种搜索界面](figures/lecture-18-p059-aci-search-variants.png)

对照普通 shell、早期搜索和改进搜索返回的路径、匹配数与定位信息。 [讲义实际 PDF 第 59 页](slides/lecture18.pdf#page=59)

![成功轨迹的动作分布与未解决轨迹的原因分布](figures/lecture-18-p063-swe-agent-trajectory-contrast.png)

左侧是 full 成功分组，右侧是 Lite 未解决分组及自动归因。两边不能作同一分母的对比。 [讲义实际 PDF 第 63 页](slides/lecture18.pdf#page=63)

**工程推导。** 先用 shell 走通一个可重复任务，再根据证据加工具。若实际常见的失败是结果太大，先做带来源路径的限量搜索和翻页。若通过错误文件推断规范，先增加证据关联。若编辑后格式错误，加入验证失败返回与安全恢复。定义日志字段 `workspace_id`、`base_commit`、动作、退出码、观测摘要、观测原始产物引用与变更后的 workspace 状态。工具超时后先探查是否留下局部修改，再决定是否重试。每个候选独立工作区，结束后提供相对于 base 的补丁。

## 5. 同一任务怎样选流程、通用运行时与搜索预算？

**讲义 pp.64–73 与指定阅读。** 脚手架和模型在历史时间线上同时变化。比较设计要先说明何处让模型决策、何处增加成本、何处增加可观察性。

| 讲义中的设计 | 机制 | 工程选择 |
|---|---|---|
| AutoCodeRover / Agentless | 前者约束上下文检索与定位，后者明确按定位—修复—验证走，模型仍负责各环节内特定推断 | 适合输入和定位模式明确、成本需预测的工作 |
| OpenHands | Agent 可调度动作，Event Stream 记录行动/观测，Runtime 执行动作后返回观察。可组合专用 Agent 与多种工具环境 | 通用工具、可回放事件与运行时隔离适合多任务。扩展工具会增加系统状态和权限管理 |
| SWE-search | 展开多个候选轨迹，评估并回溯，把测试时计算分配给有希望的分支 | 必须给每分支相同起点与资源隔离。比较总工具和模型预算，而非只比较单条轨迹 |
| mini-SWE-agent / live-SWE-agent | 最简 Bash 循环依赖更强基础模型。动态工具方式在需要时构造新的工具能力 | 首先测裸 shell 能力，固定工具面与权限，按特定失效加小工具。动态方案增加运行时验证、成本与可追溯性 |

![Agentless 的固定阶段与可验证产物](figures/lecture-18-p068-agentless-phases.png)

沿定位、修复和验证三个阶段读图，留意哪里会产生候选和检查证据。 [讲义实际 PDF 第 68 页](slides/lecture18.pdf#page=68)

### 5.1 SWE-Search 怎样从一条走不通的修复路径退回来？

沿用费用报表的例子。假设先改了展示层，手工传入金额 0 时页面已经显示正确，现有测试也通过了。可是从原始文件导入一条零金额记录，页面仍然留白。两条路径的差别在于后者经过了解析器。若测试只覆盖第一条路径，Agent 很容易提前交卷。[讲义第 69 页](slides/lecture18.pdf#page=69) · 费用报表为教学示例。

![SWE-Search 扩展候选动作、沿树回传价值并提供文字反馈](figures/paper-p004-swe-search.png)

中间树的节点表示状态，边表示动作。先沿黑箭头走一步，去右侧看如何评价。再沿红箭头回传数值，沿粉色虚线看文字反馈怎样帮助左侧提出另一个动作。[SWE-Search，ICLR 2025 图 1，实际 PDF 第 4 页](references/SWE-Search_Enhancing_Software_Agents_with_Monte_Carlo_Tree_Search_and_Iterative_Refinement.pdf#page=4)

1. **选择和执行。** 搜索器用改进的树搜索置信上界规则（UCT）选下一处展开。它同时看已有价值和访问次数，给较少尝试的路径机会，还会根据深度调整探索。动作 Agent 在选中的工作状态上提出动作，例如修改展示层并运行已有测试。
2. **评价。** 价值 Agent 结合这一路的操作、新的文件上下文和测试结果，给出分值与文字解释。这里的反馈可以是“只测了展示层，还不知道解析器输出的是零还是空值”。价值 Agent 看不到基准隐藏的验收测试，分值只用于指导搜索。
3. **回溯并改试。** 分值沿树回传，影响后续选择。当搜索器再次选到先前的节点，动作 Agent 可以参考兄弟分支的尝试与反馈，改为补一条从导入到导出的测试。若发现解析器已经丢了零值，就沿这个分支修解析，并同时测真正缺失的记录。
4. **交付。** 最后由判别模块比较至多五份候选，选一份提交。某个分支得到高分、候选里至少有一个正确、最终交付的补丁通过，三者分别要用搜索记录、候选检查和最终验收验证。

原论文图 2 给出一个真实例子。处理 SymPy 的 `idiff` 问题时，已有测试通过后，价值 Agent 仍提示可能缺少测试。再次展开时新增测试失败，促成了进一步修复。实验限制每个节点最多展开 3 次，搜索总迭代上限为 100。[SWE-Search §§3.3–4 与图 2，第 5–7 页](references/SWE-Search_Enhancing_Software_Agents_with_Monte_Carlo_Tree_Search_and_Iterative_Refinement.pdf#page=5)

![SWE-bench Lite 上 Moatless 与 SWE-Search 的问题解决率](figures/lecture-18-p069-swe-search-lite.png)

固定 GPT-4o 这一行，取适配后的 Moatless-Adapted 作基线。SWE-bench Lite 的 300 道题中，两者最终交付一份补丁的解决率分别为 25.7% 和 31.0%，相差 **5.3 个百分点**。最右列的 +17 是论文另列的百分数，不能当作百分点差。若以基线 25.7% 为分母，用显示值算相对提升约为 20.6%。[讲义实际 PDF 第 69 页](slides/lecture18.pdf#page=69) · [ICLR 版表 1，第 8 页](references/SWE-Search_Enhancing_Software_Agents_with_Monte_Carlo_Tree_Search_and_Iterative_Refinement.pdf#page=8)

同一底模的两列消耗了不同预算。论文表 3 对应的 GPT-4o API 费用分别为 40.86 和 576.00 美元。表 4 另把一次搜索的五个候选与基线独立运行五次比较，但因费用高，没有给 GPT-4o 做这项基线。现有数字能说明这套搜索配置提高了解决率，无法据此断言同等费用下搜索一定更好。比较自己的系统时，应把评价分支、候选选择和重跑测试的成本也算进去。[SWE-Search 附录 I、J，表 3–4，第 30 页](references/SWE-Search_Enhancing_Software_Agents_with_Monte_Carlo_Tree_Search_and_Iterative_Refinement.pdf#page=30)

### 5.2 通用运行环境和跨会话工作怎样衔接？

课程展示若干历史系统。OpenHands 指定论文 §§2–3 将 Agent 的决策、共享的事件流和 Runtime 分开。CodeActAgent 可以通过 Python 与 Bash 等操作，有按需委托给专用 Agent 的架构。§4.2 表 4 在 SWE-bench Lite 的 300 道题上测试 CodeActAgent v1.8，无 hint。GPT-4o mini 的解决率与费用为 7.0% / 0.01 美元，GPT-4o 为 22.0% / 1.72 美元，Claude 3.5 Sonnet 为 26.0% / 1.10 美元。均为该论文的平均成本和模型快照。同表 SWE-agent 的模型不同，不能直接把 26 对 18 的差解释为框架提升。[OpenHands](readings/OpenHands_An_Open_Platform_for_AI_Software_Developers.pdf)

**补充阅读与工程推导。** Claude Code 的原网址归档实际落在官方 Best practices 文档，重点是把项目内规则放入可见文件，提供真实可执行的检查，把强制动作与权限约束交给 hooks、permissions 和 sandbox。长时运行案例先由初始化 Agent 留下启动脚本、特性清单、进度和 Git 初始状态，后续会话先恢复状态并跑基本验收，每轮推进一个有明确验证的功能，再写证据和进度。采用这种跨会话做法时，应按具体组件及托管环境确定进度、权限与验证方式。费用报表案例可用独立分支或工作区复现，状态保存在任务可读的工作日志，由真实验收结果更新。即使会话重启，也能定位“补丁已写但回归测试未跑”的状态。[Claude Code 文档](readings/Claude_Code_Best_Practices_for_Agentic_Coding.html) · [长时运行 Harness](readings/Effective_Harnesses_for_Long-Running_Agents.html)

## 6. 评测和训练如何互相推动，如何验证自己的界面？

**讲义 pp.74–84。** 评测暴露能力空白，研究者在类似环境构造大量训练任务，模型和工具改进后再寻找当前评测没有覆盖的工作。SWE-bench 的 Verified、Multilingual、Multimodal、Pro 等变体涉及题质量、语种、输入证据和任务分布，具体比较前先核实子集与 runner。Terminal-Bench 用不同终端任务和任务专属环境扩大覆盖。MLE-bench 偏竞赛建模，PaperBench 检查论文研究复现的多项要求，PostTrainBench 考察模型后训练。Commit0、NL2Repo、ProgramBench 侧重从不同形式的规格构建代码库或还原程序行为。课件还列了面向安全能力的 CyBench、CyberGym，以及把“发现待修问题”加入任务的 SWE-sweep、SWEeper-bench。学习目的在于分清不同任务的可观察成功证据，不能把这些结果当成同一份总榜。用与评测相似的环境训练时，应按题目、仓库族、产生时间或任务机制划分留出集，检查泛化能力，避免对原评测策略过拟合。

**未运行的实验设计。** 对金额报表的任务族分别比较 RAG 定位后产补丁、裸 shell 多轮和带摘要/编辑验证的 ACI。固定基础模型、任务 commit、系统指令、最大工具步数与 $k$，按同一个 verifier 评价。加一组以相同总预算比较单轨迹与分支搜索，分别记录平均成本、首个通过候选的时间、应用失败、测试失败、错误提交与长尾重试。将失败归到定位不到、推断错误、编辑无效、回归测试失败、运行设施故障，再检查是否是模型问题、反馈策略还是环境缺文件。尝试并发时让每个候选拥有独立的运行状态与日志。合并约束交给最终评测与审阅。模型的产出质量证据来自相同测试下的比较，成本变化与效用变化一起报告。

## 自测与答案

1. **补丁能应用但回归测试失败，系统解决了吗？** 补丁能应用表示变更可以落到对应的文件和版本。还要运行 F2P 与 P2P 测试，验证问题修复和既有行为，并保留具体失败项。
2. **为什么旧观测全保留可能降分？** 编辑后的代码与数轮前不同，过时输出既占 Token 又可能误导。用有限近期窗口与可追溯的外部完整记录，必要时重新观察。
3. **A 用 20 步，B 允许 100 步且换了模型，能归因到工具接口吗？** 变量同时变化。先在匹配的模型、预算、任务与验证器下做对照，再分别测试预算和模型交互。
4. **如何让补丁被下一次会话安全接管？** 保留初始 SHA、当前补丁、已过与未跑的检查及阻塞。接管后读取并重跑关键检查，避免把计划里的动作误记为已完成。
5. **树里有一份正确补丁，交付的却错了，应该先扩大搜索吗？** 先查价值评估与最终选取是否漏读关键测试，再比较候选覆盖率和最终通过率。已有正确候选时，单纯增加分支未必解决选择错误。

费用报表贯穿案例和实验方案为教学设计。未运行模型/API、基准、真实工作区修改或任何论文实验。
