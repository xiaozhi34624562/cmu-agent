# Agent 与 AI Systems 学习资料库

## 项目内容

本仓库整理 Agent 与 AI Systems 相关课程的讲义、阅读材料、中文学习笔记和作业资料，也收录相关研究与工程案例。它是学习资料库，不是一个统一构建或运行的应用项目。

当前主要课程位于：

- `courses/11-768/`：Carnegie Mellon University 11-768 AI Agents 课程资料。
- `courses/2680/`：Harvard CS2680 Modern AI Systems: Agents and System Optimizations 课程资料。
- `courses/MAS.S62/`：MIT MAS.S62 How to AI an AI for (Almost) Anything（Fall 2026，自演化 AI）课程资料。
- `courses/329z/`：Stanford CS329Z Engineering AI Agents（Fall 2026）课程资料。

核对学习范围或更新课表时，先查看 `courses/COURSE_LAYOUT.json` 和各课 `COURSE_SCHEDULE.md`：它们覆盖完整公开学期，包含未取得讲义的课次、嘉宾、讨论和项目。课表变化后同步维护这些映射、目录状态和学习路线；原始大纲快照保留在 `courses/syllabus-snapshots/`。目录编号保持稳定，授课顺序以官网日期为准。

`courses/11-768/` 的课程主题按目录编号组织：

| 目录 | 内容 |
|---|---|
| `courses/11-768/1.WhatIsAnAgent/` | Agent 基础、ReAct 与工具使用入门 |
| `courses/11-768/2.ToolUse/` | 工具调用、结构约束、API、MCP 与工具评测 |
| `courses/11-768/3.LongContext/` | 长上下文方法与评测 |
| `courses/11-768/4.SkillsAndMemory/` | Agent Skills、记忆机制与相关研究 |
| `courses/11-768/5.PlanningAndCoordination/` | 规划、多 Agent 协作与协调 |
| `courses/11-768/6.CodingAgents/` | Coding Agent、软件工程任务与评测 |
| `courses/11-768/7.ComputerUseAgents/` | 浏览器和桌面等计算机使用 Agent |
| `courses/11-768/8.SupervisedFineTuning/` | SFT、数据格式、损失设计与训练实践 |
| `courses/11-768/9.TrainingRLBasics/` | 强化学习基础、策略梯度、GRPO 与 DrGRPO |
| `courses/11-768/10.DeepResearchAgents/` | Deep Research Agent、搜索、研究基准与评测 |
| `courses/11-768/11.AdvancedRLAlgorithms/` | 面向 Agent 的进阶强化学习算法、信用分配、PPO 系列、可靠奖励与蒸馏 |
| `courses/11-768/12.TrainingRLSystems/` | RL 训练系统资料 |
| `courses/11-768/13.AgentSafety/` | Agent 安全、沙箱、权限、监控与风险案例 |
| `courses/11-768/14.OpenHands/` | OpenHands、软件 Agent SDK 与 Coding Agent 案例 |
| `courses/11-768/15.OrchestrationAndMonitoring/` | Agent 编排、工作流、评测、可观测性与行为监控 |
| `courses/11-768/16.AgentsAndTheFutureOfWork/` | 面向人类工作的 Agent、任务自动化与增强、职业任务评测和人机协作 |
| `courses/11-768/17.ObservabilityAndMonitoring/` | 10/22 可观测性与监控；等待公开讲义 |
| `courses/11-768/18.MultiAgentInteraction/` | 10/29 多 Agent 交互；44 页讲义、指定阅读与完整中文讲解 |
| `courses/11-768/19.HumanAgentInteraction/` | 11/10 人机交互；89页讲义、指定阅读、参考资料与完整中文讲解已归档 |
| `courses/11-768/20.RerankingAndCriticModels/` | 11/12 Reranking 与 Critic Models；31页讲义、指定阅读及完整中文讲解已归档 |
| `courses/11-768/21.TreeSearch/` | 11/17 Tree Search；100页讲义、指定阅读、参考资料与完整中文讲解已归档 |
| `courses/11-768/22.GuestLecture20261119/` | 11/19 How to Trust Your AI Agents。25 页嘉宾讲义与完整中文讲解已归档，指定阅读和参考资料见该课来源索引 |
| `courses/11-768/23.GuestLecture20261124/` | 11/24 Lessons in Building a Coding Agent；等待公开讲义 |

