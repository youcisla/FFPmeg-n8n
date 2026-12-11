Reading additional input from stdin...
2026-12-10T23:38:36.290333Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.cc-switch\skills\skill-distill\templates\student-skill\SKILL.md: invalid YAML: name: invalid type: map, expected a string at line 1 column 7
2026-12-10T23:38:36.290436Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.agents\skills\skill-distill\templates\student-skill\SKILL.md: invalid YAML: name: invalid type: map, expected a string at line 1 column 7
2026-12-10T23:38:36.290450Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.codex\plugins\cache\claude-plugins-official\windsor-ai\1.0.0\skills\business-data\SKILL.md: missing field `description`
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
session id: 01a26252-6a16-7980-937d-fb6b7441cf16
--------
user
Independent review round 4 of Phase 1 P1-0/P0-5. Read-only; no providers; no edits.

Close round-3 findings:
1. submit quotes for spend (and probes duration) before the payload upload; terminal-poll retry cannot reach upload unqualified.
2. pending_work counts remaining attempts (2 fresh, 1 after first failure, 0 after exhaustion) and returns kie_credits; preflight uses it.
3. Settlement fallback uses the attempt's recorded reservation.
4. Exact-pair test uses a valid 14 s request against a 15 s qualification.

Check only for residual blockers: spend without qualification; resume abort after preflight; estimate drift; trivially passing tests.

Local evidence: 154 tests OK; .41 and 6.65 unchanged.

End with 'VERDICT: APPROVED' or 'VERDICT: REVISE', findings if any.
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
2026-12-10T23:38:38.316776Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.exa.ai/.well-known/oauth-protected-resource/mcp\", scope=\"mcp:tools\"" })
2026-12-10T23:38:38.316959Z  WARN codex_mcp_startup: MCP server unavailable server_name="exa" reason="authentication required; sign in to the MCP server"
2026-12-10T23:38:38.368038Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer scope=\"create delete\", resource_metadata=\"https://mcp.windsor.ai/.well-known/oauth-protected-resource\"" })
2026-12-10T23:38:38.368173Z  WARN codex_mcp_startup: MCP server unavailable server_name="windsor-ai" reason="authentication required; sign in to the MCP server"
2026-12-10T23:38:38.529065Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-agentos" reason="startup still pending; omitted from this turn"
2026-12-10T23:38:38.529119Z  WARN codex_mcp_startup: MCP server unavailable server_name="postman-mcp" reason="startup still pending; omitted from this turn"
2026-12-10T23:38:38.529126Z  WARN codex_mcp_startup: MCP server unavailable server_name="composio" reason="startup still pending; omitted from this turn"
2026-12-10T23:38:38.529135Z  WARN codex_mcp_startup: MCP server unavailable server_name="vercel" reason="startup still pending; omitted from this turn"
2026-12-10T23:38:38.529193Z  WARN codex_mcp_startup: MCP server unavailable server_name="huggingface-skills" reason="startup still pending; omitted from this turn"
2026-12-10T23:38:38.537181Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-dev" reason="startup still pending; omitted from this turn"
2026-12-10T23:38:38.537235Z  WARN codex_mcp_startup: MCP server unavailable server_name="context7" reason="startup still pending; omitted from this turn"
2026-12-10T23:38:38.537243Z  WARN codex_mcp_startup: MCP server unavailable server_name="atlassian" reason="startup still pending; omitted from this turn"
2026-12-10T23:38:38.551967Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.postman.com/.well-known/oauth-protected-resource/mcp\"" })
2026-12-10T23:38:38.586855Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.airwallex.com/.well-known/oauth-protected-resource/mcp/\"" })
2026-12-10T23:38:38.953836Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.sandbox.airwallex.com/.well-known/oauth-protected-resource/developer/\"" })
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
warning: Codex could not update marketplace `astryx`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-Gnz1Ky\checkout'...
fatal: early EOF
warning: Codex could not update marketplace `hyperframes`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-celo9E\checkout'...
fatal: early EOF
warning: Codex could not update marketplace `impeccable`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-KMDB60\checkout'...
fatal: early EOF
warning: Codex could not update marketplace `ruflo`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-zMxs51\checkout'...
fatal: early EOF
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
I’ll use the verify-first skill to trace the four fixes in the current checkout and check for the specified residual blockers. The review will stay read-only and use offline evidence.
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
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'FFPmeg-n8n|P1-0|P0-5' C:/Users/Y.CHEHBOUB/.codex/memories/MEMORY.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content -LiteralPath 'C:/Users/Y.CHEHBOUB/.codex/plugins/cache/agent-foundry/agent-foundry/0.6.0/skills/core/verify-first/SKILL.md'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "git status --short --branch
 git log -8 --oneline
 rg --files -g '*claude-codex.md' -g '*P1-0*' -g '*P0-5*' -g '*ticket-collaboration*' -g 'AGENTS.md'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 1111ms:
122:# Task Group: FFPmeg-n8n Blender-KIE 8-minute video pipeline review
124:applies_to: cwd=C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n; reuse_rule=Findings describe reviewed HEAD 6aa999ca5c1f67b8d6bbbc94705743175f96ff10 in November 2026; recheck current source and review history before assuming they remain open.
130:- rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md (cwd=\\?\C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n, rollout_path=C:\Users\Y.CHEHBOUB\.codex\sessions\2026\11\28\rollout-2026-11-28T03-30-41-01a21ffd-8f7a-7753-aef9-f71280916590.jsonl, updated_at=2026-11-29T00:23:30+00:00, thread_id=01a21ffd-8f7a-7753-aef9-f71280916590)
140:- rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md (cwd=\\?\C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n, rollout_path=C:\Users\Y.CHEHBOUB\.codex\sessions\2026\11\28\rollout-2026-11-28T03-30-41-01a21ffd-8f7a-7753-aef9-f71280916590.jsonl, updated_at=2026-11-29T00:23:30+00:00, thread_id=01a21ffd-8f7a-7753-aef9-f71280916590)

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
 succeeded in 1560ms:
---
name: verify-first
description: 'Every assertion about the codebase, product, or market is a hypothesis.
  Verify it against live sources before committing to action. The master discipline:
  verify first, act second. Apply before committing to any claim.'
version: 0.1.0
license: MIT
author: Agent Foundry Contributors
source: local
status: active
---

# Verify First

Every assertion is a hypothesis. Verify before committing.

## When to Use

Always active. This is the meta-discipline that governs all work.


- Always. This is the foundation.
- Especially: when inheriting work from another agent or audit
- When the user says "the code does X"
- When a plan depends on an assumption about the system

## Procedure

### 1 â€” Tag every input as a hypothesis

Before accepting anything as fact, mentally tag it:
- Untested assumption (brief says X)
- Verified fact (I checked: X is true)
- Stale truth (was X, now Y)

### 2 â€” Triangle verification

For any important claim, verify from at least 2 independent sources:

```
Claim: "The Stripe account is ready for billing"
- Source 1: Stripe MCP (products list â†’ 0 products)
- Source 2: Code search (VITE_BILLING unset, test key only)
- Conclusion: âŒ wrong â€” wrong account entirely
```

