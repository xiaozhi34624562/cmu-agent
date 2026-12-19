# 15. LLM-as-Judge & Evaluation Infrastructure

- 官网 Week：8；日期：2026-11-11；本地编号按教学课次连续排列。
- 来源：https://cs329z.stanford.edu/index.html#schedule

## Lecture / code / video

- [lecture15.pdf](slides/lecture15.pdf) — 88 页；SHA-256：`545ac41688dbea919ca471c93ba3dbf89ee71f85fcfd19d0a4ad65fc073f950e`
  - Source: https://web.stanford.edu/class/cs329z/slides/lecture15.pdf
  - 官方文件名编号：15；实际 PDF 页序从 1 开始，与 Week / 本地课次分别记录。
- [官网录像入口](https://youtu.be/J61-q-mk9y0)；外部链接，本地未归档录像或逐字稿。

## Assigned readings

- [Demystifying Evals for AI Agents](readings/Demystifying_Evals_for_AI_Agents.html)
  - Source: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
  - SHA-256: `5c8dd2cb4e44c0fe68af9277eff5c8b367baf4f80ad56f4a8b51dd71f191ef86`
  - 实际归档页面标题：Demystifying evals for AI agents \ Anthropic；官网阅读标签仍原样保留在 manifest 的课表记录中。
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](readings/Judging_LLM-as-a-Judge_with_MT-Bench_and_Chatbot_Arena.pdf)
  - Source: https://arxiv.org/abs/2306.05685
  - SHA-256: `1574982845157569b85c1214bfa9987000384d7a5e3b5fbdcc5a29afec59cb81`
  - 实际归档版本：2306.05685v4；不将官网的会议/期刊年份视为该 PDF 已是最终发表版。
- [AutoMetrics: Approximate Human Judgements with Automatically Generated Evaluators](readings/AutoMetrics_Approximate_Human_Judgements_with_Automatically_Generated_Evaluators.pdf)
  - Source: https://arxiv.org/abs/2512.17267
  - SHA-256: `5ec16b2c6c6f99a31f8d316a84f2d72942861ab2397c8c3b82352c680d92d9e6`
  - 实际归档版本：2512.17267v1；不将官网的会议/期刊年份视为该 PDF 已是最终发表版。

## Additional readings

- [AutoLibra: Agent Metric Induction from Open-Ended Human Feedback](readings/AutoLibra_Agent_Metric_Induction_from_Open-Ended_Human_Feedback.pdf)
  - Source: https://openreview.net/forum?id=4BjGVZ7Bxn
  - SHA-256: `162358ef8ee3233e3d588282d24ef2c520d45c1ea00588432ab51dfe41789776`
  - [ICLR 2026 官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/20cb0454d5d9afca1c945d25e439659c-Abstract-Conference.html)，[正文下载地址](https://proceedings.iclr.cc/paper_files/paper/2026/file/20cb0454d5d9afca1c945d25e439659c-Paper-Conference.pdf)。课表所列 OpenReview 的 PDF 接口在 2026-12-19 返回 HTTP 403。归档的是会议论文集的 59 页正式版。

## 中文讲解与补充参考

- [完整中文讲解](notes.zh-CN.md)
- [AutoLibra: Agent Metric Induction from Open-Ended Human Feedback](references/AutoLibra_Agent_Metric_Induction_from_Open-Ended_Human_Feedback.pdf) — saved；https://arxiv.org/abs/2505.02820
  - 版本边界：保留 67 页的 arXiv v3 作者预印本，供版本对照。本课另在 readings/ 归档 59 页的 ICLR 2026 会议版，二者页码不可混用。
- [Large Language Models are not Fair Evaluators](references/Large_Language_Models_are_not_Fair_Evaluators.pdf) — saved；https://aclanthology.org/2024.acl-long.511/
  - 版本边界：ACL 2024 proceedings paper
- [WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models](references/WebVoyager_Building_an_End-to-End_Web_Agent_with_Large_Multimodal_Models.pdf) — saved；https://arxiv.org/abs/2401.13919
  - 版本边界：复用仓库归档正文，实验条件以对应章节为准
  - 复用已有归档：courses/11-768/7.ComputerUseAgents/references/WebVoyager_Building_an_End-to-End_Web_Agent_with_Large_Multimodal_Models.pdf；不记为本次新下载。
- [Autonomous Evaluation and Refinement of Digital Agents](references/Autonomous_Evaluation_and_Refinement_of_Digital_Agents.pdf) — saved；https://nlp.cs.berkeley.edu/pubs/Pan-Zhang-Tomlin-Zhou-Levine-Suhr_2024_Autonomous_paper.pdf
  - 版本边界：COLM 2024，作者页面存档版。表 1 的两行是 WebArena、Android，iOS 的策略实验见表 2。
- [AutoMetrics: Approximate Human Judgments with Automatically Generated Evaluators](references/AutoMetrics_Approximate_Human_Judgments_with_Automatically_Generated_Evaluators.pdf) — saved；https://proceedings.iclr.cc/paper_files/paper/2026/hash/ff73debb82d7581d10363e6ae64e6cba-Abstract-Conference.html
  - 版本边界：ICLR 2026 正式版。第 6 页表 2 与指定阅读 arXiv v1 的 EvalGen 两组行值一致，第 8–9 页 §5 为航空客服案例。
