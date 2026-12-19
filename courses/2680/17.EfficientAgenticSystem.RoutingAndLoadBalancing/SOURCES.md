# 17. Systems for agents: routing, scheduling, prefix caching, and sandboxes

- Date: 2026-12-02

## Slides

- [Lecture slides](14_agent_serving.pdf)
  - Source: https://cs2680.com/slides/14_agent_serving.pdf
  - 编号说明：目录 17 是本仓库稳定编号；文件名前缀 14 是官网原始讲义编号。内容按本课日期与主题核对，保留原文件名。

## Readings

- [Preble](readings/Preble_Efficient_Distributed_Prompt_Scheduling_for_LLM_Serving.pdf)
  - Source: https://arxiv.org/abs/2407.00023
- [Llumnix](readings/Llumnix_Dynamic_Scheduling_for_Large_Language_Model_Serving.pdf)
  - Source: https://arxiv.org/abs/2406.03243
- [DualMap](readings/DualMap_Enabling_Both_Cache_Affinity_and_Load_Balancing_for_Distributed_LLM_Serving.pdf)
  - Source: https://arxiv.org/abs/2602.06502
- [LMetric](readings/Simple_Is_Better_Multiplication_May_Be_All_You_Need_for_LLM_Request_Scheduling.html)
  - Source: https://www.usenix.org/conference/osdi26/presentation/zhang-dingyan
- [SMetric](readings/SMetric_Rethink_LLM_Scheduling_for_Serving_Agents_with_Balanced_Session-centric_Scheduling.pdf)
  - Source: https://arxiv.org/abs/2607.08565
- [PPD](readings/Not_All_Prefills_Are_Equal_PPD_Disaggregation_for_Multi-turn_LLM_Serving.pdf)
  - Source: https://arxiv.org/abs/2603.13358
- [RouteLLM](readings/RouteLLM_Learning_to_Route_LLMs_with_Preference_Data.pdf)
  - Source: https://arxiv.org/abs/2406.18665
- [Hybrid LLM](readings/Hybrid_LLM_Cost-Efficient_and_Quality-Aware_Query_Routing.pdf)
  - Source: https://arxiv.org/abs/2404.14618
- [AutoMix](readings/AutoMix_Automatically_Mixing_Language_Models.pdf)
  - Source: https://arxiv.org/abs/2310.12963
- [RouterBench](readings/RouterBench_A_Benchmark_for_Multi-LLM_Routing_System.pdf)
  - Source: https://arxiv.org/abs/2403.12031
- [agentic AI workloads](readings/Agentic_AI_Workload_Characteristics.pdf)
  - Source: https://arxiv.org/abs/2605.26297
- [agentic workload characterization](readings/From_LLM_Inference_to_Agentic_Workloads_Characterization_and_Implications_for_Serving_Systems.pdf)
  - Source: https://arxiv.org/abs/2608.15127
- [TraceLab](readings/TraceLab_Characterizing_Coding_Agent_Workloads_for_LLM_Serving.pdf)
  - Source: https://arxiv.org/abs/2606.30560
- [CacheWise](readings/CacheWise_Understanding_Workloads_and_Optimizing_KVCache_Management_for_Efficiently_Serving_LLM_Coding_Agents.pdf)
  - Source: https://arxiv.org/abs/2606.16824
- [FreeInference Agentic Dataset](readings/FreeInference_Agentic_Dataset.html)
  - Source: https://trace.agentic-system.org/
- [architectural implications](readings/Architectural_Implications_of_Agentic_AI_Workflows.pdf)
  - Source: https://arxiv.org/abs/2608.04458
- [XPerf](readings/Benchmarking_LLM_Serving_Systems_for_Agentic_AI_Workloads_with_XPerf.pdf)
  - Source: https://arxiv.org/abs/2608.20370
- [when does disaggregation pay](readings/When_Does_Disaggregation_Pay_Simulating_Prefill_Decode_Attention_FFN_Specialization_for_Agentic_LLM_Inference.pdf)
  - Source: https://arxiv.org/abs/2608.03741
- [compound AI systems](readings/The_Shift_from_Models_to_Compound_AI_Systems.html)
  - Source: https://bair.berkeley.edu/blog/2024/02/18/compound-ai-systems/
- [Parrot](readings/Parrot_Efficient_Serving_of_LLM-based_Applications_with_Semantic_Variable.html)
  - Source: https://www.usenix.org/conference/osdi24/presentation/lin-chaofan
