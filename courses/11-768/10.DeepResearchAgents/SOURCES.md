# 10. Domains 3: Deep Research Agents

- Date: Thu, Sep 24
- Lecturer: Akari Asai
- [课程录像 · 10. Deep Research](https://www.youtube.com/watch?v=nKUBrXFQBUM&list=PLSN0qpDfUvTM&index=10) · Akari Asai。时长与发布信息见[教师播放列表索引](../../syllabus-snapshots/2026-12-19/cmu/recordings.json)。

## Slides

- [Lecture 10 slides](lecture-10-deep-research-agents.pdf)
  - Source: https://www.cmu-agents.com/slides/lecture-10-deep-research-agents.pdf

## Readings

- [OpenScholar](readings/001_OpenScholar.html)
  - Source: https://www.nature.com/articles/s41586-025-10072-4

- [BrowseComp](readings/BrowseComp_A_Simple_Yet_Challenging_Benchmark_for_Browsing_Agents.pdf)
  - Source: https://arxiv.org/abs/2504.12516

- [DeepResearch Bench](readings/DeepResearch_Bench_A_Comprehensive_Benchmark_for_Deep_Research_Agents.pdf)
  - Source: https://arxiv.org/abs/2506.11763

- [Tongyi DeepResearch](readings/Tongyi_DeepResearch_Technical_Report.pdf)
  - Source: https://arxiv.org/abs/2510.24701

- [DR Tulu](readings/DR_Tulu_Reinforcement_Learning_with_Evolving_Rubrics_for_Deep_Research.pdf)
  - Source: https://arxiv.org/abs/2511.19399

- [AgentIR](readings/AgentIR_Reasoning-Aware_Retrieval_for_Deep_Research_Agents.pdf)
  - Source: https://arxiv.org/abs/2603.04384

## References

- [Natural Questions example](references/001_Natural_Questions_example.html)
  - Source: https://ai.google.com/research/NaturalQuestions/databrowser

- [Wikipedia source document](references/002_Wikipedia_source_document.html)
  - Source: https://en.wikipedia.org/w/index.php?oldid=824425456

- [BrowseComp-Plus](references/BrowseComp-Plus_A_More_Fair_and_Transparent_Evaluation_Benchmark_of_Deep-Research_Agent.pdf)
  - Source: https://arxiv.org/abs/2508.06600

- [FinSearchComp](references/FinSearchComp_Towards_a_Realistic_Expert-Level_Evaluation_of_Financial_Search_and_Reasoning.pdf)
  - Source: https://arxiv.org/abs/2509.13160

- [MedBrowseComp](references/MedBrowseComp_Benchmarking_Medical_Deep_Research_and_Computer_Use.pdf)
  - Source: https://arxiv.org/abs/2505.14963

- [ScholarSearch](references/ScholarSearch_Benchmarking_Scholar_Searching_Ability_of_LLMs.pdf)
  - Source: https://arxiv.org/abs/2506.13784

- [AutoResearchBench](references/AutoResearchBench_Benchmarking_AI_Agents_on_Complex_Scientific_Literature_Discovery.pdf)
  - Source: https://arxiv.org/abs/2604.25256

- [A Critical Evaluation of Evaluations for Long-form Question Answering](references/A_Critical_Evaluation_of_Evaluations_for_Long-form_Question_Answering.pdf)
  - Source: https://aclanthology.org/2023.acl-long.181/

- [ResearchQA](references/ResearchQA_Evaluating_Scholarly_Question_Answering_at_Scale_Across_75_Fields_with_Survey-Mined_Questions_and_Rubrics.pdf)
  - Source: https://arxiv.org/abs/2509.00496

- [DeepResearch Bench II](references/DeepResearch_Bench_II_Diagnosing_Deep_Research_Agents_via_Rubrics_from_Expert_Reports.pdf)
  - Source: https://arxiv.org/abs/2601.08536

- [CMU Archives: Herbert Simon](references/011_CMU_Archives_Herbert_Simon.html)
  - Source: https://digitalcollections.library.cmu.edu/cmu-collection/herbert-simon

- [1978 Nobel Prize in Economic Sciences](references/012_1978_Nobel_Prize_in_Economic_Sciences.html)
  - Source: https://www.nobelprize.org/prizes/economic-sciences/1978/summary/

- [WebSailor-V2](references/WebSailor-V2_Bridging_the_Chasm_to_Proprietary_Agents_via_Synthetic_Data_and_Scalable_Reinforcement_Learning.pdf)
  - Source: https://arxiv.org/abs/2509.13305

- [WebDancer](references/WebDancer_Towards_Autonomous_Information_Seeking_Agency.pdf)
  - Source: https://arxiv.org/abs/2505.22648

- [Scaling Agents via Continual Pre-training](references/Scaling_Agents_via_Continual_Pre-training.pdf)
  - Source: https://arxiv.org/abs/2509.13310

- [Search-R1](references/Search-R1_Training_LLMs_to_Reason_and_Leverage_Search_Engines_with_Reinforcement_Learning.pdf)
  - Source: https://arxiv.org/abs/2503.09516

- [DeepSeekMath](references/DeepSeekMath_Pushing_the_Limits_of_Mathematical_Reasoning_in_Open_Language_Models.pdf)
  - Source: https://arxiv.org/abs/2402.03300

- [Dense Passage Retrieval](references/Dense_Passage_Retrieval_for_Open-Domain_Question_Answering.pdf)
  - Source: https://aclanthology.org/2020.emnlp-main.550/

## Design Notes

- [Deep Research Agent 通用设计](Deep_Research_Agent_General_Design.md)
  - 结合法国教育制度研究复盘、Lecture 10 综合笔记与一手来源，整理任务规格、证据状态、动态规划、核验及落地顺序；工程建议与论文结论分别标记。
- [通用设计的一手来源核查](Deep_Research_Agent_Design_Source_Checks.md)
  - 补充 OpenScholar、AgentIR 与 Anthropic 官方研究系统文章的机制、访问状态及适用边界。

<!-- BEGIN LOCAL LEARNING -->
## 中文学习讲解

- [完整课程讲解](Deep_Research_Lecture10_Integrated_Notes.md)
- [专题补充：Deep_Research_Agent_General_Design.md](Deep_Research_Agent_General_Design.md)
- [专题补充：Deep_Research_Agent_Design_Source_Checks.md](Deep_Research_Agent_Design_Source_Checks.md)
- [专题补充：Finance_Agent_Research_2026_Three_Papers.md](Finance_Agent_Research_2026_Three_Papers.md)
- [FutureX-Pro: Extending Future Prediction to High-Value Vertical Domains](references/FutureX-Pro_Extending_Future_Prediction_to_High-Value_Vertical_Domains.pdf) — [原始来源](https://arxiv.org/pdf/2601.12259v1)
- [MBABench: Evaluating LLM Agents on End-to-End Spreadsheet Tasks in Finance](references/MBABench_Evaluating_LLM_Agents_on_End-to-End_Spreadsheet_Tasks_in_Finance.pdf) — [原始来源](https://arxiv.org/pdf/2605.22664v5)
- [Can Language Models Learn to Forecast Stock Prices](references/Can_Language_Models_Learn_to_Forecast_Stock_Prices.pdf) — [原始来源](https://arxiv.org/pdf/2609.36914v1)
- [Futurex-Eval README](references/futurex-eval-README.md) — [原始来源](https://raw.githubusercontent.com/Futurex-ai/Futurex-Eval/2626f7a297cd87c73a45408e23af8d838f5b60e5/README.md)
- [Futurex-Eval numeric judge](references/futurex-llm_judge_level_34.py) — [原始来源](https://raw.githubusercontent.com/Futurex-ai/Futurex-Eval/2626f7a297cd87c73a45408e23af8d838f5b60e5/llm_judge_level_34.py)
- [Futurex-Eval task evaluator](references/futurex-eval.py) — [原始来源](https://raw.githubusercontent.com/Futurex-ai/Futurex-Eval/2626f7a297cd87c73a45408e23af8d838f5b60e5/eval.py)
<!-- END LOCAL LEARNING -->
