# Harvard CS2680 Modern AI Systems 学习资料

[完整课表与待更新目录](COURSE_SCHEDULE.md) · [四课学习路线](../ROADMAP.zh-CN.md)

当前完整日历和材料发布状态以上述索引为准；下方保留既有资料归档入口。

本目录按 CMU 11-768 资料库的方式，**以课次为单位**整理 Harvard CS2680: Modern AI Systems: Agents and System Optimizations（2026 年秋季学期）。目录保持稳定编号，当前授课顺序以官方日期为准；名称保留官网课程原题的词语及 I、II、III 等分节标记，课表后续改题时保留既有目录路径。逐课 `SOURCES.md` 记录讲义与 `readings/` 中的阅读材料。第 9、16 课按官方分组讨论论文，没有教师讲义 PDF。目录编号和官网 PDF 编号分别保留。

官网同步日期：**2026-12-19**。[原课程网站](https://cs2680.com/) · [完整来源索引](SOURCES.md) · [课程信息](0.CourseInformation/SOURCES.md)

<!-- BEGIN COURSE INDEX -->

## Part I：Introduction to LLMs and agents

| 日期 | 课程原题与资料入口 | 官方讲义 PDF | 中文学习讲解 |
|---|---|---|---|
| 09-02 | [1. Course overview and logistics](1.CourseOverviewAndLogistics/SOURCES.md) | [1_intro.pdf](1.CourseOverviewAndLogistics/1_intro.pdf) | [中文讲解](1.CourseOverviewAndLogistics/notes.zh-CN.md) |
| 09-09 | [2. Agents use I: How Claude Code Works](2.AgentsUseI.HowClaudeCodeWorks/SOURCES.md) | [2_agent_use_1.pdf](2.AgentsUseI.HowClaudeCodeWorks/2_agent_use_1.pdf) | [中文讲解](2.AgentsUseI.HowClaudeCodeWorks/lecture_02_agent_use_integrated_notes.md) · [补充学习文档](2.AgentsUseI.HowClaudeCodeWorks/SOURCES.md) |
| 09-14 | [3. Agents use II: 100x Engineer with Multi-agents](3.AgentsUseII.100xEngineerWithMultiAgents/SOURCES.md) | [3_agent_use_2.pdf](3.AgentsUseII.100xEngineerWithMultiAgents/3_agent_use_2.pdf) | [中文讲解](3.AgentsUseII.100xEngineerWithMultiAgents/Lecture03_MultiAgent_完整学习讲义.md) |
| 09-16 | [4. Agents design I: context management and tool design](4.AgentsDesignI.ContextManagementAndToolDesign/SOURCES.md) | [4_agent_design_1.pdf](4.AgentsDesignI.ContextManagementAndToolDesign/4_agent_design_1.pdf) | [中文讲解](4.AgentsDesignI.ContextManagementAndToolDesign/lecture-04_context_and_tool_design_integrated.md) |
| 09-21 | [21. Student sharing I: Learning from Assignment 1](21.StudentSharingI/README.md) | 官网尚未提供 | 暂无中文讲解 |
| 09-23 | [5. Agents design II: multi-agent architecture, coordination, and communication](5.AgentsDesignII.MultiAgentArchitectureCoordinationAndCommunication/SOURCES.md) | [5_agent_design_2.pdf](5.AgentsDesignII.MultiAgentArchitectureCoordinationAndCommunication/5_agent_design_2.pdf) | [中文讲解](5.AgentsDesignII.MultiAgentArchitectureCoordinationAndCommunication/lecture-05_multi-agent-coordination_完整学习笔记.md) |
| 09-28 | [6. Agents design III: agent memory and reliability](6.AgentsDesignIII.AgentMemoryAndReliability/SOURCES.md) | [6_agent_design_3.pdf](6.AgentsDesignIII.AgentMemoryAndReliability/6_agent_design_3.pdf) | [中文讲解](6.AgentsDesignIII.AgentMemoryAndReliability/lecture06_agent_memory_reliability.md) |
| 09-30 | [7. Agent design IV: agent evaluation](7.AgentDesignIV.AgentEvaluation/SOURCES.md) | [7_agent_design_4.pdf](7.AgentDesignIV.AgentEvaluation/7_agent_design_4.pdf) | [中文讲解](7.AgentDesignIV.AgentEvaluation/Agent_Eval_Lecture07_Integrated_Notes.md) |
| 10-05 | [19. Guest lecture: Developing and Evaluating Agents in Enterprise Setting](19.GuestLectureDevelopingAndEvaluatingAgentsInEnterpriseSetting/README.md) | 官网尚未提供 | 暂无中文讲解 |
| 10-07 | [8. Advanced agent design I: Cost and performance](8.AdvancedAgentDesignI.CostAndPerformance/SOURCES.md) | [8_agent_design_5.pdf](8.AdvancedAgentDesignI.CostAndPerformance/8_agent_design_5.pdf) | [中文讲解](8.AdvancedAgentDesignI.CostAndPerformance/lecture-08_agent_cost_and_performance.md) |
| 10-14 | [9. Advanced agent design II: agent safety, self-evolving harness](9.AdvancedAgentDesignII.AgentSafetySelfEvolvingHarness/README.md) | 论文讨论课；官网未提供讲义 PDF | [中文讲解](9.AdvancedAgentDesignII.AgentSafetySelfEvolvingHarness/notes.zh-CN.md) |

## Part II：Systems for LLMs and agents

| 日期 | 课程原题与资料入口 | 官方讲义 PDF | 中文学习讲解 |
|---|---|---|---|
| 10-19 | [10. Efficient LLM serving basics I: intro to LLMs](10.EfficientLLMServingBasicsI.IntroToLLMs/SOURCES.md) | [9_llm_serving_basics_1.pdf](10.EfficientLLMServingBasicsI.IntroToLLMs/9_llm_serving_basics_1.pdf) | [中文讲解](10.EfficientLLMServingBasicsI.IntroToLLMs/notes.zh-CN.md) |
| 10-21 | [11. Efficient LLM serving basics II: intro to GPUs](11.EfficientLLMServingBasicsII.IntroToGPUs/SOURCES.md) | [10_llm_serving_basics_2a.pdf](11.EfficientLLMServingBasicsII.IntroToGPUs/10_llm_serving_basics_2a.pdf) | [中文讲解](11.EfficientLLMServingBasicsII.IntroToGPUs/notes.zh-CN.md) |
| 10-26 | [22. Student sharing II: Harness optimization](22.Assignment3StudentSharing/README.md) | PDF 需要密码；原件已归档，正文未取得 | 暂无中文讲解 |
| 10-28 | [23. Assignment 3 feedback](23.Assignment3Feedback/README.md) | PDF 需要密码；原件已归档，正文未取得 | 暂无中文讲解 |
| 11-02 | [26. Assignments feedback and agent pitfalls, GPU programming (cont.)](26.AssignmentsFeedbackAndAgentPitfallsGPUProgrammingContinued/README.md) | [feedback_assignment.pdf](26.AssignmentsFeedbackAndAgentPitfallsGPUProgrammingContinued/feedback_assignment.pdf) · [10_llm_serving_basics_2b.pdf](26.AssignmentsFeedbackAndAgentPitfallsGPUProgrammingContinued/10_llm_serving_basics_2b.pdf) | [中文讲解](26.AssignmentsFeedbackAndAgentPitfallsGPUProgrammingContinued/notes.zh-CN.md) |
| 11-04 | [12. Efficient LLM serving basics III: Batching, paging, and parallelism](12.EfficientLLMServingBasicsIII.BatchingPagingAndParallelism/SOURCES.md) | [11_llm_serving_basics_3.pdf](12.EfficientLLMServingBasicsIII.BatchingPagingAndParallelism/11_llm_serving_basics_3.pdf) | [中文讲解](12.EfficientLLMServingBasicsIII.BatchingPagingAndParallelism/notes.zh-CN.md) |
| 11-09 | [20. Guest lecture: Why Infrastructure sets the pace of AI](20.GuestLectureWhyInfrastructureSetsThePaceOfAI/README.md) | 官网尚未提供 | 暂无中文讲解 |
| 11-11 | [13. Efficient LLM serving: speculative decoding](13.EfficientLLMServing.SpeculativeDecoding/SOURCES.md) | [12_llm_serving_spec_decoding.pdf](13.EfficientLLMServing.SpeculativeDecoding/12_llm_serving_spec_decoding.pdf) | [中文讲解](13.EfficientLLMServing.SpeculativeDecoding/notes.zh-CN.md) |
| 11-16 | [16. Efficient LLM serving: KV-cache optimization and model architectures](16.EfficientLLMServing.KVCacheOptimizationAndModelArchitectures/SOURCES.md) | 论文讨论课；官网未提供讲义 PDF | [中文讲解](16.EfficientLLMServing.KVCacheOptimizationAndModelArchitectures/notes.zh-CN.md) |
| 11-18 | [24. Student sharing III: Showcase your serving engine (Assignment 4)](24.StudentSharingIII.EngineOptimizationsAndAgentEngineCoDesign/README.md) | PDF 需要密码；原件已归档，正文未取得 | 暂无中文讲解 |
| 11-30 | [15. Efficient LLM serving: quantization](15.EfficientLLMServing.PruningAndQuantization/SOURCES.md) | [13_llm_serving_quantization.pdf](15.EfficientLLMServing.PruningAndQuantization/13_llm_serving_quantization.pdf) | [中文讲解](15.EfficientLLMServing.PruningAndQuantization/notes.zh-CN.md) |
| 12-02 | [17. Systems for agents: routing, scheduling, prefix caching, and sandboxes](17.EfficientAgenticSystem.RoutingAndLoadBalancing/SOURCES.md) | [14_agent_serving.pdf](17.EfficientAgenticSystem.RoutingAndLoadBalancing/14_agent_serving.pdf) | [中文讲解](17.EfficientAgenticSystem.RoutingAndLoadBalancing/notes.zh-CN.md) |

完整日历和材料状态见[完整课表](COURSE_SCHEDULE.md)。目录编号保持稳定，表中按当前官方日期排序；[原调度与前缀缓存专题](14.EfficientAgenticSystems.SchedulingAndPrefixCaching/SOURCES.md)已并入 12/2 的第 17 课。历史 `18.EfficientAgenticSystems.Others`、`25.StudentSharingIV` 保留，不计为当前正式课次。原始 PDF 文件名保留官网编号。

### 文件名与归档位置核对（2026-10-23 历史记录）

2026-10-23 曾按当时课表日期、讲义封面、阅读链接和原始归档的校验值核对 18 个课次及 264 份阅读副本；该计数只描述当时版本。当前材料、获取限制及保留的旧阅读以本次 SOURCES.md 和 CHECKSUMS.sha256 为准。LPC 的历史 HTML 是浏览器验证页，不能视为阅读正文。

| 容易混淆的文件 | 核对结论与处理 |
|---|---|
| 第 10 课的 `9_llm_serving_basics_1.pdf` | 封面为 Introduction to LLM，对应 10 月 19 日；位置正确，保留官网文件名。 |
| 第 11 课的 `10_llm_serving_basics_2a.pdf` | 封面为 Intro to GPUs，对应 10 月 21 日；位置正确，保留官网文件名。 |
| 第 8 课的 `8_agent_design_5.pdf` | 封面用 Agent design V，课表用 Advanced agent design I；内容都是成本与性能，位置正确。 |
| `8_assignment3.pdf` | 是 Assignment 3: MadsOpt 的作业说明；归入 [作业 3](assignment/assignment-3/SOURCES.md)，第 8 课保留交叉链接。 |
| τ-bench、QuIP# | 文件名保留区分论文身份的符号含义，分别用 tau、Sharp 表示，并使用完整论文标题；旧名见改名记录。 |
| 笔记中的 `SOURCES(数字).md` | 上传时产生的旧别名，引用统一指向本课 `SOURCES.md`。 |

论文归档与阅读副本统一使用完整标题命名，网页阅读材料使用页面标题；MLA、SWA 等官网简称仍保留在课表和阅读标签中，文件名分别使用对应论文 DeepSeek-V2、Mistral 7B 的完整标题。原文件名、现路径、来源 URL 和内容校验值见 [文件改名记录](../../tools/MATERIAL_RENAMES.json)。同步与整理共用标题命名规则。各课的 SOURCES.md 另列本地学习笔记，便于区分笔记与教师讲义。

<!-- END COURSE INDEX -->

## 作业与项目

| 资料 | 本地入口 |
|---|---|
| 作业 1 · Mads-Lens | [说明及来源](assignment/assignment-1/SOURCES.md) |
| 作业 2 · Mads-Loop | [说明、starter code 与原始归档](assignment/assignment-2/SOURCES.md) |
| 作业 3 · Mads-Opt | [说明与 starter code](assignment/assignment-3/SOURCES.md) |
| 作业 4 · Mads-Serve | [说明、幻灯片与官方 starter code](assignment/assignment-4/SOURCES.md) |
| 作业 5 · Mads-Stack | [完整说明、幻灯片与官方 starter code](assignment/assignment-5/SOURCES.md) |
| 期末项目 | [项目说明](project/SOURCES.md) |

作业 4、5 均已发布完整说明、幻灯片和官方 starter archive。课程模型 API、集群和私有评测资源不在本目录中。原站提供的 `assignment2.tar.gz` 实际是普通 tar 归档，可用 `tar -xf` 解包。

## 原始归档与更新

官网页面最近同步于 2026-12-19，完整学期安排见 [COURSE_SCHEDULE.md](COURSE_SCHEDULE.md)。已有外部阅读复用此前归档，获取状态见 [SOURCES.md](SOURCES.md)，不将页面同步日期当作论文重新下载日期。部分 PDF 存在非致命解析告警；原始字节保留，局部渲染抽查可读不代表每张图均已检查。

- `site/`：课程网站的网页、幻灯片、样式和图片，保留原站目录结构。
- `readings/`：外部论文与网页的原始下载归档；编号课次目录中有按主题命名的学习副本。
- `assignments/course-repo/`：作业仓库的既有快照。2026-12-19 上游仓库仍不可访问，保留 2026-10-13 的固定提交；状态见 [SNAPSHOT.json](assignments/SNAPSHOT.json)。作业 4、5 使用课程网站的官方归档。
- [CHECKSUMS.sha256](CHECKSUMS.sha256)：原始归档文件的校验值。

视频和无法自动下载的网页保留在对应课次的 `SOURCES.md` 中；失败原因汇总于根目录 [SOURCES.md](SOURCES.md)。

运行 `python3 courses/2680/sync.py` 可更新公开资料、课次目录和来源索引；仅重新整理已有下载文件时可运行 `python3 courses/2680/organize.py`。脚本需要 Python 的 `requests` 与 `beautifulsoup4`。浏览完整的本地网站时，可在仓库根目录运行 `python3 -m http.server 8765 --directory courses/2680/site`，然后访问 `http://localhost:8765/`。

## 中文讲解复核与维护

稳定目录 1–13、15–17 和 26 均有完整中文讲解。第 9 课和[第 16 课](16.EfficientLLMServing.KVCacheOptimizationAndModelArchitectures/notes.zh-CN.md)为论文讨论课，无教师讲义 PDF。讲解分别按官网的 18 篇、13 篇阅读与讨论要求组织。第 2 课另保留一篇补充工程讲解。当前讲解版本、内容审核范围和限制见 [REVIEW.json](REVIEW.json)。运行 `python3 tools/verify_course_notes.py --course 2680` 检查讲解覆盖、引用和资料完整性。后续更新需同步维护讲解与补充资料索引；自动检查不能代替原文精读。

## 本次更新（2026-12-19）

[核对记录](../syllabus-snapshots/2026-12-19/README.md)显示课表、22 份站内 PDF 和 4 个作业包与 12 月 12 日归档一致。作业 3 的网页补入了[排行榜规则](site/assignments/assignment3.html#rules)。[第 8 课第 17 章](8.AdvancedAgentDesignI.CostAndPerformance/lecture-08_agent_cost_and_performance.md#ch17)用日期解析案例说明评分环境为什么可能与本地测试不同，以及哪些经验可以跨题保留。

第 8 课已归档 [Uber 成本优化原文](8.AdvancedAgentDesignI.CostAndPerformance/readings/Running_a_Software_Factory_Efficiently_at_Uber_Scale.html)。第 17 课另存 [Teola v3 预印本](17.EfficientAgenticSystem.RoutingAndLoadBalancing/references/Teola_Towards_End-to-End_Optimization_of_LLM-based_Applications.pdf)供对照，指定的 Ayo 会议版仍未取得。

## 期末两讲

11 月 30 日的[量化](15.EfficientLLMServing.PruningAndQuantization/notes.zh-CN.md)从数值格式讲到权重、激活和 KV cache。12 月 2 日的 [Agent 服务系统](17.EfficientAgenticSystem.RoutingAndLoadBalancing/notes.zh-CN.md)把路由、工作流调度、前缀缓存和沙箱放进同一次任务中讲解。两个目录沿用旧编号，讲义文件保留官网编号 13、14。

11 月 23 日改为自主项目时间。旧[调度与前缀缓存阅读](14.EfficientAgenticSystems.SchedulingAndPrefixCaching/SOURCES.md)可作延伸阅读。作业 3 的模型变更和项目展示时间见[来源索引](SOURCES.md)。
