Reading additional input from stdin...
2026-12-10T21:11:05.494486Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.cc-switch\skills\skill-distill\templates\student-skill\SKILL.md: invalid YAML: name: invalid type: map, expected a string at line 1 column 7
2026-12-10T21:11:05.495109Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.agents\skills\skill-distill\templates\student-skill\SKILL.md: invalid YAML: name: invalid type: map, expected a string at line 1 column 7
2026-12-10T21:11:05.495124Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.codex\plugins\cache\claude-plugins-official\windsor-ai\1.0.0\skills\business-data\SKILL.md: missing field `description`
WARNING: This thread is configured to ask a human for approval. `codex exec` runs non-interactively and immediately rejects approval requests it receives.
- To review requests yourself, run this turn from the TUI.
- To change the thread's saved reviewer, pass `--config 'approvals_reviewer="auto_review"'` to `codex exec resume`.
- To disable approval prompts for this and future turns, pass `--config 'approval_policy="never"'` to `codex exec resume`.
OpenAI Codex v0.174.0
--------
workdir: C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
model: gpt-6.2-sol
provider: openai
approval: on-request
sandbox: read-only
reasoning effort: medium
reasoning summaries: none
session id: 01a261cb-4371-7b31-958f-49cf68eafb8f
--------
user
You are the independent reviewer in this repository's Claude-Codex protocol (Codex plans and reviews; Claude implements). Review, read-only, the newly written planning set: docs/AUDIT-2026-12-10.md, docs/MIGRATION-PLAN-2026-12-10.md, docs/SCORECARD-2026-12-10.md, docs/RESEARCH-REGISTER-2026-12-10.md. Verify their factual claims against the actual source (pipelines/blender_kie, dashboard, workflows). Do not edit files. Do not run paid providers or network calls. Check specifically: (1) every audit finding is supported by the cited file:line and nothing important is missing; (2) the migration plan's sequencing is safe for the existing financial ledger, preflight, hash-binding and resume guarantees, and whether any phase could weaken them; (3) the scorecard is honest and its weights defensible; (4) the research register's verdicts are appropriately qualified; (5) whether the KIE seedance-2-mini 4-15s constraint finding is correctly scoped; (6) gaps between the plan and the mission requirements (cinematic IR, reference engine, provider independence, semantic QA, dashboard, n8n, benchmark). End with exactly one verdict line: 'VERDICT: APPROVED' or 'VERDICT: REVISE', then a numbered findings list with severity P0/P1/P2, evidence, and required change. Be adversarial; do not praise.
warning: `[features].multi_agent` is deprecated. It still controls the V1 fallback. `[agents].enabled = false` disables subagent tools even when the model selects a subagent version, unless `[features].multi_agent_v2` is enabled.
warning: Codex is ignoring 1 unrecognized configuration setting. Check for typos or deprecated settings.
  user (C:\Users\Y.CHEHBOUB\.codex\config.toml): `persistent_instructions` is ignored.
warning: `[features].multi_agent` is deprecated. It still controls the V1 fallback. `[agents].enabled = false` disables subagent tools even when the model selects a subagent version, unless `[features].multi_agent_v2` is enabled.
warning: Codex is ignoring 1 unrecognized configuration setting. Check for typos or deprecated settings.
  user (C:\Users\Y.CHEHBOUB\.codex\config.toml): `persistent_instructions` is ignored.
warning: failed to parse plugin hooks config C:\Users\Y.CHEHBOUB\.codex\plugins\cache\claude-plugins-official\claude-security\0.13.1\hooks\hooks.json: unknown field `modules`, expected `description` or `hooks` at line 3 column 11
warning: failed to parse plugin hooks config C:\Users\Y.CHEHBOUB\.codex\plugins\cache\fast-jev-compaction\fast-jev-compaction\0.3.0\hooks\hooks.json: unknown field `modules`, expected `description` or `hooks` at line 2 column 11
warning: clamping SessionEnd hook timeout to 3s in C:\Users\Y.CHEHBOUB\.codex\plugins\cache\openai-codex\codex\1.0.6\hooks\hooks.json
warning: clamping SessionEnd hook timeout to 3s in C:\Users\Y.CHEHBOUB\.codex\plugins\cache\claude-plugins-official\vercel\0.56.0\hooks\hooks.json
warning: Configured service tier `priority` is not advertised as supported for model `gpt-6.2-sol` and will be omitted from requests.
2026-12-10T21:11:08.197912Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.airwallex.com/.well-known/oauth-protected-resource/mcp/\"" })
2026-12-10T21:11:08.198938Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-agentos" reason="authentication required; sign in to the MCP server"
2026-12-10T21:11:08.204940Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.postman.com/.well-known/oauth-protected-resource/mcp\"" })
2026-12-10T21:11:08.205133Z  WARN codex_mcp_startup: MCP server unavailable server_name="postman-mcp" reason="authentication required; sign in to the MCP server"
2026-12-10T21:11:08.211345Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.sandbox.airwallex.com/.well-known/oauth-protected-resource/developer/\"" })
2026-12-10T21:11:08.211497Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-dev" reason="authentication required; sign in to the MCP server"
2026-12-10T21:11:08.247364Z  WARN codex_mcp_startup: MCP server unavailable server_name="composio" reason="startup still pending; omitted from this turn"
2026-12-10T21:11:08.247428Z  WARN codex_mcp_startup: MCP server unavailable server_name="windsor-ai" reason="startup still pending; omitted from this turn"
2026-12-10T21:11:08.247436Z  WARN codex_mcp_startup: MCP server unavailable server_name="exa" reason="startup still pending; omitted from this turn"
2026-12-10T21:11:08.247446Z  WARN codex_mcp_startup: MCP server unavailable server_name="huggingface-skills" reason="startup still pending; omitted from this turn"
2026-12-10T21:11:08.247453Z  WARN codex_mcp_startup: MCP server unavailable server_name="vercel" reason="startup still pending; omitted from this turn"
2026-12-10T21:11:08.277721Z  WARN codex_mcp_startup: MCP server unavailable server_name="atlassian" reason="startup still pending; omitted from this turn"
2026-12-10T21:11:08.278062Z  WARN codex_mcp_startup: MCP server unavailable server_name="context7" reason="startup still pending; omitted from this turn"
2026-12-10T21:11:08.602352Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer scope=\"create delete\", resource_metadata=\"https://mcp.windsor.ai/.well-known/oauth-protected-resource\"" })
2026-12-10T21:11:08.650800Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.exa.ai/.well-known/oauth-protected-resource/mcp\", scope=\"mcp:tools\"" })
2026-12-10T21:11:10.777039Z ERROR codex_memories_write::phase2: Phase 2 no changes
warning: Exceeded skills context budget. All skill descriptions were removed and 1728 additional skills were not included in the model-visible skills list.
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart Failed
hook: SessionStart Completed
hook: SessionStart Failed
hook: SessionStart Completed
hook: SessionStart Completed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Completed
hook: SessionStart Completed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Completed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Failed
hook: UserPromptSubmit
hook: UserPromptSubmit
hook: UserPromptSubmit
hook: UserPromptSubmit
hook: UserPromptSubmit
hook: UserPromptSubmit
hook: UserPromptSubmit
hook: UserPromptSubmit Completed
hook: UserPromptSubmit Failed
hook: UserPromptSubmit Failed
hook: UserPromptSubmit Completed
hook: UserPromptSubmit Failed
hook: UserPromptSubmit Failed
hook: UserPromptSubmit Failed
codex
I’m applying the repository’s ticket-collaboration skill to this read-only review. I’ll trace the planning claims to local source and check the migration order against the current paid-render safeguards.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'git status --short; rg --files docs pipelines/blender_kie dashboard workflows tasks' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'FFPmeg-n8n|JANCTION' C:/Users/Y.CHEHBOUB/.codex/memories/MEMORY.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-Content .claude/skills/ticket-collaboration/SKILL.md' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 917ms:
122:# Task Group: FFPmeg-n8n Blender-KIE 8-minute video pipeline review
124:applies_to: cwd=C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n; reuse_rule=Findings describe reviewed HEAD 6aa999ca5c1f67b8d6bbbc94705743175f96ff10 in November 2026; recheck current source and review history before assuming they remain open.
130:- rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md (cwd=\\?\C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n, rollout_path=C:\Users\Y.CHEHBOUB\.codex\sessions\2026\11\28\rollout-2026-11-28T03-30-41-01a21ffd-8f7a-7753-aef9-f71280916590.jsonl, updated_at=2026-11-29T00:23:30+00:00, thread_id=01a21ffd-8f7a-7753-aef9-f71280916590)
134:- Blender-KIE, pipelines/blender_kie/long_pipeline.py, Kodak, series.json, REVISE, Windows locking, previz provenance, KIE retry, JANCTION, unittest
140:- rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md (cwd=\\?\C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n, rollout_path=C:\Users\Y.CHEHBOUB\.codex\sessions\2026\11\28\rollout-2026-11-28T03-30-41-01a21ffd-8f7a-7753-aef9-f71280916590.jsonl, updated_at=2026-11-29T00:23:30+00:00, thread_id=01a21ffd-8f7a-7753-aef9-f71280916590)
154:- Static findings include Windows lock acquire/release offsets differing, previz reuse without hash/provider provenance, KIE retry stranded after a crash, resume preflight undercounting committed spending and pending retries, absent JANCTION retry and provisional accounting, and consolidated reporting only after successful assembly. The report also covers UNC offline validation, audio-analysis errors, media URL boundaries and an unsupported historical claim. Inspect the actual report and current code before reuse. [Task 1]

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 1405ms:
---
name: ticket-collaboration
description: Keep one attributed Claude/Codex record for ticket work, with fixed roles, evidence, verification and next owner. Use when work is continued between Claude Code and Codex.
when_to_use: A ticket is handed between Claude and Codex, a plan needs independent review, or a previous task record must be resumed.
---

# Ticket collaboration

Claude and Codex share one append-only record per subject so a later turn can resume the same
discussion instead of restarting it.

## File

- Reuse the subject's existing conversation under `tasks/`.
- Create `tasks/<TICKET-KEY>/claude-codex.md` only when none exists.
- Never rewrite another author's entry.

## Roles

| Provider | Owns |
|---|---|
| Claude Code | Requirements, implementation, tests, verification evidence |
| Codex | Planning when the workflow starts on its side, architecture review, independent review, risk findings |

Do not silently swap roles. Codex may propose patches during review but does not take over
implementation without explicit authorization.

## Entry format

Append one section per contribution with:

- Author and role (real author, never inferred).
- Objective and relevant context.
- Evidence inspected (files, commands, outputs).
- Decision, finding, or change.
- Reasoning and tradeoffs.
- Verification status (what ran, what passed, what did not).
- Blockers and next owner.

Distinguish facts verified in the current environment from historical conclusions. Keep the
record short; it is a handoff, not a transcript.

hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
 succeeded in 11978ms:
git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
spelling of the name, or if a path was included, verify that the path is correct and try again.
At line:2 char:1
+ git status --short; rg --files docs pipelines/blender_kie dashboard w ...
+ ~~~
    + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
 
tasks\todo.md
tasks\plan.md
tasks\jev-node-decisions-2026-11-28.csv
tasks\jev-model-scores-2026-11-28.csv
tasks\imagevideo2026-zero-cost-review.md
workflows\YoutubeRepost.json
workflows\Veo3longVideos.json
workflows\TelegramBot.json
workflows\StorySeries_Generator.json
workflows\sora2_setup.md
workflows\sora2.json
workflows\nanobananHailu.json
workflows\imagevideo2026.json
workflows\FFPmeg_practice.json
workflows\evolution_video.json
docs\YOUTUBE-NICHE-RANKING-2026-11-28.md
docs\YOUTUBE-CLAUDE-VIDEO-WORKFLOWS-2026-11-28.md
docs\YOUTUBE-3D-ANIMATION-PLAYLIST-2026-11-28.md
docs\WORKFLOW-DECISIONS-2026-11-28.md
docs\VIDEO_INTELLIGENCE_PACKAGE.md
docs\SHORT-PIPELINE-DASHBOARD-BRIEF.md
docs\SHORT-FORMAT-PROPOSAL.md
docs\SCORECARD-2026-12-10.md
docs\SCALE-10X60S-2026-11-28.md
docs\RESEARCH-REGISTER-2026-12-10.md
docs\RESEARCH-INDEX.md
docs\PIPELINE-WORKFLOW.md
docs\pipeline-workflow.html
docs\NO-LAPTOP-VIDEO-PIPELINES-2026-11-28.md
docs\MIGRATION-PLAN-2026-12-10.md
docs\MAGI2-VS-SEEDANCE-2026-11-28.md
docs\LONG-FORM-VIDEO-RESEARCH-2026-11-28.md
docs\jev-video-models-2026-12-04.csv
docs\JEV-VIDEO-MODEL-SCORE-2026-12-04.md
docs\JANCTION-KIE-COST-2026-11-28.md
docs\IT-AGENT-ROLES-2026-12-01.md
docs\FOZISCRIBE-CLIPS-YOUTUBE-2026-12-04.md
docs\FORMA-MAGI2-H3-RESEARCH-2026-12-04.md
docs\FFRAMES-TITLE-CARDS-2026-12-03.md
docs\ELEVENLABS-VIDEO-COST-2026-11-28.md
docs\DASHBOARD-ADR.md
docs\CONVENTIONS.md
docs\CLAUDE-CODE-KNOWLEDGE.md
tasks\CINEMATIC-UPGRADE\codex-review-1.md
tasks\CINEMATIC-UPGRADE\claude-codex.md
tasks\DASHBOARD-SHORT\claude-codex.md
docs\agent-tooling-architecture.html
docs\AGENT-CONFIG-MIGRATION-REVIEW.md
docs\AGENT-CONFIG-MIGRATION-2026-11-30.md
docs\AGENT-CONFIG-AUDIT-2026-11-30.md
docs\AUDIT-2026-12-10.md
docs\AUDIT-2026-11-27.md
docs\AUDIT-REPORT.md
pipelines/blender_kie\requirements.txt
pipelines/blender_kie\README.md
pipelines/blender_kie\pipeline.py
pipelines/blender_kie\long_pipeline.py
pipelines/blender_kie\forma_preview.py
pipelines/blender_kie\build_scene.py
dashboard\tests\probe_test.py
dashboard\tests\interaction.test.mjs
pipelines/blender_kie\title_card\build.rs
docs\claude-code\SYNC-LOG.md
docs\claude-code\README.md
pipelines/blender_kie\series\business-collapse-short-001\series.json
pipelines/blender_kie\series\business-collapse-short-001\script.md
pipelines/blender_kie\series\business-collapse-short-001\REVIEW.md
pipelines/blender_kie\tests\test_short_pipeline.py
pipelines/blender_kie\tests\test_pipeline.py
pipelines/blender_kie\tests\test_long_pipeline.py
pipelines/blender_kie\tests\test_forma_preview.py
pipelines/blender_kie\title_card\src\main.rs
pipelines/blender_kie\title_card\src\lib.rs
pipelines/blender_kie\title_card\README.md
pipelines/blender_kie\series\business-collapse-001\series.json
pipelines/blender_kie\series\business-collapse-001\script.md
pipelines/blender_kie\series\business-collapse-001\REVIEW.md
pipelines/blender_kie\sculta_previz.py
pipelines/blender_kie\scene_spec.example.json
pipelines/blender_kie\short_pipeline.py
docs\claude-code\INDEX.md
docs\claude-code\MANIFEST.json
pipelines/blender_kie\title_card\Cargo.lock
pipelines/blender_kie\title_card\Cargo.toml
dashboard\README.md
dashboard\probe.py
pipelines/blender_kie\tests\fixtures\series_8min.json
docs\claude-code\pages\amazon-bedrock.md
docs\claude-code\pages\agents.md
docs\claude-code\pages\agent-view.md
docs\claude-code\pages\agent-teams.md
dashboard\target\release\pipeline_cockpit.pdb
dashboard\target\release\pipeline-cockpit.exe
dashboard\target\release\pipeline-cockpit.d
pipelines/blender_kie\title_card\media\DMSans-Medium.ttf
dashboard\evidence\provider-402.json
dashboard\evidence\parity.txt
dashboard\Cargo.toml
dashboard\Cargo.lock
docs\claude-code\pages\admin-setup.md
docs\claude-code\pages\accessibility.md
docs\claude-code\pages\advisor.md
docs\claude-code\pages\authentication.md
docs\claude-code\pages\artifacts.md
docs\claude-code\pages\approvals.md
docs\claude-code\pages\approvals-troubleshooting.md
docs\claude-code\pages\approvals-setup.md
docs\claude-code\pages\approvals-pull-requests.md
docs\claude-code\pages\approvals-policy.md
docs\claude-code\pages\approvals-github-rules.md
docs\claude-code\pages\approvals-classifiers.md
docs\claude-code\pages\analytics.md
docs\claude-code\pages\changelog.md
docs\claude-code\pages\champion-kit.md
docs\claude-code\pages\best-practices.md
docs\claude-code\pages\auto-mode-config.md
docs\claude-code\pages\auto-mode-classifier-billing.md
docs\claude-code\pages\channels.md
docs\claude-code\pages\channels-reference.md
docs\claude-code\pages\checkpointing.md
docs\claude-code\pages\chrome.md
dashboard\target\CACHEDIR.TAG
docs\claude-code\pages\claude-apps-gateway-on-gcp.md
docs\claude-code\pages\claude-apps-gateway-on-aws.md
docs\claude-code\pages\claude-apps-gateway-deploy.md
docs\claude-code\pages\claude-apps-gateway-config.md
docs\claude-code\pages\claude-apps-gateway.md
docs\claude-code\pages\claude-apps-gateway-spend-limits.md
docs\claude-code\pages\claude-code-on-the-web.md
docs\claude-code\pages\claude-directory.md
docs\claude-code\pages\claude-platform-on-aws.md
docs\claude-code\pages\claude-models-on-google-cloud-anthropic-managed.md
docs\claude-code\pages\claude-projects.md
dashboard\target\debug\pipeline_cockpit.pdb
dashboard\target\debug\pipeline-cockpit.exe
dashboard\target\debug\pipeline-cockpit.d
dashboard\target\release\deps\atomic_waker-525bb2e63c45802c.d
dashboard\target\release\deps\axum-f1cbdedd16cfeb04.d
dashboard\target\release\deps\axum_core-dccc0055b98f64dc.d
dashboard\src\main.rs
dashboard\target\release\deps\futures_util-190decd1e0da016b.d
dashboard\target\release\deps\futures_task-15c130da24be95b3.d
dashboard\target\release\deps\futures_core-d819ae2c049865c3.d
dashboard\target\release\deps\form_urlencoded-83b126c5ff466e37.d
dashboard\target\release\deps\bytes-52f621babc7ca9f6.d
dashboard\target\release\deps\httparse-3675060f4df2468a.d
dashboard\target\release\deps\http-088841a6ad5fafa8.d
dashboard\target\release\deps\http_body-41f550ab935def14.d
dashboard\target\release\deps\httpdate-c18f8e89905e6c61.d
dashboard\target\release\deps\http_body_util-b49b2d355afeb36d.d
docs\claude-code\pages\agent-sdk\user-input.md
docs\claude-code\pages\agent-sdk\typescript.md
docs\claude-code\pages\agent-sdk\typescript-v2-preview.md
docs\claude-code\pages\agent-sdk\troubleshooting.md
docs\claude-code\pages\agent-sdk\tool-search.md
docs\claude-code\pages\agent-sdk\todo-tracking.md
docs\claude-code\pages\agent-sdk\subagents.md
docs\claude-code\pages\agent-sdk\structured-outputs.md
docs\claude-code\pages\agent-sdk\streaming-vs-single-mode.md
docs\claude-code\pages\agent-sdk\streaming-output.md
docs\claude-code\pages\agent-sdk\skills.md
docs\claude-code\pages\agent-sdk\sessions.md
docs\claude-code\pages\agent-sdk\session-storage.md
docs\claude-code\pages\agent-sdk\secure-deployment.md
docs\claude-code\pages\agent-sdk\quickstart.md
docs\claude-code\pages\agent-sdk\python.md
docs\claude-code\pages\agent-sdk\plugins.md
docs\claude-code\pages\agent-sdk\permissions.md
docs\claude-code\pages\agent-sdk\overview.md
docs\claude-code\pages\agent-sdk\observability.md
docs\claude-code\pages\agent-sdk\modifying-system-prompts.md
docs\claude-code\pages\agent-sdk\migration-guide.md
docs\claude-code\pages\agent-sdk\mcp.md
docs\claude-code\pages\agent-sdk\hosting.md
docs\claude-code\pages\agent-sdk\hooks.md
docs\claude-code\pages\agent-sdk\file-checkpointing.md
docs\claude-code\pages\agent-sdk\examples.md
docs\claude-code\pages\agent-sdk\custom-tools.md
docs\claude-code\pages\agent-sdk\cost-tracking.md
docs\claude-code\pages\agent-sdk\configuration.md
docs\claude-code\pages\agent-sdk\claude-code-features.md
docs\claude-code\pages\agent-sdk\agent-loop.md
docs\claude-code\pages\data-usage.md
docs\claude-code\pages\cross-session-messaging.md
docs\claude-code\pages\costs.md
docs\claude-code\pages\corporate-launcher.md
docs\claude-code\pages\context-window.md
docs\claude-code\pages\computer-use.md
docs\claude-code\pages\communications-kit.md
docs\claude-code\pages\common-workflows.md
docs\claude-code\pages\commands.md
docs\claude-code\pages\code-review.md
docs\claude-code\pages\code-review-troubleshooting.md
docs\claude-code\pages\code-review-setup.md
docs\claude-code\pages\code-review-pull-requests.md
docs\claude-code\pages\code-review-local.md
docs\claude-code\pages\code-review-customize.md
docs\claude-code\pages\code-review-costs.md
docs\claude-code\pages\code-mode.md
docs\claude-code\pages\cloud-environments.md
docs\claude-code\pages\cli-reference.md
docs\claude-code\pages\claude-tag.md
docs\claude-code\pages\claude-ship.md
docs\claude-code\pages\claude-security.md
docs\claude-code\pages\errors.md
docs\claude-code\pages\env-vars.md
docs\claude-code\pages\devcontainer.md
docs\claude-code\pages\desktop.md
docs\claude-code\pages\desktop-wsl.md
docs\claude-code\pages\desktop-scheduled-tasks.md
docs\claude-code\pages\desktop-quickstart.md
docs\claude-code\pages\desktop-linux.md
docs\claude-code\pages\desktop-ios-simulator.md
docs\claude-code\pages\deep-links.md
docs\claude-code\pages\debug-your-config.md
docs\claude-code\pages\gateways.md
docs\claude-code\pages\fullscreen.md
docs\claude-code\pages\features-overview.md
docs\claude-code\pages\feature-availability.md
docs\claude-code\pages\fast-mode.md
docs\claude-code\pages\github-enterprise-server.md
docs\claude-code\pages\github-actions.md
docs\claude-code\pages\github-actions-cloud-providers.md
docs\claude-code\pages\gitlab-ci-cd.md
docs\claude-code\pages\glossary.md
dashboard\target\release\deps\libatomic_waker-525bb2e63c45802c.rlib
dashboard\target\release\deps\itoa-3ea5ecb8adf38403.d
dashboard\target\release\deps\hyper_util-d022d41621d86ba7.d
dashboard\target\release\deps\hyper-b434e51e203b3170.d
dashboard\target\release\deps\libaxum-f1cbdedd16cfeb04.rlib
dashboard\target\release\deps\libatomic_waker-525bb2e63c45802c.rmeta
dashboard\target\release\deps\libaxum-f1cbdedd16cfeb04.rmeta
dashboard\target\release\deps\libaxum_core-dccc0055b98f64dc.rlib
dashboard\target\release\deps\libaxum_core-dccc0055b98f64dc.rmeta
dashboard\static\index.html
dashboard\target\release\deps\libform_urlencoded-83b126c5ff466e37.rmeta
dashboard\target\release\deps\libform_urlencoded-83b126c5ff466e37.rlib
dashboard\target\release\deps\libbytes-52f621babc7ca9f6.rmeta
dashboard\target\release\deps\libbytes-52f621babc7ca9f6.rlib
dashboard\target\release\deps\libfutures_core-d819ae2c049865c3.rmeta
dashboard\target\release\deps\libfutures_core-d819ae2c049865c3.rlib
dashboard\target\release\deps\libfutures_task-15c130da24be95b3.rlib
dashboard\target\release\deps\libfutures_task-15c130da24be95b3.rmeta
dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxgwal3rx-01vdnsz.lock
dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxgwalfwz-0uow0jb.lock
dashboard\target\debug\build\zmij-e563492435d7d484\build_script_build.pdb
dashboard\target\debug\build\zmij-e563492435d7d484\build_script_build-e563492435d7d484.pdb
dashboard\target\debug\build\zmij-e563492435d7d484\build_script_build-e563492435d7d484.exe
dashboard\target\debug\build\zmij-e563492435d7d484\build_script_build-e563492435d7d484.d
dashboard\target\debug\build\zmij-e563492435d7d484\build-script-build.exe
dashboard\target\release\build\zmij-1ffbd52b684aca8e\build_script_build.pdb
dashboard\target\release\build\zmij-1ffbd52b684aca8e\build_script_build-1ffbd52b684aca8e.pdb
dashboard\target\release\build\zmij-1ffbd52b684aca8e\build_script_build-1ffbd52b684aca8e.exe
dashboard\target\release\build\zmij-1ffbd52b684aca8e\build_script_build-1ffbd52b684aca8e.d
dashboard\target\release\build\zmij-1ffbd52b684aca8e\build-script-build.exe
dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou2lpbfsp-1o0r7zc.lock
dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxgwal3rx-01vdnsz-d88627dvyx0loz3zqhxql4sq9\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxgwal3rx-01vdnsz-d88627dvyx0loz3zqhxql4sq9\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxgwal3rx-01vdnsz-d88627dvyx0loz3zqhxql4sq9\dep-graph.bin
dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxg1n0bab-10axhy8.lock
dashboard\target\debug\build\zmij-c4b6cee41b85fc9a\stderr
dashboard\target\debug\build\zmij-c4b6cee41b85fc9a\root-output
dashboard\target\debug\build\zmij-c4b6cee41b85fc9a\output
docs\claude-code\pages\zero-data-retention.md
docs\claude-code\pages\worktrees.md
docs\claude-code\pages\workflows.md
docs\claude-code\pages\web-quickstart.md
docs\claude-code\pages\vs-code.md
docs\claude-code\pages\voice-dictation.md
docs\claude-code\pages\ultrareview.md
docs\claude-code\pages\troubleshooting.md
docs\claude-code\pages\troubleshoot-install.md
docs\claude-code\pages\tools-reference.md
docs\claude-code\pages\third-party-integrations.md
docs\claude-code\pages\terminal-config.md
docs\claude-code\pages\sub-agents.md
docs\claude-code\pages\statusline.md
docs\claude-code\pages\slack.md
docs\claude-code\pages\skills.md
docs\claude-code\pages\ship-command.md
docs\claude-code\pages\ship-command-troubleshooting.md
docs\claude-code\pages\share-sessions.md
docs\claude-code\pages\setup.md
docs\claude-code\pages\settings.md
docs\claude-code\pages\settings-reference.md
docs\claude-code\pages\settings-example.md
docs\claude-code\pages\sessions.md
docs\claude-code\pages\server-managed-settings.md
docs\claude-code\pages\self-hosted-environments.md
docs\claude-code\pages\self-hosted-environments-testing.md
docs\claude-code\pages\self-hosted-environments-reference.md
docs\claude-code\pages\self-hosted-environments-quickstart.md
docs\claude-code\pages\self-hosted-environments-identity.md
docs\claude-code\pages\self-hosted-environments-deploy.md
docs\claude-code\pages\self-hosted-environments-configuration.md
docs\claude-code\pages\security.md
docs\claude-code\pages\security-guidance.md
docs\claude-code\pages\scheduled-tasks.md
docs\claude-code\pages\sandboxing.md
docs\claude-code\pages\sandbox-environments.md
docs\claude-code\pages\routines.md
docs\claude-code\pages\remote-control.md
docs\claude-code\pages\quickstart.md
docs\claude-code\pages\prompt-library.md
docs\claude-code\pages\prompt-caching.md
docs\claude-code\pages\pr-steward.md
docs\claude-code\pages\pr-steward-troubleshooting.md
docs\claude-code\pages\pr-steward-setup.md
docs\claude-code\pages\pr-steward-security.md
docs\claude-code\pages\pr-steward-pull-requests.md
dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxgwalfwz-0uow0jb-1gpx7ezbdyf792yltwb4ztfw8\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-36ea02hx6z890\s-hou4w3eh1i-16iykgz.lock
dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxgwalfwz-0uow0jb-1gpx7ezbdyf792yltwb4ztfw8\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxgwalfwz-0uow0jb-1gpx7ezbdyf792yltwb4ztfw8\dep-graph.bin
dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxg1n0jeh-1mzwy4b.lock
dashboard\target\release\build\zmij-1ad06af101a6c489\stderr
dashboard\target\debug\build\zmij-c4b6cee41b85fc9a\invoked.timestamp
dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxg1n0bab-10axhy8-2cziibebslp6doxqjmw4xzwdy\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxg1n0bab-10axhy8-2cziibebslp6doxqjmw4xzwdy\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxg1n0bab-10axhy8-2cziibebslp6doxqjmw4xzwdy\dep-graph.bin
dashboard\target\release\build\zmij-1ad06af101a6c489\root-output
dashboard\target\release\build\zmij-1ad06af101a6c489\output
dashboard\target\release\deps\libpercent_encoding-27153efc6750558c.rmeta
dashboard\target\release\deps\libpercent_encoding-27153efc6750558c.rlib
dashboard\target\release\deps\libonce_cell-ba815e5acaed987d.rmeta
dashboard\target\release\deps\libonce_cell-ba815e5acaed987d.rlib
dashboard\target\release\deps\libmio-c36fee141889fb6c.rmeta
dashboard\target\release\deps\libmio-c36fee141889fb6c.rlib
dashboard\target\release\deps\libmime-f47044bda7c1d498.rmeta
dashboard\target\release\deps\libmime-f47044bda7c1d498.rlib
dashboard\target\release\deps\libmemchr-c690c729ec807135.rmeta
dashboard\target\release\deps\libmemchr-c690c729ec807135.rlib
dashboard\target\release\deps\libmatchit-269016f1f45e6b39.rmeta
dashboard\target\release\deps\libmatchit-269016f1f45e6b39.rlib
dashboard\target\release\deps\liblog-edc570d9bc82a0e9.rmeta
dashboard\target\release\deps\liblog-edc570d9bc82a0e9.rlib
dashboard\target\release\deps\libitoa-3ea5ecb8adf38403.rmeta
dashboard\target\release\deps\libitoa-3ea5ecb8adf38403.rlib
dashboard\target\release\deps\libhyper_util-d022d41621d86ba7.rmeta
dashboard\target\release\deps\libhyper_util-d022d41621d86ba7.rlib
dashboard\target\release\deps\libhyper-b434e51e203b3170.rmeta
dashboard\target\release\deps\libhyper-b434e51e203b3170.rlib
dashboard\target\release\deps\libhttp_body_util-b49b2d355afeb36d.rmeta
dashboard\target\release\deps\libhttp_body_util-b49b2d355afeb36d.rlib
dashboard\target\release\deps\libhttp_body-41f550ab935def14.rmeta
dashboard\target\release\deps\libhttp_body-41f550ab935def14.rlib
dashboard\target\release\deps\libhttpdate-c18f8e89905e6c61.rmeta
dashboard\target\release\deps\libhttpdate-c18f8e89905e6c61.rlib
dashboard\target\release\deps\libhttparse-3675060f4df2468a.rmeta
dashboard\target\release\deps\libhttparse-3675060f4df2468a.rlib
dashboard\target\release\deps\libhttp-088841a6ad5fafa8.rmeta
dashboard\target\release\deps\libhttp-088841a6ad5fafa8.rlib
dashboard\target\release\deps\libfutures_util-190decd1e0da016b.rmeta
dashboard\target\release\deps\libfutures_util-190decd1e0da016b.rlib
dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou2lpbfsp-1o0r7zc-e84neyo6mnojeqox31emk6se4\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou2lpbfsp-1o0r7zc-e84neyo6mnojeqox31emk6se4\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou2lpbfsp-1o0r7zc-e84neyo6mnojeqox31emk6se4\dep-graph.bin
dashboard\target\release\deps\libsync_wrapper-7913e07bec226063.rlib
dashboard\target\release\deps\libsyn-a2e24cb488ff9ce6.rmeta
dashboard\target\release\deps\libsyn-a2e24cb488ff9ce6.rlib
dashboard\target\release\deps\libsocket2-95b0755ce70b3038.rmeta
dashboard\target\release\deps\libsocket2-95b0755ce70b3038.rlib
dashboard\target\release\deps\libsmallvec-bc4fae771aaf137c.rmeta
dashboard\target\release\deps\libsmallvec-bc4fae771aaf137c.rlib
dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou1syvnc1-0pv0zv4.lock
dashboard\target\release\deps\libslab-5fea765d998a1343.rmeta
dashboard\target\release\deps\libslab-5fea765d998a1343.rlib
dashboard\target\release\deps\libserde_urlencoded-9ba27a44019e7539.rmeta
dashboard\target\release\deps\libserde_urlencoded-9ba27a44019e7539.rlib
dashboard\target\release\deps\libserde_path_to_error-843e37ae539ac70a.rmeta
dashboard\target\release\deps\libserde_path_to_error-843e37ae539ac70a.rlib
dashboard\target\release\deps\libserde_json-bfb88e02f3d9f1e7.rmeta
dashboard\target\release\deps\libserde_json-bfb88e02f3d9f1e7.rlib
dashboard\target\release\deps\libserde_core-1d7e429fa28c95dd.rmeta
dashboard\target\release\deps\libserde_core-1d7e429fa28c95dd.rlib
dashboard\target\release\deps\libserde-b26c0cb95157b850.rmeta
dashboard\target\release\deps\libserde-b26c0cb95157b850.rlib
dashboard\target\release\deps\libryu-6bdeecd41ab5c16e.rmeta
dashboard\target\release\deps\libryu-6bdeecd41ab5c16e.rlib
dashboard\target\release\deps\libquote-86978cbb1ea43c65.rmeta
dashboard\target\release\deps\libquote-86978cbb1ea43c65.rlib
dashboard\target\release\deps\libproc_macro2-9533968af9a57b2c.rmeta
dashboard\target\release\deps\libproc_macro2-9533968af9a57b2c.rlib
dashboard\target\release\deps\libpin_project_lite-e9a9a75af2e18872.rmeta
dashboard\target\release\deps\libpin_project_lite-e9a9a75af2e18872.rlib
dashboard\target\release\deps\libunicode_ident-38cf61cdf5a567c0.rlib
dashboard\target\release\deps\libtracing_core-d753c78d4edf7ac0.rmeta
dashboard\target\release\deps\libtracing_core-d753c78d4edf7ac0.rlib
dashboard\target\release\deps\libtracing-116ac20506bb28e7.rmeta
dashboard\target\release\deps\libtracing-116ac20506bb28e7.rlib
dashboard\target\release\deps\libtower_service-f49e2fd6942e85fa.rmeta
dashboard\target\release\deps\libtower_service-f49e2fd6942e85fa.rlib
dashboard\target\release\deps\libtower_layer-68487292a19a3241.rmeta
dashboard\target\release\deps\libtower_layer-68487292a19a3241.rlib
dashboard\target\release\deps\libtower-f6d79a4bbe6ada89.rmeta
dashboard\target\release\deps\libtower-f6d79a4bbe6ada89.rlib
dashboard\target\release\deps\libtokio-bfa2860b8b8eef3a.rmeta
dashboard\target\release\deps\libtokio-bfa2860b8b8eef3a.rlib
dashboard\target\release\deps\libsync_wrapper-7913e07bec226063.rmeta
dashboard\target\release\deps\libzmij-30e964f4b19d2c61.rmeta
dashboard\target\release\deps\libzmij-30e964f4b19d2c61.rlib
dashboard\target\release\deps\libwindows_sys-22e509d4087e71d8.rmeta
dashboard\target\release\deps\libwindows_sys-22e509d4087e71d8.rlib
dashboard\target\release\deps\libwindows_link-f5e1d57af287e9df.rmeta
dashboard\target\release\deps\libwindows_link-f5e1d57af287e9df.rlib
dashboard\target\release\deps\libunicode_ident-38cf61cdf5a567c0.rmeta
dashboard\target\release\deps\memchr-c690c729ec807135.d
dashboard\target\release\deps\matchit-269016f1f45e6b39.d
dashboard\target\release\deps\log-edc570d9bc82a0e9.d
dashboard\target\release\deps\mio-c36fee141889fb6c.d
dashboard\target\release\deps\mime-f47044bda7c1d498.d
dashboard\target\release\deps\once_cell-ba815e5acaed987d.d
dashboard\target\debug\deps\itoa-f43aa644b534695f.d
dashboard\target\debug\deps\itoa-3ae0b87ab93008d0.d
dashboard\target\debug\deps\hyper_util-d000891b142b0552.d
dashboard\target\debug\deps\hyper_util-656b84144bc055e7.d
dashboard\target\debug\deps\hyper-df1b7961ba2a5acd.d
dashboard\target\debug\deps\hyper-97f9003441de85ba.d
dashboard\target\debug\deps\http_body_util-faae77e27c415c57.d
dashboard\target\debug\deps\http_body_util-b299598db841144c.d
dashboard\target\debug\deps\http_body-d3dce8db0707614f.d
dashboard\target\debug\deps\http_body-672a0568598f660b.d
dashboard\target\debug\deps\httpdate-effdf97d260e0c8c.d
dashboard\target\debug\deps\httpdate-6af6275149057790.d
dashboard\target\debug\deps\httparse-7ca13416f5fd0f0e.d
dashboard\target\debug\deps\httparse-0e4d88e0b7e28006.d
dashboard\target\debug\deps\http-f4795187d1c721d3.d
dashboard\target\debug\deps\http-7fdd4f32edc9bb1e.d
dashboard\target\debug\deps\futures_util-bb836fbf02fab8e8.d
dashboard\target\debug\deps\futures_util-5e9b9db6db96025d.d
dashboard\target\debug\deps\futures_task-bfc03367c1b3e2db.d
dashboard\target\debug\deps\futures_task-ba2faed5a67f858b.d
dashboard\target\debug\deps\futures_core-bc4b667304372d31.d
dashboard\target\debug\deps\futures_core-23f62ae5b806b96e.d
dashboard\target\debug\deps\form_urlencoded-d2692c3b5e2a5229.d
dashboard\target\debug\deps\form_urlencoded-4e840aa3893a300c.d
dashboard\target\debug\deps\bytes-f2b89ba349efe9e7.d
dashboard\target\debug\deps\bytes-3cbd6100e290305a.d
dashboard\target\debug\deps\axum_core-eb6bf5f4c7de1ce6.d
dashboard\target\debug\deps\axum_core-d666ba1b27653b77.d
dashboard\target\debug\deps\axum-bfbd184a9e59ad5f.d
dashboard\target\debug\deps\axum-bacc39173e5482b2.d
dashboard\target\debug\deps\atomic_waker-bc8419b62445f532.d
dashboard\target\debug\deps\atomic_waker-a63bfe5478bbd105.d
dashboard\target\debug\deps\libhttpdate-effdf97d260e0c8c.rlib
dashboard\target\debug\deps\libhttpdate-6af6275149057790.rmeta
dashboard\target\debug\deps\libhttparse-7ca13416f5fd0f0e.rmeta
dashboard\target\debug\deps\libhttparse-7ca13416f5fd0f0e.rlib
dashboard\target\debug\deps\libhttparse-0e4d88e0b7e28006.rmeta
dashboard\target\debug\deps\libhttp-f4795187d1c721d3.rmeta
dashboard\target\debug\deps\libhttp-f4795187d1c721d3.rlib
dashboard\target\debug\deps\libhttp-7fdd4f32edc9bb1e.rmeta
dashboard\target\debug\deps\libfutures_util-bb836fbf02fab8e8.rmeta
dashboard\target\debug\deps\libfutures_util-bb836fbf02fab8e8.rlib
dashboard\target\debug\deps\libfutures_util-5e9b9db6db96025d.rmeta
dashboard\target\debug\deps\libfutures_task-bfc03367c1b3e2db.rmeta
dashboard\target\debug\deps\libfutures_task-ba2faed5a67f858b.rmeta
dashboard\target\debug\deps\libfutures_task-ba2faed5a67f858b.rlib
dashboard\target\debug\deps\libfutures_core-bc4b667304372d31.rmeta
dashboard\target\debug\deps\libfutures_core-23f62ae5b806b96e.rmeta
dashboard\target\debug\deps\libfutures_core-23f62ae5b806b96e.rlib
dashboard\target\debug\deps\libform_urlencoded-d2692c3b5e2a5229.rmeta
dashboard\target\debug\deps\libform_urlencoded-d2692c3b5e2a5229.rlib
dashboard\target\debug\deps\libform_urlencoded-4e840aa3893a300c.rmeta
dashboard\target\debug\deps\libbytes-f2b89ba349efe9e7.rmeta
dashboard\target\debug\deps\libbytes-3cbd6100e290305a.rmeta
dashboard\target\debug\deps\libbytes-3cbd6100e290305a.rlib
dashboard\target\debug\deps\libaxum_core-eb6bf5f4c7de1ce6.rmeta
dashboard\target\debug\deps\libaxum_core-d666ba1b27653b77.rmeta
dashboard\target\debug\deps\libaxum_core-d666ba1b27653b77.rlib
dashboard\target\debug\deps\libaxum-bfbd184a9e59ad5f.rmeta
dashboard\target\debug\deps\libaxum-bfbd184a9e59ad5f.rlib
dashboard\target\debug\deps\libaxum-bacc39173e5482b2.rmeta
dashboard\target\debug\deps\libatomic_waker-bc8419b62445f532.rmeta
dashboard\target\debug\deps\libatomic_waker-a63bfe5478bbd105.rmeta
dashboard\target\debug\deps\libatomic_waker-a63bfe5478bbd105.rlib
dashboard\target\debug\deps\liblog-d1931f90c0b8f9d2.rmeta
dashboard\target\debug\deps\liblog-0b2579e30ea9af3d.rmeta
dashboard\target\debug\deps\liblog-0b2579e30ea9af3d.rlib
dashboard\target\debug\deps\libitoa-f43aa644b534695f.rmeta
dashboard\target\debug\deps\libitoa-3ae0b87ab93008d0.rmeta
dashboard\target\debug\deps\libitoa-3ae0b87ab93008d0.rlib
dashboard\target\debug\deps\libhyper_util-d000891b142b0552.rmeta
dashboard\target\debug\deps\libhyper_util-656b84144bc055e7.rmeta
dashboard\target\debug\deps\libhyper_util-656b84144bc055e7.rlib
dashboard\target\debug\deps\libhyper-df1b7961ba2a5acd.rmeta
dashboard\target\debug\deps\libhyper-97f9003441de85ba.rmeta
dashboard\target\debug\deps\libhyper-97f9003441de85ba.rlib
dashboard\target\debug\deps\libhttp_body_util-faae77e27c415c57.rmeta
dashboard\target\debug\deps\libhttp_body_util-faae77e27c415c57.rlib
dashboard\target\debug\deps\libhttp_body_util-b299598db841144c.rmeta
dashboard\target\debug\deps\libhttp_body-d3dce8db0707614f.rmeta
dashboard\target\debug\deps\libhttp_body-672a0568598f660b.rmeta
dashboard\target\debug\deps\libhttp_body-672a0568598f660b.rlib
dashboard\target\debug\deps\libhttpdate-effdf97d260e0c8c.rmeta
dashboard\target\debug\deps\libmime-cb3f024188491923.rmeta
dashboard\target\debug\deps\libmime-cb3f024188491923.rlib
dashboard\target\debug\deps\libmime-6a54a23f5a8fce14.rmeta
dashboard\target\debug\deps\libmemchr-e4027653c76c1049.rmeta
dashboard\target\debug\deps\libmemchr-e4027653c76c1049.rlib
dashboard\target\debug\deps\libmemchr-cd1f79416fb9e16c.rmeta
dashboard\target\debug\deps\libmatchit-5f9d19729767855e.rmeta
dashboard\target\debug\deps\libmatchit-5f9d19729767855e.rlib
dashboard\target\debug\deps\libmatchit-0e2571a127366946.rmeta
dashboard\target\debug\deps\libonce_cell-0e6203ca65831a86.rmeta
dashboard\target\debug\deps\libonce_cell-0e6203ca65831a86.rlib
dashboard\target\debug\deps\libmio-f983884ae80d4bb3.rmeta
dashboard\target\debug\deps\libmio-f983884ae80d4bb3.rlib
dashboard\target\debug\deps\libmio-91bc76668ca062d0.rmeta
dashboard\target\debug\deps\libpercent_encoding-62d9e9a014bdc3c1.rlib
dashboard\target\debug\deps\libonce_cell-6270f440ee974197.rmeta
dashboard\target\debug\deps\libpercent_encoding-62d9e9a014bdc3c1.rmeta
dashboard\target\debug\deps\libpercent_encoding-6e03319ebaec33ad.rmeta
dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxg1n0jeh-1mzwy4b-af4ko6265epdaxr91ct10sr6y\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxg1n0jeh-1mzwy4b-af4ko6265epdaxr91ct10sr6y\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxg1n0jeh-1mzwy4b-af4ko6265epdaxr91ct10sr6y\dep-graph.bin
dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou2lpfze1-0uayd5a.lock
docs\claude-code\pages\plugins\troubleshooting.md
docs\claude-code\pages\plugins\security.md
docs\claude-code\pages\plugins\relevance.md
docs\claude-code\pages\plugins\publish.md
docs\claude-code\pages\plugins\overview.md
docs\claude-code\pages\plugins\org.md
dashboard\target\release\build\zmij-1ad06af101a6c489\invoked.timestamp
dashboard\target\release\build\serde-0837dacc00c39645\stderr
dashboard\target\release\build\serde-0837dacc00c39645\root-output
dashboard\target\release\build\serde-0837dacc00c39645\output
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr.lock
dashboard\target\release\deps\zmij-30e964f4b19d2c61.d
dashboard\target\release\deps\windows_sys-22e509d4087e71d8.d
dashboard\target\release\deps\windows_link-f5e1d57af287e9df.d
dashboard\target\release\deps\unicode_ident-38cf61cdf5a567c0.d
dashboard\target\release\deps\tracing_core-d753c78d4edf7ac0.d
dashboard\target\release\deps\tracing-116ac20506bb28e7.d
dashboard\target\release\deps\tower_service-f49e2fd6942e85fa.d
dashboard\target\release\deps\tower_layer-68487292a19a3241.d
dashboard\target\release\deps\tower-f6d79a4bbe6ada89.d
dashboard\target\release\deps\tokio_macros-f47e7452b7a6cfc1.pdb
dashboard\target\release\deps\tokio_macros-f47e7452b7a6cfc1.dll.lib
dashboard\target\release\deps\tokio_macros-f47e7452b7a6cfc1.dll.exp
dashboard\target\release\deps\tokio_macros-f47e7452b7a6cfc1.dll
dashboard\target\release\deps\tokio_macros-f47e7452b7a6cfc1.d
dashboard\target\release\deps\tokio-bfa2860b8b8eef3a.d
dashboard\target\release\deps\sync_wrapper-7913e07bec226063.d
dashboard\target\release\deps\syn-a2e24cb488ff9ce6.d
dashboard\target\release\deps\socket2-95b0755ce70b3038.d
dashboard\target\release\deps\smallvec-bc4fae771aaf137c.d
dashboard\target\release\deps\slab-5fea765d998a1343.d
dashboard\target\release\deps\serde_urlencoded-9ba27a44019e7539.d
dashboard\target\release\deps\serde_path_to_error-843e37ae539ac70a.d
dashboard\target\release\deps\serde_json-bfb88e02f3d9f1e7.d
dashboard\target\release\deps\serde_derive-7eecdac53ef8e405.pdb
dashboard\target\release\deps\serde_derive-7eecdac53ef8e405.dll.lib
dashboard\target\release\deps\serde_derive-7eecdac53ef8e405.dll.exp
dashboard\target\release\deps\serde_derive-7eecdac53ef8e405.dll
dashboard\target\release\deps\serde_derive-7eecdac53ef8e405.d
dashboard\target\release\deps\serde_core-1d7e429fa28c95dd.d
dashboard\target\release\deps\serde-b26c0cb95157b850.d
dashboard\target\release\deps\ryu-6bdeecd41ab5c16e.d
dashboard\target\release\deps\quote-86978cbb1ea43c65.d
dashboard\target\release\deps\proc_macro2-9533968af9a57b2c.d
dashboard\target\release\deps\pipeline_cockpit.pdb
dashboard\target\release\deps\pipeline_cockpit.exe
dashboard\target\release\deps\pipeline_cockpit.d
dashboard\target\release\deps\pin_project_lite-e9a9a75af2e18872.d
dashboard\target\release\deps\percent_encoding-27153efc6750558c.d
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t.lock
dashboard\target\debug\deps\libpin_project_lite-6601c6584e378b66.rmeta
dashboard\target\debug\deps\libpin_project_lite-4f6abec3bf329766.rmeta
dashboard\target\debug\deps\libpin_project_lite-4f6abec3bf329766.rlib
dashboard\target\debug\deps\libpipeline_cockpit-51d4e393be08bf91.rmeta
dashboard\target\debug\deps\libpipeline_cockpit-044981e4a38e84eb.rmeta
dashboard\target\debug\deps\libpipeline_cockpit-563e85aa9fc75e73.rmeta
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic.lock
docs\claude-code\pages\plugins\mods\troubleshoot.md
docs\claude-code\pages\plugins\mods\test.md
docs\claude-code\pages\plugins\mods\reference.md
docs\claude-code\pages\plugins\mods\overview.md
docs\claude-code\pages\plugins\mods\interface.md
docs\claude-code\pages\plugins\mods\gallery.md
docs\claude-code\pages\plugins\mods\events.md
docs\claude-code\pages\plugins\mods\create.md
docs\claude-code\pages\plugins\mods\api.md
docs\claude-code\pages\plugins\mods\admin.md
docs\claude-code\pages\plugins\measure.md
docs\claude-code\pages\plugins\marketplace-reference.md
docs\claude-code\pages\plugins\manifest-reference.md
docs\claude-code\pages\plugins\loading.md
docs\claude-code\pages\plugins\install.md
docs\claude-code\pages\plugins\host-marketplace.md
docs\claude-code\pages\plugins\dependencies.md
docs\claude-code\pages\plugins\create.md
docs\claude-code\pages\plugins\create-marketplace.md
docs\claude-code\pages\plugins\components.md
docs\claude-code\pages\plugins\code-intelligence.md
docs\claude-code\pages\plugins\cli-reference.md
docs\claude-code\pages\plugins\cli-hints.md
docs\claude-code\pages\plugins\anthropic-marketplaces.md
docs\claude-code\pages\plugin-evals.md
docs\claude-code\pages\platforms.md
docs\claude-code\pages\permissions.md
docs\claude-code\pages\permission-modes.md
docs\claude-code\pages\overview.md
docs\claude-code\pages\output-styles.md
docs\claude-code\pages\network-config.md
docs\claude-code\pages\monitoring-usage.md
docs\claude-code\pages\model-config.md
docs\claude-code\pages\mobile.md
docs\claude-code\pages\microsoft-foundry.md
docs\claude-code\pages\memory.md
docs\claude-code\pages\mcp.md
docs\claude-code\pages\mcp-quickstart.md
docs\claude-code\pages\managed-settings.md
docs\claude-code\pages\managed-mcp.md
docs\claude-code\pages\llm-gateway.md
docs\claude-code\pages\llm-gateway-rollout.md
docs\claude-code\pages\llm-gateway-protocol.md
docs\claude-code\pages\llm-gateway-connect.md
docs\claude-code\pages\legal-and-compliance.md
docs\claude-code\pages\large-codebases.md
docs\claude-code\pages\keybindings.md
docs\claude-code\pages\jetbrains.md
docs\claude-code\pages\interactive-mode.md
docs\claude-code\pages\how-claude-code-works.md
docs\claude-code\pages\hooks.md
docs\claude-code\pages\hooks-guide.md
docs\claude-code\pages\hipaa-setup.md
docs\claude-code\pages\headless.md
docs\claude-code\pages\google-vertex-ai.md
docs\claude-code\pages\goal.md
dashboard\target\release\build\serde-0837dacc00c39645\out\private.rs
dashboard\target\release\build\serde-0837dacc00c39645\invoked.timestamp
dashboard\target\debug\incremental\pipeline_cockpit-36ea02hx6z890\s-hou4w3eh1i-16iykgz-working\dep-graph.part.bin
dashboard\target\debug\incremental\pipeline_cockpit-2zp5gk9o7rerb\s-hou4wmvma7-0t21ror.lock
dashboard\target\release\build\proc-macro2-fe483fd451ed3050\build_script_build.pdb
dashboard\target\release\build\proc-macro2-fe483fd451ed3050\build_script_build-fe483fd451ed3050.pdb
dashboard\target\release\build\proc-macro2-fe483fd451ed3050\build_script_build-fe483fd451ed3050.exe
dashboard\target\release\build\proc-macro2-fe483fd451ed3050\build_script_build-fe483fd451ed3050.d
dashboard\target\release\build\proc-macro2-fe483fd451ed3050\build-script-build.exe
dashboard\target\debug\build\windows_x86_64_msvc-d70364700e1c05c8\build_script_build.pdb
dashboard\target\debug\build\windows_x86_64_msvc-d70364700e1c05c8\build_script_build-d70364700e1c05c8.pdb
dashboard\target\debug\build\windows_x86_64_msvc-d70364700e1c05c8\build_script_build-d70364700e1c05c8.exe
dashboard\target\debug\build\windows_x86_64_msvc-d70364700e1c05c8\build_script_build-d70364700e1c05c8.d
dashboard\target\debug\build\windows_x86_64_msvc-d70364700e1c05c8\build-script-build.exe
dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou1syvnc1-0pv0zv4-7zsnom2ondpbxjqdy6uhrsbae\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou1syvnc1-0pv0zv4-7zsnom2ondpbxjqdy6uhrsbae\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou1syvnc1-0pv0zv4-7zsnom2ondpbxjqdy6uhrsbae\dep-graph.bin
dashboard\target\debug\incremental\pipeline_cockpit-2zp5gk9o7rerb\s-hou4wmvma7-0t21ror-working\dep-graph.part.bin
dashboard\target\debug\deps\libserde_path_to_error-f3450c8fabb6f3aa.rlib
dashboard\target\debug\deps\libserde_path_to_error-90762ad210023c7f.rmeta
dashboard\target\debug\deps\libserde_json-ccee26986c04ef88.rmeta
dashboard\target\debug\deps\libserde_json-ccee26986c04ef88.rlib
dashboard\target\debug\deps\libserde_json-044c437d5187f47a.rmeta
dashboard\target\debug\deps\libserde_core-5d692506489dd80c.rmeta
dashboard\target\debug\deps\libserde_core-5d692506489dd80c.rlib
dashboard\target\debug\deps\libserde_core-14b38edc82659e1f.rmeta
dashboard\target\debug\deps\libserde-f42753173dee4506.rmeta
dashboard\target\debug\deps\libserde-00454431424032b5.rmeta
dashboard\target\debug\deps\libserde-00454431424032b5.rlib
dashboard\target\debug\deps\libryu-e66e2e84528ce1f6.rmeta
dashboard\target\debug\deps\libryu-e66e2e84528ce1f6.rlib
dashboard\target\debug\deps\libryu-be3cedacaba87e89.rmeta
dashboard\target\debug\deps\libquote-d7cad299e85840bc.rmeta
dashboard\target\debug\deps\libquote-d7cad299e85840bc.rlib
dashboard\target\debug\deps\libproc_macro2-094b268e76f6b4f0.rmeta
dashboard\target\debug\deps\libproc_macro2-094b268e76f6b4f0.rlib
dashboard\target\debug\deps\libpipeline_cockpit-8f54cd3a9767dadb.rmeta
dashboard\target\debug\deps\libpipeline_cockpit-5839450fdc3e9c3f.rmeta
dashboard\target\debug\deps\libsocket2-328b8b592f1b2a0d.rmeta
dashboard\target\debug\deps\libsmallvec-61b763c9e2bfc4df.rmeta
dashboard\target\debug\deps\libsmallvec-61b763c9e2bfc4df.rlib
dashboard\target\debug\deps\libsmallvec-32d6eebcdb6003c0.rmeta
dashboard\target\debug\deps\libslab-b09c947d6a84dadd.rmeta
dashboard\target\debug\deps\libslab-0452de114df72725.rmeta
dashboard\target\debug\deps\libslab-0452de114df72725.rlib
dashboard\target\debug\deps\libserde_urlencoded-f32f505ce3042b1a.rmeta
dashboard\target\debug\deps\libserde_urlencoded-f32f505ce3042b1a.rlib
dashboard\target\debug\deps\libserde_urlencoded-59bfdd76dd8c0e87.rmeta
dashboard\target\debug\deps\libserde_path_to_error-f3450c8fabb6f3aa.rmeta
dashboard\target\debug\deps\libsync_wrapper-2d9ebb934b30b6eb.rmeta
dashboard\target\debug\deps\libsync_wrapper-2d9ebb934b30b6eb.rlib
dashboard\target\debug\deps\libsyn-9534252d7ca79e7d.rmeta
dashboard\target\debug\deps\libsyn-9534252d7ca79e7d.rlib
dashboard\target\debug\deps\libsocket2-742d779f8d25665e.rmeta
dashboard\target\debug\deps\libsocket2-742d779f8d25665e.rlib
dashboard\target\debug\deps\libtokio-e888b0e1d4c2abf3.rlib
dashboard\target\debug\deps\libtokio-a38a7387a366353f.rmeta
dashboard\target\debug\deps\libsync_wrapper-cae05806c4817925.rmeta
dashboard\target\debug\deps\libtokio-e888b0e1d4c2abf3.rmeta
dashboard\target\debug\deps\libtower-2a7dda54e0413b11.rmeta
dashboard\target\debug\incremental\pipeline_cockpit-12re2w50dx20t\s-hou4wmvvjz-0iwimtb.lock
dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou2lpfze1-0uayd5a-0ejqrtstbr9wur4okg9ve07co\work-products.bin
dashboard\target\release\build\proc-macro2-40273617f3dfe3b3\stderr
dashboard\target\release\build\proc-macro2-40273617f3dfe3b3\root-output
dashboard\target\release\build\proc-macro2-40273617f3dfe3b3\output
dashboard\target\release\build\quote-71d5314b4e369b5d\build_script_build.pdb
dashboard\target\release\build\quote-71d5314b4e369b5d\build_script_build-71d5314b4e369b5d.pdb
dashboard\target\release\build\quote-71d5314b4e369b5d\build_script_build-71d5314b4e369b5d.exe
dashboard\target\release\build\quote-71d5314b4e369b5d\build_script_build-71d5314b4e369b5d.d
dashboard\target\release\build\quote-71d5314b4e369b5d\build-script-build.exe
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7.lock
dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxfvevww5-0r8fw19.lock
dashboard\target\debug\build\windows_x86_64_msvc-b76b1035c894b0c1\stderr
dashboard\target\debug\build\windows_x86_64_msvc-b76b1035c894b0c1\root-output
dashboard\target\debug\build\windows_x86_64_msvc-b76b1035c894b0c1\output
dashboard\target\release\build\proc-macro2-40273617f3dfe3b3\invoked.timestamp
dashboard\target\debug\incremental\pipeline_cockpit-12re2w50dx20t\s-hou4wmvvjz-0iwimtb-working\dep-graph.part.bin
dashboard\target\release\build\quote-10c3f2110435f60f\stderr
dashboard\target\release\build\quote-10c3f2110435f60f\root-output
dashboard\target\release\build\quote-10c3f2110435f60f\output
dashboard\target\release\build\serde_json-b73d9850b4ee6b3e\build_script_build.pdb
dashboard\target\release\build\serde_json-b73d9850b4ee6b3e\build_script_build-b73d9850b4ee6b3e.pdb
dashboard\target\release\build\serde_json-b73d9850b4ee6b3e\build_script_build-b73d9850b4ee6b3e.exe
dashboard\target\release\build\serde_json-b73d9850b4ee6b3e\build_script_build-b73d9850b4ee6b3e.d
dashboard\target\release\build\serde_json-b73d9850b4ee6b3e\build-script-build.exe
dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxfvevww5-0r8fw19-477lso0g1vjt5bcn1vk66xds8\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxfvevww5-0r8fw19-477lso0g1vjt5bcn1vk66xds8\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxfvevww5-0r8fw19-477lso0g1vjt5bcn1vk66xds8\dep-graph.bin
dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxf9ho8eg-16bnikv.lock
dashboard\target\release\build\httparse-e7c5d56bdc088370\build_script_build.pdb
dashboard\target\release\build\httparse-e7c5d56bdc088370\build_script_build-e7c5d56bdc088370.pdb
dashboard\target\release\build\httparse-e7c5d56bdc088370\build_script_build-e7c5d56bdc088370.exe
dashboard\target\release\build\httparse-e7c5d56bdc088370\build_script_build-e7c5d56bdc088370.d
dashboard\target\release\build\httparse-e7c5d56bdc088370\build-script-build.exe
dashboard\target\debug\build\windows_x86_64_msvc-b76b1035c894b0c1\invoked.timestamp
dashboard\target\release\build\quote-10c3f2110435f60f\invoked.timestamp
dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou2lpfze1-0uayd5a-0ejqrtstbr9wur4okg9ve07co\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou2lpfze1-0uayd5a-0ejqrtstbr9wur4okg9ve07co\dep-graph.bin
dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou1syw2az-0c1kmp2.lock
dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxf9ho8eg-16bnikv-8wo2s87gqbh0b1df431d2km8h\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxf9ho8eg-16bnikv-8wo2s87gqbh0b1df431d2km8h\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxf9ho8eg-16bnikv-8wo2s87gqbh0b1df431d2km8h\dep-graph.bin
dashboard\target\debug\deps\libwindows_sys-e6dc5cd6e254f699.rmeta
dashboard\target\debug\deps\libwindows_sys-c69f77c0d5a22915.rmeta
dashboard\target\debug\deps\libwindows_sys-c69f77c0d5a22915.rlib
dashboard\target\debug\deps\libwindows_sys-c424545ffc992fce.rmeta
dashboard\target\debug\deps\libwindows_sys-7600290494f884dc.rmeta
dashboard\target\debug\deps\libwindows_sys-6f0c0a35b9b04d90.rmeta
dashboard\target\debug\deps\libwindows_sys-6f0c0a35b9b04d90.rlib
dashboard\target\debug\deps\libwindows_sys-0d3d8593b502e0ec.rmeta
dashboard\target\debug\deps\libwindows_sys-0d3d8593b502e0ec.rlib
dashboard\target\debug\deps\libwindows_link-d2ef63ecef51002c.rmeta
dashboard\target\debug\deps\libwindows_link-d2ef63ecef51002c.rlib
dashboard\target\debug\deps\libwindows_link-54c7aa1677a9df5f.rmeta
dashboard\target\debug\deps\libunicode_ident-5891a7e16edeb76f.rmeta
dashboard\target\debug\deps\libunicode_ident-5891a7e16edeb76f.rlib
dashboard\target\debug\deps\libtracing_core-556801fa8edcbf03.rmeta
dashboard\target\debug\deps\libtracing_core-556801fa8edcbf03.rlib
dashboard\target\debug\deps\libtracing_core-512b29c6d3b5ece4.rmeta
dashboard\target\debug\deps\libtracing-e39f5841c840d3d1.rmeta
dashboard\target\debug\deps\libtracing-8044cdebe67855a1.rmeta
dashboard\target\debug\deps\libtracing-8044cdebe67855a1.rlib
dashboard\target\debug\deps\libtower_service-3d89b48e7529514a.rmeta
dashboard\target\debug\deps\libtower_service-3d89b48e7529514a.rlib
dashboard\target\debug\deps\libtower_service-0b0b060d8cc51a8b.rmeta
dashboard\target\debug\deps\libtower_layer-b9c1d30a49fec744.rmeta
dashboard\target\debug\deps\libtower_layer-b9c1d30a49fec744.rlib
dashboard\target\debug\deps\libtower_layer-9e47e6698187b0f4.rmeta
dashboard\target\debug\deps\libtower-db60323367ea109b.rmeta
dashboard\target\debug\deps\libtower-db60323367ea109b.rlib
dashboard\target\debug\deps\memchr-cd1f79416fb9e16c.d
dashboard\target\debug\deps\matchit-5f9d19729767855e.d
dashboard\target\debug\deps\matchit-0e2571a127366946.d
dashboard\target\debug\deps\log-d1931f90c0b8f9d2.d
dashboard\target\debug\deps\log-0b2579e30ea9af3d.d
dashboard\target\debug\deps\libzmij-a825a2c509402988.rmeta
dashboard\target\debug\deps\libzmij-a825a2c509402988.rlib
dashboard\target\debug\deps\libzmij-7695cd89b4250926.rmeta
dashboard\target\debug\deps\libwindows_x86_64_msvc-c5c5726af64828cf.rmeta
dashboard\target\debug\deps\libwindows_x86_64_msvc-c5c5726af64828cf.rlib
dashboard\target\debug\deps\libwindows_x86_64_msvc-0eab875a340cafdc.rmeta
dashboard\target\debug\deps\libwindows_targets-feb0185103ed2597.rmeta
dashboard\target\debug\deps\libwindows_targets-b170585257b0d7b4.rmeta
dashboard\target\debug\deps\libwindows_targets-b170585257b0d7b4.rlib
dashboard\target\debug\deps\once_cell-6270f440ee974197.d
dashboard\target\debug\deps\once_cell-0e6203ca65831a86.d
dashboard\target\debug\deps\mio-f983884ae80d4bb3.d
dashboard\target\debug\deps\mio-91bc76668ca062d0.d
dashboard\target\debug\deps\mime-cb3f024188491923.d
dashboard\target\debug\deps\mime-6a54a23f5a8fce14.d
dashboard\target\debug\deps\memchr-e4027653c76c1049.d
dashboard\target\debug\deps\pin_project_lite-6601c6584e378b66.d
dashboard\target\debug\deps\pin_project_lite-4f6abec3bf329766.d
dashboard\target\debug\deps\percent_encoding-6e03319ebaec33ad.d
dashboard\target\debug\deps\percent_encoding-62d9e9a014bdc3c1.d
dashboard\target\debug\deps\pipeline_cockpit-13dfba804efdfb8c.d
dashboard\target\debug\deps\pipeline_cockpit-044981e4a38e84eb.d
dashboard\target\debug\deps\pipeline_cockpit-51d4e393be08bf91.d
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\0h38rf33ba77rog3kjf9ochht.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\03tog1smdz91n3p9t27jbu0du.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\1e1qk6szhcos4zx08ybx050en.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\1flr3mhjm741l8a29nc72qfrz.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\3883rsbd0s4wy3t0eo22w9ad2.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\2xit4nq4hubp6mcg403tp6h8r.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\2olrvv0jk254g8vqriemmwoph.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\2ocwh8khm62sj0x8n41nnniuy.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\2fn6n49zwaeaqc09jx4rh6n1r.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\28t4l81bb6nhfgitomu1xevb1.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1xvz90ws1gzncb7qubw9td76g.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1tftezvmtj894azrxvjqufpuj.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1qc0by1afmoe4kjsvkdxq7u3v.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1g2m9gsueuidf3e5t61duoupa.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1flr3mhjm741l8a29nc72qfrz.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1e1qk6szhcos4zx08ybx050en.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1ck2bs95i0ke4s8x100o5y1lm.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1c94jk6edmt0rz131ccmh3fq5.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\0te6g8iphnlsqjl0x55dtouz9.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\0k61p19jlbp91gl175btq7pkf.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\0h38rf33ba77rog3kjf9ochht.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\03tog1smdz91n3p9t27jbu0du.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk.lock
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4hzzimzdnfa61t9v9wy099fsw.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4dwx71jf2jjhxdqaa0xwmf2jy.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\40a97q2mgsfd2pfvbz64sgwg6.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\3xq4917x9ia3a83zetqydaqrx.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\3s82etdq628ujxzvis6b78f1b.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\3rhgtfz2ds0af1n4w208tfuts.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\3qu2w79s36gzyzoczb5tzh60f.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\3g0owu032tc9j8i3qp94tpqvq.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\39o7gnkmfn5wncmojy8nx3bu3.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\38x1p4aewvugja1eo1x8iuh3s.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\1qc0by1afmoe4kjsvkdxq7u3v.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4x2dw8aiacsaw63g3ebi2e3a3.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4wcfo7rbeheu5k2unk837c8e9.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4owseb9513n8nz6th84rw5ptr.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4mtxtvulk4hcvs3wgg2jc1br8.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4jcrwi2vbo9fbf763nq3jcctg.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\58ny4g2upmd3iyrnjzytky8p0.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4z80lvxi68ivxiheew9kmq78b.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4z0bhkwrxwyy6ppp2yss6dso0.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\59k0cqh9s0zx9yc4jeejmksty.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\5becrcf2rwoc3e2yvy5vqub7c.o
dashboard\target\release\build\httparse-7098725af43debd8\invoked.timestamp
dashboard\target\release\build\serde_json-7a48f5dd15f1571b\stderr
dashboard\target\release\build\httparse-7098725af43debd8\stderr
dashboard\target\release\build\serde_json-7a48f5dd15f1571b\root-output
dashboard\target\release\build\serde_json-7a48f5dd15f1571b\output
dashboard\target\release\build\serde_core-44927efd1d2be562\build_script_build.pdb
dashboard\target\release\build\serde_core-44927efd1d2be562\build_script_build-44927efd1d2be562.pdb
dashboard\target\release\build\serde_core-44927efd1d2be562\build_script_build-44927efd1d2be562.exe
dashboard\target\release\build\serde_core-44927efd1d2be562\build_script_build-44927efd1d2be562.d
dashboard\target\release\build\serde_core-44927efd1d2be562\build-script-build.exe
dashboard\target\release\build\httparse-7098725af43debd8\root-output
dashboard\target\release\build\httparse-7098725af43debd8\output
dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou1syw2az-0c1kmp2-3ef3j8l9i07jzr6b2hst4sxxk\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou1syw2az-0c1kmp2-3ef3j8l9i07jzr6b2hst4sxxk\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou1syw2az-0c1kmp2-3ef3j8l9i07jzr6b2hst4sxxk\dep-graph.bin
dashboard\target\debug\build\serde_json-5c13e3289fcb2e76\stderr
dashboard\target\debug\build\serde_json-5c13e3289fcb2e76\root-output
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\work-products.bin
dashboard\target\debug\build\serde_json-5c13e3289fcb2e76\output
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\ewawxt87ghjdhh6fjyp0yuvla.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\erpq12ukwjl5l9nh1m24svlun.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\en5scta7ruawnr46rlw78t1db.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\emkfjaqfq66esvdgu3wu2zsai.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\ebg5qnd3w5qrm3972tzt7yvph.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\eb7gkcd277fr4jxd83v7u4isb.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\ea07wxhid0k29g9213tq1sjp0.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\e7gid1uisoxlrbkzx6as8n8v5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1mj1chdqg000o90p4l77cbugs.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\e7eld2xf2cm23noior9xahczs.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dyjleoogcmla0frrfwz6juqsu.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1m9jofqk950d7h3q2vlapp6vi.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dvg6tyfz5y3rgjiew9xvlj2so.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1jm9jw6qplqou0zsh59zogd41.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dvfzu1a88jw8lsza21htmmbet.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1jdliu0bkfnssgayeqr7njt3y.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1hyqrjh7rissu9qq6cjm7bwvr.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dtmkdrghwklpj81utk8qbk90v.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1gjt0dwhlg5ygs9000h0p9l1d.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dnckv6ghrqfgcw82ljluhldnd.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1gcuphwsy2dumbjoqjgiaf160.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1fvpof0w4g8n8wdrlevfo6jk6.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dmix2ei2vuc0gg1hsqpj7fih0.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1fuiuhjykd2ma89trv8p9u17k.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dmgu2af45ndmbvrpgplwodupp.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1fke2t5pxkjdes63xk84c7jpw.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dep-graph.bin
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1dgf0v25dvymh0zd5fccoyjwr.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\danzzjqi2hhzv1e8wcacyryw7.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1bcadpi1jb34yz4m9z76xg9dy.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\d8i4cyc7v9kz5ppwouc0nag8v.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\178ldf0ctgape41poplllxab6.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\d7zy89hcgnofetzyclhowjy9r.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\14mvjefmmjdfhgduj62wbfeck.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1283gdcmhytketdngg33rch6b.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\d5ag8geexlpotab3pwuvfg7fo.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\11x63x0zi82s09t7u96s3ofr5.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\d26prd0is0fr4u0tohotuosmo.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\11o0ja8v1t14s9s5l2ousrfqw.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\d0k15zfdaohw2vvlev37kxlq5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\10p6slf9jmasgu268azukh6lv.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\cxb7htuttdkuwzmwoofcp93ua.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\10kt9jquis78zp1honlfh7nf7.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\ct8ip31yn6h8nkaxs4do3lwok.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\0xnhizmi0wjml052q735h53kd.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\cr62elfmf5m40bk77t5myb23v.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\0w034xn18wkt79qfer0ndm985.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\0v8ze0psbztwoiqfv0initzoz.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\0qhwakq5q79w4wuyh11yw97qt.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\0memgpikmnxqanxpiu1o185l8.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\08zdzmx1uxmke91csjnyf4az3.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\07a7b0cr7cujb0bam88j8y0oz.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\057b0bkxwbpznpiufa89qtwl7.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\043ifbstqdy9oz3qrjo8wm64i.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\00mk1klx00okdihr9mq2hbmot.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\0082dm80xnpmnioh4xtmitlki.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8.lock
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\cob354uiriym8zfois33dyrny.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\cflje3n7w9reko0me1j4szm6z.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\c9n75iah8qv54e7aabhvvhq7p.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\bxkq0p17p7h5rk1hpdku8yjfj.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\bvc4a3qghk0dfeaoeih4fhpzb.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\btkfhmvsds3qldtkf861dqnqy.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\bnlwnejwpnzm40okrmdvhkp9a.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\biyt1x1t3txkpm80xieev39ex.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\bh1cc1r6y1rnumr1s0dfzcbq3.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\bd382ireot55koffltn56vyff.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\bahz6dcuoh5xcci224h08754z.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\artvevlcvm2dl98w91dgbo95l.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\aefelfbe7xcrpszhn8n8kb48d.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\a6e7fc83dy8mozt2a0i5ox22v.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\a2zh543finocmqi1xcs8ucoel.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\a2cf0py4wjny1n12p6kfp2th8.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9zc265s6ajofigq8qp4e6j3o4.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9ys4eiegyws58jxgwoifya4ms.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9xhalfk4tlyf5atg0l0d2mcxf.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9xayr2um2u04fwbnvlkvq7azj.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9x3i6rdd58zuyn77mjn6lre9l.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9qi9swy529y8qunf0lkh5k9ku.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9q8kwn6ajon81sqp0v075dpq0.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9l9ww0vd3thhoro1wkm9f1uug.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9a483lfh482pbbpswd9fgsugz.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\99pticvv0xye93o7kxnxfknyv.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\96uu9etjwk76uf6xlxn54rfpr.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\92sygi4age7xlv1bqzjru62db.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\91zquhh3f3o4capwnyqije9dn.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\910fgragbjxuph3e4n2d7aco3.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\90t5zhzddw38b3dtstf0rjv5l.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\8zhfve159dptq3p99m10lksev.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\8qnb4pb7t3lc6f0kfwy46kf7c.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\8mvq9r0cl853kq7ekax0rs1mt.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\8lww185tsrpz1atzkcjhod4jg.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\8jhmxr2yo793kflby73ukbbac.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\89lo6bc5bpmhne45jff9ppfyq.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\86n434hyi8lu3xk47puza2dcg.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\866q24t5nbk7v5qmi0ajut9ic.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\82gs9t7mocp9w0cle7ncfwl8g.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\825bnz1b7727xg2vtwvqu5w2b.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\7zr7c21vjghau18hi7t7cdjg5.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\7vyclqqndzg8ku6czv5rfyz9u.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\7tvje8mspg3e3h9k7ldhwk33d.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\7nqs28bunl9ttklw6shm6jqsa.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\7i4z1355b5zc96sl17fbm74dh.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\7fggpnaq1996pxegsapi6j1pr.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\79busr5gvqt6lgfmvqdfr9moo.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\6rlr2yuxnly3lca1qyi8qbqru.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\6pthox2kbbl05uex34qfywi3f.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\6gecwnnr7mabpv9wio787vp7t.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\6e69mmh7l1i7rxzmmrcmbi3va.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\6bgejum73q8eb8ltrdfyditzm.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\5oaxjtolllfnz88tor3r3qc9a.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\5hvx9lu8i6v9vrucv6mj3twrk.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\5hdynz1rly32k6guke6odmrr5.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\5h18kgc1v5owfq0pvbsme010r.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\5d3sfd9b5m62831alez17tuha.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\554n1prxbftgnp9akllqt7uwz.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\54bs6tc4zkgysm6zvnig4at0g.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\53ejh2pza3r5yqcnjbvptyoe1.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\4vgwbrsut96wby5ee4nx38x3s.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\47xoam64lwh0g6m5iqju5hp43.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\3xyk43w41k15cp1js18p4qb2a.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\3w4vhf92rt2ndm58w1kcko9gw.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\3vx7gfdzolffavmcr3qyki6oj.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\3sj89ebz6wx54t91js98wrn86.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\3qnrjn0jqt2ucz1has96i3wkm.o
dashboard\target\release\build\serde-489563cb2206507d\build_script_build.pdb
dashboard\target\release\build\serde-489563cb2206507d\build_script_build-489563cb2206507d.pdb
dashboard\target\release\build\serde-489563cb2206507d\build_script_build-489563cb2206507d.exe
dashboard\target\release\build\serde-489563cb2206507d\build_script_build-489563cb2206507d.d
dashboard\target\release\build\serde-489563cb2206507d\build-script-build.exe
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4mtxtvulk4hcvs3wgg2jc1br8.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4jcrwi2vbo9fbf763nq3jcctg.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4hzzimzdnfa61t9v9wy099fsw.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4dwx71jf2jjhxdqaa0xwmf2jy.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\40a97q2mgsfd2pfvbz64sgwg6.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\3qu2w79s36gzyzoczb5tzh60f.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\3g0owu032tc9j8i3qp94tpqvq.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\3883rsbd0s4wy3t0eo22w9ad2.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\2xit4nq4hubp6mcg403tp6h8r.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\3lcjxvcn8dtm7wao02mwb4hls.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\3cs4sd3810c31s5hki636youv.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\2qrqih1za6hc34em9pgyr23us.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\2qeokr19gfhdbrgh2xk9enlv0.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\2kt3ol0hbokvh0gdljq7xq5x7.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\2ho6rqb7vs015lbyhaduy0svo.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\2fcw5y4ts1xpd0dtkc2toubsc.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\2e6xekuqdpzbajvqf1ltfepl2.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\221ncusdu3gnlfsqlftr85pyn.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1rlpy1apt9pxc76kpj69rb49v.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1pqk454u5lzi2yhm7ftajzsiv.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1msirapybr6xtlpfjhwlt2mvc.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1ltw3zrfnsi4exxes9luvo6po.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1f9e06rudtyv4zv1os0up282v.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1dj3sumfcme41208lsvv5my2c.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1bmsv8mcnf99ln2pid86bjcqw.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1988p8os12ouuvqqladlv9qfu.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\18677wsl7gc08okniohgzu7bw.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\12y9t6smnbefeqy1hvsxitxlh.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0x4xkvirmcrznuo7wq2q1xypu.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0wz7dx1em2jf9j1wo6equly0s.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0whyavag971r3dk6fs33fo4o4.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0v4jwua6v33n0v8lcgcqb0f4g.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0q2g6k9j0qrmu5s9zwz76bebf.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\2olrvv0jk254g8vqriemmwoph.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0f1zt7ib8xu00j52b4qx1b4pv.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0cgx1p8zsmtrkgrkae286i5ye.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\09ye5px6r575eqck3fxm2n4xb.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\2ocwh8khm62sj0x8n41nnniuy.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\08x2u8cysthirba4jw7iehose.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\2fn6n49zwaeaqc09jx4rh6n1r.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\28t4l81bb6nhfgitomu1xevb1.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\1xvz90ws1gzncb7qubw9td76g.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\5nx6do46p70nzjyw48nzjd2u7.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\5mmotb72u4dczaaebzqmuur5p.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\5becrcf2rwoc3e2yvy5vqub7c.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\59k0cqh9s0zx9yc4jeejmksty.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4z80lvxi68ivxiheew9kmq78b.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4z0bhkwrxwyy6ppp2yss6dso0.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4x2dw8aiacsaw63g3ebi2e3a3.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4wcfo7rbeheu5k2unk837c8e9.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4owseb9513n8nz6th84rw5ptr.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0746bak9olfbbg7ub1bmpe3pl.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\02xml6n2fs1226xh50vbdby6j.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\6bc2gjrxht2u6hoayqb3n9b25.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\6a5cydw2eip8xt37wiwtvp6uz.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\5om870gjei4rqo1cd3u88y245.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\5oeju6ovoi337i7wc8wbhggv9.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\6btaob4py2ko1jec1p50vdpqf.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\6bsd3hdpg33k0vibv41nrrjsh.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\6ed1opwn86r4s0hjya3035wm2.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\6olj6qzt4zlq29bsrb4w8j7kp.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\6rxdxvw16dqb9avgyazgrk7b7.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g.lock
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7dz5inoedig9i54key39c9yho.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\79rf6sxypbiaxmp8igudndt1e.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\77l6310trxfcajno0skhw10qh.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7682k6vpo294cael9qqvjyuqz.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\75yemnf7pngu35t3rptbmjhmg.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\710a6rzdtmbc0sfri8vrf6mnt.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\6rxdxvw16dqb9avgyazgrk7b7.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\6olj6qzt4zlq29bsrb4w8j7kp.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\6ed1opwn86r4s0hjya3035wm2.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\6btaob4py2ko1jec1p50vdpqf.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\6bsd3hdpg33k0vibv41nrrjsh.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\6bc2gjrxht2u6hoayqb3n9b25.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\6a5cydw2eip8xt37wiwtvp6uz.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\5uwmm4qs3sfu7pi5xlmjv1akr.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\5om870gjei4rqo1cd3u88y245.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\5oeju6ovoi337i7wc8wbhggv9.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\5nx6do46p70nzjyw48nzjd2u7.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\5mmotb72u4dczaaebzqmuur5p.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\85kfwb81yecfut312167rda61.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\8433wtiwd9qa72h45gpz0ev2h.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7zktx0ujji5nk6sy5ji8bbf2i.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7wdl3zgrv7pulj9kmukoas635.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7sohkfwad6o5vur6r4lg9fke5.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7ooo0n4pmls2mmt6i1aes4axh.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7mzw5etbmwrlcvp52xp0n6hkf.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7ibrqn8su2d5b4iw8bzfhe4ok.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7gk3jm1ocfgyrjd3jjv5ky03s.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\710a6rzdtmbc0sfri8vrf6mnt.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\8isp536sio0r3z0u8bvse1l71.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\8f3z5wgowczacoztqyw6t28h1.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\8e6efkvz9r2i7cebtx1lzn31y.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\89pudccdnn4vtc07ydvhtiuxb.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\860l5s25klifmgv40wqto9gkz.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\8ozdrdh035qwl8r973vrfhl07.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\8k53j3m70ih3hyyy2o3dquy32.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\91ff34sbewm5l9e2orw5pl9m9.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\92jasagxcnynfzhd81n4pemru.o
dashboard\target\release\build\serde_json-7a48f5dd15f1571b\invoked.timestamp
dashboard\target\release\build\serde_core-bc6d3c1c749f001c\stderr
dashboard\target\release\build\serde_core-bc6d3c1c749f001c\root-output
dashboard\target\release\build\serde_core-bc6d3c1c749f001c\output
dashboard\target\release\build\serde_core-bc6d3c1c749f001c\invoked.timestamp
dashboard\target\debug\build\quote-5f7746825aaa2f2e\stderr
dashboard\target\debug\build\quote-5f7746825aaa2f2e\root-output
dashboard\target\debug\build\quote-5f7746825aaa2f2e\output
dashboard\target\release\build\serde_core-bc6d3c1c749f001c\out\private.rs
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\f21txr9f6la6rewlzl61cp77b.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\evnj08sqt02ud1ww7dkoc20yv.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\etcgg8ft7hn9oreederay5lf8.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\epg6p1d4mi1s85mb5vjbcd1m7.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\ebhq931dw3reu7rj5c529h78g.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\ebhje7mh8vqy9y7mx8fdn2stm.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\e4zglxb7el1kylxtxjkj77yku.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\e43520br99voajtv9jmsqpmfk.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\e2rc2ptuyzhj3h73wcmvlicus.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\dz8x027vnsn4lie4qn75vdlic.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\dph869jlsihdrt36ts9wxhoih.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\dlx80d8vii6ee95z66djk1fdc.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\dep-graph.bin
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\cw40gmbhx27h3wf1tp019y5ka.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\cu4ne7wd8g6tiicahp5xhzygu.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\ct9828q8ufznxfh8kc6s7le47.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\csacmuhaboaymnj70y1qgu4d5.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\ciff9j5mk8pq7riv9x5v6gku0.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\cd4pqq0xl6bcrtvmrorlps5v2.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\c2ban0wm737kgfm1s5tuvokaw.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\bxb6fmse27joclzl1syxdaoyp.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\bw9hopw9veqrgekptnvgm7trb.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\bnk4jrhrtfv3ddf7brbpq1v60.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\bk615xt4gchnhcg31mn80phoo.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\bjhbrzmdjtmzy8z4fx0tfp6ko.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\bg68130d566emq7lq979gyyvb.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\avoev14dtmp58x2i0pwewtcwt.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\afrpdx09rx7r4oh4jscv8qf4d.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\act0xlkyd0lis52bgyltt9ils.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\ac98ni8jv5wmt4xu4499118r4.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\a8xsg7zba8mw3akdirwyto422.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\a6hjeeue2sqsl8ar5d1f83ix5.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\a4d8lvh022t2ir6iou32m8ofc.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\9zgk142v8d6l1u8xnrq322rac.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\9senqejxisig25b04cbaf8xgs.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\9s0qvemo8kj1v28xybhfnfdcv.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\9kf1o4g0i64w96vronexmrgp8.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\9gg3l6qbzjwxe8tcihsxm9pb8.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\9cvc0q49hsggoac39byv6257x.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\9bz5byj66iscj3ltgk5lpb0j3.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\97ulk1zj3akp8j31fwupmwdgg.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\94rnvqhzfl155158vcg34wr74.o
dashboard\target\debug\build\serde_core-e3aef1695dfefd71\build_script_build-e3aef1695dfefd71.d
dashboard\target\debug\build\serde_core-e3aef1695dfefd71\build-script-build.exe
dashboard\target\debug\build\serde_core-e3aef1695dfefd71\build_script_build.pdb
dashboard\target\debug\build\serde_core-e3aef1695dfefd71\build_script_build-e3aef1695dfefd71.pdb
dashboard\target\debug\build\serde_core-e3aef1695dfefd71\build_script_build-e3aef1695dfefd71.exe
dashboard\target\debug\build\serde_json-5c13e3289fcb2e76\invoked.timestamp
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1fke2t5pxkjdes63xk84c7jpw.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1dgf0v25dvymh0zd5fccoyjwr.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1bcadpi1jb34yz4m9z76xg9dy.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\178ldf0ctgape41poplllxab6.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\14mvjefmmjdfhgduj62wbfeck.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1283gdcmhytketdngg33rch6b.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\11x63x0zi82s09t7u96s3ofr5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\11o0ja8v1t14s9s5l2ousrfqw.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\10p6slf9jmasgu268azukh6lv.o
dashboard\target\debug\build\quote-5f7746825aaa2f2e\invoked.timestamp
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\f21txr9f6la6rewlzl61cp77b.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\evnj08sqt02ud1ww7dkoc20yv.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\etcgg8ft7hn9oreederay5lf8.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\ebhq931dw3reu7rj5c529h78g.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\ebhje7mh8vqy9y7mx8fdn2stm.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\e4zglxb7el1kylxtxjkj77yku.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\e43520br99voajtv9jmsqpmfk.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\e2rc2ptuyzhj3h73wcmvlicus.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\dz8x027vnsn4lie4qn75vdlic.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\dph869jlsihdrt36ts9wxhoih.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\dep-graph.bin
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\cw40gmbhx27h3wf1tp019y5ka.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\ct9828q8ufznxfh8kc6s7le47.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\csacmuhaboaymnj70y1qgu4d5.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\ciff9j5mk8pq7riv9x5v6gku0.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\cd4pqq0xl6bcrtvmrorlps5v2.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\c2ban0wm737kgfm1s5tuvokaw.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\bxb6fmse27joclzl1syxdaoyp.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\bw9hopw9veqrgekptnvgm7trb.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\bnk4jrhrtfv3ddf7brbpq1v60.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\bk615xt4gchnhcg31mn80phoo.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\bjhbrzmdjtmzy8z4fx0tfp6ko.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\bg68130d566emq7lq979gyyvb.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\afrpdx09rx7r4oh4jscv8qf4d.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\10kt9jquis78zp1honlfh7nf7.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\0xnhizmi0wjml052q735h53kd.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\0w034xn18wkt79qfer0ndm985.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\0v8ze0psbztwoiqfv0initzoz.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\0qhwakq5q79w4wuyh11yw97qt.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\0memgpikmnxqanxpiu1o185l8.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\08zdzmx1uxmke91csjnyf4az3.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\07a7b0cr7cujb0bam88j8y0oz.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\057b0bkxwbpznpiufa89qtwl7.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\043ifbstqdy9oz3qrjo8wm64i.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\00mk1klx00okdihr9mq2hbmot.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\0082dm80xnpmnioh4xtmitlki.o
dashboard\target\debug\build\serde_json-3c58f023c09ff661\build-script-build.exe
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\227rsf1c5dp7x6jy35uwvf4v5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\21vq8y4jnqbvbgy33n7dohn8p.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1zrw5tlztd2kwnpwoi29diyza.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1wbkh13kf8c1b7clhoui3f8yl.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1u80tux0cxgze0plt84eswzw9.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1tsh6j30zr7soqgkbr5svntgj.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1ss1z9g2w6ez9uujkdkdu57zy.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1mqiffhxxwxmu48g1xdta7i53.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1mj1chdqg000o90p4l77cbugs.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1m9jofqk950d7h3q2vlapp6vi.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1jm9jw6qplqou0zsh59zogd41.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1jdliu0bkfnssgayeqr7njt3y.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1hyqrjh7rissu9qq6cjm7bwvr.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1gjt0dwhlg5ygs9000h0p9l1d.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1gcuphwsy2dumbjoqjgiaf160.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1fvpof0w4g8n8wdrlevfo6jk6.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1fuiuhjykd2ma89trv8p9u17k.o
dashboard\target\debug\build\serde_json-3c58f023c09ff661\build_script_build-3c58f023c09ff661.d
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\a8xsg7zba8mw3akdirwyto422.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\a6hjeeue2sqsl8ar5d1f83ix5.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\a4d8lvh022t2ir6iou32m8ofc.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2mlzk3e8c123eeulj45ysjfry.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\9zgk142v8d6l1u8xnrq322rac.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2k6tktz3wwe3gqr1xzwjeqkq7.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\9senqejxisig25b04cbaf8xgs.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2jlpznxww9rfefmrw70y0wn7w.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\9s0qvemo8kj1v28xybhfnfdcv.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2h9asmtj0kxheeczg0mt6lb8z.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\9kf1o4g0i64w96vronexmrgp8.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2gmz0oox5y3dpqf23tu1ar7pj.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\9gg3l6qbzjwxe8tcihsxm9pb8.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2799pn7vbruesfiwvt3ehzw8e.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\9cvc0q49hsggoac39byv6257x.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\26sah0wmzji6ezgefxie2wwgy.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\9bz5byj66iscj3ltgk5lpb0j3.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\24tr0bj51mokx5qrfsiwajzqn.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\97ulk1zj3akp8j31fwupmwdgg.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\22i464t9423prov22k3smz1f1.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\94rnvqhzfl155158vcg34wr74.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\92jasagxcnynfzhd81n4pemru.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\91ff34sbewm5l9e2orw5pl9m9.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\35bio63tsy87bfkm2sxre2q2d.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\8k53j3m70ih3hyyy2o3dquy32.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\34qru0g0f3pi4osqk0fmi0wir.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\8isp536sio0r3z0u8bvse1l71.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\324m4i0ykpq9bg6yk293usn1e.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\8e6efkvz9r2i7cebtx1lzn31y.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2z0ana3qwhuisxiavzyhfoox4.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\89pudccdnn4vtc07ydvhtiuxb.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2rgrvzgptkaq9uowc4vwci9ar.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\39s6jywzr6gvpyt4ox0pohwla.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\38qpcw4jx0p0mdtm3o7f2sv2t.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\360kyql50kkxmwek4q1e9jb2q.o
dashboard\target\debug\build\serde_json-3c58f023c09ff661\build_script_build-3c58f023c09ff661.exe
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\860l5s25klifmgv40wqto9gkz.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3bk1ym5wkogrvbveq1h6fm5mz.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\85kfwb81yecfut312167rda61.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3cnr9r3pfafrrg8ldpkd9kp80.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7zktx0ujji5nk6sy5ji8bbf2i.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7wdl3zgrv7pulj9kmukoas635.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7ooo0n4pmls2mmt6i1aes4axh.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7mzw5etbmwrlcvp52xp0n6hkf.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7ibrqn8su2d5b4iw8bzfhe4ok.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7gk3jm1ocfgyrjd3jjv5ky03s.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7dz5inoedig9i54key39c9yho.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\79rf6sxypbiaxmp8igudndt1e.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\77l6310trxfcajno0skhw10qh.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7682k6vpo294cael9qqvjyuqz.o
dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\75yemnf7pngu35t3rptbmjhmg.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3ik3st6vpde83q9pt2kwbwkyl.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3gkj726eejvps1a3e8cjwckzc.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3dnuk77ecpsekj1z4p28v52o9.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3dgdb7nbfkxlkp2eh1yzczalf.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3cs098w4ho48ufgfxdnl2xyvi.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3cnr9r3pfafrrg8ldpkd9kp80.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3bk1ym5wkogrvbveq1h6fm5mz.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\39s6jywzr6gvpyt4ox0pohwla.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\38qpcw4jx0p0mdtm3o7f2sv2t.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\360kyql50kkxmwek4q1e9jb2q.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\35bio63tsy87bfkm2sxre2q2d.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\34qru0g0f3pi4osqk0fmi0wir.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\324m4i0ykpq9bg6yk293usn1e.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2z0ana3qwhuisxiavzyhfoox4.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2rgrvzgptkaq9uowc4vwci9ar.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2mlzk3e8c123eeulj45ysjfry.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2k6tktz3wwe3gqr1xzwjeqkq7.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2jlpznxww9rfefmrw70y0wn7w.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2h9asmtj0kxheeczg0mt6lb8z.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2gmz0oox5y3dpqf23tu1ar7pj.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2799pn7vbruesfiwvt3ehzw8e.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\26sah0wmzji6ezgefxie2wwgy.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\24tr0bj51mokx5qrfsiwajzqn.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\22i464t9423prov22k3smz1f1.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\227rsf1c5dp7x6jy35uwvf4v5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\21vq8y4jnqbvbgy33n7dohn8p.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1zrw5tlztd2kwnpwoi29diyza.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1wbkh13kf8c1b7clhoui3f8yl.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1u80tux0cxgze0plt84eswzw9.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1tsh6j30zr7soqgkbr5svntgj.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1ss1z9g2w6ez9uujkdkdu57zy.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1mqiffhxxwxmu48g1xdta7i53.o
dashboard\target\debug\build\serde_json-3c58f023c09ff661\build_script_build-3c58f023c09ff661.pdb
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3cs098w4ho48ufgfxdnl2xyvi.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5h3umag9o0vaz8o8nc1djbn8s.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5dmwbx2hqrv8nvffcopu94v4a.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5d3o6ywul1io4uhyi776ehrdi.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5cxcy2elt0aa0ebtrhw0jkkpa.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5b8hfphissxlsdcuisjffk7sn.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\59cqst6xz1ehxzl8te9xof5pz.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\57fgnrzhef2loyeu1463h5qyf.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\56j1l9g8y5783394k46qg3q3q.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\54k89wkd1vdvekytgtkqq9rtd.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\537lr11i4h4zfz1purii5q2ml.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4wma3xysjdqe19mamlzequrpi.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4sy3v0l8qfv8o03ldr4wqwrci.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4sw0qcaqta13yncu24nxt85xe.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4qpw9m1h7xlcqqpa4qnlgdcto.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4osnyabkf6c2zgdgwi5y3gk7f.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4o0bm9pv1vo3xfr2mvzgl47rk.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4n39o72h2e531x64so3fupblr.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4m2eunarftflq7q6rznkc9kpr.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4ka2abkfmdpvgisno5uh8as95.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4jzytq4ip684nuljitdkzvad0.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4h5wwzhusgq8ak57b90a4kkwz.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4gnea9flfvv92odjc4cb7v3g2.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4f3li89x9y1497yn9jqbajltq.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4cwc7il2alky2zswsd0pd1d58.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\47ejvcefnjl1nv90qf8fpf68f.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\46igy8gcd20cmu48n6bobjljt.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3uomuyk0jr37oodtc7kotqyzi.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3u88hsrjslqfiosjmarrv738o.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3qd6rk23e465bzvtlfwibtnr6.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3pjs5qjtj1qglgkzpj06och9y.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3phh2y57aq6n0gceptwo9oq4c.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3jlkxxya2pyvpj962hl8qzl5n.o
dashboard\target\debug\build\serde_core-fbcb3c528aec0d9d\invoked.timestamp
dashboard\target\debug\build\serde_core-fbcb3c528aec0d9d\stderr
dashboard\target\debug\build\serde_core-fbcb3c528aec0d9d\root-output
dashboard\target\debug\build\serde_core-fbcb3c528aec0d9d\output
dashboard\target\debug\build\serde_json-3c58f023c09ff661\build_script_build.pdb
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3jlkxxya2pyvpj962hl8qzl5n.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3ik3st6vpde83q9pt2kwbwkyl.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3gkj726eejvps1a3e8cjwckzc.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3dnuk77ecpsekj1z4p28v52o9.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3dgdb7nbfkxlkp2eh1yzczalf.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3phh2y57aq6n0gceptwo9oq4c.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3u88hsrjslqfiosjmarrv738o.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3qd6rk23e465bzvtlfwibtnr6.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3uomuyk0jr37oodtc7kotqyzi.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6e67rv5p8ma8ryna33a95vpgn.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6cy8j9q2tr0t0isb8leircruf.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6crzwit9eqrkzvd267u6enzdu.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6ci0nkpljknlfhb87j9u0lnsd.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6bpu1lreggyos52f48nq13tbk.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6bd78nq3r4p2tyd011rszte9a.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6a0dney1xkb5cl4jnoyjwgno7.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\68w1xy83tbir6ht3tkgrfg76n.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\61f8jwzagovvzxe0ilots3bdv.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5zbj7ssgl0fo83z9xs0cbybon.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5whovdyrgkjsm6q2pelan2uso.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5s7dotxsnkqsyskgd3da4k5vt.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5qyh1e0g0nblexg17e7vsk917.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5mppun4yqgyf1k5yvps7bd9fu.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5lc3oj0bh7uxc9qaemlqmalpy.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5lah17necd9nlfnffhtiosbam.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6y5lx6q6cg1t8l7dql7aaxx8b.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6y1b9r3el97n0c3wjg3151tt6.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6xhc94s9plr3wpsy7p8n4z85w.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6rb4x6t49w1o8tmrjfues4oyi.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6kxhid83jfdwlefhg9ud67bpg.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6kqli2sf6a79q1y91j7ds2aqp.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6fpm0sj9lcdkbu8qlbk1c50xg.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6e87xzrmrinh8xmcval65whot.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\46igy8gcd20cmu48n6bobjljt.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7kaq9xzypnjt8jmew2d068xl5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7bcjilo4r842166qyz33jhrgv.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\75qiq2cm0fq9mt33skouosn60.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\749efj0rggye8aqgvtaep1mhb.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\47ejvcefnjl1nv90qf8fpf68f.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7lz6f40y5m1ewzryouh8ux8cr.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7kiy6p5tlhlivodtg62td4eil.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7niw1mhncpjg9ipl8wp2c0mj9.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7q6x7nzu2s85mhy274gbn9lhr.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1hhgf7dm1ra8brkoadthbt8ae.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1gsxq7qvamhcdvtg1iti33ill.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1f30h4e5acohbqab2zq5lb58q.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1ecvsl4hon4outpie5kqo02zu.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1caywbc6w6py80eswm4oyizq5.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\12fnvkolu756sk2bngow3yygl.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3pjs5qjtj1qglgkzpj06och9y.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\11da1zbokfm1prcnf4o5oyxag.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\10exe0fng9v6wlwl5o7yhktyx.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0v6dvww3q35305drr32kny7c3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0trui8bpr91e01zhw9d3mwn2f.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0sx3vx958nvy4hrywdcso144l.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0rs2w100ggv9z2uivgmciognr.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4cwc7il2alky2zswsd0pd1d58.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0o6nwuho8nazf6u7pelqpw8ni.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0n6cfddb101avnyuu6avy9rzd.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0lfl18c8dumn5vgndwjndn4l4.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0jzof69dwnp0k88ez9uaphvx2.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0jv4ebrikmgfk4knp334ognrv.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0glnp2946zvxi6fk2lrdt0u3b.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0ejxj3kkgdc3ncq9iatmc7iph.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0d4icljfieqab4eqbabirsxhk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0cukg5i9zh47k30r8xatdkwdc.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0c94ktljjru15jb7hs89xwjmh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0brq17wfrkz32hqtcquln5ens.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0blqm3uyyckcdvzay609gdsz6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\07k7do1ah16vnatajl58nifl3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\07a2c14o5kkt1io80mzxocmjz.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\072e62xnttm6xiuzaajg3zf03.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\06pttui1ycqpx5wzuqsnnxs2j.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\03d8r2ipn6lw6glay872bmq2u.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\01qlreywgg6ty3yrppmvz029v.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q.lock
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3r5iwma0uer98ic9gn40n5fis.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3ki90yhnwvdntw8hyhzzgq832.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3htz308j16whwqcjgxxkdssto.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3gnm69u9bw9ypqk28xr872t4x.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3fzvc211taq05dnzvprgc7zcu.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3fqmsjp1cilhgpstm6xz6tz8s.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3ecpwlq5nwjumj4idiu79tf1a.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\38j8660lqyn6dvptt6k74j1sq.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\36umvyanpfaleag5r0z0komda.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\36f86gmzfqvqivyomtvjq2vqk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\36a4wbbri49ll9z2l84zm94px.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\369x11mqanyylmqf69fzf8due.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\31xc41qz5q4iq5bbmwpid0k3r.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\30s5wz70mwn67ep0q3yhnle2v.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\2z03swbr266rgpvgd22drxlxx.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\2lgfhs1un7729a587nlqfhm2m.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\2jngrtxsnb4np9qpagm7ztyqd.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\2ajea3ins55p02jgg608uyiqe.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\24i4x1kuygu3882s31z8x6a3e.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\225t61vlzp7hco0pol5qnsa3x.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\21lrkbfa6csnlay7fhmzyhz3s.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\200z5sdugaq48fmbof6vp3lw8.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1z4nhmxgcg7wz515ddfcbbywe.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1ywuhnwgfzljrqr0q15r7xpk8.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1y7i7wcadkcwypyhw8aqn8qr4.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1wyv8yih6z0nxkcjxzj7ox298.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1w0qep6kelqav1zlsauf9ixjl.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1utew8fy5umduc8posaxojiz9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1up8x7hfgsc7qi3w9i7c109zf.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1t89yj7dnl8xocn2nunagcs65.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1ofnr8oru9tbehodxry1f33ut.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1nseoll87bmb2wtpfhdfmscsx.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4f3li89x9y1497yn9jqbajltq.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5d5yjz66c6vvf6cspqz20pw8n.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5crpiwydvzqkidxtcrb9lhnwe.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5c03dnd5wqaqx3vda0xho8lvz.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5az2rdtasa5ckxt8bwld6fqkg.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5amsv4yzigzrla3zaxqdj9yxw.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\57jcx9gnqy7u7m8eyb9bh25zz.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\54tvrdnd1c1f6izp2kba1qlai.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\50blrmpiktlehnym98myi1qck.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4zwj7fm15kndgkb1ib84aom32.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4woljsxlosuk03f2nahazn6vt.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4sktu8yttl607brvrjrqg14im.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4oqzn3ko4puu9iebwv9acrkp9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4oeddflm346dhbw2prmbcihrt.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4oavfwy5hkp5827lc73h8qh26.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4nuyn33vcy23e1ef7rxqvrxkh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4n55ecci6o1lkoc1yp8qv5wp3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4kt1a1bgt55jqmr50ntni65c7.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4j8n9sopam81awitx0z6n4how.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4ikbdnl2vcvkrog7su32e90xk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4fiohdytqi57ujxmaphk5puv8.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4fefunqd6ff00lqhyknwgpmxn.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4f7ul42nvw4hh77c8niwfbnq9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4f1sy3f92smpivbluuycerylz.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4d3fyvgz59gp7cp319bxgvfvy.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\49rf5ps9ga9d2ftynwsk13ink.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\47n0ql3lbfo1dbf9tazd6cffs.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\47cnvr0onqgxttg0k6qlbd1p9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\46pz6y9xrm7le6nnelbjotu6m.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\44o91lwq33eqv00edvada3gka.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\43a269gkgx2x896xj8b1oaxsh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3z0ip3q6ip6apj0z7zprpat34.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3yu4cf9hcipfmsypo6smvc5oq.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4gnea9flfvv92odjc4cb7v3g2.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4h5wwzhusgq8ak57b90a4kkwz.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7f1tjnblf1stdwog5t1kjcgy6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\75kqpe2cugbxxfnpsjnjmghlg.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\74dl95rvu4ytxr5932a3l8sd5.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\72uvzrt1vbv7r3tshjqq9pahg.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\723sqyktoy75j8lg75j5sjmu6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\71g9iehj5asatn8mine75dryz.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\71dl5wmwhyi8eodv3xhdg5lmm.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\71dazcr4qhadfwb4s6fh7wto8.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\718soofttnhkxvbhzk6fwafpr.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6zdqoqy6zvrg8lfz27ev54s1f.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6z65oz3qblp5fktotrwi7fea1.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6z0wug6nrx1g28kqhekm8vx9e.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6r7ond494vocloylmlmlnw0jr.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6p3x9xq3prlxx72xcwlct9xa6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6oakss3v2t1vj91blpyw1h0ox.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6mxhe2j6mesg12gl37m0e2vb9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6je2bjbamekl7w8mv4sn50lzc.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6euzjw6qx6tibr0ofx7ttdme1.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6e25bx88sr0o4v3wpldvrngtq.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6c2tbxol0ryf8gment8r6eynr.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6bpjdm7j4ddpltfbxppsld53e.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6939u68c5culxtesmrgqkl34r.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\66jdikhp7x2uzqmhcglldu5yx.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\651cl5h1plojryk7hv5sw5reg.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\60mdbuly0i6lmbhiqrhxpiuim.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5ub9l6xz2y2zfiv2zby3ngw3j.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5tuue16esngjdw05dw6pin358.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5tkgp20en9fnps1ghboc7z3fo.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5mvwu7h4lz7ti2v7kggb9s5ge.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5iojxaeup2nlljtjonovut66a.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5fdntem738ag10pz1tcuu3qae.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5dp60yzwxjhknf2bpa9qhg498.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\9apooys0b28agd2za2xu1c9fx.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\983icmn3fqs4hksfbjb5h498m.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\93z8zqyl1hn2ufa2gh7fq0rkl.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\93fk0mg0iyn6144auvln6f5v9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\917k2pjfjowe6brdt20lt7o9r.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\911ixnh0s8sqevd24xjzhlqh3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\8q04ubba2ulkz4xebzskfe1ch.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\8ptb6vc5cjzizpqqoieo6v2pv.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\8ph9dcp1u2dre8ifdzzavprxk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\8n47nwkuqksertyswihvic7s9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\8fsfmea9tagotgcm0ujcll0r3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\8ei0ioxcz5e8tzhwjbd7gnvdz.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\8aebbkp1ecvfauur29rm9ooy5.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\886f6bl2ztynrvav4jxvco32n.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\85ob8ju0gfkqik05ne3m1vtky.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\859b0zritbfflcq0qocni02c9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\83yn10di8ctnixilhljnzwep2.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\82p1e40y08tlgy8916alaiu93.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\829yt5tz7ywwz5m60t8iphlxs.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\80o6thozobca6q1c3wl1c79rh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7v6fqs6yjol0r0ivl9shx9ujh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7txjdgfcex7iiho45fhoc6c6f.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7ovvzeyu7yl0ehmpb81g9arbj.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7mpvbtur6yulz0ulz5gz3ddkg.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7mgep4n11iddx4qkaoj4u5z9b.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7mcn4fw4m1hf6r0hcpbdqo7nc.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7mbc4e3u81gm8d8lbrzlnuv34.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7lrnleyiwc8igmxslyjv0qs4h.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7l5uqyeyao9w3w7617vwdboxd.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7hcgttgfu4mgz4azj7cxnr38u.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7fv9o4s5gnos3cqq3ajzegc47.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7fp9y8vzdx1tcmb6337d6i96t.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\blh9ggn7f070eozey3m6wepzs.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\bkio72brbs9dd3m9vxgfflyvj.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\bey6okxh98v54hsq79tu5lut0.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\beo29f0z9le0ptij6tgja528q.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\bcbcfwdukyu6o82jmctdc1qmg.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\b52svsutbxl67lx9cjty3edtb.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\b382se678cp7vapetvsy41ydk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\b08ies16qwfh8v7yfcxdx75cr.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\avd7rnbkikr276q4odpw23pyo.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\asn5yev6y2a1xac4o2jg5cs6w.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\aroutpytl7ct6vdgmzmpsnqtk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\aogzq2vw595wqjj04sui4vseh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\aof0wayqsnw6bxczie3bjd7f1.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\aivovlip4oe0cnnbrowomlw6m.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\aiqrvk4cqpus9pq68um7hhpwy.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\aiil7khg6yiwn0hphnz20gr3g.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ahdjlfupvr6laixu5qokt0kqt.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\agtc2ea1js6zgl9eyi7x5rwzh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\adfaqrxrnvewpzgbrhh814cos.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\abs2dqwsee91zmqtz2kadlc56.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\abo60r34imfmef1ujeuygw3x0.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\a8n5lpl9wyfl76ye5c6vw4419.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\a7gxfauf8o07kpf28gh7g3w4n.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\a6r1bal87sq6nevx942n9gls9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\a6q03m19lbucew8w4csdnqvw8.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\a3o8ika2982kvsyy5bo129uao.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\9yvxs9g2u3sbivjlz44uvl9h6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\9qv5ciebqcjh9jam122dijmve.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\9pzwyejyvm6syn0dzgrpasplx.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\9p322fvqozfnf0bu3vw8vcotv.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\9gkmh8chc7lwvg7jpjuckrlyu.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\9cg14wc4xcytuajs4j4nxgs5p.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4jzytq4ip684nuljitdkzvad0.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cruvgq9nhec5j980lva4op2lk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cqlue9zvmnes0iyxsladvhwbj.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cqizi4yrqiufm3g39huuy6h20.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cmbmpcoxbq84ed2xl1v0pzba2.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\clq67654wqwskwo8sc4kjz0j6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ck1pt3v4rjg0xya2zmw3vud06.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ci5ttc7orycdwk3fj7cx8gx7x.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cfbs5jy7pnxkwd6b57wf02vlk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cerxe1faebsmy7uroyesvhcxb.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cer11s06achurt8xl9303yo3n.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cea8fxmt9wqex3kc4mupq63i0.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cbve8j1f2cle966aq2fuqcqcf.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cb4e8zfk1g5cdns454381cbix.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\c6dyaaudckoue9st00i2umw4z.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\br2qcp009gqohltew40pql18x.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\br0q5sg50p1zxydh1p2fy6jcy.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\bpah1tniu4h8izi89b5i6tcl6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\bny4rsiyqprjrrdb5jy8z473a.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\blyo6bk9io22rs5aywtue8j5u.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4ka2abkfmdpvgisno5uh8as95.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\d1y56j8sp53tnd0zvbxpbeya0.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\czgn1ot3glz49rl2iqhkk9lqi.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cz009ayzlc6uplolq8c6e7vtv.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cywzsdfhjfwlggs0dasi342i1.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cynqyj240swsl92z4jvvsi05r.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cvfamr55e92c3oh3osfy45529.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cuszg5pit8juj26yo1mwpwm8g.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\csrey693i8a0ha1fbwr7awsy2.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\csaxgi3vj6tj6vyfhzrd4t8to.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cs4jcb44h1jv8mz11jbhdhep0.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dhet0hj1q8ebyuafcpt5o9hth.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dfnu0qup6qx26tgakf53zczs2.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dfgsv602tppvjtp13lf2lke99.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dep-graph.bin
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\d300wc3vmxd4glsz371wbw4kp.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dm49puzw80fgujpozsv3n774u.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dk96lf8sbnyxbrvr69gd9y2bf.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dp5uijzldjk6y8l8wk4500q2k.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dpyd4pp6hsp4yarpapa0gp2yh.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4m2eunarftflq7q6rznkc9kpr.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1dj3sumfcme41208lsvv5my2c.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1bmsv8mcnf99ln2pid86bjcqw.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1988p8os12ouuvqqladlv9qfu.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\18677wsl7gc08okniohgzu7bw.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\12y9t6smnbefeqy1hvsxitxlh.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0x4xkvirmcrznuo7wq2q1xypu.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0wz7dx1em2jf9j1wo6equly0s.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0whyavag971r3dk6fs33fo4o4.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0v4jwua6v33n0v8lcgcqb0f4g.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0q2g6k9j0qrmu5s9zwz76bebf.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0f1zt7ib8xu00j52b4qx1b4pv.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0cgx1p8zsmtrkgrkae286i5ye.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\09ye5px6r575eqck3fxm2n4xb.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\08x2u8cysthirba4jw7iehose.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0746bak9olfbbg7ub1bmpe3pl.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\02xml6n2fs1226xh50vbdby6j.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dsbg6nzb1se7qnyj924x1lggh.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4n39o72h2e531x64so3fupblr.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\2fcw5y4ts1xpd0dtkc2toubsc.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\2e6xekuqdpzbajvqf1ltfepl2.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\221ncusdu3gnlfsqlftr85pyn.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1rlpy1apt9pxc76kpj69rb49v.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1pqk454u5lzi2yhm7ftajzsiv.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1msirapybr6xtlpfjhwlt2mvc.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1ltw3zrfnsi4exxes9luvo6po.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1f9e06rudtyv4zv1os0up282v.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dtiyl742bl6z96vabmwu5ibsl.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\2qrqih1za6hc34em9pgyr23us.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\2qeokr19gfhdbrgh2xk9enlv0.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\2kt3ol0hbokvh0gdljq7xq5x7.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\2ho6rqb7vs015lbyhaduy0svo.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\3lcjxvcn8dtm7wao02mwb4hls.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\3cs4sd3810c31s5hki636youv.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\3qnrjn0jqt2ucz1has96i3wkm.o
dashboard\target\debug\build\quote-30bf6636c31554fd\build_script_build.pdb
dashboard\target\debug\build\quote-30bf6636c31554fd\build_script_build-30bf6636c31554fd.pdb
dashboard\target\debug\build\quote-30bf6636c31554fd\build_script_build-30bf6636c31554fd.exe
dashboard\target\debug\build\quote-30bf6636c31554fd\build_script_build-30bf6636c31554fd.d
dashboard\target\debug\build\quote-30bf6636c31554fd\build-script-build.exe
dashboard\target\debug\build\serde-a92cd76b07cb3431\build_script_build.pdb
dashboard\target\debug\build\serde-a92cd76b07cb3431\build_script_build-a92cd76b07cb3431.pdb
dashboard\target\debug\build\serde-a92cd76b07cb3431\build_script_build-a92cd76b07cb3431.exe
dashboard\target\debug\build\serde-a92cd76b07cb3431\build_script_build-a92cd76b07cb3431.d
dashboard\target\debug\build\serde-a92cd76b07cb3431\build-script-build.exe
dashboard\target\debug\build\serde_core-fbcb3c528aec0d9d\out\private.rs
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5b8hfphissxlsdcuisjffk7sn.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\59cqst6xz1ehxzl8te9xof5pz.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\57fgnrzhef2loyeu1463h5qyf.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\56j1l9g8y5783394k46qg3q3q.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\54k89wkd1vdvekytgtkqq9rtd.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\537lr11i4h4zfz1purii5q2ml.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4wma3xysjdqe19mamlzequrpi.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4sy3v0l8qfv8o03ldr4wqwrci.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4sw0qcaqta13yncu24nxt85xe.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4qpw9m1h7xlcqqpa4qnlgdcto.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4osnyabkf6c2zgdgwi5y3gk7f.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4o0bm9pv1vo3xfr2mvzgl47rk.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5lc3oj0bh7uxc9qaemlqmalpy.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5lah17necd9nlfnffhtiosbam.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5h3umag9o0vaz8o8nc1djbn8s.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5dmwbx2hqrv8nvffcopu94v4a.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5d3o6ywul1io4uhyi776ehrdi.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5cxcy2elt0aa0ebtrhw0jkkpa.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6a0dney1xkb5cl4jnoyjwgno7.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\68w1xy83tbir6ht3tkgrfg76n.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\61f8jwzagovvzxe0ilots3bdv.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5zbj7ssgl0fo83z9xs0cbybon.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5whovdyrgkjsm6q2pelan2uso.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5s7dotxsnkqsyskgd3da4k5vt.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5qyh1e0g0nblexg17e7vsk917.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5mppun4yqgyf1k5yvps7bd9fu.o
dashboard\target\debug\build\serde-12f5dc20d286d7b8\stderr
dashboard\target\debug\build\serde-12f5dc20d286d7b8\root-output
dashboard\target\debug\build\serde-12f5dc20d286d7b8\output
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6crzwit9eqrkzvd267u6enzdu.o
dashboard\target\debug\build\proc-macro2-ad541ed73acceabe\stderr
dashboard\target\debug\build\proc-macro2-ad541ed73acceabe\root-output
dashboard\target\debug\build\proc-macro2-ad541ed73acceabe\output
dashboard\target\debug\build\proc-macro2-6da1e5c171cdc147\build_script_build.pdb
dashboard\target\debug\build\proc-macro2-6da1e5c171cdc147\build_script_build-6da1e5c171cdc147.pdb
dashboard\target\debug\build\proc-macro2-6da1e5c171cdc147\build_script_build-6da1e5c171cdc147.exe
dashboard\target\debug\build\proc-macro2-6da1e5c171cdc147\build_script_build-6da1e5c171cdc147.d
dashboard\target\debug\build\proc-macro2-6da1e5c171cdc147\build-script-build.exe
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6bpu1lreggyos52f48nq13tbk.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6bd78nq3r4p2tyd011rszte9a.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6ci0nkpljknlfhb87j9u0lnsd.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6y5lx6q6cg1t8l7dql7aaxx8b.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6y1b9r3el97n0c3wjg3151tt6.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6xhc94s9plr3wpsy7p8n4z85w.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6rb4x6t49w1o8tmrjfues4oyi.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6kxhid83jfdwlefhg9ud67bpg.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6kqli2sf6a79q1y91j7ds2aqp.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6fpm0sj9lcdkbu8qlbk1c50xg.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6e87xzrmrinh8xmcval65whot.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6e67rv5p8ma8ryna33a95vpgn.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6cy8j9q2tr0t0isb8leircruf.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7lz6f40y5m1ewzryouh8ux8cr.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7kiy6p5tlhlivodtg62td4eil.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7kaq9xzypnjt8jmew2d068xl5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7bcjilo4r842166qyz33jhrgv.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\75qiq2cm0fq9mt33skouosn60.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\749efj0rggye8aqgvtaep1mhb.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7vneihyn4p4ttragtq0iotzev.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7q6x7nzu2s85mhy274gbn9lhr.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7niw1mhncpjg9ipl8wp2c0mj9.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7xovxfk78fktt0kp6h3tuliwr.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7yrbenhsi78pbl21atao5hxya.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\e8ahn0itx8bn0vbmy4csrz519.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\e57bw9qpdg8eqjmeikji9psxi.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\e452l2a5qtc0wqxdua4wgh4ph.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\e34pw7f5bb6yhs4enn3qz5c3y.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\e2rd4n6mebr58x6vogdnto0oy.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dz2rfs2zia6wt42i3fco5oxg6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dwwg90ndazv74im7ky6ryk0l5.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dwb1zbd0h4ir2nwpe5kkh67a1.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\efcz10v8vw3dplj2k7ss7131o.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\eel7v8jvfk2p2j5ty12jzx16m.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ee49yrs83ftu4g50e61av87xu.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\e8y37m0do5zop36i75wszqb1a.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ei3tpyz1auyan9djlw3q684g0.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\egqw0t006k0xbng0bt0ifgwuu.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ej3e3yms6en74evq47rxzao4t.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\elviful04rme321etwtc7bp3d.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\eog274aw4skfbufzvx728lceg.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\3xyk43w41k15cp1js18p4qb2a.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\3w4vhf92rt2ndm58w1kcko9gw.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\3vx7gfdzolffavmcr3qyki6oj.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\3sj89ebz6wx54t91js98wrn86.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\848zjllii2dejst8aw19394vw.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\4vgwbrsut96wby5ee4nx38x3s.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\47xoam64lwh0g6m5iqju5hp43.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\53ejh2pza3r5yqcnjbvptyoe1.o
dashboard\target\debug\build\proc-macro2-ad541ed73acceabe\invoked.timestamp
dashboard\target\debug\deps\serde_derive-dbd96af196241ad1.dll.exp
dashboard\target\debug\deps\serde_derive-dbd96af196241ad1.dll
dashboard\target\debug\deps\serde_derive-dbd96af196241ad1.d
dashboard\target\debug\deps\serde_core-5d692506489dd80c.d
dashboard\target\debug\deps\serde_core-14b38edc82659e1f.d
dashboard\target\debug\deps\serde-f42753173dee4506.d
dashboard\target\debug\deps\serde-00454431424032b5.d
dashboard\target\debug\deps\ryu-e66e2e84528ce1f6.d
dashboard\target\debug\deps\ryu-be3cedacaba87e89.d
dashboard\target\debug\deps\quote-d7cad299e85840bc.d
dashboard\target\debug\deps\proc_macro2-094b268e76f6b4f0.d
dashboard\target\debug\deps\pipeline_cockpit.pdb
dashboard\target\debug\deps\pipeline_cockpit.exe
dashboard\target\debug\deps\pipeline_cockpit.d
dashboard\target\debug\deps\pipeline_cockpit-c78cbe9f78811322.pdb
dashboard\target\debug\deps\pipeline_cockpit-c78cbe9f78811322.exe
dashboard\target\debug\deps\pipeline_cockpit-c78cbe9f78811322.d
dashboard\target\debug\deps\pipeline_cockpit-b5387e927408fd1e.pdb
dashboard\target\debug\deps\pipeline_cockpit-b5387e927408fd1e.exe
dashboard\target\debug\deps\pipeline_cockpit-b5387e927408fd1e.d
dashboard\target\debug\deps\pipeline_cockpit-95424037ed7c2776.d
dashboard\target\debug\deps\pipeline_cockpit-8f54cd3a9767dadb.d
dashboard\target\debug\deps\pipeline_cockpit-5839450fdc3e9c3f.d
dashboard\target\debug\deps\pipeline_cockpit-563e85aa9fc75e73.d
dashboard\target\debug\deps\pipeline_cockpit-5200ca1fbf10b5b3.d
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\84amca3234ggsdf46sjrqiix3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\epdby75s69eww1ckuwar3qids.o
dashboard\target\debug\deps\socket2-328b8b592f1b2a0d.d
dashboard\target\debug\deps\smallvec-61b763c9e2bfc4df.d
dashboard\target\debug\deps\smallvec-32d6eebcdb6003c0.d
dashboard\target\debug\deps\slab-b09c947d6a84dadd.d
dashboard\target\debug\deps\slab-0452de114df72725.d
dashboard\target\debug\deps\serde_urlencoded-f32f505ce3042b1a.d
dashboard\target\debug\deps\serde_urlencoded-59bfdd76dd8c0e87.d
dashboard\target\debug\deps\serde_path_to_error-f3450c8fabb6f3aa.d
dashboard\target\debug\deps\serde_path_to_error-90762ad210023c7f.d
dashboard\target\debug\deps\serde_json-ccee26986c04ef88.d
dashboard\target\debug\deps\serde_json-044c437d5187f47a.d
dashboard\target\debug\deps\serde_derive-dbd96af196241ad1.pdb
dashboard\target\debug\deps\serde_derive-dbd96af196241ad1.dll.lib
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\88wuw2kcm6l4htx551vh7r2m4.o
dashboard\target\debug\deps\tokio_macros-cb4fdb90b3464947.d
dashboard\target\debug\deps\tokio-e888b0e1d4c2abf3.d
dashboard\target\debug\deps\tokio-a38a7387a366353f.d
dashboard\target\debug\deps\sync_wrapper-cae05806c4817925.d
dashboard\target\debug\deps\sync_wrapper-2d9ebb934b30b6eb.d
dashboard\target\debug\deps\syn-9534252d7ca79e7d.d
dashboard\target\debug\deps\socket2-742d779f8d25665e.d
dashboard\target\debug\deps\tokio_macros-cb4fdb90b3464947.pdb
dashboard\target\debug\deps\tokio_macros-cb4fdb90b3464947.dll.lib
dashboard\target\debug\deps\tokio_macros-cb4fdb90b3464947.dll.exp
dashboard\target\debug\deps\tokio_macros-cb4fdb90b3464947.dll
dashboard\target\debug\deps\tower-db60323367ea109b.d
dashboard\target\debug\deps\tower-2a7dda54e0413b11.d
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8bbyef00w2n8o0uqoeyeb3hig.o
dashboard\target\debug\deps\tower_layer-9e47e6698187b0f4.d
dashboard\target\debug\deps\tower_layer-b9c1d30a49fec744.d
dashboard\target\debug\build\serde-12f5dc20d286d7b8\invoked.timestamp
dashboard\target\debug\build\httparse-2c652abd85dc21ee\output
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8rrca1g220n2mlazyyr6y2nsu.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8kcdvspc934krrta5ar2bf5y9.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8icttzrnn26a8wj730elhoyjq.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8ff4jd7jy3chw37p45bupoxai.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8bqpis2ztf34ff7o79al8u6w1.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8w1z5l5yno7tag47dwad4yiwj.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8ua5hq0ex85xalny0qq8hyk0h.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8snyzpmqyjelypbfqwje961uj.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8xbp372u2399fqfqipxsyugc4.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8xlppg201zt4igvxjvcmvtemf.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\esqh9xprf96znhajzs41s9g8p.o
dashboard\target\debug\deps\tracing-8044cdebe67855a1.d
dashboard\target\debug\deps\tower_service-3d89b48e7529514a.d
dashboard\target\debug\deps\tower_service-0b0b060d8cc51a8b.d
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\91i2dcm50hss1xo9o1aoml7xx.o
dashboard\target\debug\deps\tracing-e39f5841c840d3d1.d
dashboard\target\debug\deps\tracing_core-512b29c6d3b5ece4.d
dashboard\target\debug\build\httparse-2c652abd85dc21ee\root-output
dashboard\target\debug\build\httparse-2c652abd85dc21ee\stderr
dashboard\target\debug\build\httparse-4dc4630409fa7385\build_script_build.pdb
dashboard\target\debug\build\httparse-4dc4630409fa7385\build_script_build-4dc4630409fa7385.pdb
dashboard\target\debug\build\httparse-4dc4630409fa7385\build_script_build-4dc4630409fa7385.exe
dashboard\target\debug\build\httparse-4dc4630409fa7385\build_script_build-4dc4630409fa7385.d
dashboard\target\debug\build\httparse-4dc4630409fa7385\build-script-build.exe
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\17ws2ois8on9ao6nqsaeoksiw.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\11da1zbokfm1prcnf4o5oyxag.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\10qei1ro2bfk2bflg62eof42b.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0zhxw5n1hse0hyxl4jmy1y5is.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0zdr7le4zdyhahpkvpgva00rl.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0z2iurifi0jfn6k037w8enexv.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0v6dvww3q35305drr32kny7c3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0trui8bpr91e01zhw9d3mwn2f.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0sx3vx958nvy4hrywdcso144l.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0r66r6f17tiktcaobp0oskglz.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0o6nwuho8nazf6u7pelqpw8ni.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0lfl18c8dumn5vgndwjndn4l4.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0jzof69dwnp0k88ez9uaphvx2.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0jv4ebrikmgfk4knp334ognrv.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0h3jeg7wjzmlltwq3f8otvk1r.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0glnp2946zvxi6fk2lrdt0u3b.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0d4icljfieqab4eqbabirsxhk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0c94ktljjru15jb7hs89xwjmh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0blqm3uyyckcdvzay609gdsz6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\07k7do1ah16vnatajl58nifl3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\07a2c14o5kkt1io80mzxocmjz.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\07317b4yph3bnm56fpl389dvw.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\06pttui1ycqpx5wzuqsnnxs2j.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\01qlreywgg6ty3yrppmvz029v.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1wyv8yih6z0nxkcjxzj7ox298.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1wl19abtvkjh4nve8ig0arb27.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1t89yj7dnl8xocn2nunagcs65.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1nseoll87bmb2wtpfhdfmscsx.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\2lgfhs1un7729a587nlqfhm2m.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1hhgf7dm1ra8brkoadthbt8ae.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\2ajea3ins55p02jgg608uyiqe.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1gsxq7qvamhcdvtg1iti33ill.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\24i4x1kuygu3882s31z8x6a3e.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1gq6yp886k7huqsguqlg7e0an.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1gmn4vyw6iaqbpwq2ay413q56.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1f30h4e5acohbqab2zq5lb58q.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\200z5sdugaq48fmbof6vp3lw8.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1ecvsl4hon4outpie5kqo02zu.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1caywbc6w6py80eswm4oyizq5.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1z4nhmxgcg7wz515ddfcbbywe.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1ahe3ymqqwoooj1y8id43j89c.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1ywuhnwgfzljrqr0q15r7xpk8.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1y7i7wcadkcwypyhw8aqn8qr4.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\30s5wz70mwn67ep0q3yhnle2v.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\2wapoznuw61il7647ttgxin4r.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\2nafug4txx8i686bsv2fgb2nk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\369x11mqanyylmqf69fzf8due.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\31xc41qz5q4iq5bbmwpid0k3r.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\36a4wbbri49ll9z2l84zm94px.o
dashboard\target\debug\build\httparse-2c652abd85dc21ee\invoked.timestamp
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9e02clpo7mzf01qz73dktoxiu.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9eewzx4ksmnz01zvturbbdaex.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9aw0v3tv481ubtygjocq3hkf3.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9abd5x67dt6nq3vyl9zntiarn.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9ffnqu6625uslmscofha291lr.o
dashboard\target\debug\build\serde-12f5dc20d286d7b8\out\private.rs
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3yu4cf9hcipfmsypo6smvc5oq.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3r5iwma0uer98ic9gn40n5fis.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3pywt2b7oekd8izkdu1kiiwxs.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3kryvg55vhylechclesasb1nt.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3htz308j16whwqcjgxxkdssto.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3gnm69u9bw9ypqk28xr872t4x.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3fzvc211taq05dnzvprgc7zcu.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3fqmsjp1cilhgpstm6xz6tz8s.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3ecpwlq5nwjumj4idiu79tf1a.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\38j8660lqyn6dvptt6k74j1sq.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\36umvyanpfaleag5r0z0komda.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\36t08h4t6ith07eomwfoct7a2.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\36f86gmzfqvqivyomtvjq2vqk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4d3fyvgz59gp7cp319bxgvfvy.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\49rf5ps9ga9d2ftynwsk13ink.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\49ptmdk14shp3akaykauv4v1w.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\47cnvr0onqgxttg0k6qlbd1p9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\44o91lwq33eqv00edvada3gka.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3z0ip3q6ip6apj0z7zprpat34.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4j8n9sopam81awitx0z6n4how.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4fiohdytqi57ujxmaphk5puv8.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4f7ul42nvw4hh77c8niwfbnq9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4n55ecci6o1lkoc1yp8qv5wp3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4kt1a1bgt55jqmr50ntni65c7.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4nuyn33vcy23e1ef7rxqvrxkh.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\abx838n8jx2173x4woln0y5ym.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\abbq7g2trsomfxuhgery550k3.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\a9f3lwxlzwi0xj691stqy98d0.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\a4um0ps563816czwlgby8g6ru.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\a3u4m976v5914i7gxmhnzg6p5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\a1nb74i8a3hqr2iug3qfd91lm.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9z1hmxnilkvimyrk5c6sgucrc.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9v8eziamf15f73jaa8yx35xsd.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9utf9zgiy533nm4rordfa2uny.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9rmq38rddvfx6gauv6n0pa4o5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9oq7yayk96rts53u9t8qf03dm.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9ncgnyrdbdn9uphpfmpcwyjpc.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9lijdl0eu1o07cye8ci83ecuk.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\avcsyezy2ci1zii9mszuf5h29.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\auu92x0yf9w2bwwfj5pz73aq6.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ajsfm9k8atdm2ok7lytspffuq.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ajbvuo8tww1sdghu1attmfji0.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\aeyb0w7dawdkzxc98jb7lln3r.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\aehmxdj1r7dng73erpnbhh7ex.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ac24d4cuudzet6g7dwo77uwi4.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4oavfwy5hkp5827lc73h8qh26.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4oeddflm346dhbw2prmbcihrt.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\azaoy64u9w1pdtb4dc0r29q25.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\aytyisqscg04w86hq9d9itxoc.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ax1qhx8ce3umr75cruotxkbe2.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\awc9msrnacqk7lfytc3enforq.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\b4o0n2p7j51pdfgp8z0vph86d.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\b3bgw5u4uihnlhp72q3hlm63y.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\b30ufyz77ithgsygs7gk8mmbf.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\b70ksrohxvb6g5akclrvz4fnv.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\b7icgb44b6glw52fmhoi55n0a.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8ff4jd7jy3chw37p45bupoxai.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8bqpis2ztf34ff7o79al8u6w1.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8bbyef00w2n8o0uqoeyeb3hig.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\88wuw2kcm6l4htx551vh7r2m4.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\84amca3234ggsdf46sjrqiix3.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\848zjllii2dejst8aw19394vw.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7yrbenhsi78pbl21atao5hxya.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7xovxfk78fktt0kp6h3tuliwr.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7vneihyn4p4ttragtq0iotzev.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8snyzpmqyjelypbfqwje961uj.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8rrca1g220n2mlazyyr6y2nsu.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8kcdvspc934krrta5ar2bf5y9.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8icttzrnn26a8wj730elhoyjq.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8w1z5l5yno7tag47dwad4yiwj.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8ua5hq0ex85xalny0qq8hyk0h.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bagy7wfuvfyzyp993a2isd8at.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8xbp372u2399fqfqipxsyugc4.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8xlppg201zt4igvxjvcmvtemf.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\evu1ktbl5c63er5bw1o7u0hi3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\evfgp13baxkbmynvhj06ix8ky.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\eu7sjqbnqgu566k8i3ytnepbr.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\etnd3qkel1ftmdj1qp9dhr3vh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ey7d2gmb5haply2mla6g96451.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ex26ijxa62or58jfs72u5ry5d.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\eyfy64rm0elcv9zuotyl2izyv.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\5hdynz1rly32k6guke6odmrr5.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\5h18kgc1v5owfq0pvbsme010r.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\5d3sfd9b5m62831alez17tuha.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\554n1prxbftgnp9akllqt7uwz.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\54bs6tc4zkgysm6zvnig4at0g.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bbq1zuutsd516vu5iqs2doesz.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\91i2dcm50hss1xo9o1aoml7xx.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\6bgejum73q8eb8ltrdfyditzm.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\5oaxjtolllfnz88tor3r3qc9a.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\5hvx9lu8i6v9vrucv6mj3twrk.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\6e69mmh7l1i7rxzmmrcmbi3va.o
dashboard\target\debug\deps\windows_sys-0d3d8593b502e0ec.d
dashboard\target\debug\deps\windows_link-d2ef63ecef51002c.d
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\6gecwnnr7mabpv9wio787vp7t.o
dashboard\target\debug\deps\windows_link-54c7aa1677a9df5f.d
dashboard\target\debug\deps\unicode_ident-5891a7e16edeb76f.d
dashboard\target\debug\deps\tracing_core-556801fa8edcbf03.d
dashboard\target\debug\deps\windows_sys-7600290494f884dc.d
dashboard\target\debug\deps\windows_sys-6f0c0a35b9b04d90.d
dashboard\target\debug\deps\windows_sys-c424545ffc992fce.d
dashboard\target\debug\deps\windows_sys-c69f77c0d5a22915.d
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bdxjot5hnscbxkwsscz8wa03y.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9abd5x67dt6nq3vyl9zntiarn.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9aw0v3tv481ubtygjocq3hkf3.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bemmrxs5hf5sxilv7mtcdtao2.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bep2p016rliwa9psuol4b17zk.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9e02clpo7mzf01qz73dktoxiu.o
dashboard\target\debug\deps\windows_sys-e6dc5cd6e254f699.d
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ezv4xll38n9oc1eqpgeze4p8a.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\825bnz1b7727xg2vtwvqu5w2b.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\7zr7c21vjghau18hi7t7cdjg5.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\7vyclqqndzg8ku6czv5rfyz9u.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\7tvje8mspg3e3h9k7ldhwk33d.o
dashboard\target\debug\deps\zmij-a825a2c509402988.d
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\7nqs28bunl9ttklw6shm6jqsa.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\7i4z1355b5zc96sl17fbm74dh.o
dashboard\target\debug\deps\zmij-7695cd89b4250926.d
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\7fggpnaq1996pxegsapi6j1pr.o
dashboard\target\debug\deps\windows_x86_64_msvc-c5c5726af64828cf.d
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\79busr5gvqt6lgfmvqdfr9moo.o
dashboard\target\debug\deps\windows_x86_64_msvc-0eab875a340cafdc.d
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\6rlr2yuxnly3lca1qyi8qbqru.o
dashboard\target\debug\deps\windows_targets-feb0185103ed2597.d
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\6pthox2kbbl05uex34qfywi3f.o
dashboard\target\debug\deps\windows_targets-b170585257b0d7b4.d
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\8jhmxr2yo793kflby73ukbbac.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\89lo6bc5bpmhne45jff9ppfyq.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\86n434hyi8lu3xk47puza2dcg.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\866q24t5nbk7v5qmi0ajut9ic.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\82gs9t7mocp9w0cle7ncfwl8g.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\8qnb4pb7t3lc6f0kfwy46kf7c.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\8mvq9r0cl853kq7ekax0rs1mt.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\8lww185tsrpz1atzkcjhod4jg.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6c2tbxol0ryf8gment8r6eynr.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\8zhfve159dptq3p99m10lksev.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6bpjdm7j4ddpltfbxppsld53e.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\90t5zhzddw38b3dtstf0rjv5l.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6939u68c5culxtesmrgqkl34r.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\66jdikhp7x2uzqmhcglldu5yx.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\62lxne3i2ddf3hdemcbaad4hy.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\60mdbuly0i6lmbhiqrhxpiuim.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5vghrl3s8px1alj2oojpmn2nj.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5ub9l6xz2y2zfiv2zby3ngw3j.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5mvwu7h4lz7ti2v7kggb9s5ge.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5tuue16esngjdw05dw6pin358.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5iojxaeup2nlljtjonovut66a.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5tkgp20en9fnps1ghboc7z3fo.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5fdntem738ag10pz1tcuu3qae.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5rv7yg7by5qhzjjujf0drviyc.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5d5yjz66c6vvf6cspqz20pw8n.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5crpiwydvzqkidxtcrb9lhnwe.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\50blrmpiktlehnym98myi1qck.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4woljsxlosuk03f2nahazn6vt.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4oqzn3ko4puu9iebwv9acrkp9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6oakss3v2t1vj91blpyw1h0ox.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6lyqkwgzckvpmjab189ia62so.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\910fgragbjxuph3e4n2d7aco3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6lnsy20ezot63x8ohn3kvgr7c.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6kn85rber3dpgahvtm704lccj.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6je2bjbamekl7w8mv4sn50lzc.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6gdgwutrckm2yzbd8aks05p0k.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6e25bx88sr0o4v3wpldvrngtq.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6cyqjprsipybe26cjfu692ode.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6c55ij9l3lnjz3jer2q5dv7d6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6r9kwtbbbi6eqmbnih5ie9qms.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6r7ond494vocloylmlmlnw0jr.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6r67ylxjwrb4ghf24401fhqee.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6pjfau86p31pe54whgc6a5zio.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6p3x9xq3prlxx72xcwlct9xa6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6zuyidz9x3sfpqhmoofuth9ow.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6z65oz3qblp5fktotrwi7fea1.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6yt6d14kqdiin2yab0276i0k7.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\718soofttnhkxvbhzk6fwafpr.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\71dazcr4qhadfwb4s6fh7wto8.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c8ls3awa17veuq0p0uro2zohk.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c89uwclaksyslx6qs10s633ol.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c89uafd46gb9bamand0ikekzk.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c7r66q2tdf5xhpo3f1489pio4.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c36u5vhb1capvpexx3l31uny5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c2y1ghsfyqxf47c15c9t0l625.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c1ejr3g6wr6citzgnm393f1g4.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c18urcwwsafc5upms3nnfmsgp.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c15m8gk4vmz3js307nrvsk83i.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\by19kj0qy310s3f7jqyxr4gd0.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bwz1qih3q4me4q95i0mw8t95j.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bwkxo1h8ymu6c13qw9tv4kpjr.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bung69enhk1go4nxbay9mtzdu.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\btvfxt74it1huwyvfbjylawg4.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bri0g1k18ffhdvrm2nw7i3b3m.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bqyhwq7zepwq7930d8y697g6s.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bqou3vrh3tn2w08nilvctkfrd.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bpv5f0u1wjvk5h1l6nc7g68mf.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\blpxykmqfu1oix0ggsxdv82zy.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bj1sfygtkerwljsjgz353f8va.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bi2rgyn3dfpxdndyllywxewpo.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bi088v8gytmpusz31w4v9iz8f.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\91zquhh3f3o4capwnyqije9dn.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\71dl5wmwhyi8eodv3xhdg5lmm.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\92sygi4age7xlv1bqzjru62db.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\71g9iehj5asatn8mine75dryz.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\d5fdq60cfk2min8ftusnps7yo.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\d3hf36wjq1c9ru9zw6m6ahlt2.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\d20ysocuwiz7o2qgv164yub7p.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\czydk7usxz8yin6szegzzntf2.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\cyxh24700iy878uck99yrfn6i.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ct896uvf4zhmsawjm3yqtlxx7.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\cscgn0o89t96zy7djwkqzlqe9.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\cq86trudh5eogfgrshdkpnc74.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\cpa4d96jxl8h78nhr5m39fxvy.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\coqhe5046h4a7wl5nccsgkr8p.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\cfzma9cvyaqts80yfdcrbr4op.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\di80ofusx392l328w48buk5du.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\dep-graph.bin
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\dd3pdlzknbs38ck8te4rs2qgl.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6h2pj4qncqnihblvj6t8zmy50.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\d890u4nk02bp15p7p67evlpzp.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\d6lh3xiizot6zakpss7untdfh.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\d5ooh1606j1j93r0di04ddzza.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\drm837plzrh4av06d417rl1u5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\dnkwqs1webnjvl4f5u9j967y8.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\diiowtsjvzvyv567lqff0pkjj.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\e10m39k7ut2689dx5qqo4atug.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\dyaq3uvfxtw251xo6629kjpcb.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\awc9msrnacqk7lfytc3enforq.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\96uu9etjwk76uf6xlxn54rfpr.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\avcsyezy2ci1zii9mszuf5h29.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\auu92x0yf9w2bwwfj5pz73aq6.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ajsfm9k8atdm2ok7lytspffuq.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ajbvuo8tww1sdghu1attmfji0.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\aeyb0w7dawdkzxc98jb7lln3r.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\aehmxdj1r7dng73erpnbhh7ex.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\a3u4m976v5914i7gxmhnzg6p5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ac24d4cuudzet6g7dwo77uwi4.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\a1nb74i8a3hqr2iug3qfd91lm.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\abx838n8jx2173x4woln0y5ym.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9z1hmxnilkvimyrk5c6sgucrc.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\abbq7g2trsomfxuhgery550k3.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9v8eziamf15f73jaa8yx35xsd.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\a9f3lwxlzwi0xj691stqy98d0.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9utf9zgiy533nm4rordfa2uny.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\a4um0ps563816czwlgby8g6ru.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9rmq38rddvfx6gauv6n0pa4o5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9oq7yayk96rts53u9t8qf03dm.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\723sqyktoy75j8lg75j5sjmu6.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9ncgnyrdbdn9uphpfmpcwyjpc.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9lijdl0eu1o07cye8ci83ecuk.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9ffnqu6625uslmscofha291lr.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\e43xw8g9kmbti06pvefd2lt9a.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9eewzx4ksmnz01zvturbbdaex.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\e6gvhkfuk8qc0l2l4upectexb.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bemmrxs5hf5sxilv7mtcdtao2.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bdxjot5hnscbxkwsscz8wa03y.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bbq1zuutsd516vu5iqs2doesz.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bagy7wfuvfyzyp993a2isd8at.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\b7icgb44b6glw52fmhoi55n0a.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\b70ksrohxvb6g5akclrvz4fnv.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\b4o0n2p7j51pdfgp8z0vph86d.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\b3bgw5u4uihnlhp72q3hlm63y.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\b30ufyz77ithgsygs7gk8mmbf.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\azaoy64u9w1pdtb4dc0r29q25.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\aytyisqscg04w86hq9d9itxoc.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ax1qhx8ce3umr75cruotxkbe2.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\74dl95rvu4ytxr5932a3l8sd5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bpv5f0u1wjvk5h1l6nc7g68mf.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\blpxykmqfu1oix0ggsxdv82zy.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bj1sfygtkerwljsjgz353f8va.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bi2rgyn3dfpxdndyllywxewpo.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bi088v8gytmpusz31w4v9iz8f.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bep2p016rliwa9psuol4b17zk.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\e8mgyzhl9oxteb34s2vnllwif.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bri0g1k18ffhdvrm2nw7i3b3m.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bqyhwq7zepwq7930d8y697g6s.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bqou3vrh3tn2w08nilvctkfrd.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bung69enhk1go4nxbay9mtzdu.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\btvfxt74it1huwyvfbjylawg4.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bwkxo1h8ymu6c13qw9tv4kpjr.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\99pticvv0xye93o7kxnxfknyv.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\75kqpe2cugbxxfnpsjnjmghlg.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\egak4s0elhygc1zzr3k86qd54.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\efjxnor6br6qmen4xma3ebm34.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\edenk1cabsjrurazmsmkd9qbo.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ed4srux0vqusxv5cwc3c6qek8.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\eccezea41m598m68d23zqedc1.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\eb29vw4cidahhl4yyry2ao5yq.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\e9pkn99b2q6w8ra7vyv4t36wi.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\e97llyb64nuoxgao13fkxvewp.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\elac3wqwqkqw5xuoet63i9zr1.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ela0g7z2x991m7m6hli4cblsx.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\eku7lym3i2mjm5f4vmv4u6ptc.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ekqeq96bsrdiewnfv3fm3t1o8.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\egkcrp31rk4earlxg8dl7ggmq.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\em7md17h6aoj07uy8dleujt31.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\elw6111fdyseki2vq3379wx53.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\emcsblhl9gijrf8a0uql2ympk.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\emfktyidgl1tfs9639d9l6yjv.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c7r66q2tdf5xhpo3f1489pio4.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c36u5vhb1capvpexx3l31uny5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c2y1ghsfyqxf47c15c9t0l625.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c1ejr3g6wr6citzgnm393f1g4.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c18urcwwsafc5upms3nnfmsgp.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c15m8gk4vmz3js307nrvsk83i.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\by19kj0qy310s3f7jqyxr4gd0.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bwz1qih3q4me4q95i0mw8t95j.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\emo8ur4f0afvqiix3yu5lzk46.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\cfzma9cvyaqts80yfdcrbr4op.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c8ls3awa17veuq0p0uro2zohk.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c89uwclaksyslx6qs10s633ol.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c89uafd46gb9bamand0ikekzk.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\cpa4d96jxl8h78nhr5m39fxvy.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\coqhe5046h4a7wl5nccsgkr8p.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\cq86trudh5eogfgrshdkpnc74.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\cscgn0o89t96zy7djwkqzlqe9.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9x3i6rdd58zuyn77mjn6lre9l.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9qi9swy529y8qunf0lkh5k9ku.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9q8kwn6ajon81sqp0v075dpq0.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9l9ww0vd3thhoro1wkm9f1uug.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9a483lfh482pbbpswd9fgsugz.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\emtjgeluzdjo4b8k29iuhz9l8.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ct896uvf4zhmsawjm3yqtlxx7.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9ys4eiegyws58jxgwoifya4ms.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9xhalfk4tlyf5atg0l0d2mcxf.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9xayr2um2u04fwbnvlkvq7azj.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9zc265s6ajofigq8qp4e6j3o4.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\a2cf0py4wjny1n12p6kfp2th8.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7mbc4e3u81gm8d8lbrzlnuv34.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7lrnleyiwc8igmxslyjv0qs4h.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7hcgttgfu4mgz4azj7cxnr38u.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7fv9o4s5gnos3cqq3ajzegc47.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7fp9y8vzdx1tcmb6337d6i96t.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7fmot5j1kuolfmwcwf46ybj9k.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7f1tjnblf1stdwog5t1kjcgy6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7bfm5hpilxabb00kmlxxqmml9.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\cyxh24700iy878uck99yrfn6i.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7s5k5vorxmmmyoktzshvv9pjp.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7ovvzeyu7yl0ehmpb81g9arbj.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7mgep4n11iddx4qkaoj4u5z9b.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7mcn4fw4m1hf6r0hcpbdqo7nc.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7v6fqs6yjol0r0ivl9shx9ujh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7txjdgfcex7iiho45fhoc6c6f.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\a2zh543finocmqi1xcs8ucoel.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\829yt5tz7ywwz5m60t8iphlxs.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\80o6thozobca6q1c3wl1c79rh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\82p1e40y08tlgy8916alaiu93.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\f19dfqdqpa0figm6u61saz217.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ezfadowtzoo7kuasa9gwml8nv.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ez58ssibuac8i6ru3xjc7wj0b.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\exero2uj4yix6rjdwnd0arv7v.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\etaj5cmgp7u8xn8sl2lfncyfu.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\es7hdh8oo0jxtaei713783j43.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\eq1nstn3iu7218ct2y7cva0jd.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\en66prfzbn5gv89279xcm0s2f.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\di80ofusx392l328w48buk5du.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\dep-graph.bin
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\dd3pdlzknbs38ck8te4rs2qgl.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\d890u4nk02bp15p7p67evlpzp.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\d6lh3xiizot6zakpss7untdfh.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\d5ooh1606j1j93r0di04ddzza.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\d5fdq60cfk2min8ftusnps7yo.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\d3hf36wjq1c9ru9zw6m6ahlt2.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\d20ysocuwiz7o2qgv164yub7p.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\czydk7usxz8yin6szegzzntf2.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\e10m39k7ut2689dx5qqo4atug.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\dyaq3uvfxtw251xo6629kjpcb.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\drm837plzrh4av06d417rl1u5.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\dnkwqs1webnjvl4f5u9j967y8.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\diiowtsjvzvyv567lqff0pkjj.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\e8mgyzhl9oxteb34s2vnllwif.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\e6gvhkfuk8qc0l2l4upectexb.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\e43xw8g9kmbti06pvefd2lt9a.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\e97llyb64nuoxgao13fkxvewp.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\e9pkn99b2q6w8ra7vyv4t36wi.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\bnlwnejwpnzm40okrmdvhkp9a.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\biyt1x1t3txkpm80xieev39ex.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\bh1cc1r6y1rnumr1s0dfzcbq3.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\bd382ireot55koffltn56vyff.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\bahz6dcuoh5xcci224h08754z.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\artvevlcvm2dl98w91dgbo95l.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\aefelfbe7xcrpszhn8n8kb48d.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\a6e7fc83dy8mozt2a0i5ox22v.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\c9n75iah8qv54e7aabhvvhq7p.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\bxkq0p17p7h5rk1hpdku8yjfj.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\bvc4a3qghk0dfeaoeih4fhpzb.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\btkfhmvsds3qldtkf861dqnqy.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\cob354uiriym8zfois33dyrny.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\cflje3n7w9reko0me1j4szm6z.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\eb29vw4cidahhl4yyry2ao5yq.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\cr62elfmf5m40bk77t5myb23v.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8jhn47e5tw0aomjqgeux5h0dh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8gsqwibvpfuivr1wg968ujlig.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8g771ja7hqhoayhhpdt1k4xkk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8fsfmea9tagotgcm0ujcll0r3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8ei0ioxcz5e8tzhwjbd7gnvdz.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8dbsrqzcs9q3cjxdgv5q3c16r.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8aebbkp1ecvfauur29rm9ooy5.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\85ob8ju0gfkqik05ne3m1vtky.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\859b0zritbfflcq0qocni02c9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8502q1y6ealk23lwokcjc2a3v.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\83yn10di8ctnixilhljnzwep2.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\ct8ip31yn6h8nkaxs4do3lwok.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8q04ubba2ulkz4xebzskfe1ch.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8ptb6vc5cjzizpqqoieo6v2pv.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8ph9dcp1u2dre8ifdzzavprxk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8p3q0bydfjl81gwz5wgyakrj2.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8n47nwkuqksertyswihvic7s9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\93mzpwwuxxt1n08zw54m8qd52.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\911ixnh0s8sqevd24xjzhlqh3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8wbw8lokybfisitm6bntpsb10.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\eccezea41m598m68d23zqedc1.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\cxb7htuttdkuwzmwoofcp93ua.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\983icmn3fqs4hksfbjb5h498m.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\93z8zqyl1hn2ufa2gh7fq0rkl.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9apooys0b28agd2za2xu1c9fx.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\f19dfqdqpa0figm6u61saz217.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ezfadowtzoo7kuasa9gwml8nv.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ez58ssibuac8i6ru3xjc7wj0b.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\exero2uj4yix6rjdwnd0arv7v.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\etaj5cmgp7u8xn8sl2lfncyfu.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\es7hdh8oo0jxtaei713783j43.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\eq1nstn3iu7218ct2y7cva0jd.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\en66prfzbn5gv89279xcm0s2f.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\emtjgeluzdjo4b8k29iuhz9l8.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\emo8ur4f0afvqiix3yu5lzk46.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\emfktyidgl1tfs9639d9l6yjv.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\emcsblhl9gijrf8a0uql2ympk.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\em7md17h6aoj07uy8dleujt31.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\elw6111fdyseki2vq3379wx53.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\elac3wqwqkqw5xuoet63i9zr1.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ela0g7z2x991m7m6hli4cblsx.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\eku7lym3i2mjm5f4vmv4u6ptc.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ekqeq96bsrdiewnfv3fm3t1o8.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\egkcrp31rk4earlxg8dl7ggmq.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\egak4s0elhygc1zzr3k86qd54.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\efjxnor6br6qmen4xma3ebm34.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\edenk1cabsjrurazmsmkd9qbo.o
dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ed4srux0vqusxv5cwc3c6qek8.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dvg6tyfz5y3rgjiew9xvlj2so.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dvfzu1a88jw8lsza21htmmbet.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dtmkdrghwklpj81utk8qbk90v.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dnckv6ghrqfgcw82ljluhldnd.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dmix2ei2vuc0gg1hsqpj7fih0.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dmgu2af45ndmbvrpgplwodupp.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dep-graph.bin
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\danzzjqi2hhzv1e8wcacyryw7.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\d8i4cyc7v9kz5ppwouc0nag8v.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\d7zy89hcgnofetzyclhowjy9r.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\d5ag8geexlpotab3pwuvfg7fo.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\d26prd0is0fr4u0tohotuosmo.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\d0k15zfdaohw2vvlev37kxlq5.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\ebg5qnd3w5qrm3972tzt7yvph.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\eb7gkcd277fr4jxd83v7u4isb.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\ea07wxhid0k29g9213tq1sjp0.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\e7gid1uisoxlrbkzx6as8n8v5.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\e7eld2xf2cm23noior9xahczs.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dyjleoogcmla0frrfwz6juqsu.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\erpq12ukwjl5l9nh1m24svlun.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\en5scta7ruawnr46rlw78t1db.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\emkfjaqfq66esvdgu3wu2zsai.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\ewawxt87ghjdhh6fjyp0yuvla.o
dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\aof0wayqsnw6bxczie3bjd7f1.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\ajlyq1h5bxwlvnq7b98t29ej3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\aiil7khg6yiwn0hphnz20gr3g.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\ahdjlfupvr6laixu5qokt0kqt.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\agtc2ea1js6zgl9eyi7x5rwzh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\adfaqrxrnvewpzgbrhh814cos.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\abo60r34imfmef1ujeuygw3x0.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\a8n5lpl9wyfl76ye5c6vw4419.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\a7gxfauf8o07kpf28gh7g3w4n.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\a6r1bal87sq6nevx942n9gls9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\a6q03m19lbucew8w4csdnqvw8.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\a3o8ika2982kvsyy5bo129uao.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\a20drg1h01zh9kanzbbm158id.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9yvxs9g2u3sbivjlz44uvl9h6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9ye1l8hcx9ewh3cqfs27ed7qi.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9ujalh8kkcogs83i4b0nwfq2t.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9qv5ciebqcjh9jam122dijmve.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9pzwyejyvm6syn0dzgrpasplx.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9p322fvqozfnf0bu3vw8vcotv.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9kggqbhlm8agbkpwyjyg4jvwd.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9k04jgykphkhd3eu1ggkzlti9.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9h0zuqq92zzhz0kh7av1ivxjx.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\br0q5sg50p1zxydh1p2fy6jcy.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\bpah1tniu4h8izi89b5i6tcl6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\bny4rsiyqprjrrdb5jy8z473a.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\blyo6bk9io22rs5aywtue8j5u.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\bey6okxh98v54hsq79tu5lut0.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\beo29f0z9le0ptij6tgja528q.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\b52svsutbxl67lx9cjty3edtb.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\b382se678cp7vapetvsy41ydk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\b08ies16qwfh8v7yfcxdx75cr.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\au9nql3hh93c01brz084iew4e.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\asn5yev6y2a1xac4o2jg5cs6w.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\aroutpytl7ct6vdgmzmpsnqtk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cbve8j1f2cle966aq2fuqcqcf.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cb4e8zfk1g5cdns454381cbix.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\c4q3xw05fzkl04nmyn65wpgc6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\c33rrkui0zwgn6tzc9j2hu5ro.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\byqx9barmc9a12zcxn3qwm2u7.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\br2qcp009gqohltew40pql18x.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cerxe1faebsmy7uroyesvhcxb.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cer11s06achurt8xl9303yo3n.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cea8fxmt9wqex3kc4mupq63i0.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cmbmpcoxbq84ed2xl1v0pzba2.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cm5h8ujuf9bw0c0xomjt2v659.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\coytgv0562dv87ein3cy7319j.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\csrey693i8a0ha1fbwr7awsy2.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cs4jcb44h1jv8mz11jbhdhep0.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cruvgq9nhec5j980lva4op2lk.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cvfamr55e92c3oh3osfy45529.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cuszg5pit8juj26yo1mwpwm8g.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cywzsdfhjfwlggs0dasi342i1.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cz009ayzlc6uplolq8c6e7vtv.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\work-products.bin
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\query-cache.bin
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\f0t5s0advrjwy015umq7gvm4x.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\ezv4xll38n9oc1eqpgeze4p8a.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\eyfy64rm0elcv9zuotyl2izyv.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\evu1ktbl5c63er5bw1o7u0hi3.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\evfgp13baxkbmynvhj06ix8ky.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\eu7sjqbnqgu566k8i3ytnepbr.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\etnd3qkel1ftmdj1qp9dhr3vh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\epz5mzjxsxbdk8avrrs60k8ov.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\epdby75s69eww1ckuwar3qids.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\eog274aw4skfbufzvx728lceg.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\ej3e3yms6en74evq47rxzao4t.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\egv05xcakjj9tb8exdtv51wyz.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\egqw0t006k0xbng0bt0ifgwuu.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\efcz10v8vw3dplj2k7ss7131o.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\e8y37m0do5zop36i75wszqb1a.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\e8ahn0itx8bn0vbmy4csrz519.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\e7ctnddxmtxpb7laf1mhub47u.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\e57bw9qpdg8eqjmeikji9psxi.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\e34pw7f5bb6yhs4enn3qz5c3y.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\e2rd4n6mebr58x6vogdnto0oy.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\e0q73krsmdu0b50mxjl0zgdkx.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dz2rfs2zia6wt42i3fco5oxg6.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dwwg90ndazv74im7ky6ryk0l5.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dt7sms8639k4txer96dmbem4p.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dsbg6nzb1se7qnyj924x1lggh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dpyd4pp6hsp4yarpapa0gp2yh.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dp5uijzldjk6y8l8wk4500q2k.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dp1o6sv2nbdt92sieimpkd3qx.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dmz880tzunetpuyh442fna2li.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dm49puzw80fgujpozsv3n774u.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dm2c183dpqvfkoclhni90ozqt.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dlqy6cqsk7tdq28gnksmb68wy.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dk96lf8sbnyxbrvr69gd9y2bf.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dhrzrgf1m23l633n5sclvjite.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dhet0hj1q8ebyuafcpt5o9hth.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dfnu0qup6qx26tgakf53zczs2.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dfgsv602tppvjtp13lf2lke99.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dfcn1obsojmnxa7vn9e5lc58t.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dep-graph.bin
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dd6wt1831bampisevx3kbcu2z.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\d8lt9udmom6sr1mbtv6v2t098.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\d300wc3vmxd4glsz371wbw4kp.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\d2e0lt2lbxt0irlrr5dr8b360.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\czmdajjttws1eh9j48flgw4oa.o
dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\czgn1ot3glz49rl2iqhkk9lqi.o

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '.' docs/AUDIT-2026-12-10.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '.' tasks/CINEMATIC-UPGRADE/claude-codex.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '.' docs/SCORECARD-2026-12-10.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '.' docs/MIGRATION-PLAN-2026-12-10.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '.' docs/RESEARCH-REGISTER-2026-12-10.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 1099ms:
1:# Repository Audit — 2026-12-10
3:Read-only audit of FFPmeg-n8n as a cinematic AI video production engine, before any
4:architectural change. Every finding cites source, not documentation. Baseline commands were
5:executed on 2026-12-10 in this worktree; nothing was rendered, uploaded, or paid for.
7:## 0. Method and baseline evidence
9:| Check | Command | Result |
10:|---|---|---|
11:| Offline Python suite | `./.venv/Scripts/python.exe -I -m unittest discover -s tests` (in `pipelines/blender_kie`) | **129 tests, OK**, 21.0 s, exit 0 |
12:| Short-episode dry run | `short_pipeline.py plan --series series/business-collapse-short-001/series.json --dry-run --previz-provider sculta` | **$2.41**, 6 KIE tasks (432 credits), 1,244 TTS chars, 2,256 frames / 94.0 s, `within_budget: true` |
13:| 8-minute dry run | `long_pipeline.py plan --series series/business-collapse-001/series.json --dry-run` | **$16.65**, 32 segments, 11,616 frames, `within_budget: true` |
14:| Working tree | `git status --porcelain` | clean; HEAD `fa5067f` |
15:| Dashboard | Rust + interaction suites | not re-run in this audit (recorded green 2026-12-06: 11 Rust, 13 interaction tests) |
16:| Live paid run | — | **never executed**; blocked per ticket record (ElevenLabs free tier, JANCTION balance) |
18:One non-fatal `UnicodeDecodeError` appeared in a subprocess reader thread during the suite
19:(cp1252 decode of provider/ffmpeg output). `long_pipeline._run` is safe (`encoding="utf-8",
20:errors="replace"`, `long_pipeline.py:710-713`); the unsafe calls are `sculta_previz.py:76` and
21:`pipeline.py:269`, both `text=True` with no `encoding`. Cosmetic today, but it is the same
22:class of defect as the earlier `janction-render` Windows shim bug.
24:## 1. Inventory
26:| Area | Files | Size | Runtime role |
27:|---|---|---|---|
28:| Shared pipeline core | `pipelines/blender_kie/long_pipeline.py` | 2,507 lines | validation, budget ledger, previz, TTS, clips, assembly, checks, CLI |
29:| CLI variant | `short_pipeline.py` | 74 lines | thin argparse over the core, 1–32 segments |
30:| Previz — Blender | `build_scene.py` | 194 lines | JSON spec → generated `bpy` script → JANCTION |
31:| Previz — Sculta | `sculta_previz.py` | 112 lines | one still per shot via `npx sculta-3d@0.4.6`, then ffmpeg `zoompan` motion |
32:| Previz — Forma | `forma_preview.py` | 134 lines | offline 4-view proxy, opt-in `--forma-preview` |
33:| Provider client | `pipeline.py` | 323 lines | KIE payload, upload, createTask, poll, download |
34:| Title cards | `title_card/` (Rust, fframes) | crate | wired only via `FFRAMES_CARD_BIN` (`long_pipeline.py:766-773`), default off |
35:| Dashboard | `dashboard/src/main.rs` (1,493), `static/index.html` (765), `probe.py` (97), `tests/` (255) | — | read-mostly control plane; CLI is authoritative |
36:| Tests | 4 Python modules + probe test + interaction test | 20 classes, 132 `test_` methods (129 collected) | validation, ledger, resume, bindings, CLI, sculta |
37:| n8n workflows | `workflows/*.json` (9) | — | social/video generation pipelines; unrelated to the cinematic pipeline |
38:| Docs/research | `docs/` (25 files), root plans | — | plans, reviews, provider research, ADR |
40:## 2. Reconstructed runtime (from source)
42:```
43:series.json ──validate_series──┬─ estimate() ── plan / preflight (network-gated)
44:                               ▼
45:        init_run → series.snapshot.json, approval.json, ledger.json, uploads.json
46:                               ▼
47: stage_previz: derive_scene_spec → build_scene_script (bpy) → JANCTION → normalize 360f
48:               (or stage_previz_sculta: sculta still → ffmpeg zoompan → 360f)
49:                               ▼
50: stage_voice: ElevenLabs TTS per chunk → trim/pad to 15 s → voice receipt + binding
51:                               ▼
52: stage_clips: upload previz to KIE CDN → kie_payload(seedance-2-mini 480p) → poll → download
53:                               ▼
54: stage_assemble: title + clips + outro concat; narration + lead/tail silence mux
55:                               ▼
56: check_run: frames, dimensions, fps, codecs, stereo, loudness −16..−12 LUFS, black runs,
57:            silence, order mapping, SHA256 bindings, final hash
58:```
60:Durable state per run: `series.snapshot.json`, `approval.json` (budget, plan hash, review
61:binding, previz provider), `ledger.json` (intent → committed / failed / unknown, with
62:reservations), `uploads.json` (KIE URLs + expiry), `long-run.json` (provider records + hashes),
63:`assembly.json` (per-segment clip/voice hashes), `REPORT.json`, `lock`.
65:What is genuinely strong and must be preserved:
67:- **Financial safety.** Every paid action reserves first; an unknown outcome is recorded and
68:  blocks resume until `reconcile` (`long_pipeline.py:527-643`, `1684-1706`). Preflight refuses
69:  to start on low balance, missing keys, low disk, or a quote above the authorized budget
70:  (`2191-2288`).
71:- **Artifact integrity.** Accepted previz/clips are hash-bound; a substituted file refuses to
72:  proceed rather than silently rewriting provenance (`1168-1205`, `1634-1681`, `1926-1953`).
73:- **Content release gate.** An APPROVED `REVIEW.md` verdict binds LF-canonical hashes of
74:  `script.md` and `series.json`; any edit blocks a paid run (`373-410`, `2339-2350`). This is
75:  stronger than anything the Chase AI workflow has.
76:- **Resumability.** Resume reads only the persisted snapshot; local previz re-renders on a
77:  revision bump without touching paid state (`1328-1361`).
78:- **Provider-error hygiene.** Credentials are redacted from errors; a definite 4xx TTS
79:  rejection releases its reservation instead of wedging the run as unknown.
81:## 3. Findings register
83:Severity: **P0** blocks the cinematic goal · **P1** blocks quality/scale · **P2** debt.
84:Status: **confirmed** = re-read in source during this audit; **documented** = asserted by a
85:prior record, not re-executed here.
87:| ID | Sev | Finding | Evidence | Status |
88:|---|---|---|---|---|
89:| F-01 | P0 | Previz geometry is four generic primitives (plane, sphere head, cylinder body, cube companion). The shot `prompt` is validated but **never used to build geometry**. | `build_scene.py:139-159`; `long_pipeline.py:270-281` | confirmed |
90:| F-02 | P0 | Camera vocabulary is four moves with fixed hard-coded endpoints; no tracking, dolly, pull, crane, or per-shot framing. | `build_scene.py:7`, `97-102`; `sculta_previz.py:21` | confirmed |
91:| F-03 | P0 | Sculta "previz" is a single still PNG faked into motion by ffmpeg `zoompan` — parallax illusion, not a camera path; it cannot show object or character motion. | `sculta_previz.py:86-106` | confirmed |
92:| F-04 | P0 | No character animation or object interaction: the only keyframes are camera location at frame 1 and FRAMES. | `build_scene.py:191-193` | confirmed |
93:| F-05 | P1 | Segment duration fixed at 15 s in constant, validation, derivation, normalisation, assembly. Variable shot length is impossible without schema change. | `long_pipeline.py:35-43`, `192-193`, `278`; `short_pipeline.py:17` | confirmed |
94:| F-06 | P0 | No character, location, or prop reference system. `references[]` accepts only pre-uploaded KIE CDN URLs; nothing generates, stores, hashes, versions, or reuses an asset. | `build_scene.py:13-56`; series fixture | confirmed |
95:| F-07 | P1 | Prompt compilation is a fixed concatenation: prompt + Action/Camera/Dialogue/Sound/Avoid + constant style suffix. No provider-specific compilation, no reference tagging (`@image1`), no negative-constraint model. | `pipeline.py:33-56` | confirmed |
96:| F-08 | P0 | Video generation hard-coupled to KIE: one model id, resolution, aspect ratio, duration range; direct HTTP calls; no provider interface. | `pipeline.py:25-26`, `59-91`; `long_pipeline.py:194-204` | confirmed |
97:| F-09 | P1 | Quality checks are mechanical only. No narrative, character, camera, motion, or continuity assessment of any kind. | `long_pipeline.py:1956-2041` | confirmed |
98:| F-10 | P1 | Shot repair is not a workflow. Retry only for provider terminal failure, capped at 2, all-or-nothing per shot; no post-QC selective regeneration, no per-shot approval, no creative retry budget. | `long_pipeline.py:1684-1827` | confirmed |
99:| F-11 | P2 | README stale: claims 84 tests (actual 129) and status text predating the sculta provider and parameterised CLI. | `README.md:101`, `51-52` | confirmed |
100:| F-12 | P2 | Two subprocess calls decode child output with the console code page; they raise `UnicodeDecodeError` in a reader thread instead of failing cleanly. | `sculta_previz.py:76`; `pipeline.py:269` | confirmed (observed) |
101:| F-13 | P2 | Price constants duplicated as literals in the dashboard `/api/prices`; labelled fallback, but can drift. | `long_pipeline.py:55-62`; `dashboard/src/main.rs:755-791` | confirmed |
102:| F-14 | P1 | n8n cannot invoke the cinematic pipeline; no workflow references blender, janction, or either entry point. | `grep -l` over `workflows/*.json` → no matches | confirmed |
103:| F-15 | P1 | Dashboard lacks shot timeline, asset browser, previz preview, quality review, selective regeneration, final-video playback. Routes: state, series, plan, preflight, prices, plan-doc, run-state, job, cancel, validate, save, run. | `dashboard/src/main.rs:1311-1323` | confirmed |
104:| F-16 | P2 | FFrames title cards exist only behind an optional env var and are absent from the default path; default card is a solid colour. | `long_pipeline.py:763-782` | confirmed |
105:| F-17 | P1 | Series schema has no shot duration, character/location/prop ids, transitions, audio cues beyond narration, or per-shot negative constraints. | series fixture; `long_pipeline.py:181-267` | confirmed |
106:| F-18 | P1 | No live end-to-end run has ever completed. Episode is content-APPROVED but blocked on ElevenLabs paid tier and JANCTION balance; zero clips generated. | `series/.../REVIEW.md:406-443`; `tasks/DASHBOARD-SHORT/claude-codex.md` | documented |
107:| F-19 | P2 | Documented `-I` usage is valid only for `-m unittest`; `python -I short_pipeline.py …` fails because `-I` implies `-P`. | observed during this audit | confirmed |
108:| F-20 | P2 | 15 s is baked into cost math (`KIE_BILLED_SECONDS_PER_TASK = 30`, one task per segment); variable duration changes billing, not just frame math. | `long_pipeline.py:58-61`, `291-314` | confirmed |
109:| F-21 | P1 | No benchmark harness. Episode comparisons exist only as prose in review records; nothing measures previz time, tokens, regeneration cost, or human intervention. | absent from source and docs | confirmed |
110:| F-22 | P2 | `plan_hash()` hashes the plan document, not the plan output; the name overstates what it binds. | `long_pipeline.py:444-450` | confirmed |
111:| F-23 | P1 | Duration validation is model-blind: the code accepts 4–30 s for every KIE model, but `seedance-2-mini` supports **4–15 s** only (4–30 s belongs to `seedance-2-5`). Latent today because every segment is 15 s; it becomes live the moment variable duration lands. | `pipeline.py:63-64`; `pipeline.py:77`; `docs/RESEARCH-REGISTER-2026-12-10.md` R-06 | confirmed (source); upstream limit from provider docs |
113:### Verdict on the preliminary deficiency list
115:All ten preliminary findings are **confirmed**, several worse than stated: the narrative prompt
116:is not an input to geometry at all (F-01); there is no character animation rather than
117:insufficient animation (F-04); semantic validation does not exist rather than being weak (F-09).
119:## 4. Gap analysis against the Chase AI workflow
121:Source: `docs/VIDEO_INTELLIGENCE_PACKAGE.md`; provider claims spot-checked in
122:`docs/RESEARCH-REGISTER-2026-12-10.md`. Comparison is capability, not tool brand.
124:| Capability | Chase AI (Three.js + HyperFrames + HappyWan) | This repo today | Verdict |
125:|---|---|---|---|
126:| Geometry from shot description | bespoke Three.js per shot | 4 primitives, fixed | **Adopt the idea, not the stack** |
127:| Camera expressiveness | orbit/pan/dolly/push/tracking per shot | 4 fixed presets | Improve |
128:| Deterministic timeline | frame-based, headless Chrome → MP4 | frame-based, Blender/ffmpeg → MP4 | Equivalent; keep |
129:| Character consistency | character sheets + reference images | none | Adopt |
130:| Location plates | generated empty locations | none | Adopt |
131:| Prompt composition | ~11k chars, `@video1/@image1` tags, audio design, exclusions | one paragraph + suffix | Adopt the structure |
132:| Long single-pass clips | HappyWan up to 45 s @1080p | Seedance 2 Mini, 15 s @480p | Defer until benchmarked |
133:| Shot repair | regenerate one flawed clip, splice with ffmpeg | full retry only | Adopt |
134:| Cost/time accounting | creator anecdote; credit math disputed in the package | ledger, per-operation cost, unknown reconciliation | **Keep ours; stronger** |
135:| Review gate | none | hash-anchored APPROVED verdict | **Keep ours; strictly better** |
136:| Resumability | none described | snapshot + ledger + reconcile | **Keep ours** |
137:| Local footprint | headless Chrome + Node on the laptop | no local render | Keep no-local-render; benchmark before changing |
139:Transferable assets: scene-specific geometry, explicit camera language, persistent reference
140:assets, structured long prompt, single-shot regeneration. Its economics are unverified (the
141:package flags a 100 vs ~168.75 credit discrepancy for the same 25 s film) and its access
142:artifacts are unrecovered. None of it justifies replacing the existing financial and integrity
143:machinery.
145:## 5. Retain / improve / replace / defer
147:**Retain (do not touch without a failing test):** ledger and unknown-outcome reconciliation;
148:preflight; hash-bound artifacts; REVIEW gate; snapshot resume; redaction; dashboard-as-view
149:with the CLI as single source of truth; no-local-render rule.
151:**Improve:** scene spec (F-01, F-02, F-04, F-17); prompt compiler (F-07); quality checks
152:(F-09); repair loop (F-10); dashboard (F-15); n8n invocation (F-14); variable duration
153:(F-05, F-20); reference asset store (F-06); benchmark harness (F-21); two subprocess calls
154:(F-12); README (F-11).
156:**Replace:** nothing wholesale. KIE stays the default video backend; Blender/JANCTION and
157:Sculta stay optional previz backends until a benchmark says otherwise.
159:**Defer:** Three.js + HyperFrames as a previz backend; HappyWan/Higgsfield adapters; grouped
160:multi-shot generation; local rendering. Each needs a measured benefit first, and each can be
161:introduced behind the provider interface this plan adds.
163:## 6. Risks the upgrade must not amplify
165:1. **Silent quality failure.** Every gate can pass on a visually wrong video. Semantic scoring
166:   without human checkpoints converts a visible gap into false assurance.
167:2. **Provider lock-in through constants.** Cost math, duration and payload shape live in one
168:   module; a second provider must not fork the ledger.
169:3. **Prompt injection through creative text.** Shot descriptions, reference names and model
170:   outputs are untrusted. Generated `bpy` source and ffmpeg filter strings must stay
171:   whitelisted and never interpolate free text (already the rule in
172:   `.claude/rules/blender-kie.md`; keep it as geometry becomes richer).
173:4. **Benchmark dishonesty.** Every comparison states what was measured, on which provider, on
174:   which date, and what was unavailable. Blocked criteria are marked blocked, never passed.

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 1770ms:
1:# Quality Scorecard — Baseline 2026-12-10
3:Scored against the evidence collected in `docs/AUDIT-2026-12-10.md`. A score is a claim backed
4:by evidence, not an opinion. Dimensions whose evidence cannot exist yet (no live output, no
5:benchmark, no second provider) are marked **blocked for final scoring** and carry a current
6:provisional score for the parts that *can* be inspected.
8:Method: 0–100 per dimension, weighted to 100. Weights reflect the mission: cinematic output and
9:financial safety dominate; documentation and reproducibility still count.
11:| # | Dimension | Weight | Score | Weighted | Evidence | Status |
12:|---|---|---|---|---|---|---|
13:| 1 | Cinematic quality | 10 | 25 | 2.50 | generic primitives, no character animation, no composition control (F-01..F-04) | **blocked** — no live output exists |
14:| 2 | Scene fidelity | 10 | 10 | 1.00 | shot prompt never reaches geometry (F-01) | **blocked** |
15:| 3 | Character consistency | 8 | 5 | 0.40 | no reference system; identical capsule every shot (F-06) | **blocked** |
16:| 4 | Prompt compilation | 7 | 30 | 2.10 | five fixed clauses + constant suffix, no provider compilation or reference tags (F-07) | scored |
17:| 5 | Rendering reliability | 6 | 55 | 3.30 | normalize/validate every artifact; 2-attempt cap; never live-run (F-18) | partially blocked |
18:| 6 | Provider flexibility | 6 | 15 | 0.90 | KIE hard-coupled; no interface (F-08) | scored |
19:| 7 | Cost efficiency | 8 | 60 | 4.80 | $2.41 per 94 s, $16.65 per 484 s; fixed duration and single provider prevent optimization (F-05, F-20) | scored |
20:| 8 | Financial safety | 10 | 92 | 9.20 | reserve-before-spend, unknown reconciliation, preflight balance gates; deducted for duplicated price constants (F-13) and model-blind duration validation (F-23) | scored |
21:| 9 | Security | 7 | 85 | 5.95 | CDN allowlist, path traversal guards, credential redaction, SSRF guard; live credential rotation/history purge remains an open repo-level item outside this pipeline | scored |
22:| 10 | Recovery | 7 | 85 | 5.95 | snapshot resume, hash-bound artifacts, unknown-state reconcile; never exercised on a live failure | partially blocked |
23:| 11 | Automation | 4 | 25 | 1.00 | no n8n invocation path (F-14) | scored |
24:| 12 | Dashboard usability | 5 | 45 | 2.25 | plan/preflight/run controls; no timeline, assets, quality review, or preview (F-15) | scored |
25:| 13 | Maintainability | 4 | 55 | 2.20 | one 2,507-line core, duplicated price constants, two unsafe subprocess calls (F-12, F-13) | scored |
26:| 14 | Test coverage | 4 | 70 | 2.80 | 129 offline tests across validation, ledger, resume, bindings, CLI; no end-to-end and no live-path test | scored |
27:| 15 | Documentation | 2 | 55 | 1.10 | rich research and review trail; stale README count, misleading `plan_hash` name (F-11, F-22) | scored |
28:| 16 | Reproducibility | 2 | 65 | 1.30 | deterministic dry runs and hashes; no live artifact to reproduce | partially blocked |
29:| | **Total** | **100** | | **46.75** | | |
31:## Reading the result
33:- **46.75/100 is the honest baseline for the mission**, not a regression: the safety,
34:  integrity and recovery half of the engine is strong (weighted 81.5% of its available points);
35:  the cinematic and provider half is close to absent.
36:- The four blocked dimensions (1, 2, 3, 16, plus the live halves of 5 and 10) cannot reach 95
37:  by writing code alone. They need a completed, approved live episode and a benchmark.
38:- No score in this table may be raised by a model's self-assessment. Each change to it must
39:  cite a new artifact: a test, a measurement, a receipt, or a human review.
41:## Targets by phase (from `docs/MIGRATION-PLAN-2026-12-10.md`)
43:| After | Expected movement |
44:|---|---|
45:| P0 | Documentation 55→75; Maintainability 55→60 |
46:| P1 | Scene fidelity (data expressiveness) up; no output score change |
47:| P2 | Cinematic 25→50 provisional; Scene fidelity 10→45 provisional |
48:| P3 | Character consistency 5→40 provisional |
49:| P4 | Provider flexibility 15→60 (one alternative adapter, benchmarked) |
50:| P5 | Rendering reliability and Recovery become measurable rather than blocked |
51:| P6 | Automation 25→60; Dashboard 45→75 |
52:| First approved live episode | The blocked dimensions become scorable for the first time |

 succeeded in 1646ms:
1:# Primary-Source Research Register — 2026-12-10
3:Purpose: verify the claims that `docs/VIDEO_INTELLIGENCE_PACKAGE.md` (VIP) relies on, and the
4:provider contracts this repository already calls. Verification was performed on 2026-12-10 by
5:reading primary pages/repos through search-engine extracts (direct page fetches were blocked in
6:the verification environment). Treat verdicts as strong but re-check any figure that gates a
7:paid run.
9:## A. Claims from the video intelligence package
11:| # | Claim | Verdict | Evidence | Caveat / correction |
12:|---|---|---|---|---|
13:| R-01 | HyperFrames is `heygen-com/hyperframes`, Apache-2.0, renders HTML/Three.js to MP4 with headless Chrome + FFmpeg | **Verified** | github.com/heygen-com/hyperframes (README, v0.6.66); hyperframes.heygen.com/guides/skills | `engines.node` is `>=22`, **not** `>=22.19`; the stricter number appears only in third-party notes |
14:| R-02 | HappyWan is Alibaba's model (formerly "Black Falcon"), 2–45 s single pass, 480p/720p/1080p, native audio, References mode with ≤50 images / 10 videos / 10 audio | **Verified** | higgsfield.ai/blog/happy-wan-on-higgsfield (2026-12-07) | — |
15:| R-03 | Higgsfield credits: 5 s 720p = 17.5; 45 s 1080p = 303.75; ~$59 per 1,200 credits | **Verified** | same as R-02 | linear rate 3.5 cr/s at 720p, 6.75 cr/s at 1080p |
16:| R-04 | HappyWan leads Seedance 2.5 on Higgsfield Video Arena (~1194 vs 1152 Elo); Seedance 2.5 still leads acting, V2V, 4K | **Partially verified** | higgsfield.ai arena (2026-12); kie.ai/blog/happywan-vs-seedance-2-5 | direction holds; the exact 1152 ±16 figure is not reproducible on current pages (current snapshots ~1193–1196 vs ~1133–1143). **Elo is volatile; do not price on it** |
17:| R-05 | Claude Opus 5.5: $4/MTok input, $20/MTok output, $0.20/MTok cache read | **Verified** | platform.claude.com/docs/en/about-claude/pricing | 5-min cache write $5/MTok, 1-hour $8/MTok, batch 50% off |
18:| R-06 | KIE exposes `bytedance/seedance-2-mini` and `seedance-2-5` via `/jobs/createTask` with `reference_video_urls` / `reference_image_urls` and `@image1`/`@video1` addressing | **Verified with a contract caveat** | docs.kie.ai/cn/market/bytedance/seedance-2-mini.md; docs.kie.ai/market/bytedance/seedance-2-fast.md | **`seedance-2-mini` accepts 4–15 s (≤3 reference videos, ≤15 s total), not 4–30 s. The 4–30 s range belongs to `seedance-2-5`.** The repo validates 4–30 for every model (`pipeline.py:63-64`) → a 16–30 s mini request would pass local validation and fail upstream |
19:| R-07 | Three.js deprecations named in the package are real (`THREE.Geometry`, `outputEncoding`, `Clock`) | **Verified** | github.com/mrdoob/three.js/wiki/Migration-Guide | Geometry/Face3 removed r125–126; outputEncoding → outputColorSpace r152; Clock deprecated r183 in favour of Timer |
20:| R-08 | Creator's 25 s 1080p film cost 100 credits, versus 6.75 cr/s ⇒ ~168.75 | **Discrepancy confirmed** | R-03 arithmetic; VIP C-11 | promo, lower resolution, or a different meter is implied; unproven |
22:Implications for this repository:
24:1. **R-06 is an actionable bug, not just research.** Add local validation of the model's
25:   duration limit before any provider switch or variable-duration work (audit F-23).
26:2. **R-04 is not decision-grade.** Provider selection uses measured benchmark runs, never arena
27:   snapshots.
28:3. **R-06 also documents reference tagging** (`@image1`), which the repo does not use today
29:   (audit F-07) but KIE already supports — the reference engine can adopt it without a new
30:   vendor.
32:## B. Repository provider contracts (verified by reading the code that calls them)
34:| Contract | Code | State |
35:|---|---|---|
36:| KIE upload | `pipeline.upload_to_kie` | `POST` multipart to `kieai.redpandaai.co`, expects `success` + `code == 200` |
37:| KIE create/poll | `pipeline.create_task`, `pipeline.poll_task` | `code == 200`, states `success` / `fail`, result URLs from `resultUrls` or `resultJson` |
38:| KIE SSRF guard | `build_scene.REFERENCE_HOSTS` | reference URLs restricted to three KIE CDN hosts, https, port 443, no credentials |
39:| ElevenLabs TTS | `long_pipeline.elevenlabs_tts` | `/v1/text-to-speech/{voice_id}`; 4xx rejected as failed, 5xx/network as unknown |
40:| ElevenLabs account | `long_pipeline.elevenlabs_account` | `/v1/user/subscription`; free tier refuses library voices (`paid_plan_required`, evidence `dashboard/evidence/provider-402.json`) |
41:| JANCTION | `pipeline.render_command`, `long_pipeline.janction_*` | CLI subprocess, `--max-yen` ceiling, estimate + status + balance |
42:| Sculta | `sculta_previz` | `npx -p sculta-3d@0.4.6` external GPL subprocess; one still only |
44:## C. Open research questions (must be answered by measurement, not reading)
46:1. Does Three.js + HyperFrames produce a scene-specific previz at acceptable wall-time and
47:   token cost on this workflow? (Phase 2 spike; benchmark arm C.)
48:2. Does richer previz improve the final KIE clip enough to justify its cost? (arm B vs A.)
49:3. Does a reference-asset workflow measurably improve character consistency? (arm D.)
50:4. Is HappyWan's 45 s single pass cheaper per finished second than N × 15 s Seedance-mini after
51:   retries? Requires a budgeted arm E and current pricing.
52:5. What is the real KIE mini duration limit enforced in production (R-06)? Confirm with a live
53:   API call or provider support before relying on it.
55:## D. Verification limits
57:- Direct page fetches were blocked; all verdicts rest on search-engine extracts of the primary
58:  pages named above.
59:- Arena Elo and provider pricing are dated, volatile figures. Every paid decision re-checks the
60:  live page and records the check in the run's evidence.
61:- No paid provider call was made for this register.

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 1921ms:
1:# CINEMATIC-UPGRADE — shared Claude/Codex record
3:Subject: upgrade FFPmeg-n8n into a provider-independent cinematic production engine, starting
4:from a read-only audit. Master request dated 2026-12-10; no paid calls were authorized by it.
6:---
8:## 2026-12-10 — Claude Code (requirements, implementation, verification)
10:Role: audit and implementation owner. Codex owns planning review.
12:Objective: reconstruct the pipeline from source, establish a measurable baseline, verify the
13:supplied video intelligence package, and produce an evidence-backed migration plan for
14:independent review before any architectural change.
16:Evidence inspected (all read-only):
18:- `pipelines/blender_kie/{long_pipeline,short_pipeline,pipeline,build_scene,sculta_previz,
19:  forma_preview}.py`; `dashboard/{src/main.rs,probe.py,static/index.html}`; test modules;
20:  `series/business-collapse-short-001/{series.json,REVIEW.md}`; `workflows/*.json`;
21:  `.claude/rules/`; `docs/VIDEO_INTELLIGENCE_PACKAGE.md`; prior reviews and plans.
22:- Executed: offline suite `python -I -m unittest discover -s tests` → **129 tests OK**, exit 0,
23:  21.0 s. Short dry run (Sculta provider) → **$2.41**, 6 KIE tasks, 1,244 TTS chars, 2,256
24:  frames / 94.0 s. 8-minute dry run → **$16.65**, 32 segments, 11,616 frames. `git status`
25:  clean at HEAD `fa5067f`.
26:- Observed: one non-fatal `UnicodeDecodeError` in a subprocess reader thread (cp1252 decode);
27:  traced to `sculta_previz.py:76` and `pipeline.py:269`.
28:- Web verification (delegated, primary pages via search extracts): HyperFrames, HappyWan,
29:  Higgsfield pricing, Claude pricing, Three.js deprecations verified; arena Elo partially
30:  verified; **KIE `seedance-2-mini` duration limit is 4–15 s, while the repo validates 4–30 s**.
32:Findings: 23 in `docs/AUDIT-2026-12-10.md`. All ten preliminary deficiencies confirmed; three
33:are worse than stated (prompt never reaches geometry; no character animation at all; no semantic
34:validation at all). One new provider-contract defect (F-23).
36:Decision: retain the ledger, preflight, hash binding, REVIEW gate, snapshot resume and CLI-as-
37:source-of-truth; improve scene spec, prompt compiler, QA and repair; replace nothing wholesale;
38:defer Three.js/HyperFrames, HappyWan/Higgsfield and grouped generation behind a provider
39:interface and a measured benchmark.
41:Deliverables written:
42:`docs/AUDIT-2026-12-10.md`, `docs/MIGRATION-PLAN-2026-12-10.md`,
43:`docs/SCORECARD-2026-12-10.md` (baseline 46.75/100), `docs/RESEARCH-REGISTER-2026-12-10.md`.
45:Code change in this step: `README.md` test count 84 → 129 plus the coverage areas added since.
46:No pipeline source changed. No provider called. No spend.
48:Verification status: baseline reproduced; findings confirmed by source re-read; plan not yet
49:independently reviewed at the time this entry was written.
51:Next owner: Codex — review the four documents adversarially and return one verdict
52:(APPROVED / REVISE). Claude fixes findings, then returns to the user for phase go/no-go.

 succeeded in 1813ms:
1:# Migration Plan — Cinematic Production Engine (2026-12-10)
3:Status: **draft, awaiting independent review**. Companion to
4:`docs/AUDIT-2026-12-10.md`. Nothing in this plan starts until the plan is reviewed and the
5:user authorizes the phase; no phase spends money or touches a live n8n workflow.
7:Baseline it must preserve (all verified in the audit):
9:- 129 offline Python tests green; 8-minute dry run $16.65; short dry run $2.41.
10:- Ledger with intent/committed/failed/unknown and reservation-before-spend.
11:- Hash-bound artifacts, snapshot resume, APPROVED-review content gate, credential redaction.
12:- CLI is the single source of truth; dashboard renders, never re-implements.
14:## 0. Design principles
16:1. **Vertical slices, each shippable and reversible.** No slice may require another slice's
17:   unmerged branch to keep the suite green.
18:2. **New capability behind an interface, old path default.** Every backend (previz, video,
19:   image, TTS) keeps its current implementation as the default until a benchmark wins.
20:3. **Schema first, then renderers.** Geometry, camera and references are data; renderers
21:   consume the data. The current renderer stays until the schema can express the shot.
22:4. **Financial and integrity machinery is invariant.** A slice that cannot express its work in
23:   the existing ledger/preflight/binding model is redesigned, not exempted.
24:5. **Blocked is a result.** Unmeasured or unauthorized comparisons are reported blocked.
26:## 1. Phases and epics
28:### Phase 0 — Baseline hygiene (no architecture)
30:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
31:|---|---|---|---|---|---|---|---|---|---|---|
32:| P0-1 | Fix two cp1252 subprocess decodes | F-12 | none | add `encoding="utf-8", errors="replace"` to `sculta_previz.render_still` and `pipeline.main` test path | no `UnicodeDecodeError` in suite output | existing suite | none | revert 2 lines | Claude | Codex |
33:| P0-2 | Correct README test count and status | F-11 | P0-1 | `README.md:51-52,101` | README states 129 and current provider status | doc diff | none | revert | Claude | Codex |
34:| P0-3 | Rename or document `plan_hash` semantics | F-22 | none | either rename to `plan_doc_hash` or document; keep approval field stable | approval JSON unchanged; tests pass | ledger/resume tests | none | keep old name | Claude | Codex |
35:| P0-4 | Add benchmark fixture layout | F-21 | none | `benchmarks/business-collapse-short-001/` with manifest schema, no paid execution | `benchmarks/README.md` + manifest validates offline | schema test | no keys in files | delete dir | Claude | Codex |
37:Exit gate: suite green, README true, no behavioural change to any run.
39:### Phase 1 — Cinematic intermediate representation (IR) v2
41:Epic: express what the shot actually is, without changing how it renders yet.
43:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
44:|---|---|---|---|---|---|---|---|---|---|---|
45:| P1-1 | Define `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, ref bindings) | F-01, F-02, F-05, F-06, F-17 | P0 | new schema + example; no runtime use | schema validates the existing short fixture through a v1 adapter; JSON-Schema check passes | schema validation tests (valid/invalid fixtures) | schema must reject free-text that reaches generated code | delete schema; v1 untouched | Claude | Codex |
46:| P1-2 | v1→v2 compatibility adapter (`series_v1_to_v2`) | F-17 | P1-1 | pure function, lossless for existing fields; fills defaults (duration 15, camera preset, no references) | adapter(v1 fixture) round-trips every existing field; snapshot hashes unchanged | adapter tests + golden fixture | none | remove adapter | Claude | Codex |
47:| P1-3 | Variable shot duration through validate → frame math → assembly | F-05, F-20 | P1-1, P1-2 | per-shot `duration_seconds` (clamp 4–30); totals derived; KIE billing per task unchanged | 6×15 s fixture plans byte-identically; a 6/9/12 s fixture plans with correct totals | frame-math tests, plan parity tests | cost estimate must use per-shot billed seconds | keep v1 path default | Claude | Codex |
48:| P1-4 | Persist IR hash in approval and bind it | P1-1 | add `ir_sha256` beside `series_sha256` | resume refuses on IR drift | resume tests | hash canonicalisation (LF) | additive field; old runs load | Claude | Codex |
50:Exit gate: v1 plans and dry runs byte-identical; v2 fixture plans offline; suite green.
52:### Phase 2 — Previz engine from the IR
54:Epic: scene-specific geometry and real camera paths, no paid calls.
56:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
57:|---|---|---|---|---|---|---|---|---|---|---|
58:| P2-1 | Parametric scene builder library: subject rig (head/torso/limbs), prop primitives, environment builders (shelves, storefront row, room, table, aisle), palette application | F-01, F-04 | P1-1 | `scene_lib.py`; `build_scene.py` consumes IR | two different shots produce two visibly different scenes; geometry counts asserted | unit tests on generated `bpy` source tokens; offline render smoke (Blender optional) | only whitelisted params interpolate; no free text into code | new module; old builder fallback | Claude | Codex |
59:| P2-2 | Camera rig: orbit, pan, push, pull, dolly, tracking, crane, static; per-shot start/end/target | F-02 | P1-1 | camera spec → deterministic keyframes | each move has a golden keyframe table; invalid paths rejected | keyframe golden tests | numeric validation only | old 4-preset path remains selectable | Claude | Codex |
60:| P2-3 | Subject action primitives (turn, step, place, carry, sit, point) with frame ranges | F-04 | P2-1 | keyframed object transforms from IR | a shot with `place` produces non-camera keyframes | generated-source assertions | whitelist-only actions | fallback to static subject | Claude | Codex |
61:| P2-4 | Renderer interface: Blender/JANCTION, Sculta(still), local preview | F-03 | P2-1..3 | `previz_backend` protocol; sculta marked "still proxy" and refuses shots needing motion | backend selection recorded in approval; sculta refuses action shots | backend contract tests | none | keep current stage functions | Claude | Codex |
62:| P2-5 | Spike: Three.js + HyperFrames previz backend, offline, evaluated — not adopted by default | audit §4; research register | P2-1..3 | prototype under `pipelines/blender_kie/spikes/threejs/`, pinned deps, no paid calls | produces MP4 for one IR shot; measured build time and token cost recorded | spike test renders 1 shot headless in CI-capable environment | npm install is supply-chain risk: pinned lockfile, reviewed | delete spike dir | Claude | Codex |
64:Exit gate: previz for the 6-shot fixture is scene-specific and camera-path-correct; sculta
65:cannot silently claim to render motion; no default-path change without a benchmark.
67:### Phase 3 — Reference asset engine
69:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
70:|---|---|---|---|---|---|---|---|---|---|---|
71:| P3-1 | Asset store: stable id, content hash, provenance, licence, dimensions, provider, expiry | F-06 | P1-1 | `assets/` manifest per series; no generation yet | same asset reused across runs; hash mismatch refuses | store tests, tamper test | no secrets; licence required field | delete manifest | Claude | Codex |
72:| P3-2 | Character sheet / location plate generation adapter (image provider), approval-gated | F-06 | P3-1, P4-1 | one image adapter, default provider stays whichever is already paid for; cost recorded in ledger | regenerating an unchanged asset is a no-op; new asset costs are ledgered | adapter unit tests with fake transport; offline | prompt injection from creative text; upload URL allowlist | disable adapter | Claude | Codex |
73:| P3-3 | Bind references into per-shot prompt compilation and provider payloads | F-06, F-07 | P3-2, P4-2 | reference ids → provider-specific tags and limits | prompt shows `@imageN` mapping; provider limit violations rejected pre-submit | compiler golden tests | upload expiry checked before submit | remove binding fields | Claude | Codex |
75:Exit gate: two shots share one character identity and the compiled prompts prove it; no asset
76:regenerated without a hash change.
78:### Phase 4 — Provider-independent generation
80:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
81:|---|---|---|---|---|---|---|---|---|---|---|
82:| P4-1 | `VideoProvider` protocol: capabilities, payload compile, submit, poll, cost | F-08 | P1-1 | extract KIE into an adapter with byte-identical payloads | KIE adapter golden payload equals current `kie_payload` | adapter contract + golden payload tests | no new credentials path | interface unused until wired | Claude | Codex |
83:| P4-2 | Provider-aware prompt compiler | F-07 | P4-1 | compile same IR to KIE / reference-tagging providers | per-provider golden outputs | compiler tests | injection-safe interpolation | old compiler default | Claude | Codex |
84:| P4-3 | Capability-aware selection (cost, duration, resolution, refs, availability) | F-08, F-20 | P4-1 | pure selector with explicit inputs; no auto-upgrade | selector refuses ineligible provider; cost delta printed in plan | selector tests | none | remove selector | Claude | Codex |
85:| P4-4 | HappyWan/Higgsfield adapter — gated on measured benefit | research register | P4-1, P4-2, benchmark | adapter + capability manifest; no subscription purchase | adapter passes contract tests against sandbox/mocks; live test only with budget approval | contract tests; live run marked blocked until approved | new vendor trust boundary reviewed | delete adapter | Claude | Codex |
87:Exit gate: KIE default unchanged and byte-identical; a second provider selectable but off.
89:### Phase 5 — Quality assurance and selective repair
91:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
92:|---|---|---|---|---|---|---|---|---|---|---|
93:| P5-1 | Deterministic checks stay; add shot-level metrics (motion energy, cut continuity, black within shot bounds) | F-09 | P1-3 | metrics module, no verdicts | metrics reproducible on fixtures | metric unit tests with known clips | none | remove metrics | Claude | Codex |
94:| P5-2 | Model-assisted rubric: narrative adherence, character/location/camera adherence, artifacts — per-shot score with reasons | F-09 | P5-1 | evaluator interface; scores are advisory, never auto-approve | rubric output includes evidence frames; low-confidence flagged | evaluator tests with recorded responses | frames may contain user content; no external upload without consent | disable evaluator | Claude | Codex |
95:| P5-3 | Human review checkpoint in the run state | F-09 | P5-2 | `review.json` per shot: approve/regenerate; run cannot complete without it | a shot without review blocks `check` | state-machine tests | none | delete field | Claude | Codex |
96:| P5-4 | Selective regeneration: per-shot budget, keeps approved clips, invalidates only dependent artifacts | F-10 | P5-3, P4-1 | regenerate one shot; ffmpeg splice; ledger event per attempt | approved shots are byte-identical after a regen of a neighbour | regen tests, hash-preservation test | budget ceiling enforced before submit | resume from snapshot | Claude | Codex |
97:| P5-5 | Variable-duration assembly with transitions | F-05 | P1-3 | timeline assembly, xfade only where specified | frame-exact output for mixed durations | assembly golden tests | none | fixed-duration path | Claude | Codex |
99:Exit gate: an approved shot cannot be silently replaced; a regenerated shot is the only thing
100:that changes; the ledger shows every attempt.
102:### Phase 6 — Dashboard, n8n, benchmark
104:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
105:|---|---|---|---|---|---|---|---|---|---|---|
106:| P6-1 | Dashboard: shot timeline, previz preview, asset browser, quality review, selective regen, final playback | F-15 | P5 | incremental routes + views; all logic stays in CLI/probe | every action exists as a CLI verb first; UI parity test | interaction tests, responsive checks, a11y | no secrets in DOM; CSP unchanged | hide routes | Claude | Codex |
107:| P6-2 | n8n invocation via a CLI wrapper with idempotency key and no duplicate spend | F-14 | P0-4 | duplicate-then-edit workflow (`_cinematic_v1`); never edit live | workflow calls `plan` then stops; render requires explicit approval flag | dry-run flow test; duplicate-spend test | n8n credential store only; no keys in JSON | disable new workflow | Claude | Codex |
108:| P6-3 | Benchmark execution per §2 | F-21 | P2-5, P4-4, P5 | run A–E only with explicit per-run budget approval | report states measured values and blocked cells | harness self-tests offline | budget approval recorded per run | stop after any run | Claude | Codex |
109:| P6-4 | Scorecard refresh with evidence | §3 | P6-3 | `docs/SCORECARD-2026-12-10.md` update | each score cites evidence or says blocked | n/a | none | revert doc | Claude | Codex |
111:## 2. Controlled benchmark methodology
113:Fixture: `business-collapse-short-001` (6 shots, 94 s). Same script, narration and review
114:verdict for every arm. Every arm records: previz wall time, render resource use, agent token
115:use, provider cost (from receipts, not estimates), generation latency, failed submissions,
116:regeneration cost, human minutes, and a blind quality score from two reviewers.
118:| Arm | What it measures | Status |
119:|---|---|---|
120:| A. Sculta still + zoompan (today) | control | runnable offline today |
121:| B. Blender/JANCTION with IR geometry | value of scene-specific previz | needs Phase 2 |
122:| C. Three.js + HyperFrames | whether the video's claim holds on this hardware/budget | needs Phase 2 spike |
123:| D. C + reference assets | value of character/location consistency | needs Phase 3 |
124:| E. Best arm + alternative video provider | value of provider switching | needs Phase 4 + budget |
126:Rules: one variable per arm; no arm runs without a stated budget and the user's approval for
127:that arm; tokens counted from the actual session, not estimated; blind scoring uses the same
128:rubric and the same two reviewers across arms; **blocked cells are reported as blocked**.
130:## 3. Scorecard baseline and targets
132:Baseline is in `docs/SCORECARD-2026-12-10.md`. Targets: ≥95 on every applicable dimension,
133:with security, financial safety and recovery non-negotiable. Blocked dimensions (live output
134:quality, provider flexibility until P4) stay blocked until evidence exists.
136:## 4. Architecture decision records to write
138:| ADR | Decision |
139:|---|---|
140:| ADR-001 | Cinematic IR v2 as the single shot description; v1 adapter retained |
141:| ADR-002 | Previz renderer interface; Blender/JANCTION remains default |
142:| ADR-003 | Three.js + HyperFrames: spike verdict (adopt / reject / defer) with measurements |
143:| ADR-004 | Reference asset store contract and provenance model |
144:| ADR-005 | Video provider interface and capability-aware selection |
145:| ADR-006 | Quality scoring: advisory vs gate; human checkpoint placement |
146:| ADR-007 | Selective regeneration and artifact invalidation rules |
147:| ADR-008 | n8n invocation boundary and idempotency |
149:## 5. Sequencing and review gates
151:```
152:P0 ──► P1 ──► P2 ──► P3 ──► P4 ──► P5 ──► P6
153:         │       │       │       │
154:         └───────┴───────┴───────┴── each phase: Codex review + suite green before next
155:```
157:Each phase ends with: suite green, dry-run parity for the existing fixture, a written review
158:record under `tasks/<PHASE>/claude-codex.md`, and an explicit user go/no-go. A phase may be
159:stopped at any point; the default path never depends on a half-finished phase.
161:## 6. Explicit non-goals
163:- No rewrite of `long_pipeline.py` into services or modules for its own sake.
164:- No new paid subscription before the benchmark shows a benefit.
165:- No live n8n workflow edit; duplicates only.
166:- No change to the no-local-render rule without measurement.
167:- No AI quality score used as proof of quality without human confirmation.

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^([4-8][0-9]):'"' NUL; rg -n '.' docs/MIGRATION-PLAN-2026-12-10.md | Select-Object -Skip 34 -First 52" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^def |''^KIE_|''^SEGMENT'"' pipelines/blender_kie/{long_pipeline,pipeline}.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'cinematic|benchmark|mission' tasks/CINEMATIC-UPGRADE docs/VIDEO_INTELLIGENCE_PACKAGE.md; Get-Content 'C:/Users/Y.CHEHBOUB/.codex/memories/rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md' | Select-Object -First 45" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'plan_hash|preflight|cancel|X-Forwarded|bind\\(|token|ledger|approval|media|price' dashboard/src/main.rs dashboard/probe.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'seedance|janction|blender|long_pipeline|short_pipeline|ffmpeg|executeCommand' workflows --count-matches; git rev-parse --short HEAD; git status --short --untracked-files=normal" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 exited 1 in 536ms:
At line:2 char:66
+ ...  '^def |^KIE_|^SEGMENT' pipelines/blender_kie/{long_pipeline,pipeline ...
+                                                                 ~
Missing argument in parameter list.
    + CategoryInfo          : ParserError: (:) [], ParentContainsErrorRecordException
    + FullyQualifiedErrorId : MissingArgument
 

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 1838ms:
dashboard/probe.py:4:  preflight [series.json] [janction|sculta]
dashboard/probe.py:5:                    the CLI's own preflight report (checks, not booleans)
dashboard/probe.py:10:  ledger <run dir>  spent/reserved/unknown summary
dashboard/probe.py:26:def preflight(series_path=None, provider="janction"):
dashboard/probe.py:39:    return lp.preflight_report(series, run_dir=PIPELINE, provider=provider)
dashboard/probe.py:58:        "plan_hash_short": lp.plan_hash(series),
dashboard/probe.py:62:def ledger(run_dir):
dashboard/probe.py:63:    path = Path(run_dir) / "ledger.json"
dashboard/probe.py:68:    return {"state": lp.ledger_state(data), "entries": len(data.get("entries") or [])}
dashboard/probe.py:73:    if mode == "preflight":
dashboard/probe.py:76:        print(json.dumps(preflight(series_path, provider)))
dashboard/probe.py:89:    if mode == "ledger" and len(argv) == 3:
dashboard/probe.py:90:        print(json.dumps(ledger(argv[2])))
dashboard/src/main.rs:177:    // A cross-site page can trigger GET side effects (preflight calls providers),
dashboard/src/main.rs:352:                "approved": path.join("approval.json").exists(),
dashboard/src/main.rs:613:            {"stage": "plan", "detail": "validate 1-32 segments, price the run, enforce budget"},
dashboard/src/main.rs:614:            {"stage": "preflight", "detail": "keys, quotas, balances, disk, binaries"},
dashboard/src/main.rs:721:async fn api_preflight(
dashboard/src/main.rs:746:        "preflight",
dashboard/src/main.rs:755:async fn api_prices(State(_state): State<Arc<AppState>>) -> ApiResult {
dashboard/src/main.rs:789:        "balances_endpoint": "/api/preflight",
dashboard/src/main.rs:815:    let live_ledger = run_probe(&state.root, "ledger", Some(&dir)).await.ok();
dashboard/src/main.rs:816:    let ledger = read_json(&dir.join("ledger.json"));
dashboard/src/main.rs:817:    let mut approval = read_json(&dir.join("approval.json"));
dashboard/src/main.rs:821:    let mut ledger_view = ledger.clone();
dashboard/src/main.rs:823:        &mut approval,
dashboard/src/main.rs:827:        &mut ledger_view,
dashboard/src/main.rs:834:    let counts = ledger
dashboard/src/main.rs:850:        "approval": approval,
dashboard/src/main.rs:851:        "ledger_counts": counts,
dashboard/src/main.rs:852:        "ledger_state": live_ledger.as_ref().and_then(|value| value.get("state")).cloned(),
dashboard/src/main.rs:853:        "ledger_entries": live_ledger.as_ref().and_then(|value| value.get("entries")).cloned(),
dashboard/src/main.rs:854:        "ledger": ledger_view,
dashboard/src/main.rs:909:async fn api_job_cancel(
dashboard/src/main.rs:930:        job.status = "cancelled".to_string();
dashboard/src/main.rs:931:        job.log.push_str("[cancelled by operator]\n");
dashboard/src/main.rs:937:    Ok(Json(json!({"ok": true, "id": id, "status": "cancelled"})))
dashboard/src/main.rs:1315:        .route("/api/preflight", get(api_preflight))
dashboard/src/main.rs:1316:        .route("/api/prices", get(api_prices))
dashboard/src/main.rs:1320:        .route("/api/job/cancel", post(api_job_cancel))
dashboard/src/main.rs:1326:    let listener = tokio::net::TcpListener::bind(("127.0.0.1", port))

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 2678ms:
docs/VIDEO_INTELLIGENCE_PACKAGE.md:90:| `C-05` | `02:36–03:05` | HappyWan is #1 on Higgsfield Video Arena ahead of Seedance 2.5 ("Cance 2.5") and cheaper, capped at 1080p vs. 4K. | Performance / Financial | **Independently verified** | High | `E-05`, `E-07`: Leads blind Arena (1194 vs 1152 Elo; 58% win rate), capped at 1080p; caveats: Seedance 2.5 leads acting & V2V, and Video Arena is a Higgsfield-hosted benchmark. |
tasks/CINEMATIC-UPGRADE\claude-codex.md:3:Subject: upgrade FFPmeg-n8n into a provider-independent cinematic production engine, starting
tasks/CINEMATIC-UPGRADE\claude-codex.md:39:interface and a measured benchmark.
tasks/CINEMATIC-UPGRADE\codex-review-1.md:21:You are the independent reviewer in this repository's Claude-Codex protocol (Codex plans and reviews; Claude implements). Review, read-only, the newly written planning set: docs/AUDIT-2026-12-10.md, docs/MIGRATION-PLAN-2026-12-10.md, docs/SCORECARD-2026-12-10.md, docs/RESEARCH-REGISTER-2026-12-10.md. Verify their factual claims against the actual source (pipelines/blender_kie, dashboard, workflows). Do not edit files. Do not run paid providers or network calls. Check specifically: (1) every audit finding is supported by the cited file:line and nothing important is missing; (2) the migration plan's sequencing is safe for the existing financial ledger, preflight, hash-binding and resume guarantees, and whether any phase could weaken them; (3) the scorecard is honest and its weights defensible; (4) the research register's verdicts are appropriately qualified; (5) whether the KIE seedance-2-mini 4-15s constraint finding is correctly scoped; (6) gaps between the plan and the mission requirements (cinematic IR, reference engine, provider independence, semantic QA, dashboard, n8n, benchmark). End with exactly one verdict line: 'VERDICT: APPROVED' or 'VERDICT: REVISE', then a numbered findings list with severity P0/P1/P2, evidence, and required change. Be adversarial; do not praise.
tasks/CINEMATIC-UPGRADE\codex-review-1.md:425:docs\claude-code\pages\agent-sdk\permissions.md
tasks/CINEMATIC-UPGRADE\codex-review-1.md:858:docs\claude-code\pages\permissions.md
tasks/CINEMATIC-UPGRADE\codex-review-1.md:859:docs\claude-code\pages\permission-modes.md
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2790:3:Read-only audit of FFPmeg-n8n as a cinematic AI video production engine, before any
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2819:37:| n8n workflows | `workflows/*.json` (9) | — | social/video generation pipelines; unrelated to the cinematic pipeline |
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2858:83:Severity: **P0** blocks the cinematic goal · **P1** blocks quality/scale · **P2** debt.
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2876:102:| F-14 | P1 | n8n cannot invoke the cinematic pipeline; no workflow references blender, janction, or either entry point. | `grep -l` over `workflows/*.json` → no matches | confirmed |
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2883:109:| F-21 | P1 | No benchmark harness. Episode comparisons exist only as prose in review records; nothing measures previz time, tokens, regeneration cost, or human intervention. | absent from source and docs | confirmed |
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2901:132:| Long single-pass clips | HappyWan up to 45 s @1080p | Seedance 2 Mini, 15 s @480p | Defer until benchmarked |
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2906:137:| Local footprint | headless Chrome + Node on the laptop | no local render | Keep no-local-render; benchmark before changing |
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2918:153:(F-05, F-20); reference asset store (F-06); benchmark harness (F-21); two subprocess calls
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2921:157:Sculta stay optional previz backends until a benchmark says otherwise.
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2952:5:benchmark, no second provider) are marked **blocked for final scoring** and carry a current
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2954:8:Method: 0–100 per dimension, weighted to 100. Weights reflect the mission: cinematic output and
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2976:33:- **46.75/100 is the honest baseline for the mission**, not a regression: the safety,
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2978:35:  the cinematic and provider half is close to absent.
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2980:37:  by writing code alone. They need a completed, approved live episode and a benchmark.
tasks/CINEMATIC-UPGRADE\codex-review-1.md:2990:49:| P4 | Provider flexibility 15→60 (one alternative adapter, benchmarked) |
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3016:26:2. **R-04 is not decision-grade.** Provider selection uses measured benchmark runs, never arena
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3033:47:   token cost on this workflow? (Phase 2 spike; benchmark arm C.)
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3071:3:Subject: upgrade FFPmeg-n8n into a provider-independent cinematic production engine, starting
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3099:39:interface and a measured benchmark.
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3124:19:   image, TTS) keeps its current implementation as the default until a benchmark wins.
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3137:35:| P0-4 | Add benchmark fixture layout | F-21 | none | `benchmarks/business-collapse-short-001/` with manifest schema, no paid execution | `benchmarks/README.md` + manifest validates offline | schema test | no keys in files | delete dir | Claude | Codex |
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3143:45:| P1-1 | Define `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, ref bindings) | F-01, F-02, F-05, F-06, F-17 | P0 | new schema + example; no runtime use | schema validates the existing short fixture through a v1 adapter; JSON-Schema check passes | schema validation tests (valid/invalid fixtures) | schema must reject free-text that reaches generated code | delete schema; v1 untouched | Claude | Codex |
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3158:65:cannot silently claim to render motion; no default-path change without a benchmark.
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3173:85:| P4-4 | HappyWan/Higgsfield adapter — gated on measured benefit | research register | P4-1, P4-2, benchmark | adapter + capability manifest; no subscription purchase | adapter passes contract tests against sandbox/mocks; live test only with budget approval | contract tests; live run marked blocked until approved | new vendor trust boundary reviewed | delete adapter | Claude | Codex |
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3185:102:### Phase 6 — Dashboard, n8n, benchmark
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3189:107:| P6-2 | n8n invocation via a CLI wrapper with idempotency key and no duplicate spend | F-14 | P0-4 | duplicate-then-edit workflow (`_cinematic_v1`); never edit live | workflow calls `plan` then stops; render requires explicit approval flag | dry-run flow test; duplicate-spend test | n8n credential store only; no keys in JSON | disable new workflow | Claude | Codex |
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3192:111:## 2. Controlled benchmark methodology
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3195:115:use, provider cost (from receipts, not estimates), generation latency, failed submissions,
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3233:164:- No new paid subscription before the benchmark shows a benefit.
tasks/CINEMATIC-UPGRADE\codex-review-1.md:3390:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'cinematic|benchmark|mission' tasks/CINEMATIC-UPGRADE docs/VIDEO_INTELLIGENCE_PACKAGE.md; Get-Content 'C:/Users/Y.CHEHBOUB/.codex/memories/rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md' | Select-Object -First 45" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
thread_id: 01a21ffd-8f7a-7753-aef9-f71280916590
updated_at: 2026-11-29T00:23:30+00:00
rollout_path: C:\Users\Y.CHEHBOUB\.codex\sessions\2026\11\28\rollout-2026-11-28T03-30-41-01a21ffd-8f7a-7753-aef9-f71280916590.jsonl
cwd: \\?\C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
git_branch: main

# Reviewed an 8-minute Blender/KIE video pipeline and Kodak episode, then documented the findings.

Rollout context: In `C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n`, an earlier user request asked for a simple, effective workflow improvement plan and documentation. The substantive rollout instead contains an independent review of the 8-minute voiceover pipeline and its Kodak episode, followed by the userâ€™s explicit request: â€œdocument everything in an md file.â€ The review was read-only apart from that later documentation request. No provider calls, rendering, TTS, spending, commits, or pushes occurred.

## Task 1: Independent review of the 8-minute pipeline and Kodak episode

Outcome: partial

Key steps:
- Reviewed `f62a408..6aa999c` on `main`, including the pipeline, tests, plan/review history, script, and generated series. Confirmed the current plan and script hashes match their archived approval pins.
- Confirmed the supplied offline suite passed: **58 tests, no failures or skips**. Verified all 32 episode narration strings match the reviewed script; they total 1,018 words and 6,505 characters. These results do not establish production correctness.
- Traced review records: plan reviews ended with an approved design, but both implementation inspection rounds were REVISE. The script reviewâ€™s second runner failed despite containing a captured REVISE response; the subsequent review approved the revised script. These approvals do not approve the complete implementation.
- Issued a **REVISE** verdict with 14 findings (2 high, 10 medium, 2 low), including Windows lock acquisition/release offsets, unverified previz provenance, retry crash recovery and budgeting gaps, the acknowledged missing JANCTION retry path and provisional accounting, failure-time reporting gaps, UNC paths in supposedly offline validation, incomplete audio-analysis error checks, a media URL-boundary issue, and an unsupported â€œfirst digital photographâ€ claim.
- Assessed acceptance criteria 1â€“9, separating offline tests and static code evidence from live provider, cost, and rendered-media behavior, which were not verified.

Preference signals:
- The user followed the review with â€œdocument everything in an md file.â€ In this instance, they wanted the detailed review captured in a durable Markdown artifact, not just summarized in chat. For similar review work, provide a complete report with the findings and verification evidence when asked, rather than only a short verdict.

Failures and how to do differently:
- A shell-based unittest invocation exited successfully but hid the test output. The test count was initially not claimed; direct subprocess capture of the explicit Python interpreter later confirmed all 58 tests passed. When PowerShell or the execution harness suppresses Python unittest stderr, capture the processâ€™s stdout and stderr directly before reporting test counts.
- A large initial file patch took unusually long and had to be terminated; no saved document resulted from that attempt. The report was then written through the context execution tool, which completed, and its complete contents, 14 finding headings, nine acceptance-criteria sections, severity counts, and single log reference were verified. Prefer staged or appropriately sized writes when large patches stall.

## Task 2: Save the independent review as Markdown

Outcome: success

Preference signals:
- The user said â€œdocument everything in an md file.â€ The report was saved as `BCR-8MIN-INDEPENDENT-REVIEW-2026-11-29.md`; an attributed link and concise review record were appended to `PLAN-8MIN-REVIEW.md`. This supports providing both the requested standalone report and a pointer in the projectâ€™s existing review log for similar documentation requests.

Key steps:
- Created the complete report with all 14 findings and recommended fixes, acceptance criteria 1â€“9, approval and reviewer-history checks, test and episode-consistency evidence, and limitations.
- Verified the saved file exactly matched the generated report, contained 14 unique findings and nine criteria, and that the review log contained exactly one new reference. `git diff --check` passed.
- No pipeline source or test files were changed; no commit or push was made.

References:
- `BCR-8MIN-INDEPENDENT-REVIEW-2026-11-29.md` â€” full review report.
- `PLAN-8MIN-REVIEW.md` â€” append-only implementation/review log updated with an attributed link.
- Offline verification command: `python -I -m unittest discover -s tests -v` from `pipelines/blender_kie`; captured output confirmed `Ran 58 tests` and `OK`.
- Review verdict: **REVISE**; 14 findings, with no live provider or assembled-video verification.

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 3865ms:
rg: NUL: Incorrect function. (os error 1)
47:| P1-3 | Variable shot duration through validate → frame math → assembly | F-05, F-20 | P1-1, P1-2 | per-shot `duration_seconds` (clamp 4–30); totals derived; KIE billing per task unchanged | 6×15 s fixture plans byte-identically; a 6/9/12 s fixture plans with correct totals | frame-math tests, plan parity tests | cost estimate must use per-shot billed seconds | keep v1 path default | Claude | Codex |
48:| P1-4 | Persist IR hash in approval and bind it | P1-1 | add `ir_sha256` beside `series_sha256` | resume refuses on IR drift | resume tests | hash canonicalisation (LF) | additive field; old runs load | Claude | Codex |
50:Exit gate: v1 plans and dry runs byte-identical; v2 fixture plans offline; suite green.
52:### Phase 2 — Previz engine from the IR
54:Epic: scene-specific geometry and real camera paths, no paid calls.
56:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
57:|---|---|---|---|---|---|---|---|---|---|---|
58:| P2-1 | Parametric scene builder library: subject rig (head/torso/limbs), prop primitives, environment builders (shelves, storefront row, room, table, aisle), palette application | F-01, F-04 | P1-1 | `scene_lib.py`; `build_scene.py` consumes IR | two different shots produce two visibly different scenes; geometry counts asserted | unit tests on generated `bpy` source tokens; offline render smoke (Blender optional) | only whitelisted params interpolate; no free text into code | new module; old builder fallback | Claude | Codex |
59:| P2-2 | Camera rig: orbit, pan, push, pull, dolly, tracking, crane, static; per-shot start/end/target | F-02 | P1-1 | camera spec → deterministic keyframes | each move has a golden keyframe table; invalid paths rejected | keyframe golden tests | numeric validation only | old 4-preset path remains selectable | Claude | Codex |
60:| P2-3 | Subject action primitives (turn, step, place, carry, sit, point) with frame ranges | F-04 | P2-1 | keyframed object transforms from IR | a shot with `place` produces non-camera keyframes | generated-source assertions | whitelist-only actions | fallback to static subject | Claude | Codex |
61:| P2-4 | Renderer interface: Blender/JANCTION, Sculta(still), local preview | F-03 | P2-1..3 | `previz_backend` protocol; sculta marked "still proxy" and refuses shots needing motion | backend selection recorded in approval; sculta refuses action shots | backend contract tests | none | keep current stage functions | Claude | Codex |
62:| P2-5 | Spike: Three.js + HyperFrames previz backend, offline, evaluated — not adopted by default | audit §4; research register | P2-1..3 | prototype under `pipelines/blender_kie/spikes/threejs/`, pinned deps, no paid calls | produces MP4 for one IR shot; measured build time and token cost recorded | spike test renders 1 shot headless in CI-capable environment | npm install is supply-chain risk: pinned lockfile, reviewed | delete spike dir | Claude | Codex |
64:Exit gate: previz for the 6-shot fixture is scene-specific and camera-path-correct; sculta
65:cannot silently claim to render motion; no default-path change without a benchmark.
67:### Phase 3 — Reference asset engine
69:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
70:|---|---|---|---|---|---|---|---|---|---|---|
71:| P3-1 | Asset store: stable id, content hash, provenance, licence, dimensions, provider, expiry | F-06 | P1-1 | `assets/` manifest per series; no generation yet | same asset reused across runs; hash mismatch refuses | store tests, tamper test | no secrets; licence required field | delete manifest | Claude | Codex |
72:| P3-2 | Character sheet / location plate generation adapter (image provider), approval-gated | F-06 | P3-1, P4-1 | one image adapter, default provider stays whichever is already paid for; cost recorded in ledger | regenerating an unchanged asset is a no-op; new asset costs are ledgered | adapter unit tests with fake transport; offline | prompt injection from creative text; upload URL allowlist | disable adapter | Claude | Codex |
73:| P3-3 | Bind references into per-shot prompt compilation and provider payloads | F-06, F-07 | P3-2, P4-2 | reference ids → provider-specific tags and limits | prompt shows `@imageN` mapping; provider limit violations rejected pre-submit | compiler golden tests | upload expiry checked before submit | remove binding fields | Claude | Codex |
75:Exit gate: two shots share one character identity and the compiled prompts prove it; no asset
76:regenerated without a hash change.
78:### Phase 4 — Provider-independent generation
80:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
81:|---|---|---|---|---|---|---|---|---|---|---|
82:| P4-1 | `VideoProvider` protocol: capabilities, payload compile, submit, poll, cost | F-08 | P1-1 | extract KIE into an adapter with byte-identical payloads | KIE adapter golden payload equals current `kie_payload` | adapter contract + golden payload tests | no new credentials path | interface unused until wired | Claude | Codex |
83:| P4-2 | Provider-aware prompt compiler | F-07 | P4-1 | compile same IR to KIE / reference-tagging providers | per-provider golden outputs | compiler tests | injection-safe interpolation | old compiler default | Claude | Codex |
84:| P4-3 | Capability-aware selection (cost, duration, resolution, refs, availability) | F-08, F-20 | P4-1 | pure selector with explicit inputs; no auto-upgrade | selector refuses ineligible provider; cost delta printed in plan | selector tests | none | remove selector | Claude | Codex |
85:| P4-4 | HappyWan/Higgsfield adapter — gated on measured benefit | research register | P4-1, P4-2, benchmark | adapter + capability manifest; no subscription purchase | adapter passes contract tests against sandbox/mocks; live test only with budget approval | contract tests; live run marked blocked until approved | new vendor trust boundary reviewed | delete adapter | Claude | Codex |
87:Exit gate: KIE default unchanged and byte-identical; a second provider selectable but off.
89:### Phase 5 — Quality assurance and selective repair
91:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
92:|---|---|---|---|---|---|---|---|---|---|---|
93:| P5-1 | Deterministic checks stay; add shot-level metrics (motion energy, cut continuity, black within shot bounds) | F-09 | P1-3 | metrics module, no verdicts | metrics reproducible on fixtures | metric unit tests with known clips | none | remove metrics | Claude | Codex |
94:| P5-2 | Model-assisted rubric: narrative adherence, character/location/camera adherence, artifacts — per-shot score with reasons | F-09 | P5-1 | evaluator interface; scores are advisory, never auto-approve | rubric output includes evidence frames; low-confidence flagged | evaluator tests with recorded responses | frames may contain user content; no external upload without consent | disable evaluator | Claude | Codex |
95:| P5-3 | Human review checkpoint in the run state | F-09 | P5-2 | `review.json` per shot: approve/regenerate; run cannot complete without it | a shot without review blocks `check` | state-machine tests | none | delete field | Claude | Codex |
96:| P5-4 | Selective regeneration: per-shot budget, keeps approved clips, invalidates only dependent artifacts | F-10 | P5-3, P4-1 | regenerate one shot; ffmpeg splice; ledger event per attempt | approved shots are byte-identical after a regen of a neighbour | regen tests, hash-preservation test | budget ceiling enforced before submit | resume from snapshot | Claude | Codex |
97:| P5-5 | Variable-duration assembly with transitions | F-05 | P1-3 | timeline assembly, xfade only where specified | frame-exact output for mixed durations | assembly golden tests | none | fixed-duration path | Claude | Codex |
99:Exit gate: an approved shot cannot be silently replaced; a regenerated shot is the only thing
100:that changes; the ledger shows every attempt.
102:### Phase 6 — Dashboard, n8n, benchmark
104:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
105:|---|---|---|---|---|---|---|---|---|---|---|
106:| P6-1 | Dashboard: shot timeline, previz preview, asset browser, quality review, selective regen, final playback | F-15 | P5 | incremental routes + views; all logic stays in CLI/probe | every action exists as a CLI verb first; UI parity test | interaction tests, responsive checks, a11y | no secrets in DOM; CSP unchanged | hide routes | Claude | Codex |
107:| P6-2 | n8n invocation via a CLI wrapper with idempotency key and no duplicate spend | F-14 | P0-4 | duplicate-then-edit workflow (`_cinematic_v1`); never edit live | workflow calls `plan` then stops; render requires explicit approval flag | dry-run flow test; duplicate-spend test | n8n credential store only; no keys in JSON | disable new workflow | Claude | Codex |
108:| P6-3 | Benchmark execution per §2 | F-21 | P2-5, P4-4, P5 | run A–E only with explicit per-run budget approval | report states measured values and blocked cells | harness self-tests offline | budget approval recorded per run | stop after any run | Claude | Codex |
109:| P6-4 | Scorecard refresh with evidence | §3 | P6-3 | `docs/SCORECARD-2026-12-10.md` update | each score cites evidence or says blocked | n/a | none | revert doc | Claude | Codex |
111:## 2. Controlled benchmark methodology
113:Fixture: `business-collapse-short-001` (6 shots, 94 s). Same script, narration and review
114:verdict for every arm. Every arm records: previz wall time, render resource use, agent token
115:use, provider cost (from receipts, not estimates), generation latency, failed submissions,
116:regeneration cost, human minutes, and a blind quality score from two reviewers.

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
 exited 1 in 9115ms:
workflows\evolution_video.json:10
workflows\FFPmeg_practice.json:4
workflows\imagevideo2026.json:1
workflows\StorySeries_Generator.json:4
workflows\YoutubeRepost.json:2
git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
spelling of the name, or if a path was included, verify that the path is correct and try again.
At line:2 char:113
+ ... ipeline|ffmpeg|executeCommand' workflows --count-matches; git rev-par ...
+                                                               ~~~
    + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
 
git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
spelling of the name, or if a path was included, verify that the path is correct and try again.
At line:2 char:141
+ ... d' workflows --count-matches; git rev-parse --short HEAD; git status  ...
+                                                               ~~~
    + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
 

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^def |''^KIE_|''^SEGMENT'"' pipelines/blender_kie/long_pipeline.py pipelines/blender_kie/pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'plan_hash|series_sha256|approval|preflight_report|ledger_reserve|write_report|expires|remaining|reconcile|status\\W.*unknown' pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '84 tests|129 tests|seedance|janction|blender|long_pipeline|short_pipeline' README.md; rg --files workflows; rg -li 'blender|janction|long_pipeline|short_pipeline' workflows; Get-Item -ErrorAction SilentlyContinue 'C:/Program Files/Git/cmd/git.exe','C:/Program Files/Git/bin/git.exe', '.git/HEAD'; rg -n 'Open|ACCEPT|COMPLETED|blocked|402|balance' pipelines/blender_kie/series/business-collapse-short-001/REVIEW.md | Select-Object -Last 25" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '.' pipelines/blender_kie/build_scene.py pipelines/blender_kie/sculta_previz.py pipelines/blender_kie/short_pipeline.py | Select-String 'build_scene.py:(7|1[3-9][0-9])\\b|sculta_previz.py:(2[0-5]|[6-9][0-9]|10[0-9])\\b|short_pipeline.py:([1-9]|[1-7][0-9])\\b'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 1229ms:
pipelines/blender_kie/pipeline.py:25:KIE_API = "https://api.kie.ai/api/v1"
pipelines/blender_kie/pipeline.py:26:KIE_FILES = "https://kieai.redpandaai.co/api/file-stream-upload"
pipelines/blender_kie/pipeline.py:33:def compose_prompt(spec):
pipelines/blender_kie/pipeline.py:59:def kie_payload(spec, video_url):
pipelines/blender_kie/pipeline.py:94:def janction_bin():
pipelines/blender_kie/pipeline.py:99:def render_command(scene_path, spec, out_dir, max_yen, test=False):
pipelines/blender_kie/pipeline.py:117:def shot_manifest(spec, spec_path, out_dir, scene_path, frames):
pipelines/blender_kie/pipeline.py:138:def find_previz(directory):
pipelines/blender_kie/pipeline.py:145:def _request():
pipelines/blender_kie/pipeline.py:150:def upload_to_kie(path, key, remote_name=None):
pipelines/blender_kie/pipeline.py:168:def create_task(payload, key):
pipelines/blender_kie/pipeline.py:183:def poll_task(task_id, key, timeout=900, interval=5):
pipelines/blender_kie/pipeline.py:213:def download(url, destination):
pipelines/blender_kie/pipeline.py:223:def main(argv=None):
pipelines/blender_kie/long_pipeline.py:35:SEGMENTS = 32
pipelines/blender_kie/long_pipeline.py:37:SEGMENT_SECONDS = 15
pipelines/blender_kie/long_pipeline.py:38:SEGMENT_FRAMES = SEGMENT_SECONDS * FPS  # 360
pipelines/blender_kie/long_pipeline.py:46:def total_frames(segment_count):
pipelines/blender_kie/long_pipeline.py:50:def total_seconds(segment_count):
pipelines/blender_kie/long_pipeline.py:58:KIE_BILLED_SECONDS_PER_TASK = 30
pipelines/blender_kie/long_pipeline.py:59:KIE_CREDITS_PER_SECOND = 2.4  # seedance-2-mini 480p with video reference
pipelines/blender_kie/long_pipeline.py:61:KIE_TASK_CREDITS = KIE_BILLED_SECONDS_PER_TASK * KIE_CREDITS_PER_SECOND  # 72
pipelines/blender_kie/long_pipeline.py:79:KIE_CREDIT_URL = pipeline.KIE_API + "/chat/credit"
pipelines/blender_kie/long_pipeline.py:107:def _reject_constant(value):
pipelines/blender_kie/long_pipeline.py:111:def load_series(path):
pipelines/blender_kie/long_pipeline.py:116:def _finite_number(value, label, minimum=0.0):
pipelines/blender_kie/long_pipeline.py:124:def safe_component(value, label):
pipelines/blender_kie/long_pipeline.py:133:def validate_run_path(path, series):
pipelines/blender_kie/long_pipeline.py:154:def _redact_credentials(text):
pipelines/blender_kie/long_pipeline.py:171:def narration_words(text):
pipelines/blender_kie/long_pipeline.py:175:def series_voice_id(series):
pipelines/blender_kie/long_pipeline.py:181:def validate_series(series, dry_run=False, check_music=True,
pipelines/blender_kie/long_pipeline.py:270:def derive_scene_spec(series, segment):
pipelines/blender_kie/long_pipeline.py:287:def narration_characters(series):
pipelines/blender_kie/long_pipeline.py:291:def estimate(series, previz_provider="janction"):
pipelines/blender_kie/long_pipeline.py:317:def plan_summary(series, previz_provider="janction"):
pipelines/blender_kie/long_pipeline.py:342:def _write_json(path, data):
pipelines/blender_kie/long_pipeline.py:349:def _read_json(path, default=None):
pipelines/blender_kie/long_pipeline.py:356:def _sha256_file(path):
pipelines/blender_kie/long_pipeline.py:364:def _sha256_bytes(data):
pipelines/blender_kie/long_pipeline.py:368:def _sha256_lf(path):
pipelines/blender_kie/long_pipeline.py:373:def review_binding(series_path):
pipelines/blender_kie/long_pipeline.py:410:def run_lock(run_dir):
pipelines/blender_kie/long_pipeline.py:444:def plan_hash(series=None):
pipelines/blender_kie/long_pipeline.py:453:def init_run(run_dir, series, approved_budget, previz_provider="janction", review=None):
pipelines/blender_kie/long_pipeline.py:485:def load_run(run_dir, segments_range=(SEGMENTS, SEGMENTS)):
pipelines/blender_kie/long_pipeline.py:505:def op_key(approval, stage, ordinal, attempt=1):
pipelines/blender_kie/long_pipeline.py:512:def ledger_state(ledger):
pipelines/blender_kie/long_pipeline.py:527:def reserve(ledger, approved_usd, key, usd, stage, ordinal, attempt=1,
pipelines/blender_kie/long_pipeline.py:547:def amend_reservation(ledger, approved_usd, key, usd):
pipelines/blender_kie/long_pipeline.py:562:def set_provider(ledger, key, provider_id):
pipelines/blender_kie/long_pipeline.py:570:def commit(ledger, key, usd=None, cost_status="estimated"):
pipelines/blender_kie/long_pipeline.py:583:def release(ledger, key, note="terminal provider failure", charged_usd=0.0,
pipelines/blender_kie/long_pipeline.py:597:def mark_unknown(ledger, key):
pipelines/blender_kie/long_pipeline.py:605:def find_entry(ledger, key):
pipelines/blender_kie/long_pipeline.py:612:def blocking_entries(ledger, stage):
pipelines/blender_kie/long_pipeline.py:634:def assert_no_unknown(ledger, stage):
pipelines/blender_kie/long_pipeline.py:643:def record_provider(run_dir, stage, ordinal, value):
pipelines/blender_kie/long_pipeline.py:650:def _kie_actual(record, fallback_usd):
pipelines/blender_kie/long_pipeline.py:658:def _upload_name(run_uuid, ordinal, generation, path):
pipelines/blender_kie/long_pipeline.py:662:def _url_reachable(url):
pipelines/blender_kie/long_pipeline.py:671:def ensure_reference(uploads, run_uuid, ordinal, path, key,
pipelines/blender_kie/long_pipeline.py:710:def _run(command, **kwargs):
pipelines/blender_kie/long_pipeline.py:716:def ffprobe(path):
pipelines/blender_kie/long_pipeline.py:735:def normalize_video(src, dst, frames=SEGMENT_FRAMES, short_tolerance=0.2):
pipelines/blender_kie/long_pipeline.py:763:def make_card(dst, color_hex, frames=CARD_FRAMES, text=None, accent=None):
pipelines/blender_kie/long_pipeline.py:789:def normalize_voice(src, dst, seconds=SEGMENT_SECONDS):
pipelines/blender_kie/long_pipeline.py:798:def make_silence(dst, seconds):
pipelines/blender_kie/long_pipeline.py:807:def concat_files(paths, dst, reencode_video=False, frames=None):
pipelines/blender_kie/long_pipeline.py:828:def mux(video, audio, dst, music=None):
pipelines/blender_kie/long_pipeline.py:849:def mean_volume(path):
pipelines/blender_kie/long_pipeline.py:863:def black_runs(path, duration=0.5, pix_th=0.10):
pipelines/blender_kie/long_pipeline.py:880:def integrated_loudness(path):
pipelines/blender_kie/long_pipeline.py:892:def black_errors(runs, duration=TOTAL_SECONDS):
pipelines/blender_kie/long_pipeline.py:905:def mapping_errors(mapped, expected):
pipelines/blender_kie/long_pipeline.py:916:def _requests():
pipelines/blender_kie/long_pipeline.py:920:def elevenlabs_tts(series, text, key, speed=None):
pipelines/blender_kie/long_pipeline.py:952:def _voice_env_id():
pipelines/blender_kie/long_pipeline.py:958:def resolved_voice_id(series):
pipelines/blender_kie/long_pipeline.py:976:def elevenlabs_tier(key):
pipelines/blender_kie/long_pipeline.py:980:def elevenlabs_remaining(key):
pipelines/blender_kie/long_pipeline.py:984:def elevenlabs_account(key):
pipelines/blender_kie/long_pipeline.py:994:def kie_credits(key):
pipelines/blender_kie/long_pipeline.py:1004:def _kill_process_tree(process):
pipelines/blender_kie/long_pipeline.py:1013:def janction_balance_yen():
pipelines/blender_kie/long_pipeline.py:1035:def janction_estimate(scene_path, max_yen):
pipelines/blender_kie/long_pipeline.py:1058:def janction_status(job_id):
pipelines/blender_kie/long_pipeline.py:1070:def _gpu_seconds_from_job(job):
pipelines/blender_kie/long_pipeline.py:1086:def janction_render(scene_path, out_dir, max_yen, idem_key, estimate_id=None):
pipelines/blender_kie/long_pipeline.py:1106:def _previz_path(run_dir, ordinal):
pipelines/blender_kie/long_pipeline.py:1110:def _voice_path(run_dir, ordinal):
pipelines/blender_kie/long_pipeline.py:1114:def _clip_path(run_dir, ordinal):
pipelines/blender_kie/long_pipeline.py:1118:def _scene_path(run_dir, ordinal):
pipelines/blender_kie/long_pipeline.py:1122:def previz_binding(run_dir, series, ordinal):
pipelines/blender_kie/long_pipeline.py:1137:def recover_previz(run_dir, series, ordinal, job_id, ledger, ledger_path, key, entry):
pipelines/blender_kie/long_pipeline.py:1168:def stage_previz(run_dir, series, approval, ledger_path, max_yen_per_job):
pipelines/blender_kie/long_pipeline.py:1320:def _previz_still_path(run_dir, ordinal):
pipelines/blender_kie/long_pipeline.py:1324:def _sculta_scene_path(run_dir, ordinal):
pipelines/blender_kie/long_pipeline.py:1328:def stage_previz_sculta(run_dir, series, approval):
pipelines/blender_kie/long_pipeline.py:1364:def previz_ok(path):
pipelines/blender_kie/long_pipeline.py:1377:def voice_ok(path):
pipelines/blender_kie/long_pipeline.py:1388:def _narration_sha(text):
pipelines/blender_kie/long_pipeline.py:1392:def record_voice(run_dir, series, ordinal, attempt, request_id):
pipelines/blender_kie/long_pipeline.py:1406:def voice_receipt(run_dir, series, ordinal):
pipelines/blender_kie/long_pipeline.py:1423:def voice_binding_ok(run_dir, series, ordinal):
pipelines/blender_kie/long_pipeline.py:1429:def tts_attempts_needed(run_dir, series, ledger, run_uuid, ordinal):
pipelines/blender_kie/long_pipeline.py:1453:def stage_voice(run_dir, series, approval, ledger_path, eleven_key):
pipelines/blender_kie/long_pipeline.py:1570:def clip_ok(path):
pipelines/blender_kie/long_pipeline.py:1583:def _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key):
pipelines/blender_kie/long_pipeline.py:1592:def _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key, ledger,
pipelines/blender_kie/long_pipeline.py:1610:def _terminal(error):
pipelines/blender_kie/long_pipeline.py:1614:def _record_clip(run_dir, series, ordinal, task_id, credits):
pipelines/blender_kie/long_pipeline.py:1634:def reconcile_accepted_clip(run_dir, series, ordinal, approval, ledger, ledger_path,
pipelines/blender_kie/long_pipeline.py:1684:def stage_clips(run_dir, series, approval, ledger_path, kie_key):
pipelines/blender_kie/long_pipeline.py:1830:def binding_errors(run_dir, series):
pipelines/blender_kie/long_pipeline.py:1850:def captured_music(run_dir, series, approval):
pipelines/blender_kie/long_pipeline.py:1861:def music_problem(path):
pipelines/blender_kie/long_pipeline.py:1873:def stage_assemble(run_dir, series, approval):
pipelines/blender_kie/long_pipeline.py:1926:def assembly_errors(run_dir, series):
pipelines/blender_kie/long_pipeline.py:1956:def check_run(run_dir, allow_candidate=False, segments_range=(SEGMENTS, SEGMENTS)):
pipelines/blender_kie/long_pipeline.py:2044:def _streams(path):
pipelines/blender_kie/long_pipeline.py:2052:def _safe_duration(path):
pipelines/blender_kie/long_pipeline.py:2059:def write_report(run_dir, series, approval, status="completed", error=None):
pipelines/blender_kie/long_pipeline.py:2106:def pending_work(series, run_dir, provider=None):
pipelines/blender_kie/long_pipeline.py:2165:def command_plan(args, segments_range=(SEGMENTS, SEGMENTS)):
pipelines/blender_kie/long_pipeline.py:2191:def preflight_report(series, approval=None, run_dir=None, provider=None):
pipelines/blender_kie/long_pipeline.py:2290:def _preflight(series, approval, run_dir):
pipelines/blender_kie/long_pipeline.py:2297:def _execute(out, series, approval, args, segments_range=(SEGMENTS, SEGMENTS),
pipelines/blender_kie/long_pipeline.py:2330:def command_render(args, segments_range=(SEGMENTS, SEGMENTS)):
pipelines/blender_kie/long_pipeline.py:2363:def command_resume(args, segments_range=(SEGMENTS, SEGMENTS)):
pipelines/blender_kie/long_pipeline.py:2372:def command_check(args, segments_range=(SEGMENTS, SEGMENTS)):
pipelines/blender_kie/long_pipeline.py:2385:def command_previz(args, segments_range=(SEGMENTS, SEGMENTS)):
pipelines/blender_kie/long_pipeline.py:2409:def command_reconcile(args, segments_range=(SEGMENTS, SEGMENTS)):
pipelines/blender_kie/long_pipeline.py:2444:def load_env_file(path=ENV_FILE, environ=None):
pipelines/blender_kie/long_pipeline.py:2462:def main(argv=None):

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 1713ms:
391:                       ("series JSON SHA256", "series_sha256")):
403:        "series_sha256": recorded.get("series_sha256") or _sha256_lf(series_path),
404:        "recorded": sorted(recorded) == ["script_sha256", "series_sha256"],
444:def plan_hash(series=None):
469:    approval = {
472:        "series_sha256": _sha256_file(snapshot),
473:        "plan_sha256": plan_hash(series),
479:    _write_json(run_dir / "approval.json", approval)
482:    return approval
487:    approval = _read_json(run_dir / "approval.json")
488:    if not approval:
489:        raise SystemExit("not a run directory (approval.json missing): " + str(run_dir))
491:    if _sha256_file(snapshot) != approval["series_sha256"]:
495:    _finite_number(approval.get("approved_budget_usd"), "approved_budget_usd")
496:    if approval.get("previz_provider", "janction") not in ("janction", "sculta"):
497:        raise SystemExit("approval.json has an unknown previz_provider")
498:    if approval.get("music_sha256"):
500:        if captured is None or _sha256_file(captured) != approval["music_sha256"]:
502:    return series, approval
505:def op_key(approval, stage, ordinal, attempt=1):
506:    return f"{approval['run_uuid']}-{stage}-{ordinal:02d}-a{attempt}"
638:            "unreconciled submissions must be resolved before continuing: "
684:    expires_at = slot.get("expires_at", 0)
688:        and expires_at - UPLOAD_SAFETY_SECONDS > now
702:        "expires_at": now + UPLOAD_TTL_SECONDS,
980:def elevenlabs_remaining(key):
990:    remaining = int(body.get("character_limit", 0)) - int(body.get("character_count", 0))
991:    return remaining, str(body.get("tier", "")).lower()
1162:        entry["note"] = {**note, "usage_unreconciled": True}
1164:        entry["note"] = {**note, "usage_unreconciled": False}
1168:def stage_previz(run_dir, series, approval, ledger_path, max_yen_per_job):
1171:    if approval.get("previz_provider", "janction") == "sculta":
1172:        return stage_previz_sculta(run_dir, series, approval)
1177:        keys = [op_key(approval, "previz", ordinal),
1178:                op_key(approval, "previz", ordinal, attempt=2)]
1234:            key = op_key(approval, "previz", ordinal, attempt=attempt)
1247:                reserve(ledger, approval["approved_budget_usd"], key, ceiling_usd,
1252:                amend_reservation(ledger, approval["approved_budget_usd"], key, ceiling_usd)
1276:                            "reconcile before retrying"
1284:                            f"previz {ordinal:02d} failed twice; reconcile manually"
1290:                    f"(job {job_id or 'unknown'}, status {status or 'unknown'}); "
1328:def stage_previz_sculta(run_dir, series, approval):
1453:def stage_voice(run_dir, series, approval, ledger_path, eleven_key):
1461:            "unreconciled narration submission must be resolved: " + entry["key"]
1465:        * tts_attempts_needed(run_dir, series, ledger, approval["run_uuid"], i)
1468:    remaining = elevenlabs_remaining(eleven_key)
1469:    if remaining < pending_chars:
1470:        raise SystemExit(f"ElevenLabs quota too low: {remaining} characters left")
1478:                f"{existing['state']}; reconcile manually"
1482:            reserve(ledger, approval["approved_budget_usd"], key, usd, "tts", ordinal, attempt)
1512:        first_key = op_key(approval, "tts", ordinal)
1513:        retry_key = op_key(approval, "tts", ordinal, attempt=2)
1534:                "reconcile manually"
1544:                    "reconcile manually"
1549:                    "record; reconcile manually"
1583:def _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key):
1585:    url = ensure_reference(uploads, approval["run_uuid"], ordinal, previz, kie_key)
1634:def reconcile_accepted_clip(run_dir, series, ordinal, approval, ledger, ledger_path,
1641:    keys = [op_key(approval, "kie", ordinal),
1642:            op_key(approval, "kie", ordinal, attempt=2)]
1684:def stage_clips(run_dir, series, approval, ledger_path, kie_key):
1694:        payload = _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key)
1696:            reserve(ledger, approval["approved_budget_usd"], key, usd, "kie", ordinal, attempt)
1714:            reconcile_accepted_clip(run_dir, series, ordinal, approval, ledger, ledger_path, kie_key)
1718:        key1 = op_key(approval, "kie", ordinal)
1719:        key2 = op_key(approval, "kie", ordinal, attempt=2)
1725:                    f"shot {ordinal:02d} has an unknown submission; reconcile manually"
1731:                    f"shot {ordinal:02d} exhausted its KIE retry; reconcile manually"
1776:                    f"KIE submission for shot {ordinal:02d} has no task ID; reconcile manually"
1850:def captured_music(run_dir, series, approval):
1856:    if approval.get("music_sha256") != _sha256_file(captured):
1857:        raise SystemExit("captured music hash does not match the approval")
1873:def stage_assemble(run_dir, series, approval):
1914:    music = captured_music(run_dir, series, approval)
1958:    series, approval = load_run(run_dir, segments_range=segments_range)
2059:def write_report(run_dir, series, approval, status="completed", error=None):
2072:        "run_uuid": approval["run_uuid"],
2073:        "series_sha256": approval["series_sha256"],
2074:        "plan_sha256": approval.get("plan_sha256"),
2075:        "previz_provider": approval.get("previz_provider", "janction"),
2076:        "approved_budget_usd": approval["approved_budget_usd"],
2110:    approval = _read_json(run_dir / "approval.json", {})
2111:    run_uuid = approval.get("run_uuid", "")
2112:    provider = provider or approval.get("previz_provider", "janction")
2191:def preflight_report(series, approval=None, run_dir=None, provider=None):
2197:    approval = approval or {}
2198:    provider = provider or approval.get("previz_provider", "janction")
2235:    if pending and approval.get("approved_budget_usd") is not None:
2237:        available = (approval["approved_budget_usd"]
2241:            f"remaining work ${pending['usd']} exceeds available authorization "
2242:            f"${available:.2f} (approved ${approval['approved_budget_usd']})",
2257:            remaining, tier = elevenlabs_account(os.environ["ELEVENLABS_API_KEY"])
2258:            add("elevenlabs:quota", remaining >= need, f">= {need} characters",
2259:                remaining, f"ElevenLabs quota too low: {remaining} characters left",
2290:def _preflight(series, approval, run_dir):
2291:    report = preflight_report(series, approval, run_dir)
2297:def _execute(out, series, approval, args, segments_range=(SEGMENTS, SEGMENTS),
2302:            _preflight(series, approval, out)
2304:        stage_previz(out, series, approval, ledger_path, args.max_yen)
2305:        stage_voice(out, series, approval, ledger_path, os.environ["ELEVENLABS_API_KEY"])
2306:        stage_clips(out, series, approval, ledger_path, os.environ["KIE_API_KEY"])
2307:        stage_assemble(out, series, approval)
2308:        write_report(out, series, approval, status="checking")
2312:        record = write_report(out, series, approval)
2319:            write_report(out, series, approval, status="failed", error=message)
2346:                            ("series_sha256", series_path)):
2357:        approval = init_run(out, series, approved, provider, review)
2358:        _execute(out, series, approval, args, segments_range=segments_range,
2365:    series, approval = load_run(out, segments_range=segments_range)
2368:        _execute(out, series, approval, args, segments_range=segments_range)
2378:    series, _approval = load_run(args.run, segments_range=segments_range)
2388:    series, approval = load_run(out, segments_range=segments_range)
2389:    provider = approval.get("previz_provider", "janction")
2395:        stage_previz(out, series, approval, out / "ledger.json", 0)
2409:def command_reconcile(args, segments_range=(SEGMENTS, SEGMENTS)):
2428:            release(ledger, args.key, note=args.evidence or "reconciled manually",
2430:        find_entry(ledger, args.key)["reconciled"] = {
2491:    reconcile = sub.add_parser(
2492:        "reconcile", help="record the real outcome of an intent or unknown entry")
2493:    reconcile.add_argument("--run", required=True)
2494:    reconcile.add_argument("--key", required=True, help="ledger operation key")
2495:    reconcile.add_argument("--outcome", required=True, choices=("committed", "failed"))
2496:    reconcile.add_argument("--usd", required=True, type=float,
2498:    reconcile.add_argument("--evidence", default="",
2500:    reconcile.set_defaults(fn=command_reconcile)

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 2863ms:

pipelines/blender_kie/short_pipeline.py:1:"""Short-form pipeline: 1-32 shots, duration = 4 s + 15 s * N.
pipelines/blender_kie/short_pipeline.py:2:
pipelines/blender_kie/short_pipeline.py:3:Thin CLI over the shared, parameterized core in `long_pipeline.py`. Plan:
pipelines/blender_kie/short_pipeline.py:4:PLAN-SHORT.md. The 8-minute pipeline keeps its exact-32 contract; this
pipelines/blender_kie/short_pipeline.py:5:entry point accepts any 1-32 segment series and derives every frame total
pipelines/blender_kie/short_pipeline.py:6:from the series itself.
pipelines/blender_kie/short_pipeline.py:7:
pipelines/blender_kie/short_pipeline.py:8:Nothing here spends money unless `render` is called with `--approve-budget`.
pipelines/blender_kie/short_pipeline.py:9:"""
pipelines/blender_kie/short_pipeline.py:10:
pipelines/blender_kie/short_pipeline.py:11:import argparse
pipelines/blender_kie/short_pipeline.py:12:import sys
pipelines/blender_kie/short_pipeline.py:13:from functools import partial
pipelines/blender_kie/short_pipeline.py:14:
pipelines/blender_kie/short_pipeline.py:15:import long_pipeline as core
pipelines/blender_kie/short_pipeline.py:16:
pipelines/blender_kie/short_pipeline.py:17:SEGMENT_RANGE = (1, core.SEGMENTS)
pipelines/blender_kie/short_pipeline.py:18:
pipelines/blender_kie/short_pipeline.py:19:
pipelines/blender_kie/short_pipeline.py:20:def main(argv=None):
pipelines/blender_kie/short_pipeline.py:21:    core.load_env_file()
pipelines/blender_kie/short_pipeline.py:22:    parser = argparse.ArgumentParser(description=__doc__)
pipelines/blender_kie/short_pipeline.py:23:    sub = parser.add_subparsers(dest="command", required=True)
pipelines/blender_kie/short_pipeline.py:24:
pipelines/blender_kie/short_pipeline.py:25:    plan = sub.add_parser("plan", help="validate the series and print the 
plan and cost")
pipelines/blender_kie/short_pipeline.py:26:    plan.add_argument("--series", required=True)
pipelines/blender_kie/short_pipeline.py:27:    plan.add_argument("--out", help="run directory the plan would use")
pipelines/blender_kie/short_pipeline.py:28:    plan.add_argument("--dry-run", action="store_true", help="offline; no 
keys, no network")
pipelines/blender_kie/short_pipeline.py:29:    plan.add_argument("--previz-provider", choices=("janction", "sculta"),
pipelines/blender_kie/short_pipeline.py:30:                      default="janction", help="janction cloud previz 
(default) or local sculta")
pipelines/blender_kie/short_pipeline.py:31:    plan.add_argument("--forma-preview", action="store_true",
pipelines/blender_kie/short_pipeline.py:32:                      help="render the offline 4-view Forma proxy for shot 
1 into --out/forma-preview")
pipelines/blender_kie/short_pipeline.py:33:    plan.set_defaults(fn=partial(core.command_plan, 
segments_range=SEGMENT_RANGE))
pipelines/blender_kie/short_pipeline.py:34:
pipelines/blender_kie/short_pipeline.py:35:    render = sub.add_parser("render", help="run the full pipeline; spends 
money")
pipelines/blender_kie/short_pipeline.py:36:    render.add_argument("--series", required=True)
pipelines/blender_kie/short_pipeline.py:37:    render.add_argument("--out", required=True)
pipelines/blender_kie/short_pipeline.py:38:    render.add_argument("--approve-budget", type=float, required=True, 
help="USD ceiling")
pipelines/blender_kie/short_pipeline.py:39:    render.add_argument("--max-yen", type=int, default=40, help="per-job 
JANCTION ceiling")
pipelines/blender_kie/short_pipeline.py:40:    render.add_argument("--previz-provider", choices=("janction", "sculta"),
pipelines/blender_kie/short_pipeline.py:41:                        default="janction", help="janction cloud previz 
(default) or local sculta")
pipelines/blender_kie/short_pipeline.py:42:    render.set_defaults(fn=partial(core.command_render, 
segments_range=SEGMENT_RANGE))
pipelines/blender_kie/short_pipeline.py:43:
pipelines/blender_kie/short_pipeline.py:44:    resume = sub.add_parser("resume", help="continue an existing run from 
its snapshot")
pipelines/blender_kie/short_pipeline.py:45:    resume.add_argument("--run", required=True)
pipelines/blender_kie/short_pipeline.py:46:    resume.add_argument("--max-yen", type=int, default=40)
pipelines/blender_kie/short_pipeline.py:47:    resume.set_defaults(fn=partial(core.command_resume, 
segments_range=SEGMENT_RANGE))
pipelines/blender_kie/short_pipeline.py:48:
pipelines/blender_kie/short_pipeline.py:49:    check = sub.add_parser("check", help="verify artifacts without 
spending")
pipelines/blender_kie/short_pipeline.py:50:    check.add_argument("--run", required=True)
pipelines/blender_kie/short_pipeline.py:51:    check.set_defaults(fn=partial(core.command_check, 
segments_range=SEGMENT_RANGE))
pipelines/blender_kie/short_pipeline.py:52:
pipelines/blender_kie/short_pipeline.py:53:    previz = sub.add_parser(
pipelines/blender_kie/short_pipeline.py:54:        "previz", help="refresh local sculta previz for an existing run; no 
spend")
pipelines/blender_kie/short_pipeline.py:55:    previz.add_argument("--run", required=True)
pipelines/blender_kie/short_pipeline.py:56:    previz.set_defaults(fn=partial(core.command_previz, 
segments_range=SEGMENT_RANGE))
pipelines/blender_kie/short_pipeline.py:57:
pipelines/blender_kie/short_pipeline.py:58:    reconcile = sub.add_parser(
pipelines/blender_kie/short_pipeline.py:59:        "reconcile", help="record the real outcome of an intent or unknown 
entry")
pipelines/blender_kie/short_pipeline.py:60:    reconcile.add_argument("--run", required=True)
pipelines/blender_kie/short_pipeline.py:61:    reconcile.add_argument("--key", required=True, help="ledger operation 
key")
pipelines/blender_kie/short_pipeline.py:62:    reconcile.add_argument("--outcome", required=True, 
choices=("committed", "failed"))
pipelines/blender_kie/short_pipeline.py:63:    reconcile.add_argument("--usd", required=True, type=float,
pipelines/blender_kie/short_pipeline.py:64:                           help="amount the provider actually charged")
pipelines/blender_kie/short_pipeline.py:65:    reconcile.add_argument("--evidence", default="",
pipelines/blender_kie/short_pipeline.py:66:                           help="provider receipt id, statement line, or 
URL")
pipelines/blender_kie/short_pipeline.py:67:    reconcile.set_defaults(fn=partial(core.command_reconcile, 
segments_range=SEGMENT_RANGE))
pipelines/blender_kie/short_pipeline.py:68:
pipelines/blender_kie/short_pipeline.py:69:    args = parser.parse_args(argv)
pipelines/blender_kie/short_pipeline.py:70:    return args.fn(args)
pipelines/blender_kie/short_pipeline.py:71:
pipelines/blender_kie/short_pipeline.py:72:
pipelines/blender_kie/short_pipeline.py:73:if __name__ == "__main__":
pipelines/blender_kie/short_pipeline.py:74:    sys.exit(main())
pipelines/blender_kie/sculta_previz.py:20:PAD_COLOR = "0xf2f2f2"
pipelines/blender_kie/sculta_previz.py:21:VIEWS = {"orbit": "iso", "push": "front", "pan": "iso", "static": "front"}
pipelines/blender_kie/sculta_previz.py:24:def _hex_rgb(value):
pipelines/blender_kie/sculta_previz.py:25:    return tuple(round(int(value[i:i + 2], 16) / 255, 4) for i in (1, 3, 5))
pipelines/blender_kie/sculta_previz.py:60:    stream = streams[0]
pipelines/blender_kie/sculta_previz.py:61:    return (stream.get("codec_name") == "png"
pipelines/blender_kie/sculta_previz.py:62:            and stream.get("width") == SCULTA_SIZE
pipelines/blender_kie/sculta_previz.py:63:            and stream.get("height") == SCULTA_SIZE)
pipelines/blender_kie/sculta_previz.py:66:def render_still(script_text, script_path, png_path, camera_move, 
timeout=180):
pipelines/blender_kie/sculta_previz.py:67:    """Render one square PNG with sculta; raises RuntimeError with provider 
output."""
pipelines/blender_kie/sculta_previz.py:68:    script_path = Path(script_path)
pipelines/blender_kie/sculta_previz.py:69:    png_path = Path(png_path)
pipelines/blender_kie/sculta_previz.py:70:    script_path.write_text(script_text, encoding="utf8")
pipelines/blender_kie/sculta_previz.py:71:    npx = shutil.which("npx") or "npx"
pipelines/blender_kie/sculta_previz.py:72:    command = [npx, "-y", "-p", SCULTA_PACKAGE, "sculta", "render", 
"--scene",
pipelines/blender_kie/sculta_previz.py:73:               "--view", VIEWS[camera_move], "--size", str(SCULTA_SIZE),
pipelines/blender_kie/sculta_previz.py:74:               "--out", str(png_path), str(script_path)]
pipelines/blender_kie/sculta_previz.py:75:    try:
pipelines/blender_kie/sculta_previz.py:76:        result = subprocess.run(command, capture_output=True, text=True, 
timeout=timeout)
pipelines/blender_kie/sculta_previz.py:77:    except (OSError, subprocess.SubprocessError) as error:
pipelines/blender_kie/sculta_previz.py:78:        raise RuntimeError("sculta render could not run: " + str(error)) 
from error
pipelines/blender_kie/sculta_previz.py:79:    if result.returncode != 0:
pipelines/blender_kie/sculta_previz.py:80:        detail = (result.stdout + result.stderr).strip()[-800:]
pipelines/blender_kie/sculta_previz.py:81:        raise RuntimeError("sculta render failed: " + detail)
pipelines/blender_kie/sculta_previz.py:82:    if not still_ok(png_path):
pipelines/blender_kie/sculta_previz.py:83:        raise RuntimeError("sculta render produced no valid still")
pipelines/blender_kie/sculta_previz.py:86:def make_motion_video(still, dst, camera_move, frames, fps, width, height, 
timeout=180):
pipelines/blender_kie/sculta_previz.py:87:    """Turn the still into a previz clip with a synthetic camera move."""
pipelines/blender_kie/sculta_previz.py:88:    pad_top = (height - width) // 2
pipelines/blender_kie/sculta_previz.py:89:    if camera_move == "push":
pipelines/blender_kie/sculta_previz.py:90:        zoom = (f"zoompan=z='1+0.25*on/{frames}':d=1:"
pipelines/blender_kie/sculta_previz.py:91:                
f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}")
pipelines/blender_kie/sculta_previz.py:92:    elif camera_move == "pan":
pipelines/blender_kie/sculta_previz.py:93:        zoom = (f"zoompan=z='1.08':d=1:x='(iw-iw/zoom)*on/{frames}':"
pipelines/blender_kie/sculta_previz.py:94:                f"y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}")
pipelines/blender_kie/sculta_previz.py:95:    elif camera_move == "orbit":
pipelines/blender_kie/sculta_previz.py:96:        zoom = (f"zoompan=z='1.08':d=1:x='(iw-iw/zoom)*(1-on/{frames})':"
pipelines/blender_kie/sculta_previz.py:97:                f"y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}")
pipelines/blender_kie/sculta_previz.py:98:    else:
pipelines/blender_kie/sculta_previz.py:99:        zoom = 
(f"zoompan=z='1':d=1:x='0':y='0':s={width}x{height}:fps={fps}")
pipelines/blender_kie/sculta_previz.py:100:    graph = (f"drawbox=x=0:y=0:w=64:h=48:color={PAD_COLOR}:t=fill,"
pipelines/blender_kie/sculta_previz.py:101:             f"scale={width}:{width}:flags=lanczos,"
pipelines/blender_kie/sculta_previz.py:102:             f"pad={width}:{height}:0:{pad_top}:color={PAD_COLOR},{zoom}")
pipelines/blender_kie/sculta_previz.py:103:    command = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1",
pipelines/blender_kie/sculta_previz.py:104:               "-framerate", str(fps), "-i", str(still), "-vf", graph,
pipelines/blender_kie/sculta_previz.py:105:               "-frames:v", str(frames), "-pix_fmt", "yuv420p",
pipelines/blender_kie/sculta_previz.py:106:               "-c:v", "libx264", "-r", str(fps), str(dst)]
pipelines/blender_kie/sculta_previz.py:107:    try:
pipelines/blender_kie/sculta_previz.py:108:        result = subprocess.run(command, capture_output=True, text=True, 
timeout=timeout)
pipelines/blender_kie/sculta_previz.py:109:    except (OSError, subprocess.SubprocessError) as error:
pipelines/blender_kie/build_scene.py:7:CAMERA_MOVES = {"orbit", "push", "pan", "static"}
pipelines/blender_kie/build_scene.py:130:def material(name, rgb, roughness=0.65):
pipelines/blender_kie/build_scene.py:131:    mat = bpy.data.materials.new(name)
pipelines/blender_kie/build_scene.py:132:    mat.use_nodes = True
pipelines/blender_kie/build_scene.py:133:    bsdf = mat.node_tree.nodes["Principled BSDF"]
pipelines/blender_kie/build_scene.py:134:    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
pipelines/blender_kie/build_scene.py:135:    bsdf.inputs["Roughness"].default_value = roughness
pipelines/blender_kie/build_scene.py:136:    return mat
pipelines/blender_kie/build_scene.py:139:bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
pipelines/blender_kie/build_scene.py:140:ground = bpy.context.object
pipelines/blender_kie/build_scene.py:141:ground.name = "Ground"
pipelines/blender_kie/build_scene.py:142:ground.data.materials.append(material("GroundMat", GROUND))
pipelines/blender_kie/build_scene.py:144:# Subject is a simple capsule built from primitives so it reads as a 
character.
pipelines/blender_kie/build_scene.py:145:bpy.ops.mesh.primitive_uv_sphere_add(radius=0.45, location=(0, 0, 0.9))
pipelines/blender_kie/build_scene.py:146:head = bpy.context.object
pipelines/blender_kie/build_scene.py:147:head.name = "SubjectHead"
pipelines/blender_kie/build_scene.py:148:head.data.materials.append(material("SubjectMat", SUBJECT))
pipelines/blender_kie/build_scene.py:150:bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=1.1, location=(0, 0, 
0.05))
pipelines/blender_kie/build_scene.py:151:body = bpy.context.object
pipelines/blender_kie/build_scene.py:152:body.name = "SubjectBody"
pipelines/blender_kie/build_scene.py:153:body.data.materials.append(material("SubjectMat2", SUBJECT))
pipelines/blender_kie/build_scene.py:155:# Friendly cube actor, fixed on the opposite side of the orbit path.
pipelines/blender_kie/build_scene.py:156:bpy.ops.mesh.primitive_cube_add(size=1.2, location=(-1.8, 0, 0.6))
pipelines/blender_kie/build_scene.py:157:cube = bpy.context.object
pipelines/blender_kie/build_scene.py:158:cube.name = "Companion"
pipelines/blender_kie/build_scene.py:159:cube.data.materials.append(material("AccentMat", ACCENT))
pipelines/blender_kie/build_scene.py:161:bpy.ops.object.light_add(type="AREA", location=(-3.5, -3.5, 5.0))
pipelines/blender_kie/build_scene.py:162:key = bpy.context.object
pipelines/blender_kie/build_scene.py:163:key.name = "Key"
pipelines/blender_kie/build_scene.py:164:key.data.energy = 900
pipelines/blender_kie/build_scene.py:165:key.data.size = 5
pipelines/blender_kie/build_scene.py:167:bpy.ops.object.light_add(type="AREA", location=(3.5, 2.0, 3.0))
pipelines/blender_kie/build_scene.py:168:fill = bpy.context.object
pipelines/blender_kie/build_scene.py:169:fill.name = "Fill"
pipelines/blender_kie/build_scene.py:170:fill.data.energy = 250
pipelines/blender_kie/build_scene.py:171:fill.data.size = 4
pipelines/blender_kie/build_scene.py:173:world = bpy.data.worlds.new("World")
pipelines/blender_kie/build_scene.py:174:world.use_nodes = True
pipelines/blender_kie/build_scene.py:175:world.node_tree.nodes["Background"].inputs[0].default_value = (0.05, 0.06, 
0.08, 1)
pipelines/blender_kie/build_scene.py:176:scene.world = world
pipelines/blender_kie/build_scene.py:178:bpy.ops.object.camera_add(location=CAM_START)
pipelines/blender_kie/build_scene.py:179:cam = bpy.context.object
pipelines/blender_kie/build_scene.py:180:cam.name = "Camera"
pipelines/blender_kie/build_scene.py:181:scene.camera = cam
pipelines/blender_kie/build_scene.py:183:target = bpy.data.objects.new("Target", None)
pipelines/blender_kie/build_scene.py:184:scene.collection.objects.link(target)
pipelines/blender_kie/build_scene.py:185:target.location = (-0.9, 0, 0.8)
pipelines/blender_kie/build_scene.py:186:track = cam.constraints.new(type="TRACK_TO")
pipelines/blender_kie/build_scene.py:187:track.target = target
pipelines/blender_kie/build_scene.py:188:track.track_axis = "TRACK_NEGATIVE_Z"
pipelines/blender_kie/build_scene.py:189:track.up_axis = "UP_Y"
pipelines/blender_kie/build_scene.py:191:for frame, position in ((1, CAM_START), (FRAMES, CAM_END)):
pipelines/blender_kie/build_scene.py:192:    cam.location = Vector(position)
pipelines/blender_kie/build_scene.py:193:    cam.keyframe_insert(data_path="location", frame=frame)
pipelines/blender_kie/build_scene.py:194:'''



hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 5282ms:
14:| Long-form pipeline | `pipelines/blender_kie/` | Script + `series.json` → 32 previz shots → voice → 32 clips → `final.mp4` |
21:`pipelines/blender_kie/long_pipeline.py` produces a 480×854, 24 fps, 484-second video from
33:cd pipelines/blender_kie
36:python long_pipeline.py plan \
41:python long_pipeline.py render \
45:python long_pipeline.py check --run runs/business-collapse-001/2026-11-28-a
97:cd pipelines/blender_kie
101:129 tests cover validation, KIE payloads, upload expiry, budgets, retries, resume, bindings,
workflows\StorySeries_Generator.json
workflows\nanobananHailu.json
workflows\sora2_setup.md
workflows\TelegramBot.json
workflows\Veo3longVideos.json
workflows\YoutubeRepost.json
workflows\FFPmeg_practice.json
workflows\evolution_video.json
workflows\imagevideo2026.json
workflows\sora2.json


    Directory: C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\.git


Mode                 LastWriteTime         Length Name                                                                 
----                 -------------         ------ ----                                                                 
-a----        04/12/2026     17:14             21 HEAD                                                                 
33:- A paid run remains blocked until the reviewer records an APPROVED verdict here and the user
158:- Status: DRAFT. A paid run remains blocked until the independent reviewer records an
177:  No web browsing, provider calls, balance probes, TTS, KIE/JANCTION calls, rendering, or
297:- Status: DRAFT. A paid run remains blocked until the independent reviewer records an
319:  browsing, provider calls, balance probes, TTS, KIE/JANCTION calls, rendering, or spend.
440:KIE or JANCTION submission, no render, no spend. The 402 evidence from 2026-12-07 stands.



hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
codex
The plan puts variable duration ahead of provider-aware validation and makes the reference phase depend on work scheduled after it. I’m checking how those changes would affect preflight, pending submissions, and existing run snapshots.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p = Get-Content '"'pipelines/blender_kie/long_pipeline.py'; foreach ("'$i in @(181..205 + 240..285 + 291..341 + 373..408 + 444..545)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p = Get-Content '"'pipelines/blender_kie/long_pipeline.py'; foreach ("'$i in @(612..708 + 1328..1361 + 1684..1710 + 2106..2190 + 2191..2288)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p = Get-Content '"'pipelines/blender_kie/pipeline.py'; foreach ("'$i in @(33..91 + 150..222 + 251..322)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'benchmark|wall.time|human.minutes|token.usage' -g '*.py' -g '*.rs' -g '*.js' pipelines dashboard; rg -n '4.?15|4.?30|seedance-2-5|seedance-2-fast' docs pipelines/blender_kie -g '*.md' -g '*.py' -g '"'!codex-review*'"' | Select-Object -First 55; rg -n 'test_.*(dry_run|preflight|retry|resume|ssrf|subprocess)' pipelines/blender_kie/tests" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p = Get-Content '"'pipelines/blender_kie/long_pipeline.py'; foreach ("'$i in @(1873..1954 + 2297..2441)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p = Get-Content '"'dashboard/src/main.rs'; foreach ("'$i in @(168..185 + 895..938 + 1040..1155)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 1016ms:
181: def validate_series(series, dry_run=False, check_music=True,
182:                     segments_range=(SEGMENTS, SEGMENTS)):
183:     if not isinstance(series, dict):
184:         raise ValueError("series must be an object")
185:     for key in ("series_id", "run_id", "title"):
186:         if not str(series.get(key, "")).strip():
187:             raise ValueError(key + " is required")
188:     if series.get("fps") != FPS:
189:         raise ValueError(f"fps must be {FPS}")
190:     if list(series.get("resolution") or []) != [WIDTH, HEIGHT]:
191:         raise ValueError(f"resolution must be [{WIDTH}, {HEIGHT}]")
192:     if series.get("segment_seconds") != SEGMENT_SECONDS:
193:         raise ValueError(f"segment_seconds must be {SEGMENT_SECONDS}")
194:     kie = series.get("kie") or {}
195:     if not isinstance(kie, dict):
196:         raise ValueError("kie must be an object")
197:     if kie.get("model") != "bytedance/seedance-2-mini":
198:         raise ValueError("kie.model must be bytedance/seedance-2-mini")
199:     if kie.get("resolution") != "480p":
200:         raise ValueError("kie.resolution must be 480p")
201:     if kie.get("aspect_ratio") != "9:16":
202:         raise ValueError("kie.aspect_ratio must be 9:16")
203:     if kie.get("generate_audio") is not False:
204:         raise ValueError("kie.generate_audio must be false; narration is separate")
205:     voice = series.get("voice") or {}
240:         if not isinstance(segment, dict):
241:             raise ValueError(where + " must be an object")
242:         shot_id = segment.get("shot_id")
243:         if not isinstance(shot_id, str) or not SHOT_ID.fullmatch(shot_id):
244:             raise ValueError(where + ".shot_id must match ^[A-Za-z0-9_-]{1,32}$")
245:         if shot_id.upper() in WINDOWS_RESERVED:
246:             raise ValueError(where + ".shot_id is a Windows reserved name")
247:         folded = shot_id.casefold()
248:         if folded in seen:
249:             raise ValueError("duplicate shot_id (case-insensitive): " + shot_id)
250:         seen.add(folded)
251:         narration = segment.get("narration")
252:         if not isinstance(narration, str) or not narration.strip():
253:             raise ValueError(where + ".narration is required")
254:         if "\n" in narration or "\r" in narration or "<" in narration:
255:             raise ValueError(where + ".narration must be one plain-text line")
256:         if not 25 <= narration_words(narration) <= 42:
257:             raise ValueError(where + ".narration must be 25-42 words")
258:         palette = segment.get("palette") or {}
259:         if not isinstance(palette, dict):
260:             raise ValueError(where + ".palette must be an object")
261:         if set(palette) != {"ground", "subject", "accent"}:
262:             raise ValueError(where + ".palette must contain exactly ground, subject, accent")
263:         for key in ("ground", "subject", "accent"):
264:             if not re.fullmatch(r"#[0-9a-fA-F]{6}", str(palette.get(key, ""))):
265:                 raise ValueError(f"{where}.palette.{key} must be a #rrggbb colour")
266:         build_scene.validate(derive_scene_spec(series, segment))
267:     return series
268: 
269: 
270: def derive_scene_spec(series, segment):
271:     """Copy a shot's visual fields and inject the series timing; snapshot untouched."""
272:     spec = {
273:         key: segment[key]
274:         for key in ("shot_id", "prompt", "action", "camera_move", "camera_detail",
275:                     "negative_prompt", "palette", "references")
276:         if key in segment
277:     }
278:     spec["duration_seconds"] = series["segment_seconds"]
279:     spec["fps"] = series["fps"]
280:     spec["resolution"] = list(series["resolution"])
281:     return spec
282: 
283: 
284: # ---------------------------------------------------------------- estimates
285: 
291: def estimate(series, previz_provider="janction"):
292:     count = len(series["segments"])
293:     previz_yen = (
294:         0.0 if previz_provider == "sculta" else
295:         count * SEGMENT_FRAMES * JANCTION_GPU_SECONDS_PER_FRAME
296:         * JANCTION_JPY_PER_GPU_SECOND
297:     )
298:     kie_credits = count * KIE_TASK_CREDITS
299:     tts_credits = narration_characters(series)
300:     previz_usd = previz_yen * JPY_PER_USD
301:     kie_usd = kie_credits * USD_PER_CREDIT
302:     tts_usd = tts_credits * TTS_USD_PER_CREDIT
303:     return {
304:         "janction_jobs": 0 if previz_provider == "sculta" else count,
305:         "janction_yen": round(previz_yen, 2),
306:         "janction_usd": round(previz_usd, 2),
307:         "kie_tasks": count,
308:         "kie_credits": round(kie_credits, 2),
309:         "kie_usd": round(kie_usd, 2),
310:         "tts_requests": count,
311:         "tts_characters": tts_credits,
312:         "tts_usd": round(tts_usd, 2),
313:         "total_usd": round(previz_usd + kie_usd + tts_usd, 2),
314:     }
315: 
316: 
317: def plan_summary(series, previz_provider="janction"):
318:     summary = estimate(series, previz_provider)
319:     count = len(series["segments"])
320:     summary.update({
321:         "series_id": series["series_id"],
322:         "run_id": series["run_id"],
323:         "segments": count,
324:         "frames_per_clip": SEGMENT_FRAMES,
325:         "card_frames": CARD_FRAMES,
326:         "total_frames": total_frames(count),
327:         "total_seconds": total_seconds(count),
328:         "shots": [
329:             {"ordinal": i, "shot_id": s["shot_id"],
330:              "narration_words": narration_words(s["narration"])}
331:             for i, s in enumerate(series["segments"], start=1)
332:         ],
333:     })
334:     if previz_provider != "janction":
335:         summary["previz_provider"] = previz_provider
336:     return summary
337: 
338: 
339: # ---------------------------------------------------------------- atomic state
340: 
341: 
373: def review_binding(series_path):
374:     """Content release gate: the verdict and the bytes it approved.
375: 
376:     Returns None when there is no REVIEW.md beside the series. Hashes come from
377:     the "Current raw-byte ... SHA256" section written by a review round; when a
378:     review has a verdict but no hashes, the current files are bound instead.
379:     """
380:     series_path = Path(series_path)
381:     series_dir = series_path.parent
382:     review = series_dir / "REVIEW.md"
383:     if not review.exists():
384:         return None
385:     text = review.read_text(encoding="utf8")
386:     verdict = None
387:     for match in re.finditer(r"(?:Verdict|Result):\s*\*{0,2}([A-Z]+)\*{0,2}", text):
388:         verdict = match.group(1)
389:     recorded = {}
390:     for label, key in (("script SHA256", "script_sha256"),
391:                        ("series JSON SHA256", "series_sha256")):
392:         # Each review round appends its own block; the newest round wins.
393:         matches = list(re.finditer(
394:             r"Current raw-byte[^\n]{0,40}?" + label + r":\s*`?([0-9a-f]{64})`?", text))
395:         if matches:
396:             recorded[key] = matches[-1].group(1)
397:     script = series_dir / "script.md"
398:     binding = {
399:         "review": str(review.name),
400:         "verdict": verdict,
401:         "script_sha256": recorded.get("script_sha256")
402:         or (_sha256_lf(script) if script.exists() else None),
403:         "series_sha256": recorded.get("series_sha256") or _sha256_lf(series_path),
404:         "recorded": sorted(recorded) == ["script_sha256", "series_sha256"],
405:     }
406:     return binding
407: 
408: 
444: def plan_hash(series=None):
445:     short = series is not None and len(series["segments"]) != SEGMENTS
446:     candidate = Path(__file__).resolve().parents[2] / (
447:         "PLAN-SHORT.md" if short else "PLAN-8MIN.md")
448:     if candidate.exists():
449:         return _sha256_file(candidate)
450:     return None
451: 
452: 
453: def init_run(run_dir, series, approved_budget, previz_provider="janction", review=None):
454:     if previz_provider not in ("janction", "sculta"):
455:         raise SystemExit("previz_provider must be janction or sculta")
456:     run_dir = Path(run_dir)
457:     run_dir.mkdir(parents=True, exist_ok=True)
458:     existing = [p for p in run_dir.iterdir() if p.name != "lock"]
459:     if existing:
460:         raise SystemExit("run directory is not empty; use resume: " + str(run_dir))
461:     snapshot = run_dir / "series.snapshot.json"
462:     _write_json(snapshot, series)
463:     music = series.get("music")
464:     music_sha = None
465:     if music:
466:         captured = run_dir / ("music" + Path(music).suffix.lower())
467:         shutil.copyfile(Path(music).expanduser(), captured)
468:         music_sha = _sha256_file(captured)
469:     approval = {
470:         "run_uuid": str(uuid.uuid4()),
471:         "approved_budget_usd": round(_finite_number(approved_budget, "approved budget"), 2),
472:         "series_sha256": _sha256_file(snapshot),
473:         "plan_sha256": plan_hash(series),
474:         "music_sha256": music_sha,
475:         "previz_provider": previz_provider,
476:         "review": review,
477:         "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
478:     }
479:     _write_json(run_dir / "approval.json", approval)
480:     _write_json(run_dir / "ledger.json", {"entries": []})
481:     _write_json(run_dir / "uploads.json", {"uploads": {}})
482:     return approval
483: 
484: 
485: def load_run(run_dir, segments_range=(SEGMENTS, SEGMENTS)):
486:     run_dir = Path(run_dir)
487:     approval = _read_json(run_dir / "approval.json")
488:     if not approval:
489:         raise SystemExit("not a run directory (approval.json missing): " + str(run_dir))
490:     snapshot = run_dir / "series.snapshot.json"
491:     if _sha256_file(snapshot) != approval["series_sha256"]:
492:         raise SystemExit("series snapshot hash mismatch; refusing to resume")
493:     series = _read_json(snapshot)
494:     validate_series(series, check_music=False, segments_range=segments_range)
495:     _finite_number(approval.get("approved_budget_usd"), "approved_budget_usd")
496:     if approval.get("previz_provider", "janction") not in ("janction", "sculta"):
497:         raise SystemExit("approval.json has an unknown previz_provider")
498:     if approval.get("music_sha256"):
499:         captured = next(run_dir.glob("music.*"), None)
500:         if captured is None or _sha256_file(captured) != approval["music_sha256"]:
501:             raise SystemExit("captured music file is missing or changed; refusing to resume")
502:     return series, approval
503: 
504: 
505: def op_key(approval, stage, ordinal, attempt=1):
506:     return f"{approval['run_uuid']}-{stage}-{ordinal:02d}-a{attempt}"
507: 
508: 
509: # ---------------------------------------------------------------- ledger
510: 
511: 
512: def ledger_state(ledger):
513:     spent = 0.0
514:     reserved = 0.0
515:     unknown = []
516:     for entry in ledger["entries"]:
517:         if entry["state"] in ("committed", "failed"):
518:             spent += entry.get("usd", 0.0)
519:         elif entry["state"] in ("intent", "unknown"):
520:             reserved += entry.get("usd", 0.0)
521:         if entry["state"] == "unknown":
522:             unknown.append(entry["key"])
523:     return {"spent_usd": round(spent, 4), "reserved_usd": round(reserved, 4),
524:             "unknown": unknown}
525: 
526: 
527: def reserve(ledger, approved_usd, key, usd, stage, ordinal, attempt=1,
528:             provider_id=None, note=None):
529:     if any(entry["key"] == key for entry in ledger["entries"]):
530:         raise RuntimeError("operation key already recorded: " + key)
531:     state = ledger_state(ledger)
532:     if state["spent_usd"] + state["reserved_usd"] + usd > approved_usd + 1e-9:
533:         raise BudgetError(
534:             f"{key}: budget {approved_usd} would be exceeded "
535:             f"(spent {state['spent_usd']}, reserved {state['reserved_usd']}, need {usd})"
536:         )
537:     ledger["entries"].append({
538:         "key": key, "stage": stage, "ordinal": ordinal, "attempt": attempt,
539:         "state": "intent", "usd": round(usd, 4),
540:         "reserved_usd": round(usd, 4), "actual_usd": None,
541:         "cost_status": "estimated",
542:         "provider_id": provider_id, "note": note,
543:         "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
544:     })
545: 

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 1167ms:
612: def blocking_entries(ledger, stage):
613:     """Open submissions that cannot be reconstructed safely at stage start.
614: 
615:     JANCTION is idempotent, so an open previz intent is resubmitted with the
616:     same key. A KIE intent with a task ID is polled instead of resubmitted.
617:     Everything else (TTS, or a KIE intent with no task ID) is a hard stop.
618:     """
619:     blocking = []
620:     for entry in ledger["entries"]:
621:         if entry["stage"] != stage:
622:             continue
623:         if entry["state"] == "unknown":
624:             blocking.append(entry)
625:         elif entry["state"] == "intent":
626:             if stage == "previz":
627:                 continue
628:             if stage == "kie" and entry.get("provider_id"):
629:                 continue
630:             blocking.append(entry)
631:     return blocking
632: 
633: 
634: def assert_no_unknown(ledger, stage):
635:     blocking = blocking_entries(ledger, stage)
636:     if blocking:
637:         raise SystemExit(
638:             "unreconciled submissions must be resolved before continuing: "
639:             + ", ".join(entry["key"] for entry in blocking)
640:         )
641: 
642: 
643: def record_provider(run_dir, stage, ordinal, value):
644:     path = Path(run_dir) / "long-run.json"
645:     record = _read_json(path, {}) or {}
646:     record.setdefault("providers", {}).setdefault(stage, {})[f"{ordinal:02d}"] = value
647:     _write_json(path, record)
648: 
649: 
650: def _kie_actual(record, fallback_usd):
651:     credits = (record or {}).get("creditsConsumed")
652:     return float(credits) * USD_PER_CREDIT if credits is not None else fallback_usd
653: 
654: 
655: # ---------------------------------------------------------------- uploads
656: 
657: 
658: def _upload_name(run_uuid, ordinal, generation, path):
659:     return f"{run_uuid}_{ordinal:02d}_g{generation}_{_sha256_file(path)[:12]}.mp4"
660: 
661: 
662: def _url_reachable(url):
663:     try:
664:         build_scene._validate_reference_url(url)
665:         response = pipeline._request().head(url, timeout=15, allow_redirects=False)
666:         return response.status_code == 200
667:     except Exception:
668:         return False
669: 
670: 
671: def ensure_reference(uploads, run_uuid, ordinal, path, key,
672:                      upload=None, now=None, probe=None):
673:     """Return a live KIE reference URL, refreshing an expired or dead upload.
674: 
675:     KIE deletes uploads after 24 h. Reuse a stored URL only inside the safety
676:     window and only when it still answers; otherwise upload the validated local
677:     artifact under a new generation name so stale CDN state cannot serve the
678:     expired object.
679:     """
680:     upload = upload or pipeline.upload_to_kie
681:     probe = probe or _url_reachable
682:     now = time.time() if now is None else now
683:     slot = uploads["uploads"].setdefault(str(ordinal), {"generation": 0})
684:     expires_at = slot.get("expires_at", 0)
685:     usable = (
686:         slot.get("url")
687:         and slot.get("sha256") == _sha256_file(path)
688:         and expires_at - UPLOAD_SAFETY_SECONDS > now
689:         and probe(slot["url"])
690:     )
691:     if usable:
692:         return slot["url"]
693:     slot["generation"] = int(slot.get("generation", 0)) + 1
694:     name = _upload_name(run_uuid, ordinal, slot["generation"], path)
695:     url = upload(path, key, name)
696:     build_scene._validate_reference_url(url)
697:     slot.update({
698:         "url": url,
699:         "remote_name": name,
700:         "sha256": _sha256_file(path),
701:         "uploaded_at": now,
702:         "expires_at": now + UPLOAD_TTL_SECONDS,
703:     })
704:     return url
705: 
706: 
707: # ---------------------------------------------------------------- media
708: 
1328: def stage_previz_sculta(run_dir, series, approval):
1329:     """Local previz: sculta still + ffmpeg motion proxy. No provider spend."""
1330:     run_dir = Path(run_dir)
1331:     for ordinal, segment in enumerate(series["segments"], start=1):
1332:         final = _previz_path(run_dir, ordinal)
1333:         still = _previz_still_path(run_dir, ordinal)
1334:         record = _read_json(run_dir / "long-run.json", {}) or {}
1335:         entry = ((record.get("providers") or {}).get("previz") or {}).get(f"{ordinal:02d}")
1336:         same_revision = bool(entry and entry.get("provider") == "sculta"
1337:                              and entry.get("revision") == sculta_previz.REVISION)
1338:         if same_revision:
1339:             if previz_ok(final) and entry.get("sha256") == _sha256_file(final):
1340:                 continue
1341:             raise SystemExit(f"previz {ordinal:02d} accepted artifact is missing or invalid")
1342:         if previz_ok(final) and (not entry or entry.get("provider") != "sculta"):
1343:             raise SystemExit(
1344:                 f"previz {ordinal:02d} exists without an accepted sculta record"
1345:             )
1346:         # No sculta record, or a stale local revision: (re)render below.
1347:         script = sculta_previz.build_script(series, segment)
1348:         sculta_previz.render_still(script, _sculta_scene_path(run_dir, ordinal),
1349:                                    still, segment["camera_move"])
1350:         sculta_previz.make_motion_video(still, final, segment["camera_move"],
1351:                                         SEGMENT_FRAMES, FPS, WIDTH, HEIGHT)
1352:         if not previz_ok(final):
1353:             raise RuntimeError(f"previz {ordinal:02d} failed frame validation")
1354:         record_provider(run_dir, "previz", ordinal, {
1355:             "provider": "sculta",
1356:             "tool": sculta_previz.SCULTA_PACKAGE,
1357:             "revision": sculta_previz.REVISION,
1358:             "shot_id": segment["shot_id"],
1359:             "sha256": _sha256_file(final),
1360:             "still_sha256": _sha256_file(still),
1361:         })
1684: def stage_clips(run_dir, series, approval, ledger_path, kie_key):
1685:     run_dir = Path(run_dir)
1686:     (run_dir / "clips").mkdir(parents=True, exist_ok=True)
1687:     ledger = _read_json(ledger_path)
1688:     assert_no_unknown(ledger, "kie")
1689:     uploads_path = run_dir / "uploads.json"
1690:     uploads = _read_json(uploads_path)
1691:     usd = KIE_TASK_CREDITS * USD_PER_CREDIT
1692: 
1693:     def submit(ordinal, segment, key, attempt):
1694:         payload = _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key)
1695:         if find_entry(ledger, key) is None:
1696:             reserve(ledger, approval["approved_budget_usd"], key, usd, "kie", ordinal, attempt)
1697:         _write_json(ledger_path, ledger)
1698:         try:
1699:             task_id = pipeline.create_task(payload, kie_key)
1700:         except Exception:
1701:             mark_unknown(ledger, key)
1702:             _write_json(ledger_path, ledger)
1703:             raise
1704:         set_provider(ledger, key, task_id)
1705:         _write_json(ledger_path, ledger)
1706:         return task_id
1707: 
1708:     def finish(ordinal, task_id, key):
1709:         _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key,
1710:                          ledger, ledger_path, key, usd)
2106: def pending_work(series, run_dir, provider=None):
2107:     """Work that still needs a NEW paid submission, not polling or finalizing."""
2108:     run_dir = Path(run_dir)
2109:     ledger = _read_json(run_dir / "ledger.json", {"entries": []})
2110:     approval = _read_json(run_dir / "approval.json", {})
2111:     run_uuid = approval.get("run_uuid", "")
2112:     provider = provider or approval.get("previz_provider", "janction")
2113:     local_previz = provider == "sculta"
2114:     previz = 0
2115:     kie = 0
2116:     voice_chars = 0
2117:     for i in range(1, len(series["segments"]) + 1):
2118:         if not local_previz and not previz_ok(_previz_path(run_dir, i)):
2119:             entries = [find_entry(ledger, f"{run_uuid}-previz-{i:02d}-a{attempt}")
2120:                        for attempt in (1, 2)]
2121:             covered = any(
2122:                 e and (
2123:                     e["state"] == "committed"
2124:                     or (e["state"] == "intent" and e.get("provider_id"))
2125:                 )
2126:                 for e in entries
2127:             )
2128:             exhausted = any(e and e["state"] == "failed" for e in entries[1:])
2129:             if not covered and not exhausted:
2130:                 previz += 1
2131:         if not voice_binding_ok(run_dir, series, i):
2132:             voice_chars += (
2133:                 len(series["segments"][i - 1]["narration"])
2134:                 * tts_attempts_needed(run_dir, series, ledger, run_uuid, i)
2135:             )
2136:         if not clip_ok(_clip_path(run_dir, i)):
2137:             entries = [find_entry(ledger, f"{run_uuid}-kie-{i:02d}-a{attempt}")
2138:                        for attempt in (1, 2)]
2139:             covered = any(
2140:                 e and (
2141:                     e["state"] == "committed"
2142:                     or (e["state"] == "intent" and e.get("provider_id"))
2143:                 )
2144:                 for e in entries
2145:             )
2146:             if not covered:
2147:                 kie += 1
2148:     previz_yen = (0.0 if local_previz else
2149:                   previz * SEGMENT_FRAMES * JANCTION_GPU_SECONDS_PER_FRAME
2150:                   * JANCTION_JPY_PER_GPU_SECOND)
2151:     other_usd = (previz_yen * JPY_PER_USD
2152:                  + kie * KIE_TASK_CREDITS * USD_PER_CREDIT)
2153:     tts_usd = voice_chars * TTS_USD_PER_CREDIT
2154:     retry_reserve = other_usd * RETRY_RESERVE_FRACTION
2155:     return {
2156:         "previz_jobs": previz,
2157:         "voice_characters": voice_chars,
2158:         "kie_tasks": kie,
2159:         "previz_yen": previz_yen,
2160:         "usd": round(other_usd + tts_usd + retry_reserve, 2),
2161:         "retry_reserve_usd": round(retry_reserve, 2),
2162:     }
2163: 
2164: 
2165: def command_plan(args, segments_range=(SEGMENTS, SEGMENTS)):
2166:     series = validate_series(load_series(args.series), dry_run=args.dry_run,
2167:                              segments_range=segments_range)
2168:     if args.out:
2169:         validate_run_path(args.out, series)
2170:     summary = plan_summary(series, getattr(args, "previz_provider", "janction"))
2171:     if args.forma_preview:
2172:         if not args.out:
2173:             raise SystemExit("--forma-preview requires --out")
2174:         preview = Path(args.out) / "forma-preview"
2175:         preview.mkdir(parents=True, exist_ok=True)
2176:         spec_path = preview / "scene_spec.json"
2177:         # shortcut: shot 1 only; forma_preview.py --spec covers the other shots
2178:         _write_json(spec_path, derive_scene_spec(series, series["segments"][0]))
2179:         try:
2180:             summary["forma_preview"] = forma_preview.render_preview(spec_path, preview)
2181:         except RuntimeError as error:
2182:             raise SystemExit("forma preview failed: " + str(error))
2183:     estimated = summary["total_usd"]
2184:     if args.dry_run:
2185:         summary["dry_run"] = True
2186:         summary["within_budget"] = estimated <= series["budget_usd"]
2187:     print(json.dumps(summary, indent=2))
2188:     return 0 if estimated <= series["budget_usd"] else 3
2189: 
2190: 
2191: def preflight_report(series, approval=None, run_dir=None, provider=None):
2192:     """Every feasibility gate in one place.
2193: 
2194:     The CLI raises on this report (_preflight); the dashboard only displays it,
2195:     so the two can never disagree about whether a run may start.
2196:     """
2197:     approval = approval or {}
2198:     provider = provider or approval.get("previz_provider", "janction")
2199:     run_dir = Path(run_dir) if run_dir else Path(__file__).resolve().parent
2200:     checks = []
2201: 
2202:     def add(cid, ok, required, actual, message, fix=""):
2203:         checks.append({"id": cid, "ok": bool(ok), "required": required,
2204:                        "actual": actual, "message": message, "fix": fix})
2205: 
2206:     binaries = ["ffmpeg", "ffprobe",
2207:                 "janction-render" if provider == "janction" else "npx"]
2208:     for binary in binaries:
2209:         found = shutil.which(binary)
2210:         add("binary:" + binary, bool(found), "on PATH",
2211:             "found" if found else "missing",
2212:             binary + " is not installed", "install " + binary)
2213:     names = ["KIE_API_KEY", "ELEVENLABS_API_KEY"]
2214:     if provider == "janction":
2215:         names.append("JANCTION_RENDER_API_KEY")
2216:     for name in names:
2217:         present = bool(os.environ.get(name))
2218:         add("env:" + name, present, "set", "set" if present else "missing",
2219:             name + " is not set", "export " + name)
2220:     run_dir.mkdir(parents=True, exist_ok=True)
2221:     free = shutil.disk_usage(run_dir).free
2222:     add("disk", free >= MIN_FREE_BYTES, f">= {MIN_FREE_BYTES} bytes", free,
2223:         f"not enough free disk: {free} bytes", "free disk space")
2224:     if series and series.get("music"):
2225:         source = Path(series["music"]).expanduser()
2226:         captured = next(run_dir.glob("music.*"), None)
2227:         target = captured or source
2228:         if target.exists():
2229:             problem = music_problem(target)
2230:         else:
2231:             problem = f"music file not found: {target}"
2232:         add("music", problem is None, "one audio stream with duration",
2233:             problem or "ok", problem or "", "fix or remove the music path")
2234:     pending = pending_work(series, run_dir, provider) if series else None
2235:     if pending and approval.get("approved_budget_usd") is not None:
2236:         state = ledger_state(_read_json(run_dir / "ledger.json", {"entries": []}))
2237:         available = (approval["approved_budget_usd"]
2238:                      - state["spent_usd"] - state["reserved_usd"])
2239:         add("budget", pending["usd"] <= available + 1e-9,
2240:             f"<= ${available:.2f}", f"${pending['usd']}",
2241:             f"remaining work ${pending['usd']} exceeds available authorization "
2242:             f"${available:.2f} (approved ${approval['approved_budget_usd']})",
2243:             "raise the approved budget or trim the series")
2244:     if pending and pending["kie_tasks"] and os.environ.get("KIE_API_KEY"):
2245:         need = pending["kie_tasks"] * KIE_TASK_CREDITS * (1 + RETRY_RESERVE_FRACTION)
2246:         try:
2247:             credits = kie_credits(os.environ["KIE_API_KEY"])
2248:             add("kie", credits >= need, f">= {need:.0f} credits", credits,
2249:                 f"KIE balance too low: {credits} credits", "top up KIE")
2250:         except Exception as error:  # noqa: BLE001 - shown to the operator
2251:             add("kie", False, f">= {need:.0f} credits", "unreadable",
2252:                 "KIE balance unavailable: " + _redact_credentials(str(error)),
2253:                 "check KIE_API_KEY")
2254:     if pending and pending["voice_characters"] and os.environ.get("ELEVENLABS_API_KEY"):
2255:         need = pending["voice_characters"]
2256:         try:
2257:             remaining, tier = elevenlabs_account(os.environ["ELEVENLABS_API_KEY"])
2258:             add("elevenlabs:quota", remaining >= need, f">= {need} characters",
2259:                 remaining, f"ElevenLabs quota too low: {remaining} characters left",
2260:                 "top up ElevenLabs")
2261:             add("elevenlabs:tier", tier != "free",
2262:                 "a paid plan", tier or "unknown",
2263:                 "ElevenLabs API requires a paid plan (tier: free); "
2264:                 "upgrade before generating narration", "upgrade ElevenLabs")
2265:         except Exception as error:  # noqa: BLE001
2266:             add("elevenlabs:quota", False, f">= {need} characters", "unreadable",
2267:                 "ElevenLabs account unavailable: " + _redact_credentials(str(error)),
2268:                 "check ELEVENLABS_API_KEY")
2269:     if pending and pending["previz_jobs"] and provider == "janction":
2270:         need = pending["previz_yen"] * (1 + RETRY_RESERVE_FRACTION)
2271:         try:
2272:             balance = janction_balance_yen()
2273:             if balance is None:
2274:                 add("janction", False, f">= {need:.0f} JPY", "unreadable",
2275:                     "JANCTION balance could not be read; refusing to spend",
2276:                     "check janction-render login")
2277:             else:
2278:                 add("janction", balance >= need, f">= {need:.0f} JPY", balance,
2279:                     f"JANCTION balance too low: {balance} JPY", "top up JANCTION")
2280:         except Exception as error:  # noqa: BLE001
2281:             add("janction", False, f">= {need:.0f} JPY", "unreadable",
2282:                 "JANCTION balance unavailable: " + _redact_credentials(str(error)),
2283:                 "check janction-render login")
2284:     failed = [check["id"] for check in checks if not check["ok"]]
2285:     return {"ok": not failed, "checks": checks, "failed": failed,
2286:             "provider": provider,
2287:             "checked_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
2288: 

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 1210ms:
33: def compose_prompt(spec):
34:     parts = [spec["prompt"].strip()]
35: 
36:     def clause(label, value):
37:         value = (value or "").strip()
38:         if not value:
39:             return ""
40:         if value[-1] not in ".!?":
41:             value += "."
42:         return f"{label}: {value}"
43: 
44:     for label, field in (
45:         ("Action", "action"),
46:         ("Camera", "camera_detail"),
47:         ("Dialogue", "dialogue"),
48:         ("Sound", "sound"),
49:     ):
50:         text = clause(label, spec.get(field))
51:         if text:
52:             parts.append(text)
53:     negative = clause("Avoid", spec.get("negative_prompt"))
54:     if negative:
55:         parts.append(negative)
56:     return " ".join(parts)
57: 
58: 
59: def kie_payload(spec, video_url):
60:     validate(spec)
61:     kie = spec.get("kie") or {}
62:     duration = spec["duration_seconds"]
63:     if not 4 <= duration <= 30:
64:         raise ValueError("KIE duration must be between 4 and 30 seconds")
65:     references = spec.get("references") or []
66:     images = [
67:         ref["url"]
68:         for ref in references
69:         if ref.get("kind", "image") == "image" and ref.get("url")
70:     ]
71:     audios = [
72:         ref["url"]
73:         for ref in references
74:         if ref.get("kind") == "audio" and ref.get("url")
75:     ]
76:     payload = {
77:         "model": kie.get("model", "bytedance/seedance-2-5"),
78:         "input": {
79:             "prompt": compose_prompt(spec) + STYLE_SUFFIX,
80:             "reference_video_urls": [video_url],
81:             "duration": duration,
82:             "resolution": kie.get("resolution", "720p"),
83:             "aspect_ratio": kie.get("aspect_ratio", "9:16"),
84:             "generate_audio": bool(kie.get("generate_audio", True)),
85:         },
86:     }
87:     if images:
88:         payload["input"]["reference_image_urls"] = images
89:     if audios:
90:         payload["input"]["reference_audio_urls"] = audios
91:     return payload
150: def upload_to_kie(path, key, remote_name=None):
151:     requests = _request()
152:     name = remote_name or Path(path).name
153:     with open(path, "rb") as handle:
154:         response = requests.post(
155:             KIE_FILES,
156:             headers={"Authorization": "Bearer " + key},
157:             data={"uploadPath": "videos/user-uploads", "fileName": name},
158:             files={"file": (name, handle, "video/mp4")},
159:             timeout=600,
160:         )
161:     response.raise_for_status()
162:     body = response.json()
163:     if not body.get("success") or body.get("code") != 200:
164:         raise RuntimeError("KIE upload failed: " + json.dumps(body)[:500])
165:     return body["data"]["downloadUrl"]
166: 
167: 
168: def create_task(payload, key):
169:     requests = _request()
170:     response = requests.post(
171:         KIE_API + "/jobs/createTask",
172:         headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
173:         json=payload,
174:         timeout=120,
175:     )
176:     response.raise_for_status()
177:     body = response.json()
178:     if body.get("code") != 200:
179:         raise RuntimeError("KIE createTask failed: " + json.dumps(body)[:500])
180:     return body["data"]["taskId"]
181: 
182: 
183: def poll_task(task_id, key, timeout=900, interval=5):
184:     requests = _request()
185:     deadline = time.time() + timeout
186:     while time.time() < deadline:
187:         response = requests.get(
188:             KIE_API + "/jobs/recordInfo",
189:             headers={"Authorization": "Bearer " + key},
190:             params={"taskId": task_id},
191:             timeout=60,
192:         )
193:         response.raise_for_status()
194:         body = response.json()
195:         if body.get("code") != 200:
196:             raise RuntimeError("KIE recordInfo failed: " + json.dumps(body)[:500])
197:         data = body["data"]
198:         state = data.get("state")
199:         if state == "success":
200:             result = data.get("response") or {}
201:             if not result.get("resultUrls") and data.get("resultJson"):
202:                 result = json.loads(data["resultJson"])
203:             urls = result.get("resultUrls") or []
204:             if not urls:
205:                 raise RuntimeError("KIE task succeeded without resultUrls")
206:             return urls[0], data
207:         if state == "fail":
208:             raise RuntimeError("KIE task failed: " + str(data.get("failMsg") or data.get("failCode")))
209:         time.sleep(interval)
210:     raise TimeoutError("KIE task " + task_id + " did not finish in " + str(timeout) + "s")
211: 
212: 
213: def download(url, destination):
214:     requests = _request()
215:     with requests.get(url, stream=True, timeout=600) as response:
216:         response.raise_for_status()
217:         with open(destination, "wb") as handle:
218:             for chunk in response.iter_content(chunk_size=1 << 20):
219:                 handle.write(chunk)
220:     return destination
221: 
222: 
251:     if args.previz:
252:         previz = Path(args.previz)
253:         if not previz.exists():
254:             raise SystemExit("previz not found: " + str(previz))
255:     else:
256:         command = render_command(scene_path, spec, prep_dir, args.max_yen, test=args.test)
257:         print("blender:", " ".join(command))
258:         if args.dry_run:
259:             if args.test:
260:                 print("test gate: dry run; no KIE call")
261:                 return 0
262:             previz = prep_dir / "output.mp4"
263:         else:
264:             if not shutil.which("janction-render"):
265:                 raise SystemExit("janction-render not installed: pip install -r requirements.txt")
266:             if not os.environ.get("JANCTION_RENDER_API_KEY"):
267:                 raise SystemExit("JANCTION_RENDER_API_KEY is not set")
268:             if args.test:
269:                 result = subprocess.run(command, input=b"", capture_output=True, text=True)
270:                 output = (result.stdout or "") + (result.stderr or "")
271:                 print(output, end="")
272:                 if result.returncode not in (0, 2):
273:                     raise SystemExit(f"JANCTION test failed with exit code {result.returncode}")
274:                 match = re.search(r"test job (j_[A-Za-z0-9]+)", output)
275:                 if match:
276:                     subprocess.run(
277:                         [janction_bin(), "download", match.group(1), "--out", str(prep_dir)],
278:                         check=False,
279:                     )
280:                 print("test gate complete; inspect previz before the full render and KIE call")
281:                 return 0
282:             subprocess.run(command, check=True)
283:             previz = find_previz(prep_dir)
284:     print("previz:", previz)
285: 
286:     if args.skip_kie:
287:         return 0
288: 
289:     kie_key = os.environ.get("KIE_API_KEY")
290:     if args.dry_run:
291:         payload = kie_payload(spec, "https://example.invalid/previz.mp4")
292:         print("kie upload:", KIE_FILES)
293:         print("kie task:", json.dumps(payload, indent=2))
294:         return 0
295:     if not kie_key:
296:         raise SystemExit("KIE_API_KEY is not set")
297: 
298:     video_url = upload_to_kie(previz, kie_key)
299:     print("kie reference:", video_url)
300:     payload = kie_payload(spec, video_url)
301:     task_id = create_task(payload, kie_key)
302:     print("kie task:", task_id)
303:     result_url, record = poll_task(task_id, kie_key, timeout=args.timeout)
304:     final = download(result_url, out_dir / "final.mp4")
305:     print("final:", final)
306: 
307:     run = {
308:         "spec": args.spec,
309:         "shot": manifest,
310:         "previz": str(previz),
311:         "reference_video_url": video_url,
312:         "task_id": task_id,
313:         "credits_consumed": record.get("creditsConsumed"),
314:         "cost_time_seconds": record.get("costTime"),
315:         "final": str(final),
316:         "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
317:     }
318:     (out_dir / "run.json").write_text(json.dumps(run, indent=2), encoding="utf8")
319:     return 0
320: 
321: 
322: if __name__ == "__main__":

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 2150ms:
168:         .and_then(|value| value.to_str().ok())
169:         .map(str::to_string);
170:     if !host
171:         .as_deref()
172:         .map(|value| trusted_host(value, state.port))
173:         .unwrap_or(false)
174:     {
175:         return (StatusCode::FORBIDDEN, "untrusted Host header").into_response();
176:     }
177:     // A cross-site page can trigger GET side effects (preflight calls providers),
178:     // so refuse any browser-flagged cross-site request, whatever the method.
179:     if let Some(site) = request
180:         .headers()
181:         .get("sec-fetch-site")
182:         .and_then(|value| value.to_str().ok())
183:     {
184:         if site != "same-origin" && site != "none" {
185:             return (StatusCode::FORBIDDEN, "cross-site request refused").into_response();
895:     };
896:     let start = if offset <= sanitized.len() && sanitized.is_char_boundary(offset) {
897:         offset
898:     } else {
899:         0
900:     };
901:     Ok(Json(json!({
902:         "status": status,
903:         "exit_code": exit_code,
904:         "log": &sanitized[start..],
905:         "next": sanitized.len(),
906:     })))
907: }
908: 
909: async fn api_job_cancel(
910:     State(state): State<Arc<AppState>>,
911:     headers: HeaderMap,
912:     Json(body): Json<Value>,
913: ) -> ApiResult {
914:     require_cockpit(&headers)?;
915:     let id = body
916:         .get("id")
917:         .and_then(|value| value.as_str())
918:         .ok_or_else(|| bad("id is required"))?;
919:     if !safe_slug(id) {
920:         return Err(bad("invalid job id"));
921:     }
922:     let pid = {
923:         let mut jobs = state.jobs.lock().unwrap();
924:         let job = jobs
925:             .get_mut(id)
926:             .ok_or_else(|| (StatusCode::NOT_FOUND, "no such job".to_string()))?;
927:         if job.status != "running" {
928:             return Err(bad(format!("job is already {}", job.status)));
929:         }
930:         job.status = "cancelled".to_string();
931:         job.log.push_str("[cancelled by operator]\n");
932:         job.pid
933:     };
934:     if let Some(pid) = pid {
935:         kill_process_tree(pid);
936:     }
937:     Ok(Json(json!({"ok": true, "id": id, "status": "cancelled"})))
938: }
1040:         .and_then(|value| value.as_str())
1041:         .ok_or_else(|| bad("id is required"))?;
1042:     if !safe_slug(id) {
1043:         return Err(bad("invalid series id"));
1044:     }
1045:     let mode = body
1046:         .get("mode")
1047:         .and_then(|value| value.as_str())
1048:         .ok_or_else(|| bad("mode is required"))?;
1049:     let series_path = format!("series/{id}/series.json");
1050:     let series = read_json(&pipeline_dir(&state.root).join(&series_path))
1051:         .ok_or_else(|| (StatusCode::NOT_FOUND, "series.json missing".to_string()))?;
1052:     let series_run = series
1053:         .get("run_id")
1054:         .and_then(|value| value.as_str())
1055:         .unwrap_or("run");
1056:     let requested_run = body.get("run").and_then(|value| value.as_str());
1057:     if let Some(run) = requested_run {
1058:         if !safe_slug(run) {
1059:             return Err(bad("invalid run id"));
1060:         }
1061:     }
1062:     let run_id = if mode == "render" {
1063:         series_run
1064:     } else {
1065:         requested_run.unwrap_or(series_run)
1066:     };
1067:     let out = format!("runs/{id}/{run_id}");
1068:     safe_run_path(&pipeline_dir(&state.root), &out, id).map_err(bad)?;
1069:     let provider = match body.get("provider").and_then(|value| value.as_str()) {
1070:         None | Some("janction") => "janction",
1071:         Some("sculta") => "sculta",
1072:         Some(_) => return Err(bad("provider must be janction or sculta")),
1073:     };
1074:     let mut args = vec!["short_pipeline.py".to_string()];
1075:     let mut effective_budget: Option<f64> = None;
1076:     match mode {
1077:         "render" => {
1078:             let typed = body
1079:                 .get("budget")
1080:                 .and_then(|value| value.as_f64())
1081:                 .unwrap_or(0.0);
1082:             if !typed.is_finite() || typed <= 0.0 {
1083:                 return Err(bad("budget must be a positive number"));
1084:             }
1085:             // The CLI approves min(series budget, typed); show the same number.
1086:             let series_budget = series
1087:                 .get("budget_usd")
1088:                 .and_then(|value| value.as_f64())
1089:                 .unwrap_or(typed);
1090:             let effective = typed.min(series_budget);
1091:             effective_budget = Some(effective);
1092:             args.extend([
1093:                 "render".to_string(),
1094:                 "--series".to_string(),
1095:                 series_path,
1096:                 "--out".to_string(),
1097:                 out.clone(),
1098:                 "--approve-budget".to_string(),
1099:                 format!("{effective}"),
1100:                 "--previz-provider".to_string(),
1101:                 provider.to_string(),
1102:             ]);
1103:         }
1104:         "resume" => args.extend(["resume".to_string(), "--run".to_string(), out.clone()]),
1105:         "check" => args.extend(["check".to_string(), "--run".to_string(), out.clone()]),
1106:         _ => return Err(bad("mode must be render, resume, or check")),
1107:     }
1108:     let job = start_job(&state, mode, args.clone());
1109:     Ok(Json(json!({
1110:         "job": job, "mode": mode, "out": out, "command": args,
1111:         "effective_budget": effective_budget,
1112:     })))
1113: }
1114: 
1115: fn now_nanos() -> u128 {
1116:     SystemTime::now()
1117:         .duration_since(UNIX_EPOCH)
1118:         .map(|value| value.as_nanos())
1119:         .unwrap_or(0)
1120: }
1121: 
1122: /// Render jobs may legitimately run for hours; past this they are killed.
1123: fn job_timeout() -> Duration {
1124:     std::env::var("COCKPIT_JOB_TIMEOUT_SECS")
1125:         .ok()
1126:         .and_then(|value| value.parse::<u64>().ok())
1127:         .map(Duration::from_secs)
1128:         .unwrap_or(Duration::from_secs(4 * 60 * 60))
1129: }
1130: 
1131: fn job_log_path(root: &Path, id: &str) -> PathBuf {
1132:     root.join("dashboard")
1133:         .join(".jobs")
1134:         .join(format!("{id}.log"))
1135: }
1136: 
1137: fn start_job(state: &Arc<AppState>, label: &str, args: Vec<String>) -> String {
1138:     let id = format!("{:x}-{:x}", now_nanos(), std::process::id());
1139:     let log_path = job_log_path(&state.root, &id);
1140:     let _ = fs::create_dir_all(log_path.parent().unwrap());
1141:     let _ = fs::write(&log_path, format!("[{label}] {}\n", args.join(" ")));
1142:     state.jobs.lock().unwrap().insert(
1143:         id.clone(),
1144:         Job {
1145:             status: "running".to_string(),
1146:             exit_code: None,
1147:             log: format!("[{label}] {}\n", args.join(" ")),
1148:             pid: None,
1149:         },
1150:     );
1151:     let jobs = state.jobs.clone();
1152:     let root = state.root.clone();
1153:     let secrets = state.secrets.clone();
1154:     let job_id = id.clone();
1155:     std::thread::spawn(move || {

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 2450ms:
1873: def stage_assemble(run_dir, series, approval):
1874:     run_dir = Path(run_dir)
1875:     count = len(series["segments"])
1876:     errors = binding_errors(run_dir, series)
1877:     if errors:
1878:         raise SystemExit("cannot assemble: " + "; ".join(errors))
1879:     cards = run_dir / "cards"
1880:     cards.mkdir(parents=True, exist_ok=True)
1881:     first = series["segments"][0]["palette"]
1882:     title = make_card(cards / "title.mp4", first["ground"],
1883:                       text=series["title"], accent=first.get("accent"))
1884:     outro = make_card(cards / "outro.mp4", series["segments"][-1]["palette"]["ground"])
1885: 
1886:     clips = [_clip_path(run_dir, i) for i in range(1, count + 1)]
1887:     missing = [str(p) for p in clips if not p.exists()]
1888:     if missing:
1889:         raise SystemExit("missing clips: " + ", ".join(missing))
1890:     manifest = {"segments": [
1891:         {"ordinal": i, "shot_id": series["segments"][i - 1]["shot_id"],
1892:          "clip": str(clip), "clip_sha256": _sha256_file(clip),
1893:          "voice": str(_voice_path(run_dir, i)),
1894:          "voice_sha256": _sha256_file(_voice_path(run_dir, i))}
1895:         for i, clip in enumerate(clips, start=1)
1896:     ]}
1897:     _write_json(run_dir / "assembly.json", manifest)
1898:     silent = concat_files([title] + clips + [outro], run_dir / "video.mp4",
1899:                           reencode_video=True, frames=total_frames(count))
1900: 
1901:     voice_dir = run_dir / "voice"
1902:     bad_voice = [i for i in range(1, count + 1)
1903:                  if not voice_binding_ok(run_dir, series, i)]
1904:     if bad_voice:
1905:         raise SystemExit("voice artifacts missing or unbound: " + ", ".join(map(str, bad_voice)))
1906:     lead = make_silence(voice_dir / "lead.wav", LEAD_SECONDS)
1907:     tail = make_silence(voice_dir / "tail.wav", TAIL_SECONDS)
1908:     padded = [
1909:         normalize_voice(_voice_path(run_dir, i), voice_dir / f"pad_{i:02d}.wav")
1910:         for i in range(1, count + 1)
1911:     ]
1912:     audio = concat_files([lead] + padded + [tail], run_dir / "voice.wav")
1913: 
1914:     music = captured_music(run_dir, series, approval)
1915:     final = mux(silent, audio, run_dir / "final.mp4", music=music)
1916:     probe = ffprobe(final)
1917:     if probe["frames"] != total_frames(count):
1918:         raise SystemExit(
1919:             f"final has {probe['frames']} frames, expected {total_frames(count)}")
1920:     return final
1921: 
1922: 
1923: # ---------------------------------------------------------------- check
1924: 
1925: 
1926: def assembly_errors(run_dir, series):
1927:     manifest = _read_json(Path(run_dir) / "assembly.json") or {}
1928:     entries = manifest.get("segments") or []
1929:     errors = []
1930:     count = len(series["segments"])
1931:     if len(entries) != count:
1932:         return [f"assembly manifest has {len(entries)} segments"]
1933:     for i, entry in enumerate(entries, start=1):
1934:         segment = series["segments"][i - 1]
1935:         if entry.get("ordinal") != i or entry.get("shot_id") != segment["shot_id"]:
1936:             errors.append(f"assembly entry {i} is out of order")
1937:         clip = _clip_path(run_dir, i)
1938:         stored_clip = Path(str(entry.get("clip") or ""))
1939:         if not stored_clip.is_absolute():
1940:             stored_clip = Path(run_dir) / stored_clip
1941:         if stored_clip.resolve() != clip.resolve():
1942:             errors.append(f"assembly entry {i} points at another clip")
1943:         elif entry.get("clip_sha256") != _sha256_file(clip):
1944:             errors.append(f"assembly entry {i} clip hash mismatch")
1945:         voice = _voice_path(run_dir, i)
1946:         stored_voice = Path(str(entry.get("voice") or ""))
1947:         if not stored_voice.is_absolute():
1948:             stored_voice = Path(run_dir) / stored_voice
1949:         if stored_voice.resolve() != voice.resolve():
1950:             errors.append(f"assembly entry {i} points at another voice")
1951:         elif entry.get("voice_sha256") != _sha256_file(voice):
1952:             errors.append(f"assembly entry {i} voice hash mismatch")
1953:     return errors
1954: 
2297: def _execute(out, series, approval, args, segments_range=(SEGMENTS, SEGMENTS),
2298:              gate=True):
2299:     out = Path(out)
2300:     try:
2301:         if gate:
2302:             _preflight(series, approval, out)
2303:         ledger_path = out / "ledger.json"
2304:         stage_previz(out, series, approval, ledger_path, args.max_yen)
2305:         stage_voice(out, series, approval, ledger_path, os.environ["ELEVENLABS_API_KEY"])
2306:         stage_clips(out, series, approval, ledger_path, os.environ["KIE_API_KEY"])
2307:         stage_assemble(out, series, approval)
2308:         write_report(out, series, approval, status="checking")
2309:         errors = check_run(out, allow_candidate=True, segments_range=segments_range)
2310:         if errors:
2311:             raise SystemExit("check failed: " + "; ".join(errors))
2312:         record = write_report(out, series, approval)
2313:         errors = check_run(out, segments_range=segments_range)
2314:         if errors:
2315:             raise SystemExit("check failed: " + "; ".join(errors))
2316:     except BaseException as error:
2317:         message = _redact_credentials(str(error))
2318:         try:
2319:             write_report(out, series, approval, status="failed", error=message)
2320:         except Exception:
2321:             pass
2322:         if isinstance(error, KeyboardInterrupt):
2323:             raise
2324:         if isinstance(error, SystemExit):
2325:             raise SystemExit(message) from None
2326:         raise SystemExit(message) from None
2327:     print("final:", record["final"])
2328: 
2329: 
2330: def command_render(args, segments_range=(SEGMENTS, SEGMENTS)):
2331:     series_path = Path(args.series)
2332:     series = validate_series(load_series(series_path), segments_range=segments_range)
2333:     out = validate_run_path(args.out, series)
2334:     approved = min(_finite_number(series["budget_usd"], "budget_usd"),
2335:                    _finite_number(args.approve_budget, "approve budget", minimum=0.01))
2336:     provider = getattr(args, "previz_provider", "janction")
2337:     if provider not in ("janction", "sculta"):
2338:         raise SystemExit("--previz-provider must be janction or sculta")
2339:     review = review_binding(series_path)
2340:     if review:
2341:         if review["verdict"] != "APPROVED":
2342:             raise SystemExit(
2343:                 f"content review verdict is {review['verdict'] or 'missing'}, "
2344:                 "not APPROVED; refusing to render")
2345:         for field, path in (("script_sha256", series_path.parent / "script.md"),
2346:                             ("series_sha256", series_path)):
2347:             if path.exists() and _sha256_lf(path) != review[field]:
2348:                 raise SystemExit(
2349:                     f"{path.name} changed since the APPROVED review "
2350:                     f"({_sha256_lf(path)[:8]} != {str(review[field])[:8]}); "
2351:                     "re-review before rendering")
2352:     out.mkdir(parents=True, exist_ok=True)
2353:     with run_lock(out):
2354:         # Gate first: a blocked render must not leave an "approved" run behind.
2355:         _preflight(series, {"approved_budget_usd": approved,
2356:                             "previz_provider": provider}, out)
2357:         approval = init_run(out, series, approved, provider, review)
2358:         _execute(out, series, approval, args, segments_range=segments_range,
2359:                  gate=False)
2360:     return 0
2361: 
2362: 
2363: def command_resume(args, segments_range=(SEGMENTS, SEGMENTS)):
2364:     out = Path(args.run)
2365:     series, approval = load_run(out, segments_range=segments_range)
2366:     out = validate_run_path(out, series)
2367:     with run_lock(out):
2368:         _execute(out, series, approval, args, segments_range=segments_range)
2369:     return 0
2370: 
2371: 
2372: def command_check(args, segments_range=(SEGMENTS, SEGMENTS)):
2373:     errors = check_run(args.run, segments_range=segments_range)
2374:     if errors:
2375:         for error in errors:
2376:             print("FAIL:", error)
2377:         return 1
2378:     series, _approval = load_run(args.run, segments_range=segments_range)
2379:     count = len(series["segments"])
2380:     print(f"OK: {count} clips, {total_frames(count)} frames, voice present, "
2381:           "no black runs, mapping ordered")
2382:     return 0
2383: 
2384: 
2385: def command_previz(args, segments_range=(SEGMENTS, SEGMENTS)):
2386:     """Refresh local previz only. Refuses any run not pinned to sculta."""
2387:     out = Path(args.run)
2388:     series, approval = load_run(out, segments_range=segments_range)
2389:     provider = approval.get("previz_provider", "janction")
2390:     if provider != "sculta":
2391:         raise SystemExit(
2392:             f"previz is local-only; this run is pinned to {provider}: {out}")
2393:     out = validate_run_path(out, series)
2394:     with run_lock(out):
2395:         stage_previz(out, series, approval, out / "ledger.json", 0)
2396:     record = _read_json(out / "long-run.json", {}) or {}
2397:     shots = (record.get("providers") or {}).get("previz") or {}
2398:     print(json.dumps({
2399:         "run": str(out),
2400:         "provider": "sculta",
2401:         "revision": sculta_previz.REVISION,
2402:         "shots": {k: {"shot_id": v.get("shot_id"), "sha256": v.get("sha256"),
2403:                       "revision": v.get("revision")}
2404:                   for k, v in sorted(shots.items())},
2405:     }, indent=2))
2406:     return 0
2407: 
2408: 
2409: def command_reconcile(args, segments_range=(SEGMENTS, SEGMENTS)):
2410:     """Record the real outcome of an intent/unknown entry; never guesses."""
2411:     out = Path(args.run)
2412:     ledger_path = out / "ledger.json"
2413:     if not ledger_path.exists():
2414:         raise SystemExit("no ledger.json in " + str(out))
2415:     if args.outcome not in ("committed", "failed"):
2416:         raise SystemExit("--outcome must be committed or failed")
2417:     usd = _finite_number(args.usd, "usd", minimum=0.0)
2418:     with run_lock(out):
2419:         ledger = _read_json(ledger_path)
2420:         entry = find_entry(ledger, args.key)
2421:         if entry is None:
2422:             raise SystemExit("no ledger entry for " + args.key)
2423:         if entry["state"] not in ("intent", "unknown"):
2424:             raise SystemExit(f"entry {args.key} is already {entry['state']}")
2425:         if args.outcome == "committed":
2426:             commit(ledger, args.key, usd, cost_status="provider")
2427:         else:
2428:             release(ledger, args.key, note=args.evidence or "reconciled manually",
2429:                     charged_usd=usd, allow_unknown=True)
2430:         find_entry(ledger, args.key)["reconciled"] = {
2431:             "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
2432:             "outcome": args.outcome,
2433:             "evidence": args.evidence or "",
2434:         }
2435:         _write_json(ledger_path, ledger)
2436:     state = ledger_state(ledger)
2437:     print(json.dumps({"key": args.key, "state": args.outcome,
2438:                       "spent_usd": state["spent_usd"],
2439:                       "reserved_usd": state["reserved_usd"],
2440:                       "unknown": state["unknown"]}, indent=2))
2441:     return 0

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 7096ms:
dashboard\src\main.rs:775:                "source": "https://render.janction.jp/benchmarks",
docs\AUDIT-2026-12-10.md:111:| F-23 | P1 | Duration validation is model-blind: the code accepts 4–30 s for every KIE model, but `seedance-2-mini` supports **4–15 s** only (4–30 s belongs to `seedance-2-5`). Latent today because every segment is 15 s; it becomes live the moment variable duration lands. | `pipeline.py:63-64`; `pipeline.py:77`; `docs/RESEARCH-REGISTER-2026-12-10.md` R-06 | confirmed (source); upstream limit from provider docs |
docs\AUDIT-REPORT.md:17:| 8-minute dry-run parity | sha256 `0666430b…a741` matches. The baseline hashes CRLF stdout; an LF platform gives `c9afed25…` |
docs\claude-code\INDEX.md:72:- [Set up Code Review](pages/code-review-setup.md) - `49d44815113a`
docs\claude-code\INDEX.md:195:- [Voice dictation](pages/voice-dictation.md) - `87a15cabf430`
docs\claude-code\INDEX.md:229:- [Auto mode classifier request charges](pages/auto-mode-classifier-billing.md) - `6dddedb1e430`
docs\claude-code\INDEX.md:337:- [Common workflows](pages/common-workflows.md) - `9d4463036241`
docs\ELEVENLABS-VIDEO-COST-2026-11-28.md:53:| Seedance 2.5 | 4-30 s | 480p, 720p |
docs\ELEVENLABS-VIDEO-COST-2026-11-28.md:54:| Seedance 2.0 | 4-15 s | 480p, 720p, 1080p |
docs\ELEVENLABS-VIDEO-COST-2026-11-28.md:195:- Stratara measured Seedance 2.5 cost (2026-11): <https://stratara.ai/agent-notes/what-a-seedance-2-5-take-cost-in-elevenlabs-image-video-oct-nov-2026-720p-moved-in-an-evening-480p-held-at-0-21-a-second/>
docs\JEV-VIDEO-MODEL-SCORE-2026-12-04.md:79:  https://kie.ai/blog/seedance-2-5-pricing
docs\MIGRATION-PLAN-2026-12-10.md:47:| P1-3 | Variable shot duration through validate → frame math → assembly | F-05, F-20 | P1-1, P1-2 | per-shot `duration_seconds` (clamp 4–30); totals derived; KIE billing per task unchanged | 6×15 s fixture plans byte-identically; a 6/9/12 s fixture plans with correct totals | frame-math tests, plan parity tests | cost estimate must use per-shot billed seconds | keep v1 path default | Claude | Codex |
docs\RESEARCH-REGISTER-2026-12-10.md:16:| R-04 | HappyWan leads Seedance 2.5 on Higgsfield Video Arena (~1194 vs 1152 Elo); Seedance 2.5 still leads acting, V2V, 4K | **Partially verified** | higgsfield.ai arena (2026-12); kie.ai/blog/happywan-vs-seedance-2-5 | direction holds; the exact 1152 ±16 figure is not reproducible on current pages (current snapshots ~1193–1196 vs ~1133–1143). **Elo is volatile; do not price on it** |
docs\RESEARCH-REGISTER-2026-12-10.md:18:| R-06 | KIE exposes `bytedance/seedance-2-mini` and `seedance-2-5` via `/jobs/createTask` with `reference_video_urls` / `reference_image_urls` and `@image1`/`@video1` addressing | **Verified with a contract caveat** | docs.kie.ai/cn/market/bytedance/seedance-2-mini.md; docs.kie.ai/market/bytedance/seedance-2-fast.md | **`seedance-2-mini` accepts 4–15 s (≤3 reference videos, ≤15 s total), not 4–30 s. The 4–30 s range belongs to `seedance-2-5`.** The repo validates 4–30 for every model (`pipeline.py:63-64`) → a 16–30 s mini request would pass local validation and fail upstream |
docs\SCALE-10X60S-2026-11-28.md:88:- KIE Seedance 2.5 price: <https://kie.ai/seedance-2-5>
pipelines/blender_kie\pipeline.py:77:        "model": kie.get("model", "bytedance/seedance-2-5"),
pipelines/blender_kie\series\business-collapse-short-001\REVIEW.md:436:  byte-identical (`0666430b...a741`).
pipelines/blender_kie\tests\test_pipeline.py:97:        self.assertEqual(payload["model"], "bytedance/seedance-2-5")
pipelines/blender_kie\series\business-collapse-001\REVIEW.md:116:- New script SHA256: `bfec734297598ce17161c12be2f2f614309354c93f4e40ae5c9263fde1aee235`.
pipelines/blender_kie\series\business-collapse-001\REVIEW.md:123:- Script SHA256: `bfec734297598ce17161c12be2f2f614309354c93f4e40ae5c9263fde1aee235`.
pipelines/blender_kie\series\business-collapse-001\REVIEW.md:146:- Script SHA256: `bfec734297598ce17161c12be2f2f614309354c93f4e40ae5c9263fde1aee235`.
docs\VIDEO_INTELLIGENCE_PACKAGE.md:72:- **`E-07`** | Kie.ai Benchmark Analysis (Dec 7, 2026) | `https://kie.ai/blog/happywan-vs-seedance-2-5` | Medium-High | Independent breakdown: HappyWan 1194 ±15 Elo vs. Seedance 2.5 1152 ±16 Elo (58% head-to-head), Seedance 2.5 wins acting (63% vs 59%) and V2V; API rates $0.05/s (480p), $0.10/s (720p), $0.20/s (1080p).
docs\VIDEO_INTELLIGENCE_PACKAGE.md:157:- **Independent Verification:** 14/15 (Verified HyperFrames, HappyWan, Nano Banana 3, Opus 5.5, Three.js, Blender MCP)
docs\MAGI2-VS-SEEDANCE-2026-11-28.md:16:- Output: 1080p only, 4-30 seconds, audio included.
docs\MAGI2-VS-SEEDANCE-2026-11-28.md:47:- `duration` maps directly to 4-30 seconds.
docs\MAGI2-VS-SEEDANCE-2026-11-28.md:95:- KIE Seedance 2.5 price card: <https://kie.ai/seedance-2-5>
docs\JANCTION-KIE-COST-2026-11-28.md:202:- Model: `bytedance/seedance-2-5`, 720p, 8 s output + 8 s reference.
docs\JANCTION-KIE-COST-2026-11-28.md:278:- KIE Seedance 2.5 model page and price card: <https://kie.ai/seedance-2-5>
pipelines/blender_kie\README.md:136:| `kie.model` | Defaults to `bytedance/seedance-2-5` |
docs\SHORT-PIPELINE-DASHBOARD-BRIEF.md:16:- [x] Python tests green (125); 8-min dry-run byte-identical (sha256 `0666430b...a741`); 6-shot dry run $3.13 plain, $2.41 with sculta previz
docs\claude-code\pages\changelog.md:482:* \[VSCode] Fixed advisor calls showing as "Unsupported content type" (anthropics/claude-code#73499, anthropics/claude-code#64158, anthropics/claude-code#90471, anthropics/claude-code#73637)
docs\claude-code\pages\claude-apps-gateway-config.md:1680:After five consecutive failed deliveries to a destination, the gateway pauses forwarding to it in 30-second stretches, logging each pause, until a delivery succeeds. Any error response, timeout, or connection error counts as a failed delivery, except `400`, `413`, `415`, `422`, and `431`, which mean the collector refused that export's payload as malformed or too large.
docs\claude-code\pages\desktop.md:1398:* **On an older version, leave Desktop open**: on Windows with Claude Desktop before v3.1623.0, you don't get the running task back after Desktop quits or restarts. The same is true with a third-party provider on macOS or Linux before v2.42304.0. In both cases, leave Desktop open during the task. To find your version, see [Check your version](#check-your-version).
docs\claude-code\pages\desktop.md:1477:> * **Process gone**: the process ended while Desktop was disconnected, as when the remote machine restarts. Desktop can then start a new one from the conversation's saved history and tell Claude to continue the task. If the task stays stopped, send a message. With a third-party provider, update to Claude Desktop v2.42304.0 or later, because earlier versions never continue the task on their own.
docs\claude-code\pages\desktop.md:1484:* **Third-party provider on macOS or Linux, task started in a version before v2.42304.0**: you don't get the task back. Start Desktop again only when you expect the task to be done.
docs\claude-code\pages\how-claude-code-works.md:17:![Diagram of the agentic loop: Your prompt leads to Claude gathering context, taking action, verifying results, and repeating until task complete. You can interrupt at any point.](https://mintcdn.com/claude-code/ikqp3_70mqIahteV/images/agentic-loop.svg?fit=max\&auto=format\&n=ikqp3_70mqIahteV\&q=85\&s=4a30fb7ce2815012a9f27c955e2c6bb0)
docs\claude-code\pages\plugins\mods\gallery.md:245:![The same three buttons, with the second one, n: Next, drawn in inverse video.](https://mintcdn.com/claude-code/EXkwf0kKMewZsyod/images/mods-el-button-plain-focused-light.png?fit=max\&auto=format\&n=EXkwf0kKMewZsyod\&q=85\&s=a6224e58d10752a894615047d9824ad9)
docs\claude-code\pages\plugins\mods\gallery.md:272:![The same field holding the typed letters Rel, followed by the return sign and the word save.](https://mintcdn.com/claude-code/EXkwf0kKMewZsyod/images/mods-el-input-typed-light.png?fit=max\&auto=format\&n=EXkwf0kKMewZsyod\&q=85\&s=4eb6d4443763a21415dad4e426bc747a)
docs\claude-code\pages\plugins\mods\reference.md:194:| A `$.http.fetch` response body | 4 MiB. `text` holds the first 4 MiB and the rest isn't read. When the `Content-Length` header declares more, the call rejects instead, with a reason that ends `is over the 4194304-byte limit`. The call ignores that header on a 204, 205, or 304 response, and when its last request after any redirects uses `HEAD`. The `HEAD` case requires Claude Code v2.1.296 or later, and the others v2.1.299 or later. |
docs\claude-code\pages\scheduled-tasks.md:228:| `30 14 15 3 *` | March 15 at 2:30pm local |
pipelines/blender_kie/tests\test_long_pipeline.py:23:    def test_fixture_is_valid_for_a_dry_run(self):
pipelines/blender_kie/tests\test_long_pipeline.py:251:    def test_budget_refuses_the_second_retry_before_sending(self):
pipelines/blender_kie/tests\test_long_pipeline.py:441:    def test_failed_attempt_is_recorded_as_failed_and_needs_a_retry(self):
pipelines/blender_kie/tests\test_long_pipeline.py:496:    def test_janction_unresolved_outcome_does_not_spend_a_retry(self):
pipelines/blender_kie/tests\test_long_pipeline.py:927:    def test_snapshot_tampering_blocks_a_resume(self):
pipelines/blender_kie/tests\test_short_pipeline.py:79:    def test_short_dry_run_prints_the_derived_timeline(self):
pipelines/blender_kie/tests\test_short_pipeline.py:99:    def test_short_snapshot_resumes_under_the_short_range_only(self):
pipelines/blender_kie/tests\test_short_pipeline.py:110:    def test_budget_refuses_the_second_retry_before_sending(self):
pipelines/blender_kie/tests\test_short_pipeline.py:176:    def test_sculta_approval_is_pinned_for_resume(self):
pipelines/blender_kie/tests\test_short_pipeline.py:212:    def test_resume_after_402_reserves_the_retry_before_it_spends(self):
pipelines/blender_kie/tests\test_short_pipeline.py:386:    def test_preflight_report_flags_the_free_tier(self):
pipelines/blender_kie/tests\test_short_pipeline.py:401:    def test_render_preflight_failure_leaves_no_approval(self):

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'name.*(Execute Command|Webhook|Schedule Trigger)|n8n-nodes-base.executeCommand|ffmpeg' workflows -o | Select-Object -First 35; Get-Content .git/HEAD; Get-Content .git/refs/heads/main -ErrorAction SilentlyContinue; Get-Item -ErrorAction SilentlyContinue 'pipelines/blender_kie/.venv/Scripts/python.exe' | Select-Object FullName" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p = Get-Content pipelines/blender_kie/long_pipeline.py; foreach($i in @(570..595 + 1238..1291 + 1583..1631 + 1830..1848 + 2385..2442)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'text=True|negative_prompt|reference|duration_seconds' pipelines/blender_kie/build_scene.py pipelines/blender_kie/sculta_previz.py pipelines/blender_kie/pipeline.py; rg -n 'totals?|APPROVED|failed|balance|never' pipelines/blender_kie/series/business-collapse-short-001/REVIEW.md | Select-Object -Last 22; rg -n 'manual|stub|no-run|offline|tests' README.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^#|P[012]|SSRF|preflight|secret'"' docs/AUDIT-REPORT.md; rg --files -g '*MISSION*' -g '*CINEMATIC*' -g '*BENCHMARK*' -g '"'!codex-review*'"'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 627ms:
570: def commit(ledger, key, usd=None, cost_status="estimated"):
571:     for entry in reversed(ledger["entries"]):
572:         if entry["key"] == key and entry["state"] in ("intent", "unknown"):
573:             entry["state"] = "committed"
574:             if usd is not None:
575:                 entry["usd"] = round(usd, 4)
576:                 entry["actual_usd"] = round(usd, 4)
577:             entry["cost_status"] = cost_status
578:             entry["committed_at"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
579:             return
580:     raise KeyError("no open intent for " + key)
581: 
582: 
583: def release(ledger, key, note="terminal provider failure", charged_usd=0.0,
584:             allow_unknown=False):
585:     states = ("intent", "unknown") if allow_unknown else ("intent",)
586:     for entry in reversed(ledger["entries"]):
587:         if entry["key"] == key and entry["state"] in states:
588:             entry["state"] = "failed"
589:             entry["usd"] = round(charged_usd, 4)
590:             entry["actual_usd"] = round(charged_usd, 4)
591:             entry["cost_status"] = "provider"
592:             entry["note"] = note
593:             return
594:     raise KeyError("no open intent for " + key)
595: 
1238:             if entry and entry["state"] == "failed":
1239:                 if attempt == 2:
1240:                     raise SystemExit(f"previz {ordinal:02d} exhausted its retry")
1241:                 attempt = 2
1242:                 continue
1243: 
1244:             estimate_value = janction_estimate(scene, max_yen_per_job)
1245:             ceiling_usd = estimate_value["yen"] * JPY_PER_USD
1246:             if entry is None:
1247:                 reserve(ledger, approval["approved_budget_usd"], key, ceiling_usd,
1248:                         "previz", ordinal, attempt,
1249:                         note={"estimate_yen": estimate_value["yen"],
1250:                               "estimate_id": estimate_value["estimate_id"]})
1251:             else:
1252:                 amend_reservation(ledger, approval["approved_budget_usd"], key, ceiling_usd)
1253:                 entry["note"] = {"estimate_yen": estimate_value["yen"],
1254:                                  "estimate_id": estimate_value["estimate_id"]}
1255:             _write_json(ledger_path, ledger)
1256: 
1257:             try:
1258:                 output = janction_render(scene, work, int(estimate_value["yen"]), key,
1259:                                          estimate_value["estimate_id"])
1260:             except JanctionError as error:
1261:                 job = re.search(r"job (j_[A-Za-z0-9]+)", error.output)
1262:                 job_id = job.group(1) if job else None
1263:                 if job_id:
1264:                     set_provider(ledger, key, job_id)
1265:                     _write_json(ledger_path, ledger)
1266:                 job_state = janction_status(job_id) if job_id else None
1267:                 status = (job_state or {}).get("status")
1268:                 if status in JANCTION_TERMINAL_FAILURES:
1269:                     failure = (job_state or {}).get("failure") or {}
1270:                     charged = failure.get("charged_yen")
1271:                     if charged is None:
1272:                         mark_unknown(ledger, key)
1273:                         _write_json(ledger_path, ledger)
1274:                         raise SystemExit(
1275:                             f"previz {ordinal:02d} failed with unknown billing; "
1276:                             "reconcile before retrying"
1277:                         )
1278:                     charged_usd = float(charged) * JPY_PER_USD
1279:                     release(ledger, key, note="JANCTION terminal failure: " + status,
1280:                             charged_usd=charged_usd)
1281:                     _write_json(ledger_path, ledger)
1282:                     if attempt == 2:
1283:                         raise SystemExit(
1284:                             f"previz {ordinal:02d} failed twice; reconcile manually"
1285:                         )
1286:                     attempt = 2
1287:                     continue
1288:                 raise SystemExit(
1289:                     f"previz {ordinal:02d} outcome unresolved "
1290:                     f"(job {job_id or 'unknown'}, status {status or 'unknown'}); "
1291:                     "resume reissues the same idempotency key"
1583: def _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key):
1584:     previz = _previz_path(run_dir, ordinal)
1585:     url = ensure_reference(uploads, approval["run_uuid"], ordinal, previz, kie_key)
1586:     _write_json(Path(run_dir) / "uploads.json", uploads)
1587:     derived = derive_scene_spec(series, segment)
1588:     derived["kie"] = dict(series["kie"])
1589:     return pipeline.kie_payload(derived, url)
1590: 
1591: 
1592: def _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key, ledger,
1593:                      ledger_path, key, fallback_usd):
1594:     result_url, record = pipeline.poll_task(task_id, kie_key)
1595:     raw = Path(run_dir) / "clips" / f"raw_{ordinal:02d}.mp4"
1596:     pipeline.download(result_url, raw)
1597:     clip = _clip_path(run_dir, ordinal)
1598:     normalize_video(raw, clip)
1599:     if not clip_ok(clip):
1600:         raise RuntimeError(f"clip {ordinal:02d} failed frame validation")
1601:     _record_clip(run_dir, series, ordinal, task_id, record.get("creditsConsumed"))
1602:     entry = find_entry(ledger, key)
1603:     if entry and entry["state"] == "intent":
1604:         credits = record.get("creditsConsumed")
1605:         commit(ledger, key, _kie_actual(record, fallback_usd),
1606:                cost_status="provider" if credits is not None else "estimated")
1607:         _write_json(ledger_path, ledger)
1608: 
1609: 
1610: def _terminal(error):
1611:     return isinstance(error, RuntimeError) and str(error).startswith("KIE task failed:")
1612: 
1613: 
1614: def _record_clip(run_dir, series, ordinal, task_id, credits):
1615:     clip = _clip_path(run_dir, ordinal)
1616:     record = _read_json(Path(run_dir) / "long-run.json", {}) or {}
1617:     existing = (record.get("providers") or {}).get("kie", {}).get(f"{ordinal:02d}")
1618:     sha = _sha256_file(clip)
1619:     if existing:
1620:         if existing.get("sha256") != sha:
1621:             raise SystemExit(
1622:                 f"clip {ordinal:02d} bytes differ from the accepted artifact; refusing to "
1623:                 "rewrite its provenance"
1624:             )
1625:         return
1626:     record_provider(run_dir, "kie", ordinal, {
1627:         "task_id": task_id,
1628:         "shot_id": series["segments"][ordinal - 1]["shot_id"],
1629:         "sha256": sha,
1630:         "credits": credits,
1631:     })
1830: def binding_errors(run_dir, series):
1831:     """Each accepted clip must be the recorded artifact for that shot ordinal."""
1832:     record = _read_json(Path(run_dir) / "long-run.json") or {}
1833:     providers = (record.get("providers") or {}).get("kie") or {}
1834:     errors = []
1835:     for ordinal, segment in enumerate(series["segments"], start=1):
1836:         entry = providers.get(f"{ordinal:02d}")
1837:         clip = _clip_path(run_dir, ordinal)
1838:         if not entry:
1839:             errors.append(f"shot {ordinal:02d} has no accepted KIE artifact record")
1840:             continue
1841:         if entry.get("shot_id") != segment["shot_id"]:
1842:             errors.append(f"shot {ordinal:02d} artifact belongs to {entry.get('shot_id')}")
1843:         if not clip.exists():
1844:             errors.append(f"clip {ordinal:02d} missing")
1845:         elif entry.get("sha256") != _sha256_file(clip):
1846:             errors.append(f"clip {ordinal:02d} bytes do not match the accepted artifact")
1847:     return errors
1848: 
2385: def command_previz(args, segments_range=(SEGMENTS, SEGMENTS)):
2386:     """Refresh local previz only. Refuses any run not pinned to sculta."""
2387:     out = Path(args.run)
2388:     series, approval = load_run(out, segments_range=segments_range)
2389:     provider = approval.get("previz_provider", "janction")
2390:     if provider != "sculta":
2391:         raise SystemExit(
2392:             f"previz is local-only; this run is pinned to {provider}: {out}")
2393:     out = validate_run_path(out, series)
2394:     with run_lock(out):
2395:         stage_previz(out, series, approval, out / "ledger.json", 0)
2396:     record = _read_json(out / "long-run.json", {}) or {}
2397:     shots = (record.get("providers") or {}).get("previz") or {}
2398:     print(json.dumps({
2399:         "run": str(out),
2400:         "provider": "sculta",
2401:         "revision": sculta_previz.REVISION,
2402:         "shots": {k: {"shot_id": v.get("shot_id"), "sha256": v.get("sha256"),
2403:                       "revision": v.get("revision")}
2404:                   for k, v in sorted(shots.items())},
2405:     }, indent=2))
2406:     return 0
2407: 
2408: 
2409: def command_reconcile(args, segments_range=(SEGMENTS, SEGMENTS)):
2410:     """Record the real outcome of an intent/unknown entry; never guesses."""
2411:     out = Path(args.run)
2412:     ledger_path = out / "ledger.json"
2413:     if not ledger_path.exists():
2414:         raise SystemExit("no ledger.json in " + str(out))
2415:     if args.outcome not in ("committed", "failed"):
2416:         raise SystemExit("--outcome must be committed or failed")
2417:     usd = _finite_number(args.usd, "usd", minimum=0.0)
2418:     with run_lock(out):
2419:         ledger = _read_json(ledger_path)
2420:         entry = find_entry(ledger, args.key)
2421:         if entry is None:
2422:             raise SystemExit("no ledger entry for " + args.key)
2423:         if entry["state"] not in ("intent", "unknown"):
2424:             raise SystemExit(f"entry {args.key} is already {entry['state']}")
2425:         if args.outcome == "committed":
2426:             commit(ledger, args.key, usd, cost_status="provider")
2427:         else:
2428:             release(ledger, args.key, note=args.evidence or "reconciled manually",
2429:                     charged_usd=usd, allow_unknown=True)
2430:         find_entry(ledger, args.key)["reconciled"] = {
2431:             "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
2432:             "outcome": args.outcome,
2433:             "evidence": args.evidence or "",
2434:         }
2435:         _write_json(ledger_path, ledger)
2436:     state = ledger_state(ledger)
2437:     print(json.dumps({"key": args.key, "state": args.outcome,
2438:                       "spent_usd": state["spent_usd"],
2439:                       "reserved_usd": state["reserved_usd"],
2440:                       "unknown": state["unknown"]}, indent=2))
2441:     return 0
2442: 

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 1880ms:
workflows\FFPmeg_practice.json:121:ffmpeg
workflows\FFPmeg_practice.json:125:n8n-nodes-base.executeCommand
workflows\FFPmeg_practice.json:212:ffmpeg
workflows\FFPmeg_practice.json:216:n8n-nodes-base.executeCommand
workflows\evolution_video.json:47:n8n-nodes-base.executeCommand
workflows\evolution_video.json:187:ffmpeg
workflows\evolution_video.json:189:n8n-nodes-base.executeCommand
workflows\evolution_video.json:243:ffmpeg
workflows\evolution_video.json:245:n8n-nodes-base.executeCommand
workflows\evolution_video.json:256:ffmpeg
workflows\evolution_video.json:258:n8n-nodes-base.executeCommand
workflows\evolution_video.json:269:ffmpeg
workflows\evolution_video.json:271:n8n-nodes-base.executeCommand
workflows\evolution_video.json:1074:n8n-nodes-base.executeCommand
workflows\imagevideo2026.json:22:name": "Schedule Trigger
workflows\nanobananHailu.json:22:name": "Schedule Trigger
workflows\sora2.json:114:name": "Schedule Trigger
workflows\StorySeries_Generator.json:533:ffmpeg
workflows\StorySeries_Generator.json:537:n8n-nodes-base.executeCommand
workflows\StorySeries_Generator.json:621:ffmpeg
workflows\StorySeries_Generator.json:625:n8n-nodes-base.executeCommand
workflows\Veo3longVideos.json:25:name": "Schedule Trigger
workflows\YoutubeRepost.json:22:name": "Schedule Trigger
workflows\YoutubeRepost.json:212:n8n-nodes-base.executeCommand
workflows\YoutubeRepost.json:278:n8n-nodes-base.executeCommand
ref: refs/heads/main
fa5067f5a35cea7023994c60841b10be87d51fd4

FullName                                                                                            
--------                                                                                            
C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\.venv\Scripts\python.exe



hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 exited 1 in 2460ms:
1:# Audit: pipeline cockpit (dashboard/) and Blender/KIE pipeline (pipelines/blender_kie/)
5:## 0. Scope and what could not be verified
26:## A. Findings (C = confirmed, S = suspected)
28:### P0
55:### P1
72:**F4. The dashboard's feasibility check duplicates the CLI preflight, and it missed the failure the real run actually hit.** C, measured with synthetic data.
77:- Fix: one CLI `preflight_report` function that `_preflight` raises on, and that the probe and the UI only display.
85:**F7. `render` writes approval before preflight runs.** C.
86:- `:2190-2191` runs `init_run` before `_preflight` (`:2153`).
106:### P2
120:  - `GET /api/preflight` makes authenticated provider calls, and `/api/plan` spawns Python.
135:### P3
143:- Brief line 17 records a live 402, while line 18 says the run was blocked at preflight.
146:### Accessibility (measured)
157:## B. Parameter inventory
176:## C. Content pipeline
201:## D. Required sections
229:## E. UI redesign brief
246:- **Preflight:** a table of Check | Required | Actual | Result | Fix, filled from a single CLI preflight report.
266:## F. Done definition and score
271:3. One CLI preflight feeds the UI, which computes nothing. An automated parity test runs in CI.
283:| Spend safety | 13/25 | − F1, no reconcile, approval before preflight |
294:## Not covered

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 3784ms:
pipelines/blender_kie/pipeline.py:7:  4. render a final clip with Seedance 2.5 using the playblast as motion reference
pipelines/blender_kie/pipeline.py:53:    negative = clause("Avoid", spec.get("negative_prompt"))
pipelines/blender_kie/pipeline.py:62:    duration = spec["duration_seconds"]
pipelines/blender_kie/pipeline.py:65:    references = spec.get("references") or []
pipelines/blender_kie/pipeline.py:68:        for ref in references
pipelines/blender_kie/pipeline.py:73:        for ref in references
pipelines/blender_kie/pipeline.py:80:            "reference_video_urls": [video_url],
pipelines/blender_kie/pipeline.py:88:        payload["input"]["reference_image_urls"] = images
pipelines/blender_kie/pipeline.py:90:        payload["input"]["reference_audio_urls"] = audios
pipelines/blender_kie/pipeline.py:100:    frames = spec["duration_seconds"] * spec["fps"]
pipelines/blender_kie/pipeline.py:128:        "negative_prompt": spec.get("negative_prompt") or "",
pipelines/blender_kie/pipeline.py:129:        "duration_seconds": spec["duration_seconds"],
pipelines/blender_kie/pipeline.py:133:        "references": spec.get("references") or [],
pipelines/blender_kie/pipeline.py:245:    frames = spec["duration_seconds"] * spec["fps"]
pipelines/blender_kie/pipeline.py:269:                result = subprocess.run(command, input=b"", capture_output=True, text=True)
pipelines/blender_kie/pipeline.py:299:    print("kie reference:", video_url)
pipelines/blender_kie/pipeline.py:311:        "reference_video_url": video_url,
pipelines/blender_kie/sculta_previz.py:52:            capture_output=True, text=True, timeout=30)
pipelines/blender_kie/sculta_previz.py:76:        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
pipelines/blender_kie/sculta_previz.py:108:        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
pipelines/blender_kie/build_scene.py:9:TEXT_FIELDS = ("shot_id", "action", "camera_detail", "sound", "dialogue", "negative_prompt")
pipelines/blender_kie/build_scene.py:20:def _validate_reference_url(value):
pipelines/blender_kie/build_scene.py:23:        raise ValueError("reference url must use https://")
pipelines/blender_kie/build_scene.py:25:        raise ValueError("reference url must not contain credentials")
pipelines/blender_kie/build_scene.py:27:        raise ValueError("reference url must use port 443")
pipelines/blender_kie/build_scene.py:31:            "reference url must be a KIE file CDN URL; upload the asset to KIE first"
pipelines/blender_kie/build_scene.py:35:def _validate_references(references):
pipelines/blender_kie/build_scene.py:36:    if references is None:
pipelines/blender_kie/build_scene.py:38:    if not isinstance(references, list):
pipelines/blender_kie/build_scene.py:39:        raise ValueError("references must be a list")
pipelines/blender_kie/build_scene.py:40:    for index, reference in enumerate(references):
pipelines/blender_kie/build_scene.py:41:        if not isinstance(reference, dict):
pipelines/blender_kie/build_scene.py:42:            raise ValueError(f"references[{index}] must be an object")
pipelines/blender_kie/build_scene.py:44:            if not str(reference.get(key, "")).strip():
pipelines/blender_kie/build_scene.py:45:                raise ValueError(f"references[{index}].{key} is required")
pipelines/blender_kie/build_scene.py:46:        kind = reference.get("kind", "image")
pipelines/blender_kie/build_scene.py:49:                f"references[{index}].kind must be one of "
pipelines/blender_kie/build_scene.py:52:        url = reference.get("url")
pipelines/blender_kie/build_scene.py:54:            _validate_reference_url(url)
pipelines/blender_kie/build_scene.py:67:    _validate_references(spec.get("references"))
pipelines/blender_kie/build_scene.py:70:    duration = spec.get("duration_seconds")
pipelines/blender_kie/build_scene.py:72:        raise ValueError("duration_seconds must be an integer from 1 to 30")
pipelines/blender_kie/build_scene.py:93:    frames = spec["duration_seconds"] * spec["fps"]
33:- A paid run remains blocked until the reviewer records an APPROVED verdict here and the user
89:   failed adaptation and simply ignoring a new technology.
105:  **35, 38, 36, 36, 40, 41**; total **226**. Both files agree with the setup entry, and each
159:  APPROVED verdict here and the user states a budget.
177:  No web browsing, provider calls, balance probes, TTS, KIE/JANCTION calls, rendering, or
241:  **36, 36, 37, 31, 35, 36**; total **211**. All satisfy 25-42 and match Claude's entry.
243:  **200, 187, 247, 181, 220, 213**; total **1,248**, matching Claude's entry.
272:  duration/frame totals match independent arithmetic; historical execution remains historical.
298:  APPROVED verdict here and the user states a budget.
315:- Verdict: **APPROVED** for the current episode's content and offline consistency.
319:  browsing, provider calls, balance probes, TTS, KIE/JANCTION calls, rendering, or spend.
349:  **36, 31, 37, 31, 35, 37**; total **207**. Every segment is within 25-42 words,
352:  **200, 174, 247, 181, 220, 222**; total **1,244**, matching revision 2.
384:  arithmetic confirms the recorded duration/frame totals. This review does not certify
393:authorized by this review entry or by this APPROVED content verdict.
406:- Verdict: **APPROVED**. No findings on the final round.
25:2. **Plan** — validates 32 segments, 25–42 narration words each, and estimates cost offline.
35:# offline: validate + price, no network, no spend
66:| `workflows/evolution_video.json` | 84 | manual |
68:| `workflows/FFPmeg_practice.json` | 13 | manual |
82:Use the scripts, not manual UI edits:
98:python -I -m unittest discover -s tests
101:129 tests cover validation, KIE payloads, upload expiry, budgets, retries, resume, bindings,

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p = Get-Content pipelines/blender_kie/long_pipeline.py; foreach ($i in @(205..239 + 410..441 + 920..951 + 1873..1923)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '402|paid run|balance|preflight|0 clips' tasks/DASHBOARD-SHORT/claude-codex.md | Select-Object -Last 22; rg -n 'negativ|reference|camera_detail|sound|dialogue|music' pipelines/blender_kie/series/business-collapse-short-001/series.json | Select-Object -First 30; rg -n 'media-src|Content-Security-Policy|serve|preview|<video|download|route\\(' dashboard/src/main.rs dashboard/static/index.html | Select-Object -First 55" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'blocked|higgsfield|verified|100 cred|45 s' docs/VIDEO_INTELLIGENCE_PACKAGE.md | Select-Object -First 25; rg -n 'vulnerab|history|rotation|purge|credential' docs/AUDIT-REPORT.md | Select-Object -First 28; Get-ChildItem 'C:/Program Files' -Name | Select-String 'Git'; Get-ChildItem 'C:/Users/Y.CHEHBOUB/AppData/Local/Programs' -Name | Select-String 'Git'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 917ms:
205:     voice = series.get("voice") or {}
206:     if not isinstance(voice, dict):
207:         raise ValueError("voice must be an object")
208:     if voice.get("provider") != "elevenlabs":
209:         raise ValueError("voice.provider must be elevenlabs")
210:     voice_id = series_voice_id(series)
211:     if not voice_id:
212:         raise ValueError("voice.voice_id is required")
213:     if not dry_run and voice_id == "REPLACE_ME":
214:         if not _voice_env_id():
215:             raise ValueError(
216:                 "voice.voice_id still holds the placeholder and "
217:                 "ELEVENLABS_VOICE_ID is not set")
218:     safe_component(series["series_id"], "series_id")
219:     safe_component(series["run_id"], "run_id")
220:     budget = _finite_number(series.get("budget_usd"), "budget_usd")
221:     if budget <= 0:
222:         raise ValueError("budget_usd must be positive")
223:     music = series.get("music")
224:     if music is not None and check_music:
225:         if (not isinstance(music, str) or "://" in music
226:                 or music[:1] in ("\\", "/")):
227:             raise ValueError("music must be a local file path, not a URL or network share")
228:         if not Path(music).expanduser().is_file():
229:             raise ValueError("music file does not exist: " + music)
230: 
231:     segments = series.get("segments")
232:     low, high = segments_range
233:     if not isinstance(segments, list) or not low <= len(segments) <= high:
234:         if low == high:
235:             raise ValueError(f"segments must contain exactly {SEGMENTS} entries")
236:         raise ValueError(f"segments must contain between {low} and {high} entries")
237:     seen = set()
238:     for ordinal, segment in enumerate(segments, start=1):
239:         where = f"segments[{ordinal - 1}]"
410: def run_lock(run_dir):
411:     """OS-held exclusive lock; released by the kernel if the process dies."""
412:     lock = Path(run_dir) / "lock"
413:     handle = open(lock, "a+", encoding="utf8")
414:     try:
415:         handle.seek(0)
416:         if os.name == "nt":
417:             import msvcrt
418:             msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
419:         else:
420:             import fcntl
421:             fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
422:     except OSError:
423:         handle.close()
424:         raise SystemExit("run is locked by another process: " + str(lock))
425:     handle.seek(0)
426:     handle.truncate()
427:     handle.write(str(os.getpid()))
428:     handle.flush()
429:     try:
430:         yield
431:     finally:
432:         try:
433:             if os.name == "nt":
434:                 import msvcrt
435:                 handle.seek(0)
436:                 msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
437:             else:
438:                 import fcntl
439:                 fcntl.flock(handle, fcntl.LOCK_UN)
440:         finally:
441:             handle.close()
920: def elevenlabs_tts(series, text, key, speed=None):
921:     requests = _requests()
922:     voice = series["voice"]
923:     payload = {
924:         "text": text,
925:         "model_id": voice.get("model_id", "eleven_multilingual_v2"),
926:         "voice_settings": {
927:             "stability": voice.get("stability", 0.5),
928:             "similarity_boost": voice.get("similarity_boost", 0.75),
929:         },
930:     }
931:     if speed:
932:         payload["voice_settings"]["speed"] = speed
933:     response = requests.post(
934:         ELEVEN_TTS.format(voice_id=resolved_voice_id(series)),
935:         headers={"xi-api-key": key, "Accept": "audio/mpeg",
936:                  "Content-Type": "application/json"},
937:         json=payload, timeout=300,
938:     )
939:     try:
940:         response.raise_for_status()
941:     except Exception:
942:         # The request URL carries the voice ID; never echo it into logs or reports.
943:         status = getattr(response, "status_code", "?")
944:         reason = getattr(response, "reason", "") or ""
945:         message = f"ElevenLabs TTS failed: HTTP {status} {reason}".strip()
946:         if isinstance(status, int) and 400 <= status < 500:
947:             raise TtsRejected(message, status) from None
948:         raise RuntimeError(message) from None
949:     return response.content, response.headers.get("request-id")
950: 
951: 
1873: def stage_assemble(run_dir, series, approval):
1874:     run_dir = Path(run_dir)
1875:     count = len(series["segments"])
1876:     errors = binding_errors(run_dir, series)
1877:     if errors:
1878:         raise SystemExit("cannot assemble: " + "; ".join(errors))
1879:     cards = run_dir / "cards"
1880:     cards.mkdir(parents=True, exist_ok=True)
1881:     first = series["segments"][0]["palette"]
1882:     title = make_card(cards / "title.mp4", first["ground"],
1883:                       text=series["title"], accent=first.get("accent"))
1884:     outro = make_card(cards / "outro.mp4", series["segments"][-1]["palette"]["ground"])
1885: 
1886:     clips = [_clip_path(run_dir, i) for i in range(1, count + 1)]
1887:     missing = [str(p) for p in clips if not p.exists()]
1888:     if missing:
1889:         raise SystemExit("missing clips: " + ", ".join(missing))
1890:     manifest = {"segments": [
1891:         {"ordinal": i, "shot_id": series["segments"][i - 1]["shot_id"],
1892:          "clip": str(clip), "clip_sha256": _sha256_file(clip),
1893:          "voice": str(_voice_path(run_dir, i)),
1894:          "voice_sha256": _sha256_file(_voice_path(run_dir, i))}
1895:         for i, clip in enumerate(clips, start=1)
1896:     ]}
1897:     _write_json(run_dir / "assembly.json", manifest)
1898:     silent = concat_files([title] + clips + [outro], run_dir / "video.mp4",
1899:                           reencode_video=True, frames=total_frames(count))
1900: 
1901:     voice_dir = run_dir / "voice"
1902:     bad_voice = [i for i in range(1, count + 1)
1903:                  if not voice_binding_ok(run_dir, series, i)]
1904:     if bad_voice:
1905:         raise SystemExit("voice artifacts missing or unbound: " + ", ".join(map(str, bad_voice)))
1906:     lead = make_silence(voice_dir / "lead.wav", LEAD_SECONDS)
1907:     tail = make_silence(voice_dir / "tail.wav", TAIL_SECONDS)
1908:     padded = [
1909:         normalize_voice(_voice_path(run_dir, i), voice_dir / f"pad_{i:02d}.wav")
1910:         for i in range(1, count + 1)
1911:     ]
1912:     audio = concat_files([lead] + padded + [tail], run_dir / "voice.wav")
1913: 
1914:     music = captured_music(run_dir, series, approval)
1915:     final = mux(silent, audio, run_dir / "final.mp4", music=music)
1916:     probe = ffprobe(final)
1917:     if probe["frames"] != total_frames(count):
1918:         raise SystemExit(
1919:             f"final has {probe['frames']} frames, expected {total_frames(count)}")
1920:     return final
1921: 
1922: 
1923: # ---------------------------------------------------------------- check

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 exited 1 in 4517ms:
8:**Sponsorship Disclosure:** Sponsored by Higgsfield (`https://higgsfield.ai`)
28:- **Critical Access Limitation:** The creator's prompt/template link (`https://higgsfield.ai/ab/xenqja`) was inaccessible to automated browsing (`google:browse` blocked/unavailable), and visual video frames/non-speech audio were not directly inspectable. Exact prompt templates shown on screen are therefore **unrecovered** (`null`) and marked as `[RECONSTRUCTED_FROM_NARRATION]`.
41:| Description & URLs | Yes | `youtube_mcp:get_video_details` | 100% | High | Shortlink `higgsfield.ai/ab/xenqja` failed `google:browse` |
43:| Local Execution Sandbox | Partial | `execute_bash` (Linux VM) | Local CLI only | High | FFmpeg/Python verified locally; outbound internet & npm/MCP calls disabled |
60:| `S-10` | `12:26–12:46` | The Templates | Directs viewers to pinned comment / description (`higgsfield.ai/ab/xenqja`) for prompts/templates and promotes Chase AI Plus. | End card / CTA. | `E-01`, `E-02` |
68:- **`E-03`** | Creator Blog / Prompt Link | `https://higgsfield.ai/ab/xenqja` | Inaccessible | Returned access restriction via `google:browse`; prompts not directly retrieved.
70:- **`E-05`** | HappyWan on Higgsfield Blog (Dec 7, 2026) | `https://higgsfield.ai/blog/happy-wan-on-higgsfield` | High | Verified 2–45s clips, 480p/720p/1080p, native audio, 4 modes (References, Frames, Edit, Extend), 50 images / 10 videos / 10 audio max, pricing (5s 720p = 17.5 credits; 45s 1080p = 303.75 credits; ~$59 / 1,200 credits).
71:- **`E-06`** | HappyWan Product Page | `https://higgsfield.ai/happy-wan` | High | Confirms Alibaba origin, formerly "Black Falcon", Higgsfield MCP integration.
73:- **`E-08`** | Higgsfield MCP Official Page | `https://higgsfield.ai/mcp` & `https://higgsfield.ai/cli` | High | Verified Claude Code MCP & CLI (`npm i -g @higgsfield/cli`, `higgsfield auth login`, `npx skills add higgsfield-ai/skills`), Three.js & Blender workflows.
74:- **`E-09`** | Nano Banana 3 Official Page | `https://higgsfield.ai/nano-banana-3` | High | Google's image model on Higgsfield; up to 14 references, layer editing, 1K/2K native, 4K/8K upscale.
77:- **`E-12`** | Blender MCP + Three.js Pipeline (Nov 22, 2026) | `https://www.aitraining2u.com/ai-3d-game-assets-blender-mcp-2026.html` | High | Documents Blender Lab MCP (Anthropic verified) and `ahujasid/blender-mcp` capabilities and security risks (arbitrary `bpy` execution).
78:- **`E-13`** | Local Sandbox FFmpeg Reproducibility Test | `/working_dir/c_30ff8e4629796c3e/artifacts/file_generation/ttl=63d/intermediate/repro_test/final_graded.mp4` | High | Executed locally: 6.000000s 1280x720 24fps H.264/AAC splice + grain + color grade + letterbox verified via `ffprobe`.
86:| `C-01` | `00:25–00:45` | Three.js + Claude + HyperFrames can produce 3D grey-box reference videos without opening Blender. | Technical | **Independently verified** | High | `E-04`, `E-08`, `E-11`: HyperFrames renders HTML/Three.js to MP4 via Headless Chrome + FFmpeg. |
87:| `C-02` | `00:50–01:02` | Three.js took 54 min vs. Blender's 94 min for the same 25s 12-shot brief. | Performance | **Directly observed** (unverified) | Low-Medium | `E-01`, `E-02`: Creator's single-case timing; `75+18=93` (minor arithmetic discrepancy); no raw logs or Blender MCP config disclosed. |
89:| `C-04` | `02:08–02:18` | HyperFrames is the underlying engine enabling Claude to code/render Three.js videos. | Technical | **Independently verified** | High | `E-04`: HyperFrames (`heygen-com/hyperframes`) provides agent skills and CLI (`npx hyperframes render`) to convert HTML/JS to MP4. |
90:| `C-05` | `02:36–03:05` | HappyWan is #1 on Higgsfield Video Arena ahead of Seedance 2.5 ("Cance 2.5") and cheaper, capped at 1080p vs. 4K. | Performance / Financial | **Independently verified** | High | `E-05`, `E-07`: Leads blind Arena (1194 vs 1152 Elo; 58% win rate), capped at 1080p; caveats: Seedance 2.5 leads acting & V2V, and Video Arena is a Higgsfield-hosted benchmark. |
91:| `C-06` | `07:05–07:18` | Nano Banana 3 and GPT Image 2.6 ("GPD image 2.6") are available via Higgsfield MCP for character/location sheets. | Technical | **Independently verified** | High | `E-08`, `E-09`: Both listed on Higgsfield MCP and image model catalog. |
92:| `C-07` | `08:16–08:25` | HappyWan accepts up to 50 reference images and 10 reference videos. | Technical | **Independently verified** | High | `E-05`: Official Higgsfield docs confirm 50 images, 10 videos (45s max total), 10 audio clips (45s max total). |
93:| `C-08` | `08:44–08:52` | Final HappyWan prompt was ~11,000 characters with `@video1`/`@image1` tags. | Technical | **Plausible but unverified** | Medium | `E-02`, `E-03`: Stated in narration; blog post `higgsfield.ai/ab/xenqja` inaccessible for verification. |
94:| `C-09` | `10:30–10:55` | Claude can splice replacement clips and apply grain/color grade/letterbox locally using FFmpeg for free. | Technical | **Independently verified** | High | `E-13`: Locally reproduced in sandbox VM using `ffmpeg` `concat`, `noise`, `eq`, and `drawbox` filters. |
96:| `C-11` | Description | Final 25s 1080p film cost 100 HappyWan credits. | Financial | **Partially supported / Discrepancy** | Low-Medium | `E-05`: Official rate for 45s 1080p is 303.75 credits (6.75 cr/s -> ~168.75 cr for 25s); 100 credits suggests promo/discount or lower-res/shorter run. |
105:3. **Cloud Media Generation:** **Higgsfield MCP / CLI** (`@higgsfield/cli` + `higgsfield-ai/skills`) invoking:
118:npm install -g @higgsfield/cli
119:higgsfield auth login
120:npx skills add higgsfield-ai/skills
210:- The KIE credit history, ElevenLabs usage history and JANCTION job list for run 2026-12-06-a, compared line by line with its `ledger.json`.

Git LFS
GitHub CLI
Get-ChildItem : Access to the path 'C:\Users\Y.CHEHBOUB\AppData\Local\Programs' is denied.
At line:2 char:274
+ ... ring 'Git'; Get-ChildItem 'C:/Users/Y.CHEHBOUB/AppData/Local/Programs ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : PermissionDenied: (C:\Users\Y.CHEH...\Local\Programs:String) [Get-ChildItem], Unauthoriz 
   edAccessException
    + FullyQualifiedErrorId : DirUnauthorizedAccessError,Microsoft.PowerShell.Commands.GetChildItemCommand
 



hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 5064ms:
374:- P2 — stale green feasibility after a failed refresh: **Fixed**: a failed preflight clears the
375:  cached balances, key badges, and error list, then recomputes the neutral state. Interaction
414:- Boundaries: no live balance probes, paid calls, remote jobs, or render jobs. Only this handoff
431:  preflight reproduction using a synthetic key (no network request).
434:  Requests raises InvalidHeader containing the complete credential; preflight returns it in
435:  errors.elevenlabs, and api_preflight forwards that object to the browser. Reproduced with
440:- Boundaries: no live balance probes, paid calls, remote jobs, or render jobs. Only this handoff
504:- Boundaries: no live balance probes, paid calls, remote jobs, or render jobs. Temporary local
525:- Boundaries: no live balance probes, provider calls, paid jobs, remote jobs, or render jobs.
560:  approve a paid run, certify rendered media or billing, or independently approve episode facts.
569:- Boundaries: no live balance probes, provider calls, paid jobs, remote jobs, or render jobs.
585:  user-stated budget, none was stated, and the preflight JANCTION balance (100.0 JPY) is below
586:  the run requirement (124.74 JPY). The provider-402 screenshot was not forced because it
605:  made. Live preflight at 2026-12-07T00:41+0100: keys present; KIE 1402.5 credits;
608:  JANCTION balance is topped up by at least 24.74 JPY.
621:  mode; `_preflight` requires npx instead of janction-render and skips the JANCTION key and
622:  balance gate; `pending_work` ignores local previz. Default (janction) output stays
624:- Tests: 116 offline Python tests pass (7 new sculta/402 tests). Dry run in sculta mode:
628:  stopped in the ElevenLabs stage with a real HTTP 402. Diagnostic probes (1 char, configured
631:  `dashboard/evidence/provider-402.json`. No KIE call and no paid charge occurred.
634:  failed entry; 5xx/network errors still stop as unknown. The existing run's 402 entry was
637:  previz locally, generates voice, runs the six KIE tasks, assembles, and checks. KIE 1402.5
27:      "camera_detail": "slow pan across a wall of tape cases",
35:      "camera_detail": "slow push toward a small counter",
43:      "camera_detail": "static wide shot of a plain table",
51:      "camera_detail": "slow orbit around a sofa and a glowing screen",
59:      "camera_detail": "slow pan across tilted empty shelves",
67:      "camera_detail": "slow push down an aisle of blank shelves",
dashboard/src/main.rs:3://! The Python CLI remains the source of truth. This server reads its JSON artifacts,
dashboard/src/main.rs:58:fn server_error(message: impl std::fmt::Display) -> (StatusCode, String) {
dashboard/src/main.rs:141:/// Browser DNS-rebinding defence: the Host header must name this loopback server.
dashboard/src/main.rs:152:/// A present Origin must be this server's http origin; absent Origin (CLI clients) is allowed.
dashboard/src/main.rs:310:fn preserve_voice(mut incoming: Value, existing: &Value) -> Value {
dashboard/src/main.rs:710:    let output = run_cli(&state.root, args, 60).await.map_err(server_error)?;
dashboard/src/main.rs:751:    .map_err(server_error)?;
dashboard/src/main.rs:962:    let merged = preserve_voice(series.clone(), &existing);
dashboard/src/main.rs:965:        .map_err(server_error)?;
dashboard/src/main.rs:1008:    let merged = preserve_voice(series.clone(), &existing);
dashboard/src/main.rs:1011:        .map_err(server_error)?;
dashboard/src/main.rs:1018:        serde_json::to_string_pretty(&merged).map_err(server_error)?,
dashboard/src/main.rs:1020:    .map_err(server_error)?;
dashboard/src/main.rs:1021:    fs::rename(&tmp, &path).map_err(server_error)?;
dashboard/src/main.rs:1311:        .route("/", get(index))
dashboard/src/main.rs:1312:        .route("/api/state", get(api_state))
dashboard/src/main.rs:1313:        .route("/api/series", get(api_series))
dashboard/src/main.rs:1314:        .route("/api/plan", get(api_plan))
dashboard/src/main.rs:1315:        .route("/api/preflight", get(api_preflight))
dashboard/src/main.rs:1316:        .route("/api/prices", get(api_prices))
dashboard/src/main.rs:1317:        .route("/api/plan-doc", get(api_plan_doc))
dashboard/src/main.rs:1318:        .route("/api/run-state", get(api_run_state))
dashboard/src/main.rs:1319:        .route("/api/job", get(api_job))
dashboard/src/main.rs:1320:        .route("/api/job/cancel", post(api_job_cancel))
dashboard/src/main.rs:1321:        .route("/api/validate", post(api_validate))
dashboard/src/main.rs:1322:        .route("/api/save", post(api_save))
dashboard/src/main.rs:1323:        .route("/api/run", post(api_run))
dashboard/src/main.rs:1330:    axum::serve(listener, app).await.expect("server");
dashboard/src/main.rs:1354:    fn slug_rejects_windows_reserved_names() {
dashboard/src/main.rs:1387:    fn voice_id_is_redacted_on_read_and_preserved_on_write() {
dashboard/src/main.rs:1391:        let merged = preserve_voice(redacted, &series);
dashboard/src/main.rs:1396:        let merged = preserve_voice(redact_series(&placeholder), &placeholder);
dashboard/static/index.html:590:      ['Total', '$' + result.plan.total_usd + ' (retry reserve is added by preflight, not this plan)'],

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command './.venv/Scripts/python.exe -I -B short_pipeline.py --help' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'README|404|402|last|runtime|stale|asset|ssrf' docs/AUDIT-REPORT.md | Select-Object -First 38; rg -n '"'^def |''^    def test_'"' pipelines/blender_kie/tests/test_pipeline.py; rg -n 'npx|no.local|offline' .claude/rules/blender-kie.md; rg -n 'parse\\(|serde_json|read_json' dashboard/src/main.rs | Select-Object -First 12" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command './.venv/Scripts/python.exe -B short_pipeline.py plan --series series/business-collapse-short-001/series.json --dry-run --previz-provider sculta' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command './.venv/Scripts/python.exe -B long_pipeline.py plan --series series/business-collapse-001/series.json --dry-run' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie
 exited 1 in 461ms:
Unable to create process using '"C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\.venv\Scripts\python.exe" -I -B short_pipeline.py --help': Access is denied.


hook: PostToolUse
 exited 1 in 631ms:
Unable to create process using '"C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\.venv\Scripts\python.exe" -B long_pipeline.py plan --series series/business-collapse-001/series.json --dry-run': Access is denied.


 exited 1 in 679ms:
Unable to create process using '"C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\.venv\Scripts\python.exe" -B short_pipeline.py plan --series series/business-collapse-short-001/series.json --dry-run --previz-provider sculta': Access is denied.


hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 5360ms:
47:- **Does it hit the real run?** Suspected. The real run stopped on exactly a TTS 402, and resuming after an ElevenLabs upgrade is the obvious next step. If that ledger holds `failed`, this bug fires. If it holds `unknown`, resume stops safely.
53:  - Add a regression test: 402, then resume, then assert the ledger total.
76:- With the evidence-era balances, the panel showed no ElevenLabs blocker, yet `provider-402.json` records `paid_plan_required`.
128:- **F17. The suite fails without ffmpeg, and the docs' test count is stale.** C. The brief still says "108 green"; 116 tests run now.
143:- Brief line 17 records a live 402, while line 18 says the run was blocked at preflight.
234:[Series ▾ business-collapse-short-001] [Run ▾ 2026-12-06-a · STOPPED: voice 402]  $0.00 spent / $10.00 approved
17:    def test_example_is_valid(self):
20:    def test_rejects_bad_camera(self):
25:    def test_rejects_bad_colour(self):
31:    def test_rejects_reference_without_name(self):
37:    def test_rejects_reference_with_non_https_url(self):
45:    def test_rejects_reference_with_private_address(self):
53:    def test_rejects_reference_with_localhost(self):
61:    def test_rejects_reference_with_arbitrary_host(self):
69:    def test_script_sets_frame_range_and_camera(self):
77:    def test_companion_is_off_the_orbit_path(self):
83:    def test_render_command_matches_spec(self):
89:    def test_render_command_test_gate(self):
95:    def test_kie_payload_uses_reference_video(self):
103:    def test_kie_rejects_short_duration(self):
109:    def test_prompt_includes_structured_fields(self):
125:    def test_kie_payload_passes_image_and_audio_references(self):
139:    def test_manifest_carries_prompt_and_references(self):
153:    def test_find_previz_picks_newest_mp4(self):
8:- Run the offline proof before any paid work:
16:use serde_json::{json, Value};
289:fn read_json(path: &Path) -> Option<Value> {
292:        .and_then(|text| serde_json::from_str(&text).ok())
349:            let record = read_json(&path.join("long-run.json"));
377:            let series = read_json(&path.join("series.json"));
576:    serde_json::from_str(&text).map_err(|error| format!("probe output was not JSON: {error}"))
589:        serde_json::to_string_pretty(series).map_err(|error| error.to_string())?,
661:            .and_then(|text| serde_json::from_str::<Value>(&text).ok())
684:    let series = read_json(&pipeline_dir(&state.root).join(&series_path))
712:    let plan = serde_json::from_str::<Value>(&stdout).ok();
816:    let ledger = read_json(&dir.join("ledger.json"));
817:    let mut approval = read_json(&dir.join("approval.json"));

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
warning: Codex could not update marketplace `astryx`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-8ToQMg\checkout'...
fatal: early EOF
warning: Codex could not update marketplace `hyperframes`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-bxxVhA\checkout'...
fatal: early EOF
warning: Codex could not update marketplace `impeccable`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-fsv0o5\checkout'...
fatal: early EOF
warning: Codex could not update marketplace `ruflo`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-QxW5Ss\checkout'...
fatal: early EOF
warning: Codex could not update marketplace `claude-plugins-official`: failed to refresh plugin cache for chrome-devtools-mcp@claude-plugins-official: plugin.json name `chrome-devtools` does not match marketplace plugin name `chrome-devtools-mcp`
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
2026-12-10T21:18:20.012089Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer scope=\"create delete\", resource_metadata=\"https://mcp.windsor.ai/.well-known/oauth-protected-resource\"" })
2026-12-10T21:18:20.012148Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.postman.com/.well-known/oauth-protected-resource/mcp\"" })
2026-12-10T21:18:20.012277Z  WARN codex_mcp_startup: MCP server unavailable server_name="windsor-ai" reason="authentication required; sign in to the MCP server"
2026-12-10T21:18:20.012293Z  WARN codex_mcp_startup: MCP server unavailable server_name="postman-mcp" reason="authentication required; sign in to the MCP server"
2026-12-10T21:18:20.100335Z  WARN codex_mcp_startup: MCP server unavailable server_name="vercel" reason="authentication required; sign in to the MCP server"
2026-12-10T21:18:20.187635Z  WARN codex_mcp_startup: MCP server unavailable server_name="atlassian" reason="authentication required; sign in to the MCP server"
2026-12-10T21:18:20.488927Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.airwallex.com/.well-known/oauth-protected-resource/mcp/\"" })
2026-12-10T21:18:20.489081Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-agentos" reason="authentication required; sign in to the MCP server"
2026-12-10T21:18:20.524749Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.sandbox.airwallex.com/.well-known/oauth-protected-resource/developer/\"" })
2026-12-10T21:18:20.524949Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-dev" reason="authentication required; sign in to the MCP server"
2026-12-10T21:18:20.851826Z  WARN codex_mcp_startup: MCP server unavailable server_name="huggingface-skills" reason="startup still pending; omitted from this turn"
2026-12-10T21:18:20.852273Z  WARN codex_mcp_startup: MCP server unavailable server_name="composio" reason="startup still pending; omitted from this turn"
2026-12-10T21:18:20.852430Z  WARN codex_mcp_startup: MCP server unavailable server_name="exa" reason="startup still pending; omitted from this turn"
2026-12-10T21:18:21.693906Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.exa.ai/.well-known/oauth-protected-resource/mcp\", scope=\"mcp:tools\"" })
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'Content-Security-Policy|content-security-policy|default-src|media-src|require_cockpit|safe_run_path' dashboard/src/main.rs dashboard/static/index.html; rg -n 'secret|rotation|purge|history' docs -g '*SECUR*' -g '*AUDIT*' -g '"'!claude-code/**'"' | Select-Object -First 16; rg -n 'reference|provenance|capabilit' pipelines/blender_kie/README.md | Select-Object -First 18; rg -n 'def test_.*(offline|integration|pipeline|e2e|assemble|check)' pipelines/blender_kie/tests" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p=Get-Content pipelines/blender_kie/long_pipeline.py; foreach($i in 1727..1827) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p=Get-Content pipelines/blender_kie/long_pipeline.py; foreach($i in 35..78) { '"'{0}: {1}' -f "'$i,$p[$i-1] }; foreach($folder in @('"'business-collapse-short-001','business-collapse-001')) { "'$s = Get-Content -Raw "pipelines/blender_kie/series/$folder/series.json" | ConvertFrom-Json; [pscustomobject]@{series=$folder; segments=$s.segments.Count; chars=($s.segments | ForEach-Object {$_.narration.Length} | Measure-Object -Sum).Sum; seconds=$s.segment_seconds; music=$s.music; budget=$s.budget_usd} }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 1527ms:
1727: 
1728:         if e2:
1729:             if e2["state"] == "failed":
1730:                 raise SystemExit(
1731:                     f"shot {ordinal:02d} exhausted its KIE retry; reconcile manually"
1732:                 )
1733:             if e2["state"] == "intent":
1734:                 if not e2.get("provider_id"):
1735:                     raise SystemExit(
1736:                         f"retry submission for shot {ordinal:02d} has no task ID"
1737:                     )
1738:                 try:
1739:                     _, record = pipeline.poll_task(e2["provider_id"], kie_key)
1740:                 except Exception as error:
1741:                     raise SystemExit(
1742:                         f"KIE retry task {e2['provider_id']} for shot {ordinal:02d} is "
1743:                         f"not finished ({error}); resume to poll it again"
1744:                     )
1745:                 finish(ordinal, e2["provider_id"], key2)
1746:                 continue
1747:             if not e2.get("provider_id"):
1748:                 raise SystemExit(f"shot {ordinal:02d} retry has no task ID")
1749:             _, record = pipeline.poll_task(e2["provider_id"], kie_key)
1750:             finish(ordinal, e2["provider_id"], key2)
1751:             continue
1752: 
1753:         if e1 and e1["state"] == "failed":
1754:             task_id = submit(ordinal, segment, key2, 2)
1755:             try:
1756:                 _, record = pipeline.poll_task(task_id, kie_key)
1757:             except Exception as error:
1758:                 raise SystemExit(
1759:                     f"KIE retry task {task_id} for shot {ordinal:02d} did not finish "
1760:                     f"({error}); resume to poll it again"
1761:                 )
1762:             finish(ordinal, task_id, key2)
1763:             time.sleep(2)
1764:             continue
1765: 
1766:         if e1 and e1["state"] == "committed":
1767:             if not e1.get("provider_id"):
1768:                 raise SystemExit(f"shot {ordinal:02d} has a committed task without an ID")
1769:             _, record = pipeline.poll_task(e1["provider_id"], kie_key)
1770:             finish(ordinal, e1["provider_id"], key1)
1771:             continue
1772: 
1773:         if e1 and e1["state"] == "intent":
1774:             if not e1.get("provider_id"):
1775:                 raise SystemExit(
1776:                     f"KIE submission for shot {ordinal:02d} has no task ID; reconcile manually"
1777:                 )
1778:             try:
1779:                 _, record = pipeline.poll_task(e1["provider_id"], kie_key)
1780:             except Exception as error:
1781:                 if not _terminal(error):
1782:                     raise SystemExit(
1783:                         f"KIE task {e1['provider_id']} for shot {ordinal:02d} could not "
1784:                         f"be polled ({error}); resume to poll it again"
1785:                     )
1786:                 release(ledger, key1, note="terminal provider failure")
1787:                 _write_json(ledger_path, ledger)
1788:                 task_id = submit(ordinal, segment, key2, 2)
1789:                 try:
1790:                     _, record = pipeline.poll_task(task_id, kie_key)
1791:                 except Exception as retry_error:
1792:                     raise SystemExit(
1793:                         f"KIE retry task {task_id} for shot {ordinal:02d} did not finish "
1794:                         f"({retry_error}); resume to poll it again"
1795:                     )
1796:                 finish(ordinal, task_id, key2)
1797:                 time.sleep(2)
1798:                 continue
1799:             finish(ordinal, e1["provider_id"], key1)
1800:             continue
1801: 
1802:         task_id = submit(ordinal, segment, key1, 1)
1803:         try:
1804:             _, record = pipeline.poll_task(task_id, kie_key)
1805:         except Exception as error:
1806:             if not _terminal(error):
1807:                 raise SystemExit(
1808:                     f"KIE task {task_id} for shot {ordinal:02d} could not be polled "
1809:                     f"({error}); resume to poll it again"
1810:                 )
1811:             release(ledger, key1, note="terminal provider failure")
1812:             _write_json(ledger_path, ledger)
1813:             if find_entry(ledger, key2):
1814:                 raise SystemExit(f"shot {ordinal:02d} already used its KIE retry")
1815:             task_id = submit(ordinal, segment, key2, 2)
1816:             try:
1817:                 _, record = pipeline.poll_task(task_id, kie_key)
1818:             except Exception as retry_error:
1819:                 raise SystemExit(
1820:                     f"KIE retry task {task_id} for shot {ordinal:02d} did not finish "
1821:                     f"({retry_error}); resume to poll it again"
1822:                 )
1823:             finish(ordinal, task_id, key2)
1824:             time.sleep(2)
1825:             continue
1826:         finish(ordinal, task_id, key1)
1827:         time.sleep(2)

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 2063ms:
35: SEGMENTS = 32
36: FPS = 24
37: SEGMENT_SECONDS = 15
38: SEGMENT_FRAMES = SEGMENT_SECONDS * FPS  # 360
39: CARD_FRAMES = 48
40: LEAD_SECONDS = 2
41: TAIL_SECONDS = 2
42: TOTAL_FRAMES = CARD_FRAMES * 2 + SEGMENTS * SEGMENT_FRAMES  # 11616
43: TOTAL_SECONDS = TOTAL_FRAMES / FPS  # 484
44: 
45: 
46: def total_frames(segment_count):
47:     return CARD_FRAMES * 2 + segment_count * SEGMENT_FRAMES
48: 
49: 
50: def total_seconds(segment_count):
51:     return total_frames(segment_count) / FPS
52: WIDTH, HEIGHT = 480, 854
53: SAMPLE_RATE = 48000
54: 
55: JANCTION_GPU_SECONDS_PER_FRAME = 0.525
56: JANCTION_JPY_PER_GPU_SECOND = 0.1
57: JPY_PER_USD = 3.83 / 605  # measured: 605 JPY for 32 x 360 frames
58: KIE_BILLED_SECONDS_PER_TASK = 30
59: KIE_CREDITS_PER_SECOND = 2.4  # seedance-2-mini 480p with video reference
60: USD_PER_CREDIT = 0.005
61: KIE_TASK_CREDITS = KIE_BILLED_SECONDS_PER_TASK * KIE_CREDITS_PER_SECOND  # 72
62: TTS_USD_PER_CREDIT = 0.0002  # ElevenLabs Starter: $6 / 30,000 credits
63: TTS_ATTEMPT_FACTOR = 2  # initial request plus one permitted regeneration per chunk
64: UPLOAD_TTL_SECONDS = 24 * 3600
65: UPLOAD_SAFETY_SECONDS = 3600
66: RETRY_RESERVE_FRACTION = 0.10
67: MIN_FREE_BYTES = 2 * 1024 ** 3
68: ENV_FILE = Path(__file__).resolve().parents[2] / ".env"
69: 
70: SHOT_ID = re.compile(r"[A-Za-z0-9_-]{1,32}")
71: WINDOWS_RESERVED = {
72:     "CON", "PRN", "AUX", "NUL",
73:     *(f"COM{i}" for i in range(1, 10)),
74:     *(f"LPT{i}" for i in range(1, 10)),
75: }
76: 
77: ELEVEN_TTS = "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
78: ELEVEN_SUBSCRIPTION = "https://api.elevenlabs.io/v1/user/subscription"


series   : business-collapse-short-001
segments : 6
chars    : 1244
seconds  : 15
music    : 
budget   : 20

series   : business-collapse-001
segments : 32
chars    : 6492
seconds  : 15
music    : 
budget   : 20




hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 6688ms:
dashboard/src/main.rs:79:fn safe_run_path(pipeline_root: &Path, out: &str, slug: &str) -> Result<PathBuf, String> {
dashboard/src/main.rs:126:fn require_cockpit(headers: &HeaderMap) -> Result<(), (StatusCode, String)> {
dashboard/src/main.rs:814:        safe_run_path(&pipeline_dir(&state.root), &format!("runs/{id}/{run}"), id).map_err(bad)?;
dashboard/src/main.rs:914:    require_cockpit(&headers)?;
dashboard/src/main.rs:945:    require_cockpit(&headers)?;
dashboard/src/main.rs:974:    require_cockpit(&headers)?;
dashboard/src/main.rs:1037:    require_cockpit(&headers)?;
dashboard/src/main.rs:1068:    safe_run_path(&pipeline_dir(&state.root), &out, id).map_err(bad)?;
dashboard/src/main.rs:1364:        assert!(safe_run_path(root, "runs/demo/2026-12-06-a", "demo").is_ok());
dashboard/src/main.rs:1373:                safe_run_path(root, bad, "demo").is_err(),
dashboard/src/main.rs:1489:        assert!(require_cockpit(&headers).is_err());
dashboard/src/main.rs:1491:        assert!(require_cockpit(&headers).is_ok());
docs\AGENT-CONFIG-AUDIT-2026-11-30.md:156:Rollback is `git revert <migration-commit>` (history-preserving) or
docs\AGENT-CONFIG-AUDIT-2026-11-30.md:158:rewrite history after push.
docs\AGENT-CONFIG-AUDIT-2026-11-30.md:183:   untouched. Verify no secret path matches an allow rule before committing.
docs\AGENT-CONFIG-AUDIT-2026-11-30.md:290:`api_key`/`secret`/`token`/`password` assignments, `Bearer` values, and `xi-api-key`. Zero real
docs\AGENT-CONFIG-AUDIT-2026-11-30.md:303:- **Deeper secret deny paths**: `Read(./**/.env)`, `Read(./**/.env.*)`, plus a deny on
docs\AUDIT-REPORT.md:210:- The KIE credit history, ElevenLabs usage history and JANCTION job list for run 2026-12-06-a, compared line by line with its `ledger.json`.
docs\AUDIT-2026-11-27.md:120:### R10 — No observability, no history **[C]**
docs\AUDIT-2026-11-27.md:121:No Error Trigger workflow. `n8n_data/database.sqlite` is gitignored, so execution history and
docs\AUDIT-2026-11-27.md:206:2. Execution history: `n8n_data/database.sqlite` is gitignored — export `execution_entity` for
10:  -> Seedance 2.5 reference-video render
102:hash), `ledger.json` (reservations and actuals), `uploads.json` (KIE reference URLs with
130:| `references` | Optional list of `{name, role, kind, url, rights}` reference assets |
145:spec cannot turn KIE into an SSRF proxy. Image references are passed as
146:`reference_image_urls`; audio references as `reference_audio_urls`. Keep the list small:
148:playlist research. The playblast itself stays the single video reference.
158:  frames, references, and output paths
161:- `runs/<name>/run.json` - shot manifest, spec path, reference video URL, KIE task ID, credits
170:- Keep references to the approved character sheet, location, and prop. The playblast is the
171:  only video reference; do not add a second video reference unless the shot needs it.
180:- KIE Seedance 2.5 reference-video pricing is the "with video input" rate and bills input plus
186:- KIE reference videos must total 30 seconds or less.
pipelines/blender_kie/tests\test_long_pipeline.py:533:    def test_approved_music_is_hash_checked(self):
pipelines/blender_kie/tests\test_long_pipeline.py:625:    def test_checking_report_does_not_promote_the_candidate_hash(self):

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'renders|frames|output|remote|offline|no local' .claude/rules/blender-kie.md pipelines/blender_kie/forma_preview.py | Select-Object -First 18; rg -n 'KIE|seedance-2-mini|reference' docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md | Select-Object -First 15" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p=Get-Content pipelines/blender_kie/long_pipeline.py; foreach($i in @(763..786 + 958..975 + 1956..1975)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }; rg -n '"'\"name\"|\"type\"' workflows/FFPmeg_practice.json | Select-Object -First 12" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 exited 1 in 1449ms:
763: def make_card(dst, color_hex, frames=CARD_FRAMES, text=None, accent=None):
764:     if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(color_hex)):
765:         raise ValueError("card colour must be #rrggbb")
766:     binary = os.environ.get("FFRAMES_CARD_BIN")
767:     if binary and text:
768:         if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(accent)):
769:             accent = color_hex
770:         _run([
771:             binary, "render", "--output", str(dst), "--title", text,
772:             "--ground", color_hex, "--accent", accent,
773:         ])
774:     else:
775:         color = "0x" + color_hex.lstrip("#")
776:         _run([
777:             "ffmpeg", "-y", "-loglevel", "error",
778:             "-f", "lavfi", "-i",
779:             f"color=c={color}:s={WIDTH}x{HEIGHT}:r={FPS}:d={frames / FPS}",
780:             "-frames:v", str(frames), "-c:v", "libx264", "-pix_fmt", "yuv420p",
781:             "-r", str(FPS), str(dst),
782:         ])
783:     probe = ffprobe(dst)
784:     if probe["frames"] != frames:
785:         raise ValueError(f"{dst}: card has {probe['frames']} frames, expected {frames}")
786:     return dst
958: def resolved_voice_id(series):
959:     """Configured id, or the env id that replaces the placeholder â€” never a guess.
960: 
961:     The env fallback applies to the placeholder only; a blank or non-string
962:     configured value is an error even when ELEVENLABS_VOICE_ID is set.
963:     """
964:     voice_id = series_voice_id(series)
965:     if voice_id and voice_id != "REPLACE_ME":
966:         return voice_id
967:     if voice_id == "REPLACE_ME":
968:         env_id = _voice_env_id()
969:         if env_id:
970:             return env_id
971:         raise SystemExit(
972:             "voice.voice_id is REPLACE_ME and ELEVENLABS_VOICE_ID is not set")
973:     raise SystemExit("voice.voice_id is empty; validation must reject this series")
974: 
975: 
1956: def check_run(run_dir, allow_candidate=False, segments_range=(SEGMENTS, SEGMENTS)):
1957:     run_dir = Path(run_dir)
1958:     series, approval = load_run(run_dir, segments_range=segments_range)
1959:     count = len(series["segments"])
1960:     errors = []
1961:     ledger = _read_json(run_dir / "ledger.json")
1962:     report = _read_json(run_dir / "long-run.json") or {}
1963:     status = report.get("status")
1964:     candidate = allow_candidate and status == "checking"
1965:     if status != "completed" and not candidate:
1966:         errors.append("run is not marked completed: " + str(status))
1967:     errors.extend("unknown submission: " + entry["key"]
1968:                   for entry in blocking_entries(ledger, "tts")
1969:                            + blocking_entries(ledger, "kie"))
1970: 
1971:     for ordinal in range(1, count + 1):
1972:         previz = _previz_path(run_dir, ordinal)
1973:         if not previz_ok(previz):
1974:             errors.append(f"previz {ordinal:02d} missing or outside 360 frames 480x854 24 fps")
1975:         clip = _clip_path(run_dir, ordinal)
5:  "name": "FFPmeg_practice",
13:      "name": "When clicking \"Execute Workflow\"",
14:      "type": "n8n-nodes-base.manualTrigger",
15:      "typeVersion": 1,
26:      "name": "Define Task IDs",
27:      "type": "n8n-nodes-base.code",
28:      "typeVersion": 2,
43:              "name": "taskId",
51:      "name": "Get Task Info (Kie.ai)",
52:      "type": "n8n-nodes-base.httpRequest",
53:      "typeVersion": 4.2,
62:          "name": "Kie AI"

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 2395ms:
.claude/rules/blender-kie.md:8:- Run the offline proof before any paid work:
pipelines/blender_kie/forma_preview.py:4:build_scene.py into Forma-Pipe, renders a still 4-view PNG (zero GPU), and
pipelines/blender_kie/forma_preview.py:90:    result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
6:where a 15 s bpy blockout MP4 is sent as the reference video and a final clip
12:- 14 models described from reported Oct-Dec 2026 prices (KIE price card, fal,
16:  - `ref_video` (noul): does the model accept an uploaded video as a reference
29:| PASS | 3.00 | 0.36 | 0.93 | Seedance 2 Mini (KIE, current) |
31:| PASS | 3.00 | 0.57 | 0.88 | Seedance 2.0 Mini (KIE) |
33:| PASS | 1.73 | 1.50 | 0.95 | Hailuo H3 reference-to-video |
36:| PASS | 1.01 | 2.14 | 0.96 | Kling 4 reference-to-video |
45:cannot consume the blockout reference video without redesigning previz.
49:Keep `bytedance/seedance-2-mini` 480p at $0.36 per 15 s clip. It is the cheapest
50:model that accepts a video reference.
54:- Seedance 2.0 Mini is +$0.21 per clip. Same KIE provider; cheapest real quality
60:- Prices are reported Oct-Dec 2026 and KIE reprices often. Re-verify on
63:  video-reference support; "not stated" is treated as not supported.
66:- Billing nuance: KIE bills reference input plus output seconds, so Seedance 2
78:- KIE pricing: https://kie.ai/pricing,

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
codex
VERDICT: REVISE

1. **P0 — Phase 1 can admit requests that the selected model cannot render, and its billing rules conflict.** F-23 identifies a model-blind `4–30` check in `kie_payload`. The short and long series paths currently pin Seedance 2 Mini to 15 seconds. The standalone `pipeline.py` path already accepts variable duration and an explicit Mini model, so the gap exists there today. The upstream Mini `4–15 s` limit is reported from a search extract. R-06 cites a `seedance-2-fast` page for the separate Seedance 2.5 `4–30 s` claim. P1-3 nevertheless proposes a `4–30` clamp, says billing per task stays fixed, and requires per-shot billed seconds in the same row. **Required change.** Establish exact-model constraints for output duration and reference count and duration, validate before uploads or other spend, and reject unsupported values explicitly. Use one documented quote calculation for plan, preflight, and reservation, including billable reference input and retry allowance. Test 4, 15, and 16 seconds for Mini under the documented provisional contract, the standalone path, and both v1 fixture prices. Keep variable-duration paid execution gated until those tests pass. [KIE payload](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/pipeline.py:59) · [Series validation](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:181) · [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:47)

2. **P0 — The audit overstates the spend guarantees, and the adapter plan has no acceptance gate for preserving them.** `pipeline.py` can submit JANCTION and KIE work outside the series ledger. In the series path, unknown checks are stage-scoped, JANCTION can replay an open intent using its idempotency key, and KIE can poll an intent with a saved task ID. The reservation checks the ceiling before submission, while `commit` can record a higher actual charge. A resumed terminal failure on KIE attempt two can also stay in `intent` and be polled repeatedly. P4-1’s payload golden test exercises none of those behaviors. **Required change.** Scope the audit to the series entry points and record these exceptions. Before any new paid adapter, reference generator, evaluator, or repair path is reachable, specify shared preflight and ledger behavior, provider-specific idempotency and terminal-state semantics, and how overages and unknown charges are handled. Require tests across process death before and after the provider ID is saved, cancellation, charged terminal failure, low balance, exhausted retries, and concurrent resume. Preserve the existing preflight-before-approval order. [Standalone submit path](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/pipeline.py:262) · [Ledger settlement](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:570) · [KIE retry recovery](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1728)

3. **P0 — The new approval and repair contracts can lose the connection between what was authorized and what gets produced.** The current content gate is conditional. A missing `REVIEW.md` skips it, and missing recorded digests can be replaced with current file hashes. `plan_sha256` hashes a Markdown plan. Resume verifies the series snapshot and captured music, while some execution choices still resolve at runtime, including the placeholder voice ID. P1-4 adds an IR digest without specifying which inputs the operator authorizes. P5-3 and P5-4 add human approval and regeneration over a clip recorder that deliberately refuses to replace accepted bytes. **Required change.** Define versioned approval and resume contracts before introducing v2 submissions. Bind approved review digests, the compiled IR, reference versions, resolved provider/model and configuration, and the approved quote and budget. Keep legacy runs readable with their original operation IDs and an explicit compatibility path. Bind per-shot approval to the exact candidate and its inputs. Keep regeneration attempts and receipts append-only, invalidate dependent output and final approval on promotion, and test tampering and interrupted promotion. [Review binding](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:373) · [Snapshot and approval](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:444) · [Clip record](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1614)

4. **P1 — The dependency graph cannot pass its own exit gates.** Phase 3 requires P4-1 and P4-2 before it can generate or bind references. P4-4 requires benchmark evidence, while P6-3 and benchmark arm E require P4-4. P1-3 promises assembly integration before P5-5 delivers it. P2’s six-shot exit gate also lacks a clearly identified offline execution route and visual acceptance test. **Required change.** Publish an acyclic task graph. Move the provider and compiler contracts ahead of reference integration, separate a mock alternative adapter from live qualification, and make each benchmark arm depend only on the capabilities it measures. Keep mixed durations at the schema and planning level until normalization, assembly, checking, and resume work together. Give P2 a concrete offline fixture and distinguish generated-script checks from visual render evidence. [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:45)

5. **P1 — The mission acceptance criteria stop at schema fields, prompt strings, and mocked scores.** P2 tests a small geometry and action library, but does not show that the six shots express their distinct scenes, blocking, lighting, and composition. P3 generates character sheets and location plates without a prop workflow or a test of identity preservation in generated media. P4 supplies a video protocol while TTS validation and preflight still require ElevenLabs and reference transport is built around KIE. P5 tests recorded evaluator responses without calibrating against human judgments or defining how continuity and episode-level narrative failures are reviewed. **Required change.** Map each mission requirement to an executable acceptance case. Include one mixed-duration sequence with timed camera, action, transition, and audio cues. Demonstrate versioned character, location, and prop reuse through a provider payload and resulting media. Either include swappable video, image, and TTS paths in the release criteria or state which remain vendor-bound. For semantic QA, require human-labeled examples, evaluator provenance and confidence handling, and a review that can catch failures across adjacent shots. [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:52) · [Provider preflight](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2191)

6. **P1 — Dashboard and n8n acceptance omits the operational failure cases.** F-14 establishes that the nine checked-in workflow JSON files lack a cinematic invocation. Existing workflows already use command execution, so it does not establish that n8n cannot invoke the pipeline. P6-2 proves a planning call only, and the proposed approval flag has no specified binding to a reviewed plan, budget, or durable run identity. P6-1 adds media and repair controls without a media-access contract or tests for cancellation and recovery. The current dashboard cancels a local process tree, which provides no evidence of provider cancellation or settlement. **Required change.** Define the worker execution boundary, authenticated approval, durable request-to-run mapping, replay behavior, and status and reconciliation flow. Test duplicate deliveries and worker restarts with a fake provider. For the dashboard, test access to approved run artifacts, CLI parity, stale approvals, and cancellation followed by resume or reconciliation. [Existing n8n command node](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/workflows/FFPmeg_practice.json:125) · [Dashboard cancellation](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/dashboard/src/main.rs:909) · [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:102)

7. **P1 — The benchmark cannot isolate the effects it claims to measure.** A versus B changes scene construction, renderer, and local versus cloud execution. Arm C has a one-shot prototype as its prerequisite, while the benchmark fixture spans six shots. Arm A can produce a local previz with dependencies already installed. A cold `npx` invocation can fetch the package, and final-video quality and provider-receipt metrics require paid generation. **Required change.** Define paired comparisons that hold the other inputs constant, with separate previz-only and end-to-end protocols. Pin reference assets, audio, output settings, and retry policy. Specify repetitions or report single-run uncertainty, define how reviewer disagreements are handled, and record costs per accepted finished second including failed attempts. Make offline dependency provisioning explicit. [Benchmark methodology](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:111) · [Sculta invocation](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/sculta_previz.py:66)

8. **P1 — The scorecard adds correctly, but its precision exceeds its evidence.** The weights total 100 and the listed contributions total 46.75. That total includes provisional points for blocked output dimensions, assigns exact scores without scoring anchors, and uses dry-run estimates as evidence of cost efficiency. The claimed 81.5% safety, integrity, and recovery subtotal has no reproducible grouping. The 92 for financial safety misses the limitations in findings 2 and 3. **Required change.** Publish observable scoring anchors and a mission-based rationale for each weight, including how cinematic quality, scene fidelity, and character consistency avoid double-counting. Report inspected capability and measured output separately, show assessed weight, and leave the mission total pending until the evidence exists. Treat spend safety, content approval, integrity, and recovery as release gates independent of the weighted score. [Scorecard](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/SCORECARD-2026-12-10.md:3)

9. **P1 — The research register assigns verification language to evidence it cannot reproduce.** It says every external verdict rests on search extracts. R-02 and R-03 give firm capability and tariff claims, and R-08 extrapolates a single 45-second 1080p price to 25 seconds without establishing a linear tariff. R-04 mixes a vendor-hosted arena snapshot with claims about acting, video-to-video performance, and 4K. In the local contract table, the ElevenLabs subscription endpoint provides tier and quota. The separate TTS request is where the documented 402 occurred. **Required change.** Record the exact source passage or preserved extract, capture date, model ID, mode, and plan for each decision-relevant claim. Describe vendor-reported capabilities as such, make the credit discrepancy conditional on the tariff assumption, and distinguish provider specifications from empirical results. Mark production limits, billing, and routing as unresolved where the evidence is incomplete. This review used local evidence only. [Research register](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/RESEARCH-REGISTER-2026-12-10.md:3) · [ElevenLabs client](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:920) · [402 record](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/tasks/DASHBOARD-SHORT/claude-codex.md:628)

10. **P2 — Several audit rows overreach their citations or describe stale state.** F-01/F-02/F-04 describe the Blender template, with a fixed `TRACK_TO` target and no animated subject tracking. F-03’s still-image crop moves have no depth-dependent parallax. F-05/F-20 apply to the series paths, while the standalone builder accepts configurable duration. F-06 overlooks existing reference metadata and the hash/expiry cache for previz uploads. F-07 cites the wrong lines for the suffix, which is appended in `kie_payload`. F-12 identifies two decoding sites but misses others in Sculta and Forma, and the cited calls alone do not identify which produced the recorded exception. F-17 overlooks `negative_prompt` and series-level music. F-11’s 84-test claim is stale against the current README. F-18 should distinguish the documented short-episode stop and historical provider blockers from a repository-wide claim about all past runs. **Required change.** Correct those rows and their downstream plan tasks. Cite the applicable execution path, date historical observations, and identify coverage gaps explicitly. I independently recalculated the two fixture estimates and frame totals from the checked-in JSON and source constants. The sandbox denied the Python launch, so the reported test counts and CLI outputs remain prior-run evidence. [Audit register](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:81) · [Scene builder](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/build_scene.py:178) · [Upload binding](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:671) · [README test count](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/README.md:101)


2026-12-10T21:20:13.163548Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=node_repl tool="turn_ended"
2026-12-10T21:20:13.163664Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=node_repl tool="turn_ended"
2026-12-10T21:20:13.164074Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=cua_repl (environment local) tool="turn_ended"
hook: Stop
hook: Stop
hook: Stop
hook: Stop
hook: Stop
hook: Stop
hook: Stop
hook: Stop
hook: Stop Completed
hook: Stop Completed
hook: Stop Completed
hook: Stop Completed
hook: Stop Failed
hook: Stop Completed
hook: Stop Completed
hook: Stop Failed
tokens used
114,011
VERDICT: REVISE

1. **P0 — Phase 1 can admit requests that the selected model cannot render, and its billing rules conflict.** F-23 identifies a model-blind `4–30` check in `kie_payload`. The short and long series paths currently pin Seedance 2 Mini to 15 seconds. The standalone `pipeline.py` path already accepts variable duration and an explicit Mini model, so the gap exists there today. The upstream Mini `4–15 s` limit is reported from a search extract. R-06 cites a `seedance-2-fast` page for the separate Seedance 2.5 `4–30 s` claim. P1-3 nevertheless proposes a `4–30` clamp, says billing per task stays fixed, and requires per-shot billed seconds in the same row. **Required change.** Establish exact-model constraints for output duration and reference count and duration, validate before uploads or other spend, and reject unsupported values explicitly. Use one documented quote calculation for plan, preflight, and reservation, including billable reference input and retry allowance. Test 4, 15, and 16 seconds for Mini under the documented provisional contract, the standalone path, and both v1 fixture prices. Keep variable-duration paid execution gated until those tests pass. [KIE payload](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/pipeline.py:59) · [Series validation](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:181) · [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:47)

2. **P0 — The audit overstates the spend guarantees, and the adapter plan has no acceptance gate for preserving them.** `pipeline.py` can submit JANCTION and KIE work outside the series ledger. In the series path, unknown checks are stage-scoped, JANCTION can replay an open intent using its idempotency key, and KIE can poll an intent with a saved task ID. The reservation checks the ceiling before submission, while `commit` can record a higher actual charge. A resumed terminal failure on KIE attempt two can also stay in `intent` and be polled repeatedly. P4-1’s payload golden test exercises none of those behaviors. **Required change.** Scope the audit to the series entry points and record these exceptions. Before any new paid adapter, reference generator, evaluator, or repair path is reachable, specify shared preflight and ledger behavior, provider-specific idempotency and terminal-state semantics, and how overages and unknown charges are handled. Require tests across process death before and after the provider ID is saved, cancellation, charged terminal failure, low balance, exhausted retries, and concurrent resume. Preserve the existing preflight-before-approval order. [Standalone submit path](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/pipeline.py:262) · [Ledger settlement](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:570) · [KIE retry recovery](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1728)

3. **P0 — The new approval and repair contracts can lose the connection between what was authorized and what gets produced.** The current content gate is conditional. A missing `REVIEW.md` skips it, and missing recorded digests can be replaced with current file hashes. `plan_sha256` hashes a Markdown plan. Resume verifies the series snapshot and captured music, while some execution choices still resolve at runtime, including the placeholder voice ID. P1-4 adds an IR digest without specifying which inputs the operator authorizes. P5-3 and P5-4 add human approval and regeneration over a clip recorder that deliberately refuses to replace accepted bytes. **Required change.** Define versioned approval and resume contracts before introducing v2 submissions. Bind approved review digests, the compiled IR, reference versions, resolved provider/model and configuration, and the approved quote and budget. Keep legacy runs readable with their original operation IDs and an explicit compatibility path. Bind per-shot approval to the exact candidate and its inputs. Keep regeneration attempts and receipts append-only, invalidate dependent output and final approval on promotion, and test tampering and interrupted promotion. [Review binding](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:373) · [Snapshot and approval](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:444) · [Clip record](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1614)

4. **P1 — The dependency graph cannot pass its own exit gates.** Phase 3 requires P4-1 and P4-2 before it can generate or bind references. P4-4 requires benchmark evidence, while P6-3 and benchmark arm E require P4-4. P1-3 promises assembly integration before P5-5 delivers it. P2’s six-shot exit gate also lacks a clearly identified offline execution route and visual acceptance test. **Required change.** Publish an acyclic task graph. Move the provider and compiler contracts ahead of reference integration, separate a mock alternative adapter from live qualification, and make each benchmark arm depend only on the capabilities it measures. Keep mixed durations at the schema and planning level until normalization, assembly, checking, and resume work together. Give P2 a concrete offline fixture and distinguish generated-script checks from visual render evidence. [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:45)

5. **P1 — The mission acceptance criteria stop at schema fields, prompt strings, and mocked scores.** P2 tests a small geometry and action library, but does not show that the six shots express their distinct scenes, blocking, lighting, and composition. P3 generates character sheets and location plates without a prop workflow or a test of identity preservation in generated media. P4 supplies a video protocol while TTS validation and preflight still require ElevenLabs and reference transport is built around KIE. P5 tests recorded evaluator responses without calibrating against human judgments or defining how continuity and episode-level narrative failures are reviewed. **Required change.** Map each mission requirement to an executable acceptance case. Include one mixed-duration sequence with timed camera, action, transition, and audio cues. Demonstrate versioned character, location, and prop reuse through a provider payload and resulting media. Either include swappable video, image, and TTS paths in the release criteria or state which remain vendor-bound. For semantic QA, require human-labeled examples, evaluator provenance and confidence handling, and a review that can catch failures across adjacent shots. [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:52) · [Provider preflight](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2191)

6. **P1 — Dashboard and n8n acceptance omits the operational failure cases.** F-14 establishes that the nine checked-in workflow JSON files lack a cinematic invocation. Existing workflows already use command execution, so it does not establish that n8n cannot invoke the pipeline. P6-2 proves a planning call only, and the proposed approval flag has no specified binding to a reviewed plan, budget, or durable run identity. P6-1 adds media and repair controls without a media-access contract or tests for cancellation and recovery. The current dashboard cancels a local process tree, which provides no evidence of provider cancellation or settlement. **Required change.** Define the worker execution boundary, authenticated approval, durable request-to-run mapping, replay behavior, and status and reconciliation flow. Test duplicate deliveries and worker restarts with a fake provider. For the dashboard, test access to approved run artifacts, CLI parity, stale approvals, and cancellation followed by resume or reconciliation. [Existing n8n command node](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/workflows/FFPmeg_practice.json:125) · [Dashboard cancellation](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/dashboard/src/main.rs:909) · [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:102)

7. **P1 — The benchmark cannot isolate the effects it claims to measure.** A versus B changes scene construction, renderer, and local versus cloud execution. Arm C has a one-shot prototype as its prerequisite, while the benchmark fixture spans six shots. Arm A can produce a local previz with dependencies already installed. A cold `npx` invocation can fetch the package, and final-video quality and provider-receipt metrics require paid generation. **Required change.** Define paired comparisons that hold the other inputs constant, with separate previz-only and end-to-end protocols. Pin reference assets, audio, output settings, and retry policy. Specify repetitions or report single-run uncertainty, define how reviewer disagreements are handled, and record costs per accepted finished second including failed attempts. Make offline dependency provisioning explicit. [Benchmark methodology](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:111) · [Sculta invocation](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/sculta_previz.py:66)

8. **P1 — The scorecard adds correctly, but its precision exceeds its evidence.** The weights total 100 and the listed contributions total 46.75. That total includes provisional points for blocked output dimensions, assigns exact scores without scoring anchors, and uses dry-run estimates as evidence of cost efficiency. The claimed 81.5% safety, integrity, and recovery subtotal has no reproducible grouping. The 92 for financial safety misses the limitations in findings 2 and 3. **Required change.** Publish observable scoring anchors and a mission-based rationale for each weight, including how cinematic quality, scene fidelity, and character consistency avoid double-counting. Report inspected capability and measured output separately, show assessed weight, and leave the mission total pending until the evidence exists. Treat spend safety, content approval, integrity, and recovery as release gates independent of the weighted score. [Scorecard](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/SCORECARD-2026-12-10.md:3)

9. **P1 — The research register assigns verification language to evidence it cannot reproduce.** It says every external verdict rests on search extracts. R-02 and R-03 give firm capability and tariff claims, and R-08 extrapolates a single 45-second 1080p price to 25 seconds without establishing a linear tariff. R-04 mixes a vendor-hosted arena snapshot with claims about acting, video-to-video performance, and 4K. In the local contract table, the ElevenLabs subscription endpoint provides tier and quota. The separate TTS request is where the documented 402 occurred. **Required change.** Record the exact source passage or preserved extract, capture date, model ID, mode, and plan for each decision-relevant claim. Describe vendor-reported capabilities as such, make the credit discrepancy conditional on the tariff assumption, and distinguish provider specifications from empirical results. Mark production limits, billing, and routing as unresolved where the evidence is incomplete. This review used local evidence only. [Research register](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/RESEARCH-REGISTER-2026-12-10.md:3) · [ElevenLabs client](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:920) · [402 record](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/tasks/DASHBOARD-SHORT/claude-codex.md:628)

10. **P2 — Several audit rows overreach their citations or describe stale state.** F-01/F-02/F-04 describe the Blender template, with a fixed `TRACK_TO` target and no animated subject tracking. F-03’s still-image crop moves have no depth-dependent parallax. F-05/F-20 apply to the series paths, while the standalone builder accepts configurable duration. F-06 overlooks existing reference metadata and the hash/expiry cache for previz uploads. F-07 cites the wrong lines for the suffix, which is appended in `kie_payload`. F-12 identifies two decoding sites but misses others in Sculta and Forma, and the cited calls alone do not identify which produced the recorded exception. F-17 overlooks `negative_prompt` and series-level music. F-11’s 84-test claim is stale against the current README. F-18 should distinguish the documented short-episode stop and historical provider blockers from a repository-wide claim about all past runs. **Required change.** Correct those rows and their downstream plan tasks. Cite the applicable execution path, date historical observations, and identify coverage gaps explicitly. I independently recalculated the two fixture estimates and frame totals from the checked-in JSON and source constants. The sandbox denied the Python launch, so the reported test counts and CLI outputs remain prior-run evidence. [Audit register](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:81) · [Scene builder](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/build_scene.py:178) · [Upload binding](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:671) · [README test count](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/README.md:101)