`courses/2680/` 的 `README.md` 和 `COURSE_SCHEDULE.md` 是课程总入口。原有 18 个目录保留，新增嘉宾及分享目录采用稳定的追加编号；目录编号不等于授课顺序或官方 PDF 编号。各目录 `SOURCES.md` 记录来源和材料状态，历史 others 占位保留。`organize.py` 按其已归档站点版本整理原资料；同步新版官网前需按既有更新流程核对日期、题目与目录映射。

`courses/MAS.S62/` 保留稳定主题目录编号，官网Week、日期和PDF Lecture编号分别记录；官方大纲当前Week11/12的Environment主题仍使用目录10/11，11/11停课及来源冲突处理见该课SCHEDULE_OVERRIDES.json。根目录 `README.md`、`SOURCES.md` 与 `manifest.json` 提供课表、来源和下载状态。已公开讲义的教学周在对应目录提供 `notes.zh-CN.md`：以讲义为主线，结合阅读和参考资料解释机制、实验证据、实现、选型、成本及故障诊断，注明页码、版本和工程推导边界。

`courses/329z/` 按官网日期将教学与嘉宾交流课连续编号，分别记录 Week、日期、官网原题和 PDF Lecture 编号；停课和期末展示单独登记。根目录 `README.md`、`SOURCES.md`、`manifest.json` 是课表、来源版本和状态入口，逐课 `notes.zh-CN.md` 沿用上述完整讲解标准。`assignment/` 与 `code/` 的官方 starter 和课堂代码按固定提交归档，保留未实现部分。

课程目录中的 `SOURCES.md` 列出讲义、阅读材料和来源链接；综合笔记通常按课程讲义与参考资料组织，并标注引用位置和结论边界。`courses/11-768/10.DeepResearchAgents/` 可包含与 Deep Research 相关的金融 Agent 研究补充，例如 FutureX-Pro、MBABench、AURA 等论文核查笔记。

其他资料位于：

- `courses/11-768/assignment/assignment-1/`、`courses/11-768/assignment/assignment-2/`、`courses/11-768/assignment/assignment-3/`：11-768 的 Agent Harness、数据可视化 Agent 评测与强化学习训练作业资料、代码、测试和样例数据。作业 3 保留官方未完成的 starter code；来源提交与逐文件校验值见其 `SNAPSHOT.json`，不要把学生待实现部分当作归档损坏而填入答案。
- `courses/2680/assignment/`、`courses/2680/assignments/`、`courses/2680/project/`：CS2680 的作业 1–4、公开作业仓库快照和项目资料；作业入口见 `courses/2680/README.md`。
- `RAG-KDD-Cup/`：多个 KDD Cup RAG 挑战赛的论文、说明、笔记和参赛代码快照。目录中部分上游项目曾有独立 Git 历史；本仓库只管理其中收录的文件。
- `DSec/`：DeepSeek DSec 论文和中文解读。
- `BuildReasoningLLM/`：推理模型构建相关资料。
- `eval/`：AI 评测与评测工程相关资料。
- `engineering/`：面向具体工程问题的专题研究，例如 Knowledge Agents、金融投研智能体、OCR、文档上下文层和 CCA 工作流。该目录不是课程新增讲次；有些专题使用独立 `SOURCES.md`，有些把来源索引合并在主文末尾。
- `infra/`：AI 基础设施与 Agent 工程相关 PDF；`infra/1.DocumentContextLayer/` 存放文档上下文层、OCR、LlamaParse 与券商研报解析研究资料。
- `memoryForLLM/`：LLM 记忆机制综述及配套笔记。

## 编辑与维护

