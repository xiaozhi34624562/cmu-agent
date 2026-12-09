# 15. Efficient LLM serving: quantization

- Date: 2026-11-30

## Slides

- [Lecture slides](13_llm_serving_quantization.pdf)
  - Source: https://cs2680.com/slides/13_llm_serving_quantization.pdf
  - 编号说明：目录 15 是本仓库稳定编号；文件名前缀 13 是官网原始讲义编号。内容按本课日期与主题核对，保留原文件名。

## Readings

- [mixed precision](readings/Mixed_Precision_Training.pdf)
  - Source: https://arxiv.org/abs/1710.03740
- [FP8 formats](readings/FP8_Formats_for_Deep_Learning.pdf)
  - Source: https://arxiv.org/abs/2209.05433
- [HiF8](readings/Ascend_HiFloat8_Format_for_Deep_Learning.pdf)
  - Source: https://arxiv.org/abs/2409.16626
- [MX formats](readings/Microscaling_Data_Formats_for_Deep_Learning.pdf)
  - Source: https://arxiv.org/abs/2310.10537
- [INT vs FP](readings/INT_v.s._FP_A_Comprehensive_Study_of_Fine-Grained_Low-bit_Quantization_Formats.pdf)
  - Source: https://arxiv.org/abs/2510.25602
- [microscaling FP4](readings/Bridging_the_Gap_Between_Promise_and_Performance_for_Microscaling_FP4_Quantization.pdf)
  - Source: https://arxiv.org/abs/2509.23202
- [LLM.int8()](readings/LLM.int8_8-bit_Matrix_Multiplication_for_Transformers_at_Scale.pdf)
  - Source: https://arxiv.org/abs/2208.07339
- [SmoothQuant](readings/SmoothQuant_Accurate_and_Efficient_Post-Training_Quantization_for_Large_Language_Models.pdf)
  - Source: https://arxiv.org/abs/2211.10438
- [ZeroQuant](readings/ZeroQuant_Efficient_and_Affordable_Post-Training_Quantization_for_Large-Scale_Transformers.pdf)
  - Source: https://arxiv.org/abs/2206.01861
- [SpQR](readings/SpQR_A_Sparse-Quantized_Representation_for_Near-Lossless_LLM_Weight_Compression.pdf)
  - Source: https://arxiv.org/abs/2306.03078
- [GPTQ](readings/GPTQ_Accurate_Post-Training_Quantization_for_Generative_Pre-trained_Transformers.pdf)
  - Source: https://arxiv.org/abs/2210.17323
- [AWQ](readings/AWQ_Activation-aware_Weight_Quantization_for_LLM_Compression_and_Acceleration.pdf)
  - Source: https://arxiv.org/abs/2306.00978
- [OmniQuant](readings/OmniQuant_Omnidirectionally_Calibrated_Quantization_for_Large_Language_Models.pdf)
  - Source: https://arxiv.org/abs/2308.13137
- [SqueezeLLM](readings/SqueezeLLM_Dense-and-Sparse_Quantization.pdf)
  - Source: https://arxiv.org/abs/2306.07629
- [HQQ](readings/Half-Quadratic_Quantization_of_Large_Machine_Learning_Models.html)
  - Source: https://dropbox.github.io/hqq_blog/
- [HQQ+](readings/Towards_1-bit_Machine_Learning_Models.html)
  - Source: https://dropbox.github.io/1bit_blog/
- [AutoRound](readings/Optimize_Weight_Rounding_via_Signed_Gradient_Descent_for_the_Quantization_of_LLMs.pdf)
  - Source: https://arxiv.org/abs/2309.05516
- [LoRC](readings/ZeroQuant-V2_Exploring_Post-training_Quantization_in_LLMs_from_Comprehensive_Study_to_Low_Rank_Compensation.pdf)
  - Source: https://arxiv.org/abs/2303.08302
- [LQER](readings/LQER_Low-Rank_Quantization_Error_Reconstruction_for_LLMs.pdf)
  - Source: https://arxiv.org/abs/2402.02446
- [KIVI](readings/KIVI_A_Tuning-Free_Asymmetric_2bit_Quantization_for_KV_Cache.pdf)
  - Source: https://arxiv.org/abs/2402.02750
- [KVQuant](readings/KVQuant_Towards_10_Million_Context_Length_LLM_Inference_with_KV_Cache_Quantization.pdf)
  - Source: https://arxiv.org/abs/2401.18079
- [ZipCache](readings/ZipCache_Accurate_and_Efficient_KV_Cache_Quantization_with_Salient_Token_Identification.pdf)
  - Source: https://arxiv.org/abs/2405.14256
- [QServe](readings/QServe_W4A8KV4_Quantization_and_System_Co-design_for_Efficient_LLM_Serving.pdf)
  - Source: https://arxiv.org/abs/2405.04532
- [Atom](readings/Atom_Low-Bit_Quantization_for_Efficient_and_Accurate_LLM_Serving.pdf)
  - Source: https://arxiv.org/abs/2310.19102
- [SageAttention3](readings/SageAttention3_Microscaling_FP4_Attention_for_Inference_and_An_Exploration_of_8-Bit_Training.pdf)
  - Source: https://arxiv.org/abs/2505.11594