Best sources to triangulate:
1. Live DB query (what's actually stored)
2. Live API call (what the server actually does)
3. Source code (what the repo says)
4. Browser (what users actually see)
5. Git log (when was it last changed)

### 3 â€” Log and generalize

When you discover a new type of stale claim, add it to known-patterns so future sessions don't fall for the same trap.

## Composes With

- `re-verify-findings` â€” for audit/bug claim context
- `measure-first` â€” adds live data to the triangulation
- `read-before-build` â€” applies the same discipline to plan claims


## Anti-patterns

- Repeating a brief's claim without checking it this session.
- Trusting an agent's report that a file or row was written.
- Calling a compile a behavior check.
- Collapsing timeout, failure, and low score into one status.

## Verification Checklist

- [ ] Every important claim has a source and a verdict.
- [ ] Artifacts were re-read, not trusted from a report.
- [ ] Untouched files are byte-identical where claimed.
- [ ] Failure states are distinguished exactly.
- [ ] Unverifiable claims are reported as unverified.

## Verify the Artifact

- Verify the world, not the self-report: re-read the stored row, artifact, or response. An agent's claim that it wrote something is not evidence.
- Assert untouched files are byte-identical, not merely present.
- A guard only guards if the intended regression fails it. Introduce the regression once, watch the test go red, then revert.
- Preserve exact failure status: timeout, unparseable, call failure, and low score are four different facts.
- When two runs are compared, prove the confounders match: same config except the tested flag, same provider stub, no retries or preemption.

## Evidence Requirement

A verification claim needs a reference: a file path with line range, a command output chunk, or a stored execution id. A prose assertion is not evidence. If the reference cannot be produced, report the claim as unverified.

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
 succeeded in 11647ms:
git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
spelling of the name, or if a path was included, verify that the path is correct and try again.
At line:2 char:1
+ git status --short --branch
+ ~~~
    + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
 
git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
spelling of the name, or if a path was included, verify that the path is correct and try again.
At line:3 char:2
+  git log -8 --oneline
+  ~~~
    + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
 
AGENTS.md
tasks\DASHBOARD-SHORT\claude-codex.md
tasks\CINEMATIC-UPGRADE\claude-codex.md

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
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
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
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
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'pending_work|recorded reservation|exact_pair|P1-0|P0-5' pipelines docs tasks .claude" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 934ms:
tasks\CINEMATIC-UPGRADE\claude-codex.md:139:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\claude-codex.md:162:- B1: P0-5 ↔ P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\claude-codex.md:164:- B2: spend rule conflicts — P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\claude-codex.md:174:- P1-0 deps set to `none`; P0-5 keeps `P1-0` — cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\claude-codex.md:175:  hand: P1-0 → P0-5 → P1-1 … → P7-5.
tasks\CINEMATIC-UPGRADE\claude-codex.md:176:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\claude-codex.md:197:  - P0: P0-5's `--i-understand-no-ledger` escape hatch still allowed paid standalone submission
tasks\CINEMATIC-UPGRADE\claude-codex.md:205:- P0-5: standalone `pipeline.py` now refuses **all** paid submission until it uses the P3-1
tasks\CINEMATIC-UPGRADE\claude-codex.md:225:- Round-4 blockers **closed**: P0-5 fail-closed paid submission with no override and a
tasks\CINEMATIC-UPGRADE\claude-codex.md:282:Next owner: user — go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\claude-codex.md:320:Phase 0 is complete and reviewed. Next owner: user — go/no-go on Phase 1 (P1-0).
tasks\CINEMATIC-UPGRADE\claude-codex.md:324:## 2026-12-10 — Claude Code (Phase 1, P1-0 + P0-5)
tasks\CINEMATIC-UPGRADE\claude-codex.md:332:- Wiring: `estimate`, `pending_work`, `stage_clips` reservation and preflight credits all use
tasks\CINEMATIC-UPGRADE\claude-codex.md:337:- P0-5: `pipeline.main` refuses every non-dry-run invocation with exit code 3 and a message
tasks\CINEMATIC-UPGRADE\claude-codex.md:346:Next owner: Codex review of the P1-0/P0-5 change set.
tasks\CINEMATIC-UPGRADE\claude-codex.md:350:## 2026-12-11 — Codex (review of P1-0 / P0-5, round 1)
tasks\CINEMATIC-UPGRADE\claude-codex.md:380:Next owner: Codex round 2 on P1-0/P0-5.
tasks\CINEMATIC-UPGRADE\claude-codex.md:384:## 2026-12-11 — Codex (P1-0/P0-5 review, round 2)
tasks\CINEMATIC-UPGRADE\claude-codex.md:394:- `pending_work` now charges each pending KIE task `base + retry_allowance` in dollars; the
tasks\CINEMATIC-UPGRADE\claude-codex.md:407:Next owner: Codex round 3 on P1-0/P0-5.
tasks\CINEMATIC-UPGRADE\claude-codex.md:411:## 2026-12-11 — Codex (P1-0/P0-5 review, round 3)
tasks\CINEMATIC-UPGRADE\claude-codex.md:424:- `pending_work` counts remaining attempts per shot: fresh 2, first-attempt-failed 1,
tasks\CINEMATIC-UPGRADE\claude-codex.md:426:- Settlement fallback uses the attempt's recorded reservation (`entry["usd"]`), not the nominal
tasks\CINEMATIC-UPGRADE\claude-codex.md:433:Next owner: Codex round 4 on P1-0/P0-5.
pipelines\blender_kie\long_pipeline.py:2131:def pending_work(series, run_dir, provider=None):
pipelines\blender_kie\long_pipeline.py:2276:    pending = pending_work(series, run_dir, provider) if series else None
tasks\DASHBOARD-SHORT\claude-codex.md:622:  balance gate; `pending_work` ignores local previz. Default (janction) output stays
tasks\CINEMATIC-UPGRADE\codex-review-1.md:3907:pipelines/blender_kie/long_pipeline.py:2106:def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-1.md:4918:2106: def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-1.md:5046:2234:     pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-1.md:6660:622:  balance gate; `pending_work` ignores local previz. Default (janction) output stays
tasks\CINEMATIC-UPGRADE\codex-review-2.md:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-2.md:338:44:  `pending_work` and `reserve`; retry allowance and billable reference input are explicit
tasks\CINEMATIC-UPGRADE\codex-review-2.md:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-2.md:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-2.md:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-2.md:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-2.md:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-2.md:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-2.md:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-2.md:5470:3907:pipelines/blender_kie/long_pipeline.py:2106:def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-2.md:6481:4918:2106: def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-2.md:6609:5046:2234:     pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-2.md:8223:6660:622:  balance gate; `pending_work` ignores local previz. Default (janction) output stays
tasks\CINEMATIC-UPGRADE\codex-review-2.md:9466:pipelines/blender_kie/long_pipeline.py:2106:def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-2.md:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-2.md:9816:  `pending_work` and `reserve`; retry allowance and billable reference input are explicit
tasks\CINEMATIC-UPGRADE\codex-review-2.md:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-2.md:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-2.md:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-2.md:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-2.md:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-2.md:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-2.md:10756:2234:     pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-2.md:11043:622:  balance gate; `pending_work` ignores local previz. Default (janction) output stays
tasks\CINEMATIC-UPGRADE\codex-review-4.md:337:37:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-4.md:352:52:`preflight_report`, `pending_work` and `reserve` all call this one function.
tasks\CINEMATIC-UPGRADE\codex-review-4.md:359:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-4.md:375:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:381:81:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:382:82:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:384:84:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:434:134:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:436:136:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:515:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-4.md:557:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1231:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1254:- B1: P0-5 â†” P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1256:- B2: spend rule conflicts â€” P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1266:- P1-0 deps set to `none`; P0-5 keeps `P1-0` â€” cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1267:  hand: P1-0 â†’ P0-5 â†’ P1-1 â€¦ â†’ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1268:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1342:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1357:`preflight_report`, `pending_work` and `reserve` all call this one function.
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1364:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1380:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1386:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1387:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1389:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1439:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1441:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1520:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-4.md:1720:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command "rg -n 'def (render_command|main|create_task|cmd_approve|cmd_preflight|pending_work|reserve)|JANCTION|--max-yen|--dry-run' pipelines/blender_kie/pipeline.py; rg -n '"'^##|VERDICT|sha256'"' pipelines/blender_kie/series/business-collapse-short-001/REVIEW.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-4.md:2846:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3020:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3045:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3060:46:`preflight_report`, `pending_work` and `reserve` all call this one function.
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3067:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3082:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3088:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3089:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3091:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3132:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3134:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3210:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3855:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3869:338:44:  `pending_work` and `reserve`; retry allowance and billable reference input are explicit
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3890:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3891:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3893:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3914:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:3916:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:4029:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-4.md:5075:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:8493:5470:3907:pipelines/blender_kie/long_pipeline.py:2106:def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-4.md:9504:6481:4918:2106: def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-4.md:9632:6609:5046:2234:     pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-4.md:11246:8223:6660:622:  balance gate; `pending_work` ignores local previz. Default (janction) output stays
tasks\CINEMATIC-UPGRADE\codex-review-4.md:12492:9466:pipelines/blender_kie/long_pipeline.py:2106:def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-4.md:12828:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-4.md:12842:9816:  `pending_work` and `reserve`; retry allowance and billable reference input are explicit
tasks\CINEMATIC-UPGRADE\codex-review-4.md:12863:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:12864:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:12866:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:12887:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:12889:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:13002:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-4.md:13782:10756:2234:     pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14069:11043:622:  balance gate; `pending_work` ignores local previz. Default (janction) output stays
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14284:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'def (estimate|reserve|commit|pending_work|preflight_report|command_render|load_run|review_binding|stage_clips)|def (janction|require)|create_task\\(|upload_to_kie\\(|BASE_URL|def render_command|--max-yen|retry_allowance|retry_usd' pipelines/blender_kie/long_pipeline.py pipelines/blender_kie/pipeline.py; rg -n 'taskkill|kill_job|fn cancel|fn resolve.*artifact|fn .*artifact' dashboard/src/main.rs" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14322:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14364:pipelines/blender_kie/long_pipeline.py:2106:def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14599:    pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14645:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14651:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14652:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14654:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14850:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command 'Get-FileHash -Algorithm SHA256 docs/AUDIT-2026-12-10.md,docs/MIGRATION-PLAN-2026-12-10.md,docs/SCORECARD-2026-12-10.md,docs/RESEARCH-REGISTER-2026-12-10.md | ForEach-Object { $_.Hash.ToLowerInvariant() }; rg -n '"'def review_binding|def require_review|def cmd_approve|verdict.*APPROVED|P7-0|P0-5|P5-4|P6-2' docs/MIGRATION-PLAN-2026-12-10.md pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14859:docs/MIGRATION-PLAN-2026-12-10.md:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14860:docs/MIGRATION-PLAN-2026-12-10.md:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14870:docs/MIGRATION-PLAN-2026-12-10.md:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14914:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-4.md:14958:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-3.md:1093:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:1267:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-3.md:1292:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-3.md:1307:46:`preflight_report`, `pending_work` and `reserve` all call this one function.
tasks\CINEMATIC-UPGRADE\codex-review-3.md:1314:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-3.md:1329:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:1335:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:1336:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:1338:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:1379:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:1381:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:1457:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-3.md:2102:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-3.md:2116:338:44:  `pending_work` and `reserve`; retry allowance and billable reference input are explicit
tasks\CINEMATIC-UPGRADE\codex-review-3.md:2137:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:2138:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:2140:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:2161:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:2163:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:2276:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-3.md:3322:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:7248:5470:3907:pipelines/blender_kie/long_pipeline.py:2106:def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-3.md:8259:6481:4918:2106: def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-3.md:8387:6609:5046:2234:     pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-3.md:10001:8223:6660:622:  balance gate; `pending_work` ignores local previz. Default (janction) output stays
tasks\CINEMATIC-UPGRADE\codex-review-3.md:11244:9466:pipelines/blender_kie/long_pipeline.py:2106:def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-3.md:11580:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-3.md:11594:9816:  `pending_work` and `reserve`; retry allowance and billable reference input are explicit
tasks\CINEMATIC-UPGRADE\codex-review-3.md:11615:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:11616:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:11618:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:11639:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:11641:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:11754:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-3.md:12534:10756:2234:     pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-3.md:12821:11043:622:  balance gate; `pending_work` ignores local previz. Default (janction) output stays
tasks\CINEMATIC-UPGRADE\codex-review-3.md:13036:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'def (estimate|reserve|commit|pending_work|preflight_report|command_render|load_run|review_binding|stage_clips)|def (janction|require)|create_task\\(|upload_to_kie\\(|BASE_URL|def render_command|--max-yen|retry_allowance|retry_usd' pipelines/blender_kie/long_pipeline.py pipelines/blender_kie/pipeline.py; rg -n 'taskkill|kill_job|fn cancel|fn resolve.*artifact|fn .*artifact' dashboard/src/main.rs" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-3.md:13074:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-3.md:13116:pipelines/blender_kie/long_pipeline.py:2106:def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-3.md:13351:    pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-3.md:13397:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-3.md:13403:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:13404:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-3.md:13406:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-phase0.md:722:pipelines/blender_kie/tests\test_short_pipeline.py:123:    def test_pending_work_counts_only_the_series_length(self):
tasks\CINEMATIC-UPGRADE\codex-review-phase0.md:737:pipelines/blender_kie/tests\test_short_pipeline.py:183:    def test_pending_work_skips_paid_previz_when_sculta(self):
tasks\CINEMATIC-UPGRADE\codex-review-phase0.md:1488:Next owner: user â€” go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-phase0.md:2712:ERROR: test_pending_work_counts_only_the_series_length (test_short_pipeline.SafetyTests.test_pending_work_counts_only_the_series_length)
tasks\CINEMATIC-UPGRADE\codex-review-phase0.md:2715:  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 124, in test_pending_work_counts_only_the_series_length
tasks\CINEMATIC-UPGRADE\codex-review-phase0.md:2742:ERROR: test_pending_work_skips_paid_previz_when_sculta (test_short_pipeline.ScultaPrevizTests.test_pending_work_skips_paid_previz_when_sculta)
tasks\CINEMATIC-UPGRADE\codex-review-phase0.md:2745:  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 184, in test_pending_work_skips_paid_previz_when_sculta
tasks\CINEMATIC-UPGRADE\codex-review-phase0-2.md:548:282-Next owner: user — go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:21:Independent code review of Phase 1 P1-0 + P0-5. Read-only; no providers; no edits.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:23:Scope: new pipelines/blender_kie/provider_caps.py; changes in long_pipeline.py (import, constants, estimate, stage_clips reservation, pending_work, preflight credits, validate_series), pipeline.py (registry validation in kie_payload, fail-closed main), tests/test_provider_caps.py, tests/test_pipeline.py.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:28:3. P0-5: every non-dry-run standalone command exits non-zero before provider access; dry-run still works; no override flag; tests prove subprocess.run is not called.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:828:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command "Get-Content .claude/skills/ticket-collaboration/SKILL.md; rg -n 'P1-0|P0-5' tasks docs" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:907:"""Capability registry and quote contract (P1-0)."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1016:tasks\CINEMATIC-UPGRADE\claude-codex.md:139:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1017:tasks\CINEMATIC-UPGRADE\claude-codex.md:162:- B1: P0-5 ↔ P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1018:tasks\CINEMATIC-UPGRADE\claude-codex.md:164:- B2: spend rule conflicts — P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1019:tasks\CINEMATIC-UPGRADE\claude-codex.md:174:- P1-0 deps set to `none`; P0-5 keeps `P1-0` — cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1020:tasks\CINEMATIC-UPGRADE\claude-codex.md:175:  hand: P1-0 → P0-5 → P1-1 … → P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1021:tasks\CINEMATIC-UPGRADE\claude-codex.md:176:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1022:tasks\CINEMATIC-UPGRADE\claude-codex.md:197:  - P0: P0-5's `--i-understand-no-ledger` escape hatch still allowed paid standalone submission
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1023:tasks\CINEMATIC-UPGRADE\claude-codex.md:205:- P0-5: standalone `pipeline.py` now refuses **all** paid submission until it uses the P3-1
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1024:tasks\CINEMATIC-UPGRADE\claude-codex.md:225:- Round-4 blockers **closed**: P0-5 fail-closed paid submission with no override and a
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1025:tasks\CINEMATIC-UPGRADE\claude-codex.md:282:Next owner: user — go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1026:tasks\CINEMATIC-UPGRADE\claude-codex.md:320:Phase 0 is complete and reviewed. Next owner: user — go/no-go on Phase 1 (P1-0).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1027:tasks\CINEMATIC-UPGRADE\claude-codex.md:324:## 2026-12-10 — Claude Code (Phase 1, P1-0 + P0-5)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1028:tasks\CINEMATIC-UPGRADE\claude-codex.md:337:- P0-5: `pipeline.main` refuses every non-dry-run invocation with exit code 3 and a message
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1029:tasks\CINEMATIC-UPGRADE\claude-codex.md:346:Next owner: Codex review of the P1-0/P0-5 change set.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1030:tasks\CINEMATIC-UPGRADE\codex-review-2.md:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1031:tasks\CINEMATIC-UPGRADE\codex-review-2.md:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1032:tasks\CINEMATIC-UPGRADE\codex-review-2.md:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1033:tasks\CINEMATIC-UPGRADE\codex-review-2.md:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1034:tasks\CINEMATIC-UPGRADE\codex-review-2.md:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1035:tasks\CINEMATIC-UPGRADE\codex-review-2.md:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1036:tasks\CINEMATIC-UPGRADE\codex-review-2.md:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1037:tasks\CINEMATIC-UPGRADE\codex-review-2.md:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1038:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1039:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1040:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1041:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1042:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1043:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1044:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1045:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1093:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1046:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1267:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1047:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1292:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1048:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1314:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1049:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1329:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1050:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1335:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1051:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1336:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1052:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1338:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1053:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1379:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1054:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1381:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1055:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1457:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1056:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2102:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1057:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2137:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1058:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2138:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1059:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2140:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1060:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2161:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1061:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2163:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1062:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2276:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1063:tasks\CINEMATIC-UPGRADE\codex-review-3.md:3322:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1064:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11580:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1065:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11615:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1066:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11616:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1067:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11618:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1068:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11639:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1069:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11641:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1070:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11754:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1071:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13074:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1072:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13397:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1073:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13403:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1074:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13404:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1075:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13406:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1076:tasks\CINEMATIC-UPGRADE\codex-review-4.md:337:37:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1077:tasks\CINEMATIC-UPGRADE\codex-review-4.md:359:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1078:tasks\CINEMATIC-UPGRADE\codex-review-4.md:375:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1079:tasks\CINEMATIC-UPGRADE\codex-review-4.md:381:81:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1080:tasks\CINEMATIC-UPGRADE\codex-review-4.md:382:82:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1081:tasks\CINEMATIC-UPGRADE\codex-review-4.md:384:84:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1082:tasks\CINEMATIC-UPGRADE\codex-review-4.md:434:134:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1083:tasks\CINEMATIC-UPGRADE\codex-review-4.md:436:136:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1084:tasks\CINEMATIC-UPGRADE\codex-review-4.md:515:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1085:tasks\CINEMATIC-UPGRADE\codex-review-4.md:557:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1086:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1231:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1087:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1254:- B1: P0-5 â†” P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1088:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1256:- B2: spend rule conflicts â€” P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1089:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1266:- P1-0 deps set to `none`; P0-5 keeps `P1-0` â€” cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1090:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1267:  hand: P1-0 â†’ P0-5 â†’ P1-1 â€¦ â†’ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1091:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1268:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1092:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1342:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1093:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1364:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1094:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1380:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1095:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1386:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1096:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1387:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1097:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1389:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1098:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1439:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1099:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1441:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1100:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1520:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1101:tasks\CINEMATIC-UPGRADE\codex-review-4.md:2846:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1102:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3020:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1103:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3045:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1104:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3067:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1105:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3082:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1106:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3088:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1107:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3089:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1108:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3091:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1109:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3132:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1110:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3134:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1111:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3210:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1112:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3855:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1113:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3890:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1114:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3891:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1115:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3893:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1116:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3914:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1117:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3916:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1118:tasks\CINEMATIC-UPGRADE\codex-review-4.md:4029:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1119:tasks\CINEMATIC-UPGRADE\codex-review-4.md:5075:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1120:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12828:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1121:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12863:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1122:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12864:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1123:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12866:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1124:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12887:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1125:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12889:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1126:tasks\CINEMATIC-UPGRADE\codex-review-4.md:13002:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1127:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14322:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1128:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14645:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1129:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14651:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1130:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14652:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1131:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14654:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1132:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14850:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command 'Get-FileHash -Algorithm SHA256 docs/AUDIT-2026-12-10.md,docs/MIGRATION-PLAN-2026-12-10.md,docs/SCORECARD-2026-12-10.md,docs/RESEARCH-REGISTER-2026-12-10.md | ForEach-Object { $_.Hash.ToLowerInvariant() }; rg -n '"'def review_binding|def require_review|def cmd_approve|verdict.*APPROVED|P7-0|P0-5|P5-4|P6-2' docs/MIGRATION-PLAN-2026-12-10.md pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1133:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14859:docs/MIGRATION-PLAN-2026-12-10.md:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1134:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14860:docs/MIGRATION-PLAN-2026-12-10.md:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1135:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14870:docs/MIGRATION-PLAN-2026-12-10.md:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1136:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14914:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1137:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14958:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1138:tasks\CINEMATIC-UPGRADE\codex-review-5.md:416:16:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1139:tasks\CINEMATIC-UPGRADE\codex-review-5.md:438:38:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1140:tasks\CINEMATIC-UPGRADE\codex-review-5.md:468:68:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1141:tasks\CINEMATIC-UPGRADE\codex-review-5.md:484:84:| P0-5 | Standalone spend decision: `pipeline.py` **refuses all paid submission** (render/createTask/upload) until it uses the P3-1 gate and the same capped-approval rule. Offline `--dry-run`, spec validation and scene generation stay available. No override flag exists. | P1-0 | standalone paid commands exit non-zero with a clear message; no path reaches a provider; offline use unaffected | refusal tests for every paid command; offline smoke test | rollback also fail-closed: a revert must not restore paid submission without the gate | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1142:tasks\CINEMATIC-UPGRADE\codex-review-5.md:490:90:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1143:tasks\CINEMATIC-UPGRADE\codex-review-5.md:491:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1144:tasks\CINEMATIC-UPGRADE\codex-review-5.md:493:93:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1145:tasks\CINEMATIC-UPGRADE\codex-review-5.md:543:143:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1146:tasks\CINEMATIC-UPGRADE\codex-review-5.md:545:145:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1147:tasks\CINEMATIC-UPGRADE\codex-review-5.md:624:224:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1148:tasks\CINEMATIC-UPGRADE\codex-review-5.md:810:- B1: P0-5 â†” P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1149:tasks\CINEMATIC-UPGRADE\codex-review-5.md:812:- B2: spend rule conflicts â€” P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1150:tasks\CINEMATIC-UPGRADE\codex-review-5.md:822:- P1-0 deps set to `none`; P0-5 keeps `P1-0` â€” cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1151:tasks\CINEMATIC-UPGRADE\codex-review-5.md:823:  hand: P1-0 â†’ P0-5 â†’ P1-1 â€¦ â†’ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1152:tasks\CINEMATIC-UPGRADE\codex-review-5.md:824:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1153:tasks\CINEMATIC-UPGRADE\codex-review-5.md:845:  - P0: P0-5's `--i-understand-no-ledger` escape hatch still allowed paid standalone submission
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1154:tasks\CINEMATIC-UPGRADE\codex-review-5.md:853:- P0-5: standalone `pipeline.py` now refuses **all** paid submission until it uses the P3-1
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1155:tasks\CINEMATIC-UPGRADE\codex-review-5.md:890:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1156:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1633:tasks/CINEMATIC-UPGRADE/codex-review-4.md:337:37:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1157:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1655:tasks/CINEMATIC-UPGRADE/codex-review-4.md:359:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1158:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1671:tasks/CINEMATIC-UPGRADE/codex-review-4.md:375:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1159:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1677:tasks/CINEMATIC-UPGRADE/codex-review-4.md:381:81:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1160:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1678:tasks/CINEMATIC-UPGRADE/codex-review-4.md:382:82:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1161:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1680:tasks/CINEMATIC-UPGRADE/codex-review-4.md:384:84:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1162:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1730:tasks/CINEMATIC-UPGRADE/codex-review-4.md:434:134:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1163:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1732:tasks/CINEMATIC-UPGRADE/codex-review-4.md:436:136:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1164:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1811:tasks/CINEMATIC-UPGRADE/codex-review-4.md:515:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1165:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1853:tasks/CINEMATIC-UPGRADE/codex-review-4.md:557:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1166:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2527:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1231:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1167:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2550:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1254:- B1: P0-5 â†” P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1168:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2552:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1256:- B2: spend rule conflicts â€” P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1169:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2562:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1266:- P1-0 deps set to `none`; P0-5 keeps `P1-0` â€” cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1170:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2563:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1267:  hand: P1-0 â†’ P0-5 â†’ P1-1 â€¦ â†’ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1171:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2564:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1268:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1172:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2638:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1342:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1173:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2660:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1364:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1174:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2676:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1380:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1175:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2682:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1386:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1176:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2683:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1387:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1177:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2685:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1389:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1178:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2735:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1439:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1179:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2737:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1441:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1180:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2816:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1520:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1181:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4142:tasks/CINEMATIC-UPGRADE/codex-review-4.md:2846:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1182:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4316:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3020:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1183:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4341:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3045:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1184:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4363:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3067:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1185:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4378:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3082:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1186:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4384:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3088:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1187:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4385:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3089:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1188:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4387:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3091:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1189:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4428:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3132:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1190:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4430:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3134:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1191:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4506:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3210:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1192:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5151:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3855:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1193:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5186:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3890:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1194:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5187:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3891:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1195:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5189:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3893:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1196:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5210:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3914:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1197:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5212:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3916:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1198:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5325:tasks/CINEMATIC-UPGRADE/codex-review-4.md:4029:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1199:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7683:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12828:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1200:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7718:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12863:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1201:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7719:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12864:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1202:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7721:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12866:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1203:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7742:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12887:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1204:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7744:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12889:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1205:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7857:tasks/CINEMATIC-UPGRADE/codex-review-4.md:13002:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1206:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9177:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14322:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1207:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9500:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14645:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1208:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9506:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14651:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1209:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9507:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14652:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1210:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9509:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14654:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1211:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9705:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14850:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command 'Get-FileHash -Algorithm SHA256 docs/AUDIT-2026-12-10.md,docs/MIGRATION-PLAN-2026-12-10.md,docs/SCORECARD-2026-12-10.md,docs/RESEARCH-REGISTER-2026-12-10.md | ForEach-Object { $_.Hash.ToLowerInvariant() }; rg -n '"'def review_binding|def require_review|def cmd_approve|verdict.*APPROVED|P7-0|P0-5|P5-4|P6-2' docs/MIGRATION-PLAN-2026-12-10.md pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1212:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9714:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14859:docs/MIGRATION-PLAN-2026-12-10.md:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1213:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9715:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14860:docs/MIGRATION-PLAN-2026-12-10.md:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1214:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9725:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14870:docs/MIGRATION-PLAN-2026-12-10.md:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1215:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9769:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14914:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1216:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9813:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14958:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1217:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9994:1. **Standalone spending.** P0-5 requires every paid `pipeline.py` command to exit nonzero before provider access until it uses the P3-1 financial gate and capped approval. The task specifies no override, refusal tests for every paid command, and a rollback that preserves the refusal. [P0-5](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:84)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1218:tasks\CINEMATIC-UPGRADE\codex-review-5.md:10032:1. **Standalone spending.** P0-5 requires every paid `pipeline.py` command to exit nonzero before provider access until it uses the P3-1 financial gate and capped approval. The task specifies no override, refusal tests for every paid command, and a rollback that preserves the refusal. [P0-5](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:84)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1219:tasks\CINEMATIC-UPGRADE\codex-review-phase0-2.md:548:282-Next owner: user — go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1220:tasks\CINEMATIC-UPGRADE\codex-review-phase0.md:1488:Next owner: user â€” go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1221:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:21:Independent code review of Phase 1 P1-0 + P0-5. Read-only; no providers; no edits.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1222:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:28:3. P0-5: every non-dry-run standalone command exits non-zero before provider access; dry-run still works; no override flag; tests prove subprocess.run is not called.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1223:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:828:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command "Get-Content .claude/skills/ticket-collaboration/SKILL.md; rg -n 'P1-0|P0-5' tasks docs" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1224:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:907:"""Capability registry and quote contract (P1-0)."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1225:docs\MIGRATION-PLAN-2026-12-10.md:16:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1226:docs\MIGRATION-PLAN-2026-12-10.md:38:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1227:docs\MIGRATION-PLAN-2026-12-10.md:68:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1228:docs\MIGRATION-PLAN-2026-12-10.md:84:| P0-5 | Standalone spend decision: `pipeline.py` **refuses all paid submission** (render/createTask/upload) until it uses the P3-1 gate and the same capped-approval rule. Offline `--dry-run`, spec validation and scene generation stay available. No override flag exists. | P1-0 | standalone paid commands exit non-zero with a clear message; no path reaches a provider; offline use unaffected | refusal tests for every paid command; offline smoke test | rollback also fail-closed: a revert must not restore paid submission without the gate | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1229:docs\MIGRATION-PLAN-2026-12-10.md:90:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1230:docs\MIGRATION-PLAN-2026-12-10.md:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1231:docs\MIGRATION-PLAN-2026-12-10.md:93:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1232:docs\MIGRATION-PLAN-2026-12-10.md:143:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1233:docs\MIGRATION-PLAN-2026-12-10.md:145:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1234:docs\MIGRATION-PLAN-2026-12-10.md:224:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1235:docs\SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1382:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command "rg -n 'quote\\(|check_request|kie_payload\\(|upload|def (pending_work|stage_clips|validate_series|estimate|preflight|main)|KIE_CREDITS|USD_PER_CREDIT' pipelines/blender_kie/{long_pipeline,pipeline}.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1406:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1421:`preflight_report`, `pending_work` and `reserve` all call this one function.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1436:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1441:## 2026-12-10 â€” Claude Code (Phase 1, P1-0 + P0-5)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1449:- Wiring: `estimate`, `pending_work`, `stage_clips` reservation and preflight credits all use
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1454:- P0-5: `pipeline.main` refuses every non-dry-run invocation with exit code 3 and a message
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1463:Next owner: Codex review of the P1-0/P0-5 change set.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1547:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command "rg -n 'quote\\(|check_request|kie_payload\\(|upload|def (pending_work|stage_clips|validate_series|estimate|preflight|main)|KIE_CREDITS|USD_PER_CREDIT|KIE_TASK_CREDITS' pipelines/blender_kie/long_pipeline.py pipelines/blender_kie/pipeline.py; rg -n 'StandaloneRefusalTests|Capability|reject|dry.run' pipelines/blender_kie/tests/test_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1627:pipelines/blender_kie/long_pipeline.py:2116:def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2019:    """P0-5: the standalone CLI has no ledger, so it must not submit paid work."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2261:2116: def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2390:2245:     pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2945:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2967:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2982:`preflight_report`, `pending_work` and `reserve` all call this one function.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2997:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:3011:90:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:3012:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-4.md:21:Independent review round 4 of Phase 1 P1-0/P0-5. Read-only; no providers; no edits.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-4.md:25:2. pending_work counts remaining attempts (2 fresh, 1 after first failure, 0 after exhaustion) and returns kie_credits; preflight uses it.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-4.md:26:3. Settlement fallback uses the attempt's recorded reservation.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-4.md:168:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'FFPmeg-n8n|P1-0|P0-5' C:/Users/Y.CHEHBOUB/.codex/memories/MEMORY.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-4.md:174: rg --files -g '*claude-codex.md' -g '*P1-0*' -g '*P0-5*' -g '*ticket-collaboration*' -g 'AGENTS.md'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-4.md:375:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'pending_work|recorded reservation|exact_pair|P1-0|P0-5' pipelines docs tasks .claude" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:21:Independent review round 3 of Phase 1 P1-0/P0-5. Read-only; no providers; no edits.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:160:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "git status --short; git log -8 --oneline; rg -n 'P1-0|P0-5' --glob '*.md'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:162:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'FFPmeg-n8n|P1-0|P0-5' C:/Users/Y.CHEHBOUB/.codex/memories/MEMORY.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:279:+ git status --short; git log -8 --oneline; rg -n 'P1-0|P0-5' --glob '* ...
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:287:+ git status --short; git log -8 --oneline; rg -n 'P1-0|P0-5' --glob '* ...
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:1056:2258:     pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:1603:pipelines/blender_kie/tests\test_short_pipeline.py:123:    def test_pending_work_counts_only_the_series_length(self):
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:1605:pipelines/blender_kie/tests\test_short_pipeline.py:183:    def test_pending_work_skips_paid_previz_when_sculta(self):
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:1805:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg --no-ignore -n 'create_task\\(|upload_to_kie\\(|def previz_ok|def validate_series|def plan_summary|def command_(resume|render)|def reserve|def release|RETRY_RESERVE_FRACTION|def run_stages' pipelines/blender_kie -g '*.py' -g '"'!**/.venv/**'"'; rg -n 'P1-0|P0-5|round 2' tasks/CINEMATIC-UPGRADE/claude-codex.md; Get-Content .claude/skills/ticket-collaboration/SKILL.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:1819:    """P0-5: the standalone CLI has no ledger, so it must not submit paid work."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:1874:"""Capability registry and quote contract (P1-0)."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2029:Independent review round 2 of Phase 1 P1-0/P0-5. Read-only; no providers; no edits.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2180: rg --files -g '*P0-5*' -g '*P1-0*' -g '*claude-codex*' -g '*AGENTS.md' -g '*qualification*'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2707:rg -n 'P1-0|P0-5|round 1' tasks docs
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2731:tasks\CINEMATIC-UPGRADE\claude-codex.md:139:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2732:tasks\CINEMATIC-UPGRADE\claude-codex.md:162:- B1: P0-5 â†” P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2733:tasks\CINEMATIC-UPGRADE\claude-codex.md:164:- B2: spend rule conflicts â€” P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2734:tasks\CINEMATIC-UPGRADE\claude-codex.md:174:- P1-0 deps set to `none`; P0-5 keeps `P1-0` â€” cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2735:tasks\CINEMATIC-UPGRADE\claude-codex.md:175:  hand: P1-0 â†’ P0-5 â†’ P1-1 â€¦ â†’ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2736:tasks\CINEMATIC-UPGRADE\claude-codex.md:176:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2737:tasks\CINEMATIC-UPGRADE\claude-codex.md:197:  - P0: P0-5's `--i-understand-no-ledger` escape hatch still allowed paid standalone submission
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2738:tasks\CINEMATIC-UPGRADE\claude-codex.md:205:- P0-5: standalone `pipeline.py` now refuses **all** paid submission until it uses the P3-1
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2739:tasks\CINEMATIC-UPGRADE\claude-codex.md:225:- Round-4 blockers **closed**: P0-5 fail-closed paid submission with no override and a
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2740:tasks\CINEMATIC-UPGRADE\claude-codex.md:282:Next owner: user â€” go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2742:tasks\CINEMATIC-UPGRADE\claude-codex.md:320:Phase 0 is complete and reviewed. Next owner: user â€” go/no-go on Phase 1 (P1-0).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2743:tasks\CINEMATIC-UPGRADE\claude-codex.md:324:## 2026-12-10 â€” Claude Code (Phase 1, P1-0 + P0-5)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2744:tasks\CINEMATIC-UPGRADE\claude-codex.md:337:- P0-5: `pipeline.main` refuses every non-dry-run invocation with exit code 3 and a message
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2745:tasks\CINEMATIC-UPGRADE\claude-codex.md:346:Next owner: Codex review of the P1-0/P0-5 change set.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2746:tasks\CINEMATIC-UPGRADE\claude-codex.md:350:## 2026-12-11 â€” Codex (review of P1-0 / P0-5, round 1)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2747:tasks\CINEMATIC-UPGRADE\claude-codex.md:380:Next owner: Codex round 2 on P1-0/P0-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2779:tasks\CINEMATIC-UPGRADE\codex-review-2.md:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2780:tasks\CINEMATIC-UPGRADE\codex-review-2.md:359:65:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2781:tasks\CINEMATIC-UPGRADE\codex-review-2.md:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2782:tasks\CINEMATIC-UPGRADE\codex-review-2.md:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2783:tasks\CINEMATIC-UPGRADE\codex-review-2.md:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2784:tasks\CINEMATIC-UPGRADE\codex-review-2.md:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2785:tasks\CINEMATIC-UPGRADE\codex-review-2.md:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2790:tasks\CINEMATIC-UPGRADE\codex-review-2.md:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2794:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2795:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9837:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2796:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2797:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2798:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2799:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2800:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2805:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1093:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2807:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1267:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2808:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1292:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2809:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1314:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2810:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1329:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2811:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1335:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (Â§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2812:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1336:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2813:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1338:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2814:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1379:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2815:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1381:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2816:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1457:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2819:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2102:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2820:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2137:359:65:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2821:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2138:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2822:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2140:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2823:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2161:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2824:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2163:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2825:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2276:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2830:tasks\CINEMATIC-UPGRADE\codex-review-3.md:3322:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2834:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11580:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2835:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11615:9837:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2836:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11616:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2837:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11618:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2838:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11639:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2839:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11641:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2840:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11754:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2844:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13074:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2845:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13397:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2846:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13403:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2847:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13404:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2848:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13406:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2849:tasks\CINEMATIC-UPGRADE\codex-review-4.md:337:37:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2850:tasks\CINEMATIC-UPGRADE\codex-review-4.md:359:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2851:tasks\CINEMATIC-UPGRADE\codex-review-4.md:375:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2852:tasks\CINEMATIC-UPGRADE\codex-review-4.md:381:81:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2853:tasks\CINEMATIC-UPGRADE\codex-review-4.md:382:82:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2854:tasks\CINEMATIC-UPGRADE\codex-review-4.md:384:84:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2855:tasks\CINEMATIC-UPGRADE\codex-review-4.md:434:134:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2856:tasks\CINEMATIC-UPGRADE\codex-review-4.md:436:136:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2857:tasks\CINEMATIC-UPGRADE\codex-review-4.md:515:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2858:tasks\CINEMATIC-UPGRADE\codex-review-4.md:557:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2862:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1231:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2863:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1254:- B1: P0-5 Ã¢â€ â€ P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2864:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1256:- B2: spend rule conflicts Ã¢â‚¬â€ P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2865:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1266:- P1-0 deps set to `none`; P0-5 keeps `P1-0` Ã¢â‚¬â€ cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2866:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1267:  hand: P1-0 Ã¢â€ â€™ P0-5 Ã¢â€ â€™ P1-1 Ã¢â‚¬Â¦ Ã¢â€ â€™ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2867:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1268:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2868:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1342:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2869:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1364:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2870:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1380:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2871:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1386:| P1-0 | Capability registry, single quote function, pre-spend validation (Ã‚Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2872:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1387:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2873:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1389:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ãƒâ€”15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2874:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1439:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2875:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1441:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2876:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1520:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2879:tasks\CINEMATIC-UPGRADE\codex-review-4.md:2846:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2881:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3020:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2882:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3045:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2883:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3067:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2884:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3082:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2885:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3088:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (Â§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2886:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3089:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2887:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3091:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2888:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3132:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2889:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3134:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2890:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3210:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2893:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3855:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2894:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3890:359:65:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2895:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3891:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2896:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3893:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2897:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3914:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2898:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3916:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2899:tasks\CINEMATIC-UPGRADE\codex-review-4.md:4029:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2904:tasks\CINEMATIC-UPGRADE\codex-review-4.md:5075:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2908:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12828:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2909:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12863:9837:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2910:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12864:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2911:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12866:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2912:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12887:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2913:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12889:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2914:tasks\CINEMATIC-UPGRADE\codex-review-4.md:13002:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2918:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14322:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2919:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14645:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2920:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14651:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2921:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14652:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2922:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14654:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2923:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14850:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command 'Get-FileHash -Algorithm SHA256 docs/AUDIT-2026-12-10.md,docs/MIGRATION-PLAN-2026-12-10.md,docs/SCORECARD-2026-12-10.md,docs/RESEARCH-REGISTER-2026-12-10.md | ForEach-Object { $_.Hash.ToLowerInvariant() }; rg -n '"'def review_binding|def require_review|def cmd_approve|verdict.*APPROVED|P7-0|P0-5|P5-4|P6-2' docs/MIGRATION-PLAN-2026-12-10.md pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2924:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14859:docs/MIGRATION-PLAN-2026-12-10.md:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2925:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14860:docs/MIGRATION-PLAN-2026-12-10.md:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2926:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14870:docs/MIGRATION-PLAN-2026-12-10.md:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2927:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14914:1. **P0 â€” P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) Â· [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2928:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14958:1. **P0 â€” P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) Â· [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2929:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:21:Independent code review of Phase 1 P1-0 + P0-5. Read-only; no providers; no edits.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2930:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:28:3. P0-5: every non-dry-run standalone command exits non-zero before provider access; dry-run still works; no override flag; tests prove subprocess.run is not called.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2932:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:828:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command "Get-Content .claude/skills/ticket-collaboration/SKILL.md; rg -n 'P1-0|P0-5' tasks docs" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2933:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:907:"""Capability registry and quote contract (P1-0)."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2934:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1016:tasks\CINEMATIC-UPGRADE\claude-codex.md:139:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2935:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1017:tasks\CINEMATIC-UPGRADE\claude-codex.md:162:- B1: P0-5 â†” P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2936:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1018:tasks\CINEMATIC-UPGRADE\claude-codex.md:164:- B2: spend rule conflicts â€” P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2937:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1019:tasks\CINEMATIC-UPGRADE\claude-codex.md:174:- P1-0 deps set to `none`; P0-5 keeps `P1-0` â€” cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2938:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1020:tasks\CINEMATIC-UPGRADE\claude-codex.md:175:  hand: P1-0 â†’ P0-5 â†’ P1-1 â€¦ â†’ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2939:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1021:tasks\CINEMATIC-UPGRADE\claude-codex.md:176:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2940:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1022:tasks\CINEMATIC-UPGRADE\claude-codex.md:197:  - P0: P0-5's `--i-understand-no-ledger` escape hatch still allowed paid standalone submission
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2941:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1023:tasks\CINEMATIC-UPGRADE\claude-codex.md:205:- P0-5: standalone `pipeline.py` now refuses **all** paid submission until it uses the P3-1
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2942:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1024:tasks\CINEMATIC-UPGRADE\claude-codex.md:225:- Round-4 blockers **closed**: P0-5 fail-closed paid submission with no override and a
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2943:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1025:tasks\CINEMATIC-UPGRADE\claude-codex.md:282:Next owner: user â€” go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2944:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1026:tasks\CINEMATIC-UPGRADE\claude-codex.md:320:Phase 0 is complete and reviewed. Next owner: user â€” go/no-go on Phase 1 (P1-0).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2945:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1027:tasks\CINEMATIC-UPGRADE\claude-codex.md:324:## 2026-12-10 â€” Claude Code (Phase 1, P1-0 + P0-5)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2946:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1028:tasks\CINEMATIC-UPGRADE\claude-codex.md:337:- P0-5: `pipeline.main` refuses every non-dry-run invocation with exit code 3 and a message
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2947:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1029:tasks\CINEMATIC-UPGRADE\claude-codex.md:346:Next owner: Codex review of the P1-0/P0-5 change set.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2948:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1030:tasks\CINEMATIC-UPGRADE\codex-review-2.md:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2949:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1031:tasks\CINEMATIC-UPGRADE\codex-review-2.md:359:65:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2950:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1032:tasks\CINEMATIC-UPGRADE\codex-review-2.md:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2951:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1033:tasks\CINEMATIC-UPGRADE\codex-review-2.md:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2952:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1034:tasks\CINEMATIC-UPGRADE\codex-review-2.md:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2953:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1035:tasks\CINEMATIC-UPGRADE\codex-review-2.md:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2954:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1036:tasks\CINEMATIC-UPGRADE\codex-review-2.md:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2955:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1037:tasks\CINEMATIC-UPGRADE\codex-review-2.md:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2956:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1038:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2957:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1039:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9837:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2958:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1040:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2959:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1041:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2960:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1042:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2961:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1043:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2962:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1044:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2963:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1045:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1093:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2964:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1046:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1267:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2965:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1047:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1292:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2966:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1048:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1314:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2967:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1049:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1329:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2968:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1050:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1335:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (Â§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2969:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1051:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1336:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2970:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1052:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1338:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2971:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1053:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1379:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2972:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1054:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1381:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2973:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1055:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1457:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2974:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1056:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2102:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2975:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1057:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2137:359:65:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2976:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1058:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2138:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2977:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1059:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2140:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2978:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1060:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2161:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2979:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1061:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2163:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2980:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1062:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2276:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2981:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1063:tasks\CINEMATIC-UPGRADE\codex-review-3.md:3322:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2982:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1064:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11580:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2983:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1065:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11615:9837:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2984:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1066:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11616:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2985:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1067:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11618:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2986:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1068:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11639:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2987:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1069:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11641:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2988:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1070:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11754:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2989:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1071:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13074:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2990:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1072:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13397:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2991:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1073:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13403:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2992:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1074:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13404:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2993:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1075:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13406:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2994:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1076:tasks\CINEMATIC-UPGRADE\codex-review-4.md:337:37:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2995:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1077:tasks\CINEMATIC-UPGRADE\codex-review-4.md:359:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2996:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1078:tasks\CINEMATIC-UPGRADE\codex-review-4.md:375:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2997:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1079:tasks\CINEMATIC-UPGRADE\codex-review-4.md:381:81:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2998:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1080:tasks\CINEMATIC-UPGRADE\codex-review-4.md:382:82:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:2999:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1081:tasks\CINEMATIC-UPGRADE\codex-review-4.md:384:84:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3000:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1082:tasks\CINEMATIC-UPGRADE\codex-review-4.md:434:134:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3001:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1083:tasks\CINEMATIC-UPGRADE\codex-review-4.md:436:136:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3002:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1084:tasks\CINEMATIC-UPGRADE\codex-review-4.md:515:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3003:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1085:tasks\CINEMATIC-UPGRADE\codex-review-4.md:557:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3004:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1086:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1231:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3005:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1087:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1254:- B1: P0-5 Ã¢â€ â€ P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3006:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1088:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1256:- B2: spend rule conflicts Ã¢â‚¬â€ P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3007:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1089:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1266:- P1-0 deps set to `none`; P0-5 keeps `P1-0` Ã¢â‚¬â€ cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3008:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1090:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1267:  hand: P1-0 Ã¢â€ â€™ P0-5 Ã¢â€ â€™ P1-1 Ã¢â‚¬Â¦ Ã¢â€ â€™ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3009:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1091:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1268:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3010:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1092:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1342:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3011:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1093:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1364:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3012:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1094:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1380:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3013:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1095:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1386:| P1-0 | Capability registry, single quote function, pre-spend validation (Ã‚Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3014:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1096:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1387:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3015:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1097:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1389:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ãƒâ€”15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3016:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1098:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1439:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3017:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1099:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1441:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3018:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1100:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1520:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3019:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1101:tasks\CINEMATIC-UPGRADE\codex-review-4.md:2846:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3020:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1102:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3020:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3021:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1103:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3045:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3022:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1104:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3067:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3023:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1105:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3082:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3024:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1106:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3088:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (Â§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3025:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1107:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3089:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3026:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1108:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3091:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3027:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1109:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3132:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3028:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1110:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3134:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3029:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1111:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3210:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3030:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1112:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3855:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3031:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1113:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3890:359:65:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3032:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1114:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3891:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3033:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1115:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3893:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3034:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1116:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3914:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3035:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1117:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3916:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3036:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1118:tasks\CINEMATIC-UPGRADE\codex-review-4.md:4029:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3037:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1119:tasks\CINEMATIC-UPGRADE\codex-review-4.md:5075:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3038:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1120:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12828:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3039:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1121:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12863:9837:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3040:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1122:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12864:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3041:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1123:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12866:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3042:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1124:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12887:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3043:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1125:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12889:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3044:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1126:tasks\CINEMATIC-UPGRADE\codex-review-4.md:13002:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3045:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1127:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14322:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3046:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1128:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14645:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3047:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1129:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14651:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3048:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1130:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14652:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3049:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1131:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14654:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3050:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1132:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14850:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command 'Get-FileHash -Algorithm SHA256 docs/AUDIT-2026-12-10.md,docs/MIGRATION-PLAN-2026-12-10.md,docs/SCORECARD-2026-12-10.md,docs/RESEARCH-REGISTER-2026-12-10.md | ForEach-Object { $_.Hash.ToLowerInvariant() }; rg -n '"'def review_binding|def require_review|def cmd_approve|verdict.*APPROVED|P7-0|P0-5|P5-4|P6-2' docs/MIGRATION-PLAN-2026-12-10.md pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3051:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1133:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14859:docs/MIGRATION-PLAN-2026-12-10.md:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3052:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1134:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14860:docs/MIGRATION-PLAN-2026-12-10.md:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3053:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1135:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14870:docs/MIGRATION-PLAN-2026-12-10.md:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3054:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1136:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14914:1. **P0 â€” P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) Â· [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3055:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1137:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14958:1. **P0 â€” P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) Â· [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3056:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1138:tasks\CINEMATIC-UPGRADE\codex-review-5.md:416:16:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3057:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1139:tasks\CINEMATIC-UPGRADE\codex-review-5.md:438:38:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3058:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1140:tasks\CINEMATIC-UPGRADE\codex-review-5.md:468:68:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3059:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1141:tasks\CINEMATIC-UPGRADE\codex-review-5.md:484:84:| P0-5 | Standalone spend decision: `pipeline.py` **refuses all paid submission** (render/createTask/upload) until it uses the P3-1 gate and the same capped-approval rule. Offline `--dry-run`, spec validation and scene generation stay available. No override flag exists. | P1-0 | standalone paid commands exit non-zero with a clear message; no path reaches a provider; offline use unaffected | refusal tests for every paid command; offline smoke test | rollback also fail-closed: a revert must not restore paid submission without the gate | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3060:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1142:tasks\CINEMATIC-UPGRADE\codex-review-5.md:490:90:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3061:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1143:tasks\CINEMATIC-UPGRADE\codex-review-5.md:491:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3062:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1144:tasks\CINEMATIC-UPGRADE\codex-review-5.md:493:93:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3063:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1145:tasks\CINEMATIC-UPGRADE\codex-review-5.md:543:143:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3064:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1146:tasks\CINEMATIC-UPGRADE\codex-review-5.md:545:145:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3065:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1147:tasks\CINEMATIC-UPGRADE\codex-review-5.md:624:224:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3066:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1148:tasks\CINEMATIC-UPGRADE\codex-review-5.md:810:- B1: P0-5 Ã¢â€ â€ P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3067:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1149:tasks\CINEMATIC-UPGRADE\codex-review-5.md:812:- B2: spend rule conflicts Ã¢â‚¬â€ P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3068:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1150:tasks\CINEMATIC-UPGRADE\codex-review-5.md:822:- P1-0 deps set to `none`; P0-5 keeps `P1-0` Ã¢â‚¬â€ cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3069:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1151:tasks\CINEMATIC-UPGRADE\codex-review-5.md:823:  hand: P1-0 Ã¢â€ â€™ P0-5 Ã¢â€ â€™ P1-1 Ã¢â‚¬Â¦ Ã¢â€ â€™ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3070:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1152:tasks\CINEMATIC-UPGRADE\codex-review-5.md:824:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3071:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1153:tasks\CINEMATIC-UPGRADE\codex-review-5.md:845:  - P0: P0-5's `--i-understand-no-ledger` escape hatch still allowed paid standalone submission
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3072:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1154:tasks\CINEMATIC-UPGRADE\codex-review-5.md:853:- P0-5: standalone `pipeline.py` now refuses **all** paid submission until it uses the P3-1
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3073:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1155:tasks\CINEMATIC-UPGRADE\codex-review-5.md:890:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3074:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1156:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1633:tasks/CINEMATIC-UPGRADE/codex-review-4.md:337:37:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3075:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1157:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1655:tasks/CINEMATIC-UPGRADE/codex-review-4.md:359:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3076:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1158:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1671:tasks/CINEMATIC-UPGRADE/codex-review-4.md:375:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3077:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1159:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1677:tasks/CINEMATIC-UPGRADE/codex-review-4.md:381:81:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3078:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1160:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1678:tasks/CINEMATIC-UPGRADE/codex-review-4.md:382:82:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3079:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1161:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1680:tasks/CINEMATIC-UPGRADE/codex-review-4.md:384:84:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3080:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1162:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1730:tasks/CINEMATIC-UPGRADE/codex-review-4.md:434:134:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3081:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1163:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1732:tasks/CINEMATIC-UPGRADE/codex-review-4.md:436:136:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3082:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1164:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1811:tasks/CINEMATIC-UPGRADE/codex-review-4.md:515:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3083:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1165:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1853:tasks/CINEMATIC-UPGRADE/codex-review-4.md:557:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3084:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1166:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2527:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1231:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3085:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1167:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2550:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1254:- B1: P0-5 Ã¢â€ â€ P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3086:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1168:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2552:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1256:- B2: spend rule conflicts Ã¢â‚¬â€ P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3087:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1169:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2562:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1266:- P1-0 deps set to `none`; P0-5 keeps `P1-0` Ã¢â‚¬â€ cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3088:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1170:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2563:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1267:  hand: P1-0 Ã¢â€ â€™ P0-5 Ã¢â€ â€™ P1-1 Ã¢â‚¬Â¦ Ã¢â€ â€™ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3089:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1171:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2564:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1268:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3090:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1172:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2638:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1342:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3091:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1173:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2660:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1364:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3092:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1174:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2676:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1380:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3093:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1175:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2682:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1386:| P1-0 | Capability registry, single quote function, pre-spend validation (Ã‚Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3094:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1176:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2683:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1387:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3095:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1177:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2685:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1389:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ãƒâ€”15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3096:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1178:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2735:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1439:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3097:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1179:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2737:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1441:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3098:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1180:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2816:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1520:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3099:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1181:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4142:tasks/CINEMATIC-UPGRADE/codex-review-4.md:2846:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3100:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1182:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4316:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3020:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3101:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1183:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4341:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3045:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3102:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1184:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4363:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3067:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3103:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1185:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4378:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3082:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3104:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1186:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4384:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3088:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (Â§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3105:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1187:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4385:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3089:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3106:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1188:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4387:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3091:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3107:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1189:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4428:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3132:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3108:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1190:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4430:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3134:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3109:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1191:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4506:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3210:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3110:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1192:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5151:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3855:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3111:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1193:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5186:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3890:359:65:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3112:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1194:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5187:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3891:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3113:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1195:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5189:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3893:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3114:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1196:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5210:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3914:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3115:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1197:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5212:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3916:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3116:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1198:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5325:tasks/CINEMATIC-UPGRADE/codex-review-4.md:4029:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3117:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1199:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7683:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12828:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3118:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1200:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7718:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12863:9837:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3119:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1201:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7719:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12864:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3120:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1202:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7721:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12866:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3121:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1203:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7742:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12887:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3122:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1204:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7744:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12889:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3123:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1205:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7857:tasks/CINEMATIC-UPGRADE/codex-review-4.md:13002:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3124:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1206:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9177:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14322:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3125:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1207:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9500:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14645:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3126:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1208:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9506:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14651:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3127:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1209:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9507:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14652:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3128:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1210:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9509:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14654:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3129:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1211:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9705:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14850:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command 'Get-FileHash -Algorithm SHA256 docs/AUDIT-2026-12-10.md,docs/MIGRATION-PLAN-2026-12-10.md,docs/SCORECARD-2026-12-10.md,docs/RESEARCH-REGISTER-2026-12-10.md | ForEach-Object { $_.Hash.ToLowerInvariant() }; rg -n '"'def review_binding|def require_review|def cmd_approve|verdict.*APPROVED|P7-0|P0-5|P5-4|P6-2' docs/MIGRATION-PLAN-2026-12-10.md pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3130:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1212:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9714:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14859:docs/MIGRATION-PLAN-2026-12-10.md:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3131:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1213:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9715:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14860:docs/MIGRATION-PLAN-2026-12-10.md:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3132:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1214:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9725:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14870:docs/MIGRATION-PLAN-2026-12-10.md:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3133:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1215:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9769:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14914:1. **P0 â€” P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) Â· [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3134:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1216:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9813:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14958:1. **P0 â€” P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) Â· [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3135:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1217:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9994:1. **Standalone spending.** P0-5 requires every paid `pipeline.py` command to exit nonzero before provider access until it uses the P3-1 financial gate and capped approval. The task specifies no override, refusal tests for every paid command, and a rollback that preserves the refusal. [P0-5](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:84)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3136:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1218:tasks\CINEMATIC-UPGRADE\codex-review-5.md:10032:1. **Standalone spending.** P0-5 requires every paid `pipeline.py` command to exit nonzero before provider access until it uses the P3-1 financial gate and capped approval. The task specifies no override, refusal tests for every paid command, and a rollback that preserves the refusal. [P0-5](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:84)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3137:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1219:tasks\CINEMATIC-UPGRADE\codex-review-phase0-2.md:548:282-Next owner: user â€” go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3138:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1220:tasks\CINEMATIC-UPGRADE\codex-review-phase0.md:1488:Next owner: user Ã¢â‚¬â€ go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3139:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1221:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:21:Independent code review of Phase 1 P1-0 + P0-5. Read-only; no providers; no edits.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3140:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1222:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:28:3. P0-5: every non-dry-run standalone command exits non-zero before provider access; dry-run still works; no override flag; tests prove subprocess.run is not called.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3141:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1223:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:828:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command "Get-Content .claude/skills/ticket-collaboration/SKILL.md; rg -n 'P1-0|P0-5' tasks docs" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3142:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1224:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:907:"""Capability registry and quote contract (P1-0)."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3143:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1225:docs\MIGRATION-PLAN-2026-12-10.md:16:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3144:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1226:docs\MIGRATION-PLAN-2026-12-10.md:38:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3145:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1227:docs\MIGRATION-PLAN-2026-12-10.md:68:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3146:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1228:docs\MIGRATION-PLAN-2026-12-10.md:84:| P0-5 | Standalone spend decision: `pipeline.py` **refuses all paid submission** (render/createTask/upload) until it uses the P3-1 gate and the same capped-approval rule. Offline `--dry-run`, spec validation and scene generation stay available. No override flag exists. | P1-0 | standalone paid commands exit non-zero with a clear message; no path reaches a provider; offline use unaffected | refusal tests for every paid command; offline smoke test | rollback also fail-closed: a revert must not restore paid submission without the gate | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3147:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1229:docs\MIGRATION-PLAN-2026-12-10.md:90:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3148:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1230:docs\MIGRATION-PLAN-2026-12-10.md:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3149:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1231:docs\MIGRATION-PLAN-2026-12-10.md:93:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3150:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1232:docs\MIGRATION-PLAN-2026-12-10.md:143:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3151:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1233:docs\MIGRATION-PLAN-2026-12-10.md:145:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3152:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1234:docs\MIGRATION-PLAN-2026-12-10.md:224:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3153:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1235:docs\SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3154:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1406:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3155:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1436:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3156:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1441:## 2026-12-10 Ã¢â‚¬â€ Claude Code (Phase 1, P1-0 + P0-5)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3157:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1454:- P0-5: `pipeline.main` refuses every non-dry-run invocation with exit code 3 and a message
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3158:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1463:Next owner: Codex review of the P1-0/P0-5 change set.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3159:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2019:    """P0-5: the standalone CLI has no ledger, so it must not submit paid work."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3160:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2945:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3161:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2967:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3162:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2997:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3163:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:3011:90:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3164:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:3012:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3229:tasks\CINEMATIC-UPGRADE\codex-review-phase0-2.md:548:282-Next owner: user â€” go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3231:tasks\CINEMATIC-UPGRADE\codex-review-phase0.md:1488:Next owner: user Ã¢â‚¬â€ go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3232:tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:21:Independent review round 2 of Phase 1 P1-0/P0-5. Read-only; no providers; no edits.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3233:tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:172: rg --files -g '*P0-5*' -g '*P1-0*' -g '*claude-codex*' -g '*AGENTS.md' -g '*qualification*'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3235:tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:699:rg -n 'P1-0|P0-5|round 1' tasks docs
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3236:tasks\CINEMATIC-UPGRADE\codex-review-5.md:416:16:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3237:tasks\CINEMATIC-UPGRADE\codex-review-5.md:438:38:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3238:tasks\CINEMATIC-UPGRADE\codex-review-5.md:468:68:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3239:tasks\CINEMATIC-UPGRADE\codex-review-5.md:484:84:| P0-5 | Standalone spend decision: `pipeline.py` **refuses all paid submission** (render/createTask/upload) until it uses the P3-1 gate and the same capped-approval rule. Offline `--dry-run`, spec validation and scene generation stay available. No override flag exists. | P1-0 | standalone paid commands exit non-zero with a clear message; no path reaches a provider; offline use unaffected | refusal tests for every paid command; offline smoke test | rollback also fail-closed: a revert must not restore paid submission without the gate | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3240:tasks\CINEMATIC-UPGRADE\codex-review-5.md:490:90:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3241:tasks\CINEMATIC-UPGRADE\codex-review-5.md:491:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3242:tasks\CINEMATIC-UPGRADE\codex-review-5.md:493:93:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3243:tasks\CINEMATIC-UPGRADE\codex-review-5.md:543:143:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3244:tasks\CINEMATIC-UPGRADE\codex-review-5.md:545:145:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3245:tasks\CINEMATIC-UPGRADE\codex-review-5.md:624:224:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3246:tasks\CINEMATIC-UPGRADE\codex-review-5.md:810:- B1: P0-5 Ã¢â€ â€ P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3247:tasks\CINEMATIC-UPGRADE\codex-review-5.md:812:- B2: spend rule conflicts Ã¢â‚¬â€ P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3248:tasks\CINEMATIC-UPGRADE\codex-review-5.md:822:- P1-0 deps set to `none`; P0-5 keeps `P1-0` Ã¢â‚¬â€ cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3249:tasks\CINEMATIC-UPGRADE\codex-review-5.md:823:  hand: P1-0 Ã¢â€ â€™ P0-5 Ã¢â€ â€™ P1-1 Ã¢â‚¬Â¦ Ã¢â€ â€™ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3250:tasks\CINEMATIC-UPGRADE\codex-review-5.md:824:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3251:tasks\CINEMATIC-UPGRADE\codex-review-5.md:845:  - P0: P0-5's `--i-understand-no-ledger` escape hatch still allowed paid standalone submission
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3252:tasks\CINEMATIC-UPGRADE\codex-review-5.md:853:- P0-5: standalone `pipeline.py` now refuses **all** paid submission until it uses the P3-1
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3253:tasks\CINEMATIC-UPGRADE\codex-review-5.md:890:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3255:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1633:tasks/CINEMATIC-UPGRADE/codex-review-4.md:337:37:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3256:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1655:tasks/CINEMATIC-UPGRADE/codex-review-4.md:359:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3257:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1671:tasks/CINEMATIC-UPGRADE/codex-review-4.md:375:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3258:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1677:tasks/CINEMATIC-UPGRADE/codex-review-4.md:381:81:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3259:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1678:tasks/CINEMATIC-UPGRADE/codex-review-4.md:382:82:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3260:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1680:tasks/CINEMATIC-UPGRADE/codex-review-4.md:384:84:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3261:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1730:tasks/CINEMATIC-UPGRADE/codex-review-4.md:434:134:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3262:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1732:tasks/CINEMATIC-UPGRADE/codex-review-4.md:436:136:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3263:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1811:tasks/CINEMATIC-UPGRADE/codex-review-4.md:515:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3264:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1853:tasks/CINEMATIC-UPGRADE/codex-review-4.md:557:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3268:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2527:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1231:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3269:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2550:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1254:- B1: P0-5 Ã¢â€ â€ P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3270:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2552:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1256:- B2: spend rule conflicts Ã¢â‚¬â€ P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3271:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2562:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1266:- P1-0 deps set to `none`; P0-5 keeps `P1-0` Ã¢â‚¬â€ cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3272:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2563:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1267:  hand: P1-0 Ã¢â€ â€™ P0-5 Ã¢â€ â€™ P1-1 Ã¢â‚¬Â¦ Ã¢â€ â€™ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3273:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2564:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1268:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3274:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2638:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1342:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3275:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2660:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1364:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3276:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2676:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1380:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3277:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2682:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1386:| P1-0 | Capability registry, single quote function, pre-spend validation (Ã‚Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3278:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2683:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1387:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3279:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2685:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1389:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ãƒâ€”15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3280:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2735:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1439:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3281:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2737:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1441:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3282:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2816:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1520:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3285:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4142:tasks/CINEMATIC-UPGRADE/codex-review-4.md:2846:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3287:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4316:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3020:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3288:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4341:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3045:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3289:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4363:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3067:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3290:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4378:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3082:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3291:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4384:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3088:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (Â§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3292:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4385:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3089:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3293:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4387:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3091:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3294:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4428:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3132:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3295:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4430:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3134:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3296:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4506:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3210:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3299:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5151:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3855:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3300:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5186:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3890:359:65:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3301:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5187:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3891:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3302:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5189:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3893:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3303:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5210:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3914:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3304:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5212:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3916:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3305:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5325:tasks/CINEMATIC-UPGRADE/codex-review-4.md:4029:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3309:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7683:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12828:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3310:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7718:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12863:9837:| P1-0 | Capability registry + single quote function (Â§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3311:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7719:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12864:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3312:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7721:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12866:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3313:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7742:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12887:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3314:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7744:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12889:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3315:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7857:tasks/CINEMATIC-UPGRADE/codex-review-4.md:13002:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3319:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9177:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14322:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3320:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9500:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14645:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3321:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9506:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14651:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3322:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9507:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14652:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3323:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9509:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14654:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3324:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9705:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14850:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command 'Get-FileHash -Algorithm SHA256 docs/AUDIT-2026-12-10.md,docs/MIGRATION-PLAN-2026-12-10.md,docs/SCORECARD-2026-12-10.md,docs/RESEARCH-REGISTER-2026-12-10.md | ForEach-Object { $_.Hash.ToLowerInvariant() }; rg -n '"'def review_binding|def require_review|def cmd_approve|verdict.*APPROVED|P7-0|P0-5|P5-4|P6-2' docs/MIGRATION-PLAN-2026-12-10.md pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3325:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9714:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14859:docs/MIGRATION-PLAN-2026-12-10.md:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3326:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9715:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14860:docs/MIGRATION-PLAN-2026-12-10.md:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3327:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9725:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14870:docs/MIGRATION-PLAN-2026-12-10.md:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3328:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9769:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14914:1. **P0 â€” P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) Â· [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3329:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9813:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14958:1. **P0 â€” P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) Â· [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3330:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9994:1. **Standalone spending.** P0-5 requires every paid `pipeline.py` command to exit nonzero before provider access until it uses the P3-1 financial gate and capped approval. The task specifies no override, refusal tests for every paid command, and a rollback that preserves the refusal. [P0-5](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:84)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3331:tasks\CINEMATIC-UPGRADE\codex-review-5.md:10032:1. **Standalone spending.** P0-5 requires every paid `pipeline.py` command to exit nonzero before provider access until it uses the P3-1 financial gate and capped approval. The task specifies no override, refusal tests for every paid command, and a rollback that preserves the refusal. [P0-5](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:84)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3332:docs\MIGRATION-PLAN-2026-12-10.md:16:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3333:docs\MIGRATION-PLAN-2026-12-10.md:38:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3334:docs\MIGRATION-PLAN-2026-12-10.md:68:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3335:docs\MIGRATION-PLAN-2026-12-10.md:84:| P0-5 | Standalone spend decision: `pipeline.py` **refuses all paid submission** (render/createTask/upload) until it uses the P3-1 gate and the same capped-approval rule. Offline `--dry-run`, spec validation and scene generation stay available. No override flag exists. | P1-0 | standalone paid commands exit non-zero with a clear message; no path reaches a provider; offline use unaffected | refusal tests for every paid command; offline smoke test | rollback also fail-closed: a revert must not restore paid submission without the gate | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3336:docs\MIGRATION-PLAN-2026-12-10.md:90:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3337:docs\MIGRATION-PLAN-2026-12-10.md:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3338:docs\MIGRATION-PLAN-2026-12-10.md:93:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3339:docs\MIGRATION-PLAN-2026-12-10.md:143:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3340:docs\MIGRATION-PLAN-2026-12-10.md:145:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3341:docs\MIGRATION-PLAN-2026-12-10.md:224:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3345:docs\SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3488:## 2026-12-10 Ã¢â‚¬â€ Claude Code (Phase 1, P1-0 + P0-5)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3496:- Wiring: `estimate`, `pending_work`, `stage_clips` reservation and preflight credits all use
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3501:- P0-5: `pipeline.main` refuses every non-dry-run invocation with exit code 3 and a message
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3510:Next owner: Codex review of the P1-0/P0-5 change set.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3514:## 2026-12-11 Ã¢â‚¬â€ Codex (review of P1-0 / P0-5, round 1)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3544:Next owner: Codex round 2 on P1-0/P0-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3832:rg -n '"'stage_clips|_preflight|pending_work|kie_balance|dry_run|preflight_checks' pipelines/blender_kie/short_pipeline.py
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3858:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3873:`preflight_report`, `pending_work` and `reserve` all call this one function.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:3888:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:4088:2251:     pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:4394:rg -n '"'def ffprobe|def previz_ok|def ensure_reference|def pending_work|gate=False|_execute\\(|seedance-2-mini|upload_to_kie\\(' -g '*.py' -g '"'!**/runs/**'"' -g '"'!**/series/**'"' pipelines dashboard
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:4590:pipelines/blender_kie/tests/test_short_pipeline.py:183:    def test_pending_work_skips_paid_previz_when_sculta(self):
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:5098:"""Capability registry and quote contract (P1-0)."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:5387:2121: def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:5408:156:     """P0-5: the standalone CLI has no ledger, so it must not submit paid work."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:5682:rg -n '"'preflight_report|pending_work' dashboard/probe.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6134:68:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6187:1. **High â€” Round 1 partly closed. The KIE balance check now requires 144 credits per fresh 15 s clip, but dollar preflight still undercounts the retry.** The 100/150-credit test exercises the balance check in both directions. `pending_work` still applies the old 10% buffer to the KIE base cost, so one fresh clip with its other assets ready passes dollar preflight at **$0.40**, while the quote specifies **$0.72** for the first attempt plus retry. The per-attempt ledger cap still applies. Use the quoted retry allowance in dollar preflight and account for which attempts remain on resume. [Pending budget](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2166) Â· [KIE balance check](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2270) Â· [100/150-credit test](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/tests/test_short_pipeline.py:401)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6189:2. **High â€” New resume blocker. Preflight can pass before the clip stage rejects an unqualified model.** When every clip is accepted or covered by a recorded KIE task, `pending_work` can report zero KIE tasks and preflight skips the capability check. `_execute` can then spend on outstanding JANCTION or ElevenLabs work before `stage_clips` unconditionally requests a spend quote and aborts. The same quote blocks polling or finalizing an existing task even when no new KIE submission is needed. I found no short, long, or standalone CLI path that submits a new KIE task without qualification. Let existing tasks be polled and finalized, enforce qualification at new submission, and make preflight account for any retry that resume can submit. [Pending-task classification](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2151) Â· [Execution order](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2331) Â· [Clip-stage quote](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1697)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6223:1. **High â€” Round 1 partly closed. The KIE balance check now requires 144 credits per fresh 15 s clip, but dollar preflight still undercounts the retry.** The 100/150-credit test exercises the balance check in both directions. `pending_work` still applies the old 10% buffer to the KIE base cost, so one fresh clip with its other assets ready passes dollar preflight at **$0.40**, while the quote specifies **$0.72** for the first attempt plus retry. The per-attempt ledger cap still applies. Use the quoted retry allowance in dollar preflight and account for which attempts remain on resume. [Pending budget](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2166) Â· [KIE balance check](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2270) Â· [100/150-credit test](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/tests/test_short_pipeline.py:401)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6225:2. **High â€” New resume blocker. Preflight can pass before the clip stage rejects an unqualified model.** When every clip is accepted or covered by a recorded KIE task, `pending_work` can report zero KIE tasks and preflight skips the capability check. `_execute` can then spend on outstanding JANCTION or ElevenLabs work before `stage_clips` unconditionally requests a spend quote and aborts. The same quote blocks polling or finalizing an existing task even when no new KIE submission is needed. I found no short, long, or standalone CLI path that submits a new KIE task without qualification. Let existing tasks be polled and finalized, enforce qualification at new submission, and make preflight account for any retry that resume can submit. [Pending-task classification](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2151) Â· [Execution order](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2331) Â· [Clip-stage quote](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1697)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6268:139:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6269:162:- B1: P0-5 ↔ P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6270:164:- B2: spend rule conflicts — P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6271:174:- P1-0 deps set to `none`; P0-5 keeps `P1-0` — cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6272:175:  hand: P1-0 → P0-5 → P1-1 … → P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6273:176:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6274:197:  - P0: P0-5's `--i-understand-no-ledger` escape hatch still allowed paid standalone submission
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6275:205:- P0-5: standalone `pipeline.py` now refuses **all** paid submission until it uses the P3-1
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6276:225:- Round-4 blockers **closed**: P0-5 fail-closed paid submission with no override and a
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6277:282:Next owner: user — go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6280:320:Phase 0 is complete and reviewed. Next owner: user — go/no-go on Phase 1 (P1-0).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6281:324:## 2026-12-10 — Claude Code (Phase 1, P1-0 + P0-5)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6282:337:- P0-5: `pipeline.main` refuses every non-dry-run invocation with exit code 3 and a message
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6283:346:Next owner: Codex review of the P1-0/P0-5 change set.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6284:350:## 2026-12-11 — Codex (review of P1-0 / P0-5, round 1)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6285:380:Next owner: Codex round 2 on P1-0/P0-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6286:384:## 2026-12-11 — Codex (P1-0/P0-5 review, round 2)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6287:407:Next owner: Codex round 3 on P1-0/P0-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6734:## 2026-12-11 â€” Codex (P1-0/P0-5 review, round 2)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6744:- `pending_work` now charges each pending KIE task `base + retry_allowance` in dollars; the
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6757:Next owner: Codex round 3 on P1-0/P0-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6898:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'def commit|def _kie_actual|def uploads|def pending_work|def op_key' pipelines/blender_kie/long_pipeline.py; Get-Content pipelines/blender_kie/long_pipeline.py | Select-Object -Skip 2117 -First 34; Get-Content pipelines/blender_kie/long_pipeline.py | Select-Object -Skip 674 -First 64; Get-Content docs/MIGRATION-PLAN-2026-12-10.md | Select-Object -Skip 45 -First 24" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6942:    print(\"resume preflight\", report[\"ok\"], report[\"failed\"], \"pending\", lp.pending_work(series, run, \"sculta\")[\"kie_tasks\"])
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6952:    print(\"pending after terminal result\", lp.pending_work(series, run, \"sculta\"))
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:6996:2127:def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:7006:def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:7102:`preflight_report`, `pending_work` and `reserve` all call this one function.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:7117:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:7210:    print(\"resume preflight\", report[\"ok\"], report[\"failed\"], \"pending\", lp.pending_work(series, run, \"sculta\")[\"kie_tasks\"])
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:7400:    print(\"first-attempt plus retry\", lp.pending_work(series, run, \"sculta\"))
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:7496:3. **Medium — Settlement can discard the measured reference cost.** With an accepted **15.1 s** reference and a poll response that omits `creditsConsumed`, the ledger reserved **$0.3612** but committed **$0.3600**. Use the existing attempt’s recorded reservation as the settlement fallback. That also allows resume to settle without probing the reference again or requiring a spend qualification. [Settlement fallback](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1615) · [Nominal base quote](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1704)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-3.md:7529:3. **Medium — Settlement can discard the measured reference cost.** With an accepted **15.1 s** reference and a poll response that omits `creditsConsumed`, the ledger reserved **$0.3612** but committed **$0.3600**. Use the existing attempt’s recorded reservation as the settlement fallback. That also allows resume to settle without probing the reference again or requiring a spend qualification. [Settlement fallback](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1615) · [Nominal base quote](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1704)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:21:Independent review round 2 of Phase 1 P1-0/P0-5. Read-only; no providers; no edits.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:172: rg --files -g '*P0-5*' -g '*P1-0*' -g '*claude-codex*' -g '*AGENTS.md' -g '*qualification*'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:699:rg -n 'P1-0|P0-5|round 1' tasks docs
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:723:tasks\CINEMATIC-UPGRADE\claude-codex.md:139:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:724:tasks\CINEMATIC-UPGRADE\claude-codex.md:162:- B1: P0-5 ↔ P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:725:tasks\CINEMATIC-UPGRADE\claude-codex.md:164:- B2: spend rule conflicts — P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:726:tasks\CINEMATIC-UPGRADE\claude-codex.md:174:- P1-0 deps set to `none`; P0-5 keeps `P1-0` — cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:727:tasks\CINEMATIC-UPGRADE\claude-codex.md:175:  hand: P1-0 → P0-5 → P1-1 … → P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:728:tasks\CINEMATIC-UPGRADE\claude-codex.md:176:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:729:tasks\CINEMATIC-UPGRADE\claude-codex.md:197:  - P0: P0-5's `--i-understand-no-ledger` escape hatch still allowed paid standalone submission
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:730:tasks\CINEMATIC-UPGRADE\claude-codex.md:205:- P0-5: standalone `pipeline.py` now refuses **all** paid submission until it uses the P3-1
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:731:tasks\CINEMATIC-UPGRADE\claude-codex.md:225:- Round-4 blockers **closed**: P0-5 fail-closed paid submission with no override and a
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:732:tasks\CINEMATIC-UPGRADE\claude-codex.md:282:Next owner: user — go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:734:tasks\CINEMATIC-UPGRADE\claude-codex.md:320:Phase 0 is complete and reviewed. Next owner: user — go/no-go on Phase 1 (P1-0).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:735:tasks\CINEMATIC-UPGRADE\claude-codex.md:324:## 2026-12-10 — Claude Code (Phase 1, P1-0 + P0-5)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:736:tasks\CINEMATIC-UPGRADE\claude-codex.md:337:- P0-5: `pipeline.main` refuses every non-dry-run invocation with exit code 3 and a message
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:737:tasks\CINEMATIC-UPGRADE\claude-codex.md:346:Next owner: Codex review of the P1-0/P0-5 change set.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:738:tasks\CINEMATIC-UPGRADE\claude-codex.md:350:## 2026-12-11 — Codex (review of P1-0 / P0-5, round 1)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:739:tasks\CINEMATIC-UPGRADE\claude-codex.md:380:Next owner: Codex round 2 on P1-0/P0-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:771:tasks\CINEMATIC-UPGRADE\codex-review-2.md:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:772:tasks\CINEMATIC-UPGRADE\codex-review-2.md:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:773:tasks\CINEMATIC-UPGRADE\codex-review-2.md:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:774:tasks\CINEMATIC-UPGRADE\codex-review-2.md:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:775:tasks\CINEMATIC-UPGRADE\codex-review-2.md:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:776:tasks\CINEMATIC-UPGRADE\codex-review-2.md:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:777:tasks\CINEMATIC-UPGRADE\codex-review-2.md:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:782:tasks\CINEMATIC-UPGRADE\codex-review-2.md:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:786:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:787:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:788:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:789:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:790:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:791:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:792:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:797:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1093:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:799:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1267:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:800:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1292:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:801:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1314:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:802:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1329:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:803:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1335:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:804:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1336:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:805:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1338:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:806:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1379:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:807:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1381:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:808:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1457:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:811:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2102:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:812:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2137:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:813:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2138:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:814:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2140:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:815:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2161:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:816:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2163:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:817:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2276:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:822:tasks\CINEMATIC-UPGRADE\codex-review-3.md:3322:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:826:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11580:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:827:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11615:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:828:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11616:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:829:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11618:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:830:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11639:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:831:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11641:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:832:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11754:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:836:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13074:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:837:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13397:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:838:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13403:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:839:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13404:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:840:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13406:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:841:tasks\CINEMATIC-UPGRADE\codex-review-4.md:337:37:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:842:tasks\CINEMATIC-UPGRADE\codex-review-4.md:359:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:843:tasks\CINEMATIC-UPGRADE\codex-review-4.md:375:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:844:tasks\CINEMATIC-UPGRADE\codex-review-4.md:381:81:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:845:tasks\CINEMATIC-UPGRADE\codex-review-4.md:382:82:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:846:tasks\CINEMATIC-UPGRADE\codex-review-4.md:384:84:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:847:tasks\CINEMATIC-UPGRADE\codex-review-4.md:434:134:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:848:tasks\CINEMATIC-UPGRADE\codex-review-4.md:436:136:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:849:tasks\CINEMATIC-UPGRADE\codex-review-4.md:515:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:850:tasks\CINEMATIC-UPGRADE\codex-review-4.md:557:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:854:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1231:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:855:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1254:- B1: P0-5 â†” P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:856:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1256:- B2: spend rule conflicts â€” P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:857:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1266:- P1-0 deps set to `none`; P0-5 keeps `P1-0` â€” cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:858:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1267:  hand: P1-0 â†’ P0-5 â†’ P1-1 â€¦ â†’ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:859:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1268:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:860:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1342:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:861:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1364:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:862:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1380:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:863:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1386:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:864:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1387:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:865:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1389:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:866:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1439:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:867:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1441:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:868:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1520:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:871:tasks\CINEMATIC-UPGRADE\codex-review-4.md:2846:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:873:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3020:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:874:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3045:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:875:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3067:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:876:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3082:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:877:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3088:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:878:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3089:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:879:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3091:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:880:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3132:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:881:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3134:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:882:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3210:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:885:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3855:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:886:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3890:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:887:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3891:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:888:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3893:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:889:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3914:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:890:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3916:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:891:tasks\CINEMATIC-UPGRADE\codex-review-4.md:4029:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:896:tasks\CINEMATIC-UPGRADE\codex-review-4.md:5075:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:900:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12828:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:901:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12863:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:902:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12864:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:903:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12866:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:904:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12887:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:905:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12889:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:906:tasks\CINEMATIC-UPGRADE\codex-review-4.md:13002:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:910:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14322:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:911:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14645:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:912:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14651:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:913:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14652:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:914:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14654:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:915:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14850:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command 'Get-FileHash -Algorithm SHA256 docs/AUDIT-2026-12-10.md,docs/MIGRATION-PLAN-2026-12-10.md,docs/SCORECARD-2026-12-10.md,docs/RESEARCH-REGISTER-2026-12-10.md | ForEach-Object { $_.Hash.ToLowerInvariant() }; rg -n '"'def review_binding|def require_review|def cmd_approve|verdict.*APPROVED|P7-0|P0-5|P5-4|P6-2' docs/MIGRATION-PLAN-2026-12-10.md pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:916:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14859:docs/MIGRATION-PLAN-2026-12-10.md:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:917:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14860:docs/MIGRATION-PLAN-2026-12-10.md:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:918:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14870:docs/MIGRATION-PLAN-2026-12-10.md:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:919:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14914:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:920:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14958:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:921:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:21:Independent code review of Phase 1 P1-0 + P0-5. Read-only; no providers; no edits.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:922:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:28:3. P0-5: every non-dry-run standalone command exits non-zero before provider access; dry-run still works; no override flag; tests prove subprocess.run is not called.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:924:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:828:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command "Get-Content .claude/skills/ticket-collaboration/SKILL.md; rg -n 'P1-0|P0-5' tasks docs" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:925:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:907:"""Capability registry and quote contract (P1-0)."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:926:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1016:tasks\CINEMATIC-UPGRADE\claude-codex.md:139:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:927:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1017:tasks\CINEMATIC-UPGRADE\claude-codex.md:162:- B1: P0-5 ↔ P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:928:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1018:tasks\CINEMATIC-UPGRADE\claude-codex.md:164:- B2: spend rule conflicts — P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:929:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1019:tasks\CINEMATIC-UPGRADE\claude-codex.md:174:- P1-0 deps set to `none`; P0-5 keeps `P1-0` — cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:930:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1020:tasks\CINEMATIC-UPGRADE\claude-codex.md:175:  hand: P1-0 → P0-5 → P1-1 … → P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:931:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1021:tasks\CINEMATIC-UPGRADE\claude-codex.md:176:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:932:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1022:tasks\CINEMATIC-UPGRADE\claude-codex.md:197:  - P0: P0-5's `--i-understand-no-ledger` escape hatch still allowed paid standalone submission
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:933:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1023:tasks\CINEMATIC-UPGRADE\claude-codex.md:205:- P0-5: standalone `pipeline.py` now refuses **all** paid submission until it uses the P3-1
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:934:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1024:tasks\CINEMATIC-UPGRADE\claude-codex.md:225:- Round-4 blockers **closed**: P0-5 fail-closed paid submission with no override and a
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:935:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1025:tasks\CINEMATIC-UPGRADE\claude-codex.md:282:Next owner: user — go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:936:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1026:tasks\CINEMATIC-UPGRADE\claude-codex.md:320:Phase 0 is complete and reviewed. Next owner: user — go/no-go on Phase 1 (P1-0).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:937:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1027:tasks\CINEMATIC-UPGRADE\claude-codex.md:324:## 2026-12-10 — Claude Code (Phase 1, P1-0 + P0-5)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:938:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1028:tasks\CINEMATIC-UPGRADE\claude-codex.md:337:- P0-5: `pipeline.main` refuses every non-dry-run invocation with exit code 3 and a message
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:939:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1029:tasks\CINEMATIC-UPGRADE\claude-codex.md:346:Next owner: Codex review of the P1-0/P0-5 change set.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:940:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1030:tasks\CINEMATIC-UPGRADE\codex-review-2.md:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:941:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1031:tasks\CINEMATIC-UPGRADE\codex-review-2.md:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:942:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1032:tasks\CINEMATIC-UPGRADE\codex-review-2.md:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:943:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1033:tasks\CINEMATIC-UPGRADE\codex-review-2.md:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:944:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1034:tasks\CINEMATIC-UPGRADE\codex-review-2.md:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:945:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1035:tasks\CINEMATIC-UPGRADE\codex-review-2.md:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:946:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1036:tasks\CINEMATIC-UPGRADE\codex-review-2.md:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:947:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1037:tasks\CINEMATIC-UPGRADE\codex-review-2.md:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:948:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1038:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:949:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1039:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:950:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1040:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:951:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1041:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:952:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1042:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:953:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1043:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:954:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1044:tasks\CINEMATIC-UPGRADE\codex-review-2.md:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:955:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1045:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1093:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:956:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1046:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1267:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:957:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1047:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1292:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:958:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1048:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1314:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:959:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1049:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1329:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:960:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1050:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1335:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:961:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1051:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1336:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:962:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1052:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1338:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:963:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1053:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1379:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:964:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1054:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1381:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:965:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1055:tasks\CINEMATIC-UPGRADE\codex-review-3.md:1457:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:966:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1056:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2102:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:967:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1057:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2137:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:968:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1058:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2138:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:969:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1059:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2140:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:970:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1060:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2161:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:971:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1061:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2163:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:972:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1062:tasks\CINEMATIC-UPGRADE\codex-review-3.md:2276:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:973:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1063:tasks\CINEMATIC-UPGRADE\codex-review-3.md:3322:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:974:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1064:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11580:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:975:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1065:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11615:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:976:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1066:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11616:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:977:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1067:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11618:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:978:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1068:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11639:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:979:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1069:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11641:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:980:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1070:tasks\CINEMATIC-UPGRADE\codex-review-3.md:11754:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:981:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1071:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13074:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:982:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1072:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13397:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:983:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1073:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13403:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:984:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1074:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13404:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:985:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1075:tasks\CINEMATIC-UPGRADE\codex-review-3.md:13406:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:986:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1076:tasks\CINEMATIC-UPGRADE\codex-review-4.md:337:37:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:987:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1077:tasks\CINEMATIC-UPGRADE\codex-review-4.md:359:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:988:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1078:tasks\CINEMATIC-UPGRADE\codex-review-4.md:375:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:989:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1079:tasks\CINEMATIC-UPGRADE\codex-review-4.md:381:81:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:990:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1080:tasks\CINEMATIC-UPGRADE\codex-review-4.md:382:82:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:991:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1081:tasks\CINEMATIC-UPGRADE\codex-review-4.md:384:84:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:992:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1082:tasks\CINEMATIC-UPGRADE\codex-review-4.md:434:134:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:993:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1083:tasks\CINEMATIC-UPGRADE\codex-review-4.md:436:136:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:994:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1084:tasks\CINEMATIC-UPGRADE\codex-review-4.md:515:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:995:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1085:tasks\CINEMATIC-UPGRADE\codex-review-4.md:557:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:996:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1086:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1231:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:997:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1087:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1254:- B1: P0-5 â†” P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:998:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1088:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1256:- B2: spend rule conflicts â€” P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:999:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1089:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1266:- P1-0 deps set to `none`; P0-5 keeps `P1-0` â€” cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1000:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1090:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1267:  hand: P1-0 â†’ P0-5 â†’ P1-1 â€¦ â†’ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1001:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1091:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1268:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1002:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1092:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1342:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1003:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1093:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1364:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1004:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1094:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1380:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1005:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1095:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1386:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1006:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1096:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1387:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1007:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1097:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1389:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1008:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1098:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1439:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1009:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1099:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1441:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1010:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1100:tasks\CINEMATIC-UPGRADE\codex-review-4.md:1520:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1011:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1101:tasks\CINEMATIC-UPGRADE\codex-review-4.md:2846:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1012:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1102:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3020:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1013:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1103:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3045:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1014:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1104:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3067:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1015:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1105:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3082:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1016:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1106:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3088:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1017:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1107:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3089:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1018:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1108:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3091:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1019:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1109:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3132:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1020:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1110:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3134:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1021:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1111:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3210:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1022:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1112:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3855:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1023:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1113:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3890:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1024:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1114:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3891:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1025:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1115:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3893:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1026:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1116:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3914:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1027:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1117:tasks\CINEMATIC-UPGRADE\codex-review-4.md:3916:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1028:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1118:tasks\CINEMATIC-UPGRADE\codex-review-4.md:4029:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1029:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1119:tasks\CINEMATIC-UPGRADE\codex-review-4.md:5075:1544:docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1030:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1120:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12828:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1031:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1121:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12863:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1032:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1122:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12864:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1033:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1123:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12866:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1034:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1124:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12887:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1035:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1125:tasks\CINEMATIC-UPGRADE\codex-review-4.md:12889:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1036:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1126:tasks\CINEMATIC-UPGRADE\codex-review-4.md:13002:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1037:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1127:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14322:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1038:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1128:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14645:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1039:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1129:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14651:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1040:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1130:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14652:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1041:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1131:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14654:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1042:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1132:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14850:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command 'Get-FileHash -Algorithm SHA256 docs/AUDIT-2026-12-10.md,docs/MIGRATION-PLAN-2026-12-10.md,docs/SCORECARD-2026-12-10.md,docs/RESEARCH-REGISTER-2026-12-10.md | ForEach-Object { $_.Hash.ToLowerInvariant() }; rg -n '"'def review_binding|def require_review|def cmd_approve|verdict.*APPROVED|P7-0|P0-5|P5-4|P6-2' docs/MIGRATION-PLAN-2026-12-10.md pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1043:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1133:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14859:docs/MIGRATION-PLAN-2026-12-10.md:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1044:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1134:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14860:docs/MIGRATION-PLAN-2026-12-10.md:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1045:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1135:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14870:docs/MIGRATION-PLAN-2026-12-10.md:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1046:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1136:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14914:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1047:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1137:tasks\CINEMATIC-UPGRADE\codex-review-4.md:14958:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1048:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1138:tasks\CINEMATIC-UPGRADE\codex-review-5.md:416:16:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1049:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1139:tasks\CINEMATIC-UPGRADE\codex-review-5.md:438:38:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1050:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1140:tasks\CINEMATIC-UPGRADE\codex-review-5.md:468:68:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1051:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1141:tasks\CINEMATIC-UPGRADE\codex-review-5.md:484:84:| P0-5 | Standalone spend decision: `pipeline.py` **refuses all paid submission** (render/createTask/upload) until it uses the P3-1 gate and the same capped-approval rule. Offline `--dry-run`, spec validation and scene generation stay available. No override flag exists. | P1-0 | standalone paid commands exit non-zero with a clear message; no path reaches a provider; offline use unaffected | refusal tests for every paid command; offline smoke test | rollback also fail-closed: a revert must not restore paid submission without the gate | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1052:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1142:tasks\CINEMATIC-UPGRADE\codex-review-5.md:490:90:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1053:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1143:tasks\CINEMATIC-UPGRADE\codex-review-5.md:491:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1054:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1144:tasks\CINEMATIC-UPGRADE\codex-review-5.md:493:93:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1055:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1145:tasks\CINEMATIC-UPGRADE\codex-review-5.md:543:143:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1056:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1146:tasks\CINEMATIC-UPGRADE\codex-review-5.md:545:145:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1057:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1147:tasks\CINEMATIC-UPGRADE\codex-review-5.md:624:224:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1058:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1148:tasks\CINEMATIC-UPGRADE\codex-review-5.md:810:- B1: P0-5 â†” P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1059:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1149:tasks\CINEMATIC-UPGRADE\codex-review-5.md:812:- B2: spend rule conflicts â€” P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1060:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1150:tasks\CINEMATIC-UPGRADE\codex-review-5.md:822:- P1-0 deps set to `none`; P0-5 keeps `P1-0` â€” cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1061:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1151:tasks\CINEMATIC-UPGRADE\codex-review-5.md:823:  hand: P1-0 â†’ P0-5 â†’ P1-1 â€¦ â†’ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1062:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1152:tasks\CINEMATIC-UPGRADE\codex-review-5.md:824:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1063:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1153:tasks\CINEMATIC-UPGRADE\codex-review-5.md:845:  - P0: P0-5's `--i-understand-no-ledger` escape hatch still allowed paid standalone submission
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1064:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1154:tasks\CINEMATIC-UPGRADE\codex-review-5.md:853:- P0-5: standalone `pipeline.py` now refuses **all** paid submission until it uses the P3-1
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1065:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1155:tasks\CINEMATIC-UPGRADE\codex-review-5.md:890:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1066:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1156:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1633:tasks/CINEMATIC-UPGRADE/codex-review-4.md:337:37:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1067:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1157:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1655:tasks/CINEMATIC-UPGRADE/codex-review-4.md:359:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1068:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1158:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1671:tasks/CINEMATIC-UPGRADE/codex-review-4.md:375:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1069:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1159:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1677:tasks/CINEMATIC-UPGRADE/codex-review-4.md:381:81:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1070:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1160:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1678:tasks/CINEMATIC-UPGRADE/codex-review-4.md:382:82:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1071:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1161:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1680:tasks/CINEMATIC-UPGRADE/codex-review-4.md:384:84:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1072:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1162:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1730:tasks/CINEMATIC-UPGRADE/codex-review-4.md:434:134:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1073:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1163:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1732:tasks/CINEMATIC-UPGRADE/codex-review-4.md:436:136:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1074:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1164:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1811:tasks/CINEMATIC-UPGRADE/codex-review-4.md:515:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1075:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1165:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1853:tasks/CINEMATIC-UPGRADE/codex-review-4.md:557:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1076:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1166:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2527:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1231:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1077:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1167:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2550:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1254:- B1: P0-5 â†” P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1078:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1168:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2552:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1256:- B2: spend rule conflicts â€” P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1079:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1169:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2562:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1266:- P1-0 deps set to `none`; P0-5 keeps `P1-0` â€” cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1080:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1170:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2563:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1267:  hand: P1-0 â†’ P0-5 â†’ P1-1 â€¦ â†’ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1081:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1171:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2564:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1268:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1082:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1172:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2638:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1342:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1083:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1173:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2660:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1364:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1084:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1174:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2676:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1380:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1085:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1175:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2682:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1386:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1086:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1176:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2683:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1387:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1087:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1177:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2685:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1389:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1088:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1178:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2735:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1439:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1089:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1179:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2737:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1441:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1090:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1180:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2816:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1520:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1091:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1181:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4142:tasks/CINEMATIC-UPGRADE/codex-review-4.md:2846:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1092:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1182:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4316:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3020:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1093:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1183:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4341:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3045:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1094:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1184:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4363:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3067:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1095:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1185:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4378:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3082:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1096:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1186:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4384:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3088:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1097:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1187:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4385:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3089:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1098:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1188:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4387:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3091:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1099:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1189:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4428:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3132:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1100:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1190:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4430:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3134:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1101:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1191:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4506:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3210:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1102:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1192:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5151:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3855:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1103:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1193:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5186:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3890:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1104:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1194:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5187:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3891:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1105:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1195:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5189:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3893:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1106:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1196:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5210:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3914:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1107:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1197:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5212:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3916:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1108:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1198:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5325:tasks/CINEMATIC-UPGRADE/codex-review-4.md:4029:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1109:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1199:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7683:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12828:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1110:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1200:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7718:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12863:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1111:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1201:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7719:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12864:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1112:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1202:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7721:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12866:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1113:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1203:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7742:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12887:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1114:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1204:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7744:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12889:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1115:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1205:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7857:tasks/CINEMATIC-UPGRADE/codex-review-4.md:13002:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1116:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1206:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9177:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14322:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1117:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1207:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9500:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14645:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1118:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1208:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9506:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14651:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1119:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1209:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9507:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14652:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1120:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1210:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9509:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14654:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1121:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1211:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9705:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14850:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command 'Get-FileHash -Algorithm SHA256 docs/AUDIT-2026-12-10.md,docs/MIGRATION-PLAN-2026-12-10.md,docs/SCORECARD-2026-12-10.md,docs/RESEARCH-REGISTER-2026-12-10.md | ForEach-Object { $_.Hash.ToLowerInvariant() }; rg -n '"'def review_binding|def require_review|def cmd_approve|verdict.*APPROVED|P7-0|P0-5|P5-4|P6-2' docs/MIGRATION-PLAN-2026-12-10.md pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1122:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1212:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9714:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14859:docs/MIGRATION-PLAN-2026-12-10.md:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1123:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1213:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9715:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14860:docs/MIGRATION-PLAN-2026-12-10.md:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1124:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1214:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9725:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14870:docs/MIGRATION-PLAN-2026-12-10.md:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1125:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1215:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9769:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14914:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1126:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1216:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9813:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14958:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1127:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1217:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9994:1. **Standalone spending.** P0-5 requires every paid `pipeline.py` command to exit nonzero before provider access until it uses the P3-1 financial gate and capped approval. The task specifies no override, refusal tests for every paid command, and a rollback that preserves the refusal. [P0-5](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:84)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1128:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1218:tasks\CINEMATIC-UPGRADE\codex-review-5.md:10032:1. **Standalone spending.** P0-5 requires every paid `pipeline.py` command to exit nonzero before provider access until it uses the P3-1 financial gate and capped approval. The task specifies no override, refusal tests for every paid command, and a rollback that preserves the refusal. [P0-5](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:84)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1129:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1219:tasks\CINEMATIC-UPGRADE\codex-review-phase0-2.md:548:282-Next owner: user — go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1130:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1220:tasks\CINEMATIC-UPGRADE\codex-review-phase0.md:1488:Next owner: user â€” go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1131:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1221:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:21:Independent code review of Phase 1 P1-0 + P0-5. Read-only; no providers; no edits.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1132:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1222:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:28:3. P0-5: every non-dry-run standalone command exits non-zero before provider access; dry-run still works; no override flag; tests prove subprocess.run is not called.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1133:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1223:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:828:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command "Get-Content .claude/skills/ticket-collaboration/SKILL.md; rg -n 'P1-0|P0-5' tasks docs" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1134:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1224:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:907:"""Capability registry and quote contract (P1-0)."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1135:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1225:docs\MIGRATION-PLAN-2026-12-10.md:16:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1136:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1226:docs\MIGRATION-PLAN-2026-12-10.md:38:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1137:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1227:docs\MIGRATION-PLAN-2026-12-10.md:68:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1138:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1228:docs\MIGRATION-PLAN-2026-12-10.md:84:| P0-5 | Standalone spend decision: `pipeline.py` **refuses all paid submission** (render/createTask/upload) until it uses the P3-1 gate and the same capped-approval rule. Offline `--dry-run`, spec validation and scene generation stay available. No override flag exists. | P1-0 | standalone paid commands exit non-zero with a clear message; no path reaches a provider; offline use unaffected | refusal tests for every paid command; offline smoke test | rollback also fail-closed: a revert must not restore paid submission without the gate | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1139:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1229:docs\MIGRATION-PLAN-2026-12-10.md:90:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1140:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1230:docs\MIGRATION-PLAN-2026-12-10.md:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1141:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1231:docs\MIGRATION-PLAN-2026-12-10.md:93:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1142:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1232:docs\MIGRATION-PLAN-2026-12-10.md:143:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1143:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1233:docs\MIGRATION-PLAN-2026-12-10.md:145:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1144:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1234:docs\MIGRATION-PLAN-2026-12-10.md:224:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1145:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1235:docs\SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1146:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1406:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1147:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1436:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1148:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1441:## 2026-12-10 â€” Claude Code (Phase 1, P1-0 + P0-5)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1149:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1454:- P0-5: `pipeline.main` refuses every non-dry-run invocation with exit code 3 and a message
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1150:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:1463:Next owner: Codex review of the P1-0/P0-5 change set.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1151:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2019:    """P0-5: the standalone CLI has no ledger, so it must not submit paid work."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1152:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2945:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1153:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2967:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1154:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:2997:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1155:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:3011:90:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1156:tasks\CINEMATIC-UPGRADE\codex-review-p1-0.md:3012:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1221:tasks\CINEMATIC-UPGRADE\codex-review-phase0-2.md:548:282-Next owner: user — go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1223:tasks\CINEMATIC-UPGRADE\codex-review-phase0.md:1488:Next owner: user â€” go/no-go on Phase 1 (P1-0 capability registry and quote function).
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1224:tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:21:Independent review round 2 of Phase 1 P1-0/P0-5. Read-only; no providers; no edits.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1225:tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:172: rg --files -g '*P0-5*' -g '*P1-0*' -g '*claude-codex*' -g '*AGENTS.md' -g '*qualification*'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1227:tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:699:rg -n 'P1-0|P0-5|round 1' tasks docs
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1228:tasks\CINEMATIC-UPGRADE\codex-review-5.md:416:16:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1229:tasks\CINEMATIC-UPGRADE\codex-review-5.md:438:38:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1230:tasks\CINEMATIC-UPGRADE\codex-review-5.md:468:68:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1231:tasks\CINEMATIC-UPGRADE\codex-review-5.md:484:84:| P0-5 | Standalone spend decision: `pipeline.py` **refuses all paid submission** (render/createTask/upload) until it uses the P3-1 gate and the same capped-approval rule. Offline `--dry-run`, spec validation and scene generation stay available. No override flag exists. | P1-0 | standalone paid commands exit non-zero with a clear message; no path reaches a provider; offline use unaffected | refusal tests for every paid command; offline smoke test | rollback also fail-closed: a revert must not restore paid submission without the gate | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1232:tasks\CINEMATIC-UPGRADE\codex-review-5.md:490:90:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1233:tasks\CINEMATIC-UPGRADE\codex-review-5.md:491:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1234:tasks\CINEMATIC-UPGRADE\codex-review-5.md:493:93:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1235:tasks\CINEMATIC-UPGRADE\codex-review-5.md:543:143:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1236:tasks\CINEMATIC-UPGRADE\codex-review-5.md:545:145:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1237:tasks\CINEMATIC-UPGRADE\codex-review-5.md:624:224:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1238:tasks\CINEMATIC-UPGRADE\codex-review-5.md:810:- B1: P0-5 â†” P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1239:tasks\CINEMATIC-UPGRADE\codex-review-5.md:812:- B2: spend rule conflicts â€” P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1240:tasks\CINEMATIC-UPGRADE\codex-review-5.md:822:- P1-0 deps set to `none`; P0-5 keeps `P1-0` â€” cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1241:tasks\CINEMATIC-UPGRADE\codex-review-5.md:823:  hand: P1-0 â†’ P0-5 â†’ P1-1 â€¦ â†’ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1242:tasks\CINEMATIC-UPGRADE\codex-review-5.md:824:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1243:tasks\CINEMATIC-UPGRADE\codex-review-5.md:845:  - P0: P0-5's `--i-understand-no-ledger` escape hatch still allowed paid standalone submission
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1244:tasks\CINEMATIC-UPGRADE\codex-review-5.md:853:- P0-5: standalone `pipeline.py` now refuses **all** paid submission until it uses the P3-1
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1245:tasks\CINEMATIC-UPGRADE\codex-review-5.md:890:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1247:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1633:tasks/CINEMATIC-UPGRADE/codex-review-4.md:337:37:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1248:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1655:tasks/CINEMATIC-UPGRADE/codex-review-4.md:359:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1249:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1671:tasks/CINEMATIC-UPGRADE/codex-review-4.md:375:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1250:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1677:tasks/CINEMATIC-UPGRADE/codex-review-4.md:381:81:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1251:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1678:tasks/CINEMATIC-UPGRADE/codex-review-4.md:382:82:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1252:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1680:tasks/CINEMATIC-UPGRADE/codex-review-4.md:384:84:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1253:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1730:tasks/CINEMATIC-UPGRADE/codex-review-4.md:434:134:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1254:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1732:tasks/CINEMATIC-UPGRADE/codex-review-4.md:436:136:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1255:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1811:tasks/CINEMATIC-UPGRADE/codex-review-4.md:515:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1256:tasks\CINEMATIC-UPGRADE\codex-review-5.md:1853:tasks/CINEMATIC-UPGRADE/codex-review-4.md:557:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1260:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2527:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1231:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1261:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2550:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1254:- B1: P0-5 â†” P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1262:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2552:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1256:- B2: spend rule conflicts â€” P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1263:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2562:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1266:- P1-0 deps set to `none`; P0-5 keeps `P1-0` â€” cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1264:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2563:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1267:  hand: P1-0 â†’ P0-5 â†’ P1-1 â€¦ â†’ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1265:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2564:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1268:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1266:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2638:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1342:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1267:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2660:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1364:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1268:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2676:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1380:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1269:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2682:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1386:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1270:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2683:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1387:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1271:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2685:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1389:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1272:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2735:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1439:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1273:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2737:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1441:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1274:tasks\CINEMATIC-UPGRADE\codex-review-5.md:2816:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1520:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1277:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4142:tasks/CINEMATIC-UPGRADE/codex-review-4.md:2846:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1279:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4316:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3020:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1280:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4341:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3045:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1281:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4363:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3067:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1282:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4378:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3082:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1283:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4384:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3088:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1284:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4385:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3089:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1285:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4387:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3091:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1286:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4428:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3132:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1287:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4430:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3134:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1288:tasks\CINEMATIC-UPGRADE\codex-review-5.md:4506:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3210:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1291:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5151:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3855:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1292:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5186:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3890:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1293:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5187:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3891:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1294:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5189:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3893:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1295:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5210:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3914:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1296:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5212:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3916:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1297:tasks\CINEMATIC-UPGRADE\codex-review-5.md:5325:tasks/CINEMATIC-UPGRADE/codex-review-4.md:4029:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1301:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7683:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12828:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1302:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7718:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12863:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1303:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7719:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12864:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1304:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7721:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12866:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1305:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7742:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12887:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1306:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7744:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12889:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1307:tasks\CINEMATIC-UPGRADE\codex-review-5.md:7857:tasks/CINEMATIC-UPGRADE/codex-review-4.md:13002:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1311:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9177:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14322:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1312:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9500:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14645:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1313:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9506:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14651:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1314:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9507:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14652:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1315:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9509:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14654:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1316:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9705:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14850:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command 'Get-FileHash -Algorithm SHA256 docs/AUDIT-2026-12-10.md,docs/MIGRATION-PLAN-2026-12-10.md,docs/SCORECARD-2026-12-10.md,docs/RESEARCH-REGISTER-2026-12-10.md | ForEach-Object { $_.Hash.ToLowerInvariant() }; rg -n '"'def review_binding|def require_review|def cmd_approve|verdict.*APPROVED|P7-0|P0-5|P5-4|P6-2' docs/MIGRATION-PLAN-2026-12-10.md pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1317:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9714:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14859:docs/MIGRATION-PLAN-2026-12-10.md:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1318:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9715:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14860:docs/MIGRATION-PLAN-2026-12-10.md:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1319:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9725:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14870:docs/MIGRATION-PLAN-2026-12-10.md:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1320:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9769:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14914:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1321:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9813:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14958:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1322:tasks\CINEMATIC-UPGRADE\codex-review-5.md:9994:1. **Standalone spending.** P0-5 requires every paid `pipeline.py` command to exit nonzero before provider access until it uses the P3-1 financial gate and capped approval. The task specifies no override, refusal tests for every paid command, and a rollback that preserves the refusal. [P0-5](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:84)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1323:tasks\CINEMATIC-UPGRADE\codex-review-5.md:10032:1. **Standalone spending.** P0-5 requires every paid `pipeline.py` command to exit nonzero before provider access until it uses the P3-1 financial gate and capped approval. The task specifies no override, refusal tests for every paid command, and a rollback that preserves the refusal. [P0-5](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:84)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1324:docs\MIGRATION-PLAN-2026-12-10.md:16:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1325:docs\MIGRATION-PLAN-2026-12-10.md:38:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1326:docs\MIGRATION-PLAN-2026-12-10.md:68:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1327:docs\MIGRATION-PLAN-2026-12-10.md:84:| P0-5 | Standalone spend decision: `pipeline.py` **refuses all paid submission** (render/createTask/upload) until it uses the P3-1 gate and the same capped-approval rule. Offline `--dry-run`, spec validation and scene generation stay available. No override flag exists. | P1-0 | standalone paid commands exit non-zero with a clear message; no path reaches a provider; offline use unaffected | refusal tests for every paid command; offline smoke test | rollback also fail-closed: a revert must not restore paid submission without the gate | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1328:docs\MIGRATION-PLAN-2026-12-10.md:90:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1329:docs\MIGRATION-PLAN-2026-12-10.md:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1330:docs\MIGRATION-PLAN-2026-12-10.md:93:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1331:docs\MIGRATION-PLAN-2026-12-10.md:143:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1332:docs\MIGRATION-PLAN-2026-12-10.md:145:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1333:docs\MIGRATION-PLAN-2026-12-10.md:224:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1337:docs\SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1480:## 2026-12-10 â€” Claude Code (Phase 1, P1-0 + P0-5)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1488:- Wiring: `estimate`, `pending_work`, `stage_clips` reservation and preflight credits all use
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1493:- P0-5: `pipeline.main` refuses every non-dry-run invocation with exit code 3 and a message
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1502:Next owner: Codex review of the P1-0/P0-5 change set.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1506:## 2026-12-11 â€” Codex (review of P1-0 / P0-5, round 1)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1536:Next owner: Codex round 2 on P1-0/P0-5.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1823:rg -n '"'stage_clips|_preflight|pending_work|kie_balance|dry_run|preflight_checks' pipelines/blender_kie/short_pipeline.py
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1849:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1864:`preflight_report`, `pending_work` and `reserve` all call this one function.
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:1879:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:2079:2251:     pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:2385:rg -n '"'def ffprobe|def previz_ok|def ensure_reference|def pending_work|gate=False|_execute\\(|seedance-2-mini|upload_to_kie\\(' -g '*.py' -g '"'!**/runs/**'"' -g '"'!**/series/**'"' pipelines dashboard
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:2581:pipelines/blender_kie/tests/test_short_pipeline.py:183:    def test_pending_work_skips_paid_previz_when_sculta(self):
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:3089:"""Capability registry and quote contract (P1-0)."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:3378:2121: def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:3399:156:     """P0-5: the standalone CLI has no ledger, so it must not submit paid work."""
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:3673:rg -n '"'preflight_report|pending_work' dashboard/probe.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:4125:68:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:4178:1. **High — Round 1 partly closed. The KIE balance check now requires 144 credits per fresh 15 s clip, but dollar preflight still undercounts the retry.** The 100/150-credit test exercises the balance check in both directions. `pending_work` still applies the old 10% buffer to the KIE base cost, so one fresh clip with its other assets ready passes dollar preflight at **$0.40**, while the quote specifies **$0.72** for the first attempt plus retry. The per-attempt ledger cap still applies. Use the quoted retry allowance in dollar preflight and account for which attempts remain on resume. [Pending budget](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2166) · [KIE balance check](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2270) · [100/150-credit test](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/tests/test_short_pipeline.py:401)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:4180:2. **High — New resume blocker. Preflight can pass before the clip stage rejects an unqualified model.** When every clip is accepted or covered by a recorded KIE task, `pending_work` can report zero KIE tasks and preflight skips the capability check. `_execute` can then spend on outstanding JANCTION or ElevenLabs work before `stage_clips` unconditionally requests a spend quote and aborts. The same quote blocks polling or finalizing an existing task even when no new KIE submission is needed. I found no short, long, or standalone CLI path that submits a new KIE task without qualification. Let existing tasks be polled and finalized, enforce qualification at new submission, and make preflight account for any retry that resume can submit. [Pending-task classification](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2151) · [Execution order](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2331) · [Clip-stage quote](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1697)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:4214:1. **High — Round 1 partly closed. The KIE balance check now requires 144 credits per fresh 15 s clip, but dollar preflight still undercounts the retry.** The 100/150-credit test exercises the balance check in both directions. `pending_work` still applies the old 10% buffer to the KIE base cost, so one fresh clip with its other assets ready passes dollar preflight at **$0.40**, while the quote specifies **$0.72** for the first attempt plus retry. The per-attempt ledger cap still applies. Use the quoted retry allowance in dollar preflight and account for which attempts remain on resume. [Pending budget](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2166) · [KIE balance check](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2270) · [100/150-credit test](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/tests/test_short_pipeline.py:401)
tasks\CINEMATIC-UPGRADE\codex-review-p1-0-2.md:4216:2. **High — New resume blocker. Preflight can pass before the clip stage rejects an unqualified model.** When every clip is accepted or covered by a recorded KIE task, `pending_work` can report zero KIE tasks and preflight skips the capability check. `_execute` can then spend on outstanding JANCTION or ElevenLabs work before `stage_clips` unconditionally requests a spend quote and aborts. The same quote blocks polling or finalizing an existing task even when no new KIE submission is needed. I found no short, long, or standalone CLI path that submits a new KIE task without qualification. Let existing tasks be polled and finalized, enforce qualification at new submission, and make preflight account for any retry that resume can submit. [Pending-task classification](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2151) · [Execution order](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2331) · [Clip-stage quote](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1697)
pipelines\blender_kie\tests\test_short_pipeline.py:123:    def test_pending_work_counts_only_the_series_length(self):
pipelines\blender_kie\tests\test_short_pipeline.py:130:                pending = lp.pending_work(short_series(6), run)
pipelines\blender_kie\tests\test_short_pipeline.py:147:                pending = lp.pending_work(series, run, provider="sculta")
pipelines\blender_kie\tests\test_short_pipeline.py:201:    def test_pending_work_skips_paid_previz_when_sculta(self):
pipelines\blender_kie\tests\test_short_pipeline.py:207:                pending = lp.pending_work(short_series(6), run)
pipelines\blender_kie\tests\test_provider_caps.py:1:"""Capability registry and quote contract (P1-0)."""
pipelines\blender_kie\tests\test_pipeline.py:158:    """P0-5: the standalone CLI has no ledger, so it must not submit paid work."""
pipelines\blender_kie\tests\test_long_pipeline.py:502:            pending = lp.pending_work(SERIES, run)
pipelines\blender_kie\tests\test_long_pipeline.py:645:                pending = lp.pending_work(SERIES, run)
pipelines\blender_kie\tests\test_long_pipeline.py:655:                pending = lp.pending_work(SERIES, run)
tasks\CINEMATIC-UPGRADE\codex-review-5.md:416:16:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
tasks\CINEMATIC-UPGRADE\codex-review-5.md:438:38:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-5.md:453:53:`preflight_report`, `pending_work` and `reserve` all call this one function.
tasks\CINEMATIC-UPGRADE\codex-review-5.md:468:68:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-5.md:484:84:| P0-5 | Standalone spend decision: `pipeline.py` **refuses all paid submission** (render/createTask/upload) until it uses the P3-1 gate and the same capped-approval rule. Offline `--dry-run`, spec validation and scene generation stay available. No override flag exists. | P1-0 | standalone paid commands exit non-zero with a clear message; no path reaches a provider; offline use unaffected | refusal tests for every paid command; offline smoke test | rollback also fail-closed: a revert must not restore paid submission without the gate | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:490:90:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:491:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:493:93:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:543:143:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:545:145:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:624:224:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-5.md:810:- B1: P0-5 â†” P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-5.md:812:- B2: spend rule conflicts â€” P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-5.md:822:- P1-0 deps set to `none`; P0-5 keeps `P1-0` â€” cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-5.md:823:  hand: P1-0 â†’ P0-5 â†’ P1-1 â€¦ â†’ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-5.md:824:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-5.md:845:  - P0: P0-5's `--i-understand-no-ledger` escape hatch still allowed paid standalone submission
tasks\CINEMATIC-UPGRADE\codex-review-5.md:853:- P0-5: standalone `pipeline.py` now refuses **all** paid submission until it uses the P3-1
tasks\CINEMATIC-UPGRADE\codex-review-5.md:890:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:1633:tasks/CINEMATIC-UPGRADE/codex-review-4.md:337:37:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-5.md:1648:tasks/CINEMATIC-UPGRADE/codex-review-4.md:352:52:`preflight_report`, `pending_work` and `reserve` all call this one function.
tasks\CINEMATIC-UPGRADE\codex-review-5.md:1655:tasks/CINEMATIC-UPGRADE/codex-review-4.md:359:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-5.md:1671:tasks/CINEMATIC-UPGRADE/codex-review-4.md:375:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:1677:tasks/CINEMATIC-UPGRADE/codex-review-4.md:381:81:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:1678:tasks/CINEMATIC-UPGRADE/codex-review-4.md:382:82:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:1680:tasks/CINEMATIC-UPGRADE/codex-review-4.md:384:84:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:1730:tasks/CINEMATIC-UPGRADE/codex-review-4.md:434:134:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:1732:tasks/CINEMATIC-UPGRADE/codex-review-4.md:436:136:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:1811:tasks/CINEMATIC-UPGRADE/codex-review-4.md:515:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-5.md:1853:tasks/CINEMATIC-UPGRADE/codex-review-4.md:557:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2527:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1231:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2550:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1254:- B1: P0-5 â†” P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2552:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1256:- B2: spend rule conflicts â€” P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2562:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1266:- P1-0 deps set to `none`; P0-5 keeps `P1-0` â€” cycle removed. Full 36-task order re-checked by
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2563:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1267:  hand: P1-0 â†’ P0-5 â†’ P1-1 â€¦ â†’ P7-5.
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2564:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1268:- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2638:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1342:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2653:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1357:`preflight_report`, `pending_work` and `reserve` all call this one function.
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2660:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1364:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2676:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1380:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2682:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1386:| P1-0 | Capability registry, single quote function, pre-spend validation (Â§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2683:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1387:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2685:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1389:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6Ã—15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2735:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1439:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2737:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1441:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:2816:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1520:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-5.md:3016:tasks/CINEMATIC-UPGRADE/codex-review-4.md:1720:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command "rg -n 'def (render_command|main|create_task|cmd_approve|cmd_preflight|pending_work|reserve)|JANCTION|--max-yen|--dry-run' pipelines/blender_kie/pipeline.py; rg -n '"'^##|VERDICT|sha256'"' pipelines/blender_kie/series/business-collapse-short-001/REVIEW.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-5.md:4142:tasks/CINEMATIC-UPGRADE/codex-review-4.md:2846:docs/SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:4316:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3020:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-5.md:4341:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3045:31:## 1. Capability, quote, and probe contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-5.md:4356:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3060:46:`preflight_report`, `pending_work` and `reserve` all call this one function.
tasks\CINEMATIC-UPGRADE\codex-review-5.md:4363:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3067:53:**Probe.** P1-0 includes one optional, separately approved low-cost call to confirm the mini
tasks\CINEMATIC-UPGRADE\codex-review-5.md:4378:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3082:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:4384:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3088:74:| P1-0 | Capability registry, single quote function, pre-spend validation, optional probe (§1) | P0 | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:4385:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3089:75:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:4387:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3091:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:4428:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3132:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:4430:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3134:120:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:4506:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3210:196:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-5.md:5151:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3855:324:30:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-5.md:5165:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3869:338:44:  `pending_work` and `reserve`; retry allowance and billable reference input are explicit
tasks\CINEMATIC-UPGRADE\codex-review-5.md:5186:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3890:359:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:5187:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3891:360:66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:5189:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3893:362:68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:5210:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3914:383:89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:5212:tasks/CINEMATIC-UPGRADE/codex-review-4.md:3916:385:91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:5325:tasks/CINEMATIC-UPGRADE/codex-review-4.md:4029:498:204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-5.md:6101:tasks/CINEMATIC-UPGRADE/codex-review-4.md:11246:8223:6660:622:  balance gate; `pending_work` ignores local previz. Default (janction) output stays
tasks\CINEMATIC-UPGRADE\codex-review-5.md:7347:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12492:9466:pipelines/blender_kie/long_pipeline.py:2106:def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-5.md:7683:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12828:9802:## 1. Capability and quote contract (P1-0)
tasks\CINEMATIC-UPGRADE\codex-review-5.md:7697:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12842:9816:  `pending_work` and `reserve`; retry allowance and billable reference input are explicit
tasks\CINEMATIC-UPGRADE\codex-review-5.md:7718:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12863:9837:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:7719:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12864:9838:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:7721:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12866:9840:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:7742:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12887:9861:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:7744:tasks/CINEMATIC-UPGRADE/codex-review-4.md:12889:9863:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:7857:tasks/CINEMATIC-UPGRADE/codex-review-4.md:13002:9976:- No variable-duration paid execution before P5-5 and P1-0 tests pass.
tasks\CINEMATIC-UPGRADE\codex-review-5.md:8637:tasks/CINEMATIC-UPGRADE/codex-review-4.md:13782:10756:2234:     pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-5.md:8924:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14069:11043:622:  balance gate; `pending_work` ignores local previz. Default (janction) output stays
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9139:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14284:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'def (estimate|reserve|commit|pending_work|preflight_report|command_render|load_run|review_binding|stage_clips)|def (janction|require)|create_task\\(|upload_to_kie\\(|BASE_URL|def render_command|--max-yen|retry_allowance|retry_usd' pipelines/blender_kie/long_pipeline.py pipelines/blender_kie/pipeline.py; rg -n 'taskkill|kill_job|fn cancel|fn resolve.*artifact|fn .*artifact' dashboard/src/main.rs" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9177:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14322:  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9219:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14364:pipelines/blender_kie/long_pipeline.py:2106:def pending_work(series, run_dir, provider=None):
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9454:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14599:    pending = pending_work(series, run_dir, provider) if series else None
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9500:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14645:6:**Spending rule.** No phase spends money. The only paid actions in this plan are (a) the P1-0
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9506:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14651:68:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9507:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14652:77:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9509:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14654:118:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9705:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14850:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -NoProfile -Command 'Get-FileHash -Algorithm SHA256 docs/AUDIT-2026-12-10.md,docs/MIGRATION-PLAN-2026-12-10.md,docs/SCORECARD-2026-12-10.md,docs/RESEARCH-REGISTER-2026-12-10.md | ForEach-Object { $_.Hash.ToLowerInvariant() }; rg -n '"'def review_binding|def require_review|def cmd_approve|verdict.*APPROVED|P7-0|P0-5|P5-4|P6-2' docs/MIGRATION-PLAN-2026-12-10.md pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9714:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14859:docs/MIGRATION-PLAN-2026-12-10.md:59:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9715:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14860:docs/MIGRATION-PLAN-2026-12-10.md:75:| P0-5 | Standalone spend decision: either harden `pipeline.py` with a minimal ledger/preflight, or mark it deprecated and refuse paid use unless an explicit `--i-understand-no-ledger` flag is given | P1-0 | one of the two states is true, documented, and tested; no silent bypass | refusal test / ledger test | keep current behaviour + doc warning | Claude | Codex |
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9725:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14870:docs/MIGRATION-PLAN-2026-12-10.md:215:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9769:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14914:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9813:tasks/CINEMATIC-UPGRADE/codex-review-4.md:14958:1. **P0 — P0-5 still permits standalone spend outside the shared gate.** The `--i-understand-no-ledger` option can satisfy P0-5 while allowing the standalone CLI to submit paid work without durable reservation or unknown-charge reconciliation. The rollback also restores that path with a warning. Require P0-5 to disable standalone paid submission until it uses P3-1 and the same capped approval rule. Keep rollback fail-closed for paid submission. [P0-5](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:75) · [Audit F-24](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:125)
tasks\CINEMATIC-UPGRADE\codex-review-5.md:9994:1. **Standalone spending.** P0-5 requires every paid `pipeline.py` command to exit nonzero before provider access until it uses the P3-1 financial gate and capped approval. The task specifies no override, refusal tests for every paid command, and a rollback that preserves the refusal. [P0-5](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:84)
tasks\CINEMATIC-UPGRADE\codex-review-5.md:10032:1. **Standalone spending.** P0-5 requires every paid `pipeline.py` command to exit nonzero before provider access until it uses the P3-1 financial gate and capped approval. The task specifies no override, refusal tests for every paid command, and a rollback that preserves the refusal. [P0-5](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:84)
docs\MIGRATION-PLAN-2026-12-10.md:16:`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.
docs\MIGRATION-PLAN-2026-12-10.md:38:## 1. Capability, quote, and probe contract (P1-0)
docs\MIGRATION-PLAN-2026-12-10.md:53:`preflight_report`, `pending_work` and `reserve` all call this one function.
docs\MIGRATION-PLAN-2026-12-10.md:68:**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
docs\MIGRATION-PLAN-2026-12-10.md:84:| P0-5 | Standalone spend decision: `pipeline.py` **refuses all paid submission** (render/createTask/upload) until it uses the P3-1 gate and the same capped-approval rule. Offline `--dry-run`, spec validation and scene generation stay available. No override flag exists. | P1-0 | standalone paid commands exit non-zero with a clear message; no path reaches a provider; offline use unaffected | refusal tests for every paid command; offline smoke test | rollback also fail-closed: a revert must not restore paid submission without the gate | Claude | Codex |
docs\MIGRATION-PLAN-2026-12-10.md:90:| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
docs\MIGRATION-PLAN-2026-12-10.md:91:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
docs\MIGRATION-PLAN-2026-12-10.md:93:| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
docs\MIGRATION-PLAN-2026-12-10.md:143:| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
docs\MIGRATION-PLAN-2026-12-10.md:145:| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
docs\MIGRATION-PLAN-2026-12-10.md:224:if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
docs\SCORECARD-2026-12-10.md:11:| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |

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
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content tasks/CINEMATIC-UPGRADE/claude-codex.md -Tail 48
Get-Content -LiteralPath .claude/skills/ticket-collaboration/SKILL.md
Test-Path 'C:/Program Files/Git/cmd/git.exe'
Get-Command python,py -ErrorAction SilentlyContinue" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'def (stage_clips|pending_work|preflight_report|estimate|quote|main)|for_spend|kie_credits|settle\\(|build.*payload|14\\.0|14,|def test_' pipelines/blender_kie/{long_pipeline.py,pipeline.py,capabilities.py} ; rg -n 'pending_work|exact_pair|qualification|retry.*upload|reservation' pipelines/blender_kie/tests -g '*.py'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 exited 1 in 377ms:
At line:2 char:182
+ ... 14\.0|14,|def test_' pipelines/blender_kie/{long_pipeline.py,pipeline ...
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
 exited 1 in 4737ms:
Verdict **REVISE**, four actionable findings: dollar preflight still used the old 10% buffer
($0.40 vs $0.72); resume could pass preflight then abort on the unqualified spend quote even when
only polling/finalising an existing task; reservation used the requested 15 s instead of the
measured reference; the dry-run test did not prove a payload was compiled. Full text:
`tasks/CINEMATIC-UPGRADE/codex-review-p1-0-2.md`.

## 2026-12-11 â€” Claude Code (response)

- `pending_work` now charges each pending KIE task `base + retry_allowance` in dollars; the
  previz 10% reserve remains only for JANCTION.
- `stage_clips` no longer quotes for spend at entry. The spend quote runs only inside `submit`,
  so polling/finalising an existing task works without a qualification; settlement uses a
  `for_spend=False` base quote.
- Reservation uses the measured previz duration (`ffprobe`), matching the upload guard.
- New regression: over-limit reference (15.2 s) aborts before `ensure_reference`,
  `upload_to_kie` and `create_task` (all asserted untouched).
- Dry-run test now asserts the compiled payload model appears in stdout; qualification is
  exact-pair (15 s qualified still rejects 16 s).

Verification: **152 tests OK**; $2.41 and $16.65 dry runs unchanged.

Next owner: Codex round 3 on P1-0/P0-5.

---

## 2026-12-11 â€” Codex (P1-0/P0-5 review, round 3)

Verdict **REVISE**, four findings: an automatic retry could upload the reference before the spend
quote; a known-failed first attempt was still budgeted for two attempts; settlement fell back to
the nominal base instead of the attempt's reservation; the exact-pair test used 16 s, which the
duration limit already rejects. Full text:
`tasks/CINEMATIC-UPGRADE/codex-review-p1-0-3.md`.

## 2026-12-11 â€” Claude Code (response)

- `submit` now probes the previz duration and runs the spend quote **before** `_kie_payload`
  (which uploads). Terminal-poll retry regression: e1 intent fails, e2 retry is refused by
  qualification with `ensure_reference`/`upload_to_kie`/`create_task` untouched.
- `pending_work` counts remaining attempts per shot: fresh 2, first-attempt-failed 1,
  second-failed 0. It returns `kie_credits`, and preflight uses that value directly.
- Settlement fallback uses the attempt's recorded reservation (`entry["usd"]`), not the nominal
  base, so a 15.1 s reference settles at $0.3612.
- Exact-pair test now uses a valid 14 s request against a 15 s qualification and asserts the
  "not qualified" message.

Verification: **154 tests OK**; $2.41 and $16.65 unchanged.

Next owner: Codex round 4 on P1-0/P0-5.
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
False

CommandType     Name                                               Version    Source                                   
-----------     ----                                               -------    ------                                   
Application     python.exe                                         3.14.61... C:\Users\Y.CHEHBOUB\.agent-reach-venv\...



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
The ticket-collaboration skill points to the shared record for the round-3 findings. I’ll use that record for context and keep the round-4 verdict here, as requested.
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
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'def (stage_clips|pending_work|preflight_report|estimate|quote|main)|for_spend|kie_credits|settle\\(|_kie_payload' pipelines/blender_kie -g '*.py' -g '"'!test*'"'
rg -n 'pending_work|exact_pair|qualification|retry.*upload|reservation|2\\.41|16\\.65' pipelines/blender_kie/tests -g '*.py'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content tasks/CINEMATIC-UPGRADE/codex-review-p1-0-3.md -TotalCount 140
Get-ChildItem 'C:/Program Files','C:/Users/Y.CHEHBOUB/AppData/Local/Programs','C:/Users/Y.CHEHBOUB/scoop/apps' -Name -ErrorAction SilentlyContinue" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 exited 1 in 591ms:
Reading additional input from stdin...
2026-12-10T23:26:33.662198Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.cc-switch\skills\skill-distill\templates\student-skill\SKILL.md: invalid YAML: name: invalid type: map, expected a string at line 1 column 7
2026-12-10T23:26:33.662280Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.agents\skills\skill-distill\templates\student-skill\SKILL.md: invalid YAML: name: invalid type: map, expected a string at line 1 column 7
2026-12-10T23:26:33.662291Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.codex\plugins\cache\claude-plugins-official\windsor-ai\1.0.0\skills\business-data\SKILL.md: missing field `description`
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
session id: 01a26247-5f96-7970-9b89-184e5e02dc4e
--------
user
Independent review round 3 of Phase 1 P1-0/P0-5. Read-only; no providers; no edits.

Close round-2 findings:
1. Dollar preflight charges base + retry allowance per pending KIE task; previz keeps its 10% reserve.
2. stage_clips quotes for spend only inside submit; polling/finalising an existing task uses a for_spend=False base quote, so resume is not blocked by qualification.
3. Reservation uses the measured previz duration; over-limit reference (15.2 s) regression asserts ensure_reference/upload/create untouched.
4. Dry-run test asserts the compiled payload model in stdout; qualification is exact-pair.

Then look for residual blockers only: any path that spends without qualification; any resume path that aborts after preflight passed; any estimate change; any trivially passing test.

Local evidence: 152 tests OK; .41 and 6.65 unchanged.

End with 'VERDICT: APPROVED' or 'VERDICT: REVISE', findings if any.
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
2026-12-10T23:26:35.640450Z  WARN codex_mcp_startup: MCP server unavailable server_name="exa" reason="startup still pending; omitted from this turn"
2026-12-10T23:26:35.640506Z  WARN codex_mcp_startup: MCP server unavailable server_name="postman-mcp" reason="startup still pending; omitted from this turn"
2026-12-10T23:26:35.640513Z  WARN codex_mcp_startup: MCP server unavailable server_name="atlassian" reason="startup still pending; omitted from this turn"
2026-12-10T23:26:35.640532Z  WARN codex_mcp_startup: MCP server unavailable server_name="vercel" reason="startup still pending; omitted from this turn"
2026-12-10T23:26:35.640541Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-agentos" reason="startup still pending; omitted from this turn"
2026-12-10T23:26:35.640548Z  WARN codex_mcp_startup: MCP server unavailable server_name="context7" reason="startup still pending; omitted from this turn"
2026-12-10T23:26:35.640555Z  WARN codex_mcp_startup: MCP server unavailable server_name="composio" reason="startup still pending; omitted from this turn"
2026-12-10T23:26:35.648377Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-dev" reason="startup still pending; omitted from this turn"
2026-12-10T23:26:35.648427Z  WARN codex_mcp_startup: MCP server unavailable server_name="huggingface-skills" reason="startup still pending; omitted from this turn"
2026-12-10T23:26:35.648437Z  WARN codex_mcp_startup: MCP server unavailable server_name="windsor-ai" reason="startup still pending; omitted from this turn"
2026-12-10T23:26:36.472345Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.postman.com/.well-known/oauth-protected-resource/mcp\"" })
2026-12-10T23:26:36.561997Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer scope=\"create delete\", resource_metadata=\"https://mcp.windsor.ai/.well-known/oauth-protected-resource\"" })
2026-12-10T23:26:37.083293Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.airwallex.com/.well-known/oauth-protected-resource/mcp/\"" })
2026-12-10T23:26:37.333879Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.sandbox.airwallex.com/.well-known/oauth-protected-resource/developer/\"" })
2026-12-10T23:26:37.706393Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.exa.ai/.well-known/oauth-protected-resource/mcp\", scope=\"mcp:tools\"" })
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
Iâ€™ll use the re-verify-findings skill to trace the four fixes through the current code, then check for residual blockers with offline verification. Iâ€™ll keep the review read-only and provider-free.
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
7-Zip
Adobe
Android
Application Verifier
Common Files
Docker
dotnet
Eclipse Adoptium
eSpeak NG
Foxit Software
Git LFS
GitHub CLI
Google
Hyper-V
IIS
IIS Express
Internet Explorer
LAPS
Memurai
Microsoft
Microsoft ControlConfig Extensibility Adapter
Microsoft Device Inventory Agent
Microsoft Office
Microsoft Office 15
Microsoft OneDrive
Microsoft Policy Platform
Microsoft Power BI Desktop
Microsoft SQL Server
Microsoft SQL Server Management Studio 22
Microsoft Visual Studio
Microsoft Visual Studio 10.0
Microsoft.NET
ModifiableWindowsApps
MongoDB
Mozilla Firefox
nodejs
Pepperstone MetaTrader 5
PostgreSQL
PU Prime MT5 Terminal
Reference Assemblies
Remote Help
RStudio
SmartBear
Tailscale
VideoLAN
Waves
Windows Defender
Windows Defender Advanced Threat Protection
Windows Firewall Configuration Provider
Windows Mail
Windows Media Player
Windows NT
Windows Photo Viewer
WindowsPowerShell
WSL
ZCode
Zoom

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
 succeeded in 775ms:
pipelines/blender_kie\short_pipeline.py:20:def main(argv=None):
pipelines/blender_kie\provider_caps.py:58:def check_request(model, seconds, ref_videos=0, ref_video_seconds=0, for_spend=False):
pipelines/blender_kie\provider_caps.py:61:    for_spend rejects a disabled model and any provisional model that has no recorded
pipelines/blender_kie\provider_caps.py:67:    if for_spend:
pipelines/blender_kie\provider_caps.py:87:def quote(model, seconds, ref_video_seconds=0, retry=True, for_spend=True):
pipelines/blender_kie\provider_caps.py:93:    check_request(model, seconds, ref_video_seconds=ref_video_seconds, for_spend=for_spend)
pipelines/blender_kie\pipeline.py:68:        ref_videos=1 if video_url else 0, ref_video_seconds=duration, for_spend=False)
pipelines/blender_kie\pipeline.py:227:def main(argv=None):
pipelines/blender_kie\forma_preview.py:117:def main(argv=None):
pipelines/blender_kie\long_pipeline.py:63:    KIE_MODEL, SEGMENT_SECONDS, SEGMENT_SECONDS, for_spend=False)["credits"]  # 72
pipelines/blender_kie\long_pipeline.py:294:def estimate(series, previz_provider="janction"):
pipelines/blender_kie\long_pipeline.py:303:        for_spend=False)
pipelines/blender_kie\long_pipeline.py:304:    kie_credits = count * per_clip["credits"]
pipelines/blender_kie\long_pipeline.py:307:    kie_usd = kie_credits * USD_PER_CREDIT
pipelines/blender_kie\long_pipeline.py:314:        "kie_credits": round(kie_credits, 2),
pipelines/blender_kie\long_pipeline.py:1001:def kie_credits(key):
pipelines/blender_kie\long_pipeline.py:1591:def _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key):
pipelines/blender_kie\long_pipeline.py:1697:def stage_clips(run_dir, series, approval, ledger_path, kie_key):
pipelines/blender_kie\long_pipeline.py:1706:        for_spend=False)["base_usd"]
pipelines/blender_kie\long_pipeline.py:1715:        payload = _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key)
pipelines/blender_kie\long_pipeline.py:2131:def pending_work(series, run_dir, provider=None):
pipelines/blender_kie\long_pipeline.py:2141:        for_spend=False)
pipelines/blender_kie\long_pipeline.py:2144:    kie_credits = 0.0
pipelines/blender_kie\long_pipeline.py:2187:                    kie_credits += attempts * per_clip["credits"]
pipelines/blender_kie\long_pipeline.py:2200:        "kie_credits": round(kie_credits, 2),
pipelines/blender_kie\long_pipeline.py:2233:def preflight_report(series, approval=None, run_dir=None, provider=None):
pipelines/blender_kie\long_pipeline.py:2296:        need = pending["kie_credits"]
pipelines/blender_kie\long_pipeline.py:2298:            credits = kie_credits(os.environ["KIE_API_KEY"])
pipelines/blender_kie\long_pipeline.py:2513:def main(argv=None):
pipelines/blender_kie/tests\test_long_pipeline.py:321:    def test_terminal_poll_retry_cannot_reach_upload_unqualified(self):
pipelines/blender_kie/tests\test_long_pipeline.py:502:            pending = lp.pending_work(SERIES, run)
pipelines/blender_kie/tests\test_long_pipeline.py:645:                pending = lp.pending_work(SERIES, run)
pipelines/blender_kie/tests\test_long_pipeline.py:655:                pending = lp.pending_work(SERIES, run)
pipelines/blender_kie/tests\test_long_pipeline.py:925:    def test_recovery_settles_provider_charge_not_the_reservation(self):
pipelines/blender_kie/tests\test_provider_caps.py:62:        self.assertEqual(q["reservation_usd"], 0.36)
pipelines/blender_kie/tests\test_short_pipeline.py:123:    def test_pending_work_counts_only_the_series_length(self):
pipelines/blender_kie/tests\test_short_pipeline.py:130:                pending = lp.pending_work(short_series(6), run)
pipelines/blender_kie/tests\test_short_pipeline.py:147:                pending = lp.pending_work(series, run, provider="sculta")
pipelines/blender_kie/tests\test_short_pipeline.py:201:    def test_pending_work_skips_paid_previz_when_sculta(self):
pipelines/blender_kie/tests\test_short_pipeline.py:207:                pending = lp.pending_work(short_series(6), run)
pipelines/blender_kie/tests\test_short_pipeline.py:212:    def test_provider_402_releases_the_reservation_instead_of_unknown(self):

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
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^def |''^class |14|qualified|dry.run|0'"\\.3612' pipelines/blender_kie/tests/test_provider_caps.py
rg -n 'preflight_report\\(|stage_clips\\(|ensure_reference\\(|upload_to_kie\\(|create_task\\(|kie_.*\\(|janction.*\\(' pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p='"'pipelines/blender_kie/long_pipeline.py'
"'$x=Get-Content $p
1580..1854 | ForEach-Object { '"'{0}: {1}' -f "'$_,$x[$_-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p='"'pipelines/blender_kie/long_pipeline.py'
"'$x=Get-Content $p
2131..2340 | ForEach-Object { '"'{0}: {1}' -f "'$_,$x[$_-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 692ms:
1580:     if not path.exists():
1581:         return False
1582:     try:
1583:         probe = ffprobe(path)
1584:     except Exception:
1585:         return False
1586:     return (probe["frames"] == SEGMENT_FRAMES
1587:             and (probe["width"], probe["height"]) == (WIDTH, HEIGHT)
1588:             and abs(probe["fps"] - FPS) <= 0.01)
1589: 
1590: 
1591: def _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key):
1592:     previz = _previz_path(run_dir, ordinal)
1593:     # The registry limit applies to the file that will actually be uploaded, not to the
1594:     # requested output duration.
1595:     provider_caps.check_request(
1596:         series["kie"]["model"], series["segment_seconds"],
1597:         ref_videos=1, ref_video_seconds=ffprobe(previz)["duration"])
1598:     url = ensure_reference(uploads, approval["run_uuid"], ordinal, previz, kie_key)
1599:     _write_json(Path(run_dir) / "uploads.json", uploads)
1600:     derived = derive_scene_spec(series, segment)
1601:     derived["kie"] = dict(series["kie"])
1602:     return pipeline.kie_payload(derived, url)
1603: 
1604: 
1605: def _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key, ledger,
1606:                      ledger_path, key, fallback_usd):
1607:     result_url, record = pipeline.poll_task(task_id, kie_key)
1608:     raw = Path(run_dir) / "clips" / f"raw_{ordinal:02d}.mp4"
1609:     pipeline.download(result_url, raw)
1610:     clip = _clip_path(run_dir, ordinal)
1611:     normalize_video(raw, clip)
1612:     if not clip_ok(clip):
1613:         raise RuntimeError(f"clip {ordinal:02d} failed frame validation")
1614:     _record_clip(run_dir, series, ordinal, task_id, record.get("creditsConsumed"))
1615:     entry = find_entry(ledger, key)
1616:     if entry and entry["state"] == "intent":
1617:         credits = record.get("creditsConsumed")
1618:         commit(ledger, key, _kie_actual(record, fallback_usd),
1619:                cost_status="provider" if credits is not None else "estimated")
1620:         _write_json(ledger_path, ledger)
1621: 
1622: 
1623: def _terminal(error):
1624:     return isinstance(error, RuntimeError) and str(error).startswith("KIE task failed:")
1625: 
1626: 
1627: def _record_clip(run_dir, series, ordinal, task_id, credits):
1628:     clip = _clip_path(run_dir, ordinal)
1629:     record = _read_json(Path(run_dir) / "long-run.json", {}) or {}
1630:     existing = (record.get("providers") or {}).get("kie", {}).get(f"{ordinal:02d}")
1631:     sha = _sha256_file(clip)
1632:     if existing:
1633:         if existing.get("sha256") != sha:
1634:             raise SystemExit(
1635:                 f"clip {ordinal:02d} bytes differ from the accepted artifact; refusing to "
1636:                 "rewrite its provenance"
1637:             )
1638:         return
1639:     record_provider(run_dir, "kie", ordinal, {
1640:         "task_id": task_id,
1641:         "shot_id": series["segments"][ordinal - 1]["shot_id"],
1642:         "sha256": sha,
1643:         "credits": credits,
1644:     })
1645: 
1646: 
1647: def reconcile_accepted_clip(run_dir, series, ordinal, approval, ledger, ledger_path,
1648:                             kie_key):
1649:     """Clips are skipped only after their accepted-artifact record is verified.
1650: 
1651:     A local file that differs from the recorded artifact is a substitution, not a clip.
1652:     If the record is missing, the artifact is rebuilt from the persisted provider task.
1653:     """
1654:     keys = [op_key(approval, "kie", ordinal),
1655:             op_key(approval, "kie", ordinal, attempt=2)]
1656:     entries = [find_entry(ledger, key) for key in keys]
1657:     for entry in entries:
1658:         if entry and entry["state"] == "unknown":
1659:             raise SystemExit(f"shot {ordinal:02d} has an unknown paid submission")
1660:         if entry and entry["state"] == "intent" and not entry.get("provider_id"):
1661:             raise SystemExit(
1662:                 f"shot {ordinal:02d} has an open submission without a task ID"
1663:             )
1664:     known = [entry for entry in entries
1665:              if entry and entry.get("provider_id")
1666:              and entry["state"] in ("intent", "committed")]
1667:     if not known:
1668:         raise SystemExit(
1669:             f"clip {ordinal:02d} exists without a matching provider record"
1670:         )
1671:     record = _read_json(Path(run_dir) / "long-run.json", {}) or {}
1672:     binding = (record.get("providers") or {}).get("kie", {}).get(f"{ordinal:02d}")
1673:     clip = _clip_path(run_dir, ordinal)
1674:     if binding:
1675:         if binding.get("shot_id") != series["segments"][ordinal - 1]["shot_id"]:
1676:             raise SystemExit(f"clip {ordinal:02d} binding belongs to another shot")
1677:         if binding.get("sha256") != _sha256_file(clip):
1678:             raise SystemExit(
1679:                 f"clip {ordinal:02d} bytes differ from the accepted artifact"
1680:             )
1681:         # Verified artifact: settle any still-open attempt with the charge the
1682:         # provider reported when the artifact was accepted.
1683:         for entry in known:
1684:             if entry["state"] == "intent" and entry["provider_id"] == binding.get("task_id"):
1685:                 credits = binding.get("credits")
1686:                 actual = (float(credits) * USD_PER_CREDIT
1687:                           if credits is not None else entry.get("usd", 0.0))
1688:                 commit(ledger, entry["key"], actual,
1689:                        cost_status="provider" if credits is not None else "estimated")
1690:                 _write_json(ledger_path, ledger)
1691:         return
1692:     task_id = known[-1]["provider_id"]
1693:     _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key, ledger,
1694:                      ledger_path, known[-1]["key"], known[-1].get("usd", 0.0))
1695: 
1696: 
1697: def stage_clips(run_dir, series, approval, ledger_path, kie_key):
1698:     run_dir = Path(run_dir)
1699:     (run_dir / "clips").mkdir(parents=True, exist_ok=True)
1700:     ledger = _read_json(ledger_path)
1701:     assert_no_unknown(ledger, "kie")
1702:     uploads_path = run_dir / "uploads.json"
1703:     uploads = _read_json(uploads_path)
1704:     settled_usd = provider_caps.quote(
1705:         series["kie"]["model"], series["segment_seconds"], series["segment_seconds"],
1706:         for_spend=False)["base_usd"]
1707: 
1708:     def submit(ordinal, segment, key, attempt):
1709:         # Qualification and the per-attempt ceiling are checked before the reference is
1710:         # uploaded, so an unqualified retry cannot reach KIE at all.
1711:         measured = ffprobe(_previz_path(run_dir, ordinal))["duration"]
1712:         usd = provider_caps.quote(
1713:             series["kie"]["model"], series["segment_seconds"],
1714:             measured)["reservation_usd"]
1715:         payload = _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key)
1716:         if find_entry(ledger, key) is None:
1717:             reserve(ledger, approval["approved_budget_usd"], key, usd, "kie", ordinal, attempt)
1718:         _write_json(ledger_path, ledger)
1719:         try:
1720:             task_id = pipeline.create_task(payload, kie_key)
1721:         except Exception:
1722:             mark_unknown(ledger, key)
1723:             _write_json(ledger_path, ledger)
1724:             raise
1725:         set_provider(ledger, key, task_id)
1726:         _write_json(ledger_path, ledger)
1727:         return task_id
1728: 
1729:     def finish(ordinal, task_id, key):
1730:         # Finalising a task already submitted spends nothing; settle with the reservation
1731:         # recorded for this attempt when the provider omits the charge.
1732:         entry = find_entry(ledger, key)
1733:         fallback = entry.get("usd", settled_usd) if entry else settled_usd
1734:         _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key,
1735:                          ledger, ledger_path, key, fallback)
1736: 
1737:     for ordinal, segment in enumerate(series["segments"], start=1):
1738:         if clip_ok(_clip_path(run_dir, ordinal)):
1739:             reconcile_accepted_clip(run_dir, series, ordinal, approval, ledger, ledger_path, kie_key)
1740:             continue
1741:         if not previz_ok(_previz_path(run_dir, ordinal)):
1742:             raise SystemExit(f"previz {ordinal:02d} missing or invalid")
1743:         key1 = op_key(approval, "kie", ordinal)
1744:         key2 = op_key(approval, "kie", ordinal, attempt=2)
1745:         e1, e2 = find_entry(ledger, key1), find_entry(ledger, key2)
1746: 
1747:         for entry in (e2, e1):
1748:             if entry and entry["state"] == "unknown":
1749:                 raise SystemExit(
1750:                     f"shot {ordinal:02d} has an unknown submission; reconcile manually"
1751:                 )
1752: 
1753:         if e2:
1754:             if e2["state"] == "failed":
1755:                 raise SystemExit(
1756:                     f"shot {ordinal:02d} exhausted its KIE retry; reconcile manually"
1757:                 )
1758:             if e2["state"] == "intent":
1759:                 if not e2.get("provider_id"):
1760:                     raise SystemExit(
1761:                         f"retry submission for shot {ordinal:02d} has no task ID"
1762:                     )
1763:                 try:
1764:                     _, record = pipeline.poll_task(e2["provider_id"], kie_key)
1765:                 except Exception as error:
1766:                     raise SystemExit(
1767:                         f"KIE retry task {e2['provider_id']} for shot {ordinal:02d} is "
1768:                         f"not finished ({error}); resume to poll it again"
1769:                     )
1770:                 finish(ordinal, e2["provider_id"], key2)
1771:                 continue
1772:             if not e2.get("provider_id"):
1773:                 raise SystemExit(f"shot {ordinal:02d} retry has no task ID")
1774:             _, record = pipeline.poll_task(e2["provider_id"], kie_key)
1775:             finish(ordinal, e2["provider_id"], key2)
1776:             continue
1777: 
1778:         if e1 and e1["state"] == "failed":
1779:             task_id = submit(ordinal, segment, key2, 2)
1780:             try:
1781:                 _, record = pipeline.poll_task(task_id, kie_key)
1782:             except Exception as error:
1783:                 raise SystemExit(
1784:                     f"KIE retry task {task_id} for shot {ordinal:02d} did not finish "
1785:                     f"({error}); resume to poll it again"
1786:                 )
1787:             finish(ordinal, task_id, key2)
1788:             time.sleep(2)
1789:             continue
1790: 
1791:         if e1 and e1["state"] == "committed":
1792:             if not e1.get("provider_id"):
1793:                 raise SystemExit(f"shot {ordinal:02d} has a committed task without an ID")
1794:             _, record = pipeline.poll_task(e1["provider_id"], kie_key)
1795:             finish(ordinal, e1["provider_id"], key1)
1796:             continue
1797: 
1798:         if e1 and e1["state"] == "intent":
1799:             if not e1.get("provider_id"):
1800:                 raise SystemExit(
1801:                     f"KIE submission for shot {ordinal:02d} has no task ID; reconcile manually"
1802:                 )
1803:             try:
1804:                 _, record = pipeline.poll_task(e1["provider_id"], kie_key)
1805:             except Exception as error:
1806:                 if not _terminal(error):
1807:                     raise SystemExit(
1808:                         f"KIE task {e1['provider_id']} for shot {ordinal:02d} could not "
1809:                         f"be polled ({error}); resume to poll it again"
1810:                     )
1811:                 release(ledger, key1, note="terminal provider failure")
1812:                 _write_json(ledger_path, ledger)
1813:                 task_id = submit(ordinal, segment, key2, 2)
1814:                 try:
1815:                     _, record = pipeline.poll_task(task_id, kie_key)
1816:                 except Exception as retry_error:
1817:                     raise SystemExit(
1818:                         f"KIE retry task {task_id} for shot {ordinal:02d} did not finish "
1819:                         f"({retry_error}); resume to poll it again"
1820:                     )
1821:                 finish(ordinal, task_id, key2)
1822:                 time.sleep(2)
1823:                 continue
1824:             finish(ordinal, e1["provider_id"], key1)
1825:             continue
1826: 
1827:         task_id = submit(ordinal, segment, key1, 1)
1828:         try:
1829:             _, record = pipeline.poll_task(task_id, kie_key)
1830:         except Exception as error:
1831:             if not _terminal(error):
1832:                 raise SystemExit(
1833:                     f"KIE task {task_id} for shot {ordinal:02d} could not be polled "
1834:                     f"({error}); resume to poll it again"
1835:                 )
1836:             release(ledger, key1, note="terminal provider failure")
1837:             _write_json(ledger_path, ledger)
1838:             if find_entry(ledger, key2):
1839:                 raise SystemExit(f"shot {ordinal:02d} already used its KIE retry")
1840:             task_id = submit(ordinal, segment, key2, 2)
1841:             try:
1842:                 _, record = pipeline.poll_task(task_id, kie_key)
1843:             except Exception as retry_error:
1844:                 raise SystemExit(
1845:                     f"KIE retry task {task_id} for shot {ordinal:02d} did not finish "
1846:                     f"({retry_error}); resume to poll it again"
1847:                 )
1848:             finish(ordinal, task_id, key2)
1849:             time.sleep(2)
1850:             continue
1851:         finish(ordinal, task_id, key1)
1852:         time.sleep(2)
1853: 
1854: 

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
 succeeded in 661ms:
2131: def pending_work(series, run_dir, provider=None):
2132:     """Work that still needs a NEW paid submission, not polling or finalizing."""
2133:     run_dir = Path(run_dir)
2134:     ledger = _read_json(run_dir / "ledger.json", {"entries": []})
2135:     approval = _read_json(run_dir / "approval.json", {})
2136:     run_uuid = approval.get("run_uuid", "")
2137:     provider = provider or approval.get("previz_provider", "janction")
2138:     local_previz = provider == "sculta"
2139:     per_clip = provider_caps.quote(
2140:         series["kie"]["model"], series["segment_seconds"], series["segment_seconds"],
2141:         for_spend=False)
2142:     previz = 0
2143:     kie = 0
2144:     kie_credits = 0.0
2145:     kie_usd = 0.0
2146:     kie_retry_usd = 0.0
2147:     voice_chars = 0
2148:     for i in range(1, len(series["segments"]) + 1):
2149:         if not local_previz and not previz_ok(_previz_path(run_dir, i)):
2150:             entries = [find_entry(ledger, f"{run_uuid}-previz-{i:02d}-a{attempt}")
2151:                        for attempt in (1, 2)]
2152:             covered = any(
2153:                 e and (
2154:                     e["state"] == "committed"
2155:                     or (e["state"] == "intent" and e.get("provider_id"))
2156:                 )
2157:                 for e in entries
2158:             )
2159:             exhausted = any(e and e["state"] == "failed" for e in entries[1:])
2160:             if not covered and not exhausted:
2161:                 previz += 1
2162:         if not voice_binding_ok(run_dir, series, i):
2163:             voice_chars += (
2164:                 len(series["segments"][i - 1]["narration"])
2165:                 * tts_attempts_needed(run_dir, series, ledger, run_uuid, i)
2166:             )
2167:         if not clip_ok(_clip_path(run_dir, i)):
2168:             entries = [find_entry(ledger, f"{run_uuid}-kie-{i:02d}-a{attempt}")
2169:                        for attempt in (1, 2)]
2170:             covered = any(
2171:                 e and (
2172:                     e["state"] == "committed"
2173:                     or (e["state"] == "intent" and e.get("provider_id"))
2174:                 )
2175:                 for e in entries
2176:             )
2177:             if not covered:
2178:                 e1, e2 = entries
2179:                 if e2 and e2["state"] == "failed":
2180:                     attempts = 0
2181:                 elif e1 and e1["state"] == "failed":
2182:                     attempts = 1
2183:                 else:
2184:                     attempts = 2
2185:                 if attempts:
2186:                     kie += 1
2187:                     kie_credits += attempts * per_clip["credits"]
2188:                     kie_usd += attempts * per_clip["base_usd"]
2189:                     kie_retry_usd += (attempts - 1) * per_clip["retry_allowance_usd"]
2190:     previz_yen = (0.0 if local_previz else
2191:                   previz * SEGMENT_FRAMES * JANCTION_GPU_SECONDS_PER_FRAME
2192:                   * JANCTION_JPY_PER_GPU_SECOND)
2193:     previz_usd = previz_yen * JPY_PER_USD
2194:     previz_reserve = previz_usd * RETRY_RESERVE_FRACTION
2195:     tts_usd = voice_chars * TTS_USD_PER_CREDIT
2196:     return {
2197:         "previz_jobs": previz,
2198:         "voice_characters": voice_chars,
2199:         "kie_tasks": kie,
2200:         "kie_credits": round(kie_credits, 2),
2201:         "previz_yen": previz_yen,
2202:         "usd": round(previz_usd + previz_reserve + kie_usd + tts_usd, 2),
2203:         "retry_reserve_usd": round(previz_reserve + kie_retry_usd, 2),
2204:     }
2205: 
2206: 
2207: def command_plan(args, segments_range=(SEGMENTS, SEGMENTS)):
2208:     series = validate_series(load_series(args.series), dry_run=args.dry_run,
2209:                              segments_range=segments_range)
2210:     if args.out:
2211:         validate_run_path(args.out, series)
2212:     summary = plan_summary(series, getattr(args, "previz_provider", "janction"))
2213:     if args.forma_preview:
2214:         if not args.out:
2215:             raise SystemExit("--forma-preview requires --out")
2216:         preview = Path(args.out) / "forma-preview"
2217:         preview.mkdir(parents=True, exist_ok=True)
2218:         spec_path = preview / "scene_spec.json"
2219:         # shortcut: shot 1 only; forma_preview.py --spec covers the other shots
2220:         _write_json(spec_path, derive_scene_spec(series, series["segments"][0]))
2221:         try:
2222:             summary["forma_preview"] = forma_preview.render_preview(spec_path, preview)
2223:         except RuntimeError as error:
2224:             raise SystemExit("forma preview failed: " + str(error))
2225:     estimated = summary["total_usd"]
2226:     if args.dry_run:
2227:         summary["dry_run"] = True
2228:         summary["within_budget"] = estimated <= series["budget_usd"]
2229:     print(json.dumps(summary, indent=2))
2230:     return 0 if estimated <= series["budget_usd"] else 3
2231: 
2232: 
2233: def preflight_report(series, approval=None, run_dir=None, provider=None):
2234:     """Every feasibility gate in one place.
2235: 
2236:     The CLI raises on this report (_preflight); the dashboard only displays it,
2237:     so the two can never disagree about whether a run may start.
2238:     """
2239:     approval = approval or {}
2240:     provider = provider or approval.get("previz_provider", "janction")
2241:     run_dir = Path(run_dir) if run_dir else Path(__file__).resolve().parent
2242:     checks = []
2243: 
2244:     def add(cid, ok, required, actual, message, fix=""):
2245:         checks.append({"id": cid, "ok": bool(ok), "required": required,
2246:                        "actual": actual, "message": message, "fix": fix})
2247: 
2248:     binaries = ["ffmpeg", "ffprobe",
2249:                 "janction-render" if provider == "janction" else "npx"]
2250:     for binary in binaries:
2251:         found = shutil.which(binary)
2252:         add("binary:" + binary, bool(found), "on PATH",
2253:             "found" if found else "missing",
2254:             binary + " is not installed", "install " + binary)
2255:     names = ["KIE_API_KEY", "ELEVENLABS_API_KEY"]
2256:     if provider == "janction":
2257:         names.append("JANCTION_RENDER_API_KEY")
2258:     for name in names:
2259:         present = bool(os.environ.get(name))
2260:         add("env:" + name, present, "set", "set" if present else "missing",
2261:             name + " is not set", "export " + name)
2262:     run_dir.mkdir(parents=True, exist_ok=True)
2263:     free = shutil.disk_usage(run_dir).free
2264:     add("disk", free >= MIN_FREE_BYTES, f">= {MIN_FREE_BYTES} bytes", free,
2265:         f"not enough free disk: {free} bytes", "free disk space")
2266:     if series and series.get("music"):
2267:         source = Path(series["music"]).expanduser()
2268:         captured = next(run_dir.glob("music.*"), None)
2269:         target = captured or source
2270:         if target.exists():
2271:             problem = music_problem(target)
2272:         else:
2273:             problem = f"music file not found: {target}"
2274:         add("music", problem is None, "one audio stream with duration",
2275:             problem or "ok", problem or "", "fix or remove the music path")
2276:     pending = pending_work(series, run_dir, provider) if series else None
2277:     if pending and approval.get("approved_budget_usd") is not None:
2278:         state = ledger_state(_read_json(run_dir / "ledger.json", {"entries": []}))
2279:         available = (approval["approved_budget_usd"]
2280:                      - state["spent_usd"] - state["reserved_usd"])
2281:         add("budget", pending["usd"] <= available + 1e-9,
2282:             f"<= ${available:.2f}", f"${pending['usd']}",
2283:             f"remaining work ${pending['usd']} exceeds available authorization "
2284:             f"${available:.2f} (approved ${approval['approved_budget_usd']})",
2285:             "raise the approved budget or trim the series")
2286:     if pending and pending["kie_tasks"]:
2287:         model = series["kie"]["model"]
2288:         caps = provider_caps.CAPABILITIES.get(model) or {}
2289:         qualified = (caps.get("status") == "verified"
2290:                      or provider_caps.is_qualified(model, series["segment_seconds"]))
2291:         add("capability", qualified, f"{model} qualified for spend",
2292:             "qualified" if qualified else caps.get("status", "unknown"),
2293:             f"{model} at {series['segment_seconds']} s is not qualified for spend",
2294:             "run the approved capability probe (P7-0a)")
2295:     if pending and pending["kie_tasks"] and os.environ.get("KIE_API_KEY"):
2296:         need = pending["kie_credits"]
2297:         try:
2298:             credits = kie_credits(os.environ["KIE_API_KEY"])
2299:             add("kie", credits >= need, f">= {need:.0f} credits", credits,
2300:                 f"KIE balance too low: {credits} credits", "top up KIE")
2301:         except Exception as error:  # noqa: BLE001 - shown to the operator
2302:             add("kie", False, f">= {need:.0f} credits", "unreadable",
2303:                 "KIE balance unavailable: " + _redact_credentials(str(error)),
2304:                 "check KIE_API_KEY")
2305:     if pending and pending["voice_characters"] and os.environ.get("ELEVENLABS_API_KEY"):
2306:         need = pending["voice_characters"]
2307:         try:
2308:             remaining, tier = elevenlabs_account(os.environ["ELEVENLABS_API_KEY"])
2309:             add("elevenlabs:quota", remaining >= need, f">= {need} characters",
2310:                 remaining, f"ElevenLabs quota too low: {remaining} characters left",
2311:                 "top up ElevenLabs")
2312:             add("elevenlabs:tier", tier != "free",
2313:                 "a paid plan", tier or "unknown",
2314:                 "ElevenLabs API requires a paid plan (tier: free); "
2315:                 "upgrade before generating narration", "upgrade ElevenLabs")
2316:         except Exception as error:  # noqa: BLE001
2317:             add("elevenlabs:quota", False, f">= {need} characters", "unreadable",
2318:                 "ElevenLabs account unavailable: " + _redact_credentials(str(error)),
2319:                 "check ELEVENLABS_API_KEY")
2320:     if pending and pending["previz_jobs"] and provider == "janction":
2321:         need = pending["previz_yen"] * (1 + RETRY_RESERVE_FRACTION)
2322:         try:
2323:             balance = janction_balance_yen()
2324:             if balance is None:
2325:                 add("janction", False, f">= {need:.0f} JPY", "unreadable",
2326:                     "JANCTION balance could not be read; refusing to spend",
2327:                     "check janction-render login")
2328:             else:
2329:                 add("janction", balance >= need, f">= {need:.0f} JPY", balance,
2330:                     f"JANCTION balance too low: {balance} JPY", "top up JANCTION")
2331:         except Exception as error:  # noqa: BLE001
2332:             add("janction", False, f">= {need:.0f} JPY", "unreadable",
2333:                 "JANCTION balance unavailable: " + _redact_credentials(str(error)),
2334:                 "check janction-render login")
2335:     failed = [check["id"] for check in checks if not check["ok"]]
2336:     return {"ok": not failed, "checks": checks, "failed": failed,
2337:             "provider": provider,
2338:             "checked_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
2339: 
2340: 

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
 succeeded in 850ms:
17:class CapabilityTests(unittest.TestCase):
35:    def test_provisional_model_is_not_spendable_until_qualified(self):
40:            with self.assertRaisesRegex(caps.CapabilityError, "not qualified"):
41:                caps.quote(MINI, 14, 14)
311:        "janction_yen": round(previz_yen, 2),
312:        "janction_usd": round(previz_usd, 2),
314:        "kie_credits": round(kie_credits, 2),
315:        "kie_usd": round(kie_usd, 2),
503:    if approval.get("previz_provider", "janction") not in ("janction", "sculta"):
657:def _kie_actual(record, fallback_usd):
678:def ensure_reference(uploads, run_uuid, ordinal, path, key,
1001:def kie_credits(key):
1020:def janction_balance_yen():
1021:    process = subprocess.Popen([pipeline.janction_bin(), "balance"],
1042:def janction_estimate(scene_path, max_yen):
1044:        [pipeline.janction_bin(), "estimate", str(scene_path),
1050:        raise RuntimeError("janction estimate failed: " + (result.stderr or "")[-400:])
1060:        raise RuntimeError("janction estimate has no price: " + json.dumps(body)[:300])
1065:def janction_status(job_id):
1067:        result = subprocess.run([pipeline.janction_bin(), "status", job_id],
1093:def janction_render(scene_path, out_dir, max_yen, idem_key, estimate_id=None):
1100:    command[0] = pipeline.janction_bin()
1147:    subprocess.run([pipeline.janction_bin(), "download", job_id, "--out", str(work)],
1155:    gpu = _gpu_seconds_from_job(janction_status(job_id))
1252:            estimate_value = janction_estimate(scene, max_yen_per_job)
1266:                output = janction_render(scene, work, int(estimate_value["yen"]), key,
1274:                job_state = janction_status(job_id) if job_id else None
1306:                subprocess.run([pipeline.janction_bin(), "download", match.group(1),
1591:def _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key):
1598:    url = ensure_reference(uploads, approval["run_uuid"], ordinal, previz, kie_key)
1602:    return pipeline.kie_payload(derived, url)
1605:def _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key, ledger,
1618:        commit(ledger, key, _kie_actual(record, fallback_usd),
1693:    _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key, ledger,
1697:def stage_clips(run_dir, series, approval, ledger_path, kie_key):
1715:        payload = _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key)
1720:            task_id = pipeline.create_task(payload, kie_key)
1734:        _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key,
2189:                    kie_retry_usd += (attempts - 1) * per_clip["retry_allowance_usd"]
2200:        "kie_credits": round(kie_credits, 2),
2233:def preflight_report(series, approval=None, run_dir=None, provider=None):
2295:    if pending and pending["kie_tasks"] and os.environ.get("KIE_API_KEY"):
2298:            credits = kie_credits(os.environ["KIE_API_KEY"])
2323:            balance = janction_balance_yen()
2342:    report = preflight_report(series, approval, run_dir)
2357:        stage_clips(out, series, approval, ledger_path, os.environ["KIE_API_KEY"])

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
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'function Lines($p,$a,$b) { $x=Get-Content $p; $a..$b | ForEach-Object { '"'{0}: {1}' -f "'$_,$x[$_-1] } }
Lines pipelines/blender_kie/long_pipeline.py 290 335
Lines pipelines/blender_kie/long_pipeline.py 2340 2469
Get-Content pipelines/blender_kie/provider_caps.py
rg -n '"'def (ledger_state|reserve|release)|\"failed\"' pipelines/blender_kie -g '*ledger*.py'
rg -n '2\\.41|16\\.65' tasks/CINEMATIC-UPGRADE/claude-codex.md docs/MIGRATION-PLAN-2026-12-10.md
rg --files pipelines/blender_kie -g '*series*.json'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'function Lines($p,$a,$b) { $x=Get-Content $p; $a..$b | ForEach-Object { '"'{0}: {1}' -f "'$_,$x[$_-1] } }
Lines pipelines/blender_kie/tests/test_long_pipeline.py 275 395
Lines pipelines/blender_kie/tests/test_long_pipeline.py 600 695
Get-Content pipelines/blender_kie/tests/test_provider_caps.py' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
codex
The submit path now checks qualification before upload. I’m checking two remaining cases where preflight may disagree with execution: an exhausted retry and a reference whose measured duration differs from the planned duration.
 succeeded in 1375ms:
275:         with tempfile.TemporaryDirectory() as tmp:
276:             run = Path(tmp)
277:             approval = lp.init_run(run, SERIES, 20.0)
278:             ledger_path = run / "ledger.json"
279:             (run / "previz").mkdir()
280:             for ordinal in range(1, 33):
281:                 (run / "previz" / f"previz_{ordinal:02d}.mp4").write_bytes(b"v")
282:             seen = {}
283: 
284:             def create_task(payload, key):
285:                 ledger = json.loads(ledger_path.read_text(encoding="utf8"))
286:                 seen["intent"] = any(e["state"] == "intent" for e in ledger["entries"])
287:                 raise RuntimeError("lost response")
288: 
289:             with mock.patch.object(lp, "previz_ok", return_value=True), \
290:                     mock.patch.object(lp, "ensure_reference",
291:                                       return_value="https://tempfile.redpandaai.co/x.mp4"), \
292:                     mock.patch.object(lp, "ffprobe", return_value={"duration": 15.0}), \
293:                     mock.patch.dict(lp.provider_caps.SPEND_QUALIFICATIONS,
294:                                     {(lp.KIE_MODEL, 15.0): "test"}), \
295:                     mock.patch.object(pipeline, "create_task", side_effect=create_task):
296:                 with self.assertRaises(RuntimeError):
297:                     lp.stage_clips(run, SERIES, approval, ledger_path, "k")
298:             self.assertTrue(seen["intent"])
299:             ledger = json.loads(ledger_path.read_text(encoding="utf8"))
300:             self.assertIn("unknown", {e["state"] for e in ledger["entries"]})
301: 
302:     def test_overlong_reference_blocks_upload_and_submit(self):
303:         with tempfile.TemporaryDirectory() as tmp:
304:             run = Path(tmp)
305:             approval = lp.init_run(run, SERIES, 20.0)
306:             ledger_path = run / "ledger.json"
307:             (run / "previz").mkdir()
308:             for ordinal in range(1, 33):
309:                 (run / "previz" / f"previz_{ordinal:02d}.mp4").write_bytes(b"v")
310:             with mock.patch.object(lp, "previz_ok", return_value=True), \
311:                     mock.patch.object(lp, "ffprobe", return_value={"duration": 15.2}), \
312:                     mock.patch.object(lp, "ensure_reference") as reference, \
313:                     mock.patch.object(pipeline, "upload_to_kie") as upload, \
314:                     mock.patch.object(pipeline, "create_task") as create:
315:                 with self.assertRaises(lp.provider_caps.CapabilityError):
316:                     lp.stage_clips(run, SERIES, approval, ledger_path, "k")
317:                 reference.assert_not_called()
318:                 upload.assert_not_called()
319:                 create.assert_not_called()
320: 
321:     def test_terminal_poll_retry_cannot_reach_upload_unqualified(self):
322:         with tempfile.TemporaryDirectory() as tmp:
323:             run = Path(tmp)
324:             approval = lp.init_run(run, SERIES, 20.0)
325:             ledger_path = run / "ledger.json"
326:             (run / "previz").mkdir()
327:             for ordinal in range(1, 33):
328:                 (run / "previz" / f"previz_{ordinal:02d}.mp4").write_bytes(b"v")
329:             ledger = json.loads(ledger_path.read_text(encoding="utf8"))
330:             key1 = lp.op_key(approval, "kie", 1)
331:             lp.reserve(ledger, 20.0, key1, 0.36, "kie", 1, 1)
332:             lp.set_provider(ledger, key1, "task-1")
333:             lp._write_json(ledger_path, ledger)
334:             with mock.patch.object(lp, "previz_ok", return_value=True), \
335:                     mock.patch.object(lp, "ffprobe", return_value={"duration": 15.0}), \
336:                     mock.patch.object(pipeline, "poll_task",
337:                                       side_effect=RuntimeError("KIE task failed: x")), \
338:                     mock.patch.object(lp, "ensure_reference") as reference, \
339:                     mock.patch.object(pipeline, "upload_to_kie") as upload, \
340:                     mock.patch.object(pipeline, "create_task") as create:
341:                 with self.assertRaises(lp.provider_caps.CapabilityError):
342:                     lp.stage_clips(run, SERIES, approval, ledger_path, "k")
343:                 reference.assert_not_called()
344:                 upload.assert_not_called()
345:                 create.assert_not_called()
346: 
347: 
348: class HardeningTests(unittest.TestCase):
349:     def test_nan_budget_is_rejected_before_json_parsing(self):
350:         with tempfile.TemporaryDirectory() as tmp:
351:             path = Path(tmp) / "series.json"
352:             text = json.dumps(SERIES).replace('"budget_usd": 20', '"budget_usd": NaN')
353:             path.write_text(text, encoding="utf8")
354:             with self.assertRaises(ValueError):
355:                 lp.load_series(path)
356: 
357:     def test_non_finite_state_cannot_be_serialized(self):
358:         with tempfile.TemporaryDirectory() as tmp:
359:             with self.assertRaises(ValueError):
360:                 lp._write_json(Path(tmp) / "state.json", {"usd": float("inf")})
361: 
362:     def test_run_path_must_end_with_series_and_run(self):
363:         good = lp.validate_run_path("runs/business-collapse-001/2026-11-28-a", SERIES)
364:         self.assertTrue(str(good).endswith("2026-11-28-a"))
365:         for bad in ("runs/business-collapse-001/other",
366:                     "runs/business-collapse-001/2026-11-28-a/../escape",
367:                     "C:/tmp/outside"):
368:             with self.assertRaises(ValueError):
369:                 lp.validate_run_path(bad, SERIES)
370: 
371:     def test_unreachable_cached_url_is_refreshed(self):
372:         with tempfile.TemporaryDirectory() as tmp:
373:             path = Path(tmp) / "previz_01.mp4"
374:             path.write_bytes(b"video")
375:             calls = []
376: 
377:             def upload(p, key, name):
378:                 calls.append(name)
379:                 return "https://tempfile.redpandaai.co/" + name
380: 
381:             uploads = {"uploads": {}}
382:             lp.ensure_reference(uploads, "uuid", 1, path, "k", upload=upload,
383:                                 now=1000, probe=lambda url: True)
384:             lp.ensure_reference(uploads, "uuid", 1, path, "k", upload=upload,
385:                                 now=1100, probe=lambda url: False)
386:             self.assertEqual(len(calls), 2)
387:             self.assertIn("_g2_", calls[1])
388: 
389:     def test_entirely_black_video_is_flagged(self):
390:         errors = lp.black_errors([(0.0, 484.0, 484.0)])
391:         self.assertEqual(len(errors), 1)
392: 
393:     def test_short_video_is_rejected_before_encoding(self):
394:         probe = {"frames": 288, "fps": 24.0, "width": 480, "height": 854, "duration": 12.0}
395:         with mock.patch.object(lp, "ffprobe", return_value=probe):
600:             calls = []
601: 
602:             def fake_render(scene, work, max_yen, key, estimate_id=None):
603:                 calls.append(key)
604:                 Path(work).mkdir(parents=True, exist_ok=True)
605:                 Path(work, "out.mp4").write_bytes(b"previz")
606:                 if len(calls) == 1:
607:                     raise lp.JanctionError("failed", "job j_FAIL1 failed")
608:                 return "job j_OK2 done gpu_seconds: 1.5"
609: 
610:             with mock.patch.object(lp, "janction_estimate",
611:                                    return_value={"yen": 10.0, "estimate_id": "e1"}), \
612:                     mock.patch.object(lp, "janction_render", side_effect=fake_render), \
613:                     mock.patch.object(lp, "janction_status",
614:                                       return_value={"status": "failed",
615:                                                     "failure": {"charged_yen": 10}}), \
616:                     mock.patch.object(lp.pipeline, "find_previz",
617:                                       side_effect=lambda d: Path(d, "out.mp4")), \
618:                     mock.patch.object(lp, "normalize_video",
619:                                       side_effect=lambda src, dst: Path(dst).write_bytes(b"p") or dst), \
620:                     mock.patch.object(lp, "previz_ok",
621:                                       side_effect=lambda path: Path(path).exists()), \
622:                     mock.patch.object(lp.subprocess, "run",
623:                                       return_value=SimpleNamespace(stdout="", stderr="",
624:                                                                    returncode=0)):
625:                 lp.stage_previz(run, SERIES, approval, ledger_path, 40)
626:             ledger = json.loads(ledger_path.read_text(encoding="utf8"))
627:             failed = [e for e in ledger["entries"]
628:                       if e["stage"] == "previz" and e["ordinal"] == 1
629:                       and e["attempt"] == 1][0]
630:             self.assertEqual(failed["state"], "failed")
631:             self.assertGreater(failed["usd"], 0)
632:             self.assertEqual(failed["cost_status"], "provider")
633: 
634:     def test_pending_previz_counts_a_failed_attempt_that_needs_a2(self):
635:         with tempfile.TemporaryDirectory() as tmp:
636:             run = Path(tmp)
637:             approval = lp.init_run(run, SERIES, 20.0)
638:             key = lp.op_key(approval, "previz", 1)
639:             lp._write_json(run / "ledger.json", {"entries": [{
640:                 "key": key, "stage": "previz", "ordinal": 1, "attempt": 1,
641:                 "state": "failed", "usd": 0.0, "provider_id": "j_1",
642:             }]})
643:             with mock.patch.object(lp, "previz_ok",
644:                                    side_effect=lambda path: "previz_01" not in str(path)):
645:                 pending = lp.pending_work(SERIES, run)
646:             self.assertEqual(pending["previz_jobs"], 1)
647: 
648:     def test_tts_dollar_reserve_covers_two_attempts(self):
649:         with tempfile.TemporaryDirectory() as tmp:
650:             run = Path(tmp)
651:             lp.init_run(run, SERIES, 20.0)
652:             with mock.patch.object(lp, "previz_ok", return_value=True), \
653:                     mock.patch.object(lp, "clip_ok", return_value=True), \
654:                     mock.patch.object(lp, "voice_binding_ok", return_value=False):
655:                 pending = lp.pending_work(SERIES, run)
656:             chars = lp.narration_characters(SERIES)
657:             self.assertAlmostEqual(pending["voice_characters"], chars * 2)
658:             self.assertGreaterEqual(pending["usd"],
659:                                     chars * 2 * lp.TTS_USD_PER_CREDIT - 0.01)
660: 
661:     def test_mixed_separator_network_music_is_rejected(self):
662:         bad = copy.deepcopy(SERIES)
663:         bad["music"] = "\\/server/share/track.mp3"
664:         with self.assertRaises(ValueError):
665:             lp.validate_series(bad, dry_run=True)
666: 
667:     def test_shot_id_with_trailing_newline_is_rejected(self):
668:         bad = copy.deepcopy(SERIES)
669:         bad["segments"][0]["shot_id"] = "s01\n"
670:         with self.assertRaises(ValueError):
671:             lp.validate_series(bad, dry_run=True)
672: 
673:     def test_checking_report_does_not_promote_the_candidate_hash(self):
674:         with tempfile.TemporaryDirectory() as tmp:
675:             run = Path(tmp)
676:             approval = lp.init_run(run, SERIES, 20.0)
677:             final = run / "final.mp4"
678:             final.write_bytes(b"accepted")
679:             accepted = lp.write_report(run, SERIES, approval)["final_sha256"]
680:             final.write_bytes(b"candidate")
681:             checking = lp.write_report(run, SERIES, approval, status="checking")
682:             self.assertEqual(checking["final_sha256"], accepted)
683:             self.assertNotEqual(checking["observed_final_sha256"], accepted)
684:             promoted = lp.write_report(run, SERIES, approval)
685:             self.assertEqual(promoted["final_sha256"], lp._sha256_file(final))
686: 
687:     def test_music_must_have_a_decodable_audio_stream(self):
688:         with mock.patch.object(lp, "_streams", return_value=[{"codec_type": "video"}]):
689:             self.assertIn("no audio stream", lp.music_problem("m.mp3"))
690:         with mock.patch.object(lp, "_streams", return_value=[{"codec_type": "audio"}]), \
691:                 mock.patch.object(lp, "ffprobe", return_value={"duration": 0.0}):
692:             self.assertIn("no duration", lp.music_problem("m.mp3"))
693:         with mock.patch.object(lp, "_streams", return_value=[{"codec_type": "audio"}]), \
694:                 mock.patch.object(lp, "ffprobe", return_value={"duration": 30.0}):
695:             self.assertIsNone(lp.music_problem("m.mp3"))
"""Capability registry and quote contract (P1-0)."""

import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import provider_caps as caps  # noqa: E402

MINI = "bytedance/seedance-2-mini"
TWO_FIVE = "bytedance/seedance-2-5"


class CapabilityTests(unittest.TestCase):
    def test_mini_accepts_4_and_15_rejects_16(self):
        caps.check_request(MINI, 4)
        caps.check_request(MINI, 15)
        with self.assertRaises(caps.CapabilityError):
            caps.check_request(MINI, 16)

    def test_rejects_31_seconds_and_unknown_model(self):
        with self.assertRaises(caps.CapabilityError):
            caps.check_request(MINI, 31)
        with self.assertRaises(caps.CapabilityError):
            caps.check_request("bytedance/unknown", 15)

    def test_disabled_model_compiles_but_cannot_be_quoted(self):
        caps.check_request(TWO_FIVE, 8, for_spend=False)
        with self.assertRaises(caps.CapabilityError):
            caps.quote(TWO_FIVE, 8)

    def test_provisional_model_is_not_spendable_until_qualified(self):
        with self.assertRaises(caps.CapabilityError):
            caps.quote(MINI, 15, 15)
        with mock.patch.dict(caps.SPEND_QUALIFICATIONS, {(MINI, 15.0): "probe-1"}):
            self.assertEqual(caps.quote(MINI, 15, 15)["credits"], 72)
            with self.assertRaisesRegex(caps.CapabilityError, "not qualified"):
                caps.quote(MINI, 14, 14)

    def test_negative_and_non_finite_inputs_rejected(self):
        for bad in (-1, float("nan"), float("inf")):
            with self.assertRaises(caps.CapabilityError):
                caps.check_request(MINI, bad)
            with self.assertRaises(caps.CapabilityError):
                caps.check_request(MINI, 15, ref_video_seconds=bad)

    def test_reference_limits(self):
        caps.check_request(MINI, 15, ref_videos=3, ref_video_seconds=15)
        with self.assertRaises(caps.CapabilityError):
            caps.check_request(MINI, 15, ref_videos=4)
        with self.assertRaises(caps.CapabilityError):
            caps.check_request(MINI, 15, ref_video_seconds=16)

    def test_quote_matches_the_measured_task(self):
        q = caps.quote(MINI, 15, 15, for_spend=False)
        self.assertEqual(q["billed_seconds"], 30.0)
        self.assertEqual(q["credits"], 72)
        self.assertEqual(q["base_usd"], 0.36)
        self.assertEqual(q["reservation_usd"], 0.36)
        self.assertEqual(q["retry_allowance_usd"], 0.36)

    def test_quote_scales_with_duration(self):
        q = caps.quote(MINI, 10, 10, for_spend=False)
        self.assertEqual(q["credits"], 48)


if __name__ == "__main__":
    unittest.main()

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
 succeeded in 3996ms:
290: def narration_characters(series):
291:     return sum(len(segment["narration"]) for segment in series["segments"])
292: 
293: 
294: def estimate(series, previz_provider="janction"):
295:     count = len(series["segments"])
296:     previz_yen = (
297:         0.0 if previz_provider == "sculta" else
298:         count * SEGMENT_FRAMES * JANCTION_GPU_SECONDS_PER_FRAME
299:         * JANCTION_JPY_PER_GPU_SECOND
300:     )
301:     per_clip = provider_caps.quote(
302:         series["kie"]["model"], series["segment_seconds"], series["segment_seconds"],
303:         for_spend=False)
304:     kie_credits = count * per_clip["credits"]
305:     tts_credits = narration_characters(series)
306:     previz_usd = previz_yen * JPY_PER_USD
307:     kie_usd = kie_credits * USD_PER_CREDIT
308:     tts_usd = tts_credits * TTS_USD_PER_CREDIT
309:     return {
310:         "janction_jobs": 0 if previz_provider == "sculta" else count,
311:         "janction_yen": round(previz_yen, 2),
312:         "janction_usd": round(previz_usd, 2),
313:         "kie_tasks": count,
314:         "kie_credits": round(kie_credits, 2),
315:         "kie_usd": round(kie_usd, 2),
316:         "tts_requests": count,
317:         "tts_characters": tts_credits,
318:         "tts_usd": round(tts_usd, 2),
319:         "total_usd": round(previz_usd + kie_usd + tts_usd, 2),
320:     }
321: 
322: 
323: def plan_summary(series, previz_provider="janction"):
324:     summary = estimate(series, previz_provider)
325:     count = len(series["segments"])
326:     summary.update({
327:         "series_id": series["series_id"],
328:         "run_id": series["run_id"],
329:         "segments": count,
330:         "frames_per_clip": SEGMENT_FRAMES,
331:         "card_frames": CARD_FRAMES,
332:         "total_frames": total_frames(count),
333:         "total_seconds": total_seconds(count),
334:         "shots": [
335:             {"ordinal": i, "shot_id": s["shot_id"],
2340: 
2341: def _preflight(series, approval, run_dir):
2342:     report = preflight_report(series, approval, run_dir)
2343:     for check in report["checks"]:
2344:         if not check["ok"]:
2345:             raise SystemExit(check["message"])
2346: 
2347: 
2348: def _execute(out, series, approval, args, segments_range=(SEGMENTS, SEGMENTS),
2349:              gate=True):
2350:     out = Path(out)
2351:     try:
2352:         if gate:
2353:             _preflight(series, approval, out)
2354:         ledger_path = out / "ledger.json"
2355:         stage_previz(out, series, approval, ledger_path, args.max_yen)
2356:         stage_voice(out, series, approval, ledger_path, os.environ["ELEVENLABS_API_KEY"])
2357:         stage_clips(out, series, approval, ledger_path, os.environ["KIE_API_KEY"])
2358:         stage_assemble(out, series, approval)
2359:         write_report(out, series, approval, status="checking")
2360:         errors = check_run(out, allow_candidate=True, segments_range=segments_range)
2361:         if errors:
2362:             raise SystemExit("check failed: " + "; ".join(errors))
2363:         record = write_report(out, series, approval)
2364:         errors = check_run(out, segments_range=segments_range)
2365:         if errors:
2366:             raise SystemExit("check failed: " + "; ".join(errors))
2367:     except BaseException as error:
2368:         message = _redact_credentials(str(error))
2369:         try:
2370:             write_report(out, series, approval, status="failed", error=message)
2371:         except Exception:
2372:             pass
2373:         if isinstance(error, KeyboardInterrupt):
2374:             raise
2375:         if isinstance(error, SystemExit):
2376:             raise SystemExit(message) from None
2377:         raise SystemExit(message) from None
2378:     print("final:", record["final"])
2379: 
2380: 
2381: def command_render(args, segments_range=(SEGMENTS, SEGMENTS)):
2382:     series_path = Path(args.series)
2383:     series = validate_series(load_series(series_path), segments_range=segments_range)
2384:     out = validate_run_path(args.out, series)
2385:     approved = min(_finite_number(series["budget_usd"], "budget_usd"),
2386:                    _finite_number(args.approve_budget, "approve budget", minimum=0.01))
2387:     provider = getattr(args, "previz_provider", "janction")
2388:     if provider not in ("janction", "sculta"):
2389:         raise SystemExit("--previz-provider must be janction or sculta")
2390:     review = review_binding(series_path)
2391:     if review:
2392:         if review["verdict"] != "APPROVED":
2393:             raise SystemExit(
2394:                 f"content review verdict is {review['verdict'] or 'missing'}, "
2395:                 "not APPROVED; refusing to render")
2396:         for field, path in (("script_sha256", series_path.parent / "script.md"),
2397:                             ("series_sha256", series_path)):
2398:             if path.exists() and _sha256_lf(path) != review[field]:
2399:                 raise SystemExit(
2400:                     f"{path.name} changed since the APPROVED review "
2401:                     f"({_sha256_lf(path)[:8]} != {str(review[field])[:8]}); "
2402:                     "re-review before rendering")
2403:     out.mkdir(parents=True, exist_ok=True)
2404:     with run_lock(out):
2405:         # Gate first: a blocked render must not leave an "approved" run behind.
2406:         _preflight(series, {"approved_budget_usd": approved,
2407:                             "previz_provider": provider}, out)
2408:         approval = init_run(out, series, approved, provider, review)
2409:         _execute(out, series, approval, args, segments_range=segments_range,
2410:                  gate=False)
2411:     return 0
2412: 
2413: 
2414: def command_resume(args, segments_range=(SEGMENTS, SEGMENTS)):
2415:     out = Path(args.run)
2416:     series, approval = load_run(out, segments_range=segments_range)
2417:     out = validate_run_path(out, series)
2418:     with run_lock(out):
2419:         _execute(out, series, approval, args, segments_range=segments_range)
2420:     return 0
2421: 
2422: 
2423: def command_check(args, segments_range=(SEGMENTS, SEGMENTS)):
2424:     errors = check_run(args.run, segments_range=segments_range)
2425:     if errors:
2426:         for error in errors:
2427:             print("FAIL:", error)
2428:         return 1
2429:     series, _approval = load_run(args.run, segments_range=segments_range)
2430:     count = len(series["segments"])
2431:     print(f"OK: {count} clips, {total_frames(count)} frames, voice present, "
2432:           "no black runs, mapping ordered")
2433:     return 0
2434: 
2435: 
2436: def command_previz(args, segments_range=(SEGMENTS, SEGMENTS)):
2437:     """Refresh local previz only. Refuses any run not pinned to sculta."""
2438:     out = Path(args.run)
2439:     series, approval = load_run(out, segments_range=segments_range)
2440:     provider = approval.get("previz_provider", "janction")
2441:     if provider != "sculta":
2442:         raise SystemExit(
2443:             f"previz is local-only; this run is pinned to {provider}: {out}")
2444:     out = validate_run_path(out, series)
2445:     with run_lock(out):
2446:         stage_previz(out, series, approval, out / "ledger.json", 0)
2447:     record = _read_json(out / "long-run.json", {}) or {}
2448:     shots = (record.get("providers") or {}).get("previz") or {}
2449:     print(json.dumps({
2450:         "run": str(out),
2451:         "provider": "sculta",
2452:         "revision": sculta_previz.REVISION,
2453:         "shots": {k: {"shot_id": v.get("shot_id"), "sha256": v.get("sha256"),
2454:                       "revision": v.get("revision")}
2455:                   for k, v in sorted(shots.items())},
2456:     }, indent=2))
2457:     return 0
2458: 
2459: 
2460: def command_reconcile(args, segments_range=(SEGMENTS, SEGMENTS)):
2461:     """Record the real outcome of an intent/unknown entry; never guesses."""
2462:     out = Path(args.run)
2463:     ledger_path = out / "ledger.json"
2464:     if not ledger_path.exists():
2465:         raise SystemExit("no ledger.json in " + str(out))
2466:     if args.outcome not in ("committed", "failed"):
2467:         raise SystemExit("--outcome must be committed or failed")
2468:     usd = _finite_number(args.usd, "usd", minimum=0.0)
2469:     with run_lock(out):
"""One capability registry and one quote function for video providers.

Rules (docs/MIGRATION-PLAN-2026-12-10.md Â§1):
  - a model with no entry is rejected, never defaulted;
  - a disabled model may be compiled for offline inspection but never quoted for spend;
  - provisional limits come from unpreserved provider-doc extracts and must be confirmed by
    the P7-0a probe before any paid arm relies on them.
"""

import math

KIE_CREDITS_PER_SECOND = 2.4
USD_PER_CREDIT = 0.005

# (model, output_seconds) -> evidence id. Filled only by a recorded qualification such as the
# P7-0a probe; empty means no provisional configuration may spend.
SPEND_QUALIFICATIONS = {}

CAPABILITIES = {
    "bytedance/seedance-2-mini": {
        "status": "provisional",
        "duration": (4, 15),
        "ref_videos": 3,
        "ref_video_seconds": 15,
    },
    "bytedance/seedance-2-5": {
        "status": "disabled",
        "duration": (4, 30),
        "ref_videos": None,
        "ref_video_seconds": None,
        "reason": "no preserved capability extract; blocked for spend",
    },
}


class CapabilityError(ValueError):
    pass


def capability(model):
    try:
        return CAPABILITIES[model]
    except KeyError:
        raise CapabilityError("unknown or unverified video model: " + str(model)) from None


def is_qualified(model, seconds):
    return (model, float(seconds)) in SPEND_QUALIFICATIONS


def _finite_non_negative(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise CapabilityError(label + " must be a number")
    if not math.isfinite(float(value)) or float(value) < 0:
        raise CapabilityError(label + " must be finite and >= 0")


def check_request(model, seconds, ref_videos=0, ref_video_seconds=0, for_spend=False):
    """Reject a request the model cannot serve.

    for_spend rejects a disabled model and any provisional model that has no recorded
    qualification for this exact output duration.
    """
    caps = capability(model)
    _finite_non_negative(seconds, "duration")
    _finite_non_negative(ref_video_seconds, "reference duration")
    if for_spend:
        if caps["status"] == "disabled":
            raise CapabilityError(f"{model} is disabled for spend: {caps.get('reason', '')}")
        if caps["status"] != "verified" and not is_qualified(model, seconds):
            raise CapabilityError(
                f"{model} at {seconds:g} s is provisional and not qualified for spend; "
                "run the approved capability probe first")
    low, high = caps["duration"]
    if not low <= float(seconds) <= high:
        raise CapabilityError(f"{model} supports {low}-{high} s, got {seconds}")
    limit = caps["ref_videos"]
    if limit is not None and ref_videos > limit:
        raise CapabilityError(f"{model} supports at most {limit} reference videos")
    total = caps["ref_video_seconds"]
    if total is not None and ref_video_seconds > total + 0.1:
        raise CapabilityError(
            f"{model} supports at most {total} s of reference video")
    return caps


def quote(model, seconds, ref_video_seconds=0, retry=True, for_spend=True):
    """One quote used by plan, preflight and reservation.

    KIE bills reference input plus output seconds; the repo's 15 s clip with a 15 s previz
    reference is the measured 30 s / 72 credits per task.
    """
    check_request(model, seconds, ref_video_seconds=ref_video_seconds, for_spend=for_spend)
    billed = float(seconds) + float(ref_video_seconds)
    credits = round(billed * KIE_CREDITS_PER_SECOND, 4)
    base = round(credits * USD_PER_CREDIT, 4)
    return {
        "billed_seconds": billed,
        "credits": credits,
        "base_usd": base,
        "retry_allowance_usd": base if retry else 0.0,
        "reservation_usd": base,
    }
docs/MIGRATION-PLAN-2026-12-10.md:18:Baseline to preserve (verified, series entry points only): 129 offline tests; $2.41 short and
docs/MIGRATION-PLAN-2026-12-10.md:19:$16.65 long dry runs; reserve-before-spend ledger; preflight; hash-bound artifacts; snapshot
docs/MIGRATION-PLAN-2026-12-10.md:52:The two published fixture estimates must not change: short $2.41, long $16.65. `estimate`,
tasks/CINEMATIC-UPGRADE/claude-codex.md:23:  21.0 s. Short dry run (Sculta provider) → **$2.41**, 6 KIE tasks, 1,244 TTS chars, 2,256
tasks/CINEMATIC-UPGRADE/claude-codex.md:24:  frames / 94.0 s. 8-minute dry run → **$16.65**, 32 segments, 11,616 frames. `git status`
tasks/CINEMATIC-UPGRADE/claude-codex.md:276:- Short dry run: $2.41, 6 KIE tasks, 1,244 chars, 2,256 frames / 94.0 s — unchanged.
tasks/CINEMATIC-UPGRADE/claude-codex.md:277:- Long dry run: $16.65, 32 segments, 11,616 frames — unchanged.
tasks/CINEMATIC-UPGRADE/claude-codex.md:343:Verification: **147 tests OK**; short $2.41 / 6 tasks / 432 credits; long $16.65 / 32 segments /
tasks/CINEMATIC-UPGRADE/claude-codex.md:376:Verification: **151 tests OK**; dry runs $2.41 / 432 credits and $16.65 / 2,304 credits.
tasks/CINEMATIC-UPGRADE/claude-codex.md:405:Verification: **152 tests OK**; $2.41 and $16.65 dry runs unchanged.
tasks/CINEMATIC-UPGRADE/claude-codex.md:431:Verification: **154 tests OK**; $2.41 and $16.65 unchanged.
pipelines/blender_kie\series\business-collapse-short-001\series.json
pipelines/blender_kie\series\business-collapse-001\series.json
pipelines/blender_kie\tests\fixtures\series_8min.json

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
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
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
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "@'

import io, sys, json, os, unittest
from contextlib import redirect_stdout, ExitStack
from pathlib import Path
from unittest.mock import patch
sys.path[:0] = ['pipelines/blender_kie', 'pipelines/blender_kie/tests']
import long_pipeline as lp, short_pipeline as sp, test_provider_caps as tc
tests = unittest.defaultTestLoader.loadTestsFromModule(tc)
assert unittest.TextTestRunner(verbosity=1).run(tests).wasSuccessful()
for main, fixture, extra in [
    (sp.main, 'series/business-collapse-short-001/series.json', ['--previz-provider', 'sculta']),
    (lp.main, 'tests/fixtures/series_8min.json', []),
]:
    out = io.StringIO()
    with redirect_stdout(out):
        rc = main(['plan', '--series', 'pipelines/blender_kie/' + fixture, '--dry-run', *extra])
    result = json.loads(out.getvalue())
    print('dry-run', fixture, rc, result['total_usd'], result['kie_credits'])
series = lp.load_series('pipelines/blender_kie/tests/fixtures/series_8min.json')
series['segments'] = series['segments'][:1]
approval = {'run_uuid': 'offline', 'previz_provider': 'sculta', 'approved_budget_usd': 0.72}
run = Path('offline-in-memory')
ledger_path = run / 'ledger.json'
for case, states in [('measured', ()), ('exhausted', ('failed','failed')), ('retry-intent', ('failed','intent'))]:
    key1, key2 = (lp.op_key(approval, 'kie', 1, attempt=i) for i in (1, 2))
    ledger = {'entries': [{'stage':'kie', 'state':s, 'key':k, 'usd':0.36 if s=='intent' else 0, 'provider_id':'offline-task'} for k,s in zip((key1,key2), states)]}
    memory = {'ledger.json': ledger, 'approval.json': approval, 'uploads.json': {}}
    with ExitStack() as stack:
        def mock(obj, name, **kwargs):
            return stack.enter_context(patch.object(obj, name, **kwargs))
        mock(Path, 'mkdir', return_value=None)
        mock(lp, '_read_json', side_effect=lambda path, default=None: memory.get(Path(path).name, default))
        mock(lp, '_write_json', return_value=None)
        mock(lp, 'clip_ok', return_value=False)
        mock(lp, 'previz_ok', return_value=True)
        mock(lp, 'voice_binding_ok', return_value=True)
        mock(lp, 'ffprobe', return_value={'duration':15.1})
        mock(lp.shutil, 'which', return_value='offline')
        mock(lp.shutil, 'disk_usage', return_value=type('Disk',(),{'free': lp.MIN_FREE_BYTES})())
        mock(lp, 'kie_credits', return_value=72)
        payload = mock(lp, '_kie_payload', return_value={})
        mock(lp.pipeline, 'create_task', side_effect=AssertionError('unexpected submission'))
        poll = mock(lp.pipeline, 'poll_task', side_effect=RuntimeError('KIE task failed: offline terminal'))
        stack.enter_context(patch.dict(os.environ, {'KIE_API_KEY':'offline','ELEVENLABS_API_KEY':'offline'}))
        stack.enter_context(patch.dict(lp.provider_caps.SPEND_QUALIFICATIONS,{(series['kie']['model'],15.0):'offline'}))
        if case=='measured':
            approval['approved_budget_usd']=0.36
            ledger['entries']=[{'stage':'kie','state':'failed','key':key1,'usd':0,'provider_id':'offline-task'}]
        else:
            approval['approved_budget_usd']=0.72
        report = lp.preflight_report(series, approval, run)
        print(case, lp.pending_work(series, run), 'preflight:', report['ok'], report['failed'])
        try:
            lp.stage_clips(run, series, approval, ledger_path, 'offline')
        except (SystemExit, RuntimeError) as err:
            print('execution:', str(err), 'payload calls:',payload.call_count,'polls:',poll.call_count,'states:',[e['state'] for e in ledger['entries']])

'@ | python -B -" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
 exited 1 in 895ms:
Unable to create process using '"C:\Users\Y.CHEHBOUB\.agent-reach-venv\Scripts\python.exe" -B -': Access is denied.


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
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '0\\.3612|72\\.24|exhaust|remaining_attempt|retry.*credits|def test_.*(pending|preflight|settle|dry_run)' pipelines/blender_kie/tests
rg -n 'def (release|reserve|ledger_state|assert_no_unknown)|pending_work|ffprobe\\(' pipelines/blender_kie/long_pipeline.py
rg -n 'def main|if .*dry_run|return 3|def kie_payload|def poll_task' pipelines/blender_kie/pipeline.py
rg -n -m 5 'APPROVED|REVISE|remaining attempts|0\\.3612' tasks/CINEMATIC-UPGRADE/codex-review-p1-0-3.md | Select-Object -Last 5" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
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
 succeeded in 2600ms:
pipelines/blender_kie/tests\test_long_pipeline.py:23:    def test_fixture_is_valid_for_a_dry_run(self):
pipelines/blender_kie/tests\test_long_pipeline.py:415:    def test_palette_with_trailing_newline_is_rejected_before_spending(self):
pipelines/blender_kie/tests\test_long_pipeline.py:634:    def test_pending_previz_counts_a_failed_attempt_that_needs_a2(self):
pipelines/blender_kie/tests\test_long_pipeline.py:925:    def test_recovery_settles_provider_charge_not_the_reservation(self):
pipelines/blender_kie/tests\test_pipeline.py:178:    def test_full_dry_run_compiles_a_payload(self):
pipelines/blender_kie/tests\test_short_pipeline.py:79:    def test_short_dry_run_prints_the_derived_timeline(self):
pipelines/blender_kie/tests\test_short_pipeline.py:123:    def test_pending_work_counts_only_the_series_length(self):
pipelines/blender_kie/tests\test_short_pipeline.py:134:    def test_pending_counts_only_the_remaining_retry(self):
pipelines/blender_kie/tests\test_short_pipeline.py:201:    def test_pending_work_skips_paid_previz_when_sculta(self):
pipelines/blender_kie/tests\test_short_pipeline.py:404:    def test_preflight_report_flags_the_free_tier(self):
pipelines/blender_kie/tests\test_short_pipeline.py:419:    def test_preflight_requires_retry_allowance_in_credits(self):
pipelines/blender_kie/tests\test_short_pipeline.py:435:    def test_render_preflight_failure_leaves_no_approval(self):
519:def ledger_state(ledger):
534:def reserve(ledger, approved_usd, key, usd, stage, ordinal, attempt=1,
590:def release(ledger, key, note="terminal provider failure", charged_usd=0.0,
641:def assert_no_unknown(ledger, stage):
723:def ffprobe(path):
743:    probe = ffprobe(src)
761:    result = ffprobe(dst)
790:    probe = ffprobe(dst)
1377:        probe = ffprobe(path)
1390:        probe = ffprobe(path)
1407:        "duration": ffprobe(path)["duration"],
1508:        duration = ffprobe(voice_path)["duration"]
1583:        probe = ffprobe(path)
1597:        ref_videos=1, ref_video_seconds=ffprobe(previz)["duration"])
1711:        measured = ffprobe(_previz_path(run_dir, ordinal))["duration"]
1891:        if ffprobe(path)["duration"] <= 0:
1941:    probe = ffprobe(final)
2009:            probe = ffprobe(card_path)
2027:    probe = ffprobe(final)
2079:        return ffprobe(path)["duration"]
2131:def pending_work(series, run_dir, provider=None):
2276:    pending = pending_work(series, run_dir, provider) if series else None
60:def kie_payload(spec, video_url):
187:def poll_task(task_id, key, timeout=900, interval=5):
227:def main(argv=None):
240:    if not args.dry_run:
246:        return 3
269:        if args.dry_run:
302:    if args.dry_run:
33:End with 'VERDICT: APPROVED' or 'VERDICT: REVISE', findings if any.
398:- Blender-KIE, pipelines/blender_kie/long_pipeline.py, Kodak, series.json, REVISE, Windows locking, previz provenance, KIE retry, JANCTION, unittest
2042:End with exactly one line 'VERDICT: APPROVED' or 'VERDICT: REVISE', then findings with severity.
2775:tasks\DASHBOARD-SHORT\claude-codex.md:593:  round 1 REVISE (5 findings), round 2 REVISE (2 findings), round 3 APPROVED with no findings.
2778:tasks\CINEMATIC-UPGRADE\codex-review-2.md:297:3:Status: **rev 2 after Codex round 1 (REVISE)**. Companion to `docs/AUDIT-2026-12-10.md`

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
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'function Lines($p,$a,$b) { $x=Get-Content $p; $a..$b | ForEach-Object { '"'{0}: {1}' -f "'$_,$x[$_-1] } }
Lines pipelines/blender_kie/tests/test_short_pipeline.py 134 159
Lines pipelines/blender_kie/tests/test_short_pipeline.py 419 435
Lines pipelines/blender_kie/tests/test_long_pipeline.py 925 972
Lines pipelines/blender_kie/long_pipeline.py 519 553
Lines pipelines/blender_kie/pipeline.py 187 210
Lines docs/MIGRATION-PLAN-2026-12-10.md 38 55' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content 'C:/Users/Y.CHEHBOUB/.agent-reach-venv/pyvenv.cfg'
Get-Command node.exe -ErrorAction SilentlyContinue
rg -n 'cwd|VERDICT: REVISE|reservation.*nominal' tasks/CINEMATIC-UPGRADE/codex-review-p1-0-3.md | Select-Object -Last 8" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 713ms:
134:     def test_pending_counts_only_the_remaining_retry(self):
135:         series = short_series(1)
136:         with tempfile.TemporaryDirectory() as tmp:
137:             run = Path(tmp)
138:             approval = lp.init_run(run, series, 20.0)
139:             ledger = lp._read_json(run / "ledger.json")
140:             key = lp.op_key(approval, "kie", 1)
141:             lp.reserve(ledger, 20.0, key, 0.36, "kie", 1, 1)
142:             lp.release(ledger, key)
143:             lp._write_json(run / "ledger.json", ledger)
144:             with mock.patch.object(lp, "previz_ok", return_value=False), \
145:                     mock.patch.object(lp, "clip_ok", return_value=False), \
146:                     mock.patch.object(lp, "voice_binding_ok", return_value=False):
147:                 pending = lp.pending_work(series, run, provider="sculta")
148:         self.assertEqual(pending["kie_tasks"], 1)
149:         self.assertAlmostEqual(pending["kie_credits"], 72.0)
150:         self.assertEqual(pending["retry_reserve_usd"], 0.0)
151: 
152: 
153: class ScultaPrevizTests(unittest.TestCase):
154:     def test_sculta_plan_has_no_janction_units(self):
155:         summary = lp.plan_summary(short_series(6), "sculta")
156:         self.assertEqual(summary["janction_jobs"], 0)
157:         self.assertEqual(summary["janction_yen"], 0.0)
158:         self.assertEqual(summary["janction_usd"], 0.0)
159:         self.assertEqual(summary["total_usd"],
419:     def test_preflight_requires_retry_allowance_in_credits(self):
420:         series = short_series(1)
421:         with tempfile.TemporaryDirectory() as tmp, \
422:                 mock.patch.dict(os.environ, {"KIE_API_KEY": "k",
423:                                              "ELEVENLABS_API_KEY": "e"}), \
424:                 mock.patch.object(lp, "elevenlabs_account",
425:                                   return_value=(50000, "starter")), \
426:                 mock.patch.dict(lp.provider_caps.SPEND_QUALIFICATIONS,
427:                                 {(lp.KIE_MODEL, 15.0): "test"}):
428:             with mock.patch.object(lp, "kie_credits", return_value=100):
429:                 low = lp.preflight_report(series, run_dir=tmp, provider="sculta")
430:             with mock.patch.object(lp, "kie_credits", return_value=150):
431:                 high = lp.preflight_report(series, run_dir=tmp, provider="sculta")
432:         self.assertIn("kie", low["failed"])
433:         self.assertNotIn("kie", high["failed"])
434: 
435:     def test_render_preflight_failure_leaves_no_approval(self):
925:     def test_recovery_settles_provider_charge_not_the_reservation(self):
926:         with tempfile.TemporaryDirectory() as tmp:
927:             run = Path(tmp)
928:             approval = lp.init_run(run, SERIES, 20.0)
929:             (run / "clips").mkdir()
930:             clip = run / "clips" / "clip_01.mp4"
931:             clip.write_bytes(b"valid clip")
932:             key = lp.op_key(approval, "kie", 1)
933:             ledger = {"entries": [{
934:                 "key": key, "stage": "kie", "ordinal": 1, "attempt": 1,
935:                 "state": "intent", "usd": 0.36, "provider_id": "task-60",
936:             }]}
937:             lp._write_json(run / "ledger.json", ledger)
938:             seen = {}
939: 
940:             def fake_finish(run_dir, series, ordinal, task_id, kie_key, ledger,
941:                             ledger_path, entry_key, fallback_usd):
942:                 seen["state"] = [e["state"] for e in ledger["entries"]]
943:                 lp.commit(ledger, entry_key, lp._kie_actual({"creditsConsumed": 60},
944:                                                             fallback_usd))
945:                 lp._write_json(ledger_path, ledger)
946: 
947:             with mock.patch.object(lp, "_finish_kie_clip", side_effect=fake_finish):
948:                 lp.reconcile_accepted_clip(run, SERIES, 1, approval, ledger,
949:                                            run / "ledger.json", "k")
950:             self.assertEqual(seen["state"], ["intent"])
951:             settled = json.loads((run / "ledger.json").read_text(encoding="utf8"))
952:             self.assertAlmostEqual(settled["entries"][0]["usd"], 0.30)
953: 
954:     def test_card_colour_rejects_lavf_injection(self):
955:         for bad in ("#000000:x=1", "0x000000", "#GGGGGG", "#00000\n"):
956:             with self.assertRaises(ValueError):
957:                 lp.make_card("out.mp4", bad)
958: 
959:     def test_fframes_card_binary_is_used_when_configured(self):
960:         calls = []
961: 
962:         def fake_run(command, **kwargs):
963:             calls.append(command)
964:             return mock.Mock()
965: 
966:         with mock.patch.dict(lp.os.environ, {"FFRAMES_CARD_BIN": "title-card.exe"}), \
967:                 mock.patch.object(lp, "_run", side_effect=fake_run), \
968:                 mock.patch.object(lp, "ffprobe", return_value={"frames": lp.CARD_FRAMES}):
969:             lp.make_card("out.mp4", "#d9c7a3", text="Series", accent="#e05a3f")
970:         self.assertEqual(calls, [[
971:             "title-card.exe", "render", "--output", "out.mp4", "--title", "Series",
972:             "--ground", "#d9c7a3", "--accent", "#e05a3f",
519: def ledger_state(ledger):
520:     spent = 0.0
521:     reserved = 0.0
522:     unknown = []
523:     for entry in ledger["entries"]:
524:         if entry["state"] in ("committed", "failed"):
525:             spent += entry.get("usd", 0.0)
526:         elif entry["state"] in ("intent", "unknown"):
527:             reserved += entry.get("usd", 0.0)
528:         if entry["state"] == "unknown":
529:             unknown.append(entry["key"])
530:     return {"spent_usd": round(spent, 4), "reserved_usd": round(reserved, 4),
531:             "unknown": unknown}
532: 
533: 
534: def reserve(ledger, approved_usd, key, usd, stage, ordinal, attempt=1,
535:             provider_id=None, note=None):
536:     if any(entry["key"] == key for entry in ledger["entries"]):
537:         raise RuntimeError("operation key already recorded: " + key)
538:     state = ledger_state(ledger)
539:     if state["spent_usd"] + state["reserved_usd"] + usd > approved_usd + 1e-9:
540:         raise BudgetError(
541:             f"{key}: budget {approved_usd} would be exceeded "
542:             f"(spent {state['spent_usd']}, reserved {state['reserved_usd']}, need {usd})"
543:         )
544:     ledger["entries"].append({
545:         "key": key, "stage": stage, "ordinal": ordinal, "attempt": attempt,
546:         "state": "intent", "usd": round(usd, 4),
547:         "reserved_usd": round(usd, 4), "actual_usd": None,
548:         "cost_status": "estimated",
549:         "provider_id": provider_id, "note": note,
550:         "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
551:     })
552: 
553: 
187: def poll_task(task_id, key, timeout=900, interval=5):
188:     requests = _request()
189:     deadline = time.time() + timeout
190:     while time.time() < deadline:
191:         response = requests.get(
192:             KIE_API + "/jobs/recordInfo",
193:             headers={"Authorization": "Bearer " + key},
194:             params={"taskId": task_id},
195:             timeout=60,
196:         )
197:         response.raise_for_status()
198:         body = response.json()
199:         if body.get("code") != 200:
200:             raise RuntimeError("KIE recordInfo failed: " + json.dumps(body)[:500])
201:         data = body["data"]
202:         state = data.get("state")
203:         if state == "success":
204:             result = data.get("response") or {}
205:             if not result.get("resultUrls") and data.get("resultJson"):
206:                 result = json.loads(data["resultJson"])
207:             urls = result.get("resultUrls") or []
208:             if not urls:
209:                 raise RuntimeError("KIE task succeeded without resultUrls")
210:             return urls[0], data
38: ## 1. Capability, quote, and probe contract (P1-0)
39: 
40: | Provider / model | Duration | Reference limits | Billing | Status |
41: |---|---|---|---|---|
42: | KIE `bytedance/seedance-2-mini` | reported 4â€“15 s | reported â‰¤3 videos, â‰¤15 s total | input + output seconds; repo assumes 30 billed s per 15 s task | **provisional** until probe |
43: | KIE `bytedance/seedance-2-5` | unknown | unknown | unknown | **disabled** (no preserved extract) |
44: | Alternative video provider | per capability manifest | per manifest | per manifest | mock only until P7-0 |
45: 
46: **Quote contract.** `quote(shot, model, refs, retry_policy)` returns three explicit values:
47: 
48: - `base_usd` â€” the published/estimated cost of one attempt (what the plan prints).
49: - `retry_allowance_usd` â€” reserve for a second attempt (what preflight requires).
50: - `reservation_usd` â€” the amount reserved before **each** attempt (per-attempt ceiling).
51: 
52: The two published fixture estimates must not change: short $2.41, long $16.65. `estimate`,
53: `preflight_report`, `pending_work` and `reserve` all call this one function.
54: 
55: **Validation point.** Capability and duration/reference checks run **before** any upload or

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
 succeeded in 1603ms:
home = C:\Users\Y.CHEHBOUB\AppData\Local\Python\pythoncore-3.14-64
include-system-site-packages = false
version = 3.14.6
executable = C:\Users\Y.CHEHBOUB\AppData\Local\Python\pythoncore-3.14-64\python.exe
command = C:\Users\Y.CHEHBOUB\AppData\Local\Python\pythoncore-3.14-64\python.exe -m venv C:\Users\Y.CHEHBOUB\.agent-reach-venv

CommandType     Name                                               Version    Source                                   
-----------     ----                                               -------    ------                                   
Application     node.exe                                           26.12.1.0  C:\nvm4w\nodejs\node.exe                 
2175:140:- rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md (cwd=\\?\C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n, rollout_path=C:\Users\Y.CHEHBOUB\.codex\sessions\2026\11\28\rollout-2026-11-28T03-30-41-01a21ffd-8f7a-7753-aef9-f71280916590.jsonl, updated_at=2026-11-29T00:23:30+00:00, thread_id=01a21ffd-8f7a-7753-aef9-f71280916590)
5479:VERDICT: REVISE
5694:427:             old = os.getcwd()
6127:124: applies_to: cwd=C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n; reuse_rule=Findings describe reviewed HEAD 6aa999ca5c1f67b8d6bbbc94705743175f96ff10 in November 2026; recheck current source and review history before assuming they remain open.
6185:VERDICT: REVISE
6221:VERDICT: REVISE
7501:VERDICT: REVISE
7534:VERDICT: REVISE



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
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "@'

import io, sys, json, os, unittest
from contextlib import redirect_stdout, ExitStack
from pathlib import Path
from unittest.mock import patch
sys.path[:0] = ['pipelines/blender_kie', 'pipelines/blender_kie/tests']
import long_pipeline as lp, short_pipeline as sp, test_provider_caps as tc
assert unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromModule(tc)).wasSuccessful()
for main, fixture, extra in [
    (sp.main, 'series/business-collapse-short-001/series.json', ['--previz-provider', 'sculta']),
    (lp.main, 'tests/fixtures/series_8min.json', []),
]:
    out = io.StringIO()
    with redirect_stdout(out):
        rc = main(['plan', '--series', 'pipelines/blender_kie/' + fixture, '--dry-run', *extra])
    result = json.loads(out.getvalue())
    print('dry-run', fixture, rc, result['total_usd'], result['kie_credits'])
series = lp.load_series('pipelines/blender_kie/tests/fixtures/series_8min.json')
series['segments'] = series['segments'][:1]
series.pop('music', None)
run = Path('offline-in-memory')
for case, states, cap in [('measured', ('failed',), 0.36), ('exhausted', ('failed','failed'), 0.72), ('terminal-retry', ('failed','intent'), 0.72)]:
    approval = {'run_uuid': 'offline', 'previz_provider': 'sculta', 'approved_budget_usd':cap}
    ledger = {'entries': [{'stage':'kie', 'state':s, 'key':lp.op_key(approval,'kie',1,attempt=i), 'usd':0.36 if s=='intent' else 0, 'provider_id':'offline-task'} for i,s in enumerate(states,1)]}
    memory = {'ledger.json': ledger, 'approval.json': approval, 'uploads.json': {}}
    with ExitStack() as stack:
        def mock(obj, name, **kwargs):
            return stack.enter_context(patch.object(obj, name, **kwargs))
        mock(Path, 'mkdir', return_value=None)
        mock(lp, '_read_json', side_effect=lambda path, default=None: memory.get(Path(path).name, default))
        mock(lp, '_write_json', return_value=None)
        mock(lp, 'clip_ok', return_value=False)
        mock(lp, 'previz_ok', return_value=True)
        mock(lp, 'voice_binding_ok', return_value=True)
        mock(lp, 'ffprobe', return_value={'duration':15.1})
        mock(lp.shutil, 'which', return_value='offline')
        mock(lp.shutil, 'disk_usage', return_value=type('Disk',(),{'free': lp.MIN_FREE_BYTES})())
        mock(lp, 'kie_credits', return_value=72)
        payload = mock(lp, '_kie_payload', return_value={})
        mock(lp.pipeline, 'create_task', side_effect=AssertionError('unexpected submission'))
        poll = mock(lp.pipeline, 'poll_task', side_effect=RuntimeError('KIE task failed: offline terminal'))
        stack.enter_context(patch.dict(os.environ, {'KIE_API_KEY':'offline','ELEVENLABS_API_KEY':'offline'}))
        stack.enter_context(patch.dict(lp.provider_caps.SPEND_QUALIFICATIONS,{(series['kie']['model'],15.0):'offline'}))
        report = lp.preflight_report(series, approval, run)
        print(case, lp.pending_work(series, run), 'preflight:', report['ok'], report['failed'])
        try:
            lp.stage_clips(run, series, approval, run/'ledger.json', 'offline')
        except (SystemExit, RuntimeError) as err:
            print('execution:', str(err), 'payload calls:',payload.call_count,'polls:',poll.call_count,'states:',[e['state'] for e in ledger['entries']])

'@ | & 'C:/Users/Y.CHEHBOUB/AppData/Local/Python/pythoncore-3.14-64/python.exe' -B -" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 exited 1 in 410ms:
Program 'python.exe' failed to run: Access is deniedAt line:53 char:6
+ '@ | & 'C:/Users/Y.CHEHBOUB/AppData/Local/Python/pythoncore-3.14-64/p ...
+      ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~.
At line:2 char:1
+ @'
+ ~~
    + CategoryInfo          : ResourceUnavailable: (:) [], ApplicationFailedException
    + FullyQualifiedErrorId : NativeCommandFailed
 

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
hook: PermissionRequest
hook: PermissionRequest Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "@'

import io, sys, json, os, unittest
from contextlib import redirect_stdout, ExitStack
from pathlib import Path
from unittest.mock import patch
sys.path[:0] = ['pipelines/blender_kie', 'pipelines/blender_kie/tests']
import long_pipeline as lp, short_pipeline as sp, test_provider_caps as tc
assert unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromModule(tc)).wasSuccessful()
for main, fixture, extra in [
    (sp.main, 'series/business-collapse-short-001/series.json', ['--previz-provider', 'sculta']),
    (lp.main, 'tests/fixtures/series_8min.json', []),
]:
    out = io.StringIO()
    with redirect_stdout(out):
        rc = main(['plan', '--series', 'pipelines/blender_kie/' + fixture, '--dry-run', *extra])
    result = json.loads(out.getvalue())
    print('dry-run', fixture, rc, result['total_usd'], result['kie_credits'])
series = lp.load_series('pipelines/blender_kie/tests/fixtures/series_8min.json')
series['segments'] = series['segments'][:1]
series.pop('music', None)
run = Path('offline-in-memory')
for case, states, cap in [('measured', ('failed',), 0.36), ('exhausted', ('failed','failed'), 0.72), ('terminal-retry', ('failed','intent'), 0.72)]:
    approval = {'run_uuid': 'offline', 'previz_provider': 'sculta', 'approved_budget_usd':cap}
    ledger = {'entries': [{'stage':'kie', 'state':s, 'key':lp.op_key(approval,'kie',1,attempt=i), 'usd':0.36 if s=='intent' else 0, 'provider_id':'offline-task'} for i,s in enumerate(states,1)]}
    memory = {'ledger.json': ledger, 'approval.json': approval, 'uploads.json': {}}
    with ExitStack() as stack:
        def mock(obj, name, **kwargs):
            return stack.enter_context(patch.object(obj, name, **kwargs))
        mock(Path, 'mkdir', return_value=None)
        mock(lp, '_read_json', side_effect=lambda path, default=None: memory.get(Path(path).name, default))
        mock(lp, '_write_json', return_value=None)
        mock(lp, 'clip_ok', return_value=False)
        mock(lp, 'previz_ok', return_value=True)
        mock(lp, 'voice_binding_ok', return_value=True)
        mock(lp, 'ffprobe', return_value={'duration':15.1})
        mock(lp.shutil, 'which', return_value='offline')
        mock(lp.shutil, 'disk_usage', return_value=type('Disk',(),{'free': lp.MIN_FREE_BYTES})())
        mock(lp, 'kie_credits', return_value=72)
        payload = mock(lp, '_kie_payload', return_value={})
        mock(lp.pipeline, 'create_task', side_effect=AssertionError('unexpected submission'))
        poll = mock(lp.pipeline, 'poll_task', side_effect=RuntimeError('KIE task failed: offline terminal'))
        stack.enter_context(patch.dict(os.environ, {'KIE_API_KEY':'offline','ELEVENLABS_API_KEY':'offline'}))
        stack.enter_context(patch.dict(lp.provider_caps.SPEND_QUALIFICATIONS,{(series['kie']['model'],15.0):'offline'}))
        report = lp.preflight_report(series, approval, run)
        print(case, lp.pending_work(series, run), 'preflight:', report['ok'], report['failed'])
        try:
            lp.stage_clips(run, series, approval, run/'ledger.json', 'offline')
        except (SystemExit, RuntimeError) as err:
            print('execution:', str(err), 'payload calls:',payload.call_count,'polls:',poll.call_count,'states:',[e['state'] for e in ledger['entries']])

'@ | & 'C:/Users/Y.CHEHBOUB/AppData/Local/Python/pythoncore-3.14-64/python.exe' -B -" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
2026-12-10T23:45:39.491478Z ERROR codex_app_server::bespoke_event_handling: client approval request failed
 exited 1:
2026-12-10T23:45:39.513538Z ERROR codex_core::tools::router: error=exec_command failed: CreateProcess { message: "Rejected(\"approval request failed\")" }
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
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^(FPS|WIDTH|HEIGHT|SEGMENT_SECONDS|SEGMENT_FRAMES|JANCTION_GPU_SECONDS_PER_FRAME|JANCTION_JPY_PER_GPU_SECOND|JPY_PER_USD|TTS_USD_PER_CREDIT)|settle|fallback'"' pipelines/blender_kie/long_pipeline.py pipelines/blender_kie/tests/test_long_pipeline.py
foreach ("'$p in @('"'pipelines/blender_kie/series/business-collapse-short-001/series.json','pipelines/blender_kie/tests/fixtures/series_8min.json')) {
 "'$s=Get-Content -LiteralPath $p -Raw -Encoding UTF8 | ConvertFrom-Json
 [pscustomobject]@{ path=$p; count=$s.segments.Count; chars=($s.segments | ForEach-Object {$_.narration.Length} | Measure-Object -Sum).Sum; seconds=$s.segment_seconds; model=$s.kie.model } | ConvertTo-Json -Compress
}
Get-Content -LiteralPath tasks/CINEMATIC-UPGRADE/codex-review-p1-0-3.md -Tail 16' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 1051ms:
pipelines/blender_kie/tests/test_long_pipeline.py:925:    def test_recovery_settles_provider_charge_not_the_reservation(self):
pipelines/blender_kie/tests/test_long_pipeline.py:941:                            ledger_path, entry_key, fallback_usd):
pipelines/blender_kie/tests/test_long_pipeline.py:944:                                                            fallback_usd))
pipelines/blender_kie/tests/test_long_pipeline.py:951:            settled = json.loads((run / "ledger.json").read_text(encoding="utf8"))
pipelines/blender_kie/tests/test_long_pipeline.py:952:            self.assertAlmostEqual(settled["entries"][0]["usd"], 0.30)
pipelines/blender_kie/long_pipeline.py:37:FPS = 24
pipelines/blender_kie/long_pipeline.py:38:SEGMENT_SECONDS = 15
pipelines/blender_kie/long_pipeline.py:39:SEGMENT_FRAMES = SEGMENT_SECONDS * FPS  # 360
pipelines/blender_kie/long_pipeline.py:53:WIDTH, HEIGHT = 480, 854
pipelines/blender_kie/long_pipeline.py:56:JANCTION_GPU_SECONDS_PER_FRAME = 0.525
pipelines/blender_kie/long_pipeline.py:57:JANCTION_JPY_PER_GPU_SECOND = 0.1
pipelines/blender_kie/long_pipeline.py:58:JPY_PER_USD = 3.83 / 605  # measured: 605 JPY for 32 x 360 frames
pipelines/blender_kie/long_pipeline.py:64:TTS_USD_PER_CREDIT = 0.0002  # ElevenLabs Starter: $6 / 30,000 credits
pipelines/blender_kie/long_pipeline.py:657:def _kie_actual(record, fallback_usd):
pipelines/blender_kie/long_pipeline.py:659:    return float(credits) * USD_PER_CREDIT if credits is not None else fallback_usd
pipelines/blender_kie/long_pipeline.py:968:    The env fallback applies to the placeholder only; a blank or non-string
pipelines/blender_kie/long_pipeline.py:1245:                raise SystemExit(f"previz {ordinal:02d} attempt {attempt} already settled")
pipelines/blender_kie/long_pipeline.py:1513:        # Receipt before settlement: a crash here leaves a resumable binding.
pipelines/blender_kie/long_pipeline.py:1606:                     ledger_path, key, fallback_usd):
pipelines/blender_kie/long_pipeline.py:1618:        commit(ledger, key, _kie_actual(record, fallback_usd),
pipelines/blender_kie/long_pipeline.py:1681:        # Verified artifact: settle any still-open attempt with the charge the
pipelines/blender_kie/long_pipeline.py:1704:    settled_usd = provider_caps.quote(
pipelines/blender_kie/long_pipeline.py:1730:        # Finalising a task already submitted spends nothing; settle with the reservation
pipelines/blender_kie/long_pipeline.py:1733:        fallback = entry.get("usd", settled_usd) if entry else settled_usd
pipelines/blender_kie/long_pipeline.py:1735:                         ledger, ledger_path, key, fallback)
{"path":"pipelines/blender_kie/series/business-collapse-short-001/series.json","count":6,"chars":1244,"seconds":15,"model":"bytedance/seedance-2-mini"}
{"path":"pipelines/blender_kie/tests/fixtures/series_8min.json","count":32,"chars":7160,"seconds":15,"model":"bytedance/seedance-2-mini"}
hook: Stop Completed
hook: Stop Failed
tokens used
92,446
Round 3 found a resume blocker. When a recorded first attempt fails during polling, preflight can already have passed, and the retry can reach KIE reference upload before qualification is checked.

1. **High â€” An automatic retry can reach upload before qualification.** In an in-memory replay, preflight passed with zero pending KIE tasks because attempt 1 had a task ID. A terminal poll result then triggered attempt 2. The upload mock was called once before the spend quote rejected the unqualified pair. Task creation was never reached. Check qualification before reference upload, and check retry feasibility when a poll result turns an existing task into new paid work. A successful existing task should still reach finalization without qualification, as it did in the same replay. [Pending-task classification](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2157) Â· [Retry after polling](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1799) Â· [Upload and quote order](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1708)
2. **Medium â€” A known failed first attempt is budgeted as two remaining attempts.** With only attempt 2 available, mocked preflight rejected **$0.50 and 100 credits** because it required **$0.72 and 144 credits**. The remaining nominal attempt costs **$0.36 and 72 credits**. The new calculation is correct for fresh clips, and JANCTION retains its 10% reserve. Resume needs to count the attempts that remain. [Retry-only branch](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1774) Â· [Dollar and credit preflight](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2172)
3. **Medium â€” Settlement can discard the measured reference cost.** With an accepted **15.1 s** reference and a poll response that omits `creditsConsumed`, the ledger reserved **$0.3612** but committed **$0.3600**. Use the existing attemptâ€™s recorded reservation as the settlement fallback. That also allows resume to settle without probing the reference again or requiring a spend qualification. [Settlement fallback](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1615) Â· [Nominal base quote](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1704)
4. **Medium â€” The exact-pair regression still passes with a model-only gate.** Its negative case requests **16 s**, which the mini duration limit independently rejects. I verified that the current gate correctly rejects an otherwise-valid **14 s** request when only **15 s** is qualified. The committed regression should use that valid alternate duration and assert the qualification error. [Qualification test](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/tests/test_provider_caps.py:35)

The offline plans reproduced **$2.41 / 432 credits** for short Sculta and **$16.65 / 2,304 credits** for long JANCTION. The standalone dry run emitted the compiled model in stdout, and a qualified **15.2 s** reference was rejected with zero calls to `ensure_reference`, upload, or task creation. I ran all eight registry tests and the in-memory checks above. The full **152-test** result is from the supplied local evidence. No providers were contacted and no files were edited.

VERDICT: REVISE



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
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'foreach ($p in @('"'pipelines/blender_kie/series/business-collapse-short-001/series.json','pipelines/blender_kie/series/business-collapse-001/series.json')) {
 "'$s=Get-Content -LiteralPath $p -Raw -Encoding UTF8 | ConvertFrom-Json
 $count=$s.segments.Count
 $chars=($s.segments | ForEach-Object {$_.narration.Length} | Measure-Object -Sum).Sum
 $previzUsd=0
 if ($count -eq 32) { $previzUsd=$count*360*0.525*0.1*(3.83/605) }
 $credits=$count*$s.segment_seconds*2*2.4
 [pscustomobject]@{series=$s.series_id;count=$count;chars=$chars;credits=$credits;usd=[math]::Round($previzUsd+$credits*0.005+$chars*0.0002,2)} | ConvertTo-Json -Compress
}
rg -n '"'def previz_ok|def clip_ok|def upload_to_kie|SPEND_QUALIFICATIONS|def test_overlong_reference|def test_terminal_poll|def test_provisional_model' pipelines/blender_kie -g '*.py'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 1021ms:
{"series":"business-collapse-short-001","count":6,"chars":1244,"credits":432,"usd":2.41}
{"series":"business-collapse-001","count":32,"chars":6492,"credits":2304,"usd":16.65}
pipelines/blender_kie\provider_caps.py:17:SPEND_QUALIFICATIONS = {}
pipelines/blender_kie\provider_caps.py:48:    return (model, float(seconds)) in SPEND_QUALIFICATIONS
pipelines/blender_kie\long_pipeline.py:1372:def previz_ok(path):
pipelines/blender_kie\long_pipeline.py:1578:def clip_ok(path):
pipelines/blender_kie\pipeline.py:154:def upload_to_kie(path, key, remote_name=None):
pipelines/blender_kie\tests\test_short_pipeline.py:426:                mock.patch.dict(lp.provider_caps.SPEND_QUALIFICATIONS,
pipelines/blender_kie\tests\test_provider_caps.py:35:    def test_provisional_model_is_not_spendable_until_qualified(self):
pipelines/blender_kie\tests\test_provider_caps.py:38:        with mock.patch.dict(caps.SPEND_QUALIFICATIONS, {(MINI, 15.0): "probe-1"}):
pipelines/blender_kie\tests\test_long_pipeline.py:293:                    mock.patch.dict(lp.provider_caps.SPEND_QUALIFICATIONS,
pipelines/blender_kie\tests\test_long_pipeline.py:302:    def test_overlong_reference_blocks_upload_and_submit(self):
pipelines/blender_kie\tests\test_long_pipeline.py:321:    def test_terminal_poll_retry_cannot_reach_upload_unqualified(self):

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
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$x=Get-Content pipelines/blender_kie/long_pipeline.py
1372..1386 | ForEach-Object {'"'{0}: {1}' -f "'$_,$x[$_-1]}
590..610 | ForEach-Object {'"'{0}: {1}' -f "'$_,$x[$_-1]}
$y=Get-Content pipelines/blender_kie/pipeline.py
231..247 | ForEach-Object {'"'{0}: {1}' -f "'$_,$y[$_-1]}' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 562ms:
1372: def previz_ok(path):
1373:     path = Path(path)
1374:     if not path.exists():
1375:         return False
1376:     try:
1377:         probe = ffprobe(path)
1378:     except Exception:
1379:         return False
1380:     return (probe["frames"] == SEGMENT_FRAMES
1381:             and (probe["width"], probe["height"]) == (WIDTH, HEIGHT)
1382:             and abs(probe["fps"] - FPS) <= 0.01)
1383: 
1384: 
1385: def voice_ok(path):
1386:     path = Path(path)
590: def release(ledger, key, note="terminal provider failure", charged_usd=0.0,
591:             allow_unknown=False):
592:     states = ("intent", "unknown") if allow_unknown else ("intent",)
593:     for entry in reversed(ledger["entries"]):
594:         if entry["key"] == key and entry["state"] in states:
595:             entry["state"] = "failed"
596:             entry["usd"] = round(charged_usd, 4)
597:             entry["actual_usd"] = round(charged_usd, 4)
598:             entry["cost_status"] = "provider"
599:             entry["note"] = note
600:             return
601:     raise KeyError("no open intent for " + key)
602: 
603: 
604: def mark_unknown(ledger, key):
605:     for entry in ledger["entries"]:
606:         if entry["key"] == key and entry["state"] == "intent":
607:             entry["state"] = "unknown"
608:             return
609:     raise KeyError("no open intent for " + key)
610: 
231:     parser.add_argument("--previz", help="existing playblast MP4; skips cloud Blender")
232:     parser.add_argument("--test", action="store_true", help="render a first/middle/last JANCTION test and stop before KIE")
233:     parser.add_argument("--skip-kie", action="store_true", help="stop after the playblast")
234:     parser.add_argument("--dry-run", action="store_true", help="print commands and payloads only")
235:     parser.add_argument("--max-yen", type=int, default=300, help="refuse Blender jobs above this estimate")
236:     parser.add_argument("--timeout", type=int, default=900, help="KIE poll timeout in seconds")
237:     args = parser.parse_args(argv)
238:     if args.previz and args.test:
239:         raise SystemExit("--test renders a fresh Blender test; do not combine it with --previz")
240:     if not args.dry_run:
241:         print(
242:             "standalone paid submission is disabled: this CLI has no ledger, reservation or "
243:             "unknown-charge reconciliation. Use short_pipeline.py or long_pipeline.py, or "
244:             "--dry-run for offline inspection.",
245:             file=sys.stderr)
246:         return 3
247: 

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
codex
Round 4 found three residual blockers. The standalone CLI still refuses paid execution. In the series pipeline, new KIE submissions, including retries triggered by terminal polling, probe the reference and check spend qualification before upload. Settlement uses the attempt’s recorded reservation when KIE omits the charge. The exact-pair test now uses an otherwise-valid 14 s request against a 15 s qualification and checks the qualification error. [Standalone guard](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/pipeline.py:240) · [Submit and settlement](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1708) · [Exact-pair test](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/tests/test_provider_caps.py:35)

1. **High — Preflight can pass with an exhausted KIE retry.** When both attempts are recorded as failed, `pending_work` correctly counts zero remaining attempts, but preflight treats that as zero work and can pass. Resume runs previz and voice before `stage_clips` aborts on the exhausted shot. A terminal poll on attempt 2 also leaves the entry as `intent`, so a later resume can poll the same failed task again. Preflight should flag known exhaustion before running any stages, and terminal retry handling should persist the outcome. [Pending work](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2167) · [Retry handling](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1753) · [Resume stage order](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2348)
2. **Medium — Preflight still prices an existing reference at its nominal duration.** For a qualified shot with one retry left and an accepted 15.1 s reference, preflight requires **72 credits and $0.36**. Submission quotes **72.24 credits and $0.3612**. With exactly $0.36 of authorization left, preflight can pass and reservation can fail after reference upload. Use the measured duration for existing references and carry the quote’s precision through the balance and budget comparisons. [Pending quote](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2139) · [Preflight comparisons](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2276) · [Submission order](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1708)
3. **Medium — The overlong-reference test passes on the qualification error.** The 15.2 s case leaves the model unqualified and accepts any `CapabilityError`. Qualification is checked before reference duration, so removing the duration guard would still leave this test green. Qualify the 15 s output pair in the test and assert the reference-duration error as well as zero upload and task-creation calls. [Overlong-reference test](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/tests/test_long_pipeline.py:302) · [Validation order](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/provider_caps.py:58)

I independently recalculated the published estimates from the checked-in series and current pricing formula: **$2.41 short Sculta** and **$16.65 long JANCTION**. The **154 passing tests** are supplied local evidence. This session’s sandbox denied Python execution, and the escalation request failed. The review was read-only and provider-free.

VERDICT: REVISE
2026-12-10T23:46:36.852878Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=node_repl tool="turn_ended"
2026-12-10T23:46:36.852934Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=node_repl tool="turn_ended"
2026-12-10T23:46:36.853064Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=cua_repl (environment local) tool="turn_ended"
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
94,284
Round 4 found three residual blockers. The standalone CLI still refuses paid execution. In the series pipeline, new KIE submissions, including retries triggered by terminal polling, probe the reference and check spend qualification before upload. Settlement uses the attempt’s recorded reservation when KIE omits the charge. The exact-pair test now uses an otherwise-valid 14 s request against a 15 s qualification and checks the qualification error. [Standalone guard](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/pipeline.py:240) · [Submit and settlement](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1708) · [Exact-pair test](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/tests/test_provider_caps.py:35)

1. **High — Preflight can pass with an exhausted KIE retry.** When both attempts are recorded as failed, `pending_work` correctly counts zero remaining attempts, but preflight treats that as zero work and can pass. Resume runs previz and voice before `stage_clips` aborts on the exhausted shot. A terminal poll on attempt 2 also leaves the entry as `intent`, so a later resume can poll the same failed task again. Preflight should flag known exhaustion before running any stages, and terminal retry handling should persist the outcome. [Pending work](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2167) · [Retry handling](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1753) · [Resume stage order](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2348)
2. **Medium — Preflight still prices an existing reference at its nominal duration.** For a qualified shot with one retry left and an accepted 15.1 s reference, preflight requires **72 credits and $0.36**. Submission quotes **72.24 credits and $0.3612**. With exactly $0.36 of authorization left, preflight can pass and reservation can fail after reference upload. Use the measured duration for existing references and carry the quote’s precision through the balance and budget comparisons. [Pending quote](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2139) · [Preflight comparisons](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2276) · [Submission order](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1708)
3. **Medium — The overlong-reference test passes on the qualification error.** The 15.2 s case leaves the model unqualified and accepts any `CapabilityError`. Qualification is checked before reference duration, so removing the duration guard would still leave this test green. Qualify the 15 s output pair in the test and assert the reference-duration error as well as zero upload and task-creation calls. [Overlong-reference test](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/tests/test_long_pipeline.py:302) · [Validation order](/C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/provider_caps.py:58)

I independently recalculated the published estimates from the checked-in series and current pricing formula: **$2.41 short Sculta** and **$16.65 long JANCTION**. The **154 passing tests** are supplied local evidence. This session’s sandbox denied Python execution, and the escalation request failed. The review was read-only and provider-free.

VERDICT: REVISE