- 先查看目标主题目录的 `SOURCES.md`、README 或笔记中的资料索引，再编辑相关内容；没有统一的依赖安装、构建或测试命令。
- 论文和阅读网页使用完整标题命名，避免只用编号、方法简称、截断标题或 URL 摘要；文件系统不安全的标点替换为下划线。课程讲义、教程和上游代码快照保留官方原名及结构。原始论文文件名、来源链接、版本、页码和内容校验值保留在来源索引与 `tools/MATERIAL_RENAMES.json` 中，改名时同步更新本地引用、索引及校验记录。区分原文结论、基于来源的推导和工程建议，不把不同论文的实验结果混成统一结论。
- 新增课程或主题时，沿用编号目录结构，并提供 `SOURCES.md` 作为该目录的资料入口；笔记中的引用应能对应到仓库中的资料或稳定来源链接。
- 维护记录以当前状态为准：来源和获取限制放 `SOURCES.md`/`manifest.json`，笔记版本、最近内容审核范围、复读结论与未解决问题放课程 `REVIEW.json`。更新时覆盖对应条目，保留内容审核版本与仅路径/维护链接修改后的版本关系。迁移清单、逐轮审核、更新流水和校验输出放临时目录；仓库保留必要来源版本、正式实验记录与可重跑的校验脚本。
- 更新作业代码时，在对应作业目录中查看其 `README.md`、`ASSIGNMENT.md` 和 `pyproject.toml`，按该作业自己的环境与说明工作。不要假设仓库根目录有通用测试套件。
- 保留作业、挑战赛和上游快照中的原始文件结构。不要把根仓库误配置成这些子目录的工作环境，也不要覆盖未经本次任务授权修改的内容。
- 上传前排除 `.DS_Store`、缓存、实际凭据和本地环境文件；保留明确作为示例的 `.env.example`。二进制资料应保留原文件，不做可能损坏内容的文本转换。

### 中文课程讲解的通用标准

以下标准适用于各课程中文笔记的新增、补充与复核。现行复核标准版本为 `2026-11-30`。

- **以讲义为主线，展开完整讲解**：写作前按独立教学问题梳理原始材料，找出每个核心问题对应的页码、机制和证据。直接查看承载关键信息的图表、流程和实验结果。讲义只给出方法名或结论时，回查其引用的一手来源。连续动画、重复例子和过渡页可以合并。论文讨论课以指定阅读和讨论任务为主线。正文沿问题链解释概念为何引入、解决什么问题、如何工作及与前后内容的关系，结合来源补足证据和实践。
- **阅读支撑机制与结论**：Readings 补原理、实验对照与结论边界，References 补背景和实现；不同来源的版本、任务、预算和实验条件分别说明，不拼成未经验证的统一结论。
- **工程展开是讲解的一部分**：根据课程内容，用贯穿案例解释实现流程、方法选型、成本、状态、故障诊断及验证方式；可以提出超出 slides 的渐进实现顺序与实验设计，说明其解决的具体问题和适用条件。案例随课程选择，不要求每课套用同一业务场景或六步流程。
- **在相应位置标明来源边界**：区分“讲义内容”“阅读结论”“教学推导”“工程建议”和“未执行的实验设计”。来源边界用章节开头或邻近标注说明，不能只依赖文末总声明；推导与建议注明所依据的概念，不把相关讲义页码当作具体方案的直接出处。阅读地图也应区分讲义直接内容与主题延伸。
- **从原始材料反查正文**：逐个核对核心教学问题在正文中是否有可定位的解释，重要机制和结论能否回到实际页码或原文章节。只有标题、术语清单或宽泛页码的内容记为待补。核实工程扩展的推导依据、适用条件和实验执行状态。复核后在课程 `REVIEW.json` 的对应条目记录实际采用的 `review_standard_version`，沿用 `coverage`、`sources_read` 和 `remaining_issues` 记录核查范围、正文落点、关键图表页和剩余缺口。局部复核注明范围，整课通过以实际完成的整课复核为准。历史条目沿用原审核事实。

