# 16. Agents and the Future of Work

- 官方日期：**2026-10-27**；讲者：**Zora Wang**。
- 官方课表标题：**Agents and the Future of Work**；PDF 封面标题：**AI Agents for Human Work**。
- 官网：[CMU 11-768 AI Agents](https://www.cmu-agents.com/#/schedule)。本地编号 16 是归档次序，不等于官方 Lecture 编号。
- 2026-12-12 核对[官网课表 10a 原始字段](../../syllabus-snapshots/2026-11-26/cmu/schedule.json)。2026-10-28 归档的讲义和 9 份研究材料保留原文件与取得记录。日期采用 Asia/Shanghai。
- [课程录像 · 17. AI Agents for Human Work](https://www.youtube.com/watch?v=rhj9AdsWDYM) · Zora Wang。录像第 17 讲对应本地第 16 课，按讲者、主题和讲义封面核对。时长与发布信息见[教师播放列表索引](../../syllabus-snapshots/2026-12-19/cmu/recordings.json)。

## 原始讲义与学习入口

- [完整中文讲解](notes.zh-CN.md)。
- [可运行教学算例](examples/evaluation_math.py)与[实际执行记录](examples/EXECUTION.json)：只验证构造的成本、分母和条件概率计算，不代表模型实验。
- [AI Agents for Human Work · 62 页官方 PDF](2026-10-27-zora-wang.pdf)。
  - Source: https://www.cmu-agents.com/slides/2026-10-27-zora-wang.pdf
  - Original filename: `2026-10-27-zora-wang.pdf`；保留原始字节。
  - SHA-256: `e07e9da87a97680981fca5b3ba766a7c620c83e8c1515fb75a798fe5812b79b1`。
- 课表列出 **5 篇指定阅读** 和 **31 项参考**，均已归档。下表按官网顺序列出对应版本，另列与讲解、官网网页相关的 4 份补充材料。

## 讲义页码与讲解主线

下表及讲解均采用实际 PDF 页序，从 1 开始。

| PDF 页序 | 问题链 | 核对与补充来源 |
|---|---|---|
| 1–14 | 基准表现、采用情况与真实工作之间的差距 | METR；RLI；讲义中的使用统计与榜单快照 |
| 15–25 | 如何定义与采样工作任务，覆盖哪些职业和交付物 | GDPval、RLI、WORKBank；工作覆盖审计 |
| 26–32 | Agent 的运行环境、工具与真实软件/数据差异 | 主讲义：Google Docs/LibreOffice、任务表与真实财务表 |
| 33–45 | 可执行评估、开放任务 rubric、人工偏好与 LLM judge | GDPval；主讲义中的评估局限与自偏好案例 |
| 46–53 | 协作、时间成本、安全与有意义的工作 | WORKBank 的 HAS；CollabSkill、TAHI；主讲义成本/安全案例 |
| 54–62 | 劳动力市场暴露、替代与新任务、观测证据与学习 | GPTs are GPTs；Canaries 版本差异；主讲义观点 |

课表的原标签、原链接、实际下载或复用来源、原文件名、版本和 SHA-256 见 [REFERENCES.json](REFERENCES.json)。文件按正文题名命名，指定阅读中已有的原件保留在原路径，避免讲解引用失效。

## 指定阅读

| 序号 | 本地原文 | 版本与页数 | 取得方式 | 在线入口 |
|---|---|---|---|---|
| 1 | [How Well Does Agent Development Reflect Real-World Work?](references/How_Well_Does_Agent_Development_Reflect_Real-World_Work.pdf) | 2603.01203v2 · 24 页 | 本课原件 | [来源](https://arxiv.org/abs/2603.01203) |
| 2 | [GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks](readings/GDPval_Evaluating_AI_Model_Performance_on_Real-World_Economically_Valuable_Tasks.pdf) | 2510.04374v1 · 29 页 | 下载 | [来源](https://arxiv.org/abs/2510.04374) |
| 3 | [CollabSkill: Evaluating Human-Agent Collaboration On Real-World Tasks](references/CollabSkill_Evaluating_Human-Agent_Collaboration_On_Real-World_Tasks.pdf) | 2606.09833v2 · 28 页 | 本课原件 | [来源](https://arxiv.org/abs/2606.09833) |
| 4 | [Efficient Test-Time Adaptation through Human-Agent Interaction](readings/Efficient_Test-Time_Adaptation_through_Human-Agent_Interaction.pdf) | 2609.04141v2 · 30 页 | 下载 | [来源](https://arxiv.org/abs/2609.04141) |
| 5 | [Future of Work with AI Agents: Auditing Automation and Augmentation Potential across the U.S. Workforce](references/Future_of_Work_with_AI_Agents_Auditing_Automation_and_Augmentation_Potential_across_the_U.S._Workforce.pdf) | 2506.06576v3 · 45 页 | 本课原件 | [来源](https://arxiv.org/abs/2506.06576) |

第 4 篇在课表中的标题仍用 *Human-AI Interaction*。2026-11-13 的 v2 封面改为 *Human-Agent Interaction*，下方另列讲解引用的 v1。

## 官网参考资料

| 序号 | 本地原文 | 版本与页数 | 取得方式 | 在线入口 |
|---|---|---|---|---|
| 1 | [How AI is transforming work at Anthropic](references/How_AI_is_transforming_work_at_Anthropic.html) | Anthropic，2025-12-02 · 网页 | 下载 | [来源](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic) |
| 2 | [Measuring AI Ability to Complete Long Software Tasks](references/Measuring_AI_Ability_to_Complete_Long_Software_Tasks.html) | METR，2025-03-19 · 网页 | 下载 | [来源](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) |
| 3 | [GPT-6 Astra: A new generation of intelligence](references/GPT-6_Astra_A_new_generation_of_intelligence.html) | OpenAI，含 2026-12-11 更新 · 网页 | 下载 | [来源](https://openai.com/index/gpt-6-astra/) |
| 4 | [Remote Labor Index: Measuring AI Automation of Remote Work](references/Remote_Labor_Index_Measuring_AI_Automation_of_Remote_Work.pdf) | 2510.26787v1 · 31 页 | 本课原件 | [来源](https://arxiv.org/abs/2510.26787) |
| 5 | [Position: Humans are Missing from AI Coding Agent Research](references/Position_Humans_are_Missing_from_AI_Coding_Agent_Research.pdf) | 2608.12355v1 · 30 页 | 下载 | [来源](https://arxiv.org/abs/2608.12355) |
| 6 | [The GenAI Divide: State of AI in Business 2025](references/The_GenAI_Divide_State_of_AI_in_Business_2025.pdf) | MIT NANDA，2025 年 7 月 · 26 页 | 下载 | [来源](https://web.archive.org/web/20250818145714/https://nanda.media.mit.edu/ai_report_2025.pdf) |
| 7 | [O\*NET Database at O\*NET Resource Center](references/O_NET_Database_at_O_NET_Resource_Center.html) | O*NET 31.0 数据库说明页 · 网页 | 下载 | [来源](https://www.onetcenter.org/database.html) |
| 8 | [JobBench: Aligning Agent Work With Human Will](references/JobBench_Aligning_Agent_Work_With_Human_Will.pdf) | 2605.26329v1 · 38 页 | 下载 | [来源](https://arxiv.org/abs/2605.26329) |
| 9 | [OpenCUA: Open Foundations for Computer-Use Agents](references/OpenCUA_Open_Foundations_for_Computer-Use_Agents.pdf) | 2508.09123v3 · 44 页 | [复用原件](../7.ComputerUseAgents/readings/OpenCUA_Open_Foundations_for_Computer-Use_Agents.pdf) | [来源](https://arxiv.org/abs/2508.09123) |
| 10 | [BAGEL: Bootstrapping Agents by Guiding Exploration with Language](references/BAGEL_Bootstrapping_Agents_by_Guiding_Exploration_with_Language.pdf) | 2403.08140v2 · 17 页 | 下载 | [来源](https://arxiv.org/abs/2403.08140) |
| 11 | [NNetNav: Unsupervised Learning of Browser Agents Through Environment Interaction in the Wild](references/NNetNav_Unsupervised_Learning_of_Browser_Agents_Through_Environment_Interaction_in_the_Wild.pdf) | 2410.02907v2 · 20 页 | 下载 | [来源](https://arxiv.org/abs/2410.02907) |
| 12 | [Measuring what Matters: Construct Validity in Large Language Model Benchmarks](references/Measuring_what_Matters_Construct_Validity_in_Large_Language_Model_Benchmarks.pdf) | 2511.04703v1 · 29 页 | 下载 | [来源](https://arxiv.org/abs/2511.04703) |
| 13 | [TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks](references/TheAgentCompany_Benchmarking_LLM_Agents_on_Consequential_Real_World_Tasks.pdf) | 2412.14161v3 · 24 页 | 下载 | [来源](https://arxiv.org/abs/2412.14161) |
| 14 | [Gym-Anything: Turn Any Software into an Agent Environment](references/Gym-Anything_Turn_Any_Software_into_an_Agent_Environment.pdf) | 2604.06126v2 · 75 页 | 下载 | [来源](https://arxiv.org/abs/2604.06126) |
| 15 | [WebArena: A Realistic Web Environment for Building Autonomous Agents](references/WebArena_A_Realistic_Web_Environment_for_Building_Autonomous_Agents.pdf) | 2307.13854v4 · 22 页 | [复用原件](../7.ComputerUseAgents/readings/WebArena_A_Realistic_Web_Environment_for_Building_Autonomous_Agents.pdf) | [来源](https://arxiv.org/abs/2307.13854) |
| 16 | [Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces](references/Terminal-Bench_Benchmarking_Agents_on_Hard_Realistic_Tasks_in_Command_Line_Interfaces.pdf) | 2601.11868v1 · 84 页 | 下载 | [来源](https://arxiv.org/abs/2601.11868) |
| 17 | [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](references/SWE-bench_Can_Language_Models_Resolve_Real-World_GitHub_Issues.pdf) | 2310.06770v3 · 52 页 | 下载 | [来源](https://arxiv.org/abs/2310.06770) |
| 18 | [DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research](references/DR_Tulu_Reinforcement_Learning_with_Evolving_Rubrics_for_Deep_Research.pdf) | 2511.19399v3 · 56 页 | [复用原件](../10.DeepResearchAgents/readings/DR_Tulu_Reinforcement_Learning_with_Evolving_Rubrics_for_Deep_Research.pdf) | [来源](https://arxiv.org/abs/2511.19399) |
| 19 | [Self-Preference Bias in Rubric-Based Evaluation of Large Language Models](references/Self-Preference_Bias_in_Rubric-Based_Evaluation_of_Large_Language_Models.pdf) | 2604.06996v3 · 27 页 | 下载 | [来源](https://arxiv.org/abs/2604.06996) |
| 20 | [Why SWE-bench Verified no longer measures frontier coding capabilities](references/Why_SWE-bench_Verified_no_longer_measures_frontier_coding_capabilities.html) | OpenAI，2026-02-23 · 网页 | [复用原件](../11.AdvancedRLAlgorithms/references/Why_SWE-bench_Verified_no_longer_measures_frontier_coding_capabilities.html) | [来源](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) |
| 21 | [LiveCodeBench: Holistic and Contamination Free Evaluation of Large Language Models for Code](references/LiveCodeBench_Holistic_and_Contamination_Free_Evaluation_of_Large_Language_Models_for_Code.pdf) | 2403.07974v2 · 46 页 | [复用原件](../22.GuestLecture20261119/references/LiveCodeBench_Holistic_and_Contamination_Free_Evaluation_of_Large_Language_Models_for_Code.pdf) | [来源](https://arxiv.org/abs/2403.07974) |
| 22 | [CowPilot: A Framework for Autonomous and Human-Agent Collaborative Web Navigation](references/CowPilot_A_Framework_for_Autonomous_and_Human-Agent_Collaborative_Web_Navigation.pdf) | 2501.16609v4 · 10 页 | 下载 | [来源](https://arxiv.org/abs/2501.16609) |
| 23 | [Modeling Distinct Human Interaction in Web Agents](references/Modeling_Distinct_Human_Interaction_in_Web_Agents.pdf) | 2602.17588v4 · 23 页 | 下载 | [来源](https://arxiv.org/abs/2602.17588) |
| 24 | [On the Navier–Stokes Millennium Prize Problem](references/On_the_Navier_Stokes_Millennium_Prize_Problem.html) | OpenAI，2026-09-08 · 网页 | 下载 | [来源](https://openai.com/index/navier-stokes-solution/) |
| 25 | [Into the Unknown: Benchmarking AI agents on open scientific research problems](references/Into_the_Unknown_Benchmarking_AI_agents_on_open_scientific_research_problems.pdf) | 2610.19159v1 · 163 页 | 下载 | [来源](https://arxiv.org/abs/2610.19159) |
| 26 | [OpenAgentSafety: A Comprehensive Framework for Evaluating Real-World AI Agent Safety](references/OpenAgentSafety_A_Comprehensive_Framework_for_Evaluating_Real-World_AI_Agent_Safety.pdf) | 2507.06134v2 · 26 页 | [复用原件](../13.AgentSafety/references/OpenAgentSafety_A_Comprehensive_Framework_for_Evaluating_Real-World_AI_Agent_Safety.pdf) | [来源](https://arxiv.org/abs/2507.06134) |
| 27 | [When Benign Inputs Lead to Severe Harms: Eliciting Unsafe Unintended Behaviors of Computer-Use Agents](references/When_Benign_Inputs_Lead_to_Severe_Harms_Eliciting_Unsafe_Unintended_Behaviors_of_Computer-Use_Agents.pdf) | 2602.08235v2 · 84 页 | 下载 | [来源](https://arxiv.org/abs/2602.08235) |
| 28 | [Are We Automating the Joy Out of Work? Designing AI to Augment Work, Not Meaning](references/Are_We_Automating_the_Joy_Out_of_Work_Designing_AI_to_Augment_Work_Not_Meaning.pdf) | 2603.14963v1 · 46 页 | 下载 | [来源](https://arxiv.org/abs/2603.14963) |
| 29 | [GPTs are GPTs: An Early Look at the Labor Market Impact Potential of Large Language Models](references/GPTs_are_GPTs_An_Early_Look_at_the_Labor_Market_Impact_Potential_of_Large_Language_Models.pdf) | 2303.10130v5 · 36 页 | 本课原件 | [来源](https://arxiv.org/abs/2303.10130) |
| 30 | [Automation and New Tasks: How Technology Displaces and Reinstates Labor](references/Automation_and_New_Tasks_How_Technology_Displaces_and_Reinstates_Labor.pdf) | NBER Working Paper 25684，2019 年 3 月 · 67 页 | [MIT 存档](https://ide.mit.edu/wp-content/uploads/2019/06/52578-w25684.pdf) | [来源](https://www.nber.org/papers/w25684) |
| 31 | [Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence](references/Canaries_in_the_Coal_Mine_Six_Facts_about_the_Recent_Employment_Effects_of_Artificial_Intelligence.pdf) | Stanford，2026 年 8 月 · 140 页 | 本课原件 | [来源](https://digitaleconomy.stanford.edu/wp-content/uploads/2025/08/Canaries_BrynjolfssonChandarChen.pdf) |

第 3 项网页已包含授课日后的更新。第 6 项是课表指定的网页存档快照，报告封面日期为 2025 年 7 月。第 7 项保存 O\*NET 数据库说明页和下载入口，未打包数据库。第 30 项的 NBER 页面及 PDF 请求超时，MIT 存档正文封面确认是 2019 年 3 月的 Working Paper 25684。

## 与讲解和官网网页相关的补充材料

| 序号 | 本地原文 | 版本与页数 | 取得方式 | 在线入口 |
|---|---|---|---|---|
| 1 | [GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks](references/GDPval_Evaluating_AI_Model_Performance_on_Real-World_Economically_Valuable_Tasks.pdf) | OpenAI 发布版 · 29 页 | 本课原件 | [来源](https://cdn.openai.com/pdf/d5eb7428-c4e9-4a33-bd86-86dd4bcf12ce/GDPval.pdf) |
| 2 | [Efficient Test-Time Adaptation through Human-AI Interaction](references/Efficient_Test-Time_Adaptation_through_Human-AI_Interaction.pdf) | 2609.04141v1 · 30 页 | 本课原件 | [来源](https://arxiv.org/abs/2609.04141v1) |
| 3 | [Measuring AI Ability to Complete Long Software Tasks](references/Measuring_AI_Ability_to_Complete_Long_Software_Tasks.pdf) | 2503.14499v4 · 45 页 | [复用原件](../../2680/readings/papers/Measuring_AI_Ability_to_Complete_Long_Software_Tasks.pdf) | [来源](https://arxiv.org/pdf/2503.14499v4) |
| 4 | [Finite Time Blowup for Navier–Stokes](references/Finite_Time_Blowup_for_Navier_Stokes.pdf) | OpenAI，2026-12-12 所取版本 · 166 页 | 下载 | [来源](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf) |

前三项分别保留 GDPval 发布版、TAHI v1 和 METR 论文。第 4 项来自官网参考第 24 项网页的论文入口，仅存档论文，未验证数学证明。

## 数字与版本边界

- **METR**：约七个月翻倍指指定软件任务集的 50% 成功率、人类完成时长口径；不是 Agent 实际运行时间或就业替代速度。讲义含后续榜单模型，不能当作 2025 年首次论文实验。
- **GDPval** 两版都是 29 页，但图 11 的职业分组结果在 [OpenAI 版第 13 页](references/GDPval_Evaluating_AI_Model_Performance_on_Real-World_Economically_Valuable_Tasks.pdf#page=13)和 [arXiv v1 第 15 页](readings/GDPval_Evaluating_AI_Model_Performance_on_Real-World_Economically_Valuable_Tasks.pdf#page=15)。回查讲解时请按原链接选版。全集 1,320 个任务，公开 gold 子集 220 个；主结果的专家偏好与自动 grader 的人类一致率是不同指标。
- **RLI**：归档的 v1 摘要最高端到端自动化率为 2.5%；讲义截图为后续榜单，不能将两版数字混用。
- **WORKBank**：46.1% 的口径是按任务平均意愿判断希望自动化的任务占比，不能改写为 46.1% 工作者希望失业或已可被替代。HAS 是所需人类参与程度，不是从低到高越优秀的评分。
- **GPTs are GPTs**：任务暴露使用等质量下节约时间的前瞻判断，不等于实际采用、净就业变化或因果替代率。
- **Canaries** 的官网课表链接含 `2025/08`，本课早期归档入口含 `2025/11`。两者实际取得的都是 [2026 年 8 月版](https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf)，共 140 页，文件哈希相同。讲义第 60 页保留 2025 年图，中文讲解需区分旧图与新正文；本次没有取得与该旧图完全对应的 2025 历史 PDF。当前正文中的相关性不等于单独识别出 AI 的因果效果。

## 核查范围与限制

- 2026-12-12 对照课表逐项核实来源。表中 34 份 PDF 共 1,642 页，不含 62 页主讲义。已核对各份 PDF 的封面题名、页数、版本标记、文件哈希，并逐页测试文字提取。6 个网页均检查了标题和实际页面正文，原始 HTML 未打包站外资源。
- WORKBank 和 RLI 在解析压缩流时有警告，两个 TAHI 版本和 OpenCUA 在提取带位置的替代文本时有警告。重新获取的 PDF 与相应归档校验值一致。引用公式、图表时应以原页为准。
- 主讲义的既有逐页核查、原文阅读范围及中文讲解复读记录见课程 [REVIEW.json](../REVIEW.json)。补齐来源索引和逐页提取测试只用于资料核验，不能据此推断已经精读所有新收录的论文。
- 本次未下载视频、调用收费 API 或 GPU、复现模型实验或进行劳动市场因果分析。教学算例的验证范围见上方执行记录。