- [Pythia](readings/Pythia_Exploiting_Workflow_Predictability_for_Efficient_Agent-Native_LLM_Serving.pdf)
  - Source: https://arxiv.org/abs/2604.25899
- [workflow-aware serving](readings/Serving_Agentic_Workflows_with_a_Physical-Plan_Compiler_and_Adaptive_Runtime.pdf)
  - Source: https://arxiv.org/abs/2607.02942
- [software-defined agentic serving](readings/Software-Defined_Agentic_Serving.pdf)
  - Source: https://arxiv.org/abs/2601.03197
- [Pie](readings/Pie_A_Programmable_Serving_System_for_Emerging_LLM_Applications.pdf)
  - Source: https://arxiv.org/abs/2510.24051
- [Nalar](readings/Nalar_Workflow-Aware_Management_of_Agentic_Applications.pdf)
  - Source: https://arxiv.org/abs/2601.05109
- [Murakkab](readings/Murakkab_Resource-Efficient_Agentic_Workflow_Orchestration_in_Cloud_Platforms.html)
  - Source: https://www.usenix.org/conference/osdi26/presentation/chaudhry
- [Agentix](readings/Agentix_An_Efficient_Serving_Engine_for_LLM_Agents_as_General_Programs.html)
  - Source: https://www.usenix.org/conference/nsdi26/presentation/luo
- [SAGA](readings/SAGA_Workflow-Atomic_Scheduling_for_AI_Agent_Inference_on_GPU_Clusters.pdf)
  - Source: https://arxiv.org/abs/2605.00528
- [observation not prediction](readings/Observation_Not_Prediction_Conversation-Level_Disaggregated_Scheduling_for_Agentic_Serving.pdf)
  - Source: https://arxiv.org/abs/2606.01839
- [Kairos](readings/Kairos_Low-latency_Multi-Agent_Serving_with_Shared_LLMs_and_Excessive_Loads_in_the_Public_Cloud.pdf)
  - Source: https://arxiv.org/abs/2508.06948
- [Maestro](readings/Maestro_Workload-Aware_Cross-Cluster_Scheduling_for_LLM-Based_Multi-Agent_Systems.pdf)
  - Source: https://arxiv.org/abs/2606.12950
- [ThunderAgent](readings/ThunderAgent_A_Simple_Fast_and_Program-Aware_Agentic_Inference_System.pdf)
  - Source: https://arxiv.org/abs/2602.13692
- [PASTE](readings/Parallelizing_Tool_Execution_and_LLM_Generation_for_Low-Latency_Agent_Serving.pdf)
  - Source: https://arxiv.org/abs/2603.18897
- [agentic batch query optimization](readings/Batch_Query_Processing_and_Optimization_for_Agentic_Workflows.pdf)
  - Source: https://arxiv.org/abs/2509.02121
