# CMU 11-768 来源总入口

- [官方课程](https://www.cmu-agents.com/) · [官方课表](https://www.cmu-agents.com/#/schedule) · [官方作业](https://www.cmu-agents.com/#/assignments)。
- [课程入口](README.md) · [完整课表与待更新目录](COURSE_SCHEDULE.md) · [官方大纲来源](../syllabus-snapshots/2026-11-26/README.md)。
- [2026 年 12 月 19 日核对依据](../syllabus-snapshots/2026-12-19/README.md)。各课 SOURCES.md 和 REFERENCES.json 记录原始链接、取得方式与文件版本。

## 当前归档与材料状态

[官网课表](../syllabus-snapshots/2026-11-26/cmu/schedule.json)与 21 份讲义保持不变。第 17、23 课尚未公开讲义。

[教师播放列表](https://www.youtube.com/playlist?list=PLSN0qpDfUvTM)列有 21 段录像。[网页课表](https://www.cmu-agents.com/#/schedule)只链接前 14 段。北京时间 12 月 13 日发布的 7 段录像对应本地第 15、16、18–22 课。按[本地课表](COURSE_SCHEDULE.md)可直接播放，[录像索引](../syllabus-snapshots/2026-12-19/cmu/recordings.json)保留题名、讲者、编号、发布时间和时长。核对范围为公开元数据，未下载视频或字幕，未将录像内容计入中文讲解审核。

以下是各课已归档的补充资料与仍待获取的内容。

| 课次 | 资料与使用说明 |
|---|---|
| [3 · 长上下文](3.LongContext/SOURCES.md) | Qwen3.8-Flash-Next 的中文文章和 28 页技术报告。旧网页框架仍保留。 |
| [11 · 进阶强化学习](11.AdvancedRLAlgorithms/SOURCES.md) | SWE-bench Verified 的发布说明、后续审计和讲义第 46 页的辅助奖励案例原文。 |
| [13 · Agent 安全](13.AgentSafety/SOURCES.md) | 讲义指定提交的 OpenShell 架构文档。 |
| [14 · OpenHands](14.OpenHands/SOURCES.md#sdk-examples) | 9 个讲义链接的 SDK 示例、两份仓库 README、Software Factory 原文与 Claude Code 演示 GIF。 |
| [15 · 编排与监控](15.OrchestrationAndMonitoring/SOURCES.md) | 补齐 OpenAI 的 Hugging Face 事件原文。Fujitsu 演讲链接仍不可用。 |
| [16 · Agents and the Future of Work](16.AgentsAndTheFutureOfWork/SOURCES.md) | 按课表补齐 5 篇指定阅读、31 项参考，另保留 4 项补充材料。[中文讲解](16.AgentsAndTheFutureOfWork/notes.zh-CN.md)列出 GDPval 和 TAHI 的版本差异。 |
| [17 · 可观测性与监控](17.ObservabilityAndMonitoring/SOURCES.md) | 取得 OpenAI 指定文章正文。[中文导学](17.ObservabilityAndMonitoring/reading-guide.zh-CN.md)用离线算例区分事件覆盖与条件召回，尚无公开讲义。 |
| [23 · Coding Agent 嘉宾课](23.GuestLecture20261124/SOURCES.md) | 已公布 Sasha Rush 的分享题目，尚无课件或阅读链接。 |

[作业 1](assignment/assignment-1/README.md)、[作业 2](assignment/assignment-2/SOURCES.md)、[作业 3](assignment/assignment-3/SOURCES.md)的上游文件逐一比对一致。提交分别为 [67498d8](https://github.com/cmu-agents/assignment-1/tree/67498d87e36f7b45a2a4ce82d65d1139fb6a51c0)（46 个文件）、[f609e76](https://github.com/cmu-agents/assignment-2/tree/f609e76d2efd302b4b8babee06c5592899010b8b)（289 个文件）和 [88d1b1f](https://github.com/cmu-agents/assignment-3/tree/88d1b1fa2aea58938d6d251847ce5559c4ac6558)（59 个文件）。学生待实现的部分原样保留。

[研究项目指南](project/SOURCES.md)含分组、海报与研究报告要求。报告 12/4 23:59 截止，最多可用 3 天 late days 至 12/7 23:59。官网未注明时区。

讲义和已有参考原件保留原始字节。录像仅保留入口。外站动态演示、受限网页和失效链接见各课来源索引。此次未逐篇追踪所有外部论文的最新修订。

## 校验与学习边界

在资料库根目录运行，结果直接输出到终端：

```bash
python3 tools/verify_course_notes.py --course 11-768
python3 tools/verify_assignment3_archive.py
python3 tools/verify_material_names.py
```

[REVIEW.json](REVIEW.json) 记录当前讲解版本、最近内容审核范围及限制；自动检查验证结构、引用与字节完整性，不代替语义精读。作业 3 公开测试的运行环境、失败类型和范围保留在 [BASELINE_TESTS.json](assignment/assignment-3/BASELINE_TESTS.json)。未运行的 GPU、真实模型/API、公开基准训练与学校提交，不记为已完成。
