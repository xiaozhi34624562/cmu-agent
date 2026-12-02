# CMU 11-768 作业 2：数据可视化 Agent 的评测

- [官方作业说明](ASSIGNMENT.md) · [上游仓库](https://github.com/cmu-agents/assignment-2) · [固定提交](https://github.com/cmu-agents/assignment-2/tree/f609e76d2efd302b4b8babee06c5592899010b8b)
- 2026-12-02 对照上游归档核对 289 个文件，补齐上游在 2026-09-20 UTC 发布的一处配置修订。
- [生成模型部署配置](infrastructure/generation_models.py) SHA-256 为 `48e630ac6a55fd40532938f5f69dd608038d8b338771a008b3b23302f5e3a5f7`。

上游修订在 Ministral 的生成端增加 `--limit-mm-per-prompt '{"image": 0}'`。该设置将每个提示的图像输入数量限制为零，提交说明将其用于减少部署时的显存不足问题。作用对象是生成可视化轨迹的 Ministral 服务。作业要求的 Qwen 视觉验证模型仍接收最终图表与轨迹。这个区别有助于区分作业中的**被评测 Agent**和**评分器**。

本轮核对归档文件与 Python 语法，未部署 Modal 服务或运行 GPU 验证。