- Ayo (formerly Teola) — [online source](https://doi.org/10.1145/3676641.3716278)
  - Source: https://doi.org/10.1145/3676641.3716278
  - [作者预印本](references/Teola_Towards_End-to-End_Optimization_of_LLM-based_Applications.pdf)，会议版正文仍未取得。
- [Helium](readings/Efficient_LLM_Serving_for_Agentic_Workflows_A_Data_Systems_Perspective.pdf)
  - Source: https://arxiv.org/abs/2603.16104
- [HexAGenT](readings/HexAGenT_Efficient_Agentic_LLM_Serving_via_Workflow-_and_Heterogeneity-Aware_Scheduling.pdf)
  - Source: https://arxiv.org/abs/2605.16637
- [rollout infrastructure tax](readings/The_Rollout_Infrastructure_Tax_in_Coding-Agent_Reinforcement_Learning.pdf)
  - Source: https://arxiv.org/abs/2607.01415
- [TideRL](readings/TideRL_Boosting_Agentic_RL_Goodput_with_Readiness-Aware_Scheduling.pdf)
  - Source: https://arxiv.org/abs/2608.10402
- [Libra](readings/Libra_Efficient_Resource_Management_for_Agentic_RL_Post-Training.pdf)
  - Source: https://arxiv.org/abs/2606.03077
- [MISA-T](readings/Scheduling_Mixed_RL_Rollouts_Beyond_Prefix_Locality.pdf)
  - Source: https://arxiv.org/abs/2608.11152
- [SGLang / RadixAttention](readings/SGLang_Efficient_Execution_of_Structured_Language_Model_Programs.pdf)
  - Source: https://arxiv.org/abs/2312.07104
- [CachedAttention](readings/Cost-Efficient_Large_Language_Model_Serving_for_Multi-turn_Conversations_with_CachedAttention.pdf)
  - Source: https://arxiv.org/abs/2403.19708
- [Marconi](readings/Marconi_Prefix_Caching_for_the_Era_of_Hybrid_LLMs.pdf)
  - Source: https://arxiv.org/abs/2411.19379
- [LPC](readings/Learned_Prefix_Caching_for_Efficient_LLM_Inference.pdf)
  - Source: https://openreview.net/forum?id=Vj48eXaQDM
  - [正文来源](https://proceedings.neurips.cc/paper_files/paper/2025/file/414f642a1ea9350006669774cba9bcd4-Paper-Conference.pdf)
- [Mooncake](readings/Mooncake_A_KVCache-centric_Disaggregated_Architecture_for_LLM_Serving.pdf)
  - Source: https://arxiv.org/abs/2407.00079
- [MemServe](readings/MemServe_Flexible_Mem_Pool_for_Building_Disaggregated_LLM_Serving_with_Caching.pdf)
  - Source: https://arxiv.org/abs/2406.17565
- [LMCache](readings/LMCache_An_Efficient_KV_Cache_Layer_for_Enterprise-Scale_LLM_Inference.pdf)
  - Source: https://arxiv.org/abs/2510.09665
- [TokenLake](readings/TokenLake_A_Unified_Segment-level_Prefix_Cache_Pool_for_Fine-grained_Elastic_Long-Context_LLM_Serving.pdf)
  - Source: https://arxiv.org/abs/2508.17219
- [Prompt Cache](readings/Prompt_Cache_Modular_Attention_Reuse_for_Low-Latency_Inference.pdf)
  - Source: https://arxiv.org/abs/2311.04934
- [CacheGen](readings/CacheGen_KV_Cache_Compression_and_Streaming_for_Fast_Large_Language_Model_Serving.pdf)
  - Source: https://arxiv.org/abs/2310.07240
- [CacheBlend](readings/CacheBlend_Fast_Large_Language_Model_Serving_for_RAG_with_Cached_Knowledge_Fusion.pdf)
  - Source: https://arxiv.org/abs/2405.16444
- [DroidSpeak](readings/DroidSpeak_KV_Cache_Sharing_for_Cross-LLM_Communication_and_Multi-LLM_Serving.pdf)
  - Source: https://arxiv.org/abs/2411.02820
- [HYPIC](readings/HYPIC_Accelerating_Hybrid-Attention_LLM_Serving_with_Position-Independent_Caching.pdf)
  - Source: https://arxiv.org/abs/2607.01299
- [InferCept](readings/InferCept_Efficient_Intercept_Support_for_Augmented_Large_Language_Model_Inference.pdf)
  - Source: https://arxiv.org/abs/2402.01869
- [Continuum](readings/Continuum_Efficient_and_Robust_Multi-Turn_LLM_Agent_Scheduling_with_KV_Cache_Time-to-Live.pdf)
  - Source: https://arxiv.org/abs/2511.02230
- [KVFlow](readings/KVFlow_Efficient_Prefix_Caching_for_Accelerating_LLM-Based_Multi-Agent_Workflows.html)
  - Source: https://papers.neurips.cc/paper_files/paper/2025/hash/b7971d31a7d5eb0f1eed2f8f6f368195-Abstract-Conference.html
- [S3-FIFO](readings/FIFO_Queues_are_All_You_Need_for_Cache_Eviction.pdf)
  - Source: https://doi.org/10.1145/3600006.3613147
- [SIEVE](readings/SIEVE_is_Simpler_than_LRU_an_Efficient_Turn-Key_Eviction_Algorithm_for_Web_Caches.html)
  - Source: https://www.usenix.org/conference/nsdi24/presentation/zhang-yazhuo
- [LRB](readings/Learning_Relaxed_Belady_for_Content_Distribution_Network_Caching.html)
  - Source: https://www.usenix.org/conference/nsdi20/presentation/song
- [TinyLFU](readings/TinyLFU_A_Highly_Efficient_Cache_Admission_Policy.pdf)
  - Source: https://arxiv.org/abs/1512.00727
- [When Fancy Eviction Fails](readings/When_Fancy_Eviction_Fails_Rethinking_Cache_Replacement_For_LLM_Prefix_Reuse.pdf)
  - Source: https://arxiv.org/abs/2609.28870
- [RR-Evict](readings/RR-Evict_Fine-Grained_Prefix_Cache_Eviction_beyond_LRU_for_Agentic_LLM_Serving.pdf)
  - Source: https://arxiv.org/abs/2609.32278
- [Penelope](readings/Rethinking_KV_Cache_Eviction_for_Agentic_LLM_Serving.pdf)
  - Source: https://arxiv.org/abs/2611.00391
- [CONCUR](readings/CONCUR_High-Throughput_Agentic_Batch_Inference_of_LLM_via_Congestion-Based_Concurrency_Control.pdf)
  - Source: https://arxiv.org/abs/2601.22705
- [BASIN](readings/When_Cache_Pressure_Becomes_a_Trap_Metastability_in_Agent_Serving.pdf)
  - Source: https://arxiv.org/abs/2611.02543
- [libCacheSim](readings/libCacheSim_A_High_Performance_Library_for_Building_Cache_Simulators.html)
  - Source: https://libcachesim.com/
- [CacheLib](readings/The_CacheLib_Caching_Engine_Design_and_Experiences_at_Scale.html)
  - Source: https://www.usenix.org/conference/osdi20/presentation/berg
- [SpecBox](readings/SpecBox_Speculative_Sandbox_Scheduling_for_Efficient_LLM_Agent_Serving.pdf)
  - Source: https://arxiv.org/abs/2607.23933
- [Readie](readings/Readie_Low-Latency_Code_Sandboxes_for_AI_Agents.pdf)
  - Source: https://arxiv.org/abs/2611.22171
- [TenonAgent](readings/TenonAgent_Virtualizing_Execution_Residency_for_Memory-Oversubscribed_LLM_Agents.pdf)
  - Source: https://arxiv.org/abs/2611.00051
- [Ambar](readings/Ambar_Memory_Management_for_Agentic_AI_Sandboxes_at_Scale.pdf)
  - Source: https://arxiv.org/abs/2611.35212
- [YoloFS](readings/Don_t_Let_AI_Agents_YOLO_Your_Files_Information_and_Control_in_Agent-Native_Filesystems.pdf)
  - Source: https://arxiv.org/abs/2604.13536
- [Crab](readings/Crab_A_Semantics-Aware_Checkpoint_Restore_Runtime_for_Agent_Sandboxes.pdf)
  - Source: https://arxiv.org/abs/2604.28138
- [DeltaBox](readings/DeltaBox_Scaling_Stateful_AI_Agents_with_Millisecond-Level_Sandbox_Checkpoint_Rollback.pdf)
  - Source: https://arxiv.org/abs/2605.22781
- [BunshinRL](readings/BunshinRL_Whole-Workspace_Forking_for_Agentic_Reinforcement_Learning_Rollouts.pdf)
  - Source: https://arxiv.org/abs/2611.10453

历史[浏览器验证页](readings/LPC_-_browser_verification_-_reading_body_unavailable.html)仅作获取记录，不计为阅读正文。

## Local study notes

以下为本地中文学习笔记，文件名保留现有名称；教师原始讲义见上方 Slides。

- [notes.zh-CN.md](notes.zh-CN.md)

## References

- [Course reading notes](../site/readings/dec-02.html)
  - Source: https://cs2680.com/readings/dec-02.html

## Supplemental primary sources

以下为中文讲解补充的一手资料；与上方官网指定 Readings 分开登记。版本、获取状态与校验值见 [REFERENCES.json](REFERENCES.json)。

- [Simple Is Better: Multiplication May Be All You Need for LLM Request Scheduling](references/Simple_Is_Better_Multiplication_May_Be_All_You_Need_for_LLM_Request_Scheduling.pdf)
  - Source: https://www.usenix.org/system/files/osdi26-zhang-dingyan.pdf
- [Agentix: An Efficient Serving Engine for LLM Agents as General Programs](references/Agentix_An_Efficient_Serving_Engine_for_LLM_Agents_as_General_Programs.pdf)
  - Source: https://www.usenix.org/system/files/nsdi26-luo.pdf
- [Parrot: Efficient Serving of LLM-based Applications with Semantic Variable](references/Parrot_Efficient_Serving_of_LLM-based_Applications_with_Semantic_Variable.pdf)
  - Source: https://www.usenix.org/system/files/osdi24-lin-chaofan.pdf
- [Teola: Towards End-to-End Optimization of LLM-based Applications](references/Teola_Towards_End-to-End_Optimization_of_LLM-based_Applications.pdf)
  - Source: https://arxiv.org/pdf/2407.00326v3