- [Tilus](readings/Tilus_A_Tile-Level_GPGPU_Programming_Language_for_Low-Precision_Computation.pdf)
  - Source: https://arxiv.org/abs/2504.12984
- [GGUF](readings/GGUF_file_format_specification.html)
  - Source: https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
- [QLoRA](readings/QLoRA_Efficient_Finetuning_of_Quantized_LLMs.pdf)
  - Source: https://arxiv.org/abs/2305.14314
- [PV-Tuning](readings/PV-Tuning_Beyond_Straight-Through_Estimation_for_Extreme_LLM_Compression.pdf)
  - Source: https://arxiv.org/abs/2405.14852
- [DeepSeek-V3 FP8 training](readings/DeepSeek-V3_Technical_Report.pdf)
  - Source: https://arxiv.org/abs/2412.19437
- [Smooth-SwiGLU](readings/Scaling_FP8_training_to_trillion-token_LLMs.pdf)
  - Source: https://arxiv.org/abs/2409.12517
- [Nemotron 3 Super](readings/Nemotron_3_Super_Open_Efficient_Mixture-of-Experts_Hybrid_Mamba-Transformer_Model_for_Agentic_Reasoning.pdf)
  - Source: https://arxiv.org/abs/2604.12374
- [BitNet b1.58](readings/The_Era_of_1-bit_LLMs_All_Large_Language_Models_are_in_1.58_Bits.pdf)
  - Source: https://arxiv.org/abs/2402.17764
- [BitNet b1.58 2B4T](readings/BitNet_b1.58_2B4T_Technical_Report.pdf)
  - Source: https://arxiv.org/abs/2504.12285
- [ParetoQ](readings/ParetoQ_Improving_Scaling_Laws_in_Extremely_Low-bit_LLM_Quantization.pdf)
  - Source: https://arxiv.org/abs/2502.02631
- [Quartet](readings/Quartet_Native_FP4_Training_Can_Be_Optimal_for_Large_Language_Models.pdf)
  - Source: https://arxiv.org/abs/2505.14669
- [NVFP4 pretraining](readings/Pretraining_Large_Language_Models_with_NVFP4.pdf)
  - Source: https://arxiv.org/abs/2509.25149
- [stable FP4 training](readings/Stable_FP4_Training_via_Transposition-Invariant_Block_Quantization.pdf)
  - Source: https://arxiv.org/abs/2607.24953
- [reliability scaling](readings/Reliability_Scaling_Laws_for_Quantized_Large_Language_Models.pdf)
  - Source: https://arxiv.org/abs/2607.10855
- [silent failures](readings/Silent_Failures_in_Quantized_LLM_Reasoning_A_Taxonomy-Based_Analysis_of_Hollow_Convergence_and_Failure_Mode_Shifts.pdf)
  - Source: https://arxiv.org/abs/2607.09999
- [QuIP#](readings/QuIPSharp_Even_Better_LLM_Quantization_with_Hadamard_Incoherence_and_Lattice_Codebooks.pdf)
  - Source: https://arxiv.org/abs/2402.04396
- [QuaRot](readings/QuaRot_Outlier-Free_4-Bit_Inference_in_Rotated_LLMs.pdf)
  - Source: https://arxiv.org/abs/2404.00456
- [SpinQuant](readings/SpinQuant_LLM_Quantization_with_Learned_Rotations.pdf)
  - Source: https://arxiv.org/abs/2405.16406
- [block rotation MXFP4](readings/Block_Rotation_is_All_You_Need_for_MXFP4_Quantization.pdf)
  - Source: https://arxiv.org/abs/2511.04214
- [HIGGS](readings/Pushing_the_Limits_of_Large_Language_Model_Quantization_via_the_Linearity_Theorem.pdf)
  - Source: https://arxiv.org/abs/2411.17525
- [SparseGPT](readings/SparseGPT_Massive_Language_Models_Can_be_Accurately_Pruned_in_One-Shot.pdf)
  - Source: https://arxiv.org/abs/2301.00774
- [Wanda](readings/A_Simple_and_Effective_Pruning_Approach_for_Large_Language_Models.pdf)
  - Source: https://arxiv.org/abs/2306.11695
- [LLM-Pruner](readings/LLM-Pruner_On_the_Structural_Pruning_of_Large_Language_Models.pdf)
  - Source: https://arxiv.org/abs/2305.11627
- [ProxSparse](readings/ProxSparse_Regularized_Learning_of_Semi-Structured_Sparsity_Masks_for_Pretrained_LLMs.pdf)
  - Source: https://arxiv.org/abs/2502.00258
- [beyond FLOPs](readings/Beyond_FLOPs_Benchmarking_Real_Inference_Acceleration_of_LLM_Pruning_under_a_GEMM-Centric_Taxonomy.pdf)
  - Source: https://arxiv.org/abs/2606.09080

## Local study notes

以下为本地中文学习笔记，文件名保留现有名称；教师原始讲义见上方 Slides。

- [notes.zh-CN.md](notes.zh-CN.md)

## References

- [Course reading notes](../site/readings/nov-30.html)
  - Source: https://cs2680.com/readings/nov-30.html
