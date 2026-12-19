# 14. Frameworks 1: OpenHands

- Date: Thu, Oct 8
- Lecturer: Graham Neubig
- [课程录像 · 14. Lessons from Building OpenHands](https://www.youtube.com/watch?v=VAzZkT68h2Q&list=PLSN0qpDfUvTM&index=14) · Graham Neubig。时长与发布信息见[教师播放列表索引](../../syllabus-snapshots/2026-12-19/cmu/recordings.json)。

## Slides

- [Lecture 14 slides](lecture-14-openhands.pdf)
  - Source: https://www.cmu-agents.com/slides/lecture-14-openhands.pdf

## Readings

- None listed on the course website.

## References

- [OpenHands Software Agent SDK report](references/The_OpenHands_Software_Agent_SDK_A_Composable_and_Extensible_Foundation_for_Production_Agents.pdf)
  - Source: https://arxiv.org/abs/2511.03690v1

- [OpenHands Software Agent SDK](references/software-agent-sdk/README.md) · [讲义中的 9 个示例](#sdk-examples)
  - Source: https://github.com/OpenHands/software-agent-sdk/tree/69e26889401fe69157fff536e6a69049e6644cb3

- [OpenHands repository — Agent Canvas README](references/OpenHands/README.md)
  - Source: https://github.com/OpenHands/OpenHands
  - 官网给出仓库入口，未指定提交。这里保存同步时主分支的 README（`7ff6819a0cb4`），不据此判断授课当天的功能。

- [HumanEval](references/Evaluating_Large_Language_Models_Trained_on_Code.pdf)
  - Source: https://arxiv.org/abs/2107.03374

- [SWE-bench](references/SWE-bench_Can_Language_Models_Resolve_Real-World_GitHub_Issues.pdf)
  - Source: https://arxiv.org/abs/2310.06770v1

- [Introducing Devin, the first AI software engineer](https://www.youtube.com/watch?v=fjHtjT7GO1c)（2026-12-19 已核对 Cognition 发布的演示入口，未下载视频）
  - Source: https://www.youtube.com/watch?v=fjHtjT7GO1c

- OpenDevin: original callout（2026-12-19 仅取得 X 页面框架，未保存帖子正文）
  - Source: https://x.com/JustinLin610/status/1767769034186211557

- OpenDevin: early frontend demo（2026-12-19 仅取得 X 页面框架，未保存帖子正文）
  - Source: https://x.com/gneubig/status/1772735837479792761

- [SWE-agent](references/SWE-agent_Agent-Computer_Interfaces_Enable_Automated_Software_Engineering.pdf)
  - Source: https://arxiv.org/abs/2405.15793

- [OpenDevin CodeAct 1.0](references/010_OpenDevin_CodeAct_1.0.html)
  - Source: https://xwang.dev/blog/2024/opendevin-codeact-1.0-swebench/

- [Don't Sleep on Single-agent Systems](references/011_Don_t_Sleep_on_Single-agent_Systems.html)
  - Source: https://hub.openhands.dev/blog/dont-sleep-on-single-agent-systems

- [CodeR](references/CodeR_Issue_Resolving_with_Multi-Agent_and_Task_Graphs.pdf)
  - Source: https://arxiv.org/abs/2406.01304

- [MetaGPT](references/MetaGPT_Meta_Programming_for_a_Multi-Agent_Collaborative_Framework.pdf)
  - Source: https://arxiv.org/abs/2308.00352

- [OpenHands-Versa](references/Coding_Agents_with_Multimodal_Browsing_are_Generalist_Problem_Solvers.pdf)
  - Source: https://arxiv.org/abs/2506.03011v1

- [Code with Me or for Me?](references/Code_with_Me_or_for_Me_How_Increasing_AI_Automation_Transforms_Developer_Workflows.pdf)
  - Source: https://arxiv.org/abs/2507.08149v1

- [VS Code with Copilot: agent quickstart](references/016_VS_Code_with_Copilot_agent_quickstart.html)
  - Source: https://code.visualstudio.com/docs/agents/quickstart

- [Claude Code terminal demo](references/claude-code/demo.gif) · [讲义第 35 页](lecture-14-openhands.pdf#page=35)
  - Source: https://github.com/anthropics/claude-code/blob/71cdddec623889d38af14b7a489670a03186f659/demo.gif
  - 指定提交的 GIF 原件，11,002,760 字节。

- [GitHub Copilot coding agent](references/018_GitHub_Copilot_coding_agent.html)
  - Source: https://github.blog/news-insights/product-news/github-copilot-meet-the-new-coding-agent/

- [Software Factory](references/docs/openhands/usage/use-cases/software-factory.mdx) · [讲义第 41 页](lecture-14-openhands.pdf#page=41)
  - Source: https://github.com/OpenHands/docs/pull/797
  - 保存 PR #797 合并提交 `ee6033f9f8d8` 中的 MDX 原文。演示与插图见[上游文档](https://github.com/OpenHands/docs/blob/ee6033f9f8d8251d50f913d0929521f68923d6a3/openhands/usage/use-cases/software-factory.mdx)。

- [SkillRefiner: offline skill refinement](references/020_SkillRefiner_offline_skill_refinement.html)
  - Source: https://www.alphaxiv.org/abs/2610.skillrefiner-offline-skill-refinement

## SDK examples

下表按实际 PDF 页序列出讲义直接链接的源文件。SDK README 和示例均来自提交 `69e26889401f`，保留上游相对目录。第 30 页链接到远程服务示例目录，其中第 19 页点名的文件已单独收录。这里只归档选定文件，未安装 SDK 或运行模型、Docker 和外部服务。两份 README、示例、GIF 与 Software Factory 原文的完整提交、来源和 SHA-256 见 [REFERENCES.json](REFERENCES.json)。

| 讲义页 | 主题 | 原文件 |
|---|---|---|
| [14–15](lecture-14-openhands.pdf#page=14) | 模型、工具与会话 | [01_hello_world.py](references/software-agent-sdk/examples/01_standalone_sdk/01_hello_world.py) |
| [16](lecture-14-openhands.pdf#page=16) | 自定义工具 | [02_custom_tools.py](references/software-agent-sdk/examples/01_standalone_sdk/02_custom_tools.py) |
| [17](lecture-14-openhands.pdf#page=17) | 会话持久化 | [10_persistence.py](references/software-agent-sdk/examples/01_standalone_sdk/10_persistence.py) |
| [18](lecture-14-openhands.pdf#page=18) | 上下文压缩 | [14_context_condenser.py](references/software-agent-sdk/examples/01_standalone_sdk/14_context_condenser.py) |
| [19](lecture-14-openhands.pdf#page=19) | 远程执行 | [02_convo_with_docker_sandboxed_server.py](references/software-agent-sdk/examples/02_remote_agent_server/02_convo_with_docker_sandboxed_server.py) |
| [20](lecture-14-openhands.pdf#page=20) | 动作确认 | [04_confirmation_mode_example.py](references/software-agent-sdk/examples/01_standalone_sdk/04_confirmation_mode_example.py) |
| [25](lecture-14-openhands.pdf#page=25) | 技能激活 | [03_activate_skill.py](references/software-agent-sdk/examples/01_standalone_sdk/03_activate_skill.py) |
| [26](lecture-14-openhands.pdf#page=26) | MCP 工具 | [07_mcp_integration.py](references/software-agent-sdk/examples/01_standalone_sdk/07_mcp_integration.py) |
| [28](lecture-14-openhands.pdf#page=28) | 任务委派 | [25_agent_delegation.py](references/software-agent-sdk/examples/01_standalone_sdk/25_agent_delegation.py) |

<!-- BEGIN LOCAL LEARNING -->
## 中文学习讲解

- [完整课程讲解](Lecture14_OpenHands_Integrated_Notes.md)
<!-- END LOCAL LEARNING -->