风格参考：[CS329Z 第 1 课完整讲解](courses/329z/1.IntroductionWhatAreAgenticSystems/notes.zh-CN.md)。参考其沿讲义展开、结合阅读与贯穿案例连接工程实践的方式；来源边界仍须逐项按上述标准复核，不机械复制章节结构。

## 课程的更新方式

- 更新 `courses/11-768/` 时，按课次目录手工维护：新增讲义、阅读材料或参考资料后，同步更新该课次的 `SOURCES.md`，在综合笔记中保留引用位置和结论边界；新增课次时使用 `编号.主题名/` 目录，并在本文件的 11-768 表格中补充说明。
- 更新 `courses/2680/` 时，运行 `python3 courses/2680/sync.py` 同步公开网站、阅读材料和作业；该脚本会调用 `organize.py` 整理课次目录，并更新来源索引与校验值。只整理已有下载文件时，单独运行 `python3 courses/2680/organize.py`。脚本需要 `requests` 和 `beautifulsoup4`。官网课表变化时，先核对 `courses/2680/organize.py` 中的课次日期、标题和目录名；运行后检查 `courses/2680/README.md`、`courses/2680/SOURCES.md`、各课次及作业的 `SOURCES.md`、`courses/2680/assignments/SNAPSHOT.json` 与 `courses/2680/CHECKSUMS.sha256`。下载失败、仅有验证页或上游快照未更新时，保留相应状态说明，不将其记为已获取的正文。
- 更新 `courses/MAS.S62/` 时，按下方“MAS.S62 后续更新流程”完成资料同步、逐课讲解维护和校验。依赖 `requests`、`beautifulsoup4`，可选 `pymupdf` 提取 PDF 元数据与检查引用页码。
- 更新 `courses/329z/` 时，先核对本学期官网、`README.md`、`SOURCES.md` 和 `manifest.json`，运行 `python3 courses/329z/sync.py` 获取新增公开资料；只刷新分类与索引使用 `python3 courses/329z/sync.py --organize-only`。依赖 `requests`、`beautifulsoup4`、`pymupdf`。公开讲义取得后同步维护完整中文讲解、实际 PDF 页码、阅读版本和 `REVIEW.json` 中的逐篇当前状态；同 URL 的修订使用 `--refresh-materials` 显式刷新，检查保留的旧版与 `review_required` 标记，复核完成后才解除标记。运行 `python3 courses/329z/verify.py --require-notes`，结果输出到终端，需要保存时显式指定 `--output /tmp/cs329z-check.json`。`site/`、`readings/` 和代码快照保留原貌；录像、HW2 等材料以官网实际公开状态为准，登录入口或概要不计为正文。完整交付要求：已取得公开讲义的每课均有讲解及绑定最终哈希的复核记录，校验无错误，未取得资料和未运行实验明确列出。
- `courses/2680/site/`、`courses/2680/readings/` 和 `courses/2680/assignments/course-repo/` 是原始归档或固定快照；不要直接翻译或改写其中原始内容。学习笔记、中文整理和工程解读应放在对应编号课次目录或明确的专题文件中。

### MAS.S62 后续更新流程

用户要求同步或更新 MAS.S62 时，更新范围同时包含公开资料和对应中文课程讲解。

