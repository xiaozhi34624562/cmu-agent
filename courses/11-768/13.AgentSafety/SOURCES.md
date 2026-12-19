# 13. Safety 1: Agent Safety

- Date: Tue, Oct 6
- [课程录像 · 13. Agentic Safety](https://www.youtube.com/watch?v=Mbonnq-PUGM&list=PLSN0qpDfUvTM&index=13) · Graham Neubig。时长与发布信息见[教师播放列表索引](../../syllabus-snapshots/2026-12-19/cmu/recordings.json)。

## Slides

- [Lecture 13 slides](lecture-13-agent-safety.pdf)
  - Source: https://www.cmu-agents.com/slides/lecture-13-agent-safety.pdf

## Readings

- None listed on the course website.

## References

- OpenClaw incident report（2026-12-19 仅取得 X 页面框架，未保存帖子正文）
  - Source: https://x.com/summeryue0/status/2025774069124399363

- [PocketOS database-deletion incident](references/002_PocketOS_database-deletion_incident.html)
  - Source: https://thenewstack.io/ai-agents-credential-crisis

- [Microsoft advisory: CVE-2025-32711](references/003_Microsoft_advisory_CVE-2025-32711.html)
  - Source: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-32711

- [Cline supply-chain compromise postmortem](references/004_Cline_supply-chain_compromise_postmortem.html)
  - Source: https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm

- [Gambit Security: AI agents targeting online retailers](references/005_Gambit_Security_AI_agents_targeting_online_retailers.html)
  - Source: https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company

- [AgentDojo](references/AgentDojo_A_Dynamic_Environment_to_Evaluate_Prompt_Injection_Attacks_and_Defenses_for_LLM_Agents.pdf)
  - Source: https://arxiv.org/abs/2406.13352v3

- [ToolEmu](references/Identifying_the_Risks_of_LM_Agents_with_an_LM-Emulated_Sandbox.pdf)
  - Source: https://arxiv.org/abs/2309.15817v2

- [Introducing Docent](references/008_Introducing_Docent.html)
  - Source: https://transluce.org/docent/blog/introducing-docent

- Gray Swan Arena: Agent Red-Teaming Challenge（2026-12-19 仍返回 HTTP 429 验证页，未取得榜单）
  - Source: https://app.grayswan.ai/arena/challenge/agent-red-teaming/leaderboard

- [Security Challenges in AI Agent Deployment: Insights from a Large Scale Public Competition](references/Security_Challenges_in_AI_Agent_Deployment_Insights_from_a_Large_Scale_Public_Competition.pdf)
  - Source: https://arxiv.org/abs/2507.20526

- [Jailbreaking Black Box Large Language Models in Twenty Queries (PAIR)](references/Jailbreaking_Black_Box_Large_Language_Models_in_Twenty_Queries.pdf)
  - Source: https://arxiv.org/abs/2310.08419

- [Nemotron 3 Super technical report](references/Nemotron_3_Super_Open_Efficient_Mixture-of-Experts_Hybrid_Mamba-Transformer_Model_for_Agentic_Reasoning.pdf)
  - Source: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Super-Technical-Report.pdf

- [Docker Engine security](references/013_Docker_Engine_security.html)
  - Source: https://docs.docker.com/engine/security/

- [Modal sandbox networking and security](references/014_Modal_sandbox_networking_and_security.html)
  - Source: https://modal.com/docs/guide/sandbox-networking

- [OpenShell — Architecture](references/OpenShell/docs/about/architecture.mdx)
  - Source: https://github.com/NVIDIA/OpenShell/blob/ec49209da25be39840742df29b64ec694d159c2f/docs/about/architecture.mdx
  - [讲义第 21 页](lecture-13-agent-safety.pdf#page=21)和[第 29 页](lecture-13-agent-safety.pdf#page=29)均指向这份固定版本。已保存 MDX 原文，配图见上游页面。[来源与校验值](REFERENCES.json)

- [Modal sandboxes](references/016_Modal_sandboxes.html)
  - Source: https://modal.com/docs/guide/sandboxes

- [E2B sandbox persistence](references/017_E2B_sandbox_persistence.html)
  - Source: https://docs.e2b.dev/sandbox/persistence

- [Apptainer quick start](references/018_Apptainer_quick_start.html)
  - Source: https://apptainer.org/docs/user/main/quick_start.html

- [QEMU system emulation](references/019_QEMU_system_emulation.html)
  - Source: https://www.qemu.org/docs/master/system/introduction.html

- [E2B sandbox lifecycle](references/020_E2B_sandbox_lifecycle.html)
  - Source: https://docs.e2b.dev/sandbox

- [GitHub personal access tokens](references/021_GitHub_personal_access_tokens.html)
  - Source: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens

- [RFC 8693: OAuth 2.0 Token Exchange](references/022_RFC_8693_OAuth_2.0_Token_Exchange.html)
  - Source: https://www.rfc-editor.org/rfc/rfc8693.html

- [GitHub App installation access tokens](references/023_GitHub_App_installation_access_tokens.html)
  - Source: https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app

- [AI Control: Improving Safety Despite Intentional Subversion](references/AI_Control_Improving_Safety_Despite_Intentional_Subversion.pdf)
  - Source: https://arxiv.org/abs/2312.06942v5

- [OpenTelemetry generative AI attributes](references/025_OpenTelemetry_generative_AI_attributes.html)
  - Source: https://opentelemetry.io/docs/specs/semconv/registry/attributes/gen-ai/

- [Docent](references/026_Docent.html)
  - Source: https://transluce.org/docent

- [Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation](references/Monitoring_Reasoning_Models_for_Misbehavior_and_the_Risks_of_Promoting_Obfuscation.pdf)
  - Source: https://arxiv.org/abs/2503.11926

- [AgentHarm](references/AgentHarm_A_Benchmark_for_Measuring_Harmfulness_of_LLM_Agents.pdf)
  - Source: https://arxiv.org/abs/2410.09024

- [OpenAgentSafety](references/OpenAgentSafety_A_Comprehensive_Framework_for_Evaluating_Real-World_AI_Agent_Safety.pdf)
  - Source: https://arxiv.org/abs/2507.06134v2

- [Monitoring Monitorability](references/Monitoring_Monitorability.pdf)
  - Source: https://arxiv.org/abs/2512.18311

<!-- BEGIN LOCAL LEARNING -->
## 中文学习讲解

- [完整课程讲解](lecture-13-agent-safety-study-guide.md)
<!-- END LOCAL LEARNING -->
