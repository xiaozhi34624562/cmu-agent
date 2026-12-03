# CS329Z 第 16 课录像导读：SWE-bench 的构建与演进

2026-11-16，Week 9。Carlos Jimenez、Alexander Wettig 与 John Yang 探讨软件工程 Agent 的评测。[官方公开视频](https://www.youtube.com/watch?v=heiGKFgvJvk) · [课程来源](SOURCES.md)。以下时间与主题取自 Stanford Online 的视频章节和简介，指定论文提供可复查的技术细节。官网未提供本次嘉宾讲义 PDF，本地未取得录像或逐字稿。

## 按问题观看

| 录像起点 | 学习问题 |
|---|---|
| [02:32](https://www.youtube.com/watch?v=heiGKFgvJvk&t=152s) · [05:36](https://www.youtube.com/watch?v=heiGKFgvJvk&t=336s) · [08:10](https://www.youtube.com/watch?v=heiGKFgvJvk&t=490s) | 为什么源自真实项目的 issue 和合并 PR 适合构造任务？早期基线之外，还要怎样检验训练数据接触或记忆的影响？ |
| [15:35](https://www.youtube.com/watch?v=heiGKFgvJvk&t=935s) · [24:54](https://www.youtube.com/watch?v=heiGKFgvJvk&t=1494s) | 为什么环境构建耗费大量工作？合并 PR 中哪些测试能证明从失败变为通过，哪些属于已有行为？ |
| [30:14](https://www.youtube.com/watch?v=heiGKFgvJvk&t=1814s) · [37:46](https://www.youtube.com/watch?v=heiGKFgvJvk&t=2266s) | 基准被采用后怎样发现任务质量问题？终端脚手架怎样帮助早期聊天模型，强模型为何可能适配更简单的界面？ |
| [44:29](https://www.youtube.com/watch?v=heiGKFgvJvk&t=2669s) · [47:56](https://www.youtube.com/watch?v=heiGKFgvJvk&t=2876s) | 评测团队如何协作，当前高分后应评价什么新能力？ |
| [53:52](https://www.youtube.com/watch?v=heiGKFgvJvk&t=3232s) · [1:06:25](https://www.youtube.com/watch?v=heiGKFgvJvk&t=3985s) · [1:12:09](https://www.youtube.com/watch?v=heiGKFgvJvk&t=4329s) | 用 Agent 参与创建评测时，应检查哪些日志？评分器对已知好坏样例的行为如何校准？ |

## 边读论文边验证设计

**指定阅读。** 对照 SWE-bench 原论文的数据集构造和评测设置。给定问题描述、仓库初态、可重现依赖和测试时，F2P 验证问题修复，P2P 检查选定的已有行为。视频简介另外谈到人工筛查得到的 500 题 Verified 切片；它与原论文的大测试集有不同分布，分数引用时应注明具体版本。视频章节的早期基线是作者回顾，报实验结果宜回查论文对应表格。[SWE-bench 原论文](readings/SWE-bench_Can_Language_Models_Resolve_Real-World_GitHub_Issues.pdf) · [SWE-bench Verified 官方说明](https://openai.com/index/introducing-swe-bench-verified/)

![SWE-bench 从合并 PR 到验证任务](figures/paper-p002-swe-bench-filtering.png)

沿仓库筛选、问题与合并 PR 关联、可安装和测试检查顺序读。此图来自指定论文，不是录像截帧。 [论文实际 PDF 第 2 页](readings/SWE-bench_Can_Language_Models_Resolve_Real-World_GitHub_Issues.pdf#page=2)

**教学练习。** 在自己有权限的仓库选择一个普通正确性问题。先构造能在旧版本稳定失败的测试，再保留一条旧功能测试以及一个合理的替代修复。在固定环境里比较原版本、参考修复和表面修复的三种判分。环境故障、补丁无法应用、测试不全分别记录。若用模型整理运行日志，由人抽核原始动作和正负样例，确认报告说的成功有可独立核对的证据。[第 18 课的编码 Agent 与 ACI 讲解](../18.CodingSoftwareAgents/notes.zh-CN.md)

例如 Java 服务把显式提供的 `0` 当成了字段缺失。F2P 应先证明旧版本不能正确保留 `0`，修完后该项通过。P2P 检查原来缺省值的行为仍成立。如果合理的替代修复通过两类测试却仍被判错，要再查评分规则是否把参考补丁的写法当成唯一正确实现。如果两个版本都因依赖未加载而无法启动，则没有判定到修复效果。这个例子来自教学设计，阅读论文时可对照任务构造和评价流程。

示例为教学设计，未运行模型或重现实验。