1. **核对变化**：先读 `courses/MAS.S62/README.md`、`SOURCES.md`、`manifest.json` 和目标周的 `SOURCES.md`，对照本学期官网课表，确认新增讲义、嘉宾材料、教程、阅读和作业。以官网 Week、日期和课程原题确定归档位置，以 PDF 全文核实材料用途；周次、Lecture 编号和原文件名分别保留。课表改名或调整周次时，同步维护已有笔记、参考资料与引用，避免产生重复目录。
2. **同步资料**：运行 `python3 courses/MAS.S62/sync.py`，检查下载状态与文件实际内容。脚本会复用已有非网页文件；同一 URL 的讲义或论文发生修订时，需显式重新获取并核对版本、校验值及相关笔记。`site/`、`readings/` 保留原始内容，网页仅可调整本地导航。占位链接、登录页、验证页和下载失败保留明确状态，不计为已获取正文；项目页报告注明为往届案例。
3. **补齐逐课讲解**：每个新增公开讲义的教学周编写一篇完整 `notes.zh-CN.md`，同周主讲、嘉宾和教程整合讲解。以 Lecture 决定主线，Readings 补机制与实验证据，References 补背景和实现；先建立讲义页码、讲解章节与辅助材料的对应关系。按 Senior AI Engineer 的学习标准，覆盖优化对象、更新机制、反馈、持久状态、方法选型、实现流程、贯穿案例、实验对照与归因、成本、泛化、故障诊断、自测和答案。深度随课程内容调整，不用摘要或模板填充代替完整讲解。
4. **维护引用与版本**：已有课程的资料修订后，检查受影响的正文、公式、数字、图表及页码，保留用户已有补充。引用使用实际 PDF 页序（从 1 开始）、论文章节和本地文件链接，注明版本差异，区分原文结论、教学推导和工程建议。新增一手参考登记到本课 `REFERENCES.json`，记录 `title`、`url`、相对课目录的 `path` 和 `status`；取得并核实正文后用 `saved`，复用旧归档时另记来源，不冒充新的下载日期。
5. **刷新索引**：完成笔记和参考资料维护后，运行 `python3 courses/MAS.S62/sync.py --organize-only`，更新根目录与逐课 `SOURCES.md`、`README.md`、`manifest.json`、`LECTURE_LINKS.json` 和 `CHECKSUMS.sha256`。同步脚本不自动编写或覆盖 `notes.zh-CN.md`。
6. **验证与交付**：运行 `python3 courses/MAS.S62/verify.py --require-notes`，检查原始文件、分类副本、来源状态、本地链接和 PDF 引用页码；结果输出到终端，需要保留时重定向至临时目录。修改教学示例时实际运行并更新对应运行记录，说明验证范围。更新完成须满足：新增公开讲义的教学周均有完整讲解，修订资料对应的引用已更新，校验无错误，未取得内容及未运行的模型实验如实说明。向用户汇总新增资料、讲解入口和剩余获取限制。

### 11-768 与 2680 的中文讲解维护

- 完整讲解沿用 MAS.S62 的学习标准：讲义决定问题链，Readings 补机制和对照证据，References 补实现与背景；说明符号、假设、贯穿案例、实现流程、选型、成本、泛化与故障诊断，并提供自测和答案。课程导论、基础系统课按实际内容调整深度，不用模板填充。
- 新课先核对日期、官方标题、讲义封面与实际 PDF 页序；`2680` 第 9 课是论文讨论课，以官方阅读分组和讨论要求为主线，明确没有教师讲义 PDF，不把论文改称 lecture。
- 逐篇审核须完整阅读讲解，回查主讲义与高风险数字、公式、图表、版本和实验条件；发现问题修改后全文复读。删除依赖旧聊天的称谓和内部引用标记，使用可访问的本地来源链接；代码外数学采用 `$...$` / `$$...$$`。
- 补充原文放本课 `references/`，在 `REFERENCES.json` 记录 `title`、`url`、课目录相对 `path`、`status` 与取得文件的 SHA-256；复用旧归档记录原位置，不冒充新下载。未取得正文保留状态，不把验证页记为论文。`courses/2680/organize.py` 会将补充索引写回 SOURCES.md 并保留学习文档。
- 内容审核后更新各课程 `REVIEW.json` 的对应条目，绑定当前文件校验值、实际审核版本、来源核查范围、全文复读结论、未解决问题及限制。运行 `python3 tools/verify_course_notes.py` 检查记录、讲解覆盖、本地链接、PDF 页码和补充文件校验；结果输出到终端。该检查不自动评判内容正确性，也不替代人工精读。
- 可运行教学示例实际执行并保存结果；没有执行的 GPU、模型、API 或论文实验明确写为计划或未复现。提交前检查原始资料未被改写、学习入口可达，并按用户授权完成提交和推送。
