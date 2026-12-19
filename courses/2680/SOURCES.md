# CS2680 来源索引

- 课程：[CS2680 Modern AI Systems](https://cs2680.com/)（2026 Fall）
- 本地同步日期：2026-12-19
- `site/` 保存课程网站公开页面和站内文件；网页中的站内链接已改为本地路径。
- `readings/` 保存可获取的外部论文 PDF 和网页快照；视频保留原始链接。
- 原始网页内容、PDF 和作业代码均未翻译或修改；网页仅调整了站内链接。

## 当前材料状态

- 11/16 [KV 缓存与模型架构](16.EfficientLLMServing.KVCacheOptimizationAndModelArchitectures/notes.zh-CN.md)为论文讨论课，未提供教师讲义 PDF。[四组阅读](site/readings/nov-16.html)的 13 篇论文均已归档。中文讲解含原图、计算示例与[运行记录](16.EfficientLLMServing.KVCacheOptimizationAndModelArchitectures/examples/RUN.json)。
- 11/23 停课，自主推进期末项目。11/30 的[量化](15.EfficientLLMServing.PruningAndQuantization/notes.zh-CN.md)与 12/2 的 [Agent 服务系统](17.EfficientAgenticSystem.RoutingAndLoadBalancing/notes.zh-CN.md)已有教师讲义和中文讲解。量化课的 50 项阅读均有本地材料。Agent 服务系统 76 项阅读中，75 项有正文或资料页，LPC 已归档 NeurIPS 2025 论文集正式版，Ayo 会议版保留链接。
- 原先单列的调度与前缀缓存并入 12/2。旧阅读保存在[历史专题](14.EfficientAgenticSystems.SchedulingAndPrefixCaching/SOURCES.md)。
- 作业 3 的[官网规则](site/assignments/assignment3.html#rules)列明，排行榜的 26 题来自 HARD-51。全部 51 题的离线试题经验都不得带入评测。同一次评测可以跨题保留操作笔记，禁止复制项目代码。12/4 页首更新停用 starter 模型，保留 expert 和 standard。[第 8 课作业讲解](8.AdvancedAgentDesignI.CostAndPerformance/lecture-08_agent_cost_and_performance.md#ch17)说明容器、计费、排名与跨题记忆的边界。
- 12/7 项目海报与演示在 SEC 1.402 举行，时间为 10:00–13:00。
- 10/26、10/28 和 11/18 的学生分享或反馈 PDF 仍需密码。

## 课程网站

| 本地文件 | 原始链接 |
|---|---|
| [site/assignments/assignment1-ce5faa8c59.html](site/assignments/assignment1-ce5faa8c59.html) | https://cs2680.com/assignments/assignment1.html?from=to_release |
| [site/assignments/assignment1.html](site/assignments/assignment1.html) | https://cs2680.com/assignments/assignment1.html |
| [site/assignments/assignment2-ce5faa8c59.html](site/assignments/assignment2-ce5faa8c59.html) | https://cs2680.com/assignments/assignment2.html?from=to_release |
| [site/assignments/assignment2.html](site/assignments/assignment2.html) | https://cs2680.com/assignments/assignment2.html |
| [site/assignments/assignment2.tar.gz](site/assignments/assignment2.tar.gz) | https://cs2680.com/assignments/assignment2.tar.gz |
| [site/assignments/assignment3-ce5faa8c59.html](site/assignments/assignment3-ce5faa8c59.html) | https://cs2680.com/assignments/assignment3.html?from=to_release |
| [site/assignments/assignment3.html](site/assignments/assignment3.html) | https://cs2680.com/assignments/assignment3.html |
| [site/assignments/assignment3.tar.gz](site/assignments/assignment3.tar.gz) | https://cs2680.com/assignments/assignment3.tar.gz |
| [site/assignments/assignment4-ce5faa8c59.html](site/assignments/assignment4-ce5faa8c59.html) | https://cs2680.com/assignments/assignment4.html?from=to_release |
| [site/assignments/assignment4.html](site/assignments/assignment4.html) | https://cs2680.com/assignments/assignment4.html |
| [site/assignments/assignment4.tar.gz](site/assignments/assignment4.tar.gz) | https://cs2680.com/assignments/assignment4.tar.gz |
| [site/assignments/assignment5-ce5faa8c59.html](site/assignments/assignment5-ce5faa8c59.html) | https://cs2680.com/assignments/assignment5.html?from=to_release |
| [site/assignments/assignment5.html](site/assignments/assignment5.html) | https://cs2680.com/assignments/assignment5.html |
| [site/assignments/assignment5.tar.gz](site/assignments/assignment5.tar.gz) | https://cs2680.com/assignments/assignment5.tar.gz |
| [site/assignments/index.html](site/assignments/index.html) | https://cs2680.com/assignments/ |
| [site/computing/api.html](site/computing/api.html) | https://cs2680.com/computing/api.html |
| [site/computing/aws.html](site/computing/aws.html) | https://cs2680.com/computing/aws.html |
| [site/computing/claude-code.html](site/computing/claude-code.html) | https://cs2680.com/computing/claude-code.html |
| [site/computing/cloudlab.html](site/computing/cloudlab.html) | https://cs2680.com/computing/cloudlab.html |
| [site/computing/cluster.html](site/computing/cluster.html) | https://cs2680.com/computing/cluster.html |
| [site/computing/index.html](site/computing/index.html) | https://cs2680.com/computing/ |
| [site/css/main-712263a536.css](site/css/main-712263a536.css) | https://cs2680.com/css/main.css?v=2ef27d4fe964 |
| [site/css/main.css](site/css/main.css) | https://cs2680.com/css/main.css |
| [site/discussion.html](site/discussion.html) | https://cs2680.com/discussion.html |
| [site/favicon.svg](site/favicon.svg) | https://cs2680.com/favicon.svg |
| [site/header.html](site/header.html) | https://cs2680.com/header.html |
| [site/header.js](site/header.js) | https://cs2680.com/header.js |
| [site/index.html](site/index.html) | https://cs2680.com/ |
| [site/notes/agent-evaluation.html](site/notes/agent-evaluation.html) | https://cs2680.com/notes/agent-evaluation.html |
| [site/notes/cost-effective-agents.html](site/notes/cost-effective-agents.html) | https://cs2680.com/notes/cost-effective-agents.html |
| [site/notes/transformers.html](site/notes/transformers.html) | https://cs2680.com/notes/transformers.html |
| [site/policy.html](site/policy.html) | https://cs2680.com/policy.html |
| [site/project.html](site/project.html) | https://cs2680.com/project.html |
| [site/readings.html](site/readings.html) | https://cs2680.com/readings.html |
| [site/readings/dec-02.html](site/readings/dec-02.html) | https://cs2680.com/readings/dec-02.html |
| [site/readings/index.html](site/readings/index.html) | https://cs2680.com/readings/ |
| [site/readings/nov-04.html](site/readings/nov-04.html) | https://cs2680.com/readings/nov-04.html |
| [site/readings/nov-11.html](site/readings/nov-11.html) | https://cs2680.com/readings/nov-11.html |
| [site/readings/nov-16.html](site/readings/nov-16.html) | https://cs2680.com/readings/nov-16.html |
| [site/readings/nov-30.html](site/readings/nov-30.html) | https://cs2680.com/readings/nov-30.html |
| [site/readings/oct-07.html](site/readings/oct-07.html) | https://cs2680.com/readings/oct-07.html |
| [site/readings/oct-14.html](site/readings/oct-14.html) | https://cs2680.com/readings/oct-14.html |
| [site/readings/oct-19.html](site/readings/oct-19.html) | https://cs2680.com/readings/oct-19.html |
| [site/readings/oct-21.html](site/readings/oct-21.html) | https://cs2680.com/readings/oct-21.html |
| [site/readings/sep-09.html](site/readings/sep-09.html) | https://cs2680.com/readings/sep-09.html |
| [site/readings/sep-14.html](site/readings/sep-14.html) | https://cs2680.com/readings/sep-14.html |
| [site/readings/sep-16.html](site/readings/sep-16.html) | https://cs2680.com/readings/sep-16.html |
| [site/readings/sep-23.html](site/readings/sep-23.html) | https://cs2680.com/readings/sep-23.html |
| [site/readings/sep-28.html](site/readings/sep-28.html) | https://cs2680.com/readings/sep-28.html |
| [site/seas-logo.png](site/seas-logo.png) | https://cs2680.com/seas-logo.png |
| [site/slides/10_llm_serving_basics_2a.pdf](site/slides/10_llm_serving_basics_2a.pdf) | https://cs2680.com/slides/10_llm_serving_basics_2a.pdf |
| [site/slides/10_llm_serving_basics_2b.pdf](site/slides/10_llm_serving_basics_2b.pdf) | https://cs2680.com/slides/10_llm_serving_basics_2b.pdf |
| [site/slides/11_llm_serving_basics_3.pdf](site/slides/11_llm_serving_basics_3.pdf) | https://cs2680.com/slides/11_llm_serving_basics_3.pdf |
| [site/slides/12_llm_serving_spec_decoding.pdf](site/slides/12_llm_serving_spec_decoding.pdf) | https://cs2680.com/slides/12_llm_serving_spec_decoding.pdf |
| [site/slides/13_llm_serving_quantization.pdf](site/slides/13_llm_serving_quantization.pdf) | https://cs2680.com/slides/13_llm_serving_quantization.pdf |
| [site/slides/14_agent_serving.pdf](site/slides/14_agent_serving.pdf) | https://cs2680.com/slides/14_agent_serving.pdf |
| [site/slides/1_intro.pdf](site/slides/1_intro.pdf) | https://cs2680.com/slides/1_intro.pdf |
| [site/slides/2_agent_use_1.pdf](site/slides/2_agent_use_1.pdf) | https://cs2680.com/slides/2_agent_use_1.pdf |
| [site/slides/3_agent_use_2.pdf](site/slides/3_agent_use_2.pdf) | https://cs2680.com/slides/3_agent_use_2.pdf |
| [site/slides/4_agent_design_1.pdf](site/slides/4_agent_design_1.pdf) | https://cs2680.com/slides/4_agent_design_1.pdf |
| [site/slides/5_agent_design_2.pdf](site/slides/5_agent_design_2.pdf) | https://cs2680.com/slides/5_agent_design_2.pdf |
| [site/slides/6_agent_design_3.pdf](site/slides/6_agent_design_3.pdf) | https://cs2680.com/slides/6_agent_design_3.pdf |
| [site/slides/7_agent_design_4.pdf](site/slides/7_agent_design_4.pdf) | https://cs2680.com/slides/7_agent_design_4.pdf |
| [site/slides/8_agent_design_5.pdf](site/slides/8_agent_design_5.pdf) | https://cs2680.com/slides/8_agent_design_5.pdf |
| [site/slides/8_assignment3.pdf](site/slides/8_assignment3.pdf) | https://cs2680.com/slides/8_assignment3.pdf |
| [site/slides/9_llm_serving_basics_1.pdf](site/slides/9_llm_serving_basics_1.pdf) | https://cs2680.com/slides/9_llm_serving_basics_1.pdf |
| [site/slides/assignment3_feedback_protected.pdf](site/slides/assignment3_feedback_protected.pdf) | https://cs2680.com/slides/assignment3_feedback_protected.pdf |
| [site/slides/assignment3_sharing_protected.pdf](site/slides/assignment3_sharing_protected.pdf) | https://cs2680.com/slides/assignment3_sharing_protected.pdf |
| [site/slides/assignment4.pdf](site/slides/assignment4.pdf) | https://cs2680.com/slides/assignment4.pdf |
| [site/slides/assignment4_sharing_protected.pdf](site/slides/assignment4_sharing_protected.pdf) | https://cs2680.com/slides/assignment4_sharing_protected.pdf |
| [site/slides/assignment5.pdf](site/slides/assignment5.pdf) | https://cs2680.com/slides/assignment5.pdf |
| [site/slides/feedback_assignment.pdf](site/slides/feedback_assignment.pdf) | https://cs2680.com/slides/feedback_assignment.pdf |
| [site/sponsors/aws.png](site/sponsors/aws.png) | https://cs2680.com/sponsors/aws.png |
| [site/sponsors/chameleon.png](site/sponsors/chameleon.png) | https://cs2680.com/sponsors/chameleon.png |
| [site/sponsors/cloudlab.png](site/sponsors/cloudlab.png) | https://cs2680.com/sponsors/cloudlab.png |
| [site/sponsors/harvard-fas.svg](site/sponsors/harvard-fas.svg) | https://cs2680.com/sponsors/harvard-fas.svg |
| [site/sponsors/harvard-seas.svg](site/sponsors/harvard-seas.svg) | https://cs2680.com/sponsors/harvard-seas.svg |
| [site/sponsors/madsys.png](site/sponsors/madsys.png) | https://cs2680.com/sponsors/madsys.png |
| [site/sponsors/nvidia.svg](site/sponsors/nvidia.svg) | https://cs2680.com/sponsors/nvidia.svg |
| [site/staff/AdvaithRavishankar.jpg](site/staff/AdvaithRavishankar.jpg) | https://cs2680.com/staff/AdvaithRavishankar.jpg |
| [site/staff/charles.jpg](site/staff/charles.jpg) | https://cs2680.com/staff/charles.jpg |
| [site/staff/juncheng-yang.jpg](site/staff/juncheng-yang.jpg) | https://cs2680.com/staff/juncheng-yang.jpg |
| [site/staff/yiyu-liu.jpg](site/staff/yiyu-liu.jpg) | https://cs2680.com/staff/yiyu-liu.jpg |
| [site/staff/yunjia-zheng.jpg](site/staff/yunjia-zheng.jpg) | https://cs2680.com/staff/yunjia-zheng.jpg |
| [site/to_release.html](site/to_release.html) | https://cs2680.com/to_release.html |
| [site/vendor/bootstrap.bundle.min.js](site/vendor/bootstrap.bundle.min.js) | https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js |
| [site/vendor/bootstrap.min.css](site/vendor/bootstrap.min.css) | https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css |

## 外部阅读资料

| 阅读材料 | 本地文件 | 原始链接 |
|---|---|---|
| How I use LLMs | 仅链接 | https://www.youtube.com/watch?v=EWvNQjAaOHw |
| Best practices for Claude Code | [readings/web/Best_practices_for_Claude_Code.html](readings/web/Best_practices_for_Claude_Code.html) | https://code.claude.com/docs/en/best-practices |
| Agentic Engineering Patterns | [readings/web/Agentic_Engineering_Patterns.html](readings/web/Agentic_Engineering_Patterns.html) | https://simonwillison.net/guides/agentic-engineering-patterns/ |
| Claude Code agent teams | [readings/web/Orchestrate_teams_of_Claude_Code_sessions.html](readings/web/Orchestrate_teams_of_Claude_Code_sessions.html) | https://code.claude.com/docs/en/agent-teams |
| Software is changing (again) | 仅链接 | https://www.youtube.com/watch?v=LCEmiRjPEtQ |
| Research acceleration: The view inside OpenAI | [readings/web/Research_acceleration_The_view_inside_OpenAI.html](readings/web/Research_acceleration_The_view_inside_OpenAI.html) | https://openai.com/index/research-acceleration-view-inside-openai/ |
| ReAct | [readings/papers/ReAct_Synergizing_Reasoning_and_Acting_in_Language_Models.pdf](readings/papers/ReAct_Synergizing_Reasoning_and_Acting_in_Language_Models.pdf) | https://arxiv.org/abs/2210.03629 |
| A practical guide to building agents, practical guide to building agents | [readings/papers/A_practical_guide_to_building_agents.pdf](readings/papers/A_practical_guide_to_building_agents.pdf) | https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents |
| LLM Powered Autonomous Agents, LLM powered autonomous agents | [readings/web/LLM_Powered_Autonomous_Agents.html](readings/web/LLM_Powered_Autonomous_Agents.html) | https://lilianweng.github.io/posts/2023-06-23-agent |
| multi-agent research system | [readings/web/How_we_built_our_multi-agent_research_system.html](readings/web/How_we_built_our_multi-agent_research_system.html) | https://www.anthropic.com/engineering/multi-agent-research-system |
| scaling agent systems | [readings/papers/Towards_a_Science_of_Scaling_Agent_Systems.pdf](readings/papers/Towards_a_Science_of_Scaling_Agent_Systems.pdf) | https://arxiv.org/pdf/2512.08296 |
| don’t build multi-agents | [readings/web/Don_t_Build_Multi-Agents.html](readings/web/Don_t_Build_Multi-Agents.html) | https://cognition.com/blog/dont-build-multi-agents |
| where agents fail | [readings/papers/Where_LLM_Agents_Fail_and_How_They_can_Learn_From_Failures.pdf](readings/papers/Where_LLM_Agents_Fail_and_How_They_can_Learn_From_Failures.pdf) | https://arxiv.org/abs/2509.25370 |
| MemGPT | [readings/papers/MemGPT_Towards_LLMs_as_Operating_Systems.pdf](readings/papers/MemGPT_Towards_LLMs_as_Operating_Systems.pdf) | https://arxiv.org/abs/2310.08560 |
| OWASP agentic top 10 | [readings/papers/OWASP_Top_10_For_Agentic_Applications_2026.pdf](readings/papers/OWASP_Top_10_For_Agentic_Applications_2026.pdf) | https://genai.owasp.org/download/52117/?tmstv=1765059207 |
| Transformer | [readings/papers/Attention_Is_All_You_Need.pdf](readings/papers/Attention_Is_All_You_Need.pdf) | https://arxiv.org/abs/1706.03762 |
| Llama 3 | [readings/papers/The_Llama_3_Herd_of_Models.pdf](readings/papers/The_Llama_3_Herd_of_Models.pdf) | https://arxiv.org/abs/2407.21783 |
| Mixtral | [readings/papers/Mixtral_of_Experts.pdf](readings/papers/Mixtral_of_Experts.pdf) | https://arxiv.org/abs/2401.04088 |
| CUDA programming guide, CUDA graphs | [readings/papers/CUDA_C++_Programming_Guide.pdf](readings/papers/CUDA_C++_Programming_Guide.pdf) | https://docs.nvidia.com/cuda/cuda-c-programming-guide/ |
| Orca | [readings/web/Orca_A_Distributed_Serving_System_for_Transformer-Based_Generative_Models.html](readings/web/Orca_A_Distributed_Serving_System_for_Transformer-Based_Generative_Models.html) | https://www.usenix.org/conference/osdi22/presentation/yu |
| vLLM, vLLM / PagedAttention | [readings/papers/Efficient_Memory_Management_for_Large_Language_Model_Serving_with_PagedAttention.pdf](readings/papers/Efficient_Memory_Management_for_Large_Language_Model_Serving_with_PagedAttention.pdf) | https://arxiv.org/abs/2309.06180 |
| speculative decoding | [readings/papers/Fast_Inference_from_Transformers_via_Speculative_Decoding.pdf](readings/papers/Fast_Inference_from_Transformers_via_Speculative_Decoding.pdf) | https://arxiv.org/abs/2211.17192 |
| EAGLE | [readings/papers/EAGLE_Speculative_Sampling_Requires_Rethinking_Feature_Uncertainty.pdf](readings/papers/EAGLE_Speculative_Sampling_Requires_Rethinking_Feature_Uncertainty.pdf) | https://arxiv.org/abs/2401.15077 |
| Medusa | [readings/papers/Medusa_Simple_LLM_Inference_Acceleration_Framework_with_Multiple_Decoding_Heads.pdf](readings/papers/Medusa_Simple_LLM_Inference_Acceleration_Framework_with_Multiple_Decoding_Heads.pdf) | https://arxiv.org/abs/2401.10774 |
| DSpark | [readings/papers/DSpark_Confidence-Scheduled_Speculative_Decoding_with_Semi-Autoregressive_Generation.pdf](readings/papers/DSpark_Confidence-Scheduled_Speculative_Decoding_with_Semi-Autoregressive_Generation.pdf) | https://arxiv.org/abs/2607.05147 |
| MQA | [readings/papers/Fast_Transformer_Decoding_One_Write-Head_is_All_You_Need.pdf](readings/papers/Fast_Transformer_Decoding_One_Write-Head_is_All_You_Need.pdf) | https://arxiv.org/abs/1911.02150 |
| GQA | [readings/papers/GQA_Training_Generalized_Multi-Query_Transformer_Models_from_Multi-Head_Checkpoints.pdf](readings/papers/GQA_Training_Generalized_Multi-Query_Transformer_Models_from_Multi-Head_Checkpoints.pdf) | https://arxiv.org/abs/2305.13245 |
| MLA | [readings/papers/DeepSeek-V2_A_Strong_Economical_and_Efficient_Mixture-of-Experts_Language_Model.pdf](readings/papers/DeepSeek-V2_A_Strong_Economical_and_Efficient_Mixture-of-Experts_Language_Model.pdf) | https://arxiv.org/abs/2405.04434 |
| NSA | [readings/papers/Native_Sparse_Attention_Hardware-Aligned_and_Natively_Trainable_Sparse_Attention.pdf](readings/papers/Native_Sparse_Attention_Hardware-Aligned_and_Natively_Trainable_Sparse_Attention.pdf) | https://arxiv.org/abs/2502.11089 |
| Mamba | [readings/papers/Mamba_Linear-Time_Sequence_Modeling_with_Selective_State_Spaces.pdf](readings/papers/Mamba_Linear-Time_Sequence_Modeling_with_Selective_State_Spaces.pdf) | https://arxiv.org/abs/2312.00752 |
| FP8 formats | [readings/papers/FP8_Formats_for_Deep_Learning.pdf](readings/papers/FP8_Formats_for_Deep_Learning.pdf) | https://arxiv.org/abs/2209.05433 |
| INT vs FP | [readings/papers/INT_v.s._FP_A_Comprehensive_Study_of_Fine-Grained_Low-bit_Quantization_Formats.pdf](readings/papers/INT_v.s._FP_A_Comprehensive_Study_of_Fine-Grained_Low-bit_Quantization_Formats.pdf) | https://arxiv.org/abs/2510.25602 |
| LLM.int8() | [readings/papers/LLM.int8_8-bit_Matrix_Multiplication_for_Transformers_at_Scale.pdf](readings/papers/LLM.int8_8-bit_Matrix_Multiplication_for_Transformers_at_Scale.pdf) | https://arxiv.org/abs/2208.07339 |
| GPTQ | [readings/papers/GPTQ_Accurate_Post-Training_Quantization_for_Generative_Pre-trained_Transformers.pdf](readings/papers/GPTQ_Accurate_Post-Training_Quantization_for_Generative_Pre-trained_Transformers.pdf) | https://arxiv.org/abs/2210.17323 |
| AWQ | [readings/papers/AWQ_Activation-aware_Weight_Quantization_for_LLM_Compression_and_Acceleration.pdf](readings/papers/AWQ_Activation-aware_Weight_Quantization_for_LLM_Compression_and_Acceleration.pdf) | https://arxiv.org/abs/2306.00978 |
| KIVI | [readings/papers/KIVI_A_Tuning-Free_Asymmetric_2bit_Quantization_for_KV_Cache.pdf](readings/papers/KIVI_A_Tuning-Free_Asymmetric_2bit_Quantization_for_KV_Cache.pdf) | https://arxiv.org/abs/2402.02750 |
| Preble | [readings/papers/Preble_Efficient_Distributed_Prompt_Scheduling_for_LLM_Serving.pdf](readings/papers/Preble_Efficient_Distributed_Prompt_Scheduling_for_LLM_Serving.pdf) | https://arxiv.org/abs/2407.00023 |
| LMetric | [readings/web/Simple_Is_Better_Multiplication_May_Be_All_You_Need_for_LLM_Request_Scheduling.html](readings/web/Simple_Is_Better_Multiplication_May_Be_All_You_Need_for_LLM_Request_Scheduling.html) | https://www.usenix.org/conference/osdi26/presentation/zhang-dingyan |
| SMetric | [readings/papers/SMetric_Rethink_LLM_Scheduling_for_Serving_Agents_with_Balanced_Session-centric_Scheduling.pdf](readings/papers/SMetric_Rethink_LLM_Scheduling_for_Serving_Agents_with_Balanced_Session-centric_Scheduling.pdf) | https://arxiv.org/abs/2607.08565 |
| FreeInference Agentic Dataset | [readings/web/FreeInference_Agentic_Dataset.html](readings/web/FreeInference_Agentic_Dataset.html) | https://trace.agentic-system.org/ |
| Parrot | [readings/web/Parrot_Efficient_Serving_of_LLM-based_Applications_with_Semantic_Variable.html](readings/web/Parrot_Efficient_Serving_of_LLM-based_Applications_with_Semantic_Variable.html) | https://www.usenix.org/conference/osdi24/presentation/lin-chaofan |
| Agentix | [readings/web/Agentix_An_Efficient_Serving_Engine_for_LLM_Agents_as_General_Programs.html](readings/web/Agentix_An_Efficient_Serving_Engine_for_LLM_Agents_as_General_Programs.html) | https://www.usenix.org/conference/nsdi26/presentation/luo |
| When Fancy Eviction Fails | [readings/papers/When_Fancy_Eviction_Fails_Rethinking_Cache_Replacement_For_LLM_Prefix_Reuse.pdf](readings/papers/When_Fancy_Eviction_Fails_Rethinking_Cache_Replacement_For_LLM_Prefix_Reuse.pdf) | https://arxiv.org/abs/2609.28870 |
| Equipping agents for the real world with Agent Skills | [readings/web/Equipping_agents_for_the_real_world_with_Agent_Skills.html](readings/web/Equipping_agents_for_the_real_world_with_Agent_Skills.html) | https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills |
| Code execution with MCP | [readings/web/Code_execution_with_MCP_building_more_efficient_AI_agents.html](readings/web/Code_execution_with_MCP_building_more_efficient_AI_agents.html) | https://www.anthropic.com/engineering/code-execution-with-mcp |
| demystifying skills and MCPs | [readings/web/How_skills_and_MCPs_actually_work.html](readings/web/How_skills_and_MCPs_actually_work.html) | https://blog.lawrencejones.dev/demystifying-skills-and-mcps |
| Claude Code hooks reference | [readings/web/Hooks_reference.html](readings/web/Hooks_reference.html) | https://code.claude.com/docs/en/hooks |
| The Harness Is the Thing | [readings/web/The_Harness_Is_the_Thing.html](readings/web/The_Harness_Is_the_Thing.html) | https://scott-fryxell.github.io/blog/the-harness-is-the-thing |
| Guardrails Beat Guidance | [readings/papers/Guardrails_Beat_Guidance_A_Large-Scale_Study_of_Rules_Skills_and_Persistent_Configuration_for_Coding_Agents.pdf](readings/papers/Guardrails_Beat_Guidance_A_Large-Scale_Study_of_Rules_Skills_and_Persistent_Configuration_for_Coding_Agents.pdf) | https://arxiv.org/abs/2604.11088 |
| The Scaffolding Matters More Than the Interface | [readings/papers/The_Scaffolding_Matters_More_Than_the_Interface.pdf](readings/papers/The_Scaffolding_Matters_More_Than_the_Interface.pdf) | https://arxiv.org/abs/2608.08654 |
| Software 2.0 | 仅链接 | https://karpathy.medium.com/software-2-0-a64152b37c35 |
| Software 3.0 — the era of intelligent software development | 仅链接 | https://medium.com/@itamar_f/software-3-0-the-era-of-intelligent-software-development-acd3cafe6cd7 |
| Claude Code subagents | [readings/web/Create_custom_subagents.html](readings/web/Create_custom_subagents.html) | https://code.claude.com/docs/en/sub-agents |
| Claude Code dynamic workflows | [readings/web/Orchestrate_subagents_at_scale_with_dynamic_workflows.html](readings/web/Orchestrate_subagents_at_scale_with_dynamic_workflows.html) | https://code.claude.com/docs/en/workflows |
| Building a C compiler with a team of parallel Claudes | [readings/web/Building_a_C_compiler_with_a_team_of_parallel_Claudes.html](readings/web/Building_a_C_compiler_with_a_team_of_parallel_Claudes.html) | https://www.anthropic.com/engineering/building-c-compiler |
| The Shift to Agentic AI | [readings/papers/The_Shift_to_Agentic_AI_Evidence_from_Codex.pdf](readings/papers/The_Shift_to_Agentic_AI_Evidence_from_Codex.pdf) | https://arxiv.org/abs/2606.26959 |
| building effective agents | [readings/web/Building_Effective_AI_Agents.html](readings/web/Building_Effective_AI_Agents.html) | https://www.anthropic.com/engineering/building-effective-agents |
| What Is an Agent Harness? Harness Engineering Explained | [readings/web/What_Is_an_Agent_Harness_Harness_Engineering_Explained.html](readings/web/What_Is_an_Agent_Harness_Harness_Engineering_Explained.html) | https://tej.as/blog/what-is-an-agent-harness |
| Agent Patterns | [readings/web/Agent_Patterns_for_AI_Agent_Development_-_AgentPatterns.ai.html](readings/web/Agent_Patterns_for_AI_Agent_Development_-_AgentPatterns.ai.html) | https://agentpatterns.ai/ |
| context engineering | [readings/web/Effective_context_engineering_for_AI_agents.html](readings/web/Effective_context_engineering_for_AI_agents.html) | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| Sourcegraph context engineering | [readings/web/Context_Engineering_A_Practical_Guide_for_AI_Agents_2026.html](readings/web/Context_Engineering_A_Practical_Guide_for_AI_Agents_2026.html) | https://sourcegraph.com/blog/context-engineering |
| context pruning | [readings/papers/Less_Context_Better_Agents_Efficient_Context_Engineering_for_Long-Horizon_Tool-Using_LLM_Agents.pdf](readings/papers/Less_Context_Better_Agents_Efficient_Context_Engineering_for_Long-Horizon_Tool-Using_LLM_Agents.pdf) | https://arxiv.org/abs/2606.10209 |
| lost in the middle | [readings/papers/Lost_in_the_Middle_How_Language_Models_Use_Long_Contexts.pdf](readings/papers/Lost_in_the_Middle_How_Language_Models_Use_Long_Contexts.pdf) | https://arxiv.org/abs/2307.03172 |
| context rot | [readings/papers/Diagnosing_and_Mitigating_Context_Rot_in_Long-horizon_Search.pdf](readings/papers/Diagnosing_and_Mitigating_Context_Rot_in_Long-horizon_Search.pdf) | https://arxiv.org/abs/2606.29718 |
| writing effective tools | [readings/web/Writing_effective_tools_for_AI_agents_using_AI_agents.html](readings/web/Writing_effective_tools_for_AI_agents_using_AI_agents.html) | https://www.anthropic.com/engineering/writing-tools-for-agents |
| superhuman bash | [readings/web/How_Foundational_Models_Became_Superhuman_in_Bash.html](readings/web/How_Foundational_Models_Became_Superhuman_in_Bash.html) | https://www.philschmid.de/superhuman-bash |
| Toolformer | [readings/papers/Toolformer_Language_Models_Can_Teach_Themselves_to_Use_Tools.pdf](readings/papers/Toolformer_Language_Models_Can_Teach_Themselves_to_Use_Tools.pdf) | https://arxiv.org/abs/2302.04761 |
| AutoGen | [readings/papers/AutoGen_Enabling_Next-Gen_LLM_Applications_via_Multi-Agent_Conversation.pdf](readings/papers/AutoGen_Enabling_Next-Gen_LLM_Applications_via_Multi-Agent_Conversation.pdf) | https://arxiv.org/abs/2308.08155 |
| MetaGPT | [readings/papers/MetaGPT_Meta_Programming_for_a_Multi-Agent_Collaborative_Framework.pdf](readings/papers/MetaGPT_Meta_Programming_for_a_Multi-Agent_Collaborative_Framework.pdf) | https://arxiv.org/abs/2308.00352 |
| RAG | [readings/papers/Retrieval-Augmented_Generation_for_Knowledge-Intensive_NLP_Tasks.pdf](readings/papers/Retrieval-Augmented_Generation_for_Knowledge-Intensive_NLP_Tasks.pdf) | https://arxiv.org/abs/2005.11401 |
| why multi-agent systems fail | [readings/papers/Why_Do_Multi-Agent_LLM_Systems_Fail.pdf](readings/papers/Why_Do_Multi-Agent_LLM_Systems_Fail.pdf) | https://arxiv.org/abs/2503.13657 |
| agent failure taxonomy | [readings/papers/Reasoning_Failures_in_Large_Language_Model_Agents.pdf](readings/papers/Reasoning_Failures_in_Large_Language_Model_Agents.pdf) | https://arxiv.org/abs/2607.05775 |
| overthinking | [readings/papers/The_Danger_of_Overthinking_Examining_the_Reasoning-Action_Dilemma_in_Agentic_Tasks.pdf](readings/papers/The_Danger_of_Overthinking_Examining_the_Reasoning-Action_Dilemma_in_Agentic_Tasks.pdf) | https://arxiv.org/abs/2502.08235 |
| agents that matter | [readings/papers/AI_Agents_That_Matter.pdf](readings/papers/AI_Agents_That_Matter.pdf) | https://arxiv.org/abs/2407.01502 |
| agent reliability | [readings/papers/Towards_a_Science_of_AI_Agent_Reliability.pdf](readings/papers/Towards_a_Science_of_AI_Agent_Reliability.pdf) | https://arxiv.org/abs/2602.16666 |
| agentic benchmark checklist | [readings/papers/Establishing_Best_Practices_for_Building_Rigorous_Agentic_Benchmarks.pdf](readings/papers/Establishing_Best_Practices_for_Building_Rigorous_Agentic_Benchmarks.pdf) | https://arxiv.org/abs/2507.02825 |
| evaluation cheating examples | [readings/web/2._Examples_of_cheating_in_CAISI_s_agent_evaluations.html](readings/web/2._Examples_of_cheating_in_CAISI_s_agent_evaluations.html) | https://www.nist.gov/caisi/cheating-ai-agent-evaluations/2-examples-cheating-caisis-agent-evaluations |
| SWE-bench | [readings/papers/SWE-bench_Can_Language_Models_Resolve_Real-World_GitHub_Issues.pdf](readings/papers/SWE-bench_Can_Language_Models_Resolve_Real-World_GitHub_Issues.pdf) | https://arxiv.org/abs/2310.06770 |
| SWE-bench Verified audit | [readings/web/Why_SWE-bench_Verified_no_longer_measures_frontier_coding_capabilities.html](readings/web/Why_SWE-bench_Verified_no_longer_measures_frontier_coding_capabilities.html) | https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified |
| AgentBench | [readings/papers/AgentBench_Evaluating_LLMs_as_Agents.pdf](readings/papers/AgentBench_Evaluating_LLMs_as_Agents.pdf) | https://arxiv.org/abs/2308.03688 |
| METR time horizons | [readings/papers/Measuring_AI_Ability_to_Complete_Long_Software_Tasks.pdf](readings/papers/Measuring_AI_Ability_to_Complete_Long_Software_Tasks.pdf) | https://arxiv.org/abs/2503.14499 |
| τ-bench | [readings/papers/tau-bench_A_Benchmark_for_Tool-Agent-User_Interaction_in_Real-World_Domains.pdf](readings/papers/tau-bench_A_Benchmark_for_Tool-Agent-User_Interaction_in_Real-World_Domains.pdf) | https://arxiv.org/abs/2406.12045 |
| Headlong | [readings/web/Headlong_a_microharness_for_persistent_agents.html](readings/web/Headlong_a_microharness_for_persistent_agents.html) | https://www.laude.org/updates/headlong-a-microharness-for-persistent-agents |
| Dapper | [readings/web/Dapper_a_Large-Scale_Distributed_Systems_Tracing_Infrastructure.html](readings/web/Dapper_a_Large-Scale_Distributed_Systems_Tracing_Infrastructure.html) | https://research.google/pubs/dapper-a-large-scale-distributed-systems-tracing-infrastructure/ |
| AgentOps | [readings/papers/AgentOps_Enabling_Observability_of_LLM_Agents.pdf](readings/papers/AgentOps_Enabling_Observability_of_LLM_Agents.pdf) | https://arxiv.org/abs/2411.05285 |
| Firecracker | [readings/web/Firecracker_Lightweight_Virtualization_for_Serverless_Applications.html](readings/web/Firecracker_Lightweight_Virtualization_for_Serverless_Applications.html) | https://www.usenix.org/conference/nsdi20/presentation/agache |
| ActPlane | [readings/papers/ActPlane_Programmable_OS-Level_Policy_Enforcement_for_Agent_Harnesses.pdf](readings/papers/ActPlane_Programmable_OS-Level_Policy_Enforcement_for_Agent_Harnesses.pdf) | https://arxiv.org/abs/2606.25189 |
| cost and performance on Claude Platform | [readings/web/Reducing_cost_and_improving_performance_with_Claude_Platform.html](readings/web/Reducing_cost_and_improving_performance_with_Claude_Platform.html) | https://claude.com/blog/reducing-cost-and-improving-performance-with-claude-platform |
| RouteLLM | [readings/papers/RouteLLM_Learning_to_Route_LLMs_with_Preference_Data.pdf](readings/papers/RouteLLM_Learning_to_Route_LLMs_with_Preference_Data.pdf) | https://arxiv.org/abs/2406.18665 |
| tool-use inefficiency | [readings/papers/Beyond_Accuracy_Unveiling_Inefficiency_Patterns_in_Tool-Integrated_Reasoning.pdf](readings/papers/Beyond_Accuracy_Unveiling_Inefficiency_Patterns_in_Tool-Integrated_Reasoning.pdf) | https://arxiv.org/abs/2604.05404 |
| software factory at Uber scale | [Uber 原文快照](readings/web/Running_a_Software_Factory_Efficiently_at_Uber_Scale.html) | https://www.uber.com/us/en/blog/efficient-software-factory |
| indirect prompt injection | [readings/papers/Not_what_you_ve_signed_up_for_Compromising_Real-World_LLM-Integrated_Applications_with_Indirect_Prompt_Injection.pdf](readings/papers/Not_what_you_ve_signed_up_for_Compromising_Real-World_LLM-Integrated_Applications_with_Indirect_Prompt_Injection.pdf) | https://arxiv.org/abs/2302.12173 |
| AgentPoison | [readings/papers/AgentPoison_Red-teaming_LLM_Agents_via_Poisoning_Memory_or_Knowledge_Bases.pdf](readings/papers/AgentPoison_Red-teaming_LLM_Agents_via_Poisoning_Memory_or_Knowledge_Bases.pdf) | https://arxiv.org/abs/2407.12784 |
| multi-agent code execution | [readings/papers/Multi-Agent_Systems_Execute_Arbitrary_Malicious_Code.pdf](readings/papers/Multi-Agent_Systems_Execute_Arbitrary_Malicious_Code.pdf) | https://arxiv.org/abs/2503.12188 |
| adaptive attacks | [readings/papers/The_Attacker_Moves_Second_Stronger_Adaptive_Attacks_Bypass_Defenses_Against_LLM_Jailbreaks_and_Prompt_Injections.pdf](readings/papers/The_Attacker_Moves_Second_Stronger_Adaptive_Attacks_Bypass_Defenses_Against_LLM_Jailbreaks_and_Prompt_Injections.pdf) | https://arxiv.org/abs/2510.09023 |
| instruction hierarchy | [readings/papers/The_Instruction_Hierarchy_Training_LLMs_to_Prioritize_Privileged_Instructions.pdf](readings/papers/The_Instruction_Hierarchy_Training_LLMs_to_Prioritize_Privileged_Instructions.pdf) | https://arxiv.org/abs/2404.13208 |
| CaMeL | [readings/papers/Defeating_Prompt_Injections_by_Design.pdf](readings/papers/Defeating_Prompt_Injections_by_Design.pdf) | https://arxiv.org/abs/2503.18813 |
| securing agents against prompt injection | [readings/papers/Design_Patterns_for_Securing_LLM_Agents_against_Prompt_Injections.pdf](readings/papers/Design_Patterns_for_Securing_LLM_Agents_against_Prompt_Injections.pdf) | https://arxiv.org/abs/2506.08837 |
| AI control | [readings/papers/AI_Control_Improving_Safety_Despite_Intentional_Subversion.pdf](readings/papers/AI_Control_Improving_Safety_Despite_Intentional_Subversion.pdf) | https://arxiv.org/abs/2312.06942 |
| AgentDojo | [readings/papers/AgentDojo_A_Dynamic_Environment_to_Evaluate_Prompt_Injection_Attacks_and_Defenses_for_LLM_Agents.pdf](readings/papers/AgentDojo_A_Dynamic_Environment_to_Evaluate_Prompt_Injection_Attacks_and_Defenses_for_LLM_Agents.pdf) | https://arxiv.org/abs/2406.13352 |
| Reflexion | [readings/papers/Reflexion_Language_Agents_with_Verbal_Reinforcement_Learning.pdf](readings/papers/Reflexion_Language_Agents_with_Verbal_Reinforcement_Learning.pdf) | https://arxiv.org/abs/2303.11366 |
| Self-Refine | [readings/papers/Self-Refine_Iterative_Refinement_with_Self-Feedback.pdf](readings/papers/Self-Refine_Iterative_Refinement_with_Self-Feedback.pdf) | https://arxiv.org/abs/2303.17651 |
| ADAS | [readings/papers/Automated_Design_of_Agentic_Systems.pdf](readings/papers/Automated_Design_of_Agentic_Systems.pdf) | https://arxiv.org/abs/2408.08435 |
| Darwin Gödel Machine | [readings/papers/Darwin_Gödel_Machine_Open-Ended_Evolution_of_Self-Improving_Agents.pdf](readings/papers/Darwin_Gödel_Machine_Open-Ended_Evolution_of_Self-Improving_Agents.pdf) | https://arxiv.org/abs/2505.22954 |
| ACE | [readings/papers/Agentic_Context_Engineering_Evolving_Contexts_for_Self-Improving_Language_Models.pdf](readings/papers/Agentic_Context_Engineering_Evolving_Contexts_for_Self-Improving_Language_Models.pdf) | https://arxiv.org/abs/2510.04618 |
| Meta-Harness | [readings/papers/Meta-Harness_End-to-End_Optimization_of_Model_Harnesses.pdf](readings/papers/Meta-Harness_End-to-End_Optimization_of_Model_Harnesses.pdf) | https://arxiv.org/abs/2603.28052 |
| agentic harness engineering | [readings/papers/Agentic_Harness_Engineering_Observability-Driven_Automatic_Evolution_of_Coding-Agent_Harnesses.pdf](readings/papers/Agentic_Harness_Engineering_Observability-Driven_Automatic_Evolution_of_Coding-Agent_Harnesses.pdf) | https://arxiv.org/abs/2604.25850 |
| Live-SWE-agent | [readings/papers/Live-SWE-agent_Can_Software_Engineering_Agents_Self-Evolve_on_the_Fly.pdf](readings/papers/Live-SWE-agent_Can_Software_Engineering_Agents_Self-Evolve_on_the_Fly.pdf) | https://arxiv.org/abs/2511.13646 |
| BPE | [readings/papers/Neural_Machine_Translation_of_Rare_Words_with_Subword_Units.pdf](readings/papers/Neural_Machine_Translation_of_Rare_Words_with_Subword_Units.pdf) | https://arxiv.org/abs/1508.07909 |
| Illustrated Transformer | [readings/web/The_Illustrated_Transformer.html](readings/web/The_Illustrated_Transformer.html) | https://jalammar.github.io/illustrated-transformer/ |
| Annotated Transformer | [readings/web/The_Annotated_Transformer.html](readings/web/The_Annotated_Transformer.html) | https://nlp.seas.harvard.edu/annotated-transformer/ |
| RMSNorm | [readings/papers/Root_Mean_Square_Layer_Normalization.pdf](readings/papers/Root_Mean_Square_Layer_Normalization.pdf) | https://arxiv.org/abs/1910.07467 |
| SwiGLU | [readings/papers/GLU_Variants_Improve_Transformer.pdf](readings/papers/GLU_Variants_Improve_Transformer.pdf) | https://arxiv.org/abs/2002.05202 |
| inference arithmetic | [readings/web/Transformer_Inference_Arithmetic.html](readings/web/Transformer_Inference_Arithmetic.html) | https://kipp.ly/transformer-inference-arithmetic/ |
| Switch Transformer | [readings/papers/Switch_Transformers_Scaling_to_Trillion_Parameter_Models_with_Simple_and_Efficient_Sparsity.pdf](readings/papers/Switch_Transformers_Scaling_to_Trillion_Parameter_Models_with_Simple_and_Efficient_Sparsity.pdf) | https://arxiv.org/abs/2101.03961 |
| DeepSeekMoE | [readings/papers/DeepSeekMoE_Towards_Ultimate_Expert_Specialization_in_Mixture-of-Experts_Language_Models.pdf](readings/papers/DeepSeekMoE_Towards_Ultimate_Expert_Specialization_in_Mixture-of-Experts_Language_Models.pdf) | https://arxiv.org/abs/2401.06066 |
| DeepSeek-V3, DeepSeek-V3 MTP, DeepSeek-V3 FP8 training | [readings/papers/DeepSeek-V3_Technical_Report.pdf](readings/papers/DeepSeek-V3_Technical_Report.pdf) | https://arxiv.org/abs/2412.19437 |
| recurrent depth | [readings/papers/Scaling_up_Test-Time_Compute_with_Latent_Reasoning_A_Recurrent_Depth_Approach.pdf](readings/papers/Scaling_up_Test-Time_Compute_with_Latent_Reasoning_A_Recurrent_Depth_Approach.pdf) | https://arxiv.org/abs/2502.05171 |
| LLaDA | [readings/papers/Large_Language_Diffusion_Models.pdf](readings/papers/Large_Language_Diffusion_Models.pdf) | https://arxiv.org/abs/2502.09992 |
| Dream 7B | [readings/papers/Dream_7B_Diffusion_Large_Language_Models.pdf](readings/papers/Dream_7B_Diffusion_Large_Language_Models.pdf) | https://arxiv.org/abs/2508.15487 |
| roofline | [2008 年技术报告](11.EfficientLLMServingBasicsII.IntroToGPUs/references/Roofline_An_Insightful_Visual_Performance_Model_for_Floating-Point_Programs_and_Multicore_Architectures.pdf)，2009 年期刊版仅链接 | https://doi.org/10.1145/1498765.1498785 |
| making DL go brrr | [readings/web/Making_Deep_Learning_go_Brrrr_From_First_Principles.html](readings/web/Making_Deep_Learning_go_Brrrr_From_First_Principles.html) | https://horace.io/brrr_intro.html |
| FlashAttention | [readings/papers/FlashAttention_Fast_and_Memory-Efficient_Exact_Attention_with_IO-Awareness.pdf](readings/papers/FlashAttention_Fast_and_Memory-Efficient_Exact_Attention_with_IO-Awareness.pdf) | https://arxiv.org/abs/2205.14135 |
| FlashAttention-2 | [readings/papers/FlashAttention-2_Faster_Attention_with_Better_Parallelism_and_Work_Partitioning.pdf](readings/papers/FlashAttention-2_Faster_Attention_with_Better_Parallelism_and_Work_Partitioning.pdf) | https://arxiv.org/abs/2307.08691 |
| FlashAttention-3 | [readings/papers/FlashAttention-3_Fast_and_Accurate_Attention_with_Asynchrony_and_Low-precision.pdf](readings/papers/FlashAttention-3_Fast_and_Accurate_Attention_with_Asynchrony_and_Low-precision.pdf) | https://arxiv.org/abs/2407.08608 |
| FlashAttention-4 | [readings/papers/FlashAttention-4_Algorithm_and_Kernel_Pipelining_Co-Design_for_Asymmetric_Hardware_Scaling.pdf](readings/papers/FlashAttention-4_Algorithm_and_Kernel_Pipelining_Co-Design_for_Asymmetric_Hardware_Scaling.pdf) | https://arxiv.org/abs/2603.05451 |
| B200 attention kernel | [readings/web/FlashAttention-4_from_Scratch_to_Near-SOTA_in_60_Diagrams_CUDA_PTX.html](readings/web/FlashAttention-4_from_Scratch_to_Near-SOTA_in_60_Diagrams_CUDA_PTX.html) | https://iaroslavelistratov.github.io/b200-attention |
| FlashInfer | [readings/papers/FlashInfer_Efficient_and_Customizable_Attention_Engine_for_LLM_Inference_Serving.pdf](readings/papers/FlashInfer_Efficient_and_Customizable_Attention_Engine_for_LLM_Inference_Serving.pdf) | https://arxiv.org/abs/2501.01005 |
| ragged paged attention | [readings/papers/Ragged_Paged_Attention_A_High-Performance_and_Flexible_LLM_Inference_Kernel_for_TPU.pdf](readings/papers/Ragged_Paged_Attention_A_High-Performance_and_Flexible_LLM_Inference_Kernel_for_TPU.pdf) | https://arxiv.org/abs/2604.15464 |
| FLUX | [readings/papers/FLUX_Fast_Software-based_Communication_Overlap_on_GPUs_through_Kernel_Fusion.pdf](readings/papers/FLUX_Fast_Software-based_Communication_Overlap_on_GPUs_through_Kernel_Fusion.pdf) | https://arxiv.org/abs/2406.06858 |
| TVM | [readings/papers/TVM_An_Automated_End-to-End_Optimizing_Compiler_for_Deep_Learning.pdf](readings/papers/TVM_An_Automated_End-to-End_Optimizing_Compiler_for_Deep_Learning.pdf) | https://arxiv.org/abs/1802.04799 |
| Mirage | [readings/papers/Mirage_A_Multi-Level_Superoptimizer_for_Tensor_Programs.pdf](readings/papers/Mirage_A_Multi-Level_Superoptimizer_for_Tensor_Programs.pdf) | https://arxiv.org/abs/2405.05751 |
| MPK | [readings/papers/MPK_A_Compiler_and_Runtime_for_Mega-Kernelizing_Tensor_Programs.pdf](readings/papers/MPK_A_Compiler_and_Runtime_for_Mega-Kernelizing_Tensor_Programs.pdf) | https://arxiv.org/abs/2512.22219 |
| PyTorch 2 | [项目官网版](11.EfficientLLMServingBasicsII.IntroToGPUs/references/PyTorch_2_Faster_Machine_Learning_Through_Dynamic_Python_Bytecode_Transformation_and_Graph_Compilation.pdf) | https://doi.org/10.1145/3620665.3640366 |
| LLM inference characterization | [readings/papers/A_Systematic_Characterization_of_LLM_Inference_on_GPUs.pdf](readings/papers/A_Systematic_Characterization_of_LLM_Inference_on_GPUs.pdf) | https://arxiv.org/abs/2512.01644 |
| evaluating serving systems | [readings/papers/On_Evaluating_Performance_of_LLM_Inference_Systems.pdf](readings/papers/On_Evaluating_Performance_of_LLM_Inference_Systems.pdf) | https://arxiv.org/abs/2507.09019 |
| Sarathi-Serve | [readings/papers/Taming_Throughput-Latency_Tradeoff_in_LLM_Inference_with_Sarathi-Serve.pdf](readings/papers/Taming_Throughput-Latency_Tradeoff_in_LLM_Inference_with_Sarathi-Serve.pdf) | https://arxiv.org/abs/2403.02310 |
| DistServe | [readings/papers/DistServe_Disaggregating_Prefill_and_Decoding_for_Goodput-optimized_Large_Language_Model_Serving.pdf](readings/papers/DistServe_Disaggregating_Prefill_and_Decoding_for_Goodput-optimized_Large_Language_Model_Serving.pdf) | https://arxiv.org/abs/2401.09670 |
| Splitwise | [readings/papers/Splitwise_Efficient_Generative_LLM_Inference_Using_Phase_Splitting.pdf](readings/papers/Splitwise_Efficient_Generative_LLM_Inference_Using_Phase_Splitting.pdf) | https://arxiv.org/abs/2311.18677 |
| learning to rank | [readings/papers/Efficient_LLM_Scheduling_by_Learning_to_Rank.pdf](readings/papers/Efficient_LLM_Scheduling_by_Learning_to_Rank.pdf) | https://arxiv.org/abs/2408.15792 |
| FastServe | [readings/papers/Fast_Distributed_Inference_Serving_for_Large_Language_Models.pdf](readings/papers/Fast_Distributed_Inference_Serving_for_Large_Language_Models.pdf) | https://arxiv.org/abs/2305.05920 |
| Jenga | [readings/papers/JENGA_Effective_Memory_Management_for_Serving_LLM_with_Heterogeneity.pdf](readings/papers/JENGA_Effective_Memory_Management_for_Serving_LLM_with_Heterogeneity.pdf) | https://arxiv.org/abs/2503.18292 |
| SGLang / RadixAttention | [readings/papers/SGLang_Efficient_Execution_of_Structured_Language_Model_Programs.pdf](readings/papers/SGLang_Efficient_Execution_of_Structured_Language_Model_Programs.pdf) | https://arxiv.org/abs/2312.07104 |
| VTC | [readings/papers/Fairness_in_Serving_Large_Language_Models.pdf](readings/papers/Fairness_in_Serving_Large_Language_Models.pdf) | https://arxiv.org/abs/2401.00588 |
| DLPM | [readings/papers/Locality-aware_Fair_Scheduling_in_LLM_Serving.pdf](readings/papers/Locality-aware_Fair_Scheduling_in_LLM_Serving.pdf) | https://arxiv.org/abs/2501.14312 |
| MPICH collectives | [readings/papers/Optimization_of_Collective_Communication_Operations_in_MPICH.pdf](readings/papers/Optimization_of_Collective_Communication_Operations_in_MPICH.pdf) | https://doi.org/10.1177/1094342005051521 |
| Efficiently Scaling Transformer Inference | [readings/papers/Efficiently_Scaling_Transformer_Inference.pdf](readings/papers/Efficiently_Scaling_Transformer_Inference.pdf) | https://arxiv.org/abs/2211.05102 |
| Megatron-LM | [readings/papers/Megatron-LM_Training_Multi-Billion_Parameter_Language_Models_Using_Model_Parallelism.pdf](readings/papers/Megatron-LM_Training_Multi-Billion_Parameter_Language_Models_Using_Model_Parallelism.pdf) | https://arxiv.org/abs/1909.08053 |
| GPipe | [readings/papers/GPipe_Easy_Scaling_with_Micro-Batch_Pipeline_Parallelism.pdf](readings/papers/GPipe_Easy_Scaling_with_Micro-Batch_Pipeline_Parallelism.pdf) | https://arxiv.org/abs/1811.06965 |
| LoongServe | [readings/papers/LoongServe_Efficiently_Serving_Long-Context_Large_Language_Models_with_Elastic_Sequence_Parallelism.pdf](readings/papers/LoongServe_Efficiently_Serving_Long-Context_Large_Language_Models_with_Elastic_Sequence_Parallelism.pdf) | https://arxiv.org/abs/2404.09526 |
| speculative sampling | [readings/papers/Accelerating_Large_Language_Model_Decoding_with_Speculative_Sampling.pdf](readings/papers/Accelerating_Large_Language_Model_Decoding_with_Speculative_Sampling.pdf) | https://arxiv.org/abs/2302.01318 |
| blockwise parallel decoding | [readings/papers/Blockwise_Parallel_Decoding_for_Deep_Autoregressive_Models.pdf](readings/papers/Blockwise_Parallel_Decoding_for_Deep_Autoregressive_Models.pdf) | https://arxiv.org/abs/1811.03115 |
| DistillSpec | [readings/papers/DistillSpec_Improving_Speculative_Decoding_via_Knowledge_Distillation.pdf](readings/papers/DistillSpec_Improving_Speculative_Decoding_via_Knowledge_Distillation.pdf) | https://arxiv.org/abs/2310.08461 |
| self-speculative | [readings/papers/Draft_Verify_Lossless_Large_Language_Model_Acceleration_via_Self-Speculative_Decoding.pdf](readings/papers/Draft_Verify_Lossless_Large_Language_Model_Acceleration_via_Self-Speculative_Decoding.pdf) | https://arxiv.org/abs/2309.08168 |
| LayerSkip | [readings/papers/LayerSkip_Enabling_Early_Exit_Inference_and_Self-Speculative_Decoding.pdf](readings/papers/LayerSkip_Enabling_Early_Exit_Inference_and_Self-Speculative_Decoding.pdf) | https://arxiv.org/abs/2404.16710 |
| SWIFT | [readings/papers/SWIFT_On-the-Fly_Self-Speculative_Decoding_for_LLM_Inference_Acceleration.pdf](readings/papers/SWIFT_On-the-Fly_Self-Speculative_Decoding_for_LLM_Inference_Acceleration.pdf) | https://arxiv.org/abs/2410.06916 |
| EAGLE-2 | [readings/papers/EAGLE-2_Faster_Inference_of_Language_Models_with_Dynamic_Draft_Trees.pdf](readings/papers/EAGLE-2_Faster_Inference_of_Language_Models_with_Dynamic_Draft_Trees.pdf) | https://arxiv.org/abs/2406.16858 |
| EAGLE-3 | [readings/papers/EAGLE-3_Scaling_up_Inference_Acceleration_of_Large_Language_Models_via_Training-Time_Test.pdf](readings/papers/EAGLE-3_Scaling_up_Inference_Acceleration_of_Large_Language_Models_via_Training-Time_Test.pdf) | https://arxiv.org/abs/2503.01840 |
| EAGLE at Meta | [readings/papers/Efficient_Speculative_Decoding_for_Llama_at_Scale_Challenges_and_Solutions.pdf](readings/papers/Efficient_Speculative_Decoding_for_Llama_at_Scale_Challenges_and_Solutions.pdf) | https://arxiv.org/abs/2508.08192 |
| DFlash | [readings/papers/DFlash_Block_Diffusion_for_Flash_Speculative_Decoding.pdf](readings/papers/DFlash_Block_Diffusion_for_Flash_Speculative_Decoding.pdf) | https://arxiv.org/abs/2602.06036 |
| Domino | [readings/papers/Domino_Decoupling_Causal_Modeling_from_Autoregressive_Drafting_in_Speculative_Decoding.pdf](readings/papers/Domino_Decoupling_Causal_Modeling_from_Autoregressive_Drafting_in_Speculative_Decoding.pdf) | https://arxiv.org/abs/2605.29707 |
| DFlash 2 | [readings/web/DFlash_2_Keep_Drafting_Parallel.html](readings/web/DFlash_2_Keep_Drafting_Parallel.html) | https://inco.ai/blog/dflash2/ |
| DSpine | [readings/papers/DSpine_Draft_in_Parallel_Condition_Through_Depth_Adjacent_Causal_Injection_for_Speculative_Decoding.pdf](readings/papers/DSpine_Draft_in_Parallel_Condition_Through_Depth_Adjacent_Causal_Injection_for_Speculative_Decoding.pdf) | https://arxiv.org/abs/2609.36173 |
| H-Spec | [readings/papers/H-Spec_Parallel_Speculative_Decoding_Without_a_Drafter-Side_KV_Cache.pdf](readings/papers/H-Spec_Parallel_Speculative_Decoding_Without_a_Drafter-Side_KV_Cache.pdf) | https://arxiv.org/abs/2609.24197 |
| Uno | [readings/papers/Unlocking_Lossless_Speedups_in_LLMs_via_Discrete_Diffusion.pdf](readings/papers/Unlocking_Lossless_Speedups_in_LLMs_via_Discrete_Diffusion.pdf) | https://arxiv.org/abs/2609.04010 |
| REST | [readings/papers/REST_Retrieval-Based_Speculative_Decoding.pdf](readings/papers/REST_Retrieval-Based_Speculative_Decoding.pdf) | https://arxiv.org/abs/2311.08252 |
| lookahead decoding | [readings/papers/Break_the_Sequential_Dependency_of_LLM_Inference_Using_Lookahead_Decoding.pdf](readings/papers/Break_the_Sequential_Dependency_of_LLM_Inference_Using_Lookahead_Decoding.pdf) | https://arxiv.org/abs/2402.02057 |
| prompt lookup | [readings/web/Prompt_Lookup_Decoding.html](readings/web/Prompt_Lookup_Decoding.html) | https://github.com/apoorvumang/prompt-lookup-decoding |
| SuffixDecoding | [readings/papers/SuffixDecoding_Extreme_Speculative_Decoding_for_Emerging_AI_Applications.pdf](readings/papers/SuffixDecoding_Extreme_Speculative_Decoding_for_Emerging_AI_Applications.pdf) | https://arxiv.org/abs/2411.04975 |
| speculative edits | [readings/web/Editing_Files_at_1000_Tokens_per_Second.html](readings/web/Editing_Files_at_1000_Tokens_per_Second.html) | https://cursor.com/blog/instant-apply |
| SpecInfer | [readings/papers/SpecInfer_Accelerating_Large_Language_Model_Serving_with_Tree-based_Speculative_Inference_and_Verification.pdf](readings/papers/SpecInfer_Accelerating_Large_Language_Model_Serving_with_Tree-based_Speculative_Inference_and_Verification.pdf) | https://arxiv.org/abs/2305.09781 |
| Sequoia | [readings/papers/Sequoia_Scalable_Robust_and_Hardware-aware_Speculative_Decoding.pdf](readings/papers/Sequoia_Scalable_Robust_and_Hardware-aware_Speculative_Decoding.pdf) | https://arxiv.org/abs/2402.12374 |
| SpecExec | [readings/papers/SpecExec_Massively_Parallel_Speculative_Decoding_for_Interactive_LLM_Inference_on_Consumer_Devices.pdf](readings/papers/SpecExec_Massively_Parallel_Speculative_Decoding_for_Interactive_LLM_Inference_on_Consumer_Devices.pdf) | https://arxiv.org/abs/2406.02532 |
| block verification | [readings/papers/Block_Verification_Accelerates_Speculative_Decoding.pdf](readings/papers/Block_Verification_Accelerates_Speculative_Decoding.pdf) | https://arxiv.org/abs/2403.10444 |
| Judge Decoding | [readings/papers/Judge_Decoding_Faster_Speculative_Sampling_Requires_Going_Beyond_Model_Alignment.pdf](readings/papers/Judge_Decoding_Faster_Speculative_Sampling_Requires_Going_Beyond_Model_Alignment.pdf) | https://arxiv.org/abs/2501.19309 |
| lossy verification | [readings/papers/Revisiting_Lossy_Verification_in_Speculative_Decoding_Mechanisms_Trade-offs_and_Failure_Modes.pdf](readings/papers/Revisiting_Lossy_Verification_in_Speculative_Decoding_Mechanisms_Trade-offs_and_Failure_Modes.pdf) | https://arxiv.org/abs/2607.26627 |
| relaxed acceptance | [readings/papers/A_Practical_Investigation_of_Training-free_Relaxed_Speculative_Decoding.pdf](readings/papers/A_Practical_Investigation_of_Training-free_Relaxed_Speculative_Decoding.pdf) | https://arxiv.org/abs/2607.08690 |
| vLLM anatomy | [readings/web/Inside_vLLM_Anatomy_of_a_High-Throughput_LLM_Inference_System.html](readings/web/Inside_vLLM_Anatomy_of_a_High-Throughput_LLM_Inference_System.html) | https://vllm.ai/blog/2025-09-05-anatomy-of-vllm |
| SmartSpec / TurboSpec | [readings/papers/TurboSpec_Closed-loop_Speculation_Control_System_for_Optimizing_LLM_Serving_Goodput.pdf](readings/papers/TurboSpec_Closed-loop_Speculation_Control_System_for_Optimizing_LLM_Serving_Goodput.pdf) | https://arxiv.org/abs/2406.14066 |
| MagicDec | [readings/papers/MagicDec_Breaking_the_Latency-Throughput_Tradeoff_for_Long_Context_Generation_with_Speculative_Decoding.pdf](readings/papers/MagicDec_Breaking_the_Latency-Throughput_Tradeoff_for_Long_Context_Generation_with_Speculative_Decoding.pdf) | https://arxiv.org/abs/2408.11049 |
| D-cut | [readings/papers/D-cut_Adaptive_Verification_Depth_Pruning_for_Batched_Speculative_Decoding.pdf](readings/papers/D-cut_Adaptive_Verification_Depth_Pruning_for_Batched_Speculative_Decoding.pdf) | https://arxiv.org/abs/2607.14647 |
| Cascade | [readings/papers/Utility-Driven_Speculative_Decoding_for_Mixture-of-Experts.pdf](readings/papers/Utility-Driven_Speculative_Decoding_for_Mixture-of-Experts.pdf) | https://arxiv.org/abs/2506.20675 |
| mirror speculative decoding | [readings/papers/Mirror_Speculative_Decoding_Breaking_the_Serial_Barrier_in_LLM_Inference.pdf](readings/papers/Mirror_Speculative_Decoding_Breaking_the_Serial_Barrier_in_LLM_Inference.pdf) | https://arxiv.org/abs/2510.13161 |
| online spec decoding | [readings/papers/Online_Speculative_Decoding.pdf](readings/papers/Online_Speculative_Decoding.pdf) | https://arxiv.org/abs/2310.07177 |
| AdaServe | [readings/papers/AdaServe_SLO-Customized_LLM_Serving_with_Fine-Grained_Speculative_Decoding.pdf](readings/papers/AdaServe_SLO-Customized_LLM_Serving_with_Fine-Grained_Speculative_Decoding.pdf) | https://arxiv.org/abs/2501.12162 |
| AgentSpec | [readings/papers/AgentSpec_Speculative_Decoding_for_Batch_Inference_of_LLM_Agents.pdf](readings/papers/AgentSpec_Speculative_Decoding_for_Batch_Inference_of_LLM_Agents.pdf) | https://arxiv.org/abs/2608.24004 |
| SpecForge | [readings/papers/SpecForge_A_Flexible_and_Efficient_Open-Source_Training_Framework_for_Speculative_Decoding.pdf](readings/papers/SpecForge_A_Flexible_and_Efficient_Open-Source_Training_Framework_for_Speculative_Decoding.pdf) | https://arxiv.org/abs/2603.18567 |
| Speculators | [readings/web/Speculators_A_unified_library_for_building_evaluating_and_storing_speculative_decoding_algorithms_for_LLM_inference_in_vLLM.html](readings/web/Speculators_A_unified_library_for_building_evaluating_and_storing_speculative_decoding_algorithms_for_LLM_inference_in_vLLM.html) | https://github.com/vllm-project/speculators |
| TorchSpec | [readings/web/TorchSpec_A_PyTorch_native_library_for_training_speculative_decoding_models.html](readings/web/TorchSpec_A_PyTorch_native_library_for_training_speculative_decoding_models.html) | https://github.com/torchspec-project/TorchSpec |
| fal | [readings/web/How_We_Achieved_1000_tok_s_and_16x_Throughput_with_DSpark_for_Ideogram_V4_Prompt_Expander.html](readings/web/How_We_Achieved_1000_tok_s_and_16x_Throughput_with_DSpark_for_Ideogram_V4_Prompt_Expander.html) | https://blog.fal.ai/how-we-achieved-1000-tok-s-and-16x-throughput-with-dspark-for-ideogram-v4-prompt-expander/ |
| D-PACE | [readings/papers/D-PACE_Dynamic_Position-Aware_Cross-Entropy_for_Parallel_Speculative_Drafting.pdf](readings/papers/D-PACE_Dynamic_Position-Aware_Cross-Entropy_for_Parallel_Speculative_Drafting.pdf) | https://arxiv.org/abs/2605.18810 |
| CLA | [readings/papers/Reducing_Transformer_Key-Value_Cache_Size_with_Cross-Layer_Attention.pdf](readings/papers/Reducing_Transformer_Key-Value_Cache_Size_with_Cross-Layer_Attention.pdf) | https://arxiv.org/abs/2405.12981 |
| YOCO | [readings/papers/You_Only_Cache_Once_Decoder-Decoder_Architectures_for_Language_Models.pdf](readings/papers/You_Only_Cache_Once_Decoder-Decoder_Architectures_for_Language_Models.pdf) | https://arxiv.org/abs/2405.05254 |
| SWA | [readings/papers/Mistral_7B.pdf](readings/papers/Mistral_7B.pdf) | https://arxiv.org/abs/2310.06825 |
| Kimi Linear | [readings/papers/Kimi_Linear_An_Expressive_Efficient_Attention_Architecture.pdf](readings/papers/Kimi_Linear_An_Expressive_Efficient_Attention_Architecture.pdf) | https://arxiv.org/abs/2510.26692 |
| MoBA | [readings/papers/MoBA_Mixture_of_Block_Attention_for_Long-Context_LLMs.pdf](readings/papers/MoBA_Mixture_of_Block_Attention_for_Long-Context_LLMs.pdf) | https://arxiv.org/abs/2502.13189 |
| DeepSeek-V3.2 | [readings/papers/DeepSeek-V3.2_Pushing_the_Frontier_of_Open_Large_Language_Models.pdf](readings/papers/DeepSeek-V3.2_Pushing_the_Frontier_of_Open_Large_Language_Models.pdf) | https://arxiv.org/abs/2512.02556 |
| DeepSeek-V4 | [readings/papers/DeepSeek-V4_Towards_Highly_Efficient_Million-Token_Context_Intelligence.pdf](readings/papers/DeepSeek-V4_Towards_Highly_Efficient_Million-Token_Context_Intelligence.pdf) | https://arxiv.org/abs/2606.19348 |
| sparse frontier | [readings/papers/The_Sparse_Frontier_Sparse_Attention_Trade-offs_in_Transformer_LLMs.pdf](readings/papers/The_Sparse_Frontier_Sparse_Attention_Trade-offs_in_Transformer_LLMs.pdf) | https://arxiv.org/abs/2504.17768 |
| mixed precision | [readings/papers/Mixed_Precision_Training.pdf](readings/papers/Mixed_Precision_Training.pdf) | https://arxiv.org/abs/1710.03740 |
| HiF8 | [readings/papers/Ascend_HiFloat8_Format_for_Deep_Learning.pdf](readings/papers/Ascend_HiFloat8_Format_for_Deep_Learning.pdf) | https://arxiv.org/abs/2409.16626 |
| MX formats | [readings/papers/Microscaling_Data_Formats_for_Deep_Learning.pdf](readings/papers/Microscaling_Data_Formats_for_Deep_Learning.pdf) | https://arxiv.org/abs/2310.10537 |
| microscaling FP4 | [readings/papers/Bridging_the_Gap_Between_Promise_and_Performance_for_Microscaling_FP4_Quantization.pdf](readings/papers/Bridging_the_Gap_Between_Promise_and_Performance_for_Microscaling_FP4_Quantization.pdf) | https://arxiv.org/abs/2509.23202 |
| SmoothQuant | [readings/papers/SmoothQuant_Accurate_and_Efficient_Post-Training_Quantization_for_Large_Language_Models.pdf](readings/papers/SmoothQuant_Accurate_and_Efficient_Post-Training_Quantization_for_Large_Language_Models.pdf) | https://arxiv.org/abs/2211.10438 |
| ZeroQuant | [readings/papers/ZeroQuant_Efficient_and_Affordable_Post-Training_Quantization_for_Large-Scale_Transformers.pdf](readings/papers/ZeroQuant_Efficient_and_Affordable_Post-Training_Quantization_for_Large-Scale_Transformers.pdf) | https://arxiv.org/abs/2206.01861 |
| SpQR | [readings/papers/SpQR_A_Sparse-Quantized_Representation_for_Near-Lossless_LLM_Weight_Compression.pdf](readings/papers/SpQR_A_Sparse-Quantized_Representation_for_Near-Lossless_LLM_Weight_Compression.pdf) | https://arxiv.org/abs/2306.03078 |
| OmniQuant | [readings/papers/OmniQuant_Omnidirectionally_Calibrated_Quantization_for_Large_Language_Models.pdf](readings/papers/OmniQuant_Omnidirectionally_Calibrated_Quantization_for_Large_Language_Models.pdf) | https://arxiv.org/abs/2308.13137 |
| SqueezeLLM | [readings/papers/SqueezeLLM_Dense-and-Sparse_Quantization.pdf](readings/papers/SqueezeLLM_Dense-and-Sparse_Quantization.pdf) | https://arxiv.org/abs/2306.07629 |
| HQQ | [readings/web/Half-Quadratic_Quantization_of_Large_Machine_Learning_Models.html](readings/web/Half-Quadratic_Quantization_of_Large_Machine_Learning_Models.html) | https://dropbox.github.io/hqq_blog/ |
| HQQ+ | [readings/web/Towards_1-bit_Machine_Learning_Models.html](readings/web/Towards_1-bit_Machine_Learning_Models.html) | https://dropbox.github.io/1bit_blog/ |
| AutoRound | [readings/papers/Optimize_Weight_Rounding_via_Signed_Gradient_Descent_for_the_Quantization_of_LLMs.pdf](readings/papers/Optimize_Weight_Rounding_via_Signed_Gradient_Descent_for_the_Quantization_of_LLMs.pdf) | https://arxiv.org/abs/2309.05516 |
| LoRC | [readings/papers/ZeroQuant-V2_Exploring_Post-training_Quantization_in_LLMs_from_Comprehensive_Study_to_Low_Rank_Compensation.pdf](readings/papers/ZeroQuant-V2_Exploring_Post-training_Quantization_in_LLMs_from_Comprehensive_Study_to_Low_Rank_Compensation.pdf) | https://arxiv.org/abs/2303.08302 |
| LQER | [readings/papers/LQER_Low-Rank_Quantization_Error_Reconstruction_for_LLMs.pdf](readings/papers/LQER_Low-Rank_Quantization_Error_Reconstruction_for_LLMs.pdf) | https://arxiv.org/abs/2402.02446 |
| KVQuant | [readings/papers/KVQuant_Towards_10_Million_Context_Length_LLM_Inference_with_KV_Cache_Quantization.pdf](readings/papers/KVQuant_Towards_10_Million_Context_Length_LLM_Inference_with_KV_Cache_Quantization.pdf) | https://arxiv.org/abs/2401.18079 |
| ZipCache | [readings/papers/ZipCache_Accurate_and_Efficient_KV_Cache_Quantization_with_Salient_Token_Identification.pdf](readings/papers/ZipCache_Accurate_and_Efficient_KV_Cache_Quantization_with_Salient_Token_Identification.pdf) | https://arxiv.org/abs/2405.14256 |
| QServe | [readings/papers/QServe_W4A8KV4_Quantization_and_System_Co-design_for_Efficient_LLM_Serving.pdf](readings/papers/QServe_W4A8KV4_Quantization_and_System_Co-design_for_Efficient_LLM_Serving.pdf) | https://arxiv.org/abs/2405.04532 |
| Atom | [readings/papers/Atom_Low-Bit_Quantization_for_Efficient_and_Accurate_LLM_Serving.pdf](readings/papers/Atom_Low-Bit_Quantization_for_Efficient_and_Accurate_LLM_Serving.pdf) | https://arxiv.org/abs/2310.19102 |
| SageAttention3 | [readings/papers/SageAttention3_Microscaling_FP4_Attention_for_Inference_and_An_Exploration_of_8-Bit_Training.pdf](readings/papers/SageAttention3_Microscaling_FP4_Attention_for_Inference_and_An_Exploration_of_8-Bit_Training.pdf) | https://arxiv.org/abs/2505.11594 |
| Tilus | [readings/papers/Tilus_A_Tile-Level_GPGPU_Programming_Language_for_Low-Precision_Computation.pdf](readings/papers/Tilus_A_Tile-Level_GPGPU_Programming_Language_for_Low-Precision_Computation.pdf) | https://arxiv.org/abs/2504.12984 |
| GGUF | [readings/web/GGUF_file_format_specification.html](readings/web/GGUF_file_format_specification.html) | https://github.com/ggml-org/ggml/blob/master/docs/gguf.md |
| QLoRA | [readings/papers/QLoRA_Efficient_Finetuning_of_Quantized_LLMs.pdf](readings/papers/QLoRA_Efficient_Finetuning_of_Quantized_LLMs.pdf) | https://arxiv.org/abs/2305.14314 |
| PV-Tuning | [readings/papers/PV-Tuning_Beyond_Straight-Through_Estimation_for_Extreme_LLM_Compression.pdf](readings/papers/PV-Tuning_Beyond_Straight-Through_Estimation_for_Extreme_LLM_Compression.pdf) | https://arxiv.org/abs/2405.14852 |
| Smooth-SwiGLU | [readings/papers/Scaling_FP8_training_to_trillion-token_LLMs.pdf](readings/papers/Scaling_FP8_training_to_trillion-token_LLMs.pdf) | https://arxiv.org/abs/2409.12517 |
| Nemotron 3 Super | [readings/papers/Nemotron_3_Super_Open_Efficient_Mixture-of-Experts_Hybrid_Mamba-Transformer_Model_for_Agentic_Reasoning.pdf](readings/papers/Nemotron_3_Super_Open_Efficient_Mixture-of-Experts_Hybrid_Mamba-Transformer_Model_for_Agentic_Reasoning.pdf) | https://arxiv.org/abs/2604.12374 |
| BitNet b1.58 | [readings/papers/The_Era_of_1-bit_LLMs_All_Large_Language_Models_are_in_1.58_Bits.pdf](readings/papers/The_Era_of_1-bit_LLMs_All_Large_Language_Models_are_in_1.58_Bits.pdf) | https://arxiv.org/abs/2402.17764 |
| BitNet b1.58 2B4T | [readings/papers/BitNet_b1.58_2B4T_Technical_Report.pdf](readings/papers/BitNet_b1.58_2B4T_Technical_Report.pdf) | https://arxiv.org/abs/2504.12285 |
| ParetoQ | [readings/papers/ParetoQ_Improving_Scaling_Laws_in_Extremely_Low-bit_LLM_Quantization.pdf](readings/papers/ParetoQ_Improving_Scaling_Laws_in_Extremely_Low-bit_LLM_Quantization.pdf) | https://arxiv.org/abs/2502.02631 |
| Quartet | [readings/papers/Quartet_Native_FP4_Training_Can_Be_Optimal_for_Large_Language_Models.pdf](readings/papers/Quartet_Native_FP4_Training_Can_Be_Optimal_for_Large_Language_Models.pdf) | https://arxiv.org/abs/2505.14669 |
| NVFP4 pretraining | [readings/papers/Pretraining_Large_Language_Models_with_NVFP4.pdf](readings/papers/Pretraining_Large_Language_Models_with_NVFP4.pdf) | https://arxiv.org/abs/2509.25149 |
| stable FP4 training | [readings/papers/Stable_FP4_Training_via_Transposition-Invariant_Block_Quantization.pdf](readings/papers/Stable_FP4_Training_via_Transposition-Invariant_Block_Quantization.pdf) | https://arxiv.org/abs/2607.24953 |
| reliability scaling | [readings/papers/Reliability_Scaling_Laws_for_Quantized_Large_Language_Models.pdf](readings/papers/Reliability_Scaling_Laws_for_Quantized_Large_Language_Models.pdf) | https://arxiv.org/abs/2607.10855 |
| silent failures | [readings/papers/Silent_Failures_in_Quantized_LLM_Reasoning_A_Taxonomy-Based_Analysis_of_Hollow_Convergence_and_Failure_Mode_Shifts.pdf](readings/papers/Silent_Failures_in_Quantized_LLM_Reasoning_A_Taxonomy-Based_Analysis_of_Hollow_Convergence_and_Failure_Mode_Shifts.pdf) | https://arxiv.org/abs/2607.09999 |
| QuIP# | [readings/papers/QuIPSharp_Even_Better_LLM_Quantization_with_Hadamard_Incoherence_and_Lattice_Codebooks.pdf](readings/papers/QuIPSharp_Even_Better_LLM_Quantization_with_Hadamard_Incoherence_and_Lattice_Codebooks.pdf) | https://arxiv.org/abs/2402.04396 |
| QuaRot | [readings/papers/QuaRot_Outlier-Free_4-Bit_Inference_in_Rotated_LLMs.pdf](readings/papers/QuaRot_Outlier-Free_4-Bit_Inference_in_Rotated_LLMs.pdf) | https://arxiv.org/abs/2404.00456 |
| SpinQuant | [readings/papers/SpinQuant_LLM_Quantization_with_Learned_Rotations.pdf](readings/papers/SpinQuant_LLM_Quantization_with_Learned_Rotations.pdf) | https://arxiv.org/abs/2405.16406 |
| block rotation MXFP4 | [readings/papers/Block_Rotation_is_All_You_Need_for_MXFP4_Quantization.pdf](readings/papers/Block_Rotation_is_All_You_Need_for_MXFP4_Quantization.pdf) | https://arxiv.org/abs/2511.04214 |
| HIGGS | [readings/papers/Pushing_the_Limits_of_Large_Language_Model_Quantization_via_the_Linearity_Theorem.pdf](readings/papers/Pushing_the_Limits_of_Large_Language_Model_Quantization_via_the_Linearity_Theorem.pdf) | https://arxiv.org/abs/2411.17525 |
| SparseGPT | [readings/papers/SparseGPT_Massive_Language_Models_Can_be_Accurately_Pruned_in_One-Shot.pdf](readings/papers/SparseGPT_Massive_Language_Models_Can_be_Accurately_Pruned_in_One-Shot.pdf) | https://arxiv.org/abs/2301.00774 |
| Wanda | [readings/papers/A_Simple_and_Effective_Pruning_Approach_for_Large_Language_Models.pdf](readings/papers/A_Simple_and_Effective_Pruning_Approach_for_Large_Language_Models.pdf) | https://arxiv.org/abs/2306.11695 |
| LLM-Pruner | [readings/papers/LLM-Pruner_On_the_Structural_Pruning_of_Large_Language_Models.pdf](readings/papers/LLM-Pruner_On_the_Structural_Pruning_of_Large_Language_Models.pdf) | https://arxiv.org/abs/2305.11627 |
| ProxSparse | [readings/papers/ProxSparse_Regularized_Learning_of_Semi-Structured_Sparsity_Masks_for_Pretrained_LLMs.pdf](readings/papers/ProxSparse_Regularized_Learning_of_Semi-Structured_Sparsity_Masks_for_Pretrained_LLMs.pdf) | https://arxiv.org/abs/2502.00258 |
| beyond FLOPs | [readings/papers/Beyond_FLOPs_Benchmarking_Real_Inference_Acceleration_of_LLM_Pruning_under_a_GEMM-Centric_Taxonomy.pdf](readings/papers/Beyond_FLOPs_Benchmarking_Real_Inference_Acceleration_of_LLM_Pruning_under_a_GEMM-Centric_Taxonomy.pdf) | https://arxiv.org/abs/2606.09080 |
| Llumnix | [readings/papers/Llumnix_Dynamic_Scheduling_for_Large_Language_Model_Serving.pdf](readings/papers/Llumnix_Dynamic_Scheduling_for_Large_Language_Model_Serving.pdf) | https://arxiv.org/abs/2406.03243 |
| DualMap | [readings/papers/DualMap_Enabling_Both_Cache_Affinity_and_Load_Balancing_for_Distributed_LLM_Serving.pdf](readings/papers/DualMap_Enabling_Both_Cache_Affinity_and_Load_Balancing_for_Distributed_LLM_Serving.pdf) | https://arxiv.org/abs/2602.06502 |
| PPD | [readings/papers/Not_All_Prefills_Are_Equal_PPD_Disaggregation_for_Multi-turn_LLM_Serving.pdf](readings/papers/Not_All_Prefills_Are_Equal_PPD_Disaggregation_for_Multi-turn_LLM_Serving.pdf) | https://arxiv.org/abs/2603.13358 |
| Hybrid LLM | [readings/papers/Hybrid_LLM_Cost-Efficient_and_Quality-Aware_Query_Routing.pdf](readings/papers/Hybrid_LLM_Cost-Efficient_and_Quality-Aware_Query_Routing.pdf) | https://arxiv.org/abs/2404.14618 |
| AutoMix | [readings/papers/AutoMix_Automatically_Mixing_Language_Models.pdf](readings/papers/AutoMix_Automatically_Mixing_Language_Models.pdf) | https://arxiv.org/abs/2310.12963 |
| RouterBench | [readings/papers/RouterBench_A_Benchmark_for_Multi-LLM_Routing_System.pdf](readings/papers/RouterBench_A_Benchmark_for_Multi-LLM_Routing_System.pdf) | https://arxiv.org/abs/2403.12031 |
| agentic AI workloads | [readings/papers/Agentic_AI_Workload_Characteristics.pdf](readings/papers/Agentic_AI_Workload_Characteristics.pdf) | https://arxiv.org/abs/2605.26297 |
| agentic workload characterization | [readings/papers/From_LLM_Inference_to_Agentic_Workloads_Characterization_and_Implications_for_Serving_Systems.pdf](readings/papers/From_LLM_Inference_to_Agentic_Workloads_Characterization_and_Implications_for_Serving_Systems.pdf) | https://arxiv.org/abs/2608.15127 |
| TraceLab | [readings/papers/TraceLab_Characterizing_Coding_Agent_Workloads_for_LLM_Serving.pdf](readings/papers/TraceLab_Characterizing_Coding_Agent_Workloads_for_LLM_Serving.pdf) | https://arxiv.org/abs/2606.30560 |
| CacheWise | [readings/papers/CacheWise_Understanding_Workloads_and_Optimizing_KVCache_Management_for_Efficiently_Serving_LLM_Coding_Agents.pdf](readings/papers/CacheWise_Understanding_Workloads_and_Optimizing_KVCache_Management_for_Efficiently_Serving_LLM_Coding_Agents.pdf) | https://arxiv.org/abs/2606.16824 |
| architectural implications | [readings/papers/Architectural_Implications_of_Agentic_AI_Workflows.pdf](readings/papers/Architectural_Implications_of_Agentic_AI_Workflows.pdf) | https://arxiv.org/abs/2608.04458 |
| XPerf | [readings/papers/Benchmarking_LLM_Serving_Systems_for_Agentic_AI_Workloads_with_XPerf.pdf](readings/papers/Benchmarking_LLM_Serving_Systems_for_Agentic_AI_Workloads_with_XPerf.pdf) | https://arxiv.org/abs/2608.20370 |
| when does disaggregation pay | [readings/papers/When_Does_Disaggregation_Pay_Simulating_Prefill_Decode_Attention_FFN_Specialization_for_Agentic_LLM_Inference.pdf](readings/papers/When_Does_Disaggregation_Pay_Simulating_Prefill_Decode_Attention_FFN_Specialization_for_Agentic_LLM_Inference.pdf) | https://arxiv.org/abs/2608.03741 |
| compound AI systems | [readings/web/The_Shift_from_Models_to_Compound_AI_Systems.html](readings/web/The_Shift_from_Models_to_Compound_AI_Systems.html) | https://bair.berkeley.edu/blog/2024/02/18/compound-ai-systems/ |
| Pythia | [readings/papers/Pythia_Exploiting_Workflow_Predictability_for_Efficient_Agent-Native_LLM_Serving.pdf](readings/papers/Pythia_Exploiting_Workflow_Predictability_for_Efficient_Agent-Native_LLM_Serving.pdf) | https://arxiv.org/abs/2604.25899 |
| workflow-aware serving | [readings/papers/Serving_Agentic_Workflows_with_a_Physical-Plan_Compiler_and_Adaptive_Runtime.pdf](readings/papers/Serving_Agentic_Workflows_with_a_Physical-Plan_Compiler_and_Adaptive_Runtime.pdf) | https://arxiv.org/abs/2607.02942 |
| software-defined agentic serving | [readings/papers/Software-Defined_Agentic_Serving.pdf](readings/papers/Software-Defined_Agentic_Serving.pdf) | https://arxiv.org/abs/2601.03197 |
| Pie | [readings/papers/Pie_A_Programmable_Serving_System_for_Emerging_LLM_Applications.pdf](readings/papers/Pie_A_Programmable_Serving_System_for_Emerging_LLM_Applications.pdf) | https://arxiv.org/abs/2510.24051 |
| Nalar | [readings/papers/Nalar_Workflow-Aware_Management_of_Agentic_Applications.pdf](readings/papers/Nalar_Workflow-Aware_Management_of_Agentic_Applications.pdf) | https://arxiv.org/abs/2601.05109 |
| Murakkab | [readings/web/Murakkab_Resource-Efficient_Agentic_Workflow_Orchestration_in_Cloud_Platforms.html](readings/web/Murakkab_Resource-Efficient_Agentic_Workflow_Orchestration_in_Cloud_Platforms.html) | https://www.usenix.org/conference/osdi26/presentation/chaudhry |
| SAGA | [readings/papers/SAGA_Workflow-Atomic_Scheduling_for_AI_Agent_Inference_on_GPU_Clusters.pdf](readings/papers/SAGA_Workflow-Atomic_Scheduling_for_AI_Agent_Inference_on_GPU_Clusters.pdf) | https://arxiv.org/abs/2605.00528 |
| observation not prediction | [readings/papers/Observation_Not_Prediction_Conversation-Level_Disaggregated_Scheduling_for_Agentic_Serving.pdf](readings/papers/Observation_Not_Prediction_Conversation-Level_Disaggregated_Scheduling_for_Agentic_Serving.pdf) | https://arxiv.org/abs/2606.01839 |
| Kairos | [readings/papers/Kairos_Low-latency_Multi-Agent_Serving_with_Shared_LLMs_and_Excessive_Loads_in_the_Public_Cloud.pdf](readings/papers/Kairos_Low-latency_Multi-Agent_Serving_with_Shared_LLMs_and_Excessive_Loads_in_the_Public_Cloud.pdf) | https://arxiv.org/abs/2508.06948 |
| Maestro | [readings/papers/Maestro_Workload-Aware_Cross-Cluster_Scheduling_for_LLM-Based_Multi-Agent_Systems.pdf](readings/papers/Maestro_Workload-Aware_Cross-Cluster_Scheduling_for_LLM-Based_Multi-Agent_Systems.pdf) | https://arxiv.org/abs/2606.12950 |
| ThunderAgent | [readings/papers/ThunderAgent_A_Simple_Fast_and_Program-Aware_Agentic_Inference_System.pdf](readings/papers/ThunderAgent_A_Simple_Fast_and_Program-Aware_Agentic_Inference_System.pdf) | https://arxiv.org/abs/2602.13692 |
| PASTE | [readings/papers/Parallelizing_Tool_Execution_and_LLM_Generation_for_Low-Latency_Agent_Serving.pdf](readings/papers/Parallelizing_Tool_Execution_and_LLM_Generation_for_Low-Latency_Agent_Serving.pdf) | https://arxiv.org/abs/2603.18897 |
| agentic batch query optimization | [readings/papers/Batch_Query_Processing_and_Optimization_for_Agentic_Workflows.pdf](readings/papers/Batch_Query_Processing_and_Optimization_for_Agentic_Workflows.pdf) | https://arxiv.org/abs/2509.02121 |
| Ayo (formerly Teola) | 会议版仅链接，另存[作者预印本 Teola v3](17.EfficientAgenticSystem.RoutingAndLoadBalancing/references/Teola_Towards_End-to-End_Optimization_of_LLM-based_Applications.pdf) | https://doi.org/10.1145/3676641.3716278 |
| Helium | [readings/papers/Efficient_LLM_Serving_for_Agentic_Workflows_A_Data_Systems_Perspective.pdf](readings/papers/Efficient_LLM_Serving_for_Agentic_Workflows_A_Data_Systems_Perspective.pdf) | https://arxiv.org/abs/2603.16104 |
| HexAGenT | [readings/papers/HexAGenT_Efficient_Agentic_LLM_Serving_via_Workflow-_and_Heterogeneity-Aware_Scheduling.pdf](readings/papers/HexAGenT_Efficient_Agentic_LLM_Serving_via_Workflow-_and_Heterogeneity-Aware_Scheduling.pdf) | https://arxiv.org/abs/2605.16637 |
| rollout infrastructure tax | [readings/papers/The_Rollout_Infrastructure_Tax_in_Coding-Agent_Reinforcement_Learning.pdf](readings/papers/The_Rollout_Infrastructure_Tax_in_Coding-Agent_Reinforcement_Learning.pdf) | https://arxiv.org/abs/2607.01415 |
| TideRL | [readings/papers/TideRL_Boosting_Agentic_RL_Goodput_with_Readiness-Aware_Scheduling.pdf](readings/papers/TideRL_Boosting_Agentic_RL_Goodput_with_Readiness-Aware_Scheduling.pdf) | https://arxiv.org/abs/2608.10402 |
| Libra | [readings/papers/Libra_Efficient_Resource_Management_for_Agentic_RL_Post-Training.pdf](readings/papers/Libra_Efficient_Resource_Management_for_Agentic_RL_Post-Training.pdf) | https://arxiv.org/abs/2606.03077 |
| MISA-T | [readings/papers/Scheduling_Mixed_RL_Rollouts_Beyond_Prefix_Locality.pdf](readings/papers/Scheduling_Mixed_RL_Rollouts_Beyond_Prefix_Locality.pdf) | https://arxiv.org/abs/2608.11152 |
| CachedAttention | [readings/papers/Cost-Efficient_Large_Language_Model_Serving_for_Multi-turn_Conversations_with_CachedAttention.pdf](readings/papers/Cost-Efficient_Large_Language_Model_Serving_for_Multi-turn_Conversations_with_CachedAttention.pdf) | https://arxiv.org/abs/2403.19708 |
| Marconi | [readings/papers/Marconi_Prefix_Caching_for_the_Era_of_Hybrid_LLMs.pdf](readings/papers/Marconi_Prefix_Caching_for_the_Era_of_Hybrid_LLMs.pdf) | https://arxiv.org/abs/2411.19379 |
| LPC | [readings/papers/Learned_Prefix_Caching_for_Efficient_LLM_Inference.pdf](readings/papers/Learned_Prefix_Caching_for_Efficient_LLM_Inference.pdf)（[NeurIPS 2025 正式版](https://proceedings.neurips.cc/paper_files/paper/2025/file/414f642a1ea9350006669774cba9bcd4-Paper-Conference.pdf)，原入口为[浏览器验证页](readings/web/LPC_-_browser_verification_-_reading_body_unavailable.html)） | https://openreview.net/forum?id=Vj48eXaQDM |
| Mooncake | [readings/papers/Mooncake_A_KVCache-centric_Disaggregated_Architecture_for_LLM_Serving.pdf](readings/papers/Mooncake_A_KVCache-centric_Disaggregated_Architecture_for_LLM_Serving.pdf) | https://arxiv.org/abs/2407.00079 |
| MemServe | [readings/papers/MemServe_Flexible_Mem_Pool_for_Building_Disaggregated_LLM_Serving_with_Caching.pdf](readings/papers/MemServe_Flexible_Mem_Pool_for_Building_Disaggregated_LLM_Serving_with_Caching.pdf) | https://arxiv.org/abs/2406.17565 |
| LMCache | [readings/papers/LMCache_An_Efficient_KV_Cache_Layer_for_Enterprise-Scale_LLM_Inference.pdf](readings/papers/LMCache_An_Efficient_KV_Cache_Layer_for_Enterprise-Scale_LLM_Inference.pdf) | https://arxiv.org/abs/2510.09665 |
| TokenLake | [readings/papers/TokenLake_A_Unified_Segment-level_Prefix_Cache_Pool_for_Fine-grained_Elastic_Long-Context_LLM_Serving.pdf](readings/papers/TokenLake_A_Unified_Segment-level_Prefix_Cache_Pool_for_Fine-grained_Elastic_Long-Context_LLM_Serving.pdf) | https://arxiv.org/abs/2508.17219 |
| Prompt Cache | [readings/papers/Prompt_Cache_Modular_Attention_Reuse_for_Low-Latency_Inference.pdf](readings/papers/Prompt_Cache_Modular_Attention_Reuse_for_Low-Latency_Inference.pdf) | https://arxiv.org/abs/2311.04934 |
| CacheGen | [readings/papers/CacheGen_KV_Cache_Compression_and_Streaming_for_Fast_Large_Language_Model_Serving.pdf](readings/papers/CacheGen_KV_Cache_Compression_and_Streaming_for_Fast_Large_Language_Model_Serving.pdf) | https://arxiv.org/abs/2310.07240 |
| CacheBlend | [readings/papers/CacheBlend_Fast_Large_Language_Model_Serving_for_RAG_with_Cached_Knowledge_Fusion.pdf](readings/papers/CacheBlend_Fast_Large_Language_Model_Serving_for_RAG_with_Cached_Knowledge_Fusion.pdf) | https://arxiv.org/abs/2405.16444 |
| DroidSpeak | [readings/papers/DroidSpeak_KV_Cache_Sharing_for_Cross-LLM_Communication_and_Multi-LLM_Serving.pdf](readings/papers/DroidSpeak_KV_Cache_Sharing_for_Cross-LLM_Communication_and_Multi-LLM_Serving.pdf) | https://arxiv.org/abs/2411.02820 |
| HYPIC | [readings/papers/HYPIC_Accelerating_Hybrid-Attention_LLM_Serving_with_Position-Independent_Caching.pdf](readings/papers/HYPIC_Accelerating_Hybrid-Attention_LLM_Serving_with_Position-Independent_Caching.pdf) | https://arxiv.org/abs/2607.01299 |
| InferCept | [readings/papers/InferCept_Efficient_Intercept_Support_for_Augmented_Large_Language_Model_Inference.pdf](readings/papers/InferCept_Efficient_Intercept_Support_for_Augmented_Large_Language_Model_Inference.pdf) | https://arxiv.org/abs/2402.01869 |
| Continuum | [readings/papers/Continuum_Efficient_and_Robust_Multi-Turn_LLM_Agent_Scheduling_with_KV_Cache_Time-to-Live.pdf](readings/papers/Continuum_Efficient_and_Robust_Multi-Turn_LLM_Agent_Scheduling_with_KV_Cache_Time-to-Live.pdf) | https://arxiv.org/abs/2511.02230 |
| KVFlow | [readings/web/KVFlow_Efficient_Prefix_Caching_for_Accelerating_LLM-Based_Multi-Agent_Workflows.html](readings/web/KVFlow_Efficient_Prefix_Caching_for_Accelerating_LLM-Based_Multi-Agent_Workflows.html) | https://papers.neurips.cc/paper_files/paper/2025/hash/b7971d31a7d5eb0f1eed2f8f6f368195-Abstract-Conference.html |
| S3-FIFO | [readings/papers/FIFO_Queues_are_All_You_Need_for_Cache_Eviction.pdf](readings/papers/FIFO_Queues_are_All_You_Need_for_Cache_Eviction.pdf)（[作者官网](https://www.cs.cmu.edu/~rvinayak/papers/s3-fifo-sosp-2023-fifo-queues-are-all-you-need-for-cache-eviction.pdf)） | https://doi.org/10.1145/3600006.3613147 |
| SIEVE | [readings/web/SIEVE_is_Simpler_than_LRU_an_Efficient_Turn-Key_Eviction_Algorithm_for_Web_Caches.html](readings/web/SIEVE_is_Simpler_than_LRU_an_Efficient_Turn-Key_Eviction_Algorithm_for_Web_Caches.html) | https://www.usenix.org/conference/nsdi24/presentation/zhang-yazhuo |
| LRB | [readings/web/Learning_Relaxed_Belady_for_Content_Distribution_Network_Caching.html](readings/web/Learning_Relaxed_Belady_for_Content_Distribution_Network_Caching.html) | https://www.usenix.org/conference/nsdi20/presentation/song |
| TinyLFU | [readings/papers/TinyLFU_A_Highly_Efficient_Cache_Admission_Policy.pdf](readings/papers/TinyLFU_A_Highly_Efficient_Cache_Admission_Policy.pdf) | https://arxiv.org/abs/1512.00727 |
| RR-Evict | [readings/papers/RR-Evict_Fine-Grained_Prefix_Cache_Eviction_beyond_LRU_for_Agentic_LLM_Serving.pdf](readings/papers/RR-Evict_Fine-Grained_Prefix_Cache_Eviction_beyond_LRU_for_Agentic_LLM_Serving.pdf) | https://arxiv.org/abs/2609.32278 |
| Penelope | [readings/papers/Rethinking_KV_Cache_Eviction_for_Agentic_LLM_Serving.pdf](readings/papers/Rethinking_KV_Cache_Eviction_for_Agentic_LLM_Serving.pdf) | https://arxiv.org/abs/2611.00391 |
| CONCUR | [readings/papers/CONCUR_High-Throughput_Agentic_Batch_Inference_of_LLM_via_Congestion-Based_Concurrency_Control.pdf](readings/papers/CONCUR_High-Throughput_Agentic_Batch_Inference_of_LLM_via_Congestion-Based_Concurrency_Control.pdf) | https://arxiv.org/abs/2601.22705 |
| BASIN | [readings/papers/When_Cache_Pressure_Becomes_a_Trap_Metastability_in_Agent_Serving.pdf](readings/papers/When_Cache_Pressure_Becomes_a_Trap_Metastability_in_Agent_Serving.pdf) | https://arxiv.org/abs/2611.02543 |
| libCacheSim | [readings/web/libCacheSim_A_High_Performance_Library_for_Building_Cache_Simulators.html](readings/web/libCacheSim_A_High_Performance_Library_for_Building_Cache_Simulators.html) | https://libcachesim.com/ |
| CacheLib | [readings/web/The_CacheLib_Caching_Engine_Design_and_Experiences_at_Scale.html](readings/web/The_CacheLib_Caching_Engine_Design_and_Experiences_at_Scale.html) | https://www.usenix.org/conference/osdi20/presentation/berg |
| SpecBox | [readings/papers/SpecBox_Speculative_Sandbox_Scheduling_for_Efficient_LLM_Agent_Serving.pdf](readings/papers/SpecBox_Speculative_Sandbox_Scheduling_for_Efficient_LLM_Agent_Serving.pdf) | https://arxiv.org/abs/2607.23933 |
| Readie | [readings/papers/Readie_Low-Latency_Code_Sandboxes_for_AI_Agents.pdf](readings/papers/Readie_Low-Latency_Code_Sandboxes_for_AI_Agents.pdf) | https://arxiv.org/abs/2611.22171 |
| TenonAgent | [readings/papers/TenonAgent_Virtualizing_Execution_Residency_for_Memory-Oversubscribed_LLM_Agents.pdf](readings/papers/TenonAgent_Virtualizing_Execution_Residency_for_Memory-Oversubscribed_LLM_Agents.pdf) | https://arxiv.org/abs/2611.00051 |
| Ambar | [readings/papers/Ambar_Memory_Management_for_Agentic_AI_Sandboxes_at_Scale.pdf](readings/papers/Ambar_Memory_Management_for_Agentic_AI_Sandboxes_at_Scale.pdf) | https://arxiv.org/abs/2611.35212 |
| YoloFS | [readings/papers/Don_t_Let_AI_Agents_YOLO_Your_Files_Information_and_Control_in_Agent-Native_Filesystems.pdf](readings/papers/Don_t_Let_AI_Agents_YOLO_Your_Files_Information_and_Control_in_Agent-Native_Filesystems.pdf) | https://arxiv.org/abs/2604.13536 |
| Crab | [readings/papers/Crab_A_Semantics-Aware_Checkpoint_Restore_Runtime_for_Agent_Sandboxes.pdf](readings/papers/Crab_A_Semantics-Aware_Checkpoint_Restore_Runtime_for_Agent_Sandboxes.pdf) | https://arxiv.org/abs/2604.28138 |
| DeltaBox | [readings/papers/DeltaBox_Scaling_Stateful_AI_Agents_with_Millisecond-Level_Sandbox_Checkpoint_Rollback.pdf](readings/papers/DeltaBox_Scaling_Stateful_AI_Agents_with_Millisecond-Level_Sandbox_Checkpoint_Rollback.pdf) | https://arxiv.org/abs/2605.22781 |
| BunshinRL | [readings/papers/BunshinRL_Whole-Workspace_Forking_for_Agentic_Reinforcement_Learning_Rollouts.pdf](readings/papers/BunshinRL_Whole-Workspace_Forking_for_Agentic_Reinforcement_Learning_Rollouts.pdf) | https://arxiv.org/abs/2611.10453 |

## 作业代码

- 公开代码仓库：https://github.com/HarvardMadSys/cs2680_assignments.git（本次未能获取快照）。
- 保留已有快照：[`assignments/course-repo/`](assignments/course-repo/)，获取日期 2026-10-13。
- 固定提交：`7562690a4ad9de0d827b0f73e6ca69ea92c09cfd`（本次未更新）。
- 快照状态与版本：[`assignments/SNAPSHOT.json`](assignments/SNAPSHOT.json)。
- 网站提供的原始压缩包：[`site/assignments/assignment2.tar.gz`](site/assignments/assignment2.tar.gz)。
- 原站文件名后缀是 `.tar.gz`，实际文件内容为普通 POSIX tar；可用 `tar -xf` 解包。公开仓库快照中的 `assignment2/` 与该归档内容一致。
- 网站提供的原始作业归档：[`site/assignments/assignment3.tar.gz`](site/assignments/assignment3.tar.gz)；Source: https://cs2680.com/assignments/assignment3.tar.gz
- 网站提供的原始作业归档：[`site/assignments/assignment4.tar.gz`](site/assignments/assignment4.tar.gz)；Source: https://cs2680.com/assignments/assignment4.tar.gz
- 网站提供的原始作业归档：[`site/assignments/assignment5.tar.gz`](site/assignments/assignment5.tar.gz)；Source: https://cs2680.com/assignments/assignment5.tar.gz

## 仍受限的来源

第 11 课的 [Roofline 技术报告和 PyTorch 2 官网版](11.EfficientLLMServingBasicsII.IntroToGPUs/SOURCES.md#supplemental-primary-sources)已有本地副本。下列状态针对课程指定地址的直接下载。两篇 Medium 文章可在线查看，本地未保存正文。

- https://doi.org/10.1145/1498765.1498785 — 403 Client Error: Forbidden for url: https://dl.acm.org/doi/10.1145/1498765.1498785
- https://doi.org/10.1145/3620665.3640366 — 403 Client Error: Forbidden for url: https://dl.acm.org/doi/10.1145/3620665.3640366
- https://karpathy.medium.com/software-2-0-a64152b37c35 — 403 Client Error: Forbidden for url: https://karpathy.medium.com/software-2-0-a64152b37c35
- https://medium.com/@itamar_f/software-3-0-the-era-of-intelligent-software-development-acd3cafe6cd7 — 403 Client Error: Forbidden for url: https://medium.com/@itamar_f/software-3-0-the-era-of-intelligent-software-development-acd3cafe6cd7
- https://doi.org/10.1145/3676641.3716278 — ACM 正式版返回 HTTP 403；[第一作者](https://txxx926.github.io/#ayo)另列的 [Teola 预印本](17.EfficientAgenticSystem.RoutingAndLoadBalancing/references/Teola_Towards_End-to-End_Optimization_of_LLM-based_Applications.pdf)已归档。该 PDF 是 arXiv:2407.00326v3，未核对与会议版的全文差异。
