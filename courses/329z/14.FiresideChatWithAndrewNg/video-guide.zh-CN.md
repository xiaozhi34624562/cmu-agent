# CS329Z 第 14 课录像导读：Fireside Chat with Andrew Ng

2026-11-09，Week 8。斯坦福大学 Diyi Yang 与 Andrew Ng 对谈。[官方公开视频](https://www.youtube.com/watch?v=aDHf1r6ZZRA) · [课程来源](SOURCES.md)。以下时间与主题依据 Stanford Online 的视频章节和简介。主讲没有公开 PDF，本地未取得录像或逐字稿。

## 按问题观看

| 录像起点 | 学习问题 |
|---|---|
| [00:24](https://www.youtube.com/watch?v=aDHf1r6ZZRA&t=24s) · [04:52](https://www.youtube.com/watch?v=aDHf1r6ZZRA&t=292s) | 什么时候继续做原型，什么时候收集固定的黄金集与回归集？出错时怎样把问题归到脚手架、工具权限或模型？ |
| [08:56](https://www.youtube.com/watch?v=aDHf1r6ZZRA&t=536s) · [14:21](https://www.youtube.com/watch?v=aDHf1r6ZZRA&t=861s) | Agent 工程为什么要反复修改设计？哪些工作有可执行验证，哪些仍需针对业务取舍做判断？ |
| [20:28](https://www.youtube.com/watch?v=aDHf1r6ZZRA&t=1228s) · [28:34](https://www.youtube.com/watch?v=aDHf1r6ZZRA&t=1714s) | 聊天机器人帮助完成任务和促进学习有什么不同？代码量增加后，哪些高风险决策仍值得人工评审？ |
| [41:29](https://www.youtube.com/watch?v=aDHf1r6ZZRA&t=2489s) · [43:36](https://www.youtube.com/watch?v=aDHf1r6ZZRA&t=2616s) | 从简明实现、Token 激励与学术团队资源讨论中，区分研究问题和可验证的工程约束。 |
| [47:29](https://www.youtube.com/watch?v=aDHf1r6ZZRA&t=2849s) 起 | 观众问答涉及开放权重、组织中的知识差距、科研工作、编程方式与教育。带着“哪些是受访者预测、哪些有公开数据支撑”来听。 |

## 应用到课程项目

**基于官方简介的学习练习。** 选一个已能运行的 Agent，例如课程公告整理助手。列出三条有明确验收条件的失败轨迹，把错误按抽取、工具结果、权限或交付状态归因；再选一条需要使用者判断的任务，写明判断依据、待澄清处与人工审阅点。定义一个切换标准：当团队能重复观察同一种失败时，将它放入带稳定输入和运行环境的回归集。可以用[第 13 课](../13.EvaluationFundamentalsBenchmarkDesign/notes.zh-CN.md)写任务契约，用[第 15 课](../15.LLMAsJudgeEvaluationInfrastructure/notes.zh-CN.md)设计主观评分器。该练习为本地教学设计，未运行 Agent 实验。

试着用同一失败走完练习。若助手找到了公告，但把发布日期当成报告期，先保存原文、抽取字段及最终输出。两次重跑都出现同样错误，就能固定这个输入，把「发布日期与报告期各对应什么」写成独立断言。若下一版只改了措辞却仍判断错日期，测试应继续失败。这个例子用于验证自己的改动，与对谈原话分开。
