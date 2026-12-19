# 16. Efficient LLM serving: KV-cache optimization and model architectures

- Date: 2026-11-16
- Format: Paper discussion（论文讨论课）

## Slides

- 本节为论文讨论课；截至 2026-12-19，课程主页未提供该课的公开讲义 PDF 下载链接。阅读论文列在下方，不能当作教师讲义。

## Readings

- [MQA](readings/Fast_Transformer_Decoding_One_Write-Head_is_All_You_Need.pdf)
  - Source: https://arxiv.org/abs/1911.02150
- [GQA](readings/GQA_Training_Generalized_Multi-Query_Transformer_Models_from_Multi-Head_Checkpoints.pdf)
  - Source: https://arxiv.org/abs/2305.13245
- [MLA](readings/DeepSeek-V2_A_Strong_Economical_and_Efficient_Mixture-of-Experts_Language_Model.pdf)
  - Source: https://arxiv.org/abs/2405.04434
- [CLA](readings/Reducing_Transformer_Key-Value_Cache_Size_with_Cross-Layer_Attention.pdf)
  - Source: https://arxiv.org/abs/2405.12981
- [YOCO](readings/You_Only_Cache_Once_Decoder-Decoder_Architectures_for_Language_Models.pdf)
  - Source: https://arxiv.org/abs/2405.05254
- [SWA](readings/Mistral_7B.pdf)
  - Source: https://arxiv.org/abs/2310.06825
- [Mamba](readings/Mamba_Linear-Time_Sequence_Modeling_with_Selective_State_Spaces.pdf)
  - Source: https://arxiv.org/abs/2312.00752
- [Kimi Linear](readings/Kimi_Linear_An_Expressive_Efficient_Attention_Architecture.pdf)
  - Source: https://arxiv.org/abs/2510.26692
- [NSA](readings/Native_Sparse_Attention_Hardware-Aligned_and_Natively_Trainable_Sparse_Attention.pdf)
  - Source: https://arxiv.org/abs/2502.11089
- [MoBA](readings/MoBA_Mixture_of_Block_Attention_for_Long-Context_LLMs.pdf)
  - Source: https://arxiv.org/abs/2502.13189
- [DeepSeek-V3.2](readings/DeepSeek-V3.2_Pushing_the_Frontier_of_Open_Large_Language_Models.pdf)
  - Source: https://arxiv.org/abs/2512.02556
- [DeepSeek-V4](readings/DeepSeek-V4_Towards_Highly_Efficient_Million-Token_Context_Intelligence.pdf)
  - Source: https://arxiv.org/abs/2606.19348
- [sparse frontier](readings/The_Sparse_Frontier_Sparse_Attention_Trade-offs_in_Transformer_LLMs.pdf)
  - Source: https://arxiv.org/abs/2504.17768

## Local study notes

本地中文讲解按官网的阅读分组和讨论要求组织，原文见上方 Readings。

- [notes.zh-CN.md](notes.zh-CN.md)
- [RUN.json](examples/RUN.json)
- [kv_budget.py](examples/kv_budget.py)

## References

- [Course reading notes](../site/readings/nov-16.html)
  - Source: https://cs2680.com/readings/nov-16.html
- [Paper discussion format](../site/discussion.html)
  - Source: https://cs2680.com/discussion.html
