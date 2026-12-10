Reading additional input from stdin...
2026-12-10T21:29:54.108552Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.cc-switch\skills\skill-distill\templates\student-skill\SKILL.md: invalid YAML: name: invalid type: map, expected a string at line 1 column 7
2026-12-10T21:29:54.108635Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.agents\skills\skill-distill\templates\student-skill\SKILL.md: invalid YAML: name: invalid type: map, expected a string at line 1 column 7
2026-12-10T21:29:54.108644Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.codex\plugins\cache\claude-plugins-official\windsor-ai\1.0.0\skills\business-data\SKILL.md: missing field `description`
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
session id: 01a261dc-8e37-7ab2-a82e-14a406451949
--------
user
You are the independent reviewer (Codex) in this repository's protocol. This is review round 2 of the planning set, and the documents are hash-bound:

docs/AUDIT-2026-12-10.md sha256 1e6d6505d7d3ad34668ca1d86fbee0f38e5bd3edf60a10bc9d22a05549064ee6
docs/MIGRATION-PLAN-2026-12-10.md sha256 271da91c0959f67dfaf7ce19c821ccf96231d1b2b2c6daff4e2cc4c59f88ac0c
docs/SCORECARD-2026-12-10.md sha256 8a694e3aa39b1c682ea3ea70f50f366ad36f33ab6784ff440a691e66946c1167
docs/RESEARCH-REGISTER-2026-12-10.md sha256 59d8684829236df921f92767d4ecba41549400a6a2b835538bec94628cb70bcb

Verify the hashes first and state them. Then verify each of your round-1 findings is actually resolved in the current text and, where a finding was about source, that the corrected citation matches the source. Do not edit files. Do not run paid providers. Read-only local evidence.

Round-1 findings to close: (1) model capability/quote contract, (2) spend-guarantee overstatement and adapter gate, (3) conditional approval gate and v2 binding, (4) cyclic dependency graph, (5) acceptance criteria depth, (6) n8n/dashboard failure cases, (7) benchmark confounds, (8) scorecard precision, (9) research-register qualification, (10) audit row corrections.

Then look for new problems introduced by rev 2, especially: whether the new phase graph is genuinely acyclic and buildable; whether P1-4 approval v2 is specific enough to implement without weakening resume; whether the benchmark can be executed within the stated no-paid-without-approval rule; and whether any claim in the scorecard is still unsupported.

End with exactly one line 'VERDICT: APPROVED' or 'VERDICT: REVISE'. If REVISE, list numbered findings with severity P0/P1/P2, evidence, and required change. Do not praise.
2026-12-10T21:29:54.841585Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer scope=\"create delete\", resource_metadata=\"https://mcp.windsor.ai/.well-known/oauth-protected-resource\"" })
2026-12-10T21:29:54.841883Z  WARN codex_mcp_startup: MCP server unavailable server_name="windsor-ai" reason="authentication required; sign in to the MCP server"
2026-12-10T21:29:54.952167Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.postman.com/.well-known/oauth-protected-resource/mcp\"" })
2026-12-10T21:29:54.952287Z  WARN codex_mcp_startup: MCP server unavailable server_name="postman-mcp" reason="authentication required; sign in to the MCP server"
2026-12-10T21:29:54.990260Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.airwallex.com/.well-known/oauth-protected-resource/mcp/\"" })
2026-12-10T21:29:54.990260Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-agentos" reason="authentication required; sign in to the MCP server"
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
2026-12-10T21:29:55.096298Z  WARN codex_mcp_startup: MCP server unavailable server_name="huggingface-skills" reason="authentication required; sign in to the MCP server"
2026-12-10T21:29:55.159616Z  WARN codex_mcp_startup: MCP server unavailable server_name="atlassian" reason="authentication required; sign in to the MCP server"
2026-12-10T21:29:55.565240Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.sandbox.airwallex.com/.well-known/oauth-protected-resource/developer/\"" })
2026-12-10T21:29:55.565383Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-dev" reason="authentication required; sign in to the MCP server"
2026-12-10T21:29:56.003154Z  WARN codex_mcp_startup: MCP server unavailable server_name="composio" reason="startup still pending; omitted from this turn"
2026-12-10T21:29:56.003372Z  WARN codex_mcp_startup: MCP server unavailable server_name="vercel" reason="startup still pending; omitted from this turn"
2026-12-10T21:29:56.003388Z  WARN codex_mcp_startup: MCP server unavailable server_name="exa" reason="startup still pending; omitted from this turn"
2026-12-10T21:29:56.634418Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.exa.ai/.well-known/oauth-protected-resource/mcp\", scope=\"mcp:tools\"" })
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
I’ll verify the four hashes first, then check each round‑1 finding against the bound documents and the available local evidence.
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
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-FileHash -Algorithm SHA256 -LiteralPath docs/AUDIT-2026-12-10.md,docs/MIGRATION-PLAN-2026-12-10.md,docs/SCORECARD-2026-12-10.md,docs/RESEARCH-REGISTER-2026-12-10.md | Format-Table -Property Hash,Path -AutoSize' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 802ms:

Hash                                                             Path                                                  
----                                                             ----                                                  
1E6D6505D7D3AD34668CA1D86FBEE0F38E5BD3EDF60A10BC9D22A05549064EE6 C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n...
271DA91C0959F67DFAF7CE19C821CCF96231D1B2B2C6DAFF4E2CC4C59F88AC0C C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n...
8A694E3AA39B1C682EA3EA70F50F366AD36F33AB6784FF440A691E66946C1167 C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n...
59D8684829236DF921F92767D4ECBA41549400A6A2B835538BEC94628CB70BCB C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n...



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
All four SHA‑256 hashes match. I’ll use the repository’s ticket-collaboration skill to locate the round‑1 record and trace the revised claims to their sources.
warning: Codex could not update marketplace `astryx`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-8Lbu2v\checkout'...
fatal: early EOF
warning: Codex could not update marketplace `hyperframes`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-xvvmpE\checkout'...
fatal: early EOF
warning: Codex could not update marketplace `impeccable`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-3b2yX4\checkout'...
fatal: early EOF
warning: Codex could not update marketplace `ruflo`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-ReUf4s\checkout'...
fatal: early EOF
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
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-Content .claude/skills/ticket-collaboration/SKILL.md' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^'"' docs/MIGRATION-PLAN-2026-12-10.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'git status --short; rg --files docs tasks' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n -i 'FFPmeg-n8n|Kodak' C:/Users/Y.CHEHBOUB/.codex/memories/MEMORY.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 542ms:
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
 succeeded in 1199ms:
1:# Migration Plan — Cinematic Production Engine (2026-12-10, rev 2)
2:
3:Status: **rev 2 after Codex round 1 (REVISE)**. Companion to `docs/AUDIT-2026-12-10.md`
4:(rev 2). Nothing starts until this plan is reviewed and the user authorizes the phase; no phase
5:spends money or touches a live n8n workflow.
6:
7:Baseline it must preserve (verified in the audit, series entry points only):
8:
9:- 129 offline Python tests green; 8-minute dry run $16.65; short dry run $2.41.
10:- Ledger with intent/committed/failed/unknown, reservation before spend, preflight before a run.
11:- Hash-bound artifacts, snapshot resume, content review gate, credential redaction.
12:- CLI is the single source of truth; dashboard renders, never re-implements.
13:
14:## 0. Design principles
15:
16:1. **Vertical slices, acyclic.** The dependency graph below must stay acyclic; a task never
17:   depends on a later phase. Each slice is shippable and reversible.
18:2. **Contracts before consumers.** Provider capability and approval contracts land before the
19:   reference engine or repair loop can submit anything.
20:3. **New capability behind an interface, old path default.** Every backend keeps its current
21:   implementation as default until a measured comparison wins.
22:4. **Schema first, renderers second.** Geometry, camera and references are data.
23:5. **Append-only promotion.** A paid artifact is never overwritten; a replacement is a new
24:   attempt that must be approved and invalidates only its dependents.
25:6. **Financial and integrity machinery is invariant.** Any new paid path (image, video, TTS,
26:   evaluator, repair) must express itself in the same preflight → reserve → provider id →
27:   commit/release/unknown model.
28:7. **Blocked is a result.** Unmeasured or unauthorized comparisons are reported blocked.
29:
30:## 1. Capability and quote contract (P1-0)
31:
32:One registry, one quote function, used by plan, preflight and reservation:
33:
34:| Provider / model | Max duration | Max reference inputs | Billing rule | Evidence |
35:|---|---|---|---|---|
36:| KIE `bytedance/seedance-2-mini` | **4–15 s (provisional)** | ≤3 reference videos, ≤15 s total (provisional) | billed input + output seconds; current repo assumes 30 billed s per 15 s task | provider docs extract; **validate with one live call before paid use** |
37:| KIE `bytedance/seedance-2-5` | 4–30 s (provisional) | per provider docs | as above | provider docs extract |
38:| KIE (task creation) | task per shot; retry per shot | — | 2.4 credits/s at 480p; $0.005/credit | repo constant, re-verify page |
39:
40:Rules:
41:
42:- Validation happens **before upload or any paid call**, per resolved model.
43:- `quote(shot, model, refs)` returns one number used by `estimate`, `preflight_report`,
44:  `pending_work` and `reserve`; retry allowance and billable reference input are explicit
45:  arguments, not hidden constants.
46:- A model without a known capability entry is rejected, not defaulted.
47:- Tests: 4 s, 15 s, 16 s on `seedance-2-mini`; 4 s, 16 s, 30 s, 31 s on `seedance-2-5`; both v1
48:  fixtures keep their current prices ($2.41 short, $16.65 long) in the default path.
49:
50:## 2. Phases, epics and tasks
51:
52:### Phase 0 — Baseline hygiene
53:
54:| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
55:|---|---|---|---|---|---|---|---|
56:| P0-1 | Fix subprocess decoding (all `text=True` sites without `encoding`) | none | no reader-thread `UnicodeDecodeError`; deterministic failures | suite | revert per file | Claude | Codex |
57:| P0-2 | Correct README status and test count | P0-1 | README matches 129 tests and current provider status | doc diff | revert | Claude | Codex |
58:| P0-3 | Rename/document `plan_hash` as plan-document hash | none | approval JSON field stable; name or doc truthful | ledger/resume | keep old name | Claude | Codex |
59:| P0-4 | Benchmark fixture layout and manifest schema | none | offline validation of manifest; no paid run | schema test | delete dir | Claude | Codex |
60:
61:### Phase 1 — IR, approval contract, and capability registry
62:
63:| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
64:|---|---|---|---|---|---|---|---|
65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
66:| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
67:| P1-2 | v1→v2 adapter, lossless for existing fields | P1-1 | every existing field round-trips; v1 snapshot hashes unchanged | adapter golden tests | remove adapter | Claude | Codex |
68:| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
69:| P1-4 | Approval/resume contract v2: bind required review digests (no current-file fallback), compiled IR, reference versions, resolved provider/model/config, quote and budget; legacy runs readable with original operation IDs | P1-1 | tampering any bound input blocks resume/render; legacy run resumes unchanged | tamper tests, interrupted-write tests | additive fields; v1 loader | Claude | Codex |
70:
71:Note: P1-4 closes audit F-25; the v1 conditional gate stays for legacy runs but is recorded as a
72:compatibility exception, never used for new approvals.
73:
74:### Phase 2 — Previz engine
75:
76:| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
77:|---|---|---|---|---|---|---|---|
78:| P2-1 | Parametric scene library: subject rig, props, environment builders, palette | P1-1 | two different shots produce structurally different scenes | generated-source token tests | old builder fallback | Claude | Codex |
79:| P2-2 | Camera rig: orbit, pan, push, pull, dolly, tracking, crane, static | P1-1 | golden keyframe table per move; invalid paths rejected | keyframe golden tests | 4-preset path selectable | Claude | Codex |
80:| P2-3 | Subject action primitives with frame ranges | P2-1 | `place` produces non-camera keyframes | generated-source assertions | static subject | Claude | Codex |
81:| P2-4 | Renderer interface; Sculta marked still-proxy and refuses motion shots | P2-1..3 | backend recorded in approval; wrong backend refuses | backend contract tests | current stage functions | Claude | Codex |
82:| P2-5 | Offline fixture: six-shot previz with a stated execution route (local sculta/forma for geometry existence; Blender optional) | P2-1..4 | generated script for all six shots; **script checks and visual renders recorded separately** | fixture test; visual evidence file | delete fixture | Claude | Codex |
83:| P2-6 | Three.js + HyperFrames spike (pinned deps, no paid calls) | P2-1..3 | one IR shot renders to MP4; build time and token cost recorded | spike test | delete spike | Claude | Codex |
84:
85:### Phase 3 — Provider layer
86:
87:| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
88:|---|---|---|---|---|---|---|---|
89:| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
90:| P3-2 | Provider-aware prompt compiler (KIE limits, `@imageN` tags, negatives) | P1-1, P3-1 | per-provider golden outputs | compiler tests | old compiler default | Claude | Codex |
91:| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
92:| P3-4 | Mock alternative adapter for tests (no vendor) | P3-1 | duplicate delivery, restart, terminal failure, unknown charge exercised against the mock | adapter contract tests | delete adapter | Claude | Codex |
93:
94:Live alternative-provider qualification belongs to P7, not here.
95:
96:### Phase 4 — Reference engine
97:
98:| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
99:|---|---|---|---|---|---|---|---|
100:| P4-1 | Asset store: stable id, content hash, provenance, licence, provider, expiry | P1-1 | reuse across runs; hash mismatch refuses; licence required | store + tamper tests | delete manifest | Claude | Codex |
101:| P4-2 | Character sheet / location plate / prop generation adapter, approval-gated, ledgered | P3-1, P3-2, P4-1 | unchanged asset is a no-op; new asset cost appears in ledger | fake-transport tests | disable adapter | Claude | Codex |
102:| P4-3 | Bind references into compiled prompts and payloads | P3-2, P4-2 | identity preserved through payload **and** resulting media evidence | golden payload + identity fixture | remove binding | Claude | Codex |
103:
104:### Phase 5 — Quality assurance and selective repair
105:
106:| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
107:|---|---|---|---|---|---|---|---|
108:| P5-1 | Deterministic shot metrics (motion energy, cut continuity, black inside bounds) | P1-3 | reproducible on fixtures | metric tests | remove | Claude | Codex |
109:| P5-2 | Model-assisted rubric with provenance, confidence and human-labeled calibration set | P5-1 | evaluator measured against human labels; low confidence flagged; never auto-approves | calibration report; fixture responses | disable evaluator | Claude | Codex |
110:| P5-3 | Per-shot human approval, bound to exact candidate and its inputs | P5-2, P1-4 | shot without approval blocks completion | state-machine + tamper tests | delete field | Claude | Codex |
111:| P5-4 | Selective regeneration: append-only attempts, per-shot budget, dependent invalidation, interrupted-promotion handling | P5-3 | approved neighbours byte-identical; promotion invalidates final approval; receipts append-only | regen, interruption, hash-preservation | resume from snapshot | Claude | Codex |
112:| P5-5 | Variable-duration assembly, transitions, resume and checks together | P1-3, P5-4 | mixed-duration sequence frame-exact through assemble → check → resume | assembly golden + resume tests | fixed-duration path | Claude | Codex |
113:
114:### Phase 6 — Dashboard and n8n
115:
116:| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
117:|---|---|---|---|---|---|---|---|
118:| P6-1 | Dashboard: timeline, previz preview, assets, quality review, selective regen, final playback; media-access contract for approved run artifacts | P5 | every action has a CLI verb first; stale approval and cancellation-then-resume behave correctly | interaction, a11y, parity, cancel/resume tests | hide routes | Claude | Codex |
119:| P6-2 | n8n worker boundary: authenticated approval, durable request→run mapping, idempotency key, replay, status/reconcile flow; duplicate workflow file only | P0-4, P1-4 | duplicate delivery cannot double-submit; worker restart recovers; approval binds reviewed plan + budget + run id | fake-provider tests | disable new workflow | Claude | Codex |
120:
121:Note: the audit shows no cinematic invocation in the checked-in workflows (F-14). It does not
122:show n8n is incapable — existing workflows use command nodes — so this is an integration task,
123:not a platform limitation.
124:
125:### Phase 7 — Benchmark and qualification
126:
127:| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
128:|---|---|---|---|---|---|---|---|
129:| P7-1 | Previz-only paired benchmark: A vs B vs C with identical inputs and renderer held constant where the arm isolates it | P2-5, P2-6 | report separates scene-construction effect from renderer effect | harness self-tests | stop | Claude | Codex |
130:| P7-2 | End-to-end benchmark D (references) and E (alternative provider) with budget approval per arm | P4-3, P5-5, P7-1, P3-4 | receipts, retries and failed attempts included; costs per accepted finished second | harness + receipt checks | stop after any arm | Claude | Codex |
131:| P7-3 | Live qualification of the alternative adapter (promote mock to live only after P7-2) | P3-4, P7-2 | live adapter passes contract tests; subscription decision recorded | live contract run, budget-gated | disable adapter | Claude | Codex |
132:| P7-4 | Scorecard refresh with evidence | P7-1..3 | every score cites an artifact or is marked blocked | n/a | revert doc | Claude | Codex |
133:
134:## 3. Dependency graph (acyclic)
135:
136:```
137:P0 ─► P1 ─► P2 ─► P3 ─► P4 ─► P5 ─► P6 ─► P7
138:        │     └────► P3 (compiler needs IR; P2 not required for P3)
139:        │                 │
140:        └────────────► P4 (refs need provider contracts, not previz)
141:                          │
142:P2 ──────────────────────►P7-1
143:P4,P5 ───────────────────►P7-2 ─► P7-3 ─► P7-4
144:```
145:
146:No task depends on a later phase. P3 may start once P1 lands; P4 requires P3; P5 requires P4;
147:P7 requires P2, P4, P5.
148:
149:## 4. Mission acceptance cases (each must be executable)
150:
151:| Mission requirement | Acceptance case | Phase |
152:|---|---|---|
153:| Cinematic IR | one mixed-duration sequence (e.g. 6/9/12 s) with timed camera, action, transition and audio cues validates, plans, assembles, checks and resumes | P5-5 |
154:| Scene fidelity | the six-shot fixture's generated scenes differ in geometry and blocking per shot; visual evidence archived separately from script assertions | P2-5 |
155:| Character consistency | one character version reused in ≥2 shots, proven in the provider payload and in the resulting media evidence | P4-3 |
156:| Provider independence | video swap demonstrated by the mock adapter at P3; image and TTS remain vendor-bound unless a later phase adds adapters — stated in release criteria, not implied | P3, P7 |
157:| Semantic QA | evaluator calibrated against a human-labeled set; provenance and confidence recorded; review catches failures across adjacent shots | P5-2 |
158:| Financial safety | every new paid path passes the same preflight/reserve/unknown tests, including process death before and after the provider ID is saved | P3-1, P4-2 |
159:| Automation | n8n duplicate-delivery test proves no double spend; approval binds plan+budget+run | P6-2 |
160:| Benchmark | paired previz-only and end-to-end arms; single-run uncertainty or repetitions reported | P7 |
161:
162:## 5. Benchmark protocol
163:
164:Design: paired comparisons, one variable per pair. Previz-only and end-to-end are separate
165:protocols; an arm that changes renderer **and** execution is reported as a combined change, not
166:attributed to one.
167:
168:Controls held constant across arms: script and narration, reference assets (or explicit
169:"none"), output resolution/fps/duration, retry policy, model version, and audio. Offline
170:dependency provisioning (npm/npx cache, package pins) is stated per arm.
171:
172:Measurements: previz wall time, resource use, agent tokens, provider cost from receipts,
173:generation latency, failed submissions, regeneration cost, human minutes, blind rubric score.
174:Cost metric: **USD per accepted finished second, including failed attempts**.
175:
176:Uncertainty: at least two repetitions per affordable arm; if only one run is affordable, report
177:"single run, no repetition" and do not claim a stable difference. Reviewer disagreement: two
178:independent reviewers, disagreements above one rubric point are adjudicated by a third or
179:reported as unresolved.
180:
181:Arms: A (Sculta still control), B (Blender/JANCTION + IR geometry), C (Three.js + HyperFrames),
182:D (best previz + reference assets), E (best arm + alternative video provider). Each arm runs
183:only with a stated budget and the user's explicit approval for that arm.
184:
185:## 6. Release gates (independent of the weighted score)
186:
187:Spend safety, content approval, artifact integrity and recovery are gates, not points. A phase
188:cannot ship if any gate test fails, whatever its scorecard number.
189:
190:## 7. Architecture decision records
191:
192:ADR-001 IR v2 · ADR-002 previz renderer interface · ADR-003 Three.js/HyperFrames verdict ·
193:ADR-004 reference asset contract · ADR-005 video provider interface and quoting ·
194:ADR-006 quality scoring and human checkpoint · ADR-007 regeneration and invalidation ·
195:ADR-008 approval/resume contract v2 · ADR-009 n8n worker boundary.
196:
197:## 8. Explicit non-goals
198:
199:- No service split of `long_pipeline.py` for its own sake.
200:- No new paid subscription before P7 shows a benefit.
201:- No live n8n workflow edit; duplicates only.
202:- No local-render default without measurement.
203:- No AI score used as quality proof without human confirmation.
204:- No variable-duration paid execution before P5-5 and P1-0 tests pass.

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
 succeeded in 1133ms:
122:# Task Group: FFPmeg-n8n Blender-KIE 8-minute video pipeline review
123:scope: Independent implementation and Kodak episode review, offline test evidence, and comprehensive review documentation.
124:applies_to: cwd=C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n; reuse_rule=Findings describe reviewed HEAD 6aa999ca5c1f67b8d6bbbc94705743175f96ff10 in November 2026; recheck current source and review history before assuming they remain open.
126:## Task 1: Independently review the long-form pipeline and Kodak episode
130:- rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md (cwd=\\?\C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n, rollout_path=C:\Users\Y.CHEHBOUB\.codex\sessions\2026\11\28\rollout-2026-11-28T03-30-41-01a21ffd-8f7a-7753-aef9-f71280916590.jsonl, updated_at=2026-11-29T00:23:30+00:00, thread_id=01a21ffd-8f7a-7753-aef9-f71280916590)
134:- Blender-KIE, pipelines/blender_kie/long_pipeline.py, Kodak, series.json, REVISE, Windows locking, previz provenance, KIE retry, JANCTION, unittest
140:- rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md (cwd=\\?\C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n, rollout_path=C:\Users\Y.CHEHBOUB\.codex\sessions\2026\11\28\rollout-2026-11-28T03-30-41-01a21ffd-8f7a-7753-aef9-f71280916590.jsonl, updated_at=2026-11-29T00:23:30+00:00, thread_id=01a21ffd-8f7a-7753-aef9-f71280916590)
153:- From `pipelines/blender_kie`, `python -I -m unittest discover -s tests -v` passed 58 offline tests with no failures or skips; 32 Kodak narrations matched the script, but voice ID remained `REPLACE_ME`. No paid provider calls, rendering, TTS or real-media validation occurred. [Task 1]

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
 succeeded in 10586ms:
git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
spelling of the name, or if a path was included, verify that the path is correct and try again.
At line:2 char:1
+ git status --short; rg --files docs tasks
+ ~~~
    + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
 
docs\YOUTUBE-NICHE-RANKING-2026-11-28.md
tasks\todo.md
docs\YOUTUBE-CLAUDE-VIDEO-WORKFLOWS-2026-11-28.md
docs\YOUTUBE-3D-ANIMATION-PLAYLIST-2026-11-28.md
docs\WORKFLOW-DECISIONS-2026-11-28.md
docs\VIDEO_INTELLIGENCE_PACKAGE.md
docs\SHORT-PIPELINE-DASHBOARD-BRIEF.md
docs\SHORT-FORMAT-PROPOSAL.md
docs\SCORECARD-2026-12-10.md
tasks\plan.md
docs\SCALE-10X60S-2026-11-28.md
tasks\jev-node-decisions-2026-11-28.csv
docs\RESEARCH-REGISTER-2026-12-10.md
tasks\jev-model-scores-2026-11-28.csv
docs\RESEARCH-INDEX.md
tasks\imagevideo2026-zero-cost-review.md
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
docs\claude-code\SYNC-LOG.md
docs\claude-code\README.md
tasks\DASHBOARD-SHORT\claude-codex.md
docs\AUDIT-2026-11-27.md
docs\agent-tooling-architecture.html
docs\AGENT-CONFIG-MIGRATION-REVIEW.md
docs\AGENT-CONFIG-MIGRATION-2026-11-30.md
docs\AGENT-CONFIG-AUDIT-2026-11-30.md
docs\claude-code\INDEX.md
docs\claude-code\MANIFEST.json
docs\AUDIT-2026-12-10.md
docs\AUDIT-REPORT.md
docs\claude-code\pages\advisor.md
docs\claude-code\pages\admin-setup.md
docs\claude-code\pages\accessibility.md
docs\claude-code\pages\agent-teams.md
tasks\CINEMATIC-UPGRADE\codex-review-2.md
tasks\CINEMATIC-UPGRADE\codex-review-1.md
tasks\CINEMATIC-UPGRADE\claude-codex.md
docs\claude-code\pages\claude-apps-gateway-deploy.md
docs\claude-code\pages\claude-apps-gateway-config.md
docs\claude-code\pages\chrome.md
docs\claude-code\pages\checkpointing.md
docs\claude-code\pages\channels.md
docs\claude-code\pages\channels-reference.md
docs\claude-code\pages\changelog.md
docs\claude-code\pages\champion-kit.md
docs\claude-code\pages\best-practices.md
docs\claude-code\pages\auto-mode-config.md
docs\claude-code\pages\auto-mode-classifier-billing.md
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
docs\claude-code\pages\amazon-bedrock.md
docs\claude-code\pages\agents.md
docs\claude-code\pages\agent-view.md
docs\claude-code\pages\claude-tag.md
docs\claude-code\pages\claude-ship.md
docs\claude-code\pages\claude-security.md
docs\claude-code\pages\claude-projects.md
docs\claude-code\pages\claude-platform-on-aws.md
docs\claude-code\pages\claude-models-on-google-cloud-anthropic-managed.md
docs\claude-code\pages\claude-directory.md
docs\claude-code\pages\claude-code-on-the-web.md
docs\claude-code\pages\claude-apps-gateway.md
docs\claude-code\pages\claude-apps-gateway-spend-limits.md
docs\claude-code\pages\claude-apps-gateway-on-gcp.md
docs\claude-code\pages\claude-apps-gateway-on-aws.md
docs\claude-code\pages\code-review-pull-requests.md
docs\claude-code\pages\code-review-local.md
docs\claude-code\pages\code-review-customize.md
docs\claude-code\pages\code-review-costs.md
docs\claude-code\pages\code-mode.md
docs\claude-code\pages\cloud-environments.md
docs\claude-code\pages\cli-reference.md
docs\claude-code\pages\commands.md
docs\claude-code\pages\code-review.md
docs\claude-code\pages\code-review-troubleshooting.md
docs\claude-code\pages\code-review-setup.md
docs\claude-code\pages\communications-kit.md
docs\claude-code\pages\common-workflows.md
docs\claude-code\pages\computer-use.md
docs\claude-code\pages\context-window.md
docs\claude-code\pages\agent-sdk\cost-tracking.md
docs\claude-code\pages\features-overview.md
docs\claude-code\pages\agent-sdk\examples.md
docs\claude-code\pages\legal-and-compliance.md
docs\claude-code\pages\large-codebases.md
docs\claude-code\pages\agent-sdk\configuration.md
docs\claude-code\pages\keybindings.md
docs\claude-code\pages\agent-sdk\claude-code-features.md
docs\claude-code\pages\jetbrains.md
docs\claude-code\pages\agent-sdk\agent-loop.md
docs\claude-code\pages\interactive-mode.md
docs\claude-code\pages\how-claude-code-works.md
docs\claude-code\pages\feature-availability.md
docs\claude-code\pages\hooks.md
docs\claude-code\pages\agent-sdk\custom-tools.md
docs\claude-code\pages\fast-mode.md
docs\claude-code\pages\hooks-guide.md
docs\claude-code\pages\agent-sdk\file-checkpointing.md
docs\claude-code\pages\hipaa-setup.md
docs\claude-code\pages\errors.md
docs\claude-code\pages\agent-sdk\hooks.md
docs\claude-code\pages\glossary.md
docs\claude-code\pages\gitlab-ci-cd.md
docs\claude-code\pages\goal.md
docs\claude-code\pages\google-vertex-ai.md
docs\claude-code\pages\cross-session-messaging.md
docs\claude-code\pages\costs.md
docs\claude-code\pages\corporate-launcher.md
docs\claude-code\pages\debug-your-config.md
docs\claude-code\pages\data-usage.md
docs\claude-code\pages\deep-links.md
docs\claude-code\pages\desktop-scheduled-tasks.md
docs\claude-code\pages\desktop-quickstart.md
docs\claude-code\pages\desktop-linux.md
docs\claude-code\pages\desktop.md
docs\claude-code\pages\desktop-wsl.md
docs\claude-code\pages\devcontainer.md
docs\claude-code\pages\managed-mcp.md
docs\claude-code\pages\llm-gateway.md
docs\claude-code\pages\llm-gateway-rollout.md
docs\claude-code\pages\llm-gateway-protocol.md
docs\claude-code\pages\llm-gateway-connect.md
docs\claude-code\pages\mcp-quickstart.md
docs\claude-code\pages\managed-settings.md
docs\claude-code\pages\mcp.md
docs\claude-code\pages\memory.md
docs\claude-code\pages\output-styles.md
docs\claude-code\pages\network-config.md
docs\claude-code\pages\monitoring-usage.md
docs\claude-code\pages\model-config.md
docs\claude-code\pages\mobile.md
docs\claude-code\pages\headless.md
docs\claude-code\pages\permissions.md
docs\claude-code\pages\platforms.md
docs\claude-code\pages\gateways.md
docs\claude-code\pages\overview.md
docs\claude-code\pages\fullscreen.md
docs\claude-code\pages\github-actions-cloud-providers.md
docs\claude-code\pages\github-actions.md
docs\claude-code\pages\microsoft-foundry.md
docs\claude-code\pages\plugin-evals.md
docs\claude-code\pages\github-enterprise-server.md
docs\claude-code\pages\env-vars.md
docs\claude-code\pages\agent-sdk\hosting.md
docs\claude-code\pages\permission-modes.md
docs\claude-code\pages\pr-steward-pull-requests.md
docs\claude-code\pages\desktop-ios-simulator.md
docs\claude-code\pages\pr-steward-security.md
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
docs\claude-code\pages\settings-example.md
docs\claude-code\pages\sessions.md
docs\claude-code\pages\server-managed-settings.md
docs\claude-code\pages\self-hosted-environments.md
docs\claude-code\pages\self-hosted-environments-testing.md
docs\claude-code\pages\self-hosted-environments-reference.md
docs\claude-code\pages\self-hosted-environments-quickstart.md
docs\claude-code\pages\self-hosted-environments-identity.md
docs\claude-code\pages\share-sessions.md
docs\claude-code\pages\setup.md
docs\claude-code\pages\settings.md
docs\claude-code\pages\settings-reference.md
docs\claude-code\pages\ship-command.md
docs\claude-code\pages\ship-command-troubleshooting.md
docs\claude-code\pages\skills.md
docs\claude-code\pages\slack.md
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
docs\claude-code\pages\plugins\troubleshooting.md
docs\claude-code\pages\plugins\security.md
docs\claude-code\pages\plugins\relevance.md
docs\claude-code\pages\plugins\publish.md
docs\claude-code\pages\plugins\overview.md
docs\claude-code\pages\plugins\org.md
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
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^'"' docs/RESEARCH-REGISTER-2026-12-10.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg --files --hidden -g '"'!**/.git/**'"' | rg -i 'research|seedance|evidence|review|benchmark|scorecard'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^'"' docs/SCORECARD-2026-12-10.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^'"' docs/AUDIT-2026-12-10.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'round|"'^#|P[012]|sha256'"' tasks/CINEMATIC-UPGRADE/claude-codex.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 1003ms:
1:# Primary-Source Research Register — 2026-12-10 (rev 2)
2:
3:Rev 2 after Codex round 1. Changes: every verdict now states what kind of evidence it is
4:(vendor claim, reproducible document, or empirical observation), what was captured, and what
5:remains unresolved. Firmness of language now matches evidence quality.
6:
7:Method and limits: verification ran on 2026-12-10 through search-engine extracts of the primary
8:pages, because direct page fetches were blocked in the verification environment. **No raw page
9:was preserved, and no paid API call was made.** A verdict below is a lead to re-check, not a
10:reproducible measurement, unless it is marked "reproducible document" and can be re-read.
11:
12:## A. External claims
13:
14:| # | Claim | Evidence type | Verdict | Source (captured 2026-12-10) | Qualification / open question |
15:|---|---|---|---|---|---|
16:| R-01 | HyperFrames (`heygen-com/hyperframes`, Apache-2.0) renders HTML/Three.js to MP4 with headless Chrome + FFmpeg | Reproducible document (repo metadata) | **Confirmed** | github.com/heygen-com/hyperframes README v0.6.66; hyperframes.heygen.com/guides/skills | `engines.node` is `>=22`, not `>=22.19`; the stricter figure appears only in third-party notes |
17:| R-02 | HappyWan exists on Higgsfield as an Alibaba model (formerly "Black Falcon"), 2–45 s, 480p/720p/1080p, native audio, References mode with ≤50 images / ≤10 videos / ≤10 audio | **Vendor-reported capability** | **Reported, not independently tested** | higgsfield.ai/blog/happy-wan-on-higgsfield, 2026-12-07 | Capabilities are the vendor's; no API call verified limits, audio, or reference counts |
18:| R-03 | Credit tariffs: 720p 3.5 cr/s (5 s = 17.5); 1080p 6.75 cr/s (45 s = 303.75); ~$59 / 1,200 credits | **Vendor tariff** | **Reported** | same as R-02 | Tariff is linear *as published*; no invoice or receipt confirms it |
19:| R-04 | HappyWan leads Seedance 2.5 on the Higgsfield Video Arena; Seedance 2.5 leads acting, V2V, 4K | **Vendor-hosted benchmark snapshot + secondary analysis** | **Direction only; numbers volatile** | higgsfield.ai arena (2026-12); kie.ai/blog/happywan-vs-seedance-2-5 (2026-12-07) | The exact 1152 ±16 figure is not reproducible; current snapshots differ (~1193–1196 vs ~1133–1143). Acting/V2V/4K are third-party claims, not the arena's own metric. Not decision-grade |
20:| R-05 | Claude Opus 5.5: $4/MTok in, $20/MTok out, $0.20/MTok cache read | Reproducible document (pricing page) | **Confirmed** | platform.claude.com/docs/en/about-claude/pricing | 5-min cache write $5/MTok, 1-hour $8/MTok, batch 50% off |
21:| R-06 | KIE models `bytedance/seedance-2-mini` and `seedance-2-5` accept `reference_video_urls` / `reference_image_urls` with `@image1`/`@video1`; mini duration 4–15 s, 2.5 duration 4–30 s | Reproducible document (provider docs) + **unverified production behaviour** | **Documented; production limit unresolved** | docs.kie.ai/cn/market/bytedance/seedance-2-mini.md; docs.kie.ai/market/bytedance/seedance-2-fast.md | 4–15 s and ≤3 reference videos (≤15 s total) are what the docs say; the repo validates 4–30 for all models (`pipeline.py:63-64`). **Confirm with one live, low-cost call before relying on it**; that call needs budget approval |
22:| R-07 | Three.js deprecations named in the package are real (`THREE.Geometry`, `outputEncoding`, `Clock`) | Reproducible document (migration guide) | **Confirmed** | github.com/mrdoob/three.js/wiki/Migration-Guide | Geometry/Face3 removed r125–126; outputEncoding → outputColorSpace r152; Clock deprecated r183 in favour of Timer |
23:| R-08 | Creator's 25 s 1080p film cost 100 credits, versus 6.75 cr/s ⇒ ~168.75 | **Conditional arithmetic on a vendor tariff** | **Discrepancy conditional, not proven** | VIP C-11; R-03 | The 168.75 figure assumes a linear 1080p tariff. If the promo/resolution differed, the comparison is void. Treat as unexplained, not as evidence of a discount scheme |
24:
25:Implications:
26:
27:1. **R-06 is the only one that changes code safety now.** It becomes a validated capability
28:   entry in the Phase 1 registry; until a live check, its limits are marked provisional and the
29:   plan refuses unsupported values rather than guessing.
30:2. **R-04 cannot select a provider.** Selection uses measured benchmark arms (P7).
31:3. **R-08 must not be quoted as fact.** It shows the creator's published cost is not reproducible
32:   from the published tariff; nothing more.
33:
34:## B. Repository provider contracts (read from code, reproducible)
35:
36:| Contract | Code | Verified behaviour |
37:|---|---|---|
38:| KIE upload | `pipeline.upload_to_kie` | multipart POST to `kieai.redpandaai.co`; expects `success` and `code == 200` |
39:| KIE create/poll | `pipeline.create_task`, `pipeline.poll_task` | `code == 200`; states `success`/`fail`; URL from `resultUrls` or `resultJson` |
40:| KIE SSRF guard | `build_scene.REFERENCE_HOSTS` | https, port 443, no credentials, three KIE CDN hosts only |
41:| KIE duration check | `pipeline.kie_payload` | 4–30 s for **every** model — the model-blind gap in F-23 |
42:| ElevenLabs subscription | `long_pipeline.elevenlabs_account` | `/v1/user/subscription` returns tier and remaining quota |
43:| ElevenLabs TTS | `long_pipeline.elevenlabs_tts` | `/v1/text-to-speech/{voice_id}`; **this endpoint returned the documented HTTP 402** ("Free users cannot use library voices via the API"), not the subscription endpoint. Evidence: `dashboard/evidence/provider-402.json` |
44:| JANCTION | `pipeline.render_command`, `long_pipeline.janction_*` | CLI subprocess, `--max-yen`, estimate/status/balance |
45:| Sculta | `sculta_previz` | `npx -p sculta-3d@0.4.6`; still image only |
46:
47:## C. Unresolved questions (must be measured, not read)
48:
49:1. Does Three.js + HyperFrames produce scene-specific previz at acceptable time/token cost on
50:   this workflow? (Phase 2 spike, arm C.)
51:2. Does richer previz improve the final clip enough to justify cost? (arm B vs A.)
52:3. Does the reference workflow measurably improve character consistency? (arm D.)
53:4. Is HappyWan's 45 s single pass cheaper per accepted finished second than N × 15 s
54:   Seedance-mini after retries? Requires arm E and current receipts.
55:5. What are KIE's enforced limits in production (R-06)? Resolve before any paid use.
56:
57:## D. Rules for future entries
58:
59:- Every decision-relevant claim records: exact source, capture date, evidence type, model id,
60:  mode, plan tier, and whether it was observed or vendor-reported.
61:- Provider specifications and empirical results are separate columns, never merged.
62:- A number nobody reproduced is labelled "reported", never "verified".
63:- Blocked claims stay blocked; they are not filled with estimates.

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
 succeeded in 1805ms:
1:# CINEMATIC-UPGRADE — shared Claude/Codex record
8:## 2026-12-10 — Claude Code (requirements, implementation, verification)
56:## 2026-12-10 — Codex (independent planning review, round 1)
62:- Verdict: **REVISE** (10 findings: 3 × P0, 6 × P1, 1 × P2).
63:- P0-1: Phase 1 can admit requests the selected model cannot render; P1-3's 4–30 clamp and
66:- P0-2: audit overstates spend guarantees; standalone path has no ledger; commit can exceed the
69:- P0-3: the content gate is conditional (missing REVIEW.md / missing digests), `plan_sha256`
71:- P1: cyclic dependency graph (P3 needs P4, benchmark needs P4-4); acceptance stops at schema
74:- P2: several audit rows overreach citations or describe stale state.
77:## 2026-12-10 — Claude Code (response to round 1)
86:- Added findings the review implied: F-24 (standalone `pipeline.py` bypasses the ledger, P0),
87:  F-25 (conditional content gate, P1), F-26 (KIE attempt-2 intent re-poll, P2).
101:No source or pipeline behaviour changed in this round. No spend.
103:Next owner: Codex round 2 on the hash-bound rev 2 documents.

 succeeded in 1899ms:
1:# Repository Audit — 2026-12-10
2:
3:Read-only audit of FFPmeg-n8n as a cinematic AI video production engine, before any
4:architectural change. Every finding cites source, not documentation. Baseline commands were
5:executed on 2026-12-10 in this worktree; nothing was rendered, uploaded, or paid for.
6:
7:## 0. Method and baseline evidence
8:
9:| Check | Command | Result |
10:|---|---|---|
11:| Offline Python suite | `./.venv/Scripts/python.exe -I -m unittest discover -s tests` (in `pipelines/blender_kie`) | **129 tests, OK**, 21.0 s, exit 0 |
12:| Short-episode dry run | `short_pipeline.py plan --series series/business-collapse-short-001/series.json --dry-run --previz-provider sculta` | **$2.41**, 6 KIE tasks (432 credits), 1,244 TTS chars, 2,256 frames / 94.0 s, `within_budget: true` |
13:| 8-minute dry run | `long_pipeline.py plan --series series/business-collapse-001/series.json --dry-run` | **$16.65**, 32 segments, 11,616 frames, `within_budget: true` |
14:| Working tree | `git status --porcelain` | clean; HEAD `fa5067f` |
15:| Dashboard | Rust + interaction suites | not re-run in this audit (recorded green 2026-12-06: 11 Rust, 13 interaction tests) |
16:| Live paid run | — | **never executed**; blocked per ticket record (ElevenLabs free tier, JANCTION balance) |
17:
18:One non-fatal `UnicodeDecodeError` appeared in a subprocess reader thread during the suite
19:(cp1252 decode of provider/ffmpeg output). `long_pipeline._run` is safe (`encoding="utf-8",
20:errors="replace"`, `long_pipeline.py:710-713`); many other calls use `text=True` with no
21:`encoding` (`sculta_previz.py:52,76,108`; `forma_preview.py:90`; `pipeline.py:269`;
22:`long_pipeline.py:853,867,884,1016,1040,1061,1094`). The recorded exception cannot be attributed
23:to one of them from the traceback alone. Cosmetic today, but the same class of defect as the
24:earlier `janction-render` Windows shim bug.
25:
26:**Scope of the findings.** Unless a row says otherwise, findings describe the **series entry
27:points** (`long_pipeline.py` / `short_pipeline.py`), which are the paths that use the ledger,
28:preflight and hash bindings. The standalone `pipeline.py` CLI has different guarantees and is
29:called out explicitly in F-24.
30:
31:## 1. Inventory
32:
33:| Area | Files | Size | Runtime role |
34:|---|---|---|---|
35:| Shared pipeline core | `pipelines/blender_kie/long_pipeline.py` | 2,507 lines | validation, budget ledger, previz, TTS, clips, assembly, checks, CLI |
36:| CLI variant | `short_pipeline.py` | 74 lines | thin argparse over the core, 1–32 segments |
37:| Previz — Blender | `build_scene.py` | 194 lines | JSON spec → generated `bpy` script → JANCTION |
38:| Previz — Sculta | `sculta_previz.py` | 112 lines | one still per shot via `npx sculta-3d@0.4.6`, then ffmpeg `zoompan` motion |
39:| Previz — Forma | `forma_preview.py` | 134 lines | offline 4-view proxy, opt-in `--forma-preview` |
40:| Provider client | `pipeline.py` | 323 lines | KIE payload, upload, createTask, poll, download |
41:| Title cards | `title_card/` (Rust, fframes) | crate | wired only via `FFRAMES_CARD_BIN` (`long_pipeline.py:766-773`), default off |
42:| Dashboard | `dashboard/src/main.rs` (1,493), `static/index.html` (765), `probe.py` (97), `tests/` (255) | — | read-mostly control plane; CLI is authoritative |
43:| Tests | 4 Python modules + probe test + interaction test | 20 classes, 132 `test_` methods (129 collected) | validation, ledger, resume, bindings, CLI, sculta |
44:| n8n workflows | `workflows/*.json` (9) | — | social/video generation pipelines; unrelated to the cinematic pipeline |
45:| Docs/research | `docs/` (25 files), root plans | — | plans, reviews, provider research, ADR |
46:
47:## 2. Reconstructed runtime (from source)
48:
49:```
50:series.json ──validate_series──┬─ estimate() ── plan / preflight (network-gated)
51:                               ▼
52:        init_run → series.snapshot.json, approval.json, ledger.json, uploads.json
53:                               ▼
54: stage_previz: derive_scene_spec → build_scene_script (bpy) → JANCTION → normalize 360f
55:               (or stage_previz_sculta: sculta still → ffmpeg zoompan → 360f)
56:                               ▼
57: stage_voice: ElevenLabs TTS per chunk → trim/pad to 15 s → voice receipt + binding
58:                               ▼
59: stage_clips: upload previz to KIE CDN → kie_payload(seedance-2-mini 480p) → poll → download
60:                               ▼
61: stage_assemble: title + clips + outro concat; narration + lead/tail silence mux
62:                               ▼
63: check_run: frames, dimensions, fps, codecs, stereo, loudness −16..−12 LUFS, black runs,
64:            silence, order mapping, SHA256 bindings, final hash
65:```
66:
67:Durable state per run: `series.snapshot.json`, `approval.json` (budget, plan hash, review
68:binding, previz provider), `ledger.json` (intent → committed / failed / unknown, with
69:reservations), `uploads.json` (KIE URLs + expiry), `long-run.json` (provider records + hashes),
70:`assembly.json` (per-segment clip/voice hashes), `REPORT.json`, `lock`.
71:
72:What is genuinely strong and must be preserved:
73:
74:- **Financial safety (series path).** Every paid action in the series path reserves first; an
75:  unknown outcome is recorded and blocks resume until `reconcile` (`long_pipeline.py:527-643`,
76:  `1684-1706`). Preflight refuses to start on low balance, missing keys, low disk, or a quote
77:  above the authorized budget (`2191-2288`). This does **not** apply to the standalone
78:  `pipeline.py` CLI (F-24), and `commit` can record an actual charge above the reservation
79:  (`570-580`).
80:- **Artifact integrity.** Accepted previz/clips are hash-bound; a substituted file refuses to
81:  proceed rather than silently rewriting provenance (`1168-1205`, `1634-1681`, `1926-1953`).
82:- **Content release gate.** An APPROVED `REVIEW.md` verdict binds LF-canonical hashes of
83:  `script.md` and `series.json`; any edit blocks a paid run (`373-410`, `2339-2350`). This is
84:  stronger than anything the Chase AI workflow has.
85:- **Resumability.** Resume reads only the persisted snapshot; local previz re-renders on a
86:  revision bump without touching paid state (`1328-1361`).
87:- **Provider-error hygiene.** Credentials are redacted from errors; a definite 4xx TTS
88:  rejection releases its reservation instead of wedging the run as unknown.
89:
90:## 3. Findings register
91:
92:Severity: **P0** blocks the cinematic goal · **P1** blocks quality/scale · **P2** debt.
93:Status: **confirmed** = re-read in source during this audit; **documented** = asserted by a
94:prior record, not re-executed here.
95:
96:| ID | Sev | Finding | Evidence | Status |
97:|---|---|---|---|---|
98:| F-01 | P0 | Previz geometry is four generic primitives (plane, sphere head, cylinder body, cube companion). The shot `prompt` is validated but **never used to build geometry**. | `build_scene.py:139-159`; `long_pipeline.py:270-281` | confirmed |
99:| F-02 | P0 | Camera vocabulary is four moves with fixed hard-coded endpoints; no tracking, dolly, pull, crane, or per-shot framing. | `build_scene.py:7`, `97-102`; `sculta_previz.py:21` | confirmed |
100:| F-03 | P0 | Sculta "previz" is a single still PNG moved by ffmpeg `zoompan` (crop/zoom of a 2D image). There is no depth-dependent parallax and no camera path in 3D; it cannot show object or character motion. | `sculta_previz.py:86-106` | confirmed |
101:| F-04 | P0 | No character animation or object interaction: the only keyframes are camera location at frame 1 and FRAMES. | `build_scene.py:191-193` | confirmed |
102:| F-05 | P1 | In the series paths, segment duration is fixed at 15 s in constant, validation, derivation, normalisation and assembly; variable shot length needs a schema change. The standalone `pipeline.py` builder already accepts a per-spec duration. | `long_pipeline.py:35-43`, `192-193`, `278`; `short_pipeline.py:17`; `pipeline.py:63-64` | confirmed |
103:| F-06 | P0 | No character, location, or prop asset system. `references[]` carries only `name`/`role`/`kind`/`url` to pre-uploaded KIE CDN files. Previz uploads are cached with hash and 24 h expiry (`ensure_reference`), but there is no persistent asset identity, version, provenance, licence, or reuse across episodes. | `build_scene.py:13-56`; `long_pipeline.py:671-704`; series fixture | confirmed |
104:| F-07 | P1 | Prompt compilation is a fixed concatenation: `compose_prompt` adds Action/Camera/Dialogue/Sound/Avoid, and `kie_payload` appends the constant `STYLE_SUFFIX`. No provider-specific compilation, no reference tagging (`@image1`), no negative-constraint model. | `pipeline.py:27-30`, `33-56`, `79` | confirmed |
105:| F-08 | P0 | Video generation hard-coupled to KIE: one model id, resolution, aspect ratio, duration range; direct HTTP calls; no provider interface. | `pipeline.py:25-26`, `59-91`; `long_pipeline.py:194-204` | confirmed |
106:| F-09 | P1 | Quality checks are mechanical only. No narrative, character, camera, motion, or continuity assessment of any kind. | `long_pipeline.py:1956-2041` | confirmed |
107:| F-10 | P1 | Shot repair is not a workflow. Retry only for provider terminal failure, capped at 2, all-or-nothing per shot; no post-QC selective regeneration, no per-shot approval, no creative retry budget. | `long_pipeline.py:1684-1827` | confirmed |
108:| F-11 | P2 | README was stale: claimed 84 tests (actual 129) and status text predating the sculta provider and parameterised CLI. Test count corrected in this change; status lines still to reconcile. | `README.md:101`, `51-52` | confirmed; count fixed 2026-12-10 |
109:| F-12 | P2 | Subprocess calls across the pipeline decode child output with the console code page when they omit `encoding`; a failure surfaces as an exception in a reader thread rather than a clean error. `sculta_previz.py:52,76,108`; `forma_preview.py:90`; `pipeline.py:269`; `long_pipeline.py:853,867,884,1016,1040,1061,1094`. The recorded traceback does not identify which call produced the observed exception. | as listed | confirmed (observed) |
110:| F-13 | P2 | Price constants duplicated as literals in the dashboard `/api/prices`; labelled fallback, but can drift. | `long_pipeline.py:55-62`; `dashboard/src/main.rs:755-791` | confirmed |
111:| F-14 | P1 | No checked-in workflow contains a cinematic invocation: none references blender, janction, or either entry point. Existing workflows already use command-execution nodes, so this is an integration gap, not a platform limitation. | `grep -l` over `workflows/*.json` → no cinematic matches; `workflows/FFPmeg_practice.json:125` has a command node | confirmed |
112:| F-15 | P1 | Dashboard lacks shot timeline, asset browser, previz preview, quality review, selective regeneration, final-video playback. Routes: state, series, plan, preflight, prices, plan-doc, run-state, job, cancel, validate, save, run. | `dashboard/src/main.rs:1311-1323` | confirmed |
113:| F-16 | P2 | FFrames title cards exist only behind an optional env var and are absent from the default path; default card is a solid colour. | `long_pipeline.py:763-782` | confirmed |
114:| F-17 | P1 | Series schema has no shot duration, character/location/prop ids, transitions, or audio cues beyond narration. It does carry a per-shot `negative_prompt` and a series-level `music` path, which the audit does not count as a cinematic constraint model. | series fixture; `long_pipeline.py:181-267` | confirmed |
115:| F-18 | P1 | No live end-to-end run has completed **for this short episode or the 32-shot episode**: the short run stopped at ElevenLabs (402, free tier); older runs were blocked by provider keys; zero clips have been generated and no live artifact exists to review. Earlier history may contain other provider experiments; this claim is scoped to the cinematic pipeline. | `series/.../REVIEW.md:406-443`; `tasks/DASHBOARD-SHORT/claude-codex.md` | documented |
116:| F-19 | P2 | Documented `-I` usage is valid only for `-m unittest`; `python -I short_pipeline.py …` fails because `-I` implies `-P`. | observed during this audit | confirmed |
117:| F-20 | P2 | In the series cost model, 15 s is baked into billing (`KIE_BILLED_SECONDS_PER_TASK = 30`, one task per segment); variable duration changes billing, not just frame math, and reference input may be billable too. | `long_pipeline.py:58-61`, `291-314`; `docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.csv` billing note | confirmed |
118:| F-21 | P1 | No benchmark harness. Episode comparisons exist only as prose in review records; nothing measures previz time, tokens, regeneration cost, or human intervention. | absent from source and docs | confirmed |
119:| F-22 | P2 | `plan_hash()` hashes the plan document, not the plan output; the name overstates what it binds. | `long_pipeline.py:444-450` | confirmed |
120:| F-23 | P1 | Duration validation is model-blind: the code accepts 4–30 s for every KIE model. Provider docs report `seedance-2-mini` at **4–15 s** (4–30 s for `seedance-2-5`), but that limit is from a search extract, not a live API check. Latent in the series path (fixed 15 s); **live today in the standalone `pipeline.py` path**, which accepts a variable duration and any model. | `pipeline.py:59-64`, `77`; `docs/RESEARCH-REGISTER-2026-12-10.md` R-06 | confirmed in source; upstream limit unconfirmed live |
121:| F-24 | P0 | The standalone `pipeline.py` CLI submits JANCTION and KIE work with **no ledger, no reservation, no preflight balance gate and no unknown-outcome reconciliation**. It is a separate spend path that bypasses every financial guarantee the series path has. | `pipeline.py:223-319` | confirmed |
122:| F-25 | P1 | The content release gate is conditional: no `REVIEW.md` → gate skipped; a review with a verdict but no recorded digests binds the **current** file hashes, so an unreviewed edit passes. | `long_pipeline.py:373-406`, `2339-2350` | confirmed |
123:| F-26 | P2 | A resumed KIE attempt-2 whose task ended in a terminal failure stays in `intent` and is re-polled on every resume; the poll error is reported as "not finished" rather than settled as failed/charged. No new spend, but the run cannot reach a terminal state without manual reconcile. | `long_pipeline.py:1728-1746` | confirmed |
124:
125:### Verdict on the preliminary deficiency list
126:
127:All ten preliminary findings are **confirmed**, several worse than stated: the narrative prompt
128:is not an input to geometry at all (F-01); there is no character animation rather than
129:insufficient animation (F-04); semantic validation does not exist rather than being weak (F-09).
130:
131:## 4. Gap analysis against the Chase AI workflow
132:
133:Source: `docs/VIDEO_INTELLIGENCE_PACKAGE.md`; provider claims spot-checked in
134:`docs/RESEARCH-REGISTER-2026-12-10.md`. Comparison is capability, not tool brand.
135:
136:| Capability | Chase AI (Three.js + HyperFrames + HappyWan) | This repo today | Verdict |
137:|---|---|---|---|
138:| Geometry from shot description | bespoke Three.js per shot | 4 primitives, fixed | **Adopt the idea, not the stack** |
139:| Camera expressiveness | orbit/pan/dolly/push/tracking per shot | 4 fixed presets | Improve |
140:| Deterministic timeline | frame-based, headless Chrome → MP4 | frame-based, Blender/ffmpeg → MP4 | Equivalent; keep |
141:| Character consistency | character sheets + reference images | none | Adopt |
142:| Location plates | generated empty locations | none | Adopt |
143:| Prompt composition | ~11k chars, `@video1/@image1` tags, audio design, exclusions | one paragraph + suffix | Adopt the structure |
144:| Long single-pass clips | HappyWan up to 45 s @1080p | Seedance 2 Mini, 15 s @480p | Defer until benchmarked |
145:| Shot repair | regenerate one flawed clip, splice with ffmpeg | full retry only | Adopt |
146:| Cost/time accounting | creator anecdote; credit math disputed in the package | ledger, per-operation cost, unknown reconciliation | **Keep ours; stronger** |
147:| Review gate | none | hash-anchored APPROVED verdict | **Keep ours; strictly better** |
148:| Resumability | none described | snapshot + ledger + reconcile | **Keep ours** |
149:| Local footprint | headless Chrome + Node on the laptop | no local render | Keep no-local-render; benchmark before changing |
150:
151:Transferable assets: scene-specific geometry, explicit camera language, persistent reference
152:assets, structured long prompt, single-shot regeneration. Its economics are unverified (the
153:package flags a 100 vs ~168.75 credit discrepancy for the same 25 s film) and its access
154:artifacts are unrecovered. None of it justifies replacing the existing financial and integrity
155:machinery.
156:
157:## 5. Retain / improve / replace / defer
158:
159:**Retain (do not touch without a failing test):** ledger and unknown-outcome reconciliation;
160:preflight; hash-bound artifacts; REVIEW gate; snapshot resume; redaction; dashboard-as-view
161:with the CLI as single source of truth; no-local-render rule.
162:
163:**Improve:** scene spec (F-01, F-02, F-04, F-17); prompt compiler (F-07); quality checks
164:(F-09); repair loop (F-10); dashboard (F-15); n8n invocation (F-14); variable duration
165:(F-05, F-20); reference asset store (F-06); benchmark harness (F-21); two subprocess calls
166:(F-12); README (F-11).
167:
168:**Replace:** nothing wholesale. KIE stays the default video backend; Blender/JANCTION and
169:Sculta stay optional previz backends until a benchmark says otherwise.
170:
171:**Defer:** Three.js + HyperFrames as a previz backend; HappyWan/Higgsfield adapters; grouped
172:multi-shot generation; local rendering. Each needs a measured benefit first, and each can be
173:introduced behind the provider interface this plan adds.
174:
175:## 6. Risks the upgrade must not amplify
176:
177:1. **Silent quality failure.** Every gate can pass on a visually wrong video. Semantic scoring
178:   without human checkpoints converts a visible gap into false assurance.
179:2. **Provider lock-in through constants.** Cost math, duration and payload shape live in one
180:   module; a second provider must not fork the ledger.
181:3. **Prompt injection through creative text.** Shot descriptions, reference names and model
182:   outputs are untrusted. Generated `bpy` source and ffmpeg filter strings must stay
183:   whitelisted and never interpolate free text (already the rule in
184:   `.claude/rules/blender-kie.md`; keep it as geometry becomes richer).
185:4. **Benchmark dishonesty.** Every comparison states what was measured, on which provider, on
186:   which date, and what was unavailable. Blocked criteria are marked blocked, never passed.

 succeeded in 1947ms:
1:# Quality Scorecard — Baseline 2026-12-10 (rev 2)
2:
3:Rev 2 after Codex round 1. Changes: separate **inspected capability** from **measured output**;
4:add observable anchors; keep blocked dimensions unscored; publish the weight rationale; treat
5:spend safety, content approval, integrity and recovery as **release gates**, not points.
6:
7:## 1. Release gates (pass/fail, independent of any score)
8:
9:| Gate | Status | Evidence |
10:|---|---|---|
11:| Spend safety, series path | **PASS** | reserve-before-spend, preflight balance gate, unknown reconciliation (`long_pipeline.py:527-643`, `2191-2288`) |
12:| Spend safety, standalone `pipeline.py` | **FAIL (open)** | no ledger, reservation or preflight (audit F-24) |
13:| Content approval | **CONDITIONAL** | missing `REVIEW.md` skips the gate; missing digests fall back to current files (F-25) |
14:| Artifact integrity | **PASS** | hash-bound previz/clips, substitution refused (`1168-1205`, `1634-1681`) |
15:| Recovery | **PASS with caveat** | snapshot/resume; KIE attempt-2 terminal failure can stay `intent` (F-26) |
16:
17:A phase cannot ship if any gate regresses, whatever the weighted score says.
18:
19:## 2. Scoring anchors (applied to every dimension)
20:
21:| Band | Meaning |
22:|---|---|
23:| 0–25 | absent or contradicted by source |
24:| 26–50 | partial, manual, or untested in the real path |
25:| 51–75 | implemented and tested offline, not exercised live |
26:| 76–90 | implemented, tested, and exercised on a real run with recorded evidence |
27:| 91–100 | implemented, tested, live-exercised, independently reviewed, and regression-guarded |
28:
29:Exact scores below are the midpoint of the band their evidence supports; they are not
30:measurements.
31:
32:## 3. Inspected capability (source, tests, dry runs)
33:
34:| # | Dimension | Weight | Score | Weighted | Evidence |
35:|---|---|---|---|---|---|
36:| 4 | Prompt compilation | 7 | 30 | 2.10 | labeled clauses + constant suffix; no provider compilation, no reference tags (F-07) |
37:| 5 | Rendering reliability | 6 | 55 | 3.30 | normalize/validate every artifact; 2-attempt cap; never live (F-18) |
38:| 6 | Provider flexibility | 6 | 15 | 0.90 | KIE only; no interface (F-08) |
39:| 7 | Cost efficiency | 8 | 60 | 4.80 | dry-run estimates, not receipts; fixed 15 s and single provider block optimization (F-05, F-20) |
40:| 8 | Financial safety | 10 | 80 | 8.00 | strong series ledger; deducted for standalone bypass (F-24), conditional content gate (F-25), overage commit, attempt-2 loop (F-26) |
41:| 9 | Security | 7 | 85 | 5.95 | CDN allowlist, path guards, redaction; credential rotation is a repo-level open item |
42:| 10 | Recovery | 7 | 80 | 5.60 | snapshot/hash resume; F-26 loop; never exercised on a live failure |
43:| 11 | Automation | 4 | 25 | 1.00 | no cinematic invocation in checked-in workflows (F-14) |
44:| 12 | Dashboard usability | 5 | 45 | 2.25 | plan/preflight/run; no timeline, assets, review, preview (F-15) |
45:| 13 | Maintainability | 4 | 50 | 2.00 | 2,507-line core, duplicated price constants, many unencoded subprocess calls (F-12, F-13) |
46:| 14 | Test coverage | 4 | 70 | 2.80 | 129 offline tests; no end-to-end or live-path test |
47:| 15 | Documentation | 2 | 65 | 1.30 | strong trail; README count fixed, status lines pending; `plan_hash` naming (F-11, F-22) |
48:| 16 | Reproducibility (offline) | 2 | 65 | 1.30 | deterministic dry runs and hashes; no live artifact to reproduce |
49:| | **Assessed capability** | **72** | | **41.30** | **57.4/100 normalised to assessed weight** |
50:
51:## 4. Measured output (not scored yet)
52:
53:| # | Dimension | Weight | Status | Why |
54:|---|---|---|---|---|
55:| 1 | Cinematic quality | 10 | **BLOCKED** | no completed episode exists |
56:| 2 | Scene fidelity | 10 | **BLOCKED** | no rendered previz with scene-specific geometry yet |
57:| 3 | Character consistency | 8 | **BLOCKED** | no reference system and no generated media |
58:
59:These three carry no provisional points. They become scorable only after a completed, approved
60:episode and the Phase 2/4 benchmarks. **Mission total: pending** until then.
61:
62:## 5. Weight rationale and double-counting
63:
64:Weights (sum 100): cinematic 10, scene fidelity 10, character consistency 8, prompt compilation
65:7, rendering reliability 6, provider flexibility 6, cost efficiency 8, financial safety 10,
66:security 7, recovery 7, automation 4, dashboard 5, maintainability 4, test coverage 4,
67:documentation 2, reproducibility 2.
68:
69:- **Cinematic quality** measures the finished, published-level output.
70:- **Scene fidelity** measures whether previz geometry and camera express the shot — an input to
71:  output, measured on previz artifacts, not on the final video.
72:- **Character consistency** measures identity across shots — measured on reference bindings and
73:  generated media, not on overall quality.
74:Each has a distinct artifact and is not counted twice.
75:
76:## 6. How a score may move
77:
78:Only by new evidence: a test, a receipt, a measurement, an archived render, or a human review.
79:Self-assessment and model scores never raise a dimension. A dimension may drop when new evidence
80:contradicts it; that is the intended behaviour.
81:
82:## 7. Targets by phase
83:
84:| After | Expected movement |
85:|---|---|
86:| P0 | Documentation 65→75; maintainability 50→55 |
87:| P1 | Contract gates: content approval CONDITIONAL→PASS; financial safety 80→88 |
88:| P2 | Scene fidelity becomes scorable (previz artifacts) |
89:| P3 | Provider flexibility 15→45 (mock adapter, protocol) |
90:| P4 | Character consistency becomes scorable |
91:| P5 | Rendering reliability and recovery become measurable on real repair runs |
92:| P6 | Automation 25→55; dashboard 45→70 |
93:| P7 | Output dimensions scorable for the first time; mission total published |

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
hook: PostToolUse
 succeeded in 2976ms:
PLAN-8MIN-REVIEW.md
PLAN-REVIEW-LOG.md
tasks\imagevideo2026-zero-cost-review.md
tasks\CINEMATIC-UPGRADE\codex-review-2.md
tasks\CINEMATIC-UPGRADE\codex-review-1.md
.claude\agents\security-reviewer.md
pipelines\blender_kie\forma_preview.py
BCR-8MIN-INDEPENDENT-REVIEW-2026-11-29.md
dashboard\evidence\provider-error.png
dashboard\evidence\provider-402.json
dashboard\evidence\previz-frame-2026-12-07.png
dashboard\evidence\previz-contact-2026-12-10.png
dashboard\evidence\plan-over-budget.png
dashboard\evidence\plan-normal.png
dashboard\evidence\parity.txt
dashboard\evidence\missing-key.png
dashboard\evidence\audit-fixes-preflight.png
dashboard\evidence\audit-fixes-375.png
pipelines\blender_kie\tests\test_forma_preview.py
pipelines\blender_kie\series\business-collapse-short-001\REVIEW.md
pipelines\blender_kie\series\business-collapse-001\REVIEW.md
docs\AGENT-CONFIG-MIGRATION-REVIEW.md
docs\SCORECARD-2026-12-10.md
docs\RESEARCH-REGISTER-2026-12-10.md
docs\RESEARCH-INDEX.md
docs\MAGI2-VS-SEEDANCE-2026-11-28.md
docs\LONG-FORM-VIDEO-RESEARCH-2026-11-28.md
docs\FORMA-MAGI2-H3-RESEARCH-2026-12-04.md
docs\claude-code\pages\code-review-costs.md
docs\claude-code\pages\code-review-customize.md
docs\claude-code\pages\agent-sdk\typescript-v2-preview.md
docs\claude-code\pages\code-review.md
docs\claude-code\pages\code-review-troubleshooting.md
docs\claude-code\pages\code-review-setup.md
docs\claude-code\pages\code-review-pull-requests.md
docs\claude-code\pages\code-review-local.md
docs\claude-code\pages\ultrareview.md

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
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'git status --short; git rev-parse --short HEAD' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content dashboard/evidence/provider-402.json; rg -n -i 'blender|janction|short_pipeline|long_pipeline' workflows; rg -n 'executeCommand' workflows/FFPmeg_practice.json" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n -i '4.?30|4.?15|seedance-2-fast|seedance-2-5|happy-wan-on-higgsfield|opus 5.5|1152|168.75' docs -g '"'!claude-code/**'"' -g '*2026-12*'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^'"' tasks/CINEMATIC-UPGRADE/codex-review-1.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^(def |KIE_)'"' pipelines/blender_kie/{long_pipeline,pipeline}.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 exited 1 in 505ms:
At line:2 char:58
+ rg -n '^(def |KIE_)' pipelines/blender_kie/{long_pipeline,pipeline}.p ...
+                                                          ~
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
 succeeded in 1533ms:
docs\AUDIT-2026-12-10.md:120:| F-23 | P1 | Duration validation is model-blind: the code accepts 4–30 s for every KIE model. Provider docs report `seedance-2-mini` at **4–15 s** (4–30 s for `seedance-2-5`), but that limit is from a search extract, not a live API check. Latent in the series path (fixed 15 s); **live today in the standalone `pipeline.py` path**, which accepts a variable duration and any model. | `pipeline.py:59-64`, `77`; `docs/RESEARCH-REGISTER-2026-12-10.md` R-06 | confirmed in source; upstream limit unconfirmed live |
docs\AUDIT-2026-12-10.md:153:package flags a 100 vs ~168.75 credit discrepancy for the same 25 s film) and its access
docs\JEV-VIDEO-MODEL-SCORE-2026-12-04.md:79:  https://kie.ai/blog/seedance-2-5-pricing
docs\MIGRATION-PLAN-2026-12-10.md:36:| KIE `bytedance/seedance-2-mini` | **4–15 s (provisional)** | ≤3 reference videos, ≤15 s total (provisional) | billed input + output seconds; current repo assumes 30 billed s per 15 s task | provider docs extract; **validate with one live call before paid use** |
docs\MIGRATION-PLAN-2026-12-10.md:37:| KIE `bytedance/seedance-2-5` | 4–30 s (provisional) | per provider docs | as above | provider docs extract |
docs\MIGRATION-PLAN-2026-12-10.md:47:- Tests: 4 s, 15 s, 16 s on `seedance-2-mini`; 4 s, 16 s, 30 s, 31 s on `seedance-2-5`; both v1
docs\MIGRATION-PLAN-2026-12-10.md:65:| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
docs\RESEARCH-REGISTER-2026-12-10.md:17:| R-02 | HappyWan exists on Higgsfield as an Alibaba model (formerly "Black Falcon"), 2–45 s, 480p/720p/1080p, native audio, References mode with ≤50 images / ≤10 videos / ≤10 audio | **Vendor-reported capability** | **Reported, not independently tested** | higgsfield.ai/blog/happy-wan-on-higgsfield, 2026-12-07 | Capabilities are the vendor's; no API call verified limits, audio, or reference counts |
docs\RESEARCH-REGISTER-2026-12-10.md:19:| R-04 | HappyWan leads Seedance 2.5 on the Higgsfield Video Arena; Seedance 2.5 leads acting, V2V, 4K | **Vendor-hosted benchmark snapshot + secondary analysis** | **Direction only; numbers volatile** | higgsfield.ai arena (2026-12); kie.ai/blog/happywan-vs-seedance-2-5 (2026-12-07) | The exact 1152 ±16 figure is not reproducible; current snapshots differ (~1193–1196 vs ~1133–1143). Acting/V2V/4K are third-party claims, not the arena's own metric. Not decision-grade |
docs\RESEARCH-REGISTER-2026-12-10.md:20:| R-05 | Claude Opus 5.5: $4/MTok in, $20/MTok out, $0.20/MTok cache read | Reproducible document (pricing page) | **Confirmed** | platform.claude.com/docs/en/about-claude/pricing | 5-min cache write $5/MTok, 1-hour $8/MTok, batch 50% off |
docs\RESEARCH-REGISTER-2026-12-10.md:21:| R-06 | KIE models `bytedance/seedance-2-mini` and `seedance-2-5` accept `reference_video_urls` / `reference_image_urls` with `@image1`/`@video1`; mini duration 4–15 s, 2.5 duration 4–30 s | Reproducible document (provider docs) + **unverified production behaviour** | **Documented; production limit unresolved** | docs.kie.ai/cn/market/bytedance/seedance-2-mini.md; docs.kie.ai/market/bytedance/seedance-2-fast.md | 4–15 s and ≤3 reference videos (≤15 s total) are what the docs say; the repo validates 4–30 for all models (`pipeline.py:63-64`). **Confirm with one live, low-cost call before relying on it**; that call needs budget approval |
docs\RESEARCH-REGISTER-2026-12-10.md:23:| R-08 | Creator's 25 s 1080p film cost 100 credits, versus 6.75 cr/s ⇒ ~168.75 | **Conditional arithmetic on a vendor tariff** | **Discrepancy conditional, not proven** | VIP C-11; R-03 | The 168.75 figure assumes a linear 1080p tariff. If the promo/resolution differed, the comparison is void. Treat as unexplained, not as evidence of a discount scheme |
docs\RESEARCH-REGISTER-2026-12-10.md:41:| KIE duration check | `pipeline.kie_payload` | 4–30 s for **every** model — the model-blind gap in F-23 |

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
 succeeded in 1866ms:
1:Reading additional input from stdin...
2:2026-12-10T21:11:05.494486Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.cc-switch\skills\skill-distill\templates\student-skill\SKILL.md: invalid YAML: name: invalid type: map, expected a string at line 1 column 7
3:2026-12-10T21:11:05.495109Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.agents\skills\skill-distill\templates\student-skill\SKILL.md: invalid YAML: name: invalid type: map, expected a string at line 1 column 7
4:2026-12-10T21:11:05.495124Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.codex\plugins\cache\claude-plugins-official\windsor-ai\1.0.0\skills\business-data\SKILL.md: missing field `description`
5:WARNING: This thread is configured to ask a human for approval. `codex exec` runs non-interactively and immediately rejects approval requests it receives.
6:- To review requests yourself, run this turn from the TUI.
7:- To change the thread's saved reviewer, pass `--config 'approvals_reviewer="auto_review"'` to `codex exec resume`.
8:- To disable approval prompts for this and future turns, pass `--config 'approval_policy="never"'` to `codex exec resume`.
9:OpenAI Codex v0.174.0
10:--------
11:workdir: C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
12:model: gpt-6.2-sol
13:provider: openai
14:approval: on-request
15:sandbox: read-only
16:reasoning effort: medium
17:reasoning summaries: none
18:session id: 01a261cb-4371-7b31-958f-49cf68eafb8f
19:--------
20:user
21:You are the independent reviewer in this repository's Claude-Codex protocol (Codex plans and reviews; Claude implements). Review, read-only, the newly written planning set: docs/AUDIT-2026-12-10.md, docs/MIGRATION-PLAN-2026-12-10.md, docs/SCORECARD-2026-12-10.md, docs/RESEARCH-REGISTER-2026-12-10.md. Verify their factual claims against the actual source (pipelines/blender_kie, dashboard, workflows). Do not edit files. Do not run paid providers or network calls. Check specifically: (1) every audit finding is supported by the cited file:line and nothing important is missing; (2) the migration plan's sequencing is safe for the existing financial ledger, preflight, hash-binding and resume guarantees, and whether any phase could weaken them; (3) the scorecard is honest and its weights defensible; (4) the research register's verdicts are appropriately qualified; (5) whether the KIE seedance-2-mini 4-15s constraint finding is correctly scoped; (6) gaps between the plan and the mission requirements (cinematic IR, reference engine, provider independence, semantic QA, dashboard, n8n, benchmark). End with exactly one verdict line: 'VERDICT: APPROVED' or 'VERDICT: REVISE', then a numbered findings list with severity P0/P1/P2, evidence, and required change. Be adversarial; do not praise.
22:warning: `[features].multi_agent` is deprecated. It still controls the V1 fallback. `[agents].enabled = false` disables subagent tools even when the model selects a subagent version, unless `[features].multi_agent_v2` is enabled.
23:warning: Codex is ignoring 1 unrecognized configuration setting. Check for typos or deprecated settings.
24:  user (C:\Users\Y.CHEHBOUB\.codex\config.toml): `persistent_instructions` is ignored.
25:warning: `[features].multi_agent` is deprecated. It still controls the V1 fallback. `[agents].enabled = false` disables subagent tools even when the model selects a subagent version, unless `[features].multi_agent_v2` is enabled.
26:warning: Codex is ignoring 1 unrecognized configuration setting. Check for typos or deprecated settings.
27:  user (C:\Users\Y.CHEHBOUB\.codex\config.toml): `persistent_instructions` is ignored.
28:warning: failed to parse plugin hooks config C:\Users\Y.CHEHBOUB\.codex\plugins\cache\claude-plugins-official\claude-security\0.13.1\hooks\hooks.json: unknown field `modules`, expected `description` or `hooks` at line 3 column 11
29:warning: failed to parse plugin hooks config C:\Users\Y.CHEHBOUB\.codex\plugins\cache\fast-jev-compaction\fast-jev-compaction\0.3.0\hooks\hooks.json: unknown field `modules`, expected `description` or `hooks` at line 2 column 11
30:warning: clamping SessionEnd hook timeout to 3s in C:\Users\Y.CHEHBOUB\.codex\plugins\cache\openai-codex\codex\1.0.6\hooks\hooks.json
31:warning: clamping SessionEnd hook timeout to 3s in C:\Users\Y.CHEHBOUB\.codex\plugins\cache\claude-plugins-official\vercel\0.56.0\hooks\hooks.json
32:warning: Configured service tier `priority` is not advertised as supported for model `gpt-6.2-sol` and will be omitted from requests.
33:2026-12-10T21:11:08.197912Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.airwallex.com/.well-known/oauth-protected-resource/mcp/\"" })
34:2026-12-10T21:11:08.198938Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-agentos" reason="authentication required; sign in to the MCP server"
35:2026-12-10T21:11:08.204940Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.postman.com/.well-known/oauth-protected-resource/mcp\"" })
36:2026-12-10T21:11:08.205133Z  WARN codex_mcp_startup: MCP server unavailable server_name="postman-mcp" reason="authentication required; sign in to the MCP server"
37:2026-12-10T21:11:08.211345Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.sandbox.airwallex.com/.well-known/oauth-protected-resource/developer/\"" })
38:2026-12-10T21:11:08.211497Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-dev" reason="authentication required; sign in to the MCP server"
39:2026-12-10T21:11:08.247364Z  WARN codex_mcp_startup: MCP server unavailable server_name="composio" reason="startup still pending; omitted from this turn"
40:2026-12-10T21:11:08.247428Z  WARN codex_mcp_startup: MCP server unavailable server_name="windsor-ai" reason="startup still pending; omitted from this turn"
41:2026-12-10T21:11:08.247436Z  WARN codex_mcp_startup: MCP server unavailable server_name="exa" reason="startup still pending; omitted from this turn"
42:2026-12-10T21:11:08.247446Z  WARN codex_mcp_startup: MCP server unavailable server_name="huggingface-skills" reason="startup still pending; omitted from this turn"
43:2026-12-10T21:11:08.247453Z  WARN codex_mcp_startup: MCP server unavailable server_name="vercel" reason="startup still pending; omitted from this turn"
44:2026-12-10T21:11:08.277721Z  WARN codex_mcp_startup: MCP server unavailable server_name="atlassian" reason="startup still pending; omitted from this turn"
45:2026-12-10T21:11:08.278062Z  WARN codex_mcp_startup: MCP server unavailable server_name="context7" reason="startup still pending; omitted from this turn"
46:2026-12-10T21:11:08.602352Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer scope=\"create delete\", resource_metadata=\"https://mcp.windsor.ai/.well-known/oauth-protected-resource\"" })
47:2026-12-10T21:11:08.650800Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.exa.ai/.well-known/oauth-protected-resource/mcp\", scope=\"mcp:tools\"" })
48:2026-12-10T21:11:10.777039Z ERROR codex_memories_write::phase2: Phase 2 no changes
49:warning: Exceeded skills context budget. All skill descriptions were removed and 1728 additional skills were not included in the model-visible skills list.
50:hook: SessionStart
51:hook: SessionStart
52:hook: SessionStart
53:hook: SessionStart
54:hook: SessionStart
55:hook: SessionStart
56:hook: SessionStart
57:hook: SessionStart
58:hook: SessionStart
59:hook: SessionStart
60:hook: SessionStart
61:hook: SessionStart
62:hook: SessionStart
63:hook: SessionStart
64:hook: SessionStart
65:hook: SessionStart
66:hook: SessionStart
67:hook: SessionStart
68:hook: SessionStart
69:hook: SessionStart
70:hook: SessionStart Failed
71:hook: SessionStart Completed
72:hook: SessionStart Failed
73:hook: SessionStart Completed
74:hook: SessionStart Completed
75:hook: SessionStart Failed
76:hook: SessionStart Failed
77:hook: SessionStart Completed
78:hook: SessionStart Completed
79:hook: SessionStart Failed
80:hook: SessionStart Failed
81:hook: SessionStart Completed
82:hook: SessionStart Failed
83:hook: SessionStart Failed
84:hook: SessionStart Failed
85:hook: SessionStart Failed
86:hook: SessionStart Failed
87:hook: SessionStart Failed
88:hook: SessionStart Failed
89:hook: SessionStart Failed
90:hook: UserPromptSubmit
91:hook: UserPromptSubmit
92:hook: UserPromptSubmit
93:hook: UserPromptSubmit
94:hook: UserPromptSubmit
95:hook: UserPromptSubmit
96:hook: UserPromptSubmit
97:hook: UserPromptSubmit Completed
98:hook: UserPromptSubmit Failed
99:hook: UserPromptSubmit Failed
100:hook: UserPromptSubmit Completed
101:hook: UserPromptSubmit Failed
102:hook: UserPromptSubmit Failed
103:hook: UserPromptSubmit Failed
104:codex
105:I’m applying the repository’s ticket-collaboration skill to this read-only review. I’ll trace the planning claims to local source and check the migration order against the current paid-render safeguards.
106:hook: PreToolUse
107:hook: PreToolUse
108:hook: PreToolUse
109:hook: PreToolUse
110:hook: PreToolUse
111:hook: PreToolUse
112:hook: PreToolUse
113:hook: PreToolUse
114:hook: PreToolUse
115:hook: PreToolUse
116:hook: PreToolUse
117:hook: PreToolUse
118:hook: PreToolUse
119:hook: PreToolUse
120:hook: PreToolUse
121:hook: PreToolUse
122:hook: PreToolUse
123:hook: PreToolUse
124:hook: PreToolUse
125:hook: PreToolUse
126:hook: PreToolUse
127:hook: PreToolUse Completed
128:hook: PreToolUse Completed
129:hook: PreToolUse Failed
130:hook: PreToolUse Failed
131:hook: PreToolUse Failed
132:hook: PreToolUse Completed
133:hook: PreToolUse Completed
134:hook: PreToolUse Completed
135:hook: PreToolUse Completed
136:hook: PreToolUse Failed
137:hook: PreToolUse Failed
138:hook: PreToolUse Failed
139:hook: PreToolUse Completed
140:hook: PreToolUse Completed
141:hook: PreToolUse Completed
142:hook: PreToolUse Completed
143:hook: PreToolUse Failed
144:hook: PreToolUse Failed
145:hook: PreToolUse Failed
146:hook: PreToolUse Completed
147:hook: PreToolUse Completed
148:exec
149:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'git status --short; rg --files docs pipelines/blender_kie dashboard workflows tasks' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
150:exec
151:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'FFPmeg-n8n|JANCTION' C:/Users/Y.CHEHBOUB/.codex/memories/MEMORY.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
152:exec
153:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-Content .claude/skills/ticket-collaboration/SKILL.md' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
154: succeeded in 917ms:
155:122:# Task Group: FFPmeg-n8n Blender-KIE 8-minute video pipeline review
156:124:applies_to: cwd=C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n; reuse_rule=Findings describe reviewed HEAD 6aa999ca5c1f67b8d6bbbc94705743175f96ff10 in November 2026; recheck current source and review history before assuming they remain open.
157:130:- rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md (cwd=\\?\C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n, rollout_path=C:\Users\Y.CHEHBOUB\.codex\sessions\2026\11\28\rollout-2026-11-28T03-30-41-01a21ffd-8f7a-7753-aef9-f71280916590.jsonl, updated_at=2026-11-29T00:23:30+00:00, thread_id=01a21ffd-8f7a-7753-aef9-f71280916590)
158:134:- Blender-KIE, pipelines/blender_kie/long_pipeline.py, Kodak, series.json, REVISE, Windows locking, previz provenance, KIE retry, JANCTION, unittest
159:140:- rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md (cwd=\\?\C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n, rollout_path=C:\Users\Y.CHEHBOUB\.codex\sessions\2026\11\28\rollout-2026-11-28T03-30-41-01a21ffd-8f7a-7753-aef9-f71280916590.jsonl, updated_at=2026-11-29T00:23:30+00:00, thread_id=01a21ffd-8f7a-7753-aef9-f71280916590)
160:154:- Static findings include Windows lock acquire/release offsets differing, previz reuse without hash/provider provenance, KIE retry stranded after a crash, resume preflight undercounting committed spending and pending retries, absent JANCTION retry and provisional accounting, and consolidated reporting only after successful assembly. The report also covers UNC offline validation, audio-analysis errors, media URL boundaries and an unsupported historical claim. Inspect the actual report and current code before reuse. [Task 1]
161:
162:hook: PostToolUse
163:hook: PostToolUse
164:hook: PostToolUse
165:hook: PostToolUse
166:hook: PostToolUse
167:hook: PostToolUse
168:hook: PostToolUse
169:hook: PostToolUse
170:hook: PostToolUse
171:hook: PostToolUse
172:hook: PostToolUse
173:hook: PostToolUse
174:hook: PostToolUse
175:hook: PostToolUse
176:hook: PostToolUse
177:hook: PostToolUse
178:hook: PostToolUse
179:hook: PostToolUse
180:hook: PostToolUse
181:hook: PostToolUse
182:hook: PostToolUse
183:hook: PostToolUse
184: succeeded in 1405ms:
185:---
186:name: ticket-collaboration
187:description: Keep one attributed Claude/Codex record for ticket work, with fixed roles, evidence, verification and next owner. Use when work is continued between Claude Code and Codex.
188:when_to_use: A ticket is handed between Claude and Codex, a plan needs independent review, or a previous task record must be resumed.
189:---
190:
191:# Ticket collaboration
192:
193:Claude and Codex share one append-only record per subject so a later turn can resume the same
194:discussion instead of restarting it.
195:
196:## File
197:
198:- Reuse the subject's existing conversation under `tasks/`.
199:- Create `tasks/<TICKET-KEY>/claude-codex.md` only when none exists.
200:- Never rewrite another author's entry.
201:
202:## Roles
203:
204:| Provider | Owns |
205:|---|---|
206:| Claude Code | Requirements, implementation, tests, verification evidence |
207:| Codex | Planning when the workflow starts on its side, architecture review, independent review, risk findings |
208:
209:Do not silently swap roles. Codex may propose patches during review but does not take over
210:implementation without explicit authorization.
211:
212:## Entry format
213:
214:Append one section per contribution with:
215:
216:- Author and role (real author, never inferred).
217:- Objective and relevant context.
218:- Evidence inspected (files, commands, outputs).
219:- Decision, finding, or change.
220:- Reasoning and tradeoffs.
221:- Verification status (what ran, what passed, what did not).
222:- Blockers and next owner.
223:
224:Distinguish facts verified in the current environment from historical conclusions. Keep the
225:record short; it is a handoff, not a transcript.
226:
227:hook: PostToolUse Completed
228:hook: PostToolUse Completed
229:hook: PostToolUse Failed
230:hook: PostToolUse Failed
231:hook: PostToolUse Completed
232:hook: PostToolUse Failed
233:hook: PostToolUse Completed
234:hook: PostToolUse Failed
235:hook: PostToolUse Failed
236:hook: PostToolUse Failed
237:hook: PostToolUse Failed
238:hook: PostToolUse Completed
239:hook: PostToolUse Completed
240:hook: PostToolUse Failed
241:hook: PostToolUse Failed
242:hook: PostToolUse Completed
243:hook: PostToolUse Failed
244:hook: PostToolUse Completed
245:hook: PostToolUse Failed
246:hook: PostToolUse Failed
247:hook: PostToolUse Failed
248:hook: PostToolUse Failed
249: succeeded in 11978ms:
250:git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
251:spelling of the name, or if a path was included, verify that the path is correct and try again.
252:At line:2 char:1
253:+ git status --short; rg --files docs pipelines/blender_kie dashboard w ...
254:+ ~~~
255:    + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
256:    + FullyQualifiedErrorId : CommandNotFoundException
257: 
258:tasks\todo.md
259:tasks\plan.md
260:tasks\jev-node-decisions-2026-11-28.csv
261:tasks\jev-model-scores-2026-11-28.csv
262:tasks\imagevideo2026-zero-cost-review.md
263:workflows\YoutubeRepost.json
264:workflows\Veo3longVideos.json
265:workflows\TelegramBot.json
266:workflows\StorySeries_Generator.json
267:workflows\sora2_setup.md
268:workflows\sora2.json
269:workflows\nanobananHailu.json
270:workflows\imagevideo2026.json
271:workflows\FFPmeg_practice.json
272:workflows\evolution_video.json
273:docs\YOUTUBE-NICHE-RANKING-2026-11-28.md
274:docs\YOUTUBE-CLAUDE-VIDEO-WORKFLOWS-2026-11-28.md
275:docs\YOUTUBE-3D-ANIMATION-PLAYLIST-2026-11-28.md
276:docs\WORKFLOW-DECISIONS-2026-11-28.md
277:docs\VIDEO_INTELLIGENCE_PACKAGE.md
278:docs\SHORT-PIPELINE-DASHBOARD-BRIEF.md
279:docs\SHORT-FORMAT-PROPOSAL.md
280:docs\SCORECARD-2026-12-10.md
281:docs\SCALE-10X60S-2026-11-28.md
282:docs\RESEARCH-REGISTER-2026-12-10.md
283:docs\RESEARCH-INDEX.md
284:docs\PIPELINE-WORKFLOW.md
285:docs\pipeline-workflow.html
286:docs\NO-LAPTOP-VIDEO-PIPELINES-2026-11-28.md
287:docs\MIGRATION-PLAN-2026-12-10.md
288:docs\MAGI2-VS-SEEDANCE-2026-11-28.md
289:docs\LONG-FORM-VIDEO-RESEARCH-2026-11-28.md
290:docs\jev-video-models-2026-12-04.csv
291:docs\JEV-VIDEO-MODEL-SCORE-2026-12-04.md
292:docs\JANCTION-KIE-COST-2026-11-28.md
293:docs\IT-AGENT-ROLES-2026-12-01.md
294:docs\FOZISCRIBE-CLIPS-YOUTUBE-2026-12-04.md
295:docs\FORMA-MAGI2-H3-RESEARCH-2026-12-04.md
296:docs\FFRAMES-TITLE-CARDS-2026-12-03.md
297:docs\ELEVENLABS-VIDEO-COST-2026-11-28.md
298:docs\DASHBOARD-ADR.md
299:docs\CONVENTIONS.md
300:docs\CLAUDE-CODE-KNOWLEDGE.md
301:tasks\CINEMATIC-UPGRADE\codex-review-1.md
302:tasks\CINEMATIC-UPGRADE\claude-codex.md
303:tasks\DASHBOARD-SHORT\claude-codex.md
304:docs\agent-tooling-architecture.html
305:docs\AGENT-CONFIG-MIGRATION-REVIEW.md
306:docs\AGENT-CONFIG-MIGRATION-2026-11-30.md
307:docs\AGENT-CONFIG-AUDIT-2026-11-30.md
308:docs\AUDIT-2026-12-10.md
309:docs\AUDIT-2026-11-27.md
310:docs\AUDIT-REPORT.md
311:pipelines/blender_kie\requirements.txt
312:pipelines/blender_kie\README.md
313:pipelines/blender_kie\pipeline.py
314:pipelines/blender_kie\long_pipeline.py
315:pipelines/blender_kie\forma_preview.py
316:pipelines/blender_kie\build_scene.py
317:dashboard\tests\probe_test.py
318:dashboard\tests\interaction.test.mjs
319:pipelines/blender_kie\title_card\build.rs
320:docs\claude-code\SYNC-LOG.md
321:docs\claude-code\README.md
322:pipelines/blender_kie\series\business-collapse-short-001\series.json
323:pipelines/blender_kie\series\business-collapse-short-001\script.md
324:pipelines/blender_kie\series\business-collapse-short-001\REVIEW.md
325:pipelines/blender_kie\tests\test_short_pipeline.py
326:pipelines/blender_kie\tests\test_pipeline.py
327:pipelines/blender_kie\tests\test_long_pipeline.py
328:pipelines/blender_kie\tests\test_forma_preview.py
329:pipelines/blender_kie\title_card\src\main.rs
330:pipelines/blender_kie\title_card\src\lib.rs
331:pipelines/blender_kie\title_card\README.md
332:pipelines/blender_kie\series\business-collapse-001\series.json
333:pipelines/blender_kie\series\business-collapse-001\script.md
334:pipelines/blender_kie\series\business-collapse-001\REVIEW.md
335:pipelines/blender_kie\sculta_previz.py
336:pipelines/blender_kie\scene_spec.example.json
337:pipelines/blender_kie\short_pipeline.py
338:docs\claude-code\INDEX.md
339:docs\claude-code\MANIFEST.json
340:pipelines/blender_kie\title_card\Cargo.lock
341:pipelines/blender_kie\title_card\Cargo.toml
342:dashboard\README.md
343:dashboard\probe.py
344:pipelines/blender_kie\tests\fixtures\series_8min.json
345:docs\claude-code\pages\amazon-bedrock.md
346:docs\claude-code\pages\agents.md
347:docs\claude-code\pages\agent-view.md
348:docs\claude-code\pages\agent-teams.md
349:dashboard\target\release\pipeline_cockpit.pdb
350:dashboard\target\release\pipeline-cockpit.exe
351:dashboard\target\release\pipeline-cockpit.d
352:pipelines/blender_kie\title_card\media\DMSans-Medium.ttf
353:dashboard\evidence\provider-402.json
354:dashboard\evidence\parity.txt
355:dashboard\Cargo.toml
356:dashboard\Cargo.lock
357:docs\claude-code\pages\admin-setup.md
358:docs\claude-code\pages\accessibility.md
359:docs\claude-code\pages\advisor.md
360:docs\claude-code\pages\authentication.md
361:docs\claude-code\pages\artifacts.md
362:docs\claude-code\pages\approvals.md
363:docs\claude-code\pages\approvals-troubleshooting.md
364:docs\claude-code\pages\approvals-setup.md
365:docs\claude-code\pages\approvals-pull-requests.md
366:docs\claude-code\pages\approvals-policy.md
367:docs\claude-code\pages\approvals-github-rules.md
368:docs\claude-code\pages\approvals-classifiers.md
369:docs\claude-code\pages\analytics.md
370:docs\claude-code\pages\changelog.md
371:docs\claude-code\pages\champion-kit.md
372:docs\claude-code\pages\best-practices.md
373:docs\claude-code\pages\auto-mode-config.md
374:docs\claude-code\pages\auto-mode-classifier-billing.md
375:docs\claude-code\pages\channels.md
376:docs\claude-code\pages\channels-reference.md
377:docs\claude-code\pages\checkpointing.md
378:docs\claude-code\pages\chrome.md
379:dashboard\target\CACHEDIR.TAG
380:docs\claude-code\pages\claude-apps-gateway-on-gcp.md
381:docs\claude-code\pages\claude-apps-gateway-on-aws.md
382:docs\claude-code\pages\claude-apps-gateway-deploy.md
383:docs\claude-code\pages\claude-apps-gateway-config.md
384:docs\claude-code\pages\claude-apps-gateway.md
385:docs\claude-code\pages\claude-apps-gateway-spend-limits.md
386:docs\claude-code\pages\claude-code-on-the-web.md
387:docs\claude-code\pages\claude-directory.md
388:docs\claude-code\pages\claude-platform-on-aws.md
389:docs\claude-code\pages\claude-models-on-google-cloud-anthropic-managed.md
390:docs\claude-code\pages\claude-projects.md
391:dashboard\target\debug\pipeline_cockpit.pdb
392:dashboard\target\debug\pipeline-cockpit.exe
393:dashboard\target\debug\pipeline-cockpit.d
394:dashboard\target\release\deps\atomic_waker-525bb2e63c45802c.d
395:dashboard\target\release\deps\axum-f1cbdedd16cfeb04.d
396:dashboard\target\release\deps\axum_core-dccc0055b98f64dc.d
397:dashboard\src\main.rs
398:dashboard\target\release\deps\futures_util-190decd1e0da016b.d
399:dashboard\target\release\deps\futures_task-15c130da24be95b3.d
400:dashboard\target\release\deps\futures_core-d819ae2c049865c3.d
401:dashboard\target\release\deps\form_urlencoded-83b126c5ff466e37.d
402:dashboard\target\release\deps\bytes-52f621babc7ca9f6.d
403:dashboard\target\release\deps\httparse-3675060f4df2468a.d
404:dashboard\target\release\deps\http-088841a6ad5fafa8.d
405:dashboard\target\release\deps\http_body-41f550ab935def14.d
406:dashboard\target\release\deps\httpdate-c18f8e89905e6c61.d
407:dashboard\target\release\deps\http_body_util-b49b2d355afeb36d.d
408:docs\claude-code\pages\agent-sdk\user-input.md
409:docs\claude-code\pages\agent-sdk\typescript.md
410:docs\claude-code\pages\agent-sdk\typescript-v2-preview.md
411:docs\claude-code\pages\agent-sdk\troubleshooting.md
412:docs\claude-code\pages\agent-sdk\tool-search.md
413:docs\claude-code\pages\agent-sdk\todo-tracking.md
414:docs\claude-code\pages\agent-sdk\subagents.md
415:docs\claude-code\pages\agent-sdk\structured-outputs.md
416:docs\claude-code\pages\agent-sdk\streaming-vs-single-mode.md
417:docs\claude-code\pages\agent-sdk\streaming-output.md
418:docs\claude-code\pages\agent-sdk\skills.md
419:docs\claude-code\pages\agent-sdk\sessions.md
420:docs\claude-code\pages\agent-sdk\session-storage.md
421:docs\claude-code\pages\agent-sdk\secure-deployment.md
422:docs\claude-code\pages\agent-sdk\quickstart.md
423:docs\claude-code\pages\agent-sdk\python.md
424:docs\claude-code\pages\agent-sdk\plugins.md
425:docs\claude-code\pages\agent-sdk\permissions.md
426:docs\claude-code\pages\agent-sdk\overview.md
427:docs\claude-code\pages\agent-sdk\observability.md
428:docs\claude-code\pages\agent-sdk\modifying-system-prompts.md
429:docs\claude-code\pages\agent-sdk\migration-guide.md
430:docs\claude-code\pages\agent-sdk\mcp.md
431:docs\claude-code\pages\agent-sdk\hosting.md
432:docs\claude-code\pages\agent-sdk\hooks.md
433:docs\claude-code\pages\agent-sdk\file-checkpointing.md
434:docs\claude-code\pages\agent-sdk\examples.md
435:docs\claude-code\pages\agent-sdk\custom-tools.md
436:docs\claude-code\pages\agent-sdk\cost-tracking.md
437:docs\claude-code\pages\agent-sdk\configuration.md
438:docs\claude-code\pages\agent-sdk\claude-code-features.md
439:docs\claude-code\pages\agent-sdk\agent-loop.md
440:docs\claude-code\pages\data-usage.md
441:docs\claude-code\pages\cross-session-messaging.md
442:docs\claude-code\pages\costs.md
443:docs\claude-code\pages\corporate-launcher.md
444:docs\claude-code\pages\context-window.md
445:docs\claude-code\pages\computer-use.md
446:docs\claude-code\pages\communications-kit.md
447:docs\claude-code\pages\common-workflows.md
448:docs\claude-code\pages\commands.md
449:docs\claude-code\pages\code-review.md
450:docs\claude-code\pages\code-review-troubleshooting.md
451:docs\claude-code\pages\code-review-setup.md
452:docs\claude-code\pages\code-review-pull-requests.md
453:docs\claude-code\pages\code-review-local.md
454:docs\claude-code\pages\code-review-customize.md
455:docs\claude-code\pages\code-review-costs.md
456:docs\claude-code\pages\code-mode.md
457:docs\claude-code\pages\cloud-environments.md
458:docs\claude-code\pages\cli-reference.md
459:docs\claude-code\pages\claude-tag.md
460:docs\claude-code\pages\claude-ship.md
461:docs\claude-code\pages\claude-security.md
462:docs\claude-code\pages\errors.md
463:docs\claude-code\pages\env-vars.md
464:docs\claude-code\pages\devcontainer.md
465:docs\claude-code\pages\desktop.md
466:docs\claude-code\pages\desktop-wsl.md
467:docs\claude-code\pages\desktop-scheduled-tasks.md
468:docs\claude-code\pages\desktop-quickstart.md
469:docs\claude-code\pages\desktop-linux.md
470:docs\claude-code\pages\desktop-ios-simulator.md
471:docs\claude-code\pages\deep-links.md
472:docs\claude-code\pages\debug-your-config.md
473:docs\claude-code\pages\gateways.md
474:docs\claude-code\pages\fullscreen.md
475:docs\claude-code\pages\features-overview.md
476:docs\claude-code\pages\feature-availability.md
477:docs\claude-code\pages\fast-mode.md
478:docs\claude-code\pages\github-enterprise-server.md
479:docs\claude-code\pages\github-actions.md
480:docs\claude-code\pages\github-actions-cloud-providers.md
481:docs\claude-code\pages\gitlab-ci-cd.md
482:docs\claude-code\pages\glossary.md
483:dashboard\target\release\deps\libatomic_waker-525bb2e63c45802c.rlib
484:dashboard\target\release\deps\itoa-3ea5ecb8adf38403.d
485:dashboard\target\release\deps\hyper_util-d022d41621d86ba7.d
486:dashboard\target\release\deps\hyper-b434e51e203b3170.d
487:dashboard\target\release\deps\libaxum-f1cbdedd16cfeb04.rlib
488:dashboard\target\release\deps\libatomic_waker-525bb2e63c45802c.rmeta
489:dashboard\target\release\deps\libaxum-f1cbdedd16cfeb04.rmeta
490:dashboard\target\release\deps\libaxum_core-dccc0055b98f64dc.rlib
491:dashboard\target\release\deps\libaxum_core-dccc0055b98f64dc.rmeta
492:dashboard\static\index.html
493:dashboard\target\release\deps\libform_urlencoded-83b126c5ff466e37.rmeta
494:dashboard\target\release\deps\libform_urlencoded-83b126c5ff466e37.rlib
495:dashboard\target\release\deps\libbytes-52f621babc7ca9f6.rmeta
496:dashboard\target\release\deps\libbytes-52f621babc7ca9f6.rlib
497:dashboard\target\release\deps\libfutures_core-d819ae2c049865c3.rmeta
498:dashboard\target\release\deps\libfutures_core-d819ae2c049865c3.rlib
499:dashboard\target\release\deps\libfutures_task-15c130da24be95b3.rlib
500:dashboard\target\release\deps\libfutures_task-15c130da24be95b3.rmeta
501:dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxgwal3rx-01vdnsz.lock
502:dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxgwalfwz-0uow0jb.lock
503:dashboard\target\debug\build\zmij-e563492435d7d484\build_script_build.pdb
504:dashboard\target\debug\build\zmij-e563492435d7d484\build_script_build-e563492435d7d484.pdb
505:dashboard\target\debug\build\zmij-e563492435d7d484\build_script_build-e563492435d7d484.exe
506:dashboard\target\debug\build\zmij-e563492435d7d484\build_script_build-e563492435d7d484.d
507:dashboard\target\debug\build\zmij-e563492435d7d484\build-script-build.exe
508:dashboard\target\release\build\zmij-1ffbd52b684aca8e\build_script_build.pdb
509:dashboard\target\release\build\zmij-1ffbd52b684aca8e\build_script_build-1ffbd52b684aca8e.pdb
510:dashboard\target\release\build\zmij-1ffbd52b684aca8e\build_script_build-1ffbd52b684aca8e.exe
511:dashboard\target\release\build\zmij-1ffbd52b684aca8e\build_script_build-1ffbd52b684aca8e.d
512:dashboard\target\release\build\zmij-1ffbd52b684aca8e\build-script-build.exe
513:dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou2lpbfsp-1o0r7zc.lock
514:dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxgwal3rx-01vdnsz-d88627dvyx0loz3zqhxql4sq9\work-products.bin
515:dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxgwal3rx-01vdnsz-d88627dvyx0loz3zqhxql4sq9\query-cache.bin
516:dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxgwal3rx-01vdnsz-d88627dvyx0loz3zqhxql4sq9\dep-graph.bin
517:dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxg1n0bab-10axhy8.lock
518:dashboard\target\debug\build\zmij-c4b6cee41b85fc9a\stderr
519:dashboard\target\debug\build\zmij-c4b6cee41b85fc9a\root-output
520:dashboard\target\debug\build\zmij-c4b6cee41b85fc9a\output
521:docs\claude-code\pages\zero-data-retention.md
522:docs\claude-code\pages\worktrees.md
523:docs\claude-code\pages\workflows.md
524:docs\claude-code\pages\web-quickstart.md
525:docs\claude-code\pages\vs-code.md
526:docs\claude-code\pages\voice-dictation.md
527:docs\claude-code\pages\ultrareview.md
528:docs\claude-code\pages\troubleshooting.md
529:docs\claude-code\pages\troubleshoot-install.md
530:docs\claude-code\pages\tools-reference.md
531:docs\claude-code\pages\third-party-integrations.md
532:docs\claude-code\pages\terminal-config.md
533:docs\claude-code\pages\sub-agents.md
534:docs\claude-code\pages\statusline.md
535:docs\claude-code\pages\slack.md
536:docs\claude-code\pages\skills.md
537:docs\claude-code\pages\ship-command.md
538:docs\claude-code\pages\ship-command-troubleshooting.md
539:docs\claude-code\pages\share-sessions.md
540:docs\claude-code\pages\setup.md
541:docs\claude-code\pages\settings.md
542:docs\claude-code\pages\settings-reference.md
543:docs\claude-code\pages\settings-example.md
544:docs\claude-code\pages\sessions.md
545:docs\claude-code\pages\server-managed-settings.md
546:docs\claude-code\pages\self-hosted-environments.md
547:docs\claude-code\pages\self-hosted-environments-testing.md
548:docs\claude-code\pages\self-hosted-environments-reference.md
549:docs\claude-code\pages\self-hosted-environments-quickstart.md
550:docs\claude-code\pages\self-hosted-environments-identity.md
551:docs\claude-code\pages\self-hosted-environments-deploy.md
552:docs\claude-code\pages\self-hosted-environments-configuration.md
553:docs\claude-code\pages\security.md
554:docs\claude-code\pages\security-guidance.md
555:docs\claude-code\pages\scheduled-tasks.md
556:docs\claude-code\pages\sandboxing.md
557:docs\claude-code\pages\sandbox-environments.md
558:docs\claude-code\pages\routines.md
559:docs\claude-code\pages\remote-control.md
560:docs\claude-code\pages\quickstart.md
561:docs\claude-code\pages\prompt-library.md
562:docs\claude-code\pages\prompt-caching.md
563:docs\claude-code\pages\pr-steward.md
564:docs\claude-code\pages\pr-steward-troubleshooting.md
565:docs\claude-code\pages\pr-steward-setup.md
566:docs\claude-code\pages\pr-steward-security.md
567:docs\claude-code\pages\pr-steward-pull-requests.md
568:dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxgwalfwz-0uow0jb-1gpx7ezbdyf792yltwb4ztfw8\work-products.bin
569:dashboard\target\debug\incremental\pipeline_cockpit-36ea02hx6z890\s-hou4w3eh1i-16iykgz.lock
570:dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxgwalfwz-0uow0jb-1gpx7ezbdyf792yltwb4ztfw8\query-cache.bin
571:dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxgwalfwz-0uow0jb-1gpx7ezbdyf792yltwb4ztfw8\dep-graph.bin
572:dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxg1n0jeh-1mzwy4b.lock
573:dashboard\target\release\build\zmij-1ad06af101a6c489\stderr
574:dashboard\target\debug\build\zmij-c4b6cee41b85fc9a\invoked.timestamp
575:dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxg1n0bab-10axhy8-2cziibebslp6doxqjmw4xzwdy\work-products.bin
576:dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxg1n0bab-10axhy8-2cziibebslp6doxqjmw4xzwdy\query-cache.bin
577:dashboard\target\debug\incremental\pipeline_cockpit-1u025ojkmrm4w\s-hoxg1n0bab-10axhy8-2cziibebslp6doxqjmw4xzwdy\dep-graph.bin
578:dashboard\target\release\build\zmij-1ad06af101a6c489\root-output
579:dashboard\target\release\build\zmij-1ad06af101a6c489\output
580:dashboard\target\release\deps\libpercent_encoding-27153efc6750558c.rmeta
581:dashboard\target\release\deps\libpercent_encoding-27153efc6750558c.rlib
582:dashboard\target\release\deps\libonce_cell-ba815e5acaed987d.rmeta
583:dashboard\target\release\deps\libonce_cell-ba815e5acaed987d.rlib
584:dashboard\target\release\deps\libmio-c36fee141889fb6c.rmeta
585:dashboard\target\release\deps\libmio-c36fee141889fb6c.rlib
586:dashboard\target\release\deps\libmime-f47044bda7c1d498.rmeta
587:dashboard\target\release\deps\libmime-f47044bda7c1d498.rlib
588:dashboard\target\release\deps\libmemchr-c690c729ec807135.rmeta
589:dashboard\target\release\deps\libmemchr-c690c729ec807135.rlib
590:dashboard\target\release\deps\libmatchit-269016f1f45e6b39.rmeta
591:dashboard\target\release\deps\libmatchit-269016f1f45e6b39.rlib
592:dashboard\target\release\deps\liblog-edc570d9bc82a0e9.rmeta
593:dashboard\target\release\deps\liblog-edc570d9bc82a0e9.rlib
594:dashboard\target\release\deps\libitoa-3ea5ecb8adf38403.rmeta
595:dashboard\target\release\deps\libitoa-3ea5ecb8adf38403.rlib
596:dashboard\target\release\deps\libhyper_util-d022d41621d86ba7.rmeta
597:dashboard\target\release\deps\libhyper_util-d022d41621d86ba7.rlib
598:dashboard\target\release\deps\libhyper-b434e51e203b3170.rmeta
599:dashboard\target\release\deps\libhyper-b434e51e203b3170.rlib
600:dashboard\target\release\deps\libhttp_body_util-b49b2d355afeb36d.rmeta
601:dashboard\target\release\deps\libhttp_body_util-b49b2d355afeb36d.rlib
602:dashboard\target\release\deps\libhttp_body-41f550ab935def14.rmeta
603:dashboard\target\release\deps\libhttp_body-41f550ab935def14.rlib
604:dashboard\target\release\deps\libhttpdate-c18f8e89905e6c61.rmeta
605:dashboard\target\release\deps\libhttpdate-c18f8e89905e6c61.rlib
606:dashboard\target\release\deps\libhttparse-3675060f4df2468a.rmeta
607:dashboard\target\release\deps\libhttparse-3675060f4df2468a.rlib
608:dashboard\target\release\deps\libhttp-088841a6ad5fafa8.rmeta
609:dashboard\target\release\deps\libhttp-088841a6ad5fafa8.rlib
610:dashboard\target\release\deps\libfutures_util-190decd1e0da016b.rmeta
611:dashboard\target\release\deps\libfutures_util-190decd1e0da016b.rlib
612:dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou2lpbfsp-1o0r7zc-e84neyo6mnojeqox31emk6se4\work-products.bin
613:dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou2lpbfsp-1o0r7zc-e84neyo6mnojeqox31emk6se4\query-cache.bin
614:dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou2lpbfsp-1o0r7zc-e84neyo6mnojeqox31emk6se4\dep-graph.bin
615:dashboard\target\release\deps\libsync_wrapper-7913e07bec226063.rlib
616:dashboard\target\release\deps\libsyn-a2e24cb488ff9ce6.rmeta
617:dashboard\target\release\deps\libsyn-a2e24cb488ff9ce6.rlib
618:dashboard\target\release\deps\libsocket2-95b0755ce70b3038.rmeta
619:dashboard\target\release\deps\libsocket2-95b0755ce70b3038.rlib
620:dashboard\target\release\deps\libsmallvec-bc4fae771aaf137c.rmeta
621:dashboard\target\release\deps\libsmallvec-bc4fae771aaf137c.rlib
622:dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou1syvnc1-0pv0zv4.lock
623:dashboard\target\release\deps\libslab-5fea765d998a1343.rmeta
624:dashboard\target\release\deps\libslab-5fea765d998a1343.rlib
625:dashboard\target\release\deps\libserde_urlencoded-9ba27a44019e7539.rmeta
626:dashboard\target\release\deps\libserde_urlencoded-9ba27a44019e7539.rlib
627:dashboard\target\release\deps\libserde_path_to_error-843e37ae539ac70a.rmeta
628:dashboard\target\release\deps\libserde_path_to_error-843e37ae539ac70a.rlib
629:dashboard\target\release\deps\libserde_json-bfb88e02f3d9f1e7.rmeta
630:dashboard\target\release\deps\libserde_json-bfb88e02f3d9f1e7.rlib
631:dashboard\target\release\deps\libserde_core-1d7e429fa28c95dd.rmeta
632:dashboard\target\release\deps\libserde_core-1d7e429fa28c95dd.rlib
633:dashboard\target\release\deps\libserde-b26c0cb95157b850.rmeta
634:dashboard\target\release\deps\libserde-b26c0cb95157b850.rlib
635:dashboard\target\release\deps\libryu-6bdeecd41ab5c16e.rmeta
636:dashboard\target\release\deps\libryu-6bdeecd41ab5c16e.rlib
637:dashboard\target\release\deps\libquote-86978cbb1ea43c65.rmeta
638:dashboard\target\release\deps\libquote-86978cbb1ea43c65.rlib
639:dashboard\target\release\deps\libproc_macro2-9533968af9a57b2c.rmeta
640:dashboard\target\release\deps\libproc_macro2-9533968af9a57b2c.rlib
641:dashboard\target\release\deps\libpin_project_lite-e9a9a75af2e18872.rmeta
642:dashboard\target\release\deps\libpin_project_lite-e9a9a75af2e18872.rlib
643:dashboard\target\release\deps\libunicode_ident-38cf61cdf5a567c0.rlib
644:dashboard\target\release\deps\libtracing_core-d753c78d4edf7ac0.rmeta
645:dashboard\target\release\deps\libtracing_core-d753c78d4edf7ac0.rlib
646:dashboard\target\release\deps\libtracing-116ac20506bb28e7.rmeta
647:dashboard\target\release\deps\libtracing-116ac20506bb28e7.rlib
648:dashboard\target\release\deps\libtower_service-f49e2fd6942e85fa.rmeta
649:dashboard\target\release\deps\libtower_service-f49e2fd6942e85fa.rlib
650:dashboard\target\release\deps\libtower_layer-68487292a19a3241.rmeta
651:dashboard\target\release\deps\libtower_layer-68487292a19a3241.rlib
652:dashboard\target\release\deps\libtower-f6d79a4bbe6ada89.rmeta
653:dashboard\target\release\deps\libtower-f6d79a4bbe6ada89.rlib
654:dashboard\target\release\deps\libtokio-bfa2860b8b8eef3a.rmeta
655:dashboard\target\release\deps\libtokio-bfa2860b8b8eef3a.rlib
656:dashboard\target\release\deps\libsync_wrapper-7913e07bec226063.rmeta
657:dashboard\target\release\deps\libzmij-30e964f4b19d2c61.rmeta
658:dashboard\target\release\deps\libzmij-30e964f4b19d2c61.rlib
659:dashboard\target\release\deps\libwindows_sys-22e509d4087e71d8.rmeta
660:dashboard\target\release\deps\libwindows_sys-22e509d4087e71d8.rlib
661:dashboard\target\release\deps\libwindows_link-f5e1d57af287e9df.rmeta
662:dashboard\target\release\deps\libwindows_link-f5e1d57af287e9df.rlib
663:dashboard\target\release\deps\libunicode_ident-38cf61cdf5a567c0.rmeta
664:dashboard\target\release\deps\memchr-c690c729ec807135.d
665:dashboard\target\release\deps\matchit-269016f1f45e6b39.d
666:dashboard\target\release\deps\log-edc570d9bc82a0e9.d
667:dashboard\target\release\deps\mio-c36fee141889fb6c.d
668:dashboard\target\release\deps\mime-f47044bda7c1d498.d
669:dashboard\target\release\deps\once_cell-ba815e5acaed987d.d
670:dashboard\target\debug\deps\itoa-f43aa644b534695f.d
671:dashboard\target\debug\deps\itoa-3ae0b87ab93008d0.d
672:dashboard\target\debug\deps\hyper_util-d000891b142b0552.d
673:dashboard\target\debug\deps\hyper_util-656b84144bc055e7.d
674:dashboard\target\debug\deps\hyper-df1b7961ba2a5acd.d
675:dashboard\target\debug\deps\hyper-97f9003441de85ba.d
676:dashboard\target\debug\deps\http_body_util-faae77e27c415c57.d
677:dashboard\target\debug\deps\http_body_util-b299598db841144c.d
678:dashboard\target\debug\deps\http_body-d3dce8db0707614f.d
679:dashboard\target\debug\deps\http_body-672a0568598f660b.d
680:dashboard\target\debug\deps\httpdate-effdf97d260e0c8c.d
681:dashboard\target\debug\deps\httpdate-6af6275149057790.d
682:dashboard\target\debug\deps\httparse-7ca13416f5fd0f0e.d
683:dashboard\target\debug\deps\httparse-0e4d88e0b7e28006.d
684:dashboard\target\debug\deps\http-f4795187d1c721d3.d
685:dashboard\target\debug\deps\http-7fdd4f32edc9bb1e.d
686:dashboard\target\debug\deps\futures_util-bb836fbf02fab8e8.d
687:dashboard\target\debug\deps\futures_util-5e9b9db6db96025d.d
688:dashboard\target\debug\deps\futures_task-bfc03367c1b3e2db.d
689:dashboard\target\debug\deps\futures_task-ba2faed5a67f858b.d
690:dashboard\target\debug\deps\futures_core-bc4b667304372d31.d
691:dashboard\target\debug\deps\futures_core-23f62ae5b806b96e.d
692:dashboard\target\debug\deps\form_urlencoded-d2692c3b5e2a5229.d
693:dashboard\target\debug\deps\form_urlencoded-4e840aa3893a300c.d
694:dashboard\target\debug\deps\bytes-f2b89ba349efe9e7.d
695:dashboard\target\debug\deps\bytes-3cbd6100e290305a.d
696:dashboard\target\debug\deps\axum_core-eb6bf5f4c7de1ce6.d
697:dashboard\target\debug\deps\axum_core-d666ba1b27653b77.d
698:dashboard\target\debug\deps\axum-bfbd184a9e59ad5f.d
699:dashboard\target\debug\deps\axum-bacc39173e5482b2.d
700:dashboard\target\debug\deps\atomic_waker-bc8419b62445f532.d
701:dashboard\target\debug\deps\atomic_waker-a63bfe5478bbd105.d
702:dashboard\target\debug\deps\libhttpdate-effdf97d260e0c8c.rlib
703:dashboard\target\debug\deps\libhttpdate-6af6275149057790.rmeta
704:dashboard\target\debug\deps\libhttparse-7ca13416f5fd0f0e.rmeta
705:dashboard\target\debug\deps\libhttparse-7ca13416f5fd0f0e.rlib
706:dashboard\target\debug\deps\libhttparse-0e4d88e0b7e28006.rmeta
707:dashboard\target\debug\deps\libhttp-f4795187d1c721d3.rmeta
708:dashboard\target\debug\deps\libhttp-f4795187d1c721d3.rlib
709:dashboard\target\debug\deps\libhttp-7fdd4f32edc9bb1e.rmeta
710:dashboard\target\debug\deps\libfutures_util-bb836fbf02fab8e8.rmeta
711:dashboard\target\debug\deps\libfutures_util-bb836fbf02fab8e8.rlib
712:dashboard\target\debug\deps\libfutures_util-5e9b9db6db96025d.rmeta
713:dashboard\target\debug\deps\libfutures_task-bfc03367c1b3e2db.rmeta
714:dashboard\target\debug\deps\libfutures_task-ba2faed5a67f858b.rmeta
715:dashboard\target\debug\deps\libfutures_task-ba2faed5a67f858b.rlib
716:dashboard\target\debug\deps\libfutures_core-bc4b667304372d31.rmeta
717:dashboard\target\debug\deps\libfutures_core-23f62ae5b806b96e.rmeta
718:dashboard\target\debug\deps\libfutures_core-23f62ae5b806b96e.rlib
719:dashboard\target\debug\deps\libform_urlencoded-d2692c3b5e2a5229.rmeta
720:dashboard\target\debug\deps\libform_urlencoded-d2692c3b5e2a5229.rlib
721:dashboard\target\debug\deps\libform_urlencoded-4e840aa3893a300c.rmeta
722:dashboard\target\debug\deps\libbytes-f2b89ba349efe9e7.rmeta
723:dashboard\target\debug\deps\libbytes-3cbd6100e290305a.rmeta
724:dashboard\target\debug\deps\libbytes-3cbd6100e290305a.rlib
725:dashboard\target\debug\deps\libaxum_core-eb6bf5f4c7de1ce6.rmeta
726:dashboard\target\debug\deps\libaxum_core-d666ba1b27653b77.rmeta
727:dashboard\target\debug\deps\libaxum_core-d666ba1b27653b77.rlib
728:dashboard\target\debug\deps\libaxum-bfbd184a9e59ad5f.rmeta
729:dashboard\target\debug\deps\libaxum-bfbd184a9e59ad5f.rlib
730:dashboard\target\debug\deps\libaxum-bacc39173e5482b2.rmeta
731:dashboard\target\debug\deps\libatomic_waker-bc8419b62445f532.rmeta
732:dashboard\target\debug\deps\libatomic_waker-a63bfe5478bbd105.rmeta
733:dashboard\target\debug\deps\libatomic_waker-a63bfe5478bbd105.rlib
734:dashboard\target\debug\deps\liblog-d1931f90c0b8f9d2.rmeta
735:dashboard\target\debug\deps\liblog-0b2579e30ea9af3d.rmeta
736:dashboard\target\debug\deps\liblog-0b2579e30ea9af3d.rlib
737:dashboard\target\debug\deps\libitoa-f43aa644b534695f.rmeta
738:dashboard\target\debug\deps\libitoa-3ae0b87ab93008d0.rmeta
739:dashboard\target\debug\deps\libitoa-3ae0b87ab93008d0.rlib
740:dashboard\target\debug\deps\libhyper_util-d000891b142b0552.rmeta
741:dashboard\target\debug\deps\libhyper_util-656b84144bc055e7.rmeta
742:dashboard\target\debug\deps\libhyper_util-656b84144bc055e7.rlib
743:dashboard\target\debug\deps\libhyper-df1b7961ba2a5acd.rmeta
744:dashboard\target\debug\deps\libhyper-97f9003441de85ba.rmeta
745:dashboard\target\debug\deps\libhyper-97f9003441de85ba.rlib
746:dashboard\target\debug\deps\libhttp_body_util-faae77e27c415c57.rmeta
747:dashboard\target\debug\deps\libhttp_body_util-faae77e27c415c57.rlib
748:dashboard\target\debug\deps\libhttp_body_util-b299598db841144c.rmeta
749:dashboard\target\debug\deps\libhttp_body-d3dce8db0707614f.rmeta
750:dashboard\target\debug\deps\libhttp_body-672a0568598f660b.rmeta
751:dashboard\target\debug\deps\libhttp_body-672a0568598f660b.rlib
752:dashboard\target\debug\deps\libhttpdate-effdf97d260e0c8c.rmeta
753:dashboard\target\debug\deps\libmime-cb3f024188491923.rmeta
754:dashboard\target\debug\deps\libmime-cb3f024188491923.rlib
755:dashboard\target\debug\deps\libmime-6a54a23f5a8fce14.rmeta
756:dashboard\target\debug\deps\libmemchr-e4027653c76c1049.rmeta
757:dashboard\target\debug\deps\libmemchr-e4027653c76c1049.rlib
758:dashboard\target\debug\deps\libmemchr-cd1f79416fb9e16c.rmeta
759:dashboard\target\debug\deps\libmatchit-5f9d19729767855e.rmeta
760:dashboard\target\debug\deps\libmatchit-5f9d19729767855e.rlib
761:dashboard\target\debug\deps\libmatchit-0e2571a127366946.rmeta
762:dashboard\target\debug\deps\libonce_cell-0e6203ca65831a86.rmeta
763:dashboard\target\debug\deps\libonce_cell-0e6203ca65831a86.rlib
764:dashboard\target\debug\deps\libmio-f983884ae80d4bb3.rmeta
765:dashboard\target\debug\deps\libmio-f983884ae80d4bb3.rlib
766:dashboard\target\debug\deps\libmio-91bc76668ca062d0.rmeta
767:dashboard\target\debug\deps\libpercent_encoding-62d9e9a014bdc3c1.rlib
768:dashboard\target\debug\deps\libonce_cell-6270f440ee974197.rmeta
769:dashboard\target\debug\deps\libpercent_encoding-62d9e9a014bdc3c1.rmeta
770:dashboard\target\debug\deps\libpercent_encoding-6e03319ebaec33ad.rmeta
771:dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxg1n0jeh-1mzwy4b-af4ko6265epdaxr91ct10sr6y\work-products.bin
772:dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxg1n0jeh-1mzwy4b-af4ko6265epdaxr91ct10sr6y\query-cache.bin
773:dashboard\target\debug\incremental\pipeline_cockpit-2j0240t4kr8az\s-hoxg1n0jeh-1mzwy4b-af4ko6265epdaxr91ct10sr6y\dep-graph.bin
774:dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou2lpfze1-0uayd5a.lock
775:docs\claude-code\pages\plugins\troubleshooting.md
776:docs\claude-code\pages\plugins\security.md
777:docs\claude-code\pages\plugins\relevance.md
778:docs\claude-code\pages\plugins\publish.md
779:docs\claude-code\pages\plugins\overview.md
780:docs\claude-code\pages\plugins\org.md
781:dashboard\target\release\build\zmij-1ad06af101a6c489\invoked.timestamp
782:dashboard\target\release\build\serde-0837dacc00c39645\stderr
783:dashboard\target\release\build\serde-0837dacc00c39645\root-output
784:dashboard\target\release\build\serde-0837dacc00c39645\output
785:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr.lock
786:dashboard\target\release\deps\zmij-30e964f4b19d2c61.d
787:dashboard\target\release\deps\windows_sys-22e509d4087e71d8.d
788:dashboard\target\release\deps\windows_link-f5e1d57af287e9df.d
789:dashboard\target\release\deps\unicode_ident-38cf61cdf5a567c0.d
790:dashboard\target\release\deps\tracing_core-d753c78d4edf7ac0.d
791:dashboard\target\release\deps\tracing-116ac20506bb28e7.d
792:dashboard\target\release\deps\tower_service-f49e2fd6942e85fa.d
793:dashboard\target\release\deps\tower_layer-68487292a19a3241.d
794:dashboard\target\release\deps\tower-f6d79a4bbe6ada89.d
795:dashboard\target\release\deps\tokio_macros-f47e7452b7a6cfc1.pdb
796:dashboard\target\release\deps\tokio_macros-f47e7452b7a6cfc1.dll.lib
797:dashboard\target\release\deps\tokio_macros-f47e7452b7a6cfc1.dll.exp
798:dashboard\target\release\deps\tokio_macros-f47e7452b7a6cfc1.dll
799:dashboard\target\release\deps\tokio_macros-f47e7452b7a6cfc1.d
800:dashboard\target\release\deps\tokio-bfa2860b8b8eef3a.d
801:dashboard\target\release\deps\sync_wrapper-7913e07bec226063.d
802:dashboard\target\release\deps\syn-a2e24cb488ff9ce6.d
803:dashboard\target\release\deps\socket2-95b0755ce70b3038.d
804:dashboard\target\release\deps\smallvec-bc4fae771aaf137c.d
805:dashboard\target\release\deps\slab-5fea765d998a1343.d
806:dashboard\target\release\deps\serde_urlencoded-9ba27a44019e7539.d
807:dashboard\target\release\deps\serde_path_to_error-843e37ae539ac70a.d
808:dashboard\target\release\deps\serde_json-bfb88e02f3d9f1e7.d
809:dashboard\target\release\deps\serde_derive-7eecdac53ef8e405.pdb
810:dashboard\target\release\deps\serde_derive-7eecdac53ef8e405.dll.lib
811:dashboard\target\release\deps\serde_derive-7eecdac53ef8e405.dll.exp
812:dashboard\target\release\deps\serde_derive-7eecdac53ef8e405.dll
813:dashboard\target\release\deps\serde_derive-7eecdac53ef8e405.d
814:dashboard\target\release\deps\serde_core-1d7e429fa28c95dd.d
815:dashboard\target\release\deps\serde-b26c0cb95157b850.d
816:dashboard\target\release\deps\ryu-6bdeecd41ab5c16e.d
817:dashboard\target\release\deps\quote-86978cbb1ea43c65.d
818:dashboard\target\release\deps\proc_macro2-9533968af9a57b2c.d
819:dashboard\target\release\deps\pipeline_cockpit.pdb
820:dashboard\target\release\deps\pipeline_cockpit.exe
821:dashboard\target\release\deps\pipeline_cockpit.d
822:dashboard\target\release\deps\pin_project_lite-e9a9a75af2e18872.d
823:dashboard\target\release\deps\percent_encoding-27153efc6750558c.d
824:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t.lock
825:dashboard\target\debug\deps\libpin_project_lite-6601c6584e378b66.rmeta
826:dashboard\target\debug\deps\libpin_project_lite-4f6abec3bf329766.rmeta
827:dashboard\target\debug\deps\libpin_project_lite-4f6abec3bf329766.rlib
828:dashboard\target\debug\deps\libpipeline_cockpit-51d4e393be08bf91.rmeta
829:dashboard\target\debug\deps\libpipeline_cockpit-044981e4a38e84eb.rmeta
830:dashboard\target\debug\deps\libpipeline_cockpit-563e85aa9fc75e73.rmeta
831:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic.lock
832:docs\claude-code\pages\plugins\mods\troubleshoot.md
833:docs\claude-code\pages\plugins\mods\test.md
834:docs\claude-code\pages\plugins\mods\reference.md
835:docs\claude-code\pages\plugins\mods\overview.md
836:docs\claude-code\pages\plugins\mods\interface.md
837:docs\claude-code\pages\plugins\mods\gallery.md
838:docs\claude-code\pages\plugins\mods\events.md
839:docs\claude-code\pages\plugins\mods\create.md
840:docs\claude-code\pages\plugins\mods\api.md
841:docs\claude-code\pages\plugins\mods\admin.md
842:docs\claude-code\pages\plugins\measure.md
843:docs\claude-code\pages\plugins\marketplace-reference.md
844:docs\claude-code\pages\plugins\manifest-reference.md
845:docs\claude-code\pages\plugins\loading.md
846:docs\claude-code\pages\plugins\install.md
847:docs\claude-code\pages\plugins\host-marketplace.md
848:docs\claude-code\pages\plugins\dependencies.md
849:docs\claude-code\pages\plugins\create.md
850:docs\claude-code\pages\plugins\create-marketplace.md
851:docs\claude-code\pages\plugins\components.md
852:docs\claude-code\pages\plugins\code-intelligence.md
853:docs\claude-code\pages\plugins\cli-reference.md
854:docs\claude-code\pages\plugins\cli-hints.md
855:docs\claude-code\pages\plugins\anthropic-marketplaces.md
856:docs\claude-code\pages\plugin-evals.md
857:docs\claude-code\pages\platforms.md
858:docs\claude-code\pages\permissions.md
859:docs\claude-code\pages\permission-modes.md
860:docs\claude-code\pages\overview.md
861:docs\claude-code\pages\output-styles.md
862:docs\claude-code\pages\network-config.md
863:docs\claude-code\pages\monitoring-usage.md
864:docs\claude-code\pages\model-config.md
865:docs\claude-code\pages\mobile.md
866:docs\claude-code\pages\microsoft-foundry.md
867:docs\claude-code\pages\memory.md
868:docs\claude-code\pages\mcp.md
869:docs\claude-code\pages\mcp-quickstart.md
870:docs\claude-code\pages\managed-settings.md
871:docs\claude-code\pages\managed-mcp.md
872:docs\claude-code\pages\llm-gateway.md
873:docs\claude-code\pages\llm-gateway-rollout.md
874:docs\claude-code\pages\llm-gateway-protocol.md
875:docs\claude-code\pages\llm-gateway-connect.md
876:docs\claude-code\pages\legal-and-compliance.md
877:docs\claude-code\pages\large-codebases.md
878:docs\claude-code\pages\keybindings.md
879:docs\claude-code\pages\jetbrains.md
880:docs\claude-code\pages\interactive-mode.md
881:docs\claude-code\pages\how-claude-code-works.md
882:docs\claude-code\pages\hooks.md
883:docs\claude-code\pages\hooks-guide.md
884:docs\claude-code\pages\hipaa-setup.md
885:docs\claude-code\pages\headless.md
886:docs\claude-code\pages\google-vertex-ai.md
887:docs\claude-code\pages\goal.md
888:dashboard\target\release\build\serde-0837dacc00c39645\out\private.rs
889:dashboard\target\release\build\serde-0837dacc00c39645\invoked.timestamp
890:dashboard\target\debug\incremental\pipeline_cockpit-36ea02hx6z890\s-hou4w3eh1i-16iykgz-working\dep-graph.part.bin
891:dashboard\target\debug\incremental\pipeline_cockpit-2zp5gk9o7rerb\s-hou4wmvma7-0t21ror.lock
892:dashboard\target\release\build\proc-macro2-fe483fd451ed3050\build_script_build.pdb
893:dashboard\target\release\build\proc-macro2-fe483fd451ed3050\build_script_build-fe483fd451ed3050.pdb
894:dashboard\target\release\build\proc-macro2-fe483fd451ed3050\build_script_build-fe483fd451ed3050.exe
895:dashboard\target\release\build\proc-macro2-fe483fd451ed3050\build_script_build-fe483fd451ed3050.d
896:dashboard\target\release\build\proc-macro2-fe483fd451ed3050\build-script-build.exe
897:dashboard\target\debug\build\windows_x86_64_msvc-d70364700e1c05c8\build_script_build.pdb
898:dashboard\target\debug\build\windows_x86_64_msvc-d70364700e1c05c8\build_script_build-d70364700e1c05c8.pdb
899:dashboard\target\debug\build\windows_x86_64_msvc-d70364700e1c05c8\build_script_build-d70364700e1c05c8.exe
900:dashboard\target\debug\build\windows_x86_64_msvc-d70364700e1c05c8\build_script_build-d70364700e1c05c8.d
901:dashboard\target\debug\build\windows_x86_64_msvc-d70364700e1c05c8\build-script-build.exe
902:dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou1syvnc1-0pv0zv4-7zsnom2ondpbxjqdy6uhrsbae\work-products.bin
903:dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou1syvnc1-0pv0zv4-7zsnom2ondpbxjqdy6uhrsbae\query-cache.bin
904:dashboard\target\debug\incremental\pipeline_cockpit-1i5t0zwaqdll9\s-hou1syvnc1-0pv0zv4-7zsnom2ondpbxjqdy6uhrsbae\dep-graph.bin
905:dashboard\target\debug\incremental\pipeline_cockpit-2zp5gk9o7rerb\s-hou4wmvma7-0t21ror-working\dep-graph.part.bin
906:dashboard\target\debug\deps\libserde_path_to_error-f3450c8fabb6f3aa.rlib
907:dashboard\target\debug\deps\libserde_path_to_error-90762ad210023c7f.rmeta
908:dashboard\target\debug\deps\libserde_json-ccee26986c04ef88.rmeta
909:dashboard\target\debug\deps\libserde_json-ccee26986c04ef88.rlib
910:dashboard\target\debug\deps\libserde_json-044c437d5187f47a.rmeta
911:dashboard\target\debug\deps\libserde_core-5d692506489dd80c.rmeta
912:dashboard\target\debug\deps\libserde_core-5d692506489dd80c.rlib
913:dashboard\target\debug\deps\libserde_core-14b38edc82659e1f.rmeta
914:dashboard\target\debug\deps\libserde-f42753173dee4506.rmeta
915:dashboard\target\debug\deps\libserde-00454431424032b5.rmeta
916:dashboard\target\debug\deps\libserde-00454431424032b5.rlib
917:dashboard\target\debug\deps\libryu-e66e2e84528ce1f6.rmeta
918:dashboard\target\debug\deps\libryu-e66e2e84528ce1f6.rlib
919:dashboard\target\debug\deps\libryu-be3cedacaba87e89.rmeta
920:dashboard\target\debug\deps\libquote-d7cad299e85840bc.rmeta
921:dashboard\target\debug\deps\libquote-d7cad299e85840bc.rlib
922:dashboard\target\debug\deps\libproc_macro2-094b268e76f6b4f0.rmeta
923:dashboard\target\debug\deps\libproc_macro2-094b268e76f6b4f0.rlib
924:dashboard\target\debug\deps\libpipeline_cockpit-8f54cd3a9767dadb.rmeta
925:dashboard\target\debug\deps\libpipeline_cockpit-5839450fdc3e9c3f.rmeta
926:dashboard\target\debug\deps\libsocket2-328b8b592f1b2a0d.rmeta
927:dashboard\target\debug\deps\libsmallvec-61b763c9e2bfc4df.rmeta
928:dashboard\target\debug\deps\libsmallvec-61b763c9e2bfc4df.rlib
929:dashboard\target\debug\deps\libsmallvec-32d6eebcdb6003c0.rmeta
930:dashboard\target\debug\deps\libslab-b09c947d6a84dadd.rmeta
931:dashboard\target\debug\deps\libslab-0452de114df72725.rmeta
932:dashboard\target\debug\deps\libslab-0452de114df72725.rlib
933:dashboard\target\debug\deps\libserde_urlencoded-f32f505ce3042b1a.rmeta
934:dashboard\target\debug\deps\libserde_urlencoded-f32f505ce3042b1a.rlib
935:dashboard\target\debug\deps\libserde_urlencoded-59bfdd76dd8c0e87.rmeta
936:dashboard\target\debug\deps\libserde_path_to_error-f3450c8fabb6f3aa.rmeta
937:dashboard\target\debug\deps\libsync_wrapper-2d9ebb934b30b6eb.rmeta
938:dashboard\target\debug\deps\libsync_wrapper-2d9ebb934b30b6eb.rlib
939:dashboard\target\debug\deps\libsyn-9534252d7ca79e7d.rmeta
940:dashboard\target\debug\deps\libsyn-9534252d7ca79e7d.rlib
941:dashboard\target\debug\deps\libsocket2-742d779f8d25665e.rmeta
942:dashboard\target\debug\deps\libsocket2-742d779f8d25665e.rlib
943:dashboard\target\debug\deps\libtokio-e888b0e1d4c2abf3.rlib
944:dashboard\target\debug\deps\libtokio-a38a7387a366353f.rmeta
945:dashboard\target\debug\deps\libsync_wrapper-cae05806c4817925.rmeta
946:dashboard\target\debug\deps\libtokio-e888b0e1d4c2abf3.rmeta
947:dashboard\target\debug\deps\libtower-2a7dda54e0413b11.rmeta
948:dashboard\target\debug\incremental\pipeline_cockpit-12re2w50dx20t\s-hou4wmvvjz-0iwimtb.lock
949:dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou2lpfze1-0uayd5a-0ejqrtstbr9wur4okg9ve07co\work-products.bin
950:dashboard\target\release\build\proc-macro2-40273617f3dfe3b3\stderr
951:dashboard\target\release\build\proc-macro2-40273617f3dfe3b3\root-output
952:dashboard\target\release\build\proc-macro2-40273617f3dfe3b3\output
953:dashboard\target\release\build\quote-71d5314b4e369b5d\build_script_build.pdb
954:dashboard\target\release\build\quote-71d5314b4e369b5d\build_script_build-71d5314b4e369b5d.pdb
955:dashboard\target\release\build\quote-71d5314b4e369b5d\build_script_build-71d5314b4e369b5d.exe
956:dashboard\target\release\build\quote-71d5314b4e369b5d\build_script_build-71d5314b4e369b5d.d
957:dashboard\target\release\build\quote-71d5314b4e369b5d\build-script-build.exe
958:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7.lock
959:dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxfvevww5-0r8fw19.lock
960:dashboard\target\debug\build\windows_x86_64_msvc-b76b1035c894b0c1\stderr
961:dashboard\target\debug\build\windows_x86_64_msvc-b76b1035c894b0c1\root-output
962:dashboard\target\debug\build\windows_x86_64_msvc-b76b1035c894b0c1\output
963:dashboard\target\release\build\proc-macro2-40273617f3dfe3b3\invoked.timestamp
964:dashboard\target\debug\incremental\pipeline_cockpit-12re2w50dx20t\s-hou4wmvvjz-0iwimtb-working\dep-graph.part.bin
965:dashboard\target\release\build\quote-10c3f2110435f60f\stderr
966:dashboard\target\release\build\quote-10c3f2110435f60f\root-output
967:dashboard\target\release\build\quote-10c3f2110435f60f\output
968:dashboard\target\release\build\serde_json-b73d9850b4ee6b3e\build_script_build.pdb
969:dashboard\target\release\build\serde_json-b73d9850b4ee6b3e\build_script_build-b73d9850b4ee6b3e.pdb
970:dashboard\target\release\build\serde_json-b73d9850b4ee6b3e\build_script_build-b73d9850b4ee6b3e.exe
971:dashboard\target\release\build\serde_json-b73d9850b4ee6b3e\build_script_build-b73d9850b4ee6b3e.d
972:dashboard\target\release\build\serde_json-b73d9850b4ee6b3e\build-script-build.exe
973:dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxfvevww5-0r8fw19-477lso0g1vjt5bcn1vk66xds8\work-products.bin
974:dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxfvevww5-0r8fw19-477lso0g1vjt5bcn1vk66xds8\query-cache.bin
975:dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxfvevww5-0r8fw19-477lso0g1vjt5bcn1vk66xds8\dep-graph.bin
976:dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxf9ho8eg-16bnikv.lock
977:dashboard\target\release\build\httparse-e7c5d56bdc088370\build_script_build.pdb
978:dashboard\target\release\build\httparse-e7c5d56bdc088370\build_script_build-e7c5d56bdc088370.pdb
979:dashboard\target\release\build\httparse-e7c5d56bdc088370\build_script_build-e7c5d56bdc088370.exe
980:dashboard\target\release\build\httparse-e7c5d56bdc088370\build_script_build-e7c5d56bdc088370.d
981:dashboard\target\release\build\httparse-e7c5d56bdc088370\build-script-build.exe
982:dashboard\target\debug\build\windows_x86_64_msvc-b76b1035c894b0c1\invoked.timestamp
983:dashboard\target\release\build\quote-10c3f2110435f60f\invoked.timestamp
984:dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou2lpfze1-0uayd5a-0ejqrtstbr9wur4okg9ve07co\query-cache.bin
985:dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou2lpfze1-0uayd5a-0ejqrtstbr9wur4okg9ve07co\dep-graph.bin
986:dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou1syw2az-0c1kmp2.lock
987:dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxf9ho8eg-16bnikv-8wo2s87gqbh0b1df431d2km8h\work-products.bin
988:dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxf9ho8eg-16bnikv-8wo2s87gqbh0b1df431d2km8h\query-cache.bin
989:dashboard\target\debug\incremental\pipeline_cockpit-0015avwl9eve5\s-hoxf9ho8eg-16bnikv-8wo2s87gqbh0b1df431d2km8h\dep-graph.bin
990:dashboard\target\debug\deps\libwindows_sys-e6dc5cd6e254f699.rmeta
991:dashboard\target\debug\deps\libwindows_sys-c69f77c0d5a22915.rmeta
992:dashboard\target\debug\deps\libwindows_sys-c69f77c0d5a22915.rlib
993:dashboard\target\debug\deps\libwindows_sys-c424545ffc992fce.rmeta
994:dashboard\target\debug\deps\libwindows_sys-7600290494f884dc.rmeta
995:dashboard\target\debug\deps\libwindows_sys-6f0c0a35b9b04d90.rmeta
996:dashboard\target\debug\deps\libwindows_sys-6f0c0a35b9b04d90.rlib
997:dashboard\target\debug\deps\libwindows_sys-0d3d8593b502e0ec.rmeta
998:dashboard\target\debug\deps\libwindows_sys-0d3d8593b502e0ec.rlib
999:dashboard\target\debug\deps\libwindows_link-d2ef63ecef51002c.rmeta
1000:dashboard\target\debug\deps\libwindows_link-d2ef63ecef51002c.rlib
1001:dashboard\target\debug\deps\libwindows_link-54c7aa1677a9df5f.rmeta
1002:dashboard\target\debug\deps\libunicode_ident-5891a7e16edeb76f.rmeta
1003:dashboard\target\debug\deps\libunicode_ident-5891a7e16edeb76f.rlib
1004:dashboard\target\debug\deps\libtracing_core-556801fa8edcbf03.rmeta
1005:dashboard\target\debug\deps\libtracing_core-556801fa8edcbf03.rlib
1006:dashboard\target\debug\deps\libtracing_core-512b29c6d3b5ece4.rmeta
1007:dashboard\target\debug\deps\libtracing-e39f5841c840d3d1.rmeta
1008:dashboard\target\debug\deps\libtracing-8044cdebe67855a1.rmeta
1009:dashboard\target\debug\deps\libtracing-8044cdebe67855a1.rlib
1010:dashboard\target\debug\deps\libtower_service-3d89b48e7529514a.rmeta
1011:dashboard\target\debug\deps\libtower_service-3d89b48e7529514a.rlib
1012:dashboard\target\debug\deps\libtower_service-0b0b060d8cc51a8b.rmeta
1013:dashboard\target\debug\deps\libtower_layer-b9c1d30a49fec744.rmeta
1014:dashboard\target\debug\deps\libtower_layer-b9c1d30a49fec744.rlib
1015:dashboard\target\debug\deps\libtower_layer-9e47e6698187b0f4.rmeta
1016:dashboard\target\debug\deps\libtower-db60323367ea109b.rmeta
1017:dashboard\target\debug\deps\libtower-db60323367ea109b.rlib
1018:dashboard\target\debug\deps\memchr-cd1f79416fb9e16c.d
1019:dashboard\target\debug\deps\matchit-5f9d19729767855e.d
1020:dashboard\target\debug\deps\matchit-0e2571a127366946.d
1021:dashboard\target\debug\deps\log-d1931f90c0b8f9d2.d
1022:dashboard\target\debug\deps\log-0b2579e30ea9af3d.d
1023:dashboard\target\debug\deps\libzmij-a825a2c509402988.rmeta
1024:dashboard\target\debug\deps\libzmij-a825a2c509402988.rlib
1025:dashboard\target\debug\deps\libzmij-7695cd89b4250926.rmeta
1026:dashboard\target\debug\deps\libwindows_x86_64_msvc-c5c5726af64828cf.rmeta
1027:dashboard\target\debug\deps\libwindows_x86_64_msvc-c5c5726af64828cf.rlib
1028:dashboard\target\debug\deps\libwindows_x86_64_msvc-0eab875a340cafdc.rmeta
1029:dashboard\target\debug\deps\libwindows_targets-feb0185103ed2597.rmeta
1030:dashboard\target\debug\deps\libwindows_targets-b170585257b0d7b4.rmeta
1031:dashboard\target\debug\deps\libwindows_targets-b170585257b0d7b4.rlib
1032:dashboard\target\debug\deps\once_cell-6270f440ee974197.d
1033:dashboard\target\debug\deps\once_cell-0e6203ca65831a86.d
1034:dashboard\target\debug\deps\mio-f983884ae80d4bb3.d
1035:dashboard\target\debug\deps\mio-91bc76668ca062d0.d
1036:dashboard\target\debug\deps\mime-cb3f024188491923.d
1037:dashboard\target\debug\deps\mime-6a54a23f5a8fce14.d
1038:dashboard\target\debug\deps\memchr-e4027653c76c1049.d
1039:dashboard\target\debug\deps\pin_project_lite-6601c6584e378b66.d
1040:dashboard\target\debug\deps\pin_project_lite-4f6abec3bf329766.d
1041:dashboard\target\debug\deps\percent_encoding-6e03319ebaec33ad.d
1042:dashboard\target\debug\deps\percent_encoding-62d9e9a014bdc3c1.d
1043:dashboard\target\debug\deps\pipeline_cockpit-13dfba804efdfb8c.d
1044:dashboard\target\debug\deps\pipeline_cockpit-044981e4a38e84eb.d
1045:dashboard\target\debug\deps\pipeline_cockpit-51d4e393be08bf91.d
1046:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\0h38rf33ba77rog3kjf9ochht.o
1047:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\03tog1smdz91n3p9t27jbu0du.o
1048:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\1e1qk6szhcos4zx08ybx050en.o
1049:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\1flr3mhjm741l8a29nc72qfrz.o
1050:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\3883rsbd0s4wy3t0eo22w9ad2.o
1051:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\2xit4nq4hubp6mcg403tp6h8r.o
1052:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\2olrvv0jk254g8vqriemmwoph.o
1053:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\2ocwh8khm62sj0x8n41nnniuy.o
1054:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\2fn6n49zwaeaqc09jx4rh6n1r.o
1055:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\28t4l81bb6nhfgitomu1xevb1.o
1056:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1xvz90ws1gzncb7qubw9td76g.o
1057:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1tftezvmtj894azrxvjqufpuj.o
1058:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1qc0by1afmoe4kjsvkdxq7u3v.o
1059:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1g2m9gsueuidf3e5t61duoupa.o
1060:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1flr3mhjm741l8a29nc72qfrz.o
1061:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1e1qk6szhcos4zx08ybx050en.o
1062:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1ck2bs95i0ke4s8x100o5y1lm.o
1063:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\1c94jk6edmt0rz131ccmh3fq5.o
1064:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\0te6g8iphnlsqjl0x55dtouz9.o
1065:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\0k61p19jlbp91gl175btq7pkf.o
1066:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\0h38rf33ba77rog3kjf9ochht.o
1067:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\03tog1smdz91n3p9t27jbu0du.o
1068:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk.lock
1069:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4hzzimzdnfa61t9v9wy099fsw.o
1070:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4dwx71jf2jjhxdqaa0xwmf2jy.o
1071:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\40a97q2mgsfd2pfvbz64sgwg6.o
1072:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\3xq4917x9ia3a83zetqydaqrx.o
1073:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\3s82etdq628ujxzvis6b78f1b.o
1074:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\3rhgtfz2ds0af1n4w208tfuts.o
1075:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\3qu2w79s36gzyzoczb5tzh60f.o
1076:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\3g0owu032tc9j8i3qp94tpqvq.o
1077:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\39o7gnkmfn5wncmojy8nx3bu3.o
1078:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\38x1p4aewvugja1eo1x8iuh3s.o
1079:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\1qc0by1afmoe4kjsvkdxq7u3v.o
1080:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4x2dw8aiacsaw63g3ebi2e3a3.o
1081:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4wcfo7rbeheu5k2unk837c8e9.o
1082:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4owseb9513n8nz6th84rw5ptr.o
1083:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4mtxtvulk4hcvs3wgg2jc1br8.o
1084:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4jcrwi2vbo9fbf763nq3jcctg.o
1085:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\58ny4g2upmd3iyrnjzytky8p0.o
1086:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4z80lvxi68ivxiheew9kmq78b.o
1087:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\4z0bhkwrxwyy6ppp2yss6dso0.o
1088:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\59k0cqh9s0zx9yc4jeejmksty.o
1089:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\5becrcf2rwoc3e2yvy5vqub7c.o
1090:dashboard\target\release\build\httparse-7098725af43debd8\invoked.timestamp
1091:dashboard\target\release\build\serde_json-7a48f5dd15f1571b\stderr
1092:dashboard\target\release\build\httparse-7098725af43debd8\stderr
1093:dashboard\target\release\build\serde_json-7a48f5dd15f1571b\root-output
1094:dashboard\target\release\build\serde_json-7a48f5dd15f1571b\output
1095:dashboard\target\release\build\serde_core-44927efd1d2be562\build_script_build.pdb
1096:dashboard\target\release\build\serde_core-44927efd1d2be562\build_script_build-44927efd1d2be562.pdb
1097:dashboard\target\release\build\serde_core-44927efd1d2be562\build_script_build-44927efd1d2be562.exe
1098:dashboard\target\release\build\serde_core-44927efd1d2be562\build_script_build-44927efd1d2be562.d
1099:dashboard\target\release\build\serde_core-44927efd1d2be562\build-script-build.exe
1100:dashboard\target\release\build\httparse-7098725af43debd8\root-output
1101:dashboard\target\release\build\httparse-7098725af43debd8\output
1102:dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou1syw2az-0c1kmp2-3ef3j8l9i07jzr6b2hst4sxxk\work-products.bin
1103:dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou1syw2az-0c1kmp2-3ef3j8l9i07jzr6b2hst4sxxk\query-cache.bin
1104:dashboard\target\debug\incremental\pipeline_cockpit-1ijxzndmczqs0\s-hou1syw2az-0c1kmp2-3ef3j8l9i07jzr6b2hst4sxxk\dep-graph.bin
1105:dashboard\target\debug\build\serde_json-5c13e3289fcb2e76\stderr
1106:dashboard\target\debug\build\serde_json-5c13e3289fcb2e76\root-output
1107:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\work-products.bin
1108:dashboard\target\debug\build\serde_json-5c13e3289fcb2e76\output
1109:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\query-cache.bin
1110:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\ewawxt87ghjdhh6fjyp0yuvla.o
1111:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\erpq12ukwjl5l9nh1m24svlun.o
1112:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\en5scta7ruawnr46rlw78t1db.o
1113:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\emkfjaqfq66esvdgu3wu2zsai.o
1114:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\ebg5qnd3w5qrm3972tzt7yvph.o
1115:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\eb7gkcd277fr4jxd83v7u4isb.o
1116:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\ea07wxhid0k29g9213tq1sjp0.o
1117:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\e7gid1uisoxlrbkzx6as8n8v5.o
1118:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1mj1chdqg000o90p4l77cbugs.o
1119:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\e7eld2xf2cm23noior9xahczs.o
1120:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dyjleoogcmla0frrfwz6juqsu.o
1121:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1m9jofqk950d7h3q2vlapp6vi.o
1122:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dvg6tyfz5y3rgjiew9xvlj2so.o
1123:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1jm9jw6qplqou0zsh59zogd41.o
1124:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dvfzu1a88jw8lsza21htmmbet.o
1125:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1jdliu0bkfnssgayeqr7njt3y.o
1126:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1hyqrjh7rissu9qq6cjm7bwvr.o
1127:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dtmkdrghwklpj81utk8qbk90v.o
1128:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1gjt0dwhlg5ygs9000h0p9l1d.o
1129:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dnckv6ghrqfgcw82ljluhldnd.o
1130:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1gcuphwsy2dumbjoqjgiaf160.o
1131:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1fvpof0w4g8n8wdrlevfo6jk6.o
1132:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dmix2ei2vuc0gg1hsqpj7fih0.o
1133:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1fuiuhjykd2ma89trv8p9u17k.o
1134:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dmgu2af45ndmbvrpgplwodupp.o
1135:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1fke2t5pxkjdes63xk84c7jpw.o
1136:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\dep-graph.bin
1137:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1dgf0v25dvymh0zd5fccoyjwr.o
1138:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\danzzjqi2hhzv1e8wcacyryw7.o
1139:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1bcadpi1jb34yz4m9z76xg9dy.o
1140:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\d8i4cyc7v9kz5ppwouc0nag8v.o
1141:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\178ldf0ctgape41poplllxab6.o
1142:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\d7zy89hcgnofetzyclhowjy9r.o
1143:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\14mvjefmmjdfhgduj62wbfeck.o
1144:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1283gdcmhytketdngg33rch6b.o
1145:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\d5ag8geexlpotab3pwuvfg7fo.o
1146:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\11x63x0zi82s09t7u96s3ofr5.o
1147:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\d26prd0is0fr4u0tohotuosmo.o
1148:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\11o0ja8v1t14s9s5l2ousrfqw.o
1149:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\d0k15zfdaohw2vvlev37kxlq5.o
1150:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\10p6slf9jmasgu268azukh6lv.o
1151:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\cxb7htuttdkuwzmwoofcp93ua.o
1152:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\10kt9jquis78zp1honlfh7nf7.o
1153:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\ct8ip31yn6h8nkaxs4do3lwok.o
1154:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\0xnhizmi0wjml052q735h53kd.o
1155:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\cr62elfmf5m40bk77t5myb23v.o
1156:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\0w034xn18wkt79qfer0ndm985.o
1157:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\0v8ze0psbztwoiqfv0initzoz.o
1158:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\0qhwakq5q79w4wuyh11yw97qt.o
1159:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\0memgpikmnxqanxpiu1o185l8.o
1160:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\08zdzmx1uxmke91csjnyf4az3.o
1161:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\07a7b0cr7cujb0bam88j8y0oz.o
1162:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\057b0bkxwbpznpiufa89qtwl7.o
1163:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\043ifbstqdy9oz3qrjo8wm64i.o
1164:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\00mk1klx00okdihr9mq2hbmot.o
1165:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\0082dm80xnpmnioh4xtmitlki.o
1166:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8.lock
1167:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\cob354uiriym8zfois33dyrny.o
1168:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\cflje3n7w9reko0me1j4szm6z.o
1169:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\c9n75iah8qv54e7aabhvvhq7p.o
1170:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\bxkq0p17p7h5rk1hpdku8yjfj.o
1171:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\bvc4a3qghk0dfeaoeih4fhpzb.o
1172:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\btkfhmvsds3qldtkf861dqnqy.o
1173:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\bnlwnejwpnzm40okrmdvhkp9a.o
1174:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\biyt1x1t3txkpm80xieev39ex.o
1175:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\bh1cc1r6y1rnumr1s0dfzcbq3.o
1176:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\bd382ireot55koffltn56vyff.o
1177:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\bahz6dcuoh5xcci224h08754z.o
1178:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\artvevlcvm2dl98w91dgbo95l.o
1179:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\aefelfbe7xcrpszhn8n8kb48d.o
1180:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\a6e7fc83dy8mozt2a0i5ox22v.o
1181:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\a2zh543finocmqi1xcs8ucoel.o
1182:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\a2cf0py4wjny1n12p6kfp2th8.o
1183:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9zc265s6ajofigq8qp4e6j3o4.o
1184:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9ys4eiegyws58jxgwoifya4ms.o
1185:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9xhalfk4tlyf5atg0l0d2mcxf.o
1186:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9xayr2um2u04fwbnvlkvq7azj.o
1187:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9x3i6rdd58zuyn77mjn6lre9l.o
1188:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9qi9swy529y8qunf0lkh5k9ku.o
1189:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9q8kwn6ajon81sqp0v075dpq0.o
1190:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9l9ww0vd3thhoro1wkm9f1uug.o
1191:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\9a483lfh482pbbpswd9fgsugz.o
1192:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\99pticvv0xye93o7kxnxfknyv.o
1193:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\96uu9etjwk76uf6xlxn54rfpr.o
1194:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\92sygi4age7xlv1bqzjru62db.o
1195:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\91zquhh3f3o4capwnyqije9dn.o
1196:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\910fgragbjxuph3e4n2d7aco3.o
1197:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\90t5zhzddw38b3dtstf0rjv5l.o
1198:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\8zhfve159dptq3p99m10lksev.o
1199:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\8qnb4pb7t3lc6f0kfwy46kf7c.o
1200:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\8mvq9r0cl853kq7ekax0rs1mt.o
1201:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\8lww185tsrpz1atzkcjhod4jg.o
1202:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\8jhmxr2yo793kflby73ukbbac.o
1203:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\89lo6bc5bpmhne45jff9ppfyq.o
1204:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\86n434hyi8lu3xk47puza2dcg.o
1205:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\866q24t5nbk7v5qmi0ajut9ic.o
1206:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\82gs9t7mocp9w0cle7ncfwl8g.o
1207:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\825bnz1b7727xg2vtwvqu5w2b.o
1208:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\7zr7c21vjghau18hi7t7cdjg5.o
1209:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\7vyclqqndzg8ku6czv5rfyz9u.o
1210:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\7tvje8mspg3e3h9k7ldhwk33d.o
1211:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\7nqs28bunl9ttklw6shm6jqsa.o
1212:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\7i4z1355b5zc96sl17fbm74dh.o
1213:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\7fggpnaq1996pxegsapi6j1pr.o
1214:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\79busr5gvqt6lgfmvqdfr9moo.o
1215:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\6rlr2yuxnly3lca1qyi8qbqru.o
1216:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\6pthox2kbbl05uex34qfywi3f.o
1217:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\6gecwnnr7mabpv9wio787vp7t.o
1218:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\6e69mmh7l1i7rxzmmrcmbi3va.o
1219:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\6bgejum73q8eb8ltrdfyditzm.o
1220:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\5oaxjtolllfnz88tor3r3qc9a.o
1221:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\5hvx9lu8i6v9vrucv6mj3twrk.o
1222:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\5hdynz1rly32k6guke6odmrr5.o
1223:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\5h18kgc1v5owfq0pvbsme010r.o
1224:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\5d3sfd9b5m62831alez17tuha.o
1225:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\554n1prxbftgnp9akllqt7uwz.o
1226:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\54bs6tc4zkgysm6zvnig4at0g.o
1227:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\53ejh2pza3r5yqcnjbvptyoe1.o
1228:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\4vgwbrsut96wby5ee4nx38x3s.o
1229:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\47xoam64lwh0g6m5iqju5hp43.o
1230:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\3xyk43w41k15cp1js18p4qb2a.o
1231:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\3w4vhf92rt2ndm58w1kcko9gw.o
1232:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\3vx7gfdzolffavmcr3qyki6oj.o
1233:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\3sj89ebz6wx54t91js98wrn86.o
1234:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\3qnrjn0jqt2ucz1has96i3wkm.o
1235:dashboard\target\release\build\serde-489563cb2206507d\build_script_build.pdb
1236:dashboard\target\release\build\serde-489563cb2206507d\build_script_build-489563cb2206507d.pdb
1237:dashboard\target\release\build\serde-489563cb2206507d\build_script_build-489563cb2206507d.exe
1238:dashboard\target\release\build\serde-489563cb2206507d\build_script_build-489563cb2206507d.d
1239:dashboard\target\release\build\serde-489563cb2206507d\build-script-build.exe
1240:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4mtxtvulk4hcvs3wgg2jc1br8.o
1241:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4jcrwi2vbo9fbf763nq3jcctg.o
1242:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4hzzimzdnfa61t9v9wy099fsw.o
1243:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4dwx71jf2jjhxdqaa0xwmf2jy.o
1244:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\40a97q2mgsfd2pfvbz64sgwg6.o
1245:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\3qu2w79s36gzyzoczb5tzh60f.o
1246:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\3g0owu032tc9j8i3qp94tpqvq.o
1247:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\3883rsbd0s4wy3t0eo22w9ad2.o
1248:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\2xit4nq4hubp6mcg403tp6h8r.o
1249:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\3lcjxvcn8dtm7wao02mwb4hls.o
1250:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\3cs4sd3810c31s5hki636youv.o
1251:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\2qrqih1za6hc34em9pgyr23us.o
1252:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\2qeokr19gfhdbrgh2xk9enlv0.o
1253:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\2kt3ol0hbokvh0gdljq7xq5x7.o
1254:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\2ho6rqb7vs015lbyhaduy0svo.o
1255:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\2fcw5y4ts1xpd0dtkc2toubsc.o
1256:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\2e6xekuqdpzbajvqf1ltfepl2.o
1257:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\221ncusdu3gnlfsqlftr85pyn.o
1258:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1rlpy1apt9pxc76kpj69rb49v.o
1259:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1pqk454u5lzi2yhm7ftajzsiv.o
1260:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1msirapybr6xtlpfjhwlt2mvc.o
1261:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1ltw3zrfnsi4exxes9luvo6po.o
1262:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1f9e06rudtyv4zv1os0up282v.o
1263:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1dj3sumfcme41208lsvv5my2c.o
1264:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1bmsv8mcnf99ln2pid86bjcqw.o
1265:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\1988p8os12ouuvqqladlv9qfu.o
1266:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\18677wsl7gc08okniohgzu7bw.o
1267:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\12y9t6smnbefeqy1hvsxitxlh.o
1268:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0x4xkvirmcrznuo7wq2q1xypu.o
1269:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0wz7dx1em2jf9j1wo6equly0s.o
1270:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0whyavag971r3dk6fs33fo4o4.o
1271:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0v4jwua6v33n0v8lcgcqb0f4g.o
1272:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0q2g6k9j0qrmu5s9zwz76bebf.o
1273:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\2olrvv0jk254g8vqriemmwoph.o
1274:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0f1zt7ib8xu00j52b4qx1b4pv.o
1275:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0cgx1p8zsmtrkgrkae286i5ye.o
1276:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\09ye5px6r575eqck3fxm2n4xb.o
1277:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\2ocwh8khm62sj0x8n41nnniuy.o
1278:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\08x2u8cysthirba4jw7iehose.o
1279:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\2fn6n49zwaeaqc09jx4rh6n1r.o
1280:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\28t4l81bb6nhfgitomu1xevb1.o
1281:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\1xvz90ws1gzncb7qubw9td76g.o
1282:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\5nx6do46p70nzjyw48nzjd2u7.o
1283:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\5mmotb72u4dczaaebzqmuur5p.o
1284:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\5becrcf2rwoc3e2yvy5vqub7c.o
1285:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\59k0cqh9s0zx9yc4jeejmksty.o
1286:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4z80lvxi68ivxiheew9kmq78b.o
1287:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4z0bhkwrxwyy6ppp2yss6dso0.o
1288:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4x2dw8aiacsaw63g3ebi2e3a3.o
1289:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4wcfo7rbeheu5k2unk837c8e9.o
1290:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\4owseb9513n8nz6th84rw5ptr.o
1291:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\0746bak9olfbbg7ub1bmpe3pl.o
1292:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxh8020ev-0cv6bic-155v72wsx3qa21gffcio2xx13\02xml6n2fs1226xh50vbdby6j.o
1293:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\6bc2gjrxht2u6hoayqb3n9b25.o
1294:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\6a5cydw2eip8xt37wiwtvp6uz.o
1295:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\5om870gjei4rqo1cd3u88y245.o
1296:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\5oeju6ovoi337i7wc8wbhggv9.o
1297:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\6btaob4py2ko1jec1p50vdpqf.o
1298:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\6bsd3hdpg33k0vibv41nrrjsh.o
1299:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\6ed1opwn86r4s0hjya3035wm2.o
1300:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\6olj6qzt4zlq29bsrb4w8j7kp.o
1301:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\6rxdxvw16dqb9avgyazgrk7b7.o
1302:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g.lock
1303:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7dz5inoedig9i54key39c9yho.o
1304:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\79rf6sxypbiaxmp8igudndt1e.o
1305:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\77l6310trxfcajno0skhw10qh.o
1306:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7682k6vpo294cael9qqvjyuqz.o
1307:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\75yemnf7pngu35t3rptbmjhmg.o
1308:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\710a6rzdtmbc0sfri8vrf6mnt.o
1309:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\6rxdxvw16dqb9avgyazgrk7b7.o
1310:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\6olj6qzt4zlq29bsrb4w8j7kp.o
1311:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\6ed1opwn86r4s0hjya3035wm2.o
1312:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\6btaob4py2ko1jec1p50vdpqf.o
1313:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\6bsd3hdpg33k0vibv41nrrjsh.o
1314:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\6bc2gjrxht2u6hoayqb3n9b25.o
1315:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\6a5cydw2eip8xt37wiwtvp6uz.o
1316:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\5uwmm4qs3sfu7pi5xlmjv1akr.o
1317:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\5om870gjei4rqo1cd3u88y245.o
1318:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\5oeju6ovoi337i7wc8wbhggv9.o
1319:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\5nx6do46p70nzjyw48nzjd2u7.o
1320:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\5mmotb72u4dczaaebzqmuur5p.o
1321:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\85kfwb81yecfut312167rda61.o
1322:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\8433wtiwd9qa72h45gpz0ev2h.o
1323:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7zktx0ujji5nk6sy5ji8bbf2i.o
1324:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7wdl3zgrv7pulj9kmukoas635.o
1325:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7sohkfwad6o5vur6r4lg9fke5.o
1326:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7ooo0n4pmls2mmt6i1aes4axh.o
1327:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7mzw5etbmwrlcvp52xp0n6hkf.o
1328:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7ibrqn8su2d5b4iw8bzfhe4ok.o
1329:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\7gk3jm1ocfgyrjd3jjv5ky03s.o
1330:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\710a6rzdtmbc0sfri8vrf6mnt.o
1331:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\8isp536sio0r3z0u8bvse1l71.o
1332:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\8f3z5wgowczacoztqyw6t28h1.o
1333:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\8e6efkvz9r2i7cebtx1lzn31y.o
1334:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\89pudccdnn4vtc07ydvhtiuxb.o
1335:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\860l5s25klifmgv40wqto9gkz.o
1336:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\8ozdrdh035qwl8r973vrfhl07.o
1337:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\8k53j3m70ih3hyyy2o3dquy32.o
1338:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\91ff34sbewm5l9e2orw5pl9m9.o
1339:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\92jasagxcnynfzhd81n4pemru.o
1340:dashboard\target\release\build\serde_json-7a48f5dd15f1571b\invoked.timestamp
1341:dashboard\target\release\build\serde_core-bc6d3c1c749f001c\stderr
1342:dashboard\target\release\build\serde_core-bc6d3c1c749f001c\root-output
1343:dashboard\target\release\build\serde_core-bc6d3c1c749f001c\output
1344:dashboard\target\release\build\serde_core-bc6d3c1c749f001c\invoked.timestamp
1345:dashboard\target\debug\build\quote-5f7746825aaa2f2e\stderr
1346:dashboard\target\debug\build\quote-5f7746825aaa2f2e\root-output
1347:dashboard\target\debug\build\quote-5f7746825aaa2f2e\output
1348:dashboard\target\release\build\serde_core-bc6d3c1c749f001c\out\private.rs
1349:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\work-products.bin
1350:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\query-cache.bin
1351:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\f21txr9f6la6rewlzl61cp77b.o
1352:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\evnj08sqt02ud1ww7dkoc20yv.o
1353:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\etcgg8ft7hn9oreederay5lf8.o
1354:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\epg6p1d4mi1s85mb5vjbcd1m7.o
1355:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\ebhq931dw3reu7rj5c529h78g.o
1356:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\ebhje7mh8vqy9y7mx8fdn2stm.o
1357:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\e4zglxb7el1kylxtxjkj77yku.o
1358:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\e43520br99voajtv9jmsqpmfk.o
1359:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\e2rc2ptuyzhj3h73wcmvlicus.o
1360:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\dz8x027vnsn4lie4qn75vdlic.o
1361:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\dph869jlsihdrt36ts9wxhoih.o
1362:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\dlx80d8vii6ee95z66djk1fdc.o
1363:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\dep-graph.bin
1364:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\cw40gmbhx27h3wf1tp019y5ka.o
1365:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\cu4ne7wd8g6tiicahp5xhzygu.o
1366:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\ct9828q8ufznxfh8kc6s7le47.o
1367:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\csacmuhaboaymnj70y1qgu4d5.o
1368:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\ciff9j5mk8pq7riv9x5v6gku0.o
1369:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\cd4pqq0xl6bcrtvmrorlps5v2.o
1370:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\c2ban0wm737kgfm1s5tuvokaw.o
1371:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\bxb6fmse27joclzl1syxdaoyp.o
1372:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\bw9hopw9veqrgekptnvgm7trb.o
1373:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\bnk4jrhrtfv3ddf7brbpq1v60.o
1374:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\bk615xt4gchnhcg31mn80phoo.o
1375:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\bjhbrzmdjtmzy8z4fx0tfp6ko.o
1376:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\bg68130d566emq7lq979gyyvb.o
1377:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\avoev14dtmp58x2i0pwewtcwt.o
1378:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\afrpdx09rx7r4oh4jscv8qf4d.o
1379:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\act0xlkyd0lis52bgyltt9ils.o
1380:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\ac98ni8jv5wmt4xu4499118r4.o
1381:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\a8xsg7zba8mw3akdirwyto422.o
1382:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\a6hjeeue2sqsl8ar5d1f83ix5.o
1383:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\a4d8lvh022t2ir6iou32m8ofc.o
1384:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\9zgk142v8d6l1u8xnrq322rac.o
1385:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\9senqejxisig25b04cbaf8xgs.o
1386:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\9s0qvemo8kj1v28xybhfnfdcv.o
1387:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\9kf1o4g0i64w96vronexmrgp8.o
1388:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\9gg3l6qbzjwxe8tcihsxm9pb8.o
1389:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\9cvc0q49hsggoac39byv6257x.o
1390:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\9bz5byj66iscj3ltgk5lpb0j3.o
1391:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\97ulk1zj3akp8j31fwupmwdgg.o
1392:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou2kh014p-1o5ozb7-cc0z0wtkear36k7bwboa7oghf\94rnvqhzfl155158vcg34wr74.o
1393:dashboard\target\debug\build\serde_core-e3aef1695dfefd71\build_script_build-e3aef1695dfefd71.d
1394:dashboard\target\debug\build\serde_core-e3aef1695dfefd71\build-script-build.exe
1395:dashboard\target\debug\build\serde_core-e3aef1695dfefd71\build_script_build.pdb
1396:dashboard\target\debug\build\serde_core-e3aef1695dfefd71\build_script_build-e3aef1695dfefd71.pdb
1397:dashboard\target\debug\build\serde_core-e3aef1695dfefd71\build_script_build-e3aef1695dfefd71.exe
1398:dashboard\target\debug\build\serde_json-5c13e3289fcb2e76\invoked.timestamp
1399:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1fke2t5pxkjdes63xk84c7jpw.o
1400:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1dgf0v25dvymh0zd5fccoyjwr.o
1401:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1bcadpi1jb34yz4m9z76xg9dy.o
1402:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\178ldf0ctgape41poplllxab6.o
1403:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\14mvjefmmjdfhgduj62wbfeck.o
1404:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1283gdcmhytketdngg33rch6b.o
1405:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\11x63x0zi82s09t7u96s3ofr5.o
1406:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\11o0ja8v1t14s9s5l2ousrfqw.o
1407:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\10p6slf9jmasgu268azukh6lv.o
1408:dashboard\target\debug\build\quote-5f7746825aaa2f2e\invoked.timestamp
1409:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\work-products.bin
1410:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\query-cache.bin
1411:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\f21txr9f6la6rewlzl61cp77b.o
1412:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\evnj08sqt02ud1ww7dkoc20yv.o
1413:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\etcgg8ft7hn9oreederay5lf8.o
1414:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\ebhq931dw3reu7rj5c529h78g.o
1415:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\ebhje7mh8vqy9y7mx8fdn2stm.o
1416:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\e4zglxb7el1kylxtxjkj77yku.o
1417:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\e43520br99voajtv9jmsqpmfk.o
1418:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\e2rc2ptuyzhj3h73wcmvlicus.o
1419:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\dz8x027vnsn4lie4qn75vdlic.o
1420:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\dph869jlsihdrt36ts9wxhoih.o
1421:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\dep-graph.bin
1422:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\cw40gmbhx27h3wf1tp019y5ka.o
1423:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\ct9828q8ufznxfh8kc6s7le47.o
1424:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\csacmuhaboaymnj70y1qgu4d5.o
1425:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\ciff9j5mk8pq7riv9x5v6gku0.o
1426:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\cd4pqq0xl6bcrtvmrorlps5v2.o
1427:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\c2ban0wm737kgfm1s5tuvokaw.o
1428:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\bxb6fmse27joclzl1syxdaoyp.o
1429:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\bw9hopw9veqrgekptnvgm7trb.o
1430:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\bnk4jrhrtfv3ddf7brbpq1v60.o
1431:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\bk615xt4gchnhcg31mn80phoo.o
1432:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\bjhbrzmdjtmzy8z4fx0tfp6ko.o
1433:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\bg68130d566emq7lq979gyyvb.o
1434:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\afrpdx09rx7r4oh4jscv8qf4d.o
1435:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\10kt9jquis78zp1honlfh7nf7.o
1436:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\0xnhizmi0wjml052q735h53kd.o
1437:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\0w034xn18wkt79qfer0ndm985.o
1438:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\0v8ze0psbztwoiqfv0initzoz.o
1439:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\0qhwakq5q79w4wuyh11yw97qt.o
1440:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\0memgpikmnxqanxpiu1o185l8.o
1441:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\08zdzmx1uxmke91csjnyf4az3.o
1442:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\07a7b0cr7cujb0bam88j8y0oz.o
1443:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\057b0bkxwbpznpiufa89qtwl7.o
1444:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\043ifbstqdy9oz3qrjo8wm64i.o
1445:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\00mk1klx00okdihr9mq2hbmot.o
1446:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\0082dm80xnpmnioh4xtmitlki.o
1447:dashboard\target\debug\build\serde_json-3c58f023c09ff661\build-script-build.exe
1448:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\227rsf1c5dp7x6jy35uwvf4v5.o
1449:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\21vq8y4jnqbvbgy33n7dohn8p.o
1450:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1zrw5tlztd2kwnpwoi29diyza.o
1451:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1wbkh13kf8c1b7clhoui3f8yl.o
1452:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1u80tux0cxgze0plt84eswzw9.o
1453:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1tsh6j30zr7soqgkbr5svntgj.o
1454:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1ss1z9g2w6ez9uujkdkdu57zy.o
1455:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1mqiffhxxwxmu48g1xdta7i53.o
1456:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1mj1chdqg000o90p4l77cbugs.o
1457:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1m9jofqk950d7h3q2vlapp6vi.o
1458:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1jm9jw6qplqou0zsh59zogd41.o
1459:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1jdliu0bkfnssgayeqr7njt3y.o
1460:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1hyqrjh7rissu9qq6cjm7bwvr.o
1461:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1gjt0dwhlg5ygs9000h0p9l1d.o
1462:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1gcuphwsy2dumbjoqjgiaf160.o
1463:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1fvpof0w4g8n8wdrlevfo6jk6.o
1464:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\1fuiuhjykd2ma89trv8p9u17k.o
1465:dashboard\target\debug\build\serde_json-3c58f023c09ff661\build_script_build-3c58f023c09ff661.d
1466:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\a8xsg7zba8mw3akdirwyto422.o
1467:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\a6hjeeue2sqsl8ar5d1f83ix5.o
1468:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\a4d8lvh022t2ir6iou32m8ofc.o
1469:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2mlzk3e8c123eeulj45ysjfry.o
1470:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\9zgk142v8d6l1u8xnrq322rac.o
1471:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2k6tktz3wwe3gqr1xzwjeqkq7.o
1472:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\9senqejxisig25b04cbaf8xgs.o
1473:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2jlpznxww9rfefmrw70y0wn7w.o
1474:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\9s0qvemo8kj1v28xybhfnfdcv.o
1475:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2h9asmtj0kxheeczg0mt6lb8z.o
1476:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\9kf1o4g0i64w96vronexmrgp8.o
1477:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2gmz0oox5y3dpqf23tu1ar7pj.o
1478:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\9gg3l6qbzjwxe8tcihsxm9pb8.o
1479:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2799pn7vbruesfiwvt3ehzw8e.o
1480:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\9cvc0q49hsggoac39byv6257x.o
1481:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\26sah0wmzji6ezgefxie2wwgy.o
1482:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\9bz5byj66iscj3ltgk5lpb0j3.o
1483:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\24tr0bj51mokx5qrfsiwajzqn.o
1484:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\97ulk1zj3akp8j31fwupmwdgg.o
1485:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\22i464t9423prov22k3smz1f1.o
1486:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\94rnvqhzfl155158vcg34wr74.o
1487:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\92jasagxcnynfzhd81n4pemru.o
1488:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\91ff34sbewm5l9e2orw5pl9m9.o
1489:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\35bio63tsy87bfkm2sxre2q2d.o
1490:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\8k53j3m70ih3hyyy2o3dquy32.o
1491:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\34qru0g0f3pi4osqk0fmi0wir.o
1492:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\8isp536sio0r3z0u8bvse1l71.o
1493:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\324m4i0ykpq9bg6yk293usn1e.o
1494:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\8e6efkvz9r2i7cebtx1lzn31y.o
1495:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2z0ana3qwhuisxiavzyhfoox4.o
1496:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\89pudccdnn4vtc07ydvhtiuxb.o
1497:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\2rgrvzgptkaq9uowc4vwci9ar.o
1498:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\39s6jywzr6gvpyt4ox0pohwla.o
1499:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\38qpcw4jx0p0mdtm3o7f2sv2t.o
1500:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\360kyql50kkxmwek4q1e9jb2q.o
1501:dashboard\target\debug\build\serde_json-3c58f023c09ff661\build_script_build-3c58f023c09ff661.exe
1502:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\860l5s25klifmgv40wqto9gkz.o
1503:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3bk1ym5wkogrvbveq1h6fm5mz.o
1504:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\85kfwb81yecfut312167rda61.o
1505:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3cnr9r3pfafrrg8ldpkd9kp80.o
1506:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7zktx0ujji5nk6sy5ji8bbf2i.o
1507:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7wdl3zgrv7pulj9kmukoas635.o
1508:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7ooo0n4pmls2mmt6i1aes4axh.o
1509:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7mzw5etbmwrlcvp52xp0n6hkf.o
1510:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7ibrqn8su2d5b4iw8bzfhe4ok.o
1511:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7gk3jm1ocfgyrjd3jjv5ky03s.o
1512:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7dz5inoedig9i54key39c9yho.o
1513:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\79rf6sxypbiaxmp8igudndt1e.o
1514:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\77l6310trxfcajno0skhw10qh.o
1515:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\7682k6vpo294cael9qqvjyuqz.o
1516:dashboard\target\debug\incremental\pipeline_cockpit-17g45evbheqvp\s-hou1steme2-1r6q5jk-8vnb55eu7fdo4rxy3mos23xzh\75yemnf7pngu35t3rptbmjhmg.o
1517:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3ik3st6vpde83q9pt2kwbwkyl.o
1518:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3gkj726eejvps1a3e8cjwckzc.o
1519:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3dnuk77ecpsekj1z4p28v52o9.o
1520:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3dgdb7nbfkxlkp2eh1yzczalf.o
1521:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3cs098w4ho48ufgfxdnl2xyvi.o
1522:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3cnr9r3pfafrrg8ldpkd9kp80.o
1523:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3bk1ym5wkogrvbveq1h6fm5mz.o
1524:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\39s6jywzr6gvpyt4ox0pohwla.o
1525:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\38qpcw4jx0p0mdtm3o7f2sv2t.o
1526:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\360kyql50kkxmwek4q1e9jb2q.o
1527:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\35bio63tsy87bfkm2sxre2q2d.o
1528:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\34qru0g0f3pi4osqk0fmi0wir.o
1529:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\324m4i0ykpq9bg6yk293usn1e.o
1530:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2z0ana3qwhuisxiavzyhfoox4.o
1531:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2rgrvzgptkaq9uowc4vwci9ar.o
1532:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2mlzk3e8c123eeulj45ysjfry.o
1533:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2k6tktz3wwe3gqr1xzwjeqkq7.o
1534:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2jlpznxww9rfefmrw70y0wn7w.o
1535:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2h9asmtj0kxheeczg0mt6lb8z.o
1536:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2gmz0oox5y3dpqf23tu1ar7pj.o
1537:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\2799pn7vbruesfiwvt3ehzw8e.o
1538:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\26sah0wmzji6ezgefxie2wwgy.o
1539:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\24tr0bj51mokx5qrfsiwajzqn.o
1540:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\22i464t9423prov22k3smz1f1.o
1541:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\227rsf1c5dp7x6jy35uwvf4v5.o
1542:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\21vq8y4jnqbvbgy33n7dohn8p.o
1543:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1zrw5tlztd2kwnpwoi29diyza.o
1544:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1wbkh13kf8c1b7clhoui3f8yl.o
1545:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1u80tux0cxgze0plt84eswzw9.o
1546:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1tsh6j30zr7soqgkbr5svntgj.o
1547:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1ss1z9g2w6ez9uujkdkdu57zy.o
1548:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\1mqiffhxxwxmu48g1xdta7i53.o
1549:dashboard\target\debug\build\serde_json-3c58f023c09ff661\build_script_build-3c58f023c09ff661.pdb
1550:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3cs098w4ho48ufgfxdnl2xyvi.o
1551:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5h3umag9o0vaz8o8nc1djbn8s.o
1552:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5dmwbx2hqrv8nvffcopu94v4a.o
1553:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5d3o6ywul1io4uhyi776ehrdi.o
1554:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5cxcy2elt0aa0ebtrhw0jkkpa.o
1555:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5b8hfphissxlsdcuisjffk7sn.o
1556:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\59cqst6xz1ehxzl8te9xof5pz.o
1557:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\57fgnrzhef2loyeu1463h5qyf.o
1558:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\56j1l9g8y5783394k46qg3q3q.o
1559:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\54k89wkd1vdvekytgtkqq9rtd.o
1560:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\537lr11i4h4zfz1purii5q2ml.o
1561:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4wma3xysjdqe19mamlzequrpi.o
1562:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4sy3v0l8qfv8o03ldr4wqwrci.o
1563:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4sw0qcaqta13yncu24nxt85xe.o
1564:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4qpw9m1h7xlcqqpa4qnlgdcto.o
1565:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4osnyabkf6c2zgdgwi5y3gk7f.o
1566:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4o0bm9pv1vo3xfr2mvzgl47rk.o
1567:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4n39o72h2e531x64so3fupblr.o
1568:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4m2eunarftflq7q6rznkc9kpr.o
1569:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4ka2abkfmdpvgisno5uh8as95.o
1570:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4jzytq4ip684nuljitdkzvad0.o
1571:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4h5wwzhusgq8ak57b90a4kkwz.o
1572:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4gnea9flfvv92odjc4cb7v3g2.o
1573:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4f3li89x9y1497yn9jqbajltq.o
1574:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\4cwc7il2alky2zswsd0pd1d58.o
1575:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\47ejvcefnjl1nv90qf8fpf68f.o
1576:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\46igy8gcd20cmu48n6bobjljt.o
1577:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3uomuyk0jr37oodtc7kotqyzi.o
1578:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3u88hsrjslqfiosjmarrv738o.o
1579:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3qd6rk23e465bzvtlfwibtnr6.o
1580:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3pjs5qjtj1qglgkzpj06och9y.o
1581:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3phh2y57aq6n0gceptwo9oq4c.o
1582:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\3jlkxxya2pyvpj962hl8qzl5n.o
1583:dashboard\target\debug\build\serde_core-fbcb3c528aec0d9d\invoked.timestamp
1584:dashboard\target\debug\build\serde_core-fbcb3c528aec0d9d\stderr
1585:dashboard\target\debug\build\serde_core-fbcb3c528aec0d9d\root-output
1586:dashboard\target\debug\build\serde_core-fbcb3c528aec0d9d\output
1587:dashboard\target\debug\build\serde_json-3c58f023c09ff661\build_script_build.pdb
1588:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3jlkxxya2pyvpj962hl8qzl5n.o
1589:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3ik3st6vpde83q9pt2kwbwkyl.o
1590:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3gkj726eejvps1a3e8cjwckzc.o
1591:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3dnuk77ecpsekj1z4p28v52o9.o
1592:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3dgdb7nbfkxlkp2eh1yzczalf.o
1593:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3phh2y57aq6n0gceptwo9oq4c.o
1594:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3u88hsrjslqfiosjmarrv738o.o
1595:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3qd6rk23e465bzvtlfwibtnr6.o
1596:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3uomuyk0jr37oodtc7kotqyzi.o
1597:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6e67rv5p8ma8ryna33a95vpgn.o
1598:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6cy8j9q2tr0t0isb8leircruf.o
1599:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6crzwit9eqrkzvd267u6enzdu.o
1600:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6ci0nkpljknlfhb87j9u0lnsd.o
1601:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6bpu1lreggyos52f48nq13tbk.o
1602:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6bd78nq3r4p2tyd011rszte9a.o
1603:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6a0dney1xkb5cl4jnoyjwgno7.o
1604:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\68w1xy83tbir6ht3tkgrfg76n.o
1605:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\61f8jwzagovvzxe0ilots3bdv.o
1606:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5zbj7ssgl0fo83z9xs0cbybon.o
1607:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5whovdyrgkjsm6q2pelan2uso.o
1608:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5s7dotxsnkqsyskgd3da4k5vt.o
1609:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5qyh1e0g0nblexg17e7vsk917.o
1610:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5mppun4yqgyf1k5yvps7bd9fu.o
1611:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5lc3oj0bh7uxc9qaemlqmalpy.o
1612:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\5lah17necd9nlfnffhtiosbam.o
1613:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6y5lx6q6cg1t8l7dql7aaxx8b.o
1614:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6y1b9r3el97n0c3wjg3151tt6.o
1615:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6xhc94s9plr3wpsy7p8n4z85w.o
1616:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6rb4x6t49w1o8tmrjfues4oyi.o
1617:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6kxhid83jfdwlefhg9ud67bpg.o
1618:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6kqli2sf6a79q1y91j7ds2aqp.o
1619:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6fpm0sj9lcdkbu8qlbk1c50xg.o
1620:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\6e87xzrmrinh8xmcval65whot.o
1621:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\46igy8gcd20cmu48n6bobjljt.o
1622:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7kaq9xzypnjt8jmew2d068xl5.o
1623:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7bcjilo4r842166qyz33jhrgv.o
1624:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\75qiq2cm0fq9mt33skouosn60.o
1625:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\749efj0rggye8aqgvtaep1mhb.o
1626:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\47ejvcefnjl1nv90qf8fpf68f.o
1627:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7lz6f40y5m1ewzryouh8ux8cr.o
1628:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7kiy6p5tlhlivodtg62td4eil.o
1629:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7niw1mhncpjg9ipl8wp2c0mj9.o
1630:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7q6x7nzu2s85mhy274gbn9lhr.o
1631:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1hhgf7dm1ra8brkoadthbt8ae.o
1632:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1gsxq7qvamhcdvtg1iti33ill.o
1633:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1f30h4e5acohbqab2zq5lb58q.o
1634:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1ecvsl4hon4outpie5kqo02zu.o
1635:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1caywbc6w6py80eswm4oyizq5.o
1636:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\12fnvkolu756sk2bngow3yygl.o
1637:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\3pjs5qjtj1qglgkzpj06och9y.o
1638:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\11da1zbokfm1prcnf4o5oyxag.o
1639:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\10exe0fng9v6wlwl5o7yhktyx.o
1640:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0v6dvww3q35305drr32kny7c3.o
1641:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0trui8bpr91e01zhw9d3mwn2f.o
1642:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0sx3vx958nvy4hrywdcso144l.o
1643:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0rs2w100ggv9z2uivgmciognr.o
1644:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4cwc7il2alky2zswsd0pd1d58.o
1645:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0o6nwuho8nazf6u7pelqpw8ni.o
1646:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0n6cfddb101avnyuu6avy9rzd.o
1647:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0lfl18c8dumn5vgndwjndn4l4.o
1648:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0jzof69dwnp0k88ez9uaphvx2.o
1649:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0jv4ebrikmgfk4knp334ognrv.o
1650:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0glnp2946zvxi6fk2lrdt0u3b.o
1651:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0ejxj3kkgdc3ncq9iatmc7iph.o
1652:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0d4icljfieqab4eqbabirsxhk.o
1653:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0cukg5i9zh47k30r8xatdkwdc.o
1654:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0c94ktljjru15jb7hs89xwjmh.o
1655:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0brq17wfrkz32hqtcquln5ens.o
1656:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\0blqm3uyyckcdvzay609gdsz6.o
1657:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\07k7do1ah16vnatajl58nifl3.o
1658:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\07a2c14o5kkt1io80mzxocmjz.o
1659:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\072e62xnttm6xiuzaajg3zf03.o
1660:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\06pttui1ycqpx5wzuqsnnxs2j.o
1661:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\03d8r2ipn6lw6glay872bmq2u.o
1662:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\01qlreywgg6ty3yrppmvz029v.o
1663:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q.lock
1664:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3r5iwma0uer98ic9gn40n5fis.o
1665:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3ki90yhnwvdntw8hyhzzgq832.o
1666:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3htz308j16whwqcjgxxkdssto.o
1667:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3gnm69u9bw9ypqk28xr872t4x.o
1668:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3fzvc211taq05dnzvprgc7zcu.o
1669:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3fqmsjp1cilhgpstm6xz6tz8s.o
1670:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3ecpwlq5nwjumj4idiu79tf1a.o
1671:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\38j8660lqyn6dvptt6k74j1sq.o
1672:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\36umvyanpfaleag5r0z0komda.o
1673:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\36f86gmzfqvqivyomtvjq2vqk.o
1674:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\36a4wbbri49ll9z2l84zm94px.o
1675:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\369x11mqanyylmqf69fzf8due.o
1676:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\31xc41qz5q4iq5bbmwpid0k3r.o
1677:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\30s5wz70mwn67ep0q3yhnle2v.o
1678:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\2z03swbr266rgpvgd22drxlxx.o
1679:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\2lgfhs1un7729a587nlqfhm2m.o
1680:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\2jngrtxsnb4np9qpagm7ztyqd.o
1681:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\2ajea3ins55p02jgg608uyiqe.o
1682:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\24i4x1kuygu3882s31z8x6a3e.o
1683:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\225t61vlzp7hco0pol5qnsa3x.o
1684:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\21lrkbfa6csnlay7fhmzyhz3s.o
1685:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\200z5sdugaq48fmbof6vp3lw8.o
1686:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1z4nhmxgcg7wz515ddfcbbywe.o
1687:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1ywuhnwgfzljrqr0q15r7xpk8.o
1688:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1y7i7wcadkcwypyhw8aqn8qr4.o
1689:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1wyv8yih6z0nxkcjxzj7ox298.o
1690:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1w0qep6kelqav1zlsauf9ixjl.o
1691:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1utew8fy5umduc8posaxojiz9.o
1692:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1up8x7hfgsc7qi3w9i7c109zf.o
1693:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1t89yj7dnl8xocn2nunagcs65.o
1694:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1ofnr8oru9tbehodxry1f33ut.o
1695:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\1nseoll87bmb2wtpfhdfmscsx.o
1696:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4f3li89x9y1497yn9jqbajltq.o
1697:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5d5yjz66c6vvf6cspqz20pw8n.o
1698:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5crpiwydvzqkidxtcrb9lhnwe.o
1699:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5c03dnd5wqaqx3vda0xho8lvz.o
1700:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5az2rdtasa5ckxt8bwld6fqkg.o
1701:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5amsv4yzigzrla3zaxqdj9yxw.o
1702:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\57jcx9gnqy7u7m8eyb9bh25zz.o
1703:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\54tvrdnd1c1f6izp2kba1qlai.o
1704:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\50blrmpiktlehnym98myi1qck.o
1705:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4zwj7fm15kndgkb1ib84aom32.o
1706:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4woljsxlosuk03f2nahazn6vt.o
1707:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4sktu8yttl607brvrjrqg14im.o
1708:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4oqzn3ko4puu9iebwv9acrkp9.o
1709:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4oeddflm346dhbw2prmbcihrt.o
1710:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4oavfwy5hkp5827lc73h8qh26.o
1711:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4nuyn33vcy23e1ef7rxqvrxkh.o
1712:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4n55ecci6o1lkoc1yp8qv5wp3.o
1713:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4kt1a1bgt55jqmr50ntni65c7.o
1714:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4j8n9sopam81awitx0z6n4how.o
1715:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4ikbdnl2vcvkrog7su32e90xk.o
1716:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4fiohdytqi57ujxmaphk5puv8.o
1717:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4fefunqd6ff00lqhyknwgpmxn.o
1718:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4f7ul42nvw4hh77c8niwfbnq9.o
1719:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4f1sy3f92smpivbluuycerylz.o
1720:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\4d3fyvgz59gp7cp319bxgvfvy.o
1721:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\49rf5ps9ga9d2ftynwsk13ink.o
1722:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\47n0ql3lbfo1dbf9tazd6cffs.o
1723:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\47cnvr0onqgxttg0k6qlbd1p9.o
1724:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\46pz6y9xrm7le6nnelbjotu6m.o
1725:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\44o91lwq33eqv00edvada3gka.o
1726:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\43a269gkgx2x896xj8b1oaxsh.o
1727:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3z0ip3q6ip6apj0z7zprpat34.o
1728:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\3yu4cf9hcipfmsypo6smvc5oq.o
1729:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4gnea9flfvv92odjc4cb7v3g2.o
1730:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4h5wwzhusgq8ak57b90a4kkwz.o
1731:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7f1tjnblf1stdwog5t1kjcgy6.o
1732:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\75kqpe2cugbxxfnpsjnjmghlg.o
1733:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\74dl95rvu4ytxr5932a3l8sd5.o
1734:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\72uvzrt1vbv7r3tshjqq9pahg.o
1735:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\723sqyktoy75j8lg75j5sjmu6.o
1736:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\71g9iehj5asatn8mine75dryz.o
1737:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\71dl5wmwhyi8eodv3xhdg5lmm.o
1738:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\71dazcr4qhadfwb4s6fh7wto8.o
1739:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\718soofttnhkxvbhzk6fwafpr.o
1740:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6zdqoqy6zvrg8lfz27ev54s1f.o
1741:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6z65oz3qblp5fktotrwi7fea1.o
1742:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6z0wug6nrx1g28kqhekm8vx9e.o
1743:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6r7ond494vocloylmlmlnw0jr.o
1744:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6p3x9xq3prlxx72xcwlct9xa6.o
1745:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6oakss3v2t1vj91blpyw1h0ox.o
1746:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6mxhe2j6mesg12gl37m0e2vb9.o
1747:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6je2bjbamekl7w8mv4sn50lzc.o
1748:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6euzjw6qx6tibr0ofx7ttdme1.o
1749:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6e25bx88sr0o4v3wpldvrngtq.o
1750:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6c2tbxol0ryf8gment8r6eynr.o
1751:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6bpjdm7j4ddpltfbxppsld53e.o
1752:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\6939u68c5culxtesmrgqkl34r.o
1753:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\66jdikhp7x2uzqmhcglldu5yx.o
1754:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\651cl5h1plojryk7hv5sw5reg.o
1755:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\60mdbuly0i6lmbhiqrhxpiuim.o
1756:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5ub9l6xz2y2zfiv2zby3ngw3j.o
1757:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5tuue16esngjdw05dw6pin358.o
1758:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5tkgp20en9fnps1ghboc7z3fo.o
1759:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5mvwu7h4lz7ti2v7kggb9s5ge.o
1760:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5iojxaeup2nlljtjonovut66a.o
1761:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5fdntem738ag10pz1tcuu3qae.o
1762:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\5dp60yzwxjhknf2bpa9qhg498.o
1763:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\9apooys0b28agd2za2xu1c9fx.o
1764:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\983icmn3fqs4hksfbjb5h498m.o
1765:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\93z8zqyl1hn2ufa2gh7fq0rkl.o
1766:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\93fk0mg0iyn6144auvln6f5v9.o
1767:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\917k2pjfjowe6brdt20lt7o9r.o
1768:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\911ixnh0s8sqevd24xjzhlqh3.o
1769:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\8q04ubba2ulkz4xebzskfe1ch.o
1770:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\8ptb6vc5cjzizpqqoieo6v2pv.o
1771:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\8ph9dcp1u2dre8ifdzzavprxk.o
1772:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\8n47nwkuqksertyswihvic7s9.o
1773:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\8fsfmea9tagotgcm0ujcll0r3.o
1774:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\8ei0ioxcz5e8tzhwjbd7gnvdz.o
1775:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\8aebbkp1ecvfauur29rm9ooy5.o
1776:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\886f6bl2ztynrvav4jxvco32n.o
1777:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\85ob8ju0gfkqik05ne3m1vtky.o
1778:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\859b0zritbfflcq0qocni02c9.o
1779:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\83yn10di8ctnixilhljnzwep2.o
1780:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\82p1e40y08tlgy8916alaiu93.o
1781:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\829yt5tz7ywwz5m60t8iphlxs.o
1782:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\80o6thozobca6q1c3wl1c79rh.o
1783:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7v6fqs6yjol0r0ivl9shx9ujh.o
1784:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7txjdgfcex7iiho45fhoc6c6f.o
1785:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7ovvzeyu7yl0ehmpb81g9arbj.o
1786:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7mpvbtur6yulz0ulz5gz3ddkg.o
1787:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7mgep4n11iddx4qkaoj4u5z9b.o
1788:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7mcn4fw4m1hf6r0hcpbdqo7nc.o
1789:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7mbc4e3u81gm8d8lbrzlnuv34.o
1790:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7lrnleyiwc8igmxslyjv0qs4h.o
1791:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7l5uqyeyao9w3w7617vwdboxd.o
1792:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7hcgttgfu4mgz4azj7cxnr38u.o
1793:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7fv9o4s5gnos3cqq3ajzegc47.o
1794:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\7fp9y8vzdx1tcmb6337d6i96t.o
1795:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\blh9ggn7f070eozey3m6wepzs.o
1796:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\bkio72brbs9dd3m9vxgfflyvj.o
1797:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\bey6okxh98v54hsq79tu5lut0.o
1798:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\beo29f0z9le0ptij6tgja528q.o
1799:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\bcbcfwdukyu6o82jmctdc1qmg.o
1800:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\b52svsutbxl67lx9cjty3edtb.o
1801:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\b382se678cp7vapetvsy41ydk.o
1802:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\b08ies16qwfh8v7yfcxdx75cr.o
1803:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\avd7rnbkikr276q4odpw23pyo.o
1804:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\asn5yev6y2a1xac4o2jg5cs6w.o
1805:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\aroutpytl7ct6vdgmzmpsnqtk.o
1806:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\aogzq2vw595wqjj04sui4vseh.o
1807:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\aof0wayqsnw6bxczie3bjd7f1.o
1808:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\aivovlip4oe0cnnbrowomlw6m.o
1809:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\aiqrvk4cqpus9pq68um7hhpwy.o
1810:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\aiil7khg6yiwn0hphnz20gr3g.o
1811:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ahdjlfupvr6laixu5qokt0kqt.o
1812:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\agtc2ea1js6zgl9eyi7x5rwzh.o
1813:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\adfaqrxrnvewpzgbrhh814cos.o
1814:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\abs2dqwsee91zmqtz2kadlc56.o
1815:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\abo60r34imfmef1ujeuygw3x0.o
1816:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\a8n5lpl9wyfl76ye5c6vw4419.o
1817:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\a7gxfauf8o07kpf28gh7g3w4n.o
1818:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\a6r1bal87sq6nevx942n9gls9.o
1819:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\a6q03m19lbucew8w4csdnqvw8.o
1820:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\a3o8ika2982kvsyy5bo129uao.o
1821:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\9yvxs9g2u3sbivjlz44uvl9h6.o
1822:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\9qv5ciebqcjh9jam122dijmve.o
1823:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\9pzwyejyvm6syn0dzgrpasplx.o
1824:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\9p322fvqozfnf0bu3vw8vcotv.o
1825:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\9gkmh8chc7lwvg7jpjuckrlyu.o
1826:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\9cg14wc4xcytuajs4j4nxgs5p.o
1827:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4jzytq4ip684nuljitdkzvad0.o
1828:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cruvgq9nhec5j980lva4op2lk.o
1829:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cqlue9zvmnes0iyxsladvhwbj.o
1830:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cqizi4yrqiufm3g39huuy6h20.o
1831:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cmbmpcoxbq84ed2xl1v0pzba2.o
1832:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\clq67654wqwskwo8sc4kjz0j6.o
1833:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ck1pt3v4rjg0xya2zmw3vud06.o
1834:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ci5ttc7orycdwk3fj7cx8gx7x.o
1835:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cfbs5jy7pnxkwd6b57wf02vlk.o
1836:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cerxe1faebsmy7uroyesvhcxb.o
1837:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cer11s06achurt8xl9303yo3n.o
1838:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cea8fxmt9wqex3kc4mupq63i0.o
1839:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cbve8j1f2cle966aq2fuqcqcf.o
1840:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cb4e8zfk1g5cdns454381cbix.o
1841:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\c6dyaaudckoue9st00i2umw4z.o
1842:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\br2qcp009gqohltew40pql18x.o
1843:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\br0q5sg50p1zxydh1p2fy6jcy.o
1844:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\bpah1tniu4h8izi89b5i6tcl6.o
1845:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\bny4rsiyqprjrrdb5jy8z473a.o
1846:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\blyo6bk9io22rs5aywtue8j5u.o
1847:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4ka2abkfmdpvgisno5uh8as95.o
1848:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\d1y56j8sp53tnd0zvbxpbeya0.o
1849:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\czgn1ot3glz49rl2iqhkk9lqi.o
1850:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cz009ayzlc6uplolq8c6e7vtv.o
1851:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cywzsdfhjfwlggs0dasi342i1.o
1852:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cynqyj240swsl92z4jvvsi05r.o
1853:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cvfamr55e92c3oh3osfy45529.o
1854:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cuszg5pit8juj26yo1mwpwm8g.o
1855:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\csrey693i8a0ha1fbwr7awsy2.o
1856:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\csaxgi3vj6tj6vyfhzrd4t8to.o
1857:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\cs4jcb44h1jv8mz11jbhdhep0.o
1858:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dhet0hj1q8ebyuafcpt5o9hth.o
1859:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dfnu0qup6qx26tgakf53zczs2.o
1860:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dfgsv602tppvjtp13lf2lke99.o
1861:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dep-graph.bin
1862:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\d300wc3vmxd4glsz371wbw4kp.o
1863:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dm49puzw80fgujpozsv3n774u.o
1864:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dk96lf8sbnyxbrvr69gd9y2bf.o
1865:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dp5uijzldjk6y8l8wk4500q2k.o
1866:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dpyd4pp6hsp4yarpapa0gp2yh.o
1867:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4m2eunarftflq7q6rznkc9kpr.o
1868:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1dj3sumfcme41208lsvv5my2c.o
1869:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1bmsv8mcnf99ln2pid86bjcqw.o
1870:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1988p8os12ouuvqqladlv9qfu.o
1871:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\18677wsl7gc08okniohgzu7bw.o
1872:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\12y9t6smnbefeqy1hvsxitxlh.o
1873:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0x4xkvirmcrznuo7wq2q1xypu.o
1874:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0wz7dx1em2jf9j1wo6equly0s.o
1875:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0whyavag971r3dk6fs33fo4o4.o
1876:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0v4jwua6v33n0v8lcgcqb0f4g.o
1877:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0q2g6k9j0qrmu5s9zwz76bebf.o
1878:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0f1zt7ib8xu00j52b4qx1b4pv.o
1879:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0cgx1p8zsmtrkgrkae286i5ye.o
1880:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\09ye5px6r575eqck3fxm2n4xb.o
1881:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\08x2u8cysthirba4jw7iehose.o
1882:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\0746bak9olfbbg7ub1bmpe3pl.o
1883:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\02xml6n2fs1226xh50vbdby6j.o
1884:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dsbg6nzb1se7qnyj924x1lggh.o
1885:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4n39o72h2e531x64so3fupblr.o
1886:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\2fcw5y4ts1xpd0dtkc2toubsc.o
1887:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\2e6xekuqdpzbajvqf1ltfepl2.o
1888:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\221ncusdu3gnlfsqlftr85pyn.o
1889:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1rlpy1apt9pxc76kpj69rb49v.o
1890:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1pqk454u5lzi2yhm7ftajzsiv.o
1891:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1msirapybr6xtlpfjhwlt2mvc.o
1892:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1ltw3zrfnsi4exxes9luvo6po.o
1893:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\1f9e06rudtyv4zv1os0up282v.o
1894:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dtiyl742bl6z96vabmwu5ibsl.o
1895:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\2qrqih1za6hc34em9pgyr23us.o
1896:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\2qeokr19gfhdbrgh2xk9enlv0.o
1897:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\2kt3ol0hbokvh0gdljq7xq5x7.o
1898:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\2ho6rqb7vs015lbyhaduy0svo.o
1899:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\3lcjxvcn8dtm7wao02mwb4hls.o
1900:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\3cs4sd3810c31s5hki636youv.o
1901:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\3qnrjn0jqt2ucz1has96i3wkm.o
1902:dashboard\target\debug\build\quote-30bf6636c31554fd\build_script_build.pdb
1903:dashboard\target\debug\build\quote-30bf6636c31554fd\build_script_build-30bf6636c31554fd.pdb
1904:dashboard\target\debug\build\quote-30bf6636c31554fd\build_script_build-30bf6636c31554fd.exe
1905:dashboard\target\debug\build\quote-30bf6636c31554fd\build_script_build-30bf6636c31554fd.d
1906:dashboard\target\debug\build\quote-30bf6636c31554fd\build-script-build.exe
1907:dashboard\target\debug\build\serde-a92cd76b07cb3431\build_script_build.pdb
1908:dashboard\target\debug\build\serde-a92cd76b07cb3431\build_script_build-a92cd76b07cb3431.pdb
1909:dashboard\target\debug\build\serde-a92cd76b07cb3431\build_script_build-a92cd76b07cb3431.exe
1910:dashboard\target\debug\build\serde-a92cd76b07cb3431\build_script_build-a92cd76b07cb3431.d
1911:dashboard\target\debug\build\serde-a92cd76b07cb3431\build-script-build.exe
1912:dashboard\target\debug\build\serde_core-fbcb3c528aec0d9d\out\private.rs
1913:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5b8hfphissxlsdcuisjffk7sn.o
1914:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\59cqst6xz1ehxzl8te9xof5pz.o
1915:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\57fgnrzhef2loyeu1463h5qyf.o
1916:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\56j1l9g8y5783394k46qg3q3q.o
1917:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\54k89wkd1vdvekytgtkqq9rtd.o
1918:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\537lr11i4h4zfz1purii5q2ml.o
1919:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4wma3xysjdqe19mamlzequrpi.o
1920:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4sy3v0l8qfv8o03ldr4wqwrci.o
1921:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4sw0qcaqta13yncu24nxt85xe.o
1922:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4qpw9m1h7xlcqqpa4qnlgdcto.o
1923:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4osnyabkf6c2zgdgwi5y3gk7f.o
1924:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\4o0bm9pv1vo3xfr2mvzgl47rk.o
1925:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5lc3oj0bh7uxc9qaemlqmalpy.o
1926:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5lah17necd9nlfnffhtiosbam.o
1927:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5h3umag9o0vaz8o8nc1djbn8s.o
1928:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5dmwbx2hqrv8nvffcopu94v4a.o
1929:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5d3o6ywul1io4uhyi776ehrdi.o
1930:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5cxcy2elt0aa0ebtrhw0jkkpa.o
1931:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6a0dney1xkb5cl4jnoyjwgno7.o
1932:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\68w1xy83tbir6ht3tkgrfg76n.o
1933:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\61f8jwzagovvzxe0ilots3bdv.o
1934:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5zbj7ssgl0fo83z9xs0cbybon.o
1935:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5whovdyrgkjsm6q2pelan2uso.o
1936:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5s7dotxsnkqsyskgd3da4k5vt.o
1937:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5qyh1e0g0nblexg17e7vsk917.o
1938:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\5mppun4yqgyf1k5yvps7bd9fu.o
1939:dashboard\target\debug\build\serde-12f5dc20d286d7b8\stderr
1940:dashboard\target\debug\build\serde-12f5dc20d286d7b8\root-output
1941:dashboard\target\debug\build\serde-12f5dc20d286d7b8\output
1942:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6crzwit9eqrkzvd267u6enzdu.o
1943:dashboard\target\debug\build\proc-macro2-ad541ed73acceabe\stderr
1944:dashboard\target\debug\build\proc-macro2-ad541ed73acceabe\root-output
1945:dashboard\target\debug\build\proc-macro2-ad541ed73acceabe\output
1946:dashboard\target\debug\build\proc-macro2-6da1e5c171cdc147\build_script_build.pdb
1947:dashboard\target\debug\build\proc-macro2-6da1e5c171cdc147\build_script_build-6da1e5c171cdc147.pdb
1948:dashboard\target\debug\build\proc-macro2-6da1e5c171cdc147\build_script_build-6da1e5c171cdc147.exe
1949:dashboard\target\debug\build\proc-macro2-6da1e5c171cdc147\build_script_build-6da1e5c171cdc147.d
1950:dashboard\target\debug\build\proc-macro2-6da1e5c171cdc147\build-script-build.exe
1951:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6bpu1lreggyos52f48nq13tbk.o
1952:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6bd78nq3r4p2tyd011rszte9a.o
1953:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6ci0nkpljknlfhb87j9u0lnsd.o
1954:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6y5lx6q6cg1t8l7dql7aaxx8b.o
1955:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6y1b9r3el97n0c3wjg3151tt6.o
1956:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6xhc94s9plr3wpsy7p8n4z85w.o
1957:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6rb4x6t49w1o8tmrjfues4oyi.o
1958:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6kxhid83jfdwlefhg9ud67bpg.o
1959:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6kqli2sf6a79q1y91j7ds2aqp.o
1960:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6fpm0sj9lcdkbu8qlbk1c50xg.o
1961:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6e87xzrmrinh8xmcval65whot.o
1962:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6e67rv5p8ma8ryna33a95vpgn.o
1963:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\6cy8j9q2tr0t0isb8leircruf.o
1964:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7lz6f40y5m1ewzryouh8ux8cr.o
1965:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7kiy6p5tlhlivodtg62td4eil.o
1966:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7kaq9xzypnjt8jmew2d068xl5.o
1967:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7bcjilo4r842166qyz33jhrgv.o
1968:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\75qiq2cm0fq9mt33skouosn60.o
1969:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\749efj0rggye8aqgvtaep1mhb.o
1970:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7vneihyn4p4ttragtq0iotzev.o
1971:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7q6x7nzu2s85mhy274gbn9lhr.o
1972:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7niw1mhncpjg9ipl8wp2c0mj9.o
1973:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7xovxfk78fktt0kp6h3tuliwr.o
1974:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\7yrbenhsi78pbl21atao5hxya.o
1975:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\e8ahn0itx8bn0vbmy4csrz519.o
1976:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\e57bw9qpdg8eqjmeikji9psxi.o
1977:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\e452l2a5qtc0wqxdua4wgh4ph.o
1978:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\e34pw7f5bb6yhs4enn3qz5c3y.o
1979:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\e2rd4n6mebr58x6vogdnto0oy.o
1980:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dz2rfs2zia6wt42i3fco5oxg6.o
1981:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dwwg90ndazv74im7ky6ryk0l5.o
1982:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\dwb1zbd0h4ir2nwpe5kkh67a1.o
1983:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\efcz10v8vw3dplj2k7ss7131o.o
1984:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\eel7v8jvfk2p2j5ty12jzx16m.o
1985:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ee49yrs83ftu4g50e61av87xu.o
1986:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\e8y37m0do5zop36i75wszqb1a.o
1987:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ei3tpyz1auyan9djlw3q684g0.o
1988:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\egqw0t006k0xbng0bt0ifgwuu.o
1989:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ej3e3yms6en74evq47rxzao4t.o
1990:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\elviful04rme321etwtc7bp3d.o
1991:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\eog274aw4skfbufzvx728lceg.o
1992:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\3xyk43w41k15cp1js18p4qb2a.o
1993:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\3w4vhf92rt2ndm58w1kcko9gw.o
1994:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\3vx7gfdzolffavmcr3qyki6oj.o
1995:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\3sj89ebz6wx54t91js98wrn86.o
1996:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\848zjllii2dejst8aw19394vw.o
1997:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\4vgwbrsut96wby5ee4nx38x3s.o
1998:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\47xoam64lwh0g6m5iqju5hp43.o
1999:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\53ejh2pza3r5yqcnjbvptyoe1.o
2000:dashboard\target\debug\build\proc-macro2-ad541ed73acceabe\invoked.timestamp
2001:dashboard\target\debug\deps\serde_derive-dbd96af196241ad1.dll.exp
2002:dashboard\target\debug\deps\serde_derive-dbd96af196241ad1.dll
2003:dashboard\target\debug\deps\serde_derive-dbd96af196241ad1.d
2004:dashboard\target\debug\deps\serde_core-5d692506489dd80c.d
2005:dashboard\target\debug\deps\serde_core-14b38edc82659e1f.d
2006:dashboard\target\debug\deps\serde-f42753173dee4506.d
2007:dashboard\target\debug\deps\serde-00454431424032b5.d
2008:dashboard\target\debug\deps\ryu-e66e2e84528ce1f6.d
2009:dashboard\target\debug\deps\ryu-be3cedacaba87e89.d
2010:dashboard\target\debug\deps\quote-d7cad299e85840bc.d
2011:dashboard\target\debug\deps\proc_macro2-094b268e76f6b4f0.d
2012:dashboard\target\debug\deps\pipeline_cockpit.pdb
2013:dashboard\target\debug\deps\pipeline_cockpit.exe
2014:dashboard\target\debug\deps\pipeline_cockpit.d
2015:dashboard\target\debug\deps\pipeline_cockpit-c78cbe9f78811322.pdb
2016:dashboard\target\debug\deps\pipeline_cockpit-c78cbe9f78811322.exe
2017:dashboard\target\debug\deps\pipeline_cockpit-c78cbe9f78811322.d
2018:dashboard\target\debug\deps\pipeline_cockpit-b5387e927408fd1e.pdb
2019:dashboard\target\debug\deps\pipeline_cockpit-b5387e927408fd1e.exe
2020:dashboard\target\debug\deps\pipeline_cockpit-b5387e927408fd1e.d
2021:dashboard\target\debug\deps\pipeline_cockpit-95424037ed7c2776.d
2022:dashboard\target\debug\deps\pipeline_cockpit-8f54cd3a9767dadb.d
2023:dashboard\target\debug\deps\pipeline_cockpit-5839450fdc3e9c3f.d
2024:dashboard\target\debug\deps\pipeline_cockpit-563e85aa9fc75e73.d
2025:dashboard\target\debug\deps\pipeline_cockpit-5200ca1fbf10b5b3.d
2026:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\84amca3234ggsdf46sjrqiix3.o
2027:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\epdby75s69eww1ckuwar3qids.o
2028:dashboard\target\debug\deps\socket2-328b8b592f1b2a0d.d
2029:dashboard\target\debug\deps\smallvec-61b763c9e2bfc4df.d
2030:dashboard\target\debug\deps\smallvec-32d6eebcdb6003c0.d
2031:dashboard\target\debug\deps\slab-b09c947d6a84dadd.d
2032:dashboard\target\debug\deps\slab-0452de114df72725.d
2033:dashboard\target\debug\deps\serde_urlencoded-f32f505ce3042b1a.d
2034:dashboard\target\debug\deps\serde_urlencoded-59bfdd76dd8c0e87.d
2035:dashboard\target\debug\deps\serde_path_to_error-f3450c8fabb6f3aa.d
2036:dashboard\target\debug\deps\serde_path_to_error-90762ad210023c7f.d
2037:dashboard\target\debug\deps\serde_json-ccee26986c04ef88.d
2038:dashboard\target\debug\deps\serde_json-044c437d5187f47a.d
2039:dashboard\target\debug\deps\serde_derive-dbd96af196241ad1.pdb
2040:dashboard\target\debug\deps\serde_derive-dbd96af196241ad1.dll.lib
2041:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\88wuw2kcm6l4htx551vh7r2m4.o
2042:dashboard\target\debug\deps\tokio_macros-cb4fdb90b3464947.d
2043:dashboard\target\debug\deps\tokio-e888b0e1d4c2abf3.d
2044:dashboard\target\debug\deps\tokio-a38a7387a366353f.d
2045:dashboard\target\debug\deps\sync_wrapper-cae05806c4817925.d
2046:dashboard\target\debug\deps\sync_wrapper-2d9ebb934b30b6eb.d
2047:dashboard\target\debug\deps\syn-9534252d7ca79e7d.d
2048:dashboard\target\debug\deps\socket2-742d779f8d25665e.d
2049:dashboard\target\debug\deps\tokio_macros-cb4fdb90b3464947.pdb
2050:dashboard\target\debug\deps\tokio_macros-cb4fdb90b3464947.dll.lib
2051:dashboard\target\debug\deps\tokio_macros-cb4fdb90b3464947.dll.exp
2052:dashboard\target\debug\deps\tokio_macros-cb4fdb90b3464947.dll
2053:dashboard\target\debug\deps\tower-db60323367ea109b.d
2054:dashboard\target\debug\deps\tower-2a7dda54e0413b11.d
2055:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8bbyef00w2n8o0uqoeyeb3hig.o
2056:dashboard\target\debug\deps\tower_layer-9e47e6698187b0f4.d
2057:dashboard\target\debug\deps\tower_layer-b9c1d30a49fec744.d
2058:dashboard\target\debug\build\serde-12f5dc20d286d7b8\invoked.timestamp
2059:dashboard\target\debug\build\httparse-2c652abd85dc21ee\output
2060:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8rrca1g220n2mlazyyr6y2nsu.o
2061:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8kcdvspc934krrta5ar2bf5y9.o
2062:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8icttzrnn26a8wj730elhoyjq.o
2063:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8ff4jd7jy3chw37p45bupoxai.o
2064:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8bqpis2ztf34ff7o79al8u6w1.o
2065:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8w1z5l5yno7tag47dwad4yiwj.o
2066:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8ua5hq0ex85xalny0qq8hyk0h.o
2067:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8snyzpmqyjelypbfqwje961uj.o
2068:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8xbp372u2399fqfqipxsyugc4.o
2069:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\8xlppg201zt4igvxjvcmvtemf.o
2070:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\esqh9xprf96znhajzs41s9g8p.o
2071:dashboard\target\debug\deps\tracing-8044cdebe67855a1.d
2072:dashboard\target\debug\deps\tower_service-3d89b48e7529514a.d
2073:dashboard\target\debug\deps\tower_service-0b0b060d8cc51a8b.d
2074:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\91i2dcm50hss1xo9o1aoml7xx.o
2075:dashboard\target\debug\deps\tracing-e39f5841c840d3d1.d
2076:dashboard\target\debug\deps\tracing_core-512b29c6d3b5ece4.d
2077:dashboard\target\debug\build\httparse-2c652abd85dc21ee\root-output
2078:dashboard\target\debug\build\httparse-2c652abd85dc21ee\stderr
2079:dashboard\target\debug\build\httparse-4dc4630409fa7385\build_script_build.pdb
2080:dashboard\target\debug\build\httparse-4dc4630409fa7385\build_script_build-4dc4630409fa7385.pdb
2081:dashboard\target\debug\build\httparse-4dc4630409fa7385\build_script_build-4dc4630409fa7385.exe
2082:dashboard\target\debug\build\httparse-4dc4630409fa7385\build_script_build-4dc4630409fa7385.d
2083:dashboard\target\debug\build\httparse-4dc4630409fa7385\build-script-build.exe
2084:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\17ws2ois8on9ao6nqsaeoksiw.o
2085:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\11da1zbokfm1prcnf4o5oyxag.o
2086:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\10qei1ro2bfk2bflg62eof42b.o
2087:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0zhxw5n1hse0hyxl4jmy1y5is.o
2088:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0zdr7le4zdyhahpkvpgva00rl.o
2089:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0z2iurifi0jfn6k037w8enexv.o
2090:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0v6dvww3q35305drr32kny7c3.o
2091:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0trui8bpr91e01zhw9d3mwn2f.o
2092:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0sx3vx958nvy4hrywdcso144l.o
2093:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0r66r6f17tiktcaobp0oskglz.o
2094:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0o6nwuho8nazf6u7pelqpw8ni.o
2095:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0lfl18c8dumn5vgndwjndn4l4.o
2096:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0jzof69dwnp0k88ez9uaphvx2.o
2097:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0jv4ebrikmgfk4knp334ognrv.o
2098:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0h3jeg7wjzmlltwq3f8otvk1r.o
2099:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0glnp2946zvxi6fk2lrdt0u3b.o
2100:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0d4icljfieqab4eqbabirsxhk.o
2101:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0c94ktljjru15jb7hs89xwjmh.o
2102:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\0blqm3uyyckcdvzay609gdsz6.o
2103:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\07k7do1ah16vnatajl58nifl3.o
2104:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\07a2c14o5kkt1io80mzxocmjz.o
2105:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\07317b4yph3bnm56fpl389dvw.o
2106:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\06pttui1ycqpx5wzuqsnnxs2j.o
2107:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\01qlreywgg6ty3yrppmvz029v.o
2108:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1wyv8yih6z0nxkcjxzj7ox298.o
2109:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1wl19abtvkjh4nve8ig0arb27.o
2110:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1t89yj7dnl8xocn2nunagcs65.o
2111:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1nseoll87bmb2wtpfhdfmscsx.o
2112:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\2lgfhs1un7729a587nlqfhm2m.o
2113:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1hhgf7dm1ra8brkoadthbt8ae.o
2114:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\2ajea3ins55p02jgg608uyiqe.o
2115:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1gsxq7qvamhcdvtg1iti33ill.o
2116:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\24i4x1kuygu3882s31z8x6a3e.o
2117:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1gq6yp886k7huqsguqlg7e0an.o
2118:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1gmn4vyw6iaqbpwq2ay413q56.o
2119:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1f30h4e5acohbqab2zq5lb58q.o
2120:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\200z5sdugaq48fmbof6vp3lw8.o
2121:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1ecvsl4hon4outpie5kqo02zu.o
2122:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1caywbc6w6py80eswm4oyizq5.o
2123:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1z4nhmxgcg7wz515ddfcbbywe.o
2124:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1ahe3ymqqwoooj1y8id43j89c.o
2125:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1ywuhnwgfzljrqr0q15r7xpk8.o
2126:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\1y7i7wcadkcwypyhw8aqn8qr4.o
2127:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\30s5wz70mwn67ep0q3yhnle2v.o
2128:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\2wapoznuw61il7647ttgxin4r.o
2129:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\2nafug4txx8i686bsv2fgb2nk.o
2130:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\369x11mqanyylmqf69fzf8due.o
2131:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\31xc41qz5q4iq5bbmwpid0k3r.o
2132:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\36a4wbbri49ll9z2l84zm94px.o
2133:dashboard\target\debug\build\httparse-2c652abd85dc21ee\invoked.timestamp
2134:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9e02clpo7mzf01qz73dktoxiu.o
2135:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9eewzx4ksmnz01zvturbbdaex.o
2136:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9aw0v3tv481ubtygjocq3hkf3.o
2137:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9abd5x67dt6nq3vyl9zntiarn.o
2138:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9ffnqu6625uslmscofha291lr.o
2139:dashboard\target\debug\build\serde-12f5dc20d286d7b8\out\private.rs
2140:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3yu4cf9hcipfmsypo6smvc5oq.o
2141:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3r5iwma0uer98ic9gn40n5fis.o
2142:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3pywt2b7oekd8izkdu1kiiwxs.o
2143:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3kryvg55vhylechclesasb1nt.o
2144:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3htz308j16whwqcjgxxkdssto.o
2145:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3gnm69u9bw9ypqk28xr872t4x.o
2146:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3fzvc211taq05dnzvprgc7zcu.o
2147:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3fqmsjp1cilhgpstm6xz6tz8s.o
2148:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3ecpwlq5nwjumj4idiu79tf1a.o
2149:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\38j8660lqyn6dvptt6k74j1sq.o
2150:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\36umvyanpfaleag5r0z0komda.o
2151:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\36t08h4t6ith07eomwfoct7a2.o
2152:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\36f86gmzfqvqivyomtvjq2vqk.o
2153:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4d3fyvgz59gp7cp319bxgvfvy.o
2154:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\49rf5ps9ga9d2ftynwsk13ink.o
2155:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\49ptmdk14shp3akaykauv4v1w.o
2156:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\47cnvr0onqgxttg0k6qlbd1p9.o
2157:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\44o91lwq33eqv00edvada3gka.o
2158:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\3z0ip3q6ip6apj0z7zprpat34.o
2159:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4j8n9sopam81awitx0z6n4how.o
2160:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4fiohdytqi57ujxmaphk5puv8.o
2161:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4f7ul42nvw4hh77c8niwfbnq9.o
2162:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4n55ecci6o1lkoc1yp8qv5wp3.o
2163:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4kt1a1bgt55jqmr50ntni65c7.o
2164:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4nuyn33vcy23e1ef7rxqvrxkh.o
2165:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\abx838n8jx2173x4woln0y5ym.o
2166:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\abbq7g2trsomfxuhgery550k3.o
2167:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\a9f3lwxlzwi0xj691stqy98d0.o
2168:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\a4um0ps563816czwlgby8g6ru.o
2169:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\a3u4m976v5914i7gxmhnzg6p5.o
2170:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\a1nb74i8a3hqr2iug3qfd91lm.o
2171:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9z1hmxnilkvimyrk5c6sgucrc.o
2172:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9v8eziamf15f73jaa8yx35xsd.o
2173:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9utf9zgiy533nm4rordfa2uny.o
2174:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9rmq38rddvfx6gauv6n0pa4o5.o
2175:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9oq7yayk96rts53u9t8qf03dm.o
2176:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9ncgnyrdbdn9uphpfmpcwyjpc.o
2177:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\9lijdl0eu1o07cye8ci83ecuk.o
2178:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\avcsyezy2ci1zii9mszuf5h29.o
2179:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\auu92x0yf9w2bwwfj5pz73aq6.o
2180:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ajsfm9k8atdm2ok7lytspffuq.o
2181:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ajbvuo8tww1sdghu1attmfji0.o
2182:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\aeyb0w7dawdkzxc98jb7lln3r.o
2183:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\aehmxdj1r7dng73erpnbhh7ex.o
2184:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ac24d4cuudzet6g7dwo77uwi4.o
2185:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4oavfwy5hkp5827lc73h8qh26.o
2186:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4oeddflm346dhbw2prmbcihrt.o
2187:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\azaoy64u9w1pdtb4dc0r29q25.o
2188:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\aytyisqscg04w86hq9d9itxoc.o
2189:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ax1qhx8ce3umr75cruotxkbe2.o
2190:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\awc9msrnacqk7lfytc3enforq.o
2191:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\b4o0n2p7j51pdfgp8z0vph86d.o
2192:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\b3bgw5u4uihnlhp72q3hlm63y.o
2193:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\b30ufyz77ithgsygs7gk8mmbf.o
2194:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\b70ksrohxvb6g5akclrvz4fnv.o
2195:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\b7icgb44b6glw52fmhoi55n0a.o
2196:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8ff4jd7jy3chw37p45bupoxai.o
2197:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8bqpis2ztf34ff7o79al8u6w1.o
2198:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8bbyef00w2n8o0uqoeyeb3hig.o
2199:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\88wuw2kcm6l4htx551vh7r2m4.o
2200:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\84amca3234ggsdf46sjrqiix3.o
2201:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\848zjllii2dejst8aw19394vw.o
2202:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7yrbenhsi78pbl21atao5hxya.o
2203:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7xovxfk78fktt0kp6h3tuliwr.o
2204:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\7vneihyn4p4ttragtq0iotzev.o
2205:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8snyzpmqyjelypbfqwje961uj.o
2206:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8rrca1g220n2mlazyyr6y2nsu.o
2207:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8kcdvspc934krrta5ar2bf5y9.o
2208:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8icttzrnn26a8wj730elhoyjq.o
2209:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8w1z5l5yno7tag47dwad4yiwj.o
2210:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8ua5hq0ex85xalny0qq8hyk0h.o
2211:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bagy7wfuvfyzyp993a2isd8at.o
2212:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8xbp372u2399fqfqipxsyugc4.o
2213:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\8xlppg201zt4igvxjvcmvtemf.o
2214:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\evu1ktbl5c63er5bw1o7u0hi3.o
2215:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\evfgp13baxkbmynvhj06ix8ky.o
2216:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\eu7sjqbnqgu566k8i3ytnepbr.o
2217:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\etnd3qkel1ftmdj1qp9dhr3vh.o
2218:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ey7d2gmb5haply2mla6g96451.o
2219:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ex26ijxa62or58jfs72u5ry5d.o
2220:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\eyfy64rm0elcv9zuotyl2izyv.o
2221:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\5hdynz1rly32k6guke6odmrr5.o
2222:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\5h18kgc1v5owfq0pvbsme010r.o
2223:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\5d3sfd9b5m62831alez17tuha.o
2224:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\554n1prxbftgnp9akllqt7uwz.o
2225:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\54bs6tc4zkgysm6zvnig4at0g.o
2226:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bbq1zuutsd516vu5iqs2doesz.o
2227:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\91i2dcm50hss1xo9o1aoml7xx.o
2228:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\6bgejum73q8eb8ltrdfyditzm.o
2229:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\5oaxjtolllfnz88tor3r3qc9a.o
2230:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\5hvx9lu8i6v9vrucv6mj3twrk.o
2231:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\6e69mmh7l1i7rxzmmrcmbi3va.o
2232:dashboard\target\debug\deps\windows_sys-0d3d8593b502e0ec.d
2233:dashboard\target\debug\deps\windows_link-d2ef63ecef51002c.d
2234:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\6gecwnnr7mabpv9wio787vp7t.o
2235:dashboard\target\debug\deps\windows_link-54c7aa1677a9df5f.d
2236:dashboard\target\debug\deps\unicode_ident-5891a7e16edeb76f.d
2237:dashboard\target\debug\deps\tracing_core-556801fa8edcbf03.d
2238:dashboard\target\debug\deps\windows_sys-7600290494f884dc.d
2239:dashboard\target\debug\deps\windows_sys-6f0c0a35b9b04d90.d
2240:dashboard\target\debug\deps\windows_sys-c424545ffc992fce.d
2241:dashboard\target\debug\deps\windows_sys-c69f77c0d5a22915.d
2242:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bdxjot5hnscbxkwsscz8wa03y.o
2243:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9abd5x67dt6nq3vyl9zntiarn.o
2244:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9aw0v3tv481ubtygjocq3hkf3.o
2245:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bemmrxs5hf5sxilv7mtcdtao2.o
2246:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bep2p016rliwa9psuol4b17zk.o
2247:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9e02clpo7mzf01qz73dktoxiu.o
2248:dashboard\target\debug\deps\windows_sys-e6dc5cd6e254f699.d
2249:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\work-products.bin
2250:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\query-cache.bin
2251:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou2n5wub1-0y88d1t-1beatk785azv2r713dt8oqkb0\ezv4xll38n9oc1eqpgeze4p8a.o
2252:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\825bnz1b7727xg2vtwvqu5w2b.o
2253:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\7zr7c21vjghau18hi7t7cdjg5.o
2254:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\7vyclqqndzg8ku6czv5rfyz9u.o
2255:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\7tvje8mspg3e3h9k7ldhwk33d.o
2256:dashboard\target\debug\deps\zmij-a825a2c509402988.d
2257:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\7nqs28bunl9ttklw6shm6jqsa.o
2258:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\7i4z1355b5zc96sl17fbm74dh.o
2259:dashboard\target\debug\deps\zmij-7695cd89b4250926.d
2260:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\7fggpnaq1996pxegsapi6j1pr.o
2261:dashboard\target\debug\deps\windows_x86_64_msvc-c5c5726af64828cf.d
2262:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\79busr5gvqt6lgfmvqdfr9moo.o
2263:dashboard\target\debug\deps\windows_x86_64_msvc-0eab875a340cafdc.d
2264:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\6rlr2yuxnly3lca1qyi8qbqru.o
2265:dashboard\target\debug\deps\windows_targets-feb0185103ed2597.d
2266:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\6pthox2kbbl05uex34qfywi3f.o
2267:dashboard\target\debug\deps\windows_targets-b170585257b0d7b4.d
2268:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\8jhmxr2yo793kflby73ukbbac.o
2269:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\89lo6bc5bpmhne45jff9ppfyq.o
2270:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\86n434hyi8lu3xk47puza2dcg.o
2271:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\866q24t5nbk7v5qmi0ajut9ic.o
2272:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\82gs9t7mocp9w0cle7ncfwl8g.o
2273:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\8qnb4pb7t3lc6f0kfwy46kf7c.o
2274:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\8mvq9r0cl853kq7ekax0rs1mt.o
2275:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\8lww185tsrpz1atzkcjhod4jg.o
2276:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6c2tbxol0ryf8gment8r6eynr.o
2277:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\8zhfve159dptq3p99m10lksev.o
2278:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6bpjdm7j4ddpltfbxppsld53e.o
2279:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\90t5zhzddw38b3dtstf0rjv5l.o
2280:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6939u68c5culxtesmrgqkl34r.o
2281:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\66jdikhp7x2uzqmhcglldu5yx.o
2282:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\62lxne3i2ddf3hdemcbaad4hy.o
2283:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\60mdbuly0i6lmbhiqrhxpiuim.o
2284:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5vghrl3s8px1alj2oojpmn2nj.o
2285:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5ub9l6xz2y2zfiv2zby3ngw3j.o
2286:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5mvwu7h4lz7ti2v7kggb9s5ge.o
2287:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5tuue16esngjdw05dw6pin358.o
2288:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5iojxaeup2nlljtjonovut66a.o
2289:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5tkgp20en9fnps1ghboc7z3fo.o
2290:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5fdntem738ag10pz1tcuu3qae.o
2291:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5rv7yg7by5qhzjjujf0drviyc.o
2292:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5d5yjz66c6vvf6cspqz20pw8n.o
2293:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\5crpiwydvzqkidxtcrb9lhnwe.o
2294:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\50blrmpiktlehnym98myi1qck.o
2295:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4woljsxlosuk03f2nahazn6vt.o
2296:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\4oqzn3ko4puu9iebwv9acrkp9.o
2297:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6oakss3v2t1vj91blpyw1h0ox.o
2298:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6lyqkwgzckvpmjab189ia62so.o
2299:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\910fgragbjxuph3e4n2d7aco3.o
2300:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6lnsy20ezot63x8ohn3kvgr7c.o
2301:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6kn85rber3dpgahvtm704lccj.o
2302:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6je2bjbamekl7w8mv4sn50lzc.o
2303:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6gdgwutrckm2yzbd8aks05p0k.o
2304:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6e25bx88sr0o4v3wpldvrngtq.o
2305:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6cyqjprsipybe26cjfu692ode.o
2306:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6c55ij9l3lnjz3jer2q5dv7d6.o
2307:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6r9kwtbbbi6eqmbnih5ie9qms.o
2308:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6r7ond494vocloylmlmlnw0jr.o
2309:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6r67ylxjwrb4ghf24401fhqee.o
2310:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6pjfau86p31pe54whgc6a5zio.o
2311:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6p3x9xq3prlxx72xcwlct9xa6.o
2312:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6zuyidz9x3sfpqhmoofuth9ow.o
2313:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6z65oz3qblp5fktotrwi7fea1.o
2314:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6yt6d14kqdiin2yab0276i0k7.o
2315:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\718soofttnhkxvbhzk6fwafpr.o
2316:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\71dazcr4qhadfwb4s6fh7wto8.o
2317:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c8ls3awa17veuq0p0uro2zohk.o
2318:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c89uwclaksyslx6qs10s633ol.o
2319:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c89uafd46gb9bamand0ikekzk.o
2320:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c7r66q2tdf5xhpo3f1489pio4.o
2321:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c36u5vhb1capvpexx3l31uny5.o
2322:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c2y1ghsfyqxf47c15c9t0l625.o
2323:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c1ejr3g6wr6citzgnm393f1g4.o
2324:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c18urcwwsafc5upms3nnfmsgp.o
2325:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\c15m8gk4vmz3js307nrvsk83i.o
2326:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\by19kj0qy310s3f7jqyxr4gd0.o
2327:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bwz1qih3q4me4q95i0mw8t95j.o
2328:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bwkxo1h8ymu6c13qw9tv4kpjr.o
2329:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bung69enhk1go4nxbay9mtzdu.o
2330:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\btvfxt74it1huwyvfbjylawg4.o
2331:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bri0g1k18ffhdvrm2nw7i3b3m.o
2332:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bqyhwq7zepwq7930d8y697g6s.o
2333:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bqou3vrh3tn2w08nilvctkfrd.o
2334:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bpv5f0u1wjvk5h1l6nc7g68mf.o
2335:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\blpxykmqfu1oix0ggsxdv82zy.o
2336:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bj1sfygtkerwljsjgz353f8va.o
2337:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bi2rgyn3dfpxdndyllywxewpo.o
2338:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\bi088v8gytmpusz31w4v9iz8f.o
2339:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\91zquhh3f3o4capwnyqije9dn.o
2340:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\71dl5wmwhyi8eodv3xhdg5lmm.o
2341:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\92sygi4age7xlv1bqzjru62db.o
2342:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\71g9iehj5asatn8mine75dryz.o
2343:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\d5fdq60cfk2min8ftusnps7yo.o
2344:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\d3hf36wjq1c9ru9zw6m6ahlt2.o
2345:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\d20ysocuwiz7o2qgv164yub7p.o
2346:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\czydk7usxz8yin6szegzzntf2.o
2347:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\cyxh24700iy878uck99yrfn6i.o
2348:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ct896uvf4zhmsawjm3yqtlxx7.o
2349:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\cscgn0o89t96zy7djwkqzlqe9.o
2350:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\cq86trudh5eogfgrshdkpnc74.o
2351:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\cpa4d96jxl8h78nhr5m39fxvy.o
2352:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\coqhe5046h4a7wl5nccsgkr8p.o
2353:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\cfzma9cvyaqts80yfdcrbr4op.o
2354:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\di80ofusx392l328w48buk5du.o
2355:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\dep-graph.bin
2356:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\dd3pdlzknbs38ck8te4rs2qgl.o
2357:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\6h2pj4qncqnihblvj6t8zmy50.o
2358:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\d890u4nk02bp15p7p67evlpzp.o
2359:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\d6lh3xiizot6zakpss7untdfh.o
2360:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\d5ooh1606j1j93r0di04ddzza.o
2361:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\drm837plzrh4av06d417rl1u5.o
2362:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\dnkwqs1webnjvl4f5u9j967y8.o
2363:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\diiowtsjvzvyv567lqff0pkjj.o
2364:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\e10m39k7ut2689dx5qqo4atug.o
2365:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\dyaq3uvfxtw251xo6629kjpcb.o
2366:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\awc9msrnacqk7lfytc3enforq.o
2367:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\96uu9etjwk76uf6xlxn54rfpr.o
2368:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\avcsyezy2ci1zii9mszuf5h29.o
2369:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\auu92x0yf9w2bwwfj5pz73aq6.o
2370:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ajsfm9k8atdm2ok7lytspffuq.o
2371:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ajbvuo8tww1sdghu1attmfji0.o
2372:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\aeyb0w7dawdkzxc98jb7lln3r.o
2373:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\aehmxdj1r7dng73erpnbhh7ex.o
2374:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\a3u4m976v5914i7gxmhnzg6p5.o
2375:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ac24d4cuudzet6g7dwo77uwi4.o
2376:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\a1nb74i8a3hqr2iug3qfd91lm.o
2377:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\abx838n8jx2173x4woln0y5ym.o
2378:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9z1hmxnilkvimyrk5c6sgucrc.o
2379:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\abbq7g2trsomfxuhgery550k3.o
2380:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9v8eziamf15f73jaa8yx35xsd.o
2381:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\a9f3lwxlzwi0xj691stqy98d0.o
2382:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9utf9zgiy533nm4rordfa2uny.o
2383:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\a4um0ps563816czwlgby8g6ru.o
2384:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9rmq38rddvfx6gauv6n0pa4o5.o
2385:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9oq7yayk96rts53u9t8qf03dm.o
2386:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\723sqyktoy75j8lg75j5sjmu6.o
2387:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9ncgnyrdbdn9uphpfmpcwyjpc.o
2388:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9lijdl0eu1o07cye8ci83ecuk.o
2389:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9ffnqu6625uslmscofha291lr.o
2390:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\e43xw8g9kmbti06pvefd2lt9a.o
2391:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\9eewzx4ksmnz01zvturbbdaex.o
2392:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\e6gvhkfuk8qc0l2l4upectexb.o
2393:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bemmrxs5hf5sxilv7mtcdtao2.o
2394:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bdxjot5hnscbxkwsscz8wa03y.o
2395:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bbq1zuutsd516vu5iqs2doesz.o
2396:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bagy7wfuvfyzyp993a2isd8at.o
2397:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\b7icgb44b6glw52fmhoi55n0a.o
2398:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\b70ksrohxvb6g5akclrvz4fnv.o
2399:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\b4o0n2p7j51pdfgp8z0vph86d.o
2400:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\b3bgw5u4uihnlhp72q3hlm63y.o
2401:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\b30ufyz77ithgsygs7gk8mmbf.o
2402:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\azaoy64u9w1pdtb4dc0r29q25.o
2403:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\aytyisqscg04w86hq9d9itxoc.o
2404:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ax1qhx8ce3umr75cruotxkbe2.o
2405:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\74dl95rvu4ytxr5932a3l8sd5.o
2406:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bpv5f0u1wjvk5h1l6nc7g68mf.o
2407:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\blpxykmqfu1oix0ggsxdv82zy.o
2408:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bj1sfygtkerwljsjgz353f8va.o
2409:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bi2rgyn3dfpxdndyllywxewpo.o
2410:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bi088v8gytmpusz31w4v9iz8f.o
2411:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bep2p016rliwa9psuol4b17zk.o
2412:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\e8mgyzhl9oxteb34s2vnllwif.o
2413:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bri0g1k18ffhdvrm2nw7i3b3m.o
2414:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bqyhwq7zepwq7930d8y697g6s.o
2415:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bqou3vrh3tn2w08nilvctkfrd.o
2416:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bung69enhk1go4nxbay9mtzdu.o
2417:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\btvfxt74it1huwyvfbjylawg4.o
2418:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bwkxo1h8ymu6c13qw9tv4kpjr.o
2419:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\99pticvv0xye93o7kxnxfknyv.o
2420:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\75kqpe2cugbxxfnpsjnjmghlg.o
2421:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\egak4s0elhygc1zzr3k86qd54.o
2422:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\efjxnor6br6qmen4xma3ebm34.o
2423:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\edenk1cabsjrurazmsmkd9qbo.o
2424:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ed4srux0vqusxv5cwc3c6qek8.o
2425:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\eccezea41m598m68d23zqedc1.o
2426:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\eb29vw4cidahhl4yyry2ao5yq.o
2427:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\e9pkn99b2q6w8ra7vyv4t36wi.o
2428:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\e97llyb64nuoxgao13fkxvewp.o
2429:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\elac3wqwqkqw5xuoet63i9zr1.o
2430:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ela0g7z2x991m7m6hli4cblsx.o
2431:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\eku7lym3i2mjm5f4vmv4u6ptc.o
2432:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ekqeq96bsrdiewnfv3fm3t1o8.o
2433:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\egkcrp31rk4earlxg8dl7ggmq.o
2434:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\em7md17h6aoj07uy8dleujt31.o
2435:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\elw6111fdyseki2vq3379wx53.o
2436:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\emcsblhl9gijrf8a0uql2ympk.o
2437:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\emfktyidgl1tfs9639d9l6yjv.o
2438:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c7r66q2tdf5xhpo3f1489pio4.o
2439:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c36u5vhb1capvpexx3l31uny5.o
2440:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c2y1ghsfyqxf47c15c9t0l625.o
2441:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c1ejr3g6wr6citzgnm393f1g4.o
2442:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c18urcwwsafc5upms3nnfmsgp.o
2443:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c15m8gk4vmz3js307nrvsk83i.o
2444:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\by19kj0qy310s3f7jqyxr4gd0.o
2445:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\bwz1qih3q4me4q95i0mw8t95j.o
2446:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\emo8ur4f0afvqiix3yu5lzk46.o
2447:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\cfzma9cvyaqts80yfdcrbr4op.o
2448:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c8ls3awa17veuq0p0uro2zohk.o
2449:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c89uwclaksyslx6qs10s633ol.o
2450:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\c89uafd46gb9bamand0ikekzk.o
2451:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\cpa4d96jxl8h78nhr5m39fxvy.o
2452:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\coqhe5046h4a7wl5nccsgkr8p.o
2453:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\cq86trudh5eogfgrshdkpnc74.o
2454:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\cscgn0o89t96zy7djwkqzlqe9.o
2455:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9x3i6rdd58zuyn77mjn6lre9l.o
2456:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9qi9swy529y8qunf0lkh5k9ku.o
2457:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9q8kwn6ajon81sqp0v075dpq0.o
2458:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9l9ww0vd3thhoro1wkm9f1uug.o
2459:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9a483lfh482pbbpswd9fgsugz.o
2460:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\emtjgeluzdjo4b8k29iuhz9l8.o
2461:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ct896uvf4zhmsawjm3yqtlxx7.o
2462:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9ys4eiegyws58jxgwoifya4ms.o
2463:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9xhalfk4tlyf5atg0l0d2mcxf.o
2464:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9xayr2um2u04fwbnvlkvq7azj.o
2465:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\9zc265s6ajofigq8qp4e6j3o4.o
2466:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\a2cf0py4wjny1n12p6kfp2th8.o
2467:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7mbc4e3u81gm8d8lbrzlnuv34.o
2468:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7lrnleyiwc8igmxslyjv0qs4h.o
2469:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7hcgttgfu4mgz4azj7cxnr38u.o
2470:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7fv9o4s5gnos3cqq3ajzegc47.o
2471:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7fp9y8vzdx1tcmb6337d6i96t.o
2472:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7fmot5j1kuolfmwcwf46ybj9k.o
2473:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7f1tjnblf1stdwog5t1kjcgy6.o
2474:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7bfm5hpilxabb00kmlxxqmml9.o
2475:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\cyxh24700iy878uck99yrfn6i.o
2476:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7s5k5vorxmmmyoktzshvv9pjp.o
2477:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7ovvzeyu7yl0ehmpb81g9arbj.o
2478:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7mgep4n11iddx4qkaoj4u5z9b.o
2479:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7mcn4fw4m1hf6r0hcpbdqo7nc.o
2480:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7v6fqs6yjol0r0ivl9shx9ujh.o
2481:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\7txjdgfcex7iiho45fhoc6c6f.o
2482:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\a2zh543finocmqi1xcs8ucoel.o
2483:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\829yt5tz7ywwz5m60t8iphlxs.o
2484:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\80o6thozobca6q1c3wl1c79rh.o
2485:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\82p1e40y08tlgy8916alaiu93.o
2486:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\work-products.bin
2487:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\query-cache.bin
2488:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\f19dfqdqpa0figm6u61saz217.o
2489:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ezfadowtzoo7kuasa9gwml8nv.o
2490:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\ez58ssibuac8i6ru3xjc7wj0b.o
2491:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\exero2uj4yix6rjdwnd0arv7v.o
2492:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\etaj5cmgp7u8xn8sl2lfncyfu.o
2493:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\es7hdh8oo0jxtaei713783j43.o
2494:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\eq1nstn3iu7218ct2y7cva0jd.o
2495:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgicy80y-072btf8-8tsln194gama9bamklegm5ktn\en66prfzbn5gv89279xcm0s2f.o
2496:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\di80ofusx392l328w48buk5du.o
2497:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\dep-graph.bin
2498:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\dd3pdlzknbs38ck8te4rs2qgl.o
2499:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\d890u4nk02bp15p7p67evlpzp.o
2500:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\d6lh3xiizot6zakpss7untdfh.o
2501:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\d5ooh1606j1j93r0di04ddzza.o
2502:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\d5fdq60cfk2min8ftusnps7yo.o
2503:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\d3hf36wjq1c9ru9zw6m6ahlt2.o
2504:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\d20ysocuwiz7o2qgv164yub7p.o
2505:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\czydk7usxz8yin6szegzzntf2.o
2506:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\e10m39k7ut2689dx5qqo4atug.o
2507:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\dyaq3uvfxtw251xo6629kjpcb.o
2508:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\drm837plzrh4av06d417rl1u5.o
2509:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\dnkwqs1webnjvl4f5u9j967y8.o
2510:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\diiowtsjvzvyv567lqff0pkjj.o
2511:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\e8mgyzhl9oxteb34s2vnllwif.o
2512:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\e6gvhkfuk8qc0l2l4upectexb.o
2513:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\e43xw8g9kmbti06pvefd2lt9a.o
2514:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\e97llyb64nuoxgao13fkxvewp.o
2515:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\e9pkn99b2q6w8ra7vyv4t36wi.o
2516:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\bnlwnejwpnzm40okrmdvhkp9a.o
2517:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\biyt1x1t3txkpm80xieev39ex.o
2518:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\bh1cc1r6y1rnumr1s0dfzcbq3.o
2519:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\bd382ireot55koffltn56vyff.o
2520:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\bahz6dcuoh5xcci224h08754z.o
2521:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\artvevlcvm2dl98w91dgbo95l.o
2522:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\aefelfbe7xcrpszhn8n8kb48d.o
2523:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\a6e7fc83dy8mozt2a0i5ox22v.o
2524:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\c9n75iah8qv54e7aabhvvhq7p.o
2525:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\bxkq0p17p7h5rk1hpdku8yjfj.o
2526:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\bvc4a3qghk0dfeaoeih4fhpzb.o
2527:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\btkfhmvsds3qldtkf861dqnqy.o
2528:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\cob354uiriym8zfois33dyrny.o
2529:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\cflje3n7w9reko0me1j4szm6z.o
2530:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\eb29vw4cidahhl4yyry2ao5yq.o
2531:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\cr62elfmf5m40bk77t5myb23v.o
2532:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8jhn47e5tw0aomjqgeux5h0dh.o
2533:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8gsqwibvpfuivr1wg968ujlig.o
2534:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8g771ja7hqhoayhhpdt1k4xkk.o
2535:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8fsfmea9tagotgcm0ujcll0r3.o
2536:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8ei0ioxcz5e8tzhwjbd7gnvdz.o
2537:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8dbsrqzcs9q3cjxdgv5q3c16r.o
2538:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8aebbkp1ecvfauur29rm9ooy5.o
2539:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\85ob8ju0gfkqik05ne3m1vtky.o
2540:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\859b0zritbfflcq0qocni02c9.o
2541:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8502q1y6ealk23lwokcjc2a3v.o
2542:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\83yn10di8ctnixilhljnzwep2.o
2543:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\ct8ip31yn6h8nkaxs4do3lwok.o
2544:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8q04ubba2ulkz4xebzskfe1ch.o
2545:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8ptb6vc5cjzizpqqoieo6v2pv.o
2546:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8ph9dcp1u2dre8ifdzzavprxk.o
2547:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8p3q0bydfjl81gwz5wgyakrj2.o
2548:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8n47nwkuqksertyswihvic7s9.o
2549:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\93mzpwwuxxt1n08zw54m8qd52.o
2550:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\911ixnh0s8sqevd24xjzhlqh3.o
2551:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\8wbw8lokybfisitm6bntpsb10.o
2552:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\eccezea41m598m68d23zqedc1.o
2553:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\cxb7htuttdkuwzmwoofcp93ua.o
2554:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\983icmn3fqs4hksfbjb5h498m.o
2555:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\93z8zqyl1hn2ufa2gh7fq0rkl.o
2556:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9apooys0b28agd2za2xu1c9fx.o
2557:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\work-products.bin
2558:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\query-cache.bin
2559:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\f19dfqdqpa0figm6u61saz217.o
2560:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ezfadowtzoo7kuasa9gwml8nv.o
2561:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ez58ssibuac8i6ru3xjc7wj0b.o
2562:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\exero2uj4yix6rjdwnd0arv7v.o
2563:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\etaj5cmgp7u8xn8sl2lfncyfu.o
2564:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\es7hdh8oo0jxtaei713783j43.o
2565:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\eq1nstn3iu7218ct2y7cva0jd.o
2566:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\en66prfzbn5gv89279xcm0s2f.o
2567:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\emtjgeluzdjo4b8k29iuhz9l8.o
2568:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\emo8ur4f0afvqiix3yu5lzk46.o
2569:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\emfktyidgl1tfs9639d9l6yjv.o
2570:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\emcsblhl9gijrf8a0uql2ympk.o
2571:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\em7md17h6aoj07uy8dleujt31.o
2572:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\elw6111fdyseki2vq3379wx53.o
2573:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\elac3wqwqkqw5xuoet63i9zr1.o
2574:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ela0g7z2x991m7m6hli4cblsx.o
2575:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\eku7lym3i2mjm5f4vmv4u6ptc.o
2576:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ekqeq96bsrdiewnfv3fm3t1o8.o
2577:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\egkcrp31rk4earlxg8dl7ggmq.o
2578:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\egak4s0elhygc1zzr3k86qd54.o
2579:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\efjxnor6br6qmen4xma3ebm34.o
2580:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\edenk1cabsjrurazmsmkd9qbo.o
2581:dashboard\target\debug\incremental\pipeline_cockpit-1umdc1sk0qw43\s-hoxgu0qemb-0t9hgrr-8ahqrg4wh0v7smppec4jorctu\ed4srux0vqusxv5cwc3c6qek8.o
2582:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dvg6tyfz5y3rgjiew9xvlj2so.o
2583:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dvfzu1a88jw8lsza21htmmbet.o
2584:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dtmkdrghwklpj81utk8qbk90v.o
2585:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dnckv6ghrqfgcw82ljluhldnd.o
2586:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dmix2ei2vuc0gg1hsqpj7fih0.o
2587:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dmgu2af45ndmbvrpgplwodupp.o
2588:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dep-graph.bin
2589:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\danzzjqi2hhzv1e8wcacyryw7.o
2590:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\d8i4cyc7v9kz5ppwouc0nag8v.o
2591:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\d7zy89hcgnofetzyclhowjy9r.o
2592:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\d5ag8geexlpotab3pwuvfg7fo.o
2593:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\d26prd0is0fr4u0tohotuosmo.o
2594:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\d0k15zfdaohw2vvlev37kxlq5.o
2595:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\ebg5qnd3w5qrm3972tzt7yvph.o
2596:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\eb7gkcd277fr4jxd83v7u4isb.o
2597:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\ea07wxhid0k29g9213tq1sjp0.o
2598:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\e7gid1uisoxlrbkzx6as8n8v5.o
2599:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\e7eld2xf2cm23noior9xahczs.o
2600:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\dyjleoogcmla0frrfwz6juqsu.o
2601:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\erpq12ukwjl5l9nh1m24svlun.o
2602:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\en5scta7ruawnr46rlw78t1db.o
2603:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\emkfjaqfq66esvdgu3wu2zsai.o
2604:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\query-cache.bin
2605:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\ewawxt87ghjdhh6fjyp0yuvla.o
2606:dashboard\target\debug\incremental\pipeline_cockpit-2ove0dwsq0v4c\s-hoxgw3lzoa-1syyo0g-cjex3gg26xtd06x4gfzomal0v\work-products.bin
2607:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\aof0wayqsnw6bxczie3bjd7f1.o
2608:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\ajlyq1h5bxwlvnq7b98t29ej3.o
2609:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\aiil7khg6yiwn0hphnz20gr3g.o
2610:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\ahdjlfupvr6laixu5qokt0kqt.o
2611:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\agtc2ea1js6zgl9eyi7x5rwzh.o
2612:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\adfaqrxrnvewpzgbrhh814cos.o
2613:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\abo60r34imfmef1ujeuygw3x0.o
2614:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\a8n5lpl9wyfl76ye5c6vw4419.o
2615:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\a7gxfauf8o07kpf28gh7g3w4n.o
2616:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\a6r1bal87sq6nevx942n9gls9.o
2617:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\a6q03m19lbucew8w4csdnqvw8.o
2618:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\a3o8ika2982kvsyy5bo129uao.o
2619:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\a20drg1h01zh9kanzbbm158id.o
2620:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9yvxs9g2u3sbivjlz44uvl9h6.o
2621:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9ye1l8hcx9ewh3cqfs27ed7qi.o
2622:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9ujalh8kkcogs83i4b0nwfq2t.o
2623:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9qv5ciebqcjh9jam122dijmve.o
2624:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9pzwyejyvm6syn0dzgrpasplx.o
2625:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9p322fvqozfnf0bu3vw8vcotv.o
2626:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9kggqbhlm8agbkpwyjyg4jvwd.o
2627:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9k04jgykphkhd3eu1ggkzlti9.o
2628:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\9h0zuqq92zzhz0kh7av1ivxjx.o
2629:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\br0q5sg50p1zxydh1p2fy6jcy.o
2630:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\bpah1tniu4h8izi89b5i6tcl6.o
2631:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\bny4rsiyqprjrrdb5jy8z473a.o
2632:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\blyo6bk9io22rs5aywtue8j5u.o
2633:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\bey6okxh98v54hsq79tu5lut0.o
2634:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\beo29f0z9le0ptij6tgja528q.o
2635:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\b52svsutbxl67lx9cjty3edtb.o
2636:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\b382se678cp7vapetvsy41ydk.o
2637:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\b08ies16qwfh8v7yfcxdx75cr.o
2638:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\au9nql3hh93c01brz084iew4e.o
2639:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\asn5yev6y2a1xac4o2jg5cs6w.o
2640:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\aroutpytl7ct6vdgmzmpsnqtk.o
2641:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cbve8j1f2cle966aq2fuqcqcf.o
2642:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cb4e8zfk1g5cdns454381cbix.o
2643:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\c4q3xw05fzkl04nmyn65wpgc6.o
2644:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\c33rrkui0zwgn6tzc9j2hu5ro.o
2645:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\byqx9barmc9a12zcxn3qwm2u7.o
2646:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\br2qcp009gqohltew40pql18x.o
2647:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cerxe1faebsmy7uroyesvhcxb.o
2648:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cer11s06achurt8xl9303yo3n.o
2649:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cea8fxmt9wqex3kc4mupq63i0.o
2650:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cmbmpcoxbq84ed2xl1v0pzba2.o
2651:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cm5h8ujuf9bw0c0xomjt2v659.o
2652:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\coytgv0562dv87ein3cy7319j.o
2653:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\csrey693i8a0ha1fbwr7awsy2.o
2654:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cs4jcb44h1jv8mz11jbhdhep0.o
2655:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cruvgq9nhec5j980lva4op2lk.o
2656:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cvfamr55e92c3oh3osfy45529.o
2657:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cuszg5pit8juj26yo1mwpwm8g.o
2658:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cywzsdfhjfwlggs0dasi342i1.o
2659:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\cz009ayzlc6uplolq8c6e7vtv.o
2660:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\work-products.bin
2661:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\query-cache.bin
2662:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\f0t5s0advrjwy015umq7gvm4x.o
2663:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\ezv4xll38n9oc1eqpgeze4p8a.o
2664:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\eyfy64rm0elcv9zuotyl2izyv.o
2665:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\evu1ktbl5c63er5bw1o7u0hi3.o
2666:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\evfgp13baxkbmynvhj06ix8ky.o
2667:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\eu7sjqbnqgu566k8i3ytnepbr.o
2668:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\etnd3qkel1ftmdj1qp9dhr3vh.o
2669:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\epz5mzjxsxbdk8avrrs60k8ov.o
2670:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\epdby75s69eww1ckuwar3qids.o
2671:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\eog274aw4skfbufzvx728lceg.o
2672:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\ej3e3yms6en74evq47rxzao4t.o
2673:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\egv05xcakjj9tb8exdtv51wyz.o
2674:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\egqw0t006k0xbng0bt0ifgwuu.o
2675:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\efcz10v8vw3dplj2k7ss7131o.o
2676:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\e8y37m0do5zop36i75wszqb1a.o
2677:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\e8ahn0itx8bn0vbmy4csrz519.o
2678:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\e7ctnddxmtxpb7laf1mhub47u.o
2679:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\e57bw9qpdg8eqjmeikji9psxi.o
2680:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\e34pw7f5bb6yhs4enn3qz5c3y.o
2681:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\e2rd4n6mebr58x6vogdnto0oy.o
2682:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\e0q73krsmdu0b50mxjl0zgdkx.o
2683:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dz2rfs2zia6wt42i3fco5oxg6.o
2684:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dwwg90ndazv74im7ky6ryk0l5.o
2685:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dt7sms8639k4txer96dmbem4p.o
2686:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dsbg6nzb1se7qnyj924x1lggh.o
2687:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dpyd4pp6hsp4yarpapa0gp2yh.o
2688:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dp5uijzldjk6y8l8wk4500q2k.o
2689:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dp1o6sv2nbdt92sieimpkd3qx.o
2690:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dmz880tzunetpuyh442fna2li.o
2691:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dm49puzw80fgujpozsv3n774u.o
2692:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dm2c183dpqvfkoclhni90ozqt.o
2693:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dlqy6cqsk7tdq28gnksmb68wy.o
2694:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dk96lf8sbnyxbrvr69gd9y2bf.o
2695:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dhrzrgf1m23l633n5sclvjite.o
2696:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dhet0hj1q8ebyuafcpt5o9hth.o
2697:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dfnu0qup6qx26tgakf53zczs2.o
2698:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dfgsv602tppvjtp13lf2lke99.o
2699:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dfcn1obsojmnxa7vn9e5lc58t.o
2700:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dep-graph.bin
2701:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\dd6wt1831bampisevx3kbcu2z.o
2702:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\d8lt9udmom6sr1mbtv6v2t098.o
2703:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\d300wc3vmxd4glsz371wbw4kp.o
2704:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\d2e0lt2lbxt0irlrr5dr8b360.o
2705:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\czmdajjttws1eh9j48flgw4oa.o
2706:dashboard\target\debug\incremental\pipeline_cockpit-2lwmkffphnyma\s-hou1vcsn6w-0dcd36q-8or2vkn88hzbnw1q4b4dw9dy5\czgn1ot3glz49rl2iqhkk9lqi.o
2707:
2708:hook: PreToolUse
2709:hook: PreToolUse
2710:hook: PreToolUse
2711:hook: PreToolUse
2712:hook: PreToolUse
2713:hook: PreToolUse
2714:hook: PreToolUse
2715:hook: PreToolUse
2716:hook: PreToolUse
2717:hook: PreToolUse
2718:hook: PreToolUse
2719:hook: PreToolUse
2720:hook: PreToolUse
2721:hook: PreToolUse
2722:hook: PreToolUse
2723:hook: PreToolUse
2724:hook: PreToolUse
2725:hook: PreToolUse
2726:hook: PreToolUse
2727:hook: PreToolUse
2728:hook: PreToolUse
2729:hook: PreToolUse
2730:hook: PreToolUse
2731:hook: PreToolUse
2732:hook: PreToolUse
2733:hook: PreToolUse
2734:hook: PreToolUse
2735:hook: PreToolUse
2736:hook: PreToolUse
2737:hook: PreToolUse
2738:hook: PreToolUse
2739:hook: PreToolUse
2740:hook: PreToolUse
2741:hook: PreToolUse
2742:hook: PreToolUse
2743:hook: PreToolUse Completed
2744:hook: PreToolUse Completed
2745:hook: PreToolUse Failed
2746:hook: PreToolUse Failed
2747:hook: PreToolUse Failed
2748:hook: PreToolUse Completed
2749:hook: PreToolUse Completed
2750:hook: PreToolUse Completed
2751:hook: PreToolUse Completed
2752:hook: PreToolUse Failed
2753:hook: PreToolUse Failed
2754:hook: PreToolUse Failed
2755:hook: PreToolUse Completed
2756:hook: PreToolUse Completed
2757:hook: PreToolUse Completed
2758:hook: PreToolUse Completed
2759:hook: PreToolUse Failed
2760:hook: PreToolUse Failed
2761:hook: PreToolUse Failed
2762:hook: PreToolUse Completed
2763:hook: PreToolUse Completed
2764:hook: PreToolUse Completed
2765:hook: PreToolUse Completed
2766:hook: PreToolUse Failed
2767:hook: PreToolUse Failed
2768:hook: PreToolUse Failed
2769:hook: PreToolUse Completed
2770:hook: PreToolUse Completed
2771:hook: PreToolUse Completed
2772:hook: PreToolUse Completed
2773:hook: PreToolUse Failed
2774:hook: PreToolUse Failed
2775:hook: PreToolUse Failed
2776:hook: PreToolUse Completed
2777:hook: PreToolUse Completed
2778:exec
2779:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '.' docs/AUDIT-2026-12-10.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
2780:exec
2781:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '.' tasks/CINEMATIC-UPGRADE/claude-codex.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
2782:exec
2783:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '.' docs/SCORECARD-2026-12-10.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
2784:exec
2785:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '.' docs/MIGRATION-PLAN-2026-12-10.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
2786:exec
2787:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '.' docs/RESEARCH-REGISTER-2026-12-10.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
2788: succeeded in 1099ms:
2789:1:# Repository Audit — 2026-12-10
2790:3:Read-only audit of FFPmeg-n8n as a cinematic AI video production engine, before any
2791:4:architectural change. Every finding cites source, not documentation. Baseline commands were
2792:5:executed on 2026-12-10 in this worktree; nothing was rendered, uploaded, or paid for.
2793:7:## 0. Method and baseline evidence
2794:9:| Check | Command | Result |
2795:10:|---|---|---|
2796:11:| Offline Python suite | `./.venv/Scripts/python.exe -I -m unittest discover -s tests` (in `pipelines/blender_kie`) | **129 tests, OK**, 21.0 s, exit 0 |
2797:12:| Short-episode dry run | `short_pipeline.py plan --series series/business-collapse-short-001/series.json --dry-run --previz-provider sculta` | **$2.41**, 6 KIE tasks (432 credits), 1,244 TTS chars, 2,256 frames / 94.0 s, `within_budget: true` |
2798:13:| 8-minute dry run | `long_pipeline.py plan --series series/business-collapse-001/series.json --dry-run` | **$16.65**, 32 segments, 11,616 frames, `within_budget: true` |
2799:14:| Working tree | `git status --porcelain` | clean; HEAD `fa5067f` |
2800:15:| Dashboard | Rust + interaction suites | not re-run in this audit (recorded green 2026-12-06: 11 Rust, 13 interaction tests) |
2801:16:| Live paid run | — | **never executed**; blocked per ticket record (ElevenLabs free tier, JANCTION balance) |
2802:18:One non-fatal `UnicodeDecodeError` appeared in a subprocess reader thread during the suite
2803:19:(cp1252 decode of provider/ffmpeg output). `long_pipeline._run` is safe (`encoding="utf-8",
2804:20:errors="replace"`, `long_pipeline.py:710-713`); the unsafe calls are `sculta_previz.py:76` and
2805:21:`pipeline.py:269`, both `text=True` with no `encoding`. Cosmetic today, but it is the same
2806:22:class of defect as the earlier `janction-render` Windows shim bug.
2807:24:## 1. Inventory
2808:26:| Area | Files | Size | Runtime role |
2809:27:|---|---|---|---|
2810:28:| Shared pipeline core | `pipelines/blender_kie/long_pipeline.py` | 2,507 lines | validation, budget ledger, previz, TTS, clips, assembly, checks, CLI |
2811:29:| CLI variant | `short_pipeline.py` | 74 lines | thin argparse over the core, 1–32 segments |
2812:30:| Previz — Blender | `build_scene.py` | 194 lines | JSON spec → generated `bpy` script → JANCTION |
2813:31:| Previz — Sculta | `sculta_previz.py` | 112 lines | one still per shot via `npx sculta-3d@0.4.6`, then ffmpeg `zoompan` motion |
2814:32:| Previz — Forma | `forma_preview.py` | 134 lines | offline 4-view proxy, opt-in `--forma-preview` |
2815:33:| Provider client | `pipeline.py` | 323 lines | KIE payload, upload, createTask, poll, download |
2816:34:| Title cards | `title_card/` (Rust, fframes) | crate | wired only via `FFRAMES_CARD_BIN` (`long_pipeline.py:766-773`), default off |
2817:35:| Dashboard | `dashboard/src/main.rs` (1,493), `static/index.html` (765), `probe.py` (97), `tests/` (255) | — | read-mostly control plane; CLI is authoritative |
2818:36:| Tests | 4 Python modules + probe test + interaction test | 20 classes, 132 `test_` methods (129 collected) | validation, ledger, resume, bindings, CLI, sculta |
2819:37:| n8n workflows | `workflows/*.json` (9) | — | social/video generation pipelines; unrelated to the cinematic pipeline |
2820:38:| Docs/research | `docs/` (25 files), root plans | — | plans, reviews, provider research, ADR |
2821:40:## 2. Reconstructed runtime (from source)
2822:42:```
2823:43:series.json ──validate_series──┬─ estimate() ── plan / preflight (network-gated)
2824:44:                               ▼
2825:45:        init_run → series.snapshot.json, approval.json, ledger.json, uploads.json
2826:46:                               ▼
2827:47: stage_previz: derive_scene_spec → build_scene_script (bpy) → JANCTION → normalize 360f
2828:48:               (or stage_previz_sculta: sculta still → ffmpeg zoompan → 360f)
2829:49:                               ▼
2830:50: stage_voice: ElevenLabs TTS per chunk → trim/pad to 15 s → voice receipt + binding
2831:51:                               ▼
2832:52: stage_clips: upload previz to KIE CDN → kie_payload(seedance-2-mini 480p) → poll → download
2833:53:                               ▼
2834:54: stage_assemble: title + clips + outro concat; narration + lead/tail silence mux
2835:55:                               ▼
2836:56: check_run: frames, dimensions, fps, codecs, stereo, loudness −16..−12 LUFS, black runs,
2837:57:            silence, order mapping, SHA256 bindings, final hash
2838:58:```
2839:60:Durable state per run: `series.snapshot.json`, `approval.json` (budget, plan hash, review
2840:61:binding, previz provider), `ledger.json` (intent → committed / failed / unknown, with
2841:62:reservations), `uploads.json` (KIE URLs + expiry), `long-run.json` (provider records + hashes),
2842:63:`assembly.json` (per-segment clip/voice hashes), `REPORT.json`, `lock`.
2843:65:What is genuinely strong and must be preserved:
2844:67:- **Financial safety.** Every paid action reserves first; an unknown outcome is recorded and
2845:68:  blocks resume until `reconcile` (`long_pipeline.py:527-643`, `1684-1706`). Preflight refuses
2846:69:  to start on low balance, missing keys, low disk, or a quote above the authorized budget
2847:70:  (`2191-2288`).
2848:71:- **Artifact integrity.** Accepted previz/clips are hash-bound; a substituted file refuses to
2849:72:  proceed rather than silently rewriting provenance (`1168-1205`, `1634-1681`, `1926-1953`).
2850:73:- **Content release gate.** An APPROVED `REVIEW.md` verdict binds LF-canonical hashes of
2851:74:  `script.md` and `series.json`; any edit blocks a paid run (`373-410`, `2339-2350`). This is
2852:75:  stronger than anything the Chase AI workflow has.
2853:76:- **Resumability.** Resume reads only the persisted snapshot; local previz re-renders on a
2854:77:  revision bump without touching paid state (`1328-1361`).
2855:78:- **Provider-error hygiene.** Credentials are redacted from errors; a definite 4xx TTS
2856:79:  rejection releases its reservation instead of wedging the run as unknown.
2857:81:## 3. Findings register
2858:83:Severity: **P0** blocks the cinematic goal · **P1** blocks quality/scale · **P2** debt.
2859:84:Status: **confirmed** = re-read in source during this audit; **documented** = asserted by a
2860:85:prior record, not re-executed here.
2861:87:| ID | Sev | Finding | Evidence | Status |
2862:88:|---|---|---|---|---|
2863:89:| F-01 | P0 | Previz geometry is four generic primitives (plane, sphere head, cylinder body, cube companion). The shot `prompt` is validated but **never used to build geometry**. | `build_scene.py:139-159`; `long_pipeline.py:270-281` | confirmed |
2864:90:| F-02 | P0 | Camera vocabulary is four moves with fixed hard-coded endpoints; no tracking, dolly, pull, crane, or per-shot framing. | `build_scene.py:7`, `97-102`; `sculta_previz.py:21` | confirmed |
2865:91:| F-03 | P0 | Sculta "previz" is a single still PNG faked into motion by ffmpeg `zoompan` — parallax illusion, not a camera path; it cannot show object or character motion. | `sculta_previz.py:86-106` | confirmed |
2866:92:| F-04 | P0 | No character animation or object interaction: the only keyframes are camera location at frame 1 and FRAMES. | `build_scene.py:191-193` | confirmed |
2867:93:| F-05 | P1 | Segment duration fixed at 15 s in constant, validation, derivation, normalisation, assembly. Variable shot length is impossible without schema change. | `long_pipeline.py:35-43`, `192-193`, `278`; `short_pipeline.py:17` | confirmed |
2868:94:| F-06 | P0 | No character, location, or prop reference system. `references[]` accepts only pre-uploaded KIE CDN URLs; nothing generates, stores, hashes, versions, or reuses an asset. | `build_scene.py:13-56`; series fixture | confirmed |
2869:95:| F-07 | P1 | Prompt compilation is a fixed concatenation: prompt + Action/Camera/Dialogue/Sound/Avoid + constant style suffix. No provider-specific compilation, no reference tagging (`@image1`), no negative-constraint model. | `pipeline.py:33-56` | confirmed |
2870:96:| F-08 | P0 | Video generation hard-coupled to KIE: one model id, resolution, aspect ratio, duration range; direct HTTP calls; no provider interface. | `pipeline.py:25-26`, `59-91`; `long_pipeline.py:194-204` | confirmed |
2871:97:| F-09 | P1 | Quality checks are mechanical only. No narrative, character, camera, motion, or continuity assessment of any kind. | `long_pipeline.py:1956-2041` | confirmed |
2872:98:| F-10 | P1 | Shot repair is not a workflow. Retry only for provider terminal failure, capped at 2, all-or-nothing per shot; no post-QC selective regeneration, no per-shot approval, no creative retry budget. | `long_pipeline.py:1684-1827` | confirmed |
2873:99:| F-11 | P2 | README stale: claims 84 tests (actual 129) and status text predating the sculta provider and parameterised CLI. | `README.md:101`, `51-52` | confirmed |
2874:100:| F-12 | P2 | Two subprocess calls decode child output with the console code page; they raise `UnicodeDecodeError` in a reader thread instead of failing cleanly. | `sculta_previz.py:76`; `pipeline.py:269` | confirmed (observed) |
2875:101:| F-13 | P2 | Price constants duplicated as literals in the dashboard `/api/prices`; labelled fallback, but can drift. | `long_pipeline.py:55-62`; `dashboard/src/main.rs:755-791` | confirmed |
2876:102:| F-14 | P1 | n8n cannot invoke the cinematic pipeline; no workflow references blender, janction, or either entry point. | `grep -l` over `workflows/*.json` → no matches | confirmed |
2877:103:| F-15 | P1 | Dashboard lacks shot timeline, asset browser, previz preview, quality review, selective regeneration, final-video playback. Routes: state, series, plan, preflight, prices, plan-doc, run-state, job, cancel, validate, save, run. | `dashboard/src/main.rs:1311-1323` | confirmed |
2878:104:| F-16 | P2 | FFrames title cards exist only behind an optional env var and are absent from the default path; default card is a solid colour. | `long_pipeline.py:763-782` | confirmed |
2879:105:| F-17 | P1 | Series schema has no shot duration, character/location/prop ids, transitions, audio cues beyond narration, or per-shot negative constraints. | series fixture; `long_pipeline.py:181-267` | confirmed |
2880:106:| F-18 | P1 | No live end-to-end run has ever completed. Episode is content-APPROVED but blocked on ElevenLabs paid tier and JANCTION balance; zero clips generated. | `series/.../REVIEW.md:406-443`; `tasks/DASHBOARD-SHORT/claude-codex.md` | documented |
2881:107:| F-19 | P2 | Documented `-I` usage is valid only for `-m unittest`; `python -I short_pipeline.py …` fails because `-I` implies `-P`. | observed during this audit | confirmed |
2882:108:| F-20 | P2 | 15 s is baked into cost math (`KIE_BILLED_SECONDS_PER_TASK = 30`, one task per segment); variable duration changes billing, not just frame math. | `long_pipeline.py:58-61`, `291-314` | confirmed |
2883:109:| F-21 | P1 | No benchmark harness. Episode comparisons exist only as prose in review records; nothing measures previz time, tokens, regeneration cost, or human intervention. | absent from source and docs | confirmed |
2884:110:| F-22 | P2 | `plan_hash()` hashes the plan document, not the plan output; the name overstates what it binds. | `long_pipeline.py:444-450` | confirmed |
2885:111:| F-23 | P1 | Duration validation is model-blind: the code accepts 4–30 s for every KIE model, but `seedance-2-mini` supports **4–15 s** only (4–30 s belongs to `seedance-2-5`). Latent today because every segment is 15 s; it becomes live the moment variable duration lands. | `pipeline.py:63-64`; `pipeline.py:77`; `docs/RESEARCH-REGISTER-2026-12-10.md` R-06 | confirmed (source); upstream limit from provider docs |
2886:113:### Verdict on the preliminary deficiency list
2887:115:All ten preliminary findings are **confirmed**, several worse than stated: the narrative prompt
2888:116:is not an input to geometry at all (F-01); there is no character animation rather than
2889:117:insufficient animation (F-04); semantic validation does not exist rather than being weak (F-09).
2890:119:## 4. Gap analysis against the Chase AI workflow
2891:121:Source: `docs/VIDEO_INTELLIGENCE_PACKAGE.md`; provider claims spot-checked in
2892:122:`docs/RESEARCH-REGISTER-2026-12-10.md`. Comparison is capability, not tool brand.
2893:124:| Capability | Chase AI (Three.js + HyperFrames + HappyWan) | This repo today | Verdict |
2894:125:|---|---|---|---|
2895:126:| Geometry from shot description | bespoke Three.js per shot | 4 primitives, fixed | **Adopt the idea, not the stack** |
2896:127:| Camera expressiveness | orbit/pan/dolly/push/tracking per shot | 4 fixed presets | Improve |
2897:128:| Deterministic timeline | frame-based, headless Chrome → MP4 | frame-based, Blender/ffmpeg → MP4 | Equivalent; keep |
2898:129:| Character consistency | character sheets + reference images | none | Adopt |
2899:130:| Location plates | generated empty locations | none | Adopt |
2900:131:| Prompt composition | ~11k chars, `@video1/@image1` tags, audio design, exclusions | one paragraph + suffix | Adopt the structure |
2901:132:| Long single-pass clips | HappyWan up to 45 s @1080p | Seedance 2 Mini, 15 s @480p | Defer until benchmarked |
2902:133:| Shot repair | regenerate one flawed clip, splice with ffmpeg | full retry only | Adopt |
2903:134:| Cost/time accounting | creator anecdote; credit math disputed in the package | ledger, per-operation cost, unknown reconciliation | **Keep ours; stronger** |
2904:135:| Review gate | none | hash-anchored APPROVED verdict | **Keep ours; strictly better** |
2905:136:| Resumability | none described | snapshot + ledger + reconcile | **Keep ours** |
2906:137:| Local footprint | headless Chrome + Node on the laptop | no local render | Keep no-local-render; benchmark before changing |
2907:139:Transferable assets: scene-specific geometry, explicit camera language, persistent reference
2908:140:assets, structured long prompt, single-shot regeneration. Its economics are unverified (the
2909:141:package flags a 100 vs ~168.75 credit discrepancy for the same 25 s film) and its access
2910:142:artifacts are unrecovered. None of it justifies replacing the existing financial and integrity
2911:143:machinery.
2912:145:## 5. Retain / improve / replace / defer
2913:147:**Retain (do not touch without a failing test):** ledger and unknown-outcome reconciliation;
2914:148:preflight; hash-bound artifacts; REVIEW gate; snapshot resume; redaction; dashboard-as-view
2915:149:with the CLI as single source of truth; no-local-render rule.
2916:151:**Improve:** scene spec (F-01, F-02, F-04, F-17); prompt compiler (F-07); quality checks
2917:152:(F-09); repair loop (F-10); dashboard (F-15); n8n invocation (F-14); variable duration
2918:153:(F-05, F-20); reference asset store (F-06); benchmark harness (F-21); two subprocess calls
2919:154:(F-12); README (F-11).
2920:156:**Replace:** nothing wholesale. KIE stays the default video backend; Blender/JANCTION and
2921:157:Sculta stay optional previz backends until a benchmark says otherwise.
2922:159:**Defer:** Three.js + HyperFrames as a previz backend; HappyWan/Higgsfield adapters; grouped
2923:160:multi-shot generation; local rendering. Each needs a measured benefit first, and each can be
2924:161:introduced behind the provider interface this plan adds.
2925:163:## 6. Risks the upgrade must not amplify
2926:165:1. **Silent quality failure.** Every gate can pass on a visually wrong video. Semantic scoring
2927:166:   without human checkpoints converts a visible gap into false assurance.
2928:167:2. **Provider lock-in through constants.** Cost math, duration and payload shape live in one
2929:168:   module; a second provider must not fork the ledger.
2930:169:3. **Prompt injection through creative text.** Shot descriptions, reference names and model
2931:170:   outputs are untrusted. Generated `bpy` source and ffmpeg filter strings must stay
2932:171:   whitelisted and never interpolate free text (already the rule in
2933:172:   `.claude/rules/blender-kie.md`; keep it as geometry becomes richer).
2934:173:4. **Benchmark dishonesty.** Every comparison states what was measured, on which provider, on
2935:174:   which date, and what was unavailable. Blocked criteria are marked blocked, never passed.
2936:
2937:hook: PostToolUse
2938:hook: PostToolUse
2939:hook: PostToolUse
2940:hook: PostToolUse
2941:hook: PostToolUse
2942:hook: PostToolUse
2943:hook: PostToolUse
2944:hook: PostToolUse
2945:hook: PostToolUse
2946:hook: PostToolUse
2947:hook: PostToolUse
2948: succeeded in 1770ms:
2949:1:# Quality Scorecard — Baseline 2026-12-10
2950:3:Scored against the evidence collected in `docs/AUDIT-2026-12-10.md`. A score is a claim backed
2951:4:by evidence, not an opinion. Dimensions whose evidence cannot exist yet (no live output, no
2952:5:benchmark, no second provider) are marked **blocked for final scoring** and carry a current
2953:6:provisional score for the parts that *can* be inspected.
2954:8:Method: 0–100 per dimension, weighted to 100. Weights reflect the mission: cinematic output and
2955:9:financial safety dominate; documentation and reproducibility still count.
2956:11:| # | Dimension | Weight | Score | Weighted | Evidence | Status |
2957:12:|---|---|---|---|---|---|---|
2958:13:| 1 | Cinematic quality | 10 | 25 | 2.50 | generic primitives, no character animation, no composition control (F-01..F-04) | **blocked** — no live output exists |
2959:14:| 2 | Scene fidelity | 10 | 10 | 1.00 | shot prompt never reaches geometry (F-01) | **blocked** |
2960:15:| 3 | Character consistency | 8 | 5 | 0.40 | no reference system; identical capsule every shot (F-06) | **blocked** |
2961:16:| 4 | Prompt compilation | 7 | 30 | 2.10 | five fixed clauses + constant suffix, no provider compilation or reference tags (F-07) | scored |
2962:17:| 5 | Rendering reliability | 6 | 55 | 3.30 | normalize/validate every artifact; 2-attempt cap; never live-run (F-18) | partially blocked |
2963:18:| 6 | Provider flexibility | 6 | 15 | 0.90 | KIE hard-coupled; no interface (F-08) | scored |
2964:19:| 7 | Cost efficiency | 8 | 60 | 4.80 | $2.41 per 94 s, $16.65 per 484 s; fixed duration and single provider prevent optimization (F-05, F-20) | scored |
2965:20:| 8 | Financial safety | 10 | 92 | 9.20 | reserve-before-spend, unknown reconciliation, preflight balance gates; deducted for duplicated price constants (F-13) and model-blind duration validation (F-23) | scored |
2966:21:| 9 | Security | 7 | 85 | 5.95 | CDN allowlist, path traversal guards, credential redaction, SSRF guard; live credential rotation/history purge remains an open repo-level item outside this pipeline | scored |
2967:22:| 10 | Recovery | 7 | 85 | 5.95 | snapshot resume, hash-bound artifacts, unknown-state reconcile; never exercised on a live failure | partially blocked |
2968:23:| 11 | Automation | 4 | 25 | 1.00 | no n8n invocation path (F-14) | scored |
2969:24:| 12 | Dashboard usability | 5 | 45 | 2.25 | plan/preflight/run controls; no timeline, assets, quality review, or preview (F-15) | scored |
2970:25:| 13 | Maintainability | 4 | 55 | 2.20 | one 2,507-line core, duplicated price constants, two unsafe subprocess calls (F-12, F-13) | scored |
2971:26:| 14 | Test coverage | 4 | 70 | 2.80 | 129 offline tests across validation, ledger, resume, bindings, CLI; no end-to-end and no live-path test | scored |
2972:27:| 15 | Documentation | 2 | 55 | 1.10 | rich research and review trail; stale README count, misleading `plan_hash` name (F-11, F-22) | scored |
2973:28:| 16 | Reproducibility | 2 | 65 | 1.30 | deterministic dry runs and hashes; no live artifact to reproduce | partially blocked |
2974:29:| | **Total** | **100** | | **46.75** | | |
2975:31:## Reading the result
2976:33:- **46.75/100 is the honest baseline for the mission**, not a regression: the safety,
2977:34:  integrity and recovery half of the engine is strong (weighted 81.5% of its available points);
2978:35:  the cinematic and provider half is close to absent.
2979:36:- The four blocked dimensions (1, 2, 3, 16, plus the live halves of 5 and 10) cannot reach 95
2980:37:  by writing code alone. They need a completed, approved live episode and a benchmark.
2981:38:- No score in this table may be raised by a model's self-assessment. Each change to it must
2982:39:  cite a new artifact: a test, a measurement, a receipt, or a human review.
2983:41:## Targets by phase (from `docs/MIGRATION-PLAN-2026-12-10.md`)
2984:43:| After | Expected movement |
2985:44:|---|---|
2986:45:| P0 | Documentation 55→75; Maintainability 55→60 |
2987:46:| P1 | Scene fidelity (data expressiveness) up; no output score change |
2988:47:| P2 | Cinematic 25→50 provisional; Scene fidelity 10→45 provisional |
2989:48:| P3 | Character consistency 5→40 provisional |
2990:49:| P4 | Provider flexibility 15→60 (one alternative adapter, benchmarked) |
2991:50:| P5 | Rendering reliability and Recovery become measurable rather than blocked |
2992:51:| P6 | Automation 25→60; Dashboard 45→75 |
2993:52:| First approved live episode | The blocked dimensions become scorable for the first time |
2994:
2995: succeeded in 1646ms:
2996:1:# Primary-Source Research Register — 2026-12-10
2997:3:Purpose: verify the claims that `docs/VIDEO_INTELLIGENCE_PACKAGE.md` (VIP) relies on, and the
2998:4:provider contracts this repository already calls. Verification was performed on 2026-12-10 by
2999:5:reading primary pages/repos through search-engine extracts (direct page fetches were blocked in
3000:6:the verification environment). Treat verdicts as strong but re-check any figure that gates a
3001:7:paid run.
3002:9:## A. Claims from the video intelligence package
3003:11:| # | Claim | Verdict | Evidence | Caveat / correction |
3004:12:|---|---|---|---|---|
3005:13:| R-01 | HyperFrames is `heygen-com/hyperframes`, Apache-2.0, renders HTML/Three.js to MP4 with headless Chrome + FFmpeg | **Verified** | github.com/heygen-com/hyperframes (README, v0.6.66); hyperframes.heygen.com/guides/skills | `engines.node` is `>=22`, **not** `>=22.19`; the stricter number appears only in third-party notes |
3006:14:| R-02 | HappyWan is Alibaba's model (formerly "Black Falcon"), 2–45 s single pass, 480p/720p/1080p, native audio, References mode with ≤50 images / 10 videos / 10 audio | **Verified** | higgsfield.ai/blog/happy-wan-on-higgsfield (2026-12-07) | — |
3007:15:| R-03 | Higgsfield credits: 5 s 720p = 17.5; 45 s 1080p = 303.75; ~$59 per 1,200 credits | **Verified** | same as R-02 | linear rate 3.5 cr/s at 720p, 6.75 cr/s at 1080p |
3008:16:| R-04 | HappyWan leads Seedance 2.5 on Higgsfield Video Arena (~1194 vs 1152 Elo); Seedance 2.5 still leads acting, V2V, 4K | **Partially verified** | higgsfield.ai arena (2026-12); kie.ai/blog/happywan-vs-seedance-2-5 | direction holds; the exact 1152 ±16 figure is not reproducible on current pages (current snapshots ~1193–1196 vs ~1133–1143). **Elo is volatile; do not price on it** |
3009:17:| R-05 | Claude Opus 5.5: $4/MTok input, $20/MTok output, $0.20/MTok cache read | **Verified** | platform.claude.com/docs/en/about-claude/pricing | 5-min cache write $5/MTok, 1-hour $8/MTok, batch 50% off |
3010:18:| R-06 | KIE exposes `bytedance/seedance-2-mini` and `seedance-2-5` via `/jobs/createTask` with `reference_video_urls` / `reference_image_urls` and `@image1`/`@video1` addressing | **Verified with a contract caveat** | docs.kie.ai/cn/market/bytedance/seedance-2-mini.md; docs.kie.ai/market/bytedance/seedance-2-fast.md | **`seedance-2-mini` accepts 4–15 s (≤3 reference videos, ≤15 s total), not 4–30 s. The 4–30 s range belongs to `seedance-2-5`.** The repo validates 4–30 for every model (`pipeline.py:63-64`) → a 16–30 s mini request would pass local validation and fail upstream |
3011:19:| R-07 | Three.js deprecations named in the package are real (`THREE.Geometry`, `outputEncoding`, `Clock`) | **Verified** | github.com/mrdoob/three.js/wiki/Migration-Guide | Geometry/Face3 removed r125–126; outputEncoding → outputColorSpace r152; Clock deprecated r183 in favour of Timer |
3012:20:| R-08 | Creator's 25 s 1080p film cost 100 credits, versus 6.75 cr/s ⇒ ~168.75 | **Discrepancy confirmed** | R-03 arithmetic; VIP C-11 | promo, lower resolution, or a different meter is implied; unproven |
3013:22:Implications for this repository:
3014:24:1. **R-06 is an actionable bug, not just research.** Add local validation of the model's
3015:25:   duration limit before any provider switch or variable-duration work (audit F-23).
3016:26:2. **R-04 is not decision-grade.** Provider selection uses measured benchmark runs, never arena
3017:27:   snapshots.
3018:28:3. **R-06 also documents reference tagging** (`@image1`), which the repo does not use today
3019:29:   (audit F-07) but KIE already supports — the reference engine can adopt it without a new
3020:30:   vendor.
3021:32:## B. Repository provider contracts (verified by reading the code that calls them)
3022:34:| Contract | Code | State |
3023:35:|---|---|---|
3024:36:| KIE upload | `pipeline.upload_to_kie` | `POST` multipart to `kieai.redpandaai.co`, expects `success` + `code == 200` |
3025:37:| KIE create/poll | `pipeline.create_task`, `pipeline.poll_task` | `code == 200`, states `success` / `fail`, result URLs from `resultUrls` or `resultJson` |
3026:38:| KIE SSRF guard | `build_scene.REFERENCE_HOSTS` | reference URLs restricted to three KIE CDN hosts, https, port 443, no credentials |
3027:39:| ElevenLabs TTS | `long_pipeline.elevenlabs_tts` | `/v1/text-to-speech/{voice_id}`; 4xx rejected as failed, 5xx/network as unknown |
3028:40:| ElevenLabs account | `long_pipeline.elevenlabs_account` | `/v1/user/subscription`; free tier refuses library voices (`paid_plan_required`, evidence `dashboard/evidence/provider-402.json`) |
3029:41:| JANCTION | `pipeline.render_command`, `long_pipeline.janction_*` | CLI subprocess, `--max-yen` ceiling, estimate + status + balance |
3030:42:| Sculta | `sculta_previz` | `npx -p sculta-3d@0.4.6` external GPL subprocess; one still only |
3031:44:## C. Open research questions (must be answered by measurement, not reading)
3032:46:1. Does Three.js + HyperFrames produce a scene-specific previz at acceptable wall-time and
3033:47:   token cost on this workflow? (Phase 2 spike; benchmark arm C.)
3034:48:2. Does richer previz improve the final KIE clip enough to justify its cost? (arm B vs A.)
3035:49:3. Does a reference-asset workflow measurably improve character consistency? (arm D.)
3036:50:4. Is HappyWan's 45 s single pass cheaper per finished second than N × 15 s Seedance-mini after
3037:51:   retries? Requires a budgeted arm E and current pricing.
3038:52:5. What is the real KIE mini duration limit enforced in production (R-06)? Confirm with a live
3039:53:   API call or provider support before relying on it.
3040:55:## D. Verification limits
3041:57:- Direct page fetches were blocked; all verdicts rest on search-engine extracts of the primary
3042:58:  pages named above.
3043:59:- Arena Elo and provider pricing are dated, volatile figures. Every paid decision re-checks the
3044:60:  live page and records the check in the run's evidence.
3045:61:- No paid provider call was made for this register.
3046:
3047:hook: PostToolUse
3048:hook: PostToolUse
3049:hook: PostToolUse
3050:hook: PostToolUse
3051:hook: PostToolUse
3052:hook: PostToolUse
3053:hook: PostToolUse
3054:hook: PostToolUse
3055:hook: PostToolUse
3056:hook: PostToolUse
3057:hook: PostToolUse
3058:hook: PostToolUse
3059:hook: PostToolUse
3060:hook: PostToolUse
3061:hook: PostToolUse
3062:hook: PostToolUse
3063:hook: PostToolUse
3064:hook: PostToolUse
3065:hook: PostToolUse
3066:hook: PostToolUse
3067:hook: PostToolUse
3068:hook: PostToolUse
3069: succeeded in 1921ms:
3070:1:# CINEMATIC-UPGRADE — shared Claude/Codex record
3071:3:Subject: upgrade FFPmeg-n8n into a provider-independent cinematic production engine, starting
3072:4:from a read-only audit. Master request dated 2026-12-10; no paid calls were authorized by it.
3073:6:---
3074:8:## 2026-12-10 — Claude Code (requirements, implementation, verification)
3075:10:Role: audit and implementation owner. Codex owns planning review.
3076:12:Objective: reconstruct the pipeline from source, establish a measurable baseline, verify the
3077:13:supplied video intelligence package, and produce an evidence-backed migration plan for
3078:14:independent review before any architectural change.
3079:16:Evidence inspected (all read-only):
3080:18:- `pipelines/blender_kie/{long_pipeline,short_pipeline,pipeline,build_scene,sculta_previz,
3081:19:  forma_preview}.py`; `dashboard/{src/main.rs,probe.py,static/index.html}`; test modules;
3082:20:  `series/business-collapse-short-001/{series.json,REVIEW.md}`; `workflows/*.json`;
3083:21:  `.claude/rules/`; `docs/VIDEO_INTELLIGENCE_PACKAGE.md`; prior reviews and plans.
3084:22:- Executed: offline suite `python -I -m unittest discover -s tests` → **129 tests OK**, exit 0,
3085:23:  21.0 s. Short dry run (Sculta provider) → **$2.41**, 6 KIE tasks, 1,244 TTS chars, 2,256
3086:24:  frames / 94.0 s. 8-minute dry run → **$16.65**, 32 segments, 11,616 frames. `git status`
3087:25:  clean at HEAD `fa5067f`.
3088:26:- Observed: one non-fatal `UnicodeDecodeError` in a subprocess reader thread (cp1252 decode);
3089:27:  traced to `sculta_previz.py:76` and `pipeline.py:269`.
3090:28:- Web verification (delegated, primary pages via search extracts): HyperFrames, HappyWan,
3091:29:  Higgsfield pricing, Claude pricing, Three.js deprecations verified; arena Elo partially
3092:30:  verified; **KIE `seedance-2-mini` duration limit is 4–15 s, while the repo validates 4–30 s**.
3093:32:Findings: 23 in `docs/AUDIT-2026-12-10.md`. All ten preliminary deficiencies confirmed; three
3094:33:are worse than stated (prompt never reaches geometry; no character animation at all; no semantic
3095:34:validation at all). One new provider-contract defect (F-23).
3096:36:Decision: retain the ledger, preflight, hash binding, REVIEW gate, snapshot resume and CLI-as-
3097:37:source-of-truth; improve scene spec, prompt compiler, QA and repair; replace nothing wholesale;
3098:38:defer Three.js/HyperFrames, HappyWan/Higgsfield and grouped generation behind a provider
3099:39:interface and a measured benchmark.
3100:41:Deliverables written:
3101:42:`docs/AUDIT-2026-12-10.md`, `docs/MIGRATION-PLAN-2026-12-10.md`,
3102:43:`docs/SCORECARD-2026-12-10.md` (baseline 46.75/100), `docs/RESEARCH-REGISTER-2026-12-10.md`.
3103:45:Code change in this step: `README.md` test count 84 → 129 plus the coverage areas added since.
3104:46:No pipeline source changed. No provider called. No spend.
3105:48:Verification status: baseline reproduced; findings confirmed by source re-read; plan not yet
3106:49:independently reviewed at the time this entry was written.
3107:51:Next owner: Codex — review the four documents adversarially and return one verdict
3108:52:(APPROVED / REVISE). Claude fixes findings, then returns to the user for phase go/no-go.
3109:
3110: succeeded in 1813ms:
3111:1:# Migration Plan — Cinematic Production Engine (2026-12-10)
3112:3:Status: **draft, awaiting independent review**. Companion to
3113:4:`docs/AUDIT-2026-12-10.md`. Nothing in this plan starts until the plan is reviewed and the
3114:5:user authorizes the phase; no phase spends money or touches a live n8n workflow.
3115:7:Baseline it must preserve (all verified in the audit):
3116:9:- 129 offline Python tests green; 8-minute dry run $16.65; short dry run $2.41.
3117:10:- Ledger with intent/committed/failed/unknown and reservation-before-spend.
3118:11:- Hash-bound artifacts, snapshot resume, APPROVED-review content gate, credential redaction.
3119:12:- CLI is the single source of truth; dashboard renders, never re-implements.
3120:14:## 0. Design principles
3121:16:1. **Vertical slices, each shippable and reversible.** No slice may require another slice's
3122:17:   unmerged branch to keep the suite green.
3123:18:2. **New capability behind an interface, old path default.** Every backend (previz, video,
3124:19:   image, TTS) keeps its current implementation as the default until a benchmark wins.
3125:20:3. **Schema first, then renderers.** Geometry, camera and references are data; renderers
3126:21:   consume the data. The current renderer stays until the schema can express the shot.
3127:22:4. **Financial and integrity machinery is invariant.** A slice that cannot express its work in
3128:23:   the existing ledger/preflight/binding model is redesigned, not exempted.
3129:24:5. **Blocked is a result.** Unmeasured or unauthorized comparisons are reported blocked.
3130:26:## 1. Phases and epics
3131:28:### Phase 0 — Baseline hygiene (no architecture)
3132:30:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
3133:31:|---|---|---|---|---|---|---|---|---|---|---|
3134:32:| P0-1 | Fix two cp1252 subprocess decodes | F-12 | none | add `encoding="utf-8", errors="replace"` to `sculta_previz.render_still` and `pipeline.main` test path | no `UnicodeDecodeError` in suite output | existing suite | none | revert 2 lines | Claude | Codex |
3135:33:| P0-2 | Correct README test count and status | F-11 | P0-1 | `README.md:51-52,101` | README states 129 and current provider status | doc diff | none | revert | Claude | Codex |
3136:34:| P0-3 | Rename or document `plan_hash` semantics | F-22 | none | either rename to `plan_doc_hash` or document; keep approval field stable | approval JSON unchanged; tests pass | ledger/resume tests | none | keep old name | Claude | Codex |
3137:35:| P0-4 | Add benchmark fixture layout | F-21 | none | `benchmarks/business-collapse-short-001/` with manifest schema, no paid execution | `benchmarks/README.md` + manifest validates offline | schema test | no keys in files | delete dir | Claude | Codex |
3138:37:Exit gate: suite green, README true, no behavioural change to any run.
3139:39:### Phase 1 — Cinematic intermediate representation (IR) v2
3140:41:Epic: express what the shot actually is, without changing how it renders yet.
3141:43:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
3142:44:|---|---|---|---|---|---|---|---|---|---|---|
3143:45:| P1-1 | Define `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, ref bindings) | F-01, F-02, F-05, F-06, F-17 | P0 | new schema + example; no runtime use | schema validates the existing short fixture through a v1 adapter; JSON-Schema check passes | schema validation tests (valid/invalid fixtures) | schema must reject free-text that reaches generated code | delete schema; v1 untouched | Claude | Codex |
3144:46:| P1-2 | v1→v2 compatibility adapter (`series_v1_to_v2`) | F-17 | P1-1 | pure function, lossless for existing fields; fills defaults (duration 15, camera preset, no references) | adapter(v1 fixture) round-trips every existing field; snapshot hashes unchanged | adapter tests + golden fixture | none | remove adapter | Claude | Codex |
3145:47:| P1-3 | Variable shot duration through validate → frame math → assembly | F-05, F-20 | P1-1, P1-2 | per-shot `duration_seconds` (clamp 4–30); totals derived; KIE billing per task unchanged | 6×15 s fixture plans byte-identically; a 6/9/12 s fixture plans with correct totals | frame-math tests, plan parity tests | cost estimate must use per-shot billed seconds | keep v1 path default | Claude | Codex |
3146:48:| P1-4 | Persist IR hash in approval and bind it | P1-1 | add `ir_sha256` beside `series_sha256` | resume refuses on IR drift | resume tests | hash canonicalisation (LF) | additive field; old runs load | Claude | Codex |
3147:50:Exit gate: v1 plans and dry runs byte-identical; v2 fixture plans offline; suite green.
3148:52:### Phase 2 — Previz engine from the IR
3149:54:Epic: scene-specific geometry and real camera paths, no paid calls.
3150:56:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
3151:57:|---|---|---|---|---|---|---|---|---|---|---|
3152:58:| P2-1 | Parametric scene builder library: subject rig (head/torso/limbs), prop primitives, environment builders (shelves, storefront row, room, table, aisle), palette application | F-01, F-04 | P1-1 | `scene_lib.py`; `build_scene.py` consumes IR | two different shots produce two visibly different scenes; geometry counts asserted | unit tests on generated `bpy` source tokens; offline render smoke (Blender optional) | only whitelisted params interpolate; no free text into code | new module; old builder fallback | Claude | Codex |
3153:59:| P2-2 | Camera rig: orbit, pan, push, pull, dolly, tracking, crane, static; per-shot start/end/target | F-02 | P1-1 | camera spec → deterministic keyframes | each move has a golden keyframe table; invalid paths rejected | keyframe golden tests | numeric validation only | old 4-preset path remains selectable | Claude | Codex |
3154:60:| P2-3 | Subject action primitives (turn, step, place, carry, sit, point) with frame ranges | F-04 | P2-1 | keyframed object transforms from IR | a shot with `place` produces non-camera keyframes | generated-source assertions | whitelist-only actions | fallback to static subject | Claude | Codex |
3155:61:| P2-4 | Renderer interface: Blender/JANCTION, Sculta(still), local preview | F-03 | P2-1..3 | `previz_backend` protocol; sculta marked "still proxy" and refuses shots needing motion | backend selection recorded in approval; sculta refuses action shots | backend contract tests | none | keep current stage functions | Claude | Codex |
3156:62:| P2-5 | Spike: Three.js + HyperFrames previz backend, offline, evaluated — not adopted by default | audit §4; research register | P2-1..3 | prototype under `pipelines/blender_kie/spikes/threejs/`, pinned deps, no paid calls | produces MP4 for one IR shot; measured build time and token cost recorded | spike test renders 1 shot headless in CI-capable environment | npm install is supply-chain risk: pinned lockfile, reviewed | delete spike dir | Claude | Codex |
3157:64:Exit gate: previz for the 6-shot fixture is scene-specific and camera-path-correct; sculta
3158:65:cannot silently claim to render motion; no default-path change without a benchmark.
3159:67:### Phase 3 — Reference asset engine
3160:69:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
3161:70:|---|---|---|---|---|---|---|---|---|---|---|
3162:71:| P3-1 | Asset store: stable id, content hash, provenance, licence, dimensions, provider, expiry | F-06 | P1-1 | `assets/` manifest per series; no generation yet | same asset reused across runs; hash mismatch refuses | store tests, tamper test | no secrets; licence required field | delete manifest | Claude | Codex |
3163:72:| P3-2 | Character sheet / location plate generation adapter (image provider), approval-gated | F-06 | P3-1, P4-1 | one image adapter, default provider stays whichever is already paid for; cost recorded in ledger | regenerating an unchanged asset is a no-op; new asset costs are ledgered | adapter unit tests with fake transport; offline | prompt injection from creative text; upload URL allowlist | disable adapter | Claude | Codex |
3164:73:| P3-3 | Bind references into per-shot prompt compilation and provider payloads | F-06, F-07 | P3-2, P4-2 | reference ids → provider-specific tags and limits | prompt shows `@imageN` mapping; provider limit violations rejected pre-submit | compiler golden tests | upload expiry checked before submit | remove binding fields | Claude | Codex |
3165:75:Exit gate: two shots share one character identity and the compiled prompts prove it; no asset
3166:76:regenerated without a hash change.
3167:78:### Phase 4 — Provider-independent generation
3168:80:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
3169:81:|---|---|---|---|---|---|---|---|---|---|---|
3170:82:| P4-1 | `VideoProvider` protocol: capabilities, payload compile, submit, poll, cost | F-08 | P1-1 | extract KIE into an adapter with byte-identical payloads | KIE adapter golden payload equals current `kie_payload` | adapter contract + golden payload tests | no new credentials path | interface unused until wired | Claude | Codex |
3171:83:| P4-2 | Provider-aware prompt compiler | F-07 | P4-1 | compile same IR to KIE / reference-tagging providers | per-provider golden outputs | compiler tests | injection-safe interpolation | old compiler default | Claude | Codex |
3172:84:| P4-3 | Capability-aware selection (cost, duration, resolution, refs, availability) | F-08, F-20 | P4-1 | pure selector with explicit inputs; no auto-upgrade | selector refuses ineligible provider; cost delta printed in plan | selector tests | none | remove selector | Claude | Codex |
3173:85:| P4-4 | HappyWan/Higgsfield adapter — gated on measured benefit | research register | P4-1, P4-2, benchmark | adapter + capability manifest; no subscription purchase | adapter passes contract tests against sandbox/mocks; live test only with budget approval | contract tests; live run marked blocked until approved | new vendor trust boundary reviewed | delete adapter | Claude | Codex |
3174:87:Exit gate: KIE default unchanged and byte-identical; a second provider selectable but off.
3175:89:### Phase 5 — Quality assurance and selective repair
3176:91:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
3177:92:|---|---|---|---|---|---|---|---|---|---|---|
3178:93:| P5-1 | Deterministic checks stay; add shot-level metrics (motion energy, cut continuity, black within shot bounds) | F-09 | P1-3 | metrics module, no verdicts | metrics reproducible on fixtures | metric unit tests with known clips | none | remove metrics | Claude | Codex |
3179:94:| P5-2 | Model-assisted rubric: narrative adherence, character/location/camera adherence, artifacts — per-shot score with reasons | F-09 | P5-1 | evaluator interface; scores are advisory, never auto-approve | rubric output includes evidence frames; low-confidence flagged | evaluator tests with recorded responses | frames may contain user content; no external upload without consent | disable evaluator | Claude | Codex |
3180:95:| P5-3 | Human review checkpoint in the run state | F-09 | P5-2 | `review.json` per shot: approve/regenerate; run cannot complete without it | a shot without review blocks `check` | state-machine tests | none | delete field | Claude | Codex |
3181:96:| P5-4 | Selective regeneration: per-shot budget, keeps approved clips, invalidates only dependent artifacts | F-10 | P5-3, P4-1 | regenerate one shot; ffmpeg splice; ledger event per attempt | approved shots are byte-identical after a regen of a neighbour | regen tests, hash-preservation test | budget ceiling enforced before submit | resume from snapshot | Claude | Codex |
3182:97:| P5-5 | Variable-duration assembly with transitions | F-05 | P1-3 | timeline assembly, xfade only where specified | frame-exact output for mixed durations | assembly golden tests | none | fixed-duration path | Claude | Codex |
3183:99:Exit gate: an approved shot cannot be silently replaced; a regenerated shot is the only thing
3184:100:that changes; the ledger shows every attempt.
3185:102:### Phase 6 — Dashboard, n8n, benchmark
3186:104:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
3187:105:|---|---|---|---|---|---|---|---|---|---|---|
3188:106:| P6-1 | Dashboard: shot timeline, previz preview, asset browser, quality review, selective regen, final playback | F-15 | P5 | incremental routes + views; all logic stays in CLI/probe | every action exists as a CLI verb first; UI parity test | interaction tests, responsive checks, a11y | no secrets in DOM; CSP unchanged | hide routes | Claude | Codex |
3189:107:| P6-2 | n8n invocation via a CLI wrapper with idempotency key and no duplicate spend | F-14 | P0-4 | duplicate-then-edit workflow (`_cinematic_v1`); never edit live | workflow calls `plan` then stops; render requires explicit approval flag | dry-run flow test; duplicate-spend test | n8n credential store only; no keys in JSON | disable new workflow | Claude | Codex |
3190:108:| P6-3 | Benchmark execution per §2 | F-21 | P2-5, P4-4, P5 | run A–E only with explicit per-run budget approval | report states measured values and blocked cells | harness self-tests offline | budget approval recorded per run | stop after any run | Claude | Codex |
3191:109:| P6-4 | Scorecard refresh with evidence | §3 | P6-3 | `docs/SCORECARD-2026-12-10.md` update | each score cites evidence or says blocked | n/a | none | revert doc | Claude | Codex |
3192:111:## 2. Controlled benchmark methodology
3193:113:Fixture: `business-collapse-short-001` (6 shots, 94 s). Same script, narration and review
3194:114:verdict for every arm. Every arm records: previz wall time, render resource use, agent token
3195:115:use, provider cost (from receipts, not estimates), generation latency, failed submissions,
3196:116:regeneration cost, human minutes, and a blind quality score from two reviewers.
3197:118:| Arm | What it measures | Status |
3198:119:|---|---|---|
3199:120:| A. Sculta still + zoompan (today) | control | runnable offline today |
3200:121:| B. Blender/JANCTION with IR geometry | value of scene-specific previz | needs Phase 2 |
3201:122:| C. Three.js + HyperFrames | whether the video's claim holds on this hardware/budget | needs Phase 2 spike |
3202:123:| D. C + reference assets | value of character/location consistency | needs Phase 3 |
3203:124:| E. Best arm + alternative video provider | value of provider switching | needs Phase 4 + budget |
3204:126:Rules: one variable per arm; no arm runs without a stated budget and the user's approval for
3205:127:that arm; tokens counted from the actual session, not estimated; blind scoring uses the same
3206:128:rubric and the same two reviewers across arms; **blocked cells are reported as blocked**.
3207:130:## 3. Scorecard baseline and targets
3208:132:Baseline is in `docs/SCORECARD-2026-12-10.md`. Targets: ≥95 on every applicable dimension,
3209:133:with security, financial safety and recovery non-negotiable. Blocked dimensions (live output
3210:134:quality, provider flexibility until P4) stay blocked until evidence exists.
3211:136:## 4. Architecture decision records to write
3212:138:| ADR | Decision |
3213:139:|---|---|
3214:140:| ADR-001 | Cinematic IR v2 as the single shot description; v1 adapter retained |
3215:141:| ADR-002 | Previz renderer interface; Blender/JANCTION remains default |
3216:142:| ADR-003 | Three.js + HyperFrames: spike verdict (adopt / reject / defer) with measurements |
3217:143:| ADR-004 | Reference asset store contract and provenance model |
3218:144:| ADR-005 | Video provider interface and capability-aware selection |
3219:145:| ADR-006 | Quality scoring: advisory vs gate; human checkpoint placement |
3220:146:| ADR-007 | Selective regeneration and artifact invalidation rules |
3221:147:| ADR-008 | n8n invocation boundary and idempotency |
3222:149:## 5. Sequencing and review gates
3223:151:```
3224:152:P0 ──► P1 ──► P2 ──► P3 ──► P4 ──► P5 ──► P6
3225:153:         │       │       │       │
3226:154:         └───────┴───────┴───────┴── each phase: Codex review + suite green before next
3227:155:```
3228:157:Each phase ends with: suite green, dry-run parity for the existing fixture, a written review
3229:158:record under `tasks/<PHASE>/claude-codex.md`, and an explicit user go/no-go. A phase may be
3230:159:stopped at any point; the default path never depends on a half-finished phase.
3231:161:## 6. Explicit non-goals
3232:163:- No rewrite of `long_pipeline.py` into services or modules for its own sake.
3233:164:- No new paid subscription before the benchmark shows a benefit.
3234:165:- No live n8n workflow edit; duplicates only.
3235:166:- No change to the no-local-render rule without measurement.
3236:167:- No AI quality score used as proof of quality without human confirmation.
3237:
3238:hook: PostToolUse
3239:hook: PostToolUse
3240:hook: PostToolUse
3241:hook: PostToolUse
3242:hook: PostToolUse
3243:hook: PostToolUse
3244:hook: PostToolUse
3245:hook: PostToolUse
3246:hook: PostToolUse
3247:hook: PostToolUse
3248:hook: PostToolUse
3249:hook: PostToolUse
3250:hook: PostToolUse
3251:hook: PostToolUse
3252:hook: PostToolUse
3253:hook: PostToolUse
3254:hook: PostToolUse
3255:hook: PostToolUse
3256:hook: PostToolUse
3257:hook: PostToolUse
3258:hook: PostToolUse
3259:hook: PostToolUse
3260:hook: PostToolUse Completed
3261:hook: PostToolUse Completed
3262:hook: PostToolUse Failed
3263:hook: PostToolUse Failed
3264:hook: PostToolUse Completed
3265:hook: PostToolUse Failed
3266:hook: PostToolUse Completed
3267:hook: PostToolUse Failed
3268:hook: PostToolUse Failed
3269:hook: PostToolUse Failed
3270:hook: PostToolUse Failed
3271:hook: PostToolUse Completed
3272:hook: PostToolUse Completed
3273:hook: PostToolUse Failed
3274:hook: PostToolUse Failed
3275:hook: PostToolUse Completed
3276:hook: PostToolUse Failed
3277:hook: PostToolUse Completed
3278:hook: PostToolUse Failed
3279:hook: PostToolUse Failed
3280:hook: PostToolUse Failed
3281:hook: PostToolUse Failed
3282:hook: PostToolUse Completed
3283:hook: PostToolUse Completed
3284:hook: PostToolUse Failed
3285:hook: PostToolUse Failed
3286:hook: PostToolUse Completed
3287:hook: PostToolUse Failed
3288:hook: PostToolUse Completed
3289:hook: PostToolUse Failed
3290:hook: PostToolUse Failed
3291:hook: PostToolUse Failed
3292:hook: PostToolUse Failed
3293:hook: PostToolUse Completed
3294:hook: PostToolUse Completed
3295:hook: PostToolUse Failed
3296:hook: PostToolUse Failed
3297:hook: PostToolUse Completed
3298:hook: PostToolUse Failed
3299:hook: PostToolUse Completed
3300:hook: PostToolUse Failed
3301:hook: PostToolUse Failed
3302:hook: PostToolUse Failed
3303:hook: PostToolUse Failed
3304:hook: PostToolUse Completed
3305:hook: PostToolUse Completed
3306:hook: PostToolUse Failed
3307:hook: PostToolUse Failed
3308:hook: PostToolUse Completed
3309:hook: PostToolUse Failed
3310:hook: PostToolUse Completed
3311:hook: PostToolUse Failed
3312:hook: PostToolUse Failed
3313:hook: PostToolUse Failed
3314:hook: PostToolUse Failed
3315:hook: PreToolUse
3316:hook: PreToolUse
3317:hook: PreToolUse
3318:hook: PreToolUse
3319:hook: PreToolUse
3320:hook: PreToolUse
3321:hook: PreToolUse
3322:hook: PreToolUse
3323:hook: PreToolUse
3324:hook: PreToolUse
3325:hook: PreToolUse
3326:hook: PreToolUse
3327:hook: PreToolUse
3328:hook: PreToolUse
3329:hook: PreToolUse
3330:hook: PreToolUse
3331:hook: PreToolUse
3332:hook: PreToolUse
3333:hook: PreToolUse
3334:hook: PreToolUse
3335:hook: PreToolUse
3336:hook: PreToolUse
3337:hook: PreToolUse
3338:hook: PreToolUse
3339:hook: PreToolUse
3340:hook: PreToolUse
3341:hook: PreToolUse
3342:hook: PreToolUse
3343:hook: PreToolUse
3344:hook: PreToolUse
3345:hook: PreToolUse
3346:hook: PreToolUse
3347:hook: PreToolUse
3348:hook: PreToolUse
3349:hook: PreToolUse
3350:hook: PreToolUse Completed
3351:hook: PreToolUse Completed
3352:hook: PreToolUse Failed
3353:hook: PreToolUse Failed
3354:hook: PreToolUse Failed
3355:hook: PreToolUse Completed
3356:hook: PreToolUse Completed
3357:hook: PreToolUse Completed
3358:hook: PreToolUse Completed
3359:hook: PreToolUse Failed
3360:hook: PreToolUse Failed
3361:hook: PreToolUse Failed
3362:hook: PreToolUse Completed
3363:hook: PreToolUse Completed
3364:hook: PreToolUse Completed
3365:hook: PreToolUse Completed
3366:hook: PreToolUse Failed
3367:hook: PreToolUse Failed
3368:hook: PreToolUse Failed
3369:hook: PreToolUse Completed
3370:hook: PreToolUse Completed
3371:hook: PreToolUse Completed
3372:hook: PreToolUse Completed
3373:hook: PreToolUse Failed
3374:hook: PreToolUse Failed
3375:hook: PreToolUse Failed
3376:hook: PreToolUse Completed
3377:hook: PreToolUse Completed
3378:hook: PreToolUse Completed
3379:hook: PreToolUse Completed
3380:hook: PreToolUse Failed
3381:hook: PreToolUse Failed
3382:hook: PreToolUse Failed
3383:hook: PreToolUse Completed
3384:hook: PreToolUse Completed
3385:exec
3386:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^([4-8][0-9]):'"' NUL; rg -n '.' docs/MIGRATION-PLAN-2026-12-10.md | Select-Object -Skip 34 -First 52" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
3387:exec
3388:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^def |''^KIE_|''^SEGMENT'"' pipelines/blender_kie/{long_pipeline,pipeline}.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
3389:exec
3390:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'cinematic|benchmark|mission' tasks/CINEMATIC-UPGRADE docs/VIDEO_INTELLIGENCE_PACKAGE.md; Get-Content 'C:/Users/Y.CHEHBOUB/.codex/memories/rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md' | Select-Object -First 45" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
3391:exec
3392:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'plan_hash|preflight|cancel|X-Forwarded|bind\\(|token|ledger|approval|media|price' dashboard/src/main.rs dashboard/probe.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
3393:exec
3394:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'seedance|janction|blender|long_pipeline|short_pipeline|ffmpeg|executeCommand' workflows --count-matches; git rev-parse --short HEAD; git status --short --untracked-files=normal" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
3395: exited 1 in 536ms:
3396:At line:2 char:66
3397:+ ...  '^def |^KIE_|^SEGMENT' pipelines/blender_kie/{long_pipeline,pipeline ...
3398:+                                                                 ~
3399:Missing argument in parameter list.
3400:    + CategoryInfo          : ParserError: (:) [], ParentContainsErrorRecordException
3401:    + FullyQualifiedErrorId : MissingArgument
3402: 
3403:
3404:hook: PostToolUse
3405:hook: PostToolUse
3406:hook: PostToolUse
3407:hook: PostToolUse
3408:hook: PostToolUse
3409:hook: PostToolUse
3410:hook: PostToolUse
3411:hook: PostToolUse
3412:hook: PostToolUse
3413:hook: PostToolUse
3414:hook: PostToolUse
3415: succeeded in 1838ms:
3416:dashboard/probe.py:4:  preflight [series.json] [janction|sculta]
3417:dashboard/probe.py:5:                    the CLI's own preflight report (checks, not booleans)
3418:dashboard/probe.py:10:  ledger <run dir>  spent/reserved/unknown summary
3419:dashboard/probe.py:26:def preflight(series_path=None, provider="janction"):
3420:dashboard/probe.py:39:    return lp.preflight_report(series, run_dir=PIPELINE, provider=provider)
3421:dashboard/probe.py:58:        "plan_hash_short": lp.plan_hash(series),
3422:dashboard/probe.py:62:def ledger(run_dir):
3423:dashboard/probe.py:63:    path = Path(run_dir) / "ledger.json"
3424:dashboard/probe.py:68:    return {"state": lp.ledger_state(data), "entries": len(data.get("entries") or [])}
3425:dashboard/probe.py:73:    if mode == "preflight":
3426:dashboard/probe.py:76:        print(json.dumps(preflight(series_path, provider)))
3427:dashboard/probe.py:89:    if mode == "ledger" and len(argv) == 3:
3428:dashboard/probe.py:90:        print(json.dumps(ledger(argv[2])))
3429:dashboard/src/main.rs:177:    // A cross-site page can trigger GET side effects (preflight calls providers),
3430:dashboard/src/main.rs:352:                "approved": path.join("approval.json").exists(),
3431:dashboard/src/main.rs:613:            {"stage": "plan", "detail": "validate 1-32 segments, price the run, enforce budget"},
3432:dashboard/src/main.rs:614:            {"stage": "preflight", "detail": "keys, quotas, balances, disk, binaries"},
3433:dashboard/src/main.rs:721:async fn api_preflight(
3434:dashboard/src/main.rs:746:        "preflight",
3435:dashboard/src/main.rs:755:async fn api_prices(State(_state): State<Arc<AppState>>) -> ApiResult {
3436:dashboard/src/main.rs:789:        "balances_endpoint": "/api/preflight",
3437:dashboard/src/main.rs:815:    let live_ledger = run_probe(&state.root, "ledger", Some(&dir)).await.ok();
3438:dashboard/src/main.rs:816:    let ledger = read_json(&dir.join("ledger.json"));
3439:dashboard/src/main.rs:817:    let mut approval = read_json(&dir.join("approval.json"));
3440:dashboard/src/main.rs:821:    let mut ledger_view = ledger.clone();
3441:dashboard/src/main.rs:823:        &mut approval,
3442:dashboard/src/main.rs:827:        &mut ledger_view,
3443:dashboard/src/main.rs:834:    let counts = ledger
3444:dashboard/src/main.rs:850:        "approval": approval,
3445:dashboard/src/main.rs:851:        "ledger_counts": counts,
3446:dashboard/src/main.rs:852:        "ledger_state": live_ledger.as_ref().and_then(|value| value.get("state")).cloned(),
3447:dashboard/src/main.rs:853:        "ledger_entries": live_ledger.as_ref().and_then(|value| value.get("entries")).cloned(),
3448:dashboard/src/main.rs:854:        "ledger": ledger_view,
3449:dashboard/src/main.rs:909:async fn api_job_cancel(
3450:dashboard/src/main.rs:930:        job.status = "cancelled".to_string();
3451:dashboard/src/main.rs:931:        job.log.push_str("[cancelled by operator]\n");
3452:dashboard/src/main.rs:937:    Ok(Json(json!({"ok": true, "id": id, "status": "cancelled"})))
3453:dashboard/src/main.rs:1315:        .route("/api/preflight", get(api_preflight))
3454:dashboard/src/main.rs:1316:        .route("/api/prices", get(api_prices))
3455:dashboard/src/main.rs:1320:        .route("/api/job/cancel", post(api_job_cancel))
3456:dashboard/src/main.rs:1326:    let listener = tokio::net::TcpListener::bind(("127.0.0.1", port))
3457:
3458:hook: PostToolUse
3459:hook: PostToolUse
3460:hook: PostToolUse
3461:hook: PostToolUse
3462:hook: PostToolUse
3463:hook: PostToolUse
3464:hook: PostToolUse
3465:hook: PostToolUse
3466:hook: PostToolUse
3467:hook: PostToolUse
3468:hook: PostToolUse
3469: succeeded in 2678ms:
3470:docs/VIDEO_INTELLIGENCE_PACKAGE.md:90:| `C-05` | `02:36–03:05` | HappyWan is #1 on Higgsfield Video Arena ahead of Seedance 2.5 ("Cance 2.5") and cheaper, capped at 1080p vs. 4K. | Performance / Financial | **Independently verified** | High | `E-05`, `E-07`: Leads blind Arena (1194 vs 1152 Elo; 58% win rate), capped at 1080p; caveats: Seedance 2.5 leads acting & V2V, and Video Arena is a Higgsfield-hosted benchmark. |
3471:tasks/CINEMATIC-UPGRADE\claude-codex.md:3:Subject: upgrade FFPmeg-n8n into a provider-independent cinematic production engine, starting
3472:tasks/CINEMATIC-UPGRADE\claude-codex.md:39:interface and a measured benchmark.
3473:tasks/CINEMATIC-UPGRADE\codex-review-1.md:21:You are the independent reviewer in this repository's Claude-Codex protocol (Codex plans and reviews; Claude implements). Review, read-only, the newly written planning set: docs/AUDIT-2026-12-10.md, docs/MIGRATION-PLAN-2026-12-10.md, docs/SCORECARD-2026-12-10.md, docs/RESEARCH-REGISTER-2026-12-10.md. Verify their factual claims against the actual source (pipelines/blender_kie, dashboard, workflows). Do not edit files. Do not run paid providers or network calls. Check specifically: (1) every audit finding is supported by the cited file:line and nothing important is missing; (2) the migration plan's sequencing is safe for the existing financial ledger, preflight, hash-binding and resume guarantees, and whether any phase could weaken them; (3) the scorecard is honest and its weights defensible; (4) the research register's verdicts are appropriately qualified; (5) whether the KIE seedance-2-mini 4-15s constraint finding is correctly scoped; (6) gaps between the plan and the mission requirements (cinematic IR, reference engine, provider independence, semantic QA, dashboard, n8n, benchmark). End with exactly one verdict line: 'VERDICT: APPROVED' or 'VERDICT: REVISE', then a numbered findings list with severity P0/P1/P2, evidence, and required change. Be adversarial; do not praise.
3474:tasks/CINEMATIC-UPGRADE\codex-review-1.md:425:docs\claude-code\pages\agent-sdk\permissions.md
3475:tasks/CINEMATIC-UPGRADE\codex-review-1.md:858:docs\claude-code\pages\permissions.md
3476:tasks/CINEMATIC-UPGRADE\codex-review-1.md:859:docs\claude-code\pages\permission-modes.md
3477:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2790:3:Read-only audit of FFPmeg-n8n as a cinematic AI video production engine, before any
3478:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2819:37:| n8n workflows | `workflows/*.json` (9) | — | social/video generation pipelines; unrelated to the cinematic pipeline |
3479:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2858:83:Severity: **P0** blocks the cinematic goal · **P1** blocks quality/scale · **P2** debt.
3480:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2876:102:| F-14 | P1 | n8n cannot invoke the cinematic pipeline; no workflow references blender, janction, or either entry point. | `grep -l` over `workflows/*.json` → no matches | confirmed |
3481:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2883:109:| F-21 | P1 | No benchmark harness. Episode comparisons exist only as prose in review records; nothing measures previz time, tokens, regeneration cost, or human intervention. | absent from source and docs | confirmed |
3482:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2901:132:| Long single-pass clips | HappyWan up to 45 s @1080p | Seedance 2 Mini, 15 s @480p | Defer until benchmarked |
3483:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2906:137:| Local footprint | headless Chrome + Node on the laptop | no local render | Keep no-local-render; benchmark before changing |
3484:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2918:153:(F-05, F-20); reference asset store (F-06); benchmark harness (F-21); two subprocess calls
3485:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2921:157:Sculta stay optional previz backends until a benchmark says otherwise.
3486:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2952:5:benchmark, no second provider) are marked **blocked for final scoring** and carry a current
3487:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2954:8:Method: 0–100 per dimension, weighted to 100. Weights reflect the mission: cinematic output and
3488:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2976:33:- **46.75/100 is the honest baseline for the mission**, not a regression: the safety,
3489:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2978:35:  the cinematic and provider half is close to absent.
3490:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2980:37:  by writing code alone. They need a completed, approved live episode and a benchmark.
3491:tasks/CINEMATIC-UPGRADE\codex-review-1.md:2990:49:| P4 | Provider flexibility 15→60 (one alternative adapter, benchmarked) |
3492:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3016:26:2. **R-04 is not decision-grade.** Provider selection uses measured benchmark runs, never arena
3493:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3033:47:   token cost on this workflow? (Phase 2 spike; benchmark arm C.)
3494:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3071:3:Subject: upgrade FFPmeg-n8n into a provider-independent cinematic production engine, starting
3495:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3099:39:interface and a measured benchmark.
3496:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3124:19:   image, TTS) keeps its current implementation as the default until a benchmark wins.
3497:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3137:35:| P0-4 | Add benchmark fixture layout | F-21 | none | `benchmarks/business-collapse-short-001/` with manifest schema, no paid execution | `benchmarks/README.md` + manifest validates offline | schema test | no keys in files | delete dir | Claude | Codex |
3498:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3143:45:| P1-1 | Define `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, ref bindings) | F-01, F-02, F-05, F-06, F-17 | P0 | new schema + example; no runtime use | schema validates the existing short fixture through a v1 adapter; JSON-Schema check passes | schema validation tests (valid/invalid fixtures) | schema must reject free-text that reaches generated code | delete schema; v1 untouched | Claude | Codex |
3499:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3158:65:cannot silently claim to render motion; no default-path change without a benchmark.
3500:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3173:85:| P4-4 | HappyWan/Higgsfield adapter — gated on measured benefit | research register | P4-1, P4-2, benchmark | adapter + capability manifest; no subscription purchase | adapter passes contract tests against sandbox/mocks; live test only with budget approval | contract tests; live run marked blocked until approved | new vendor trust boundary reviewed | delete adapter | Claude | Codex |
3501:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3185:102:### Phase 6 — Dashboard, n8n, benchmark
3502:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3189:107:| P6-2 | n8n invocation via a CLI wrapper with idempotency key and no duplicate spend | F-14 | P0-4 | duplicate-then-edit workflow (`_cinematic_v1`); never edit live | workflow calls `plan` then stops; render requires explicit approval flag | dry-run flow test; duplicate-spend test | n8n credential store only; no keys in JSON | disable new workflow | Claude | Codex |
3503:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3192:111:## 2. Controlled benchmark methodology
3504:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3195:115:use, provider cost (from receipts, not estimates), generation latency, failed submissions,
3505:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3233:164:- No new paid subscription before the benchmark shows a benefit.
3506:tasks/CINEMATIC-UPGRADE\codex-review-1.md:3390:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'cinematic|benchmark|mission' tasks/CINEMATIC-UPGRADE docs/VIDEO_INTELLIGENCE_PACKAGE.md; Get-Content 'C:/Users/Y.CHEHBOUB/.codex/memories/rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md' | Select-Object -First 45" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
3507:thread_id: 01a21ffd-8f7a-7753-aef9-f71280916590
3508:updated_at: 2026-11-29T00:23:30+00:00
3509:rollout_path: C:\Users\Y.CHEHBOUB\.codex\sessions\2026\11\28\rollout-2026-11-28T03-30-41-01a21ffd-8f7a-7753-aef9-f71280916590.jsonl
3510:cwd: \\?\C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
3511:git_branch: main
3512:
3513:# Reviewed an 8-minute Blender/KIE video pipeline and Kodak episode, then documented the findings.
3514:
3515:Rollout context: In `C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n`, an earlier user request asked for a simple, effective workflow improvement plan and documentation. The substantive rollout instead contains an independent review of the 8-minute voiceover pipeline and its Kodak episode, followed by the userâ€™s explicit request: â€œdocument everything in an md file.â€ The review was read-only apart from that later documentation request. No provider calls, rendering, TTS, spending, commits, or pushes occurred.
3516:
3517:## Task 1: Independent review of the 8-minute pipeline and Kodak episode
3518:
3519:Outcome: partial
3520:
3521:Key steps:
3522:- Reviewed `f62a408..6aa999c` on `main`, including the pipeline, tests, plan/review history, script, and generated series. Confirmed the current plan and script hashes match their archived approval pins.
3523:- Confirmed the supplied offline suite passed: **58 tests, no failures or skips**. Verified all 32 episode narration strings match the reviewed script; they total 1,018 words and 6,505 characters. These results do not establish production correctness.
3524:- Traced review records: plan reviews ended with an approved design, but both implementation inspection rounds were REVISE. The script reviewâ€™s second runner failed despite containing a captured REVISE response; the subsequent review approved the revised script. These approvals do not approve the complete implementation.
3525:- Issued a **REVISE** verdict with 14 findings (2 high, 10 medium, 2 low), including Windows lock acquisition/release offsets, unverified previz provenance, retry crash recovery and budgeting gaps, the acknowledged missing JANCTION retry path and provisional accounting, failure-time reporting gaps, UNC paths in supposedly offline validation, incomplete audio-analysis error checks, a media URL-boundary issue, and an unsupported â€œfirst digital photographâ€ claim.
3526:- Assessed acceptance criteria 1â€“9, separating offline tests and static code evidence from live provider, cost, and rendered-media behavior, which were not verified.
3527:
3528:Preference signals:
3529:- The user followed the review with â€œdocument everything in an md file.â€ In this instance, they wanted the detailed review captured in a durable Markdown artifact, not just summarized in chat. For similar review work, provide a complete report with the findings and verification evidence when asked, rather than only a short verdict.
3530:
3531:Failures and how to do differently:
3532:- A shell-based unittest invocation exited successfully but hid the test output. The test count was initially not claimed; direct subprocess capture of the explicit Python interpreter later confirmed all 58 tests passed. When PowerShell or the execution harness suppresses Python unittest stderr, capture the processâ€™s stdout and stderr directly before reporting test counts.
3533:- A large initial file patch took unusually long and had to be terminated; no saved document resulted from that attempt. The report was then written through the context execution tool, which completed, and its complete contents, 14 finding headings, nine acceptance-criteria sections, severity counts, and single log reference were verified. Prefer staged or appropriately sized writes when large patches stall.
3534:
3535:## Task 2: Save the independent review as Markdown
3536:
3537:Outcome: success
3538:
3539:Preference signals:
3540:- The user said â€œdocument everything in an md file.â€ The report was saved as `BCR-8MIN-INDEPENDENT-REVIEW-2026-11-29.md`; an attributed link and concise review record were appended to `PLAN-8MIN-REVIEW.md`. This supports providing both the requested standalone report and a pointer in the projectâ€™s existing review log for similar documentation requests.
3541:
3542:Key steps:
3543:- Created the complete report with all 14 findings and recommended fixes, acceptance criteria 1â€“9, approval and reviewer-history checks, test and episode-consistency evidence, and limitations.
3544:- Verified the saved file exactly matched the generated report, contained 14 unique findings and nine criteria, and that the review log contained exactly one new reference. `git diff --check` passed.
3545:- No pipeline source or test files were changed; no commit or push was made.
3546:
3547:References:
3548:- `BCR-8MIN-INDEPENDENT-REVIEW-2026-11-29.md` â€” full review report.
3549:- `PLAN-8MIN-REVIEW.md` â€” append-only implementation/review log updated with an attributed link.
3550:- Offline verification command: `python -I -m unittest discover -s tests -v` from `pipelines/blender_kie`; captured output confirmed `Ran 58 tests` and `OK`.
3551:- Review verdict: **REVISE**; 14 findings, with no live provider or assembled-video verification.
3552:
3553:hook: PostToolUse
3554:hook: PostToolUse
3555:hook: PostToolUse
3556:hook: PostToolUse
3557:hook: PostToolUse
3558:hook: PostToolUse
3559:hook: PostToolUse
3560:hook: PostToolUse
3561:hook: PostToolUse
3562:hook: PostToolUse
3563:hook: PostToolUse
3564: succeeded in 3865ms:
3565:rg: NUL: Incorrect function. (os error 1)
3566:47:| P1-3 | Variable shot duration through validate → frame math → assembly | F-05, F-20 | P1-1, P1-2 | per-shot `duration_seconds` (clamp 4–30); totals derived; KIE billing per task unchanged | 6×15 s fixture plans byte-identically; a 6/9/12 s fixture plans with correct totals | frame-math tests, plan parity tests | cost estimate must use per-shot billed seconds | keep v1 path default | Claude | Codex |
3567:48:| P1-4 | Persist IR hash in approval and bind it | P1-1 | add `ir_sha256` beside `series_sha256` | resume refuses on IR drift | resume tests | hash canonicalisation (LF) | additive field; old runs load | Claude | Codex |
3568:50:Exit gate: v1 plans and dry runs byte-identical; v2 fixture plans offline; suite green.
3569:52:### Phase 2 — Previz engine from the IR
3570:54:Epic: scene-specific geometry and real camera paths, no paid calls.
3571:56:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
3572:57:|---|---|---|---|---|---|---|---|---|---|---|
3573:58:| P2-1 | Parametric scene builder library: subject rig (head/torso/limbs), prop primitives, environment builders (shelves, storefront row, room, table, aisle), palette application | F-01, F-04 | P1-1 | `scene_lib.py`; `build_scene.py` consumes IR | two different shots produce two visibly different scenes; geometry counts asserted | unit tests on generated `bpy` source tokens; offline render smoke (Blender optional) | only whitelisted params interpolate; no free text into code | new module; old builder fallback | Claude | Codex |
3574:59:| P2-2 | Camera rig: orbit, pan, push, pull, dolly, tracking, crane, static; per-shot start/end/target | F-02 | P1-1 | camera spec → deterministic keyframes | each move has a golden keyframe table; invalid paths rejected | keyframe golden tests | numeric validation only | old 4-preset path remains selectable | Claude | Codex |
3575:60:| P2-3 | Subject action primitives (turn, step, place, carry, sit, point) with frame ranges | F-04 | P2-1 | keyframed object transforms from IR | a shot with `place` produces non-camera keyframes | generated-source assertions | whitelist-only actions | fallback to static subject | Claude | Codex |
3576:61:| P2-4 | Renderer interface: Blender/JANCTION, Sculta(still), local preview | F-03 | P2-1..3 | `previz_backend` protocol; sculta marked "still proxy" and refuses shots needing motion | backend selection recorded in approval; sculta refuses action shots | backend contract tests | none | keep current stage functions | Claude | Codex |
3577:62:| P2-5 | Spike: Three.js + HyperFrames previz backend, offline, evaluated — not adopted by default | audit §4; research register | P2-1..3 | prototype under `pipelines/blender_kie/spikes/threejs/`, pinned deps, no paid calls | produces MP4 for one IR shot; measured build time and token cost recorded | spike test renders 1 shot headless in CI-capable environment | npm install is supply-chain risk: pinned lockfile, reviewed | delete spike dir | Claude | Codex |
3578:64:Exit gate: previz for the 6-shot fixture is scene-specific and camera-path-correct; sculta
3579:65:cannot silently claim to render motion; no default-path change without a benchmark.
3580:67:### Phase 3 — Reference asset engine
3581:69:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
3582:70:|---|---|---|---|---|---|---|---|---|---|---|
3583:71:| P3-1 | Asset store: stable id, content hash, provenance, licence, dimensions, provider, expiry | F-06 | P1-1 | `assets/` manifest per series; no generation yet | same asset reused across runs; hash mismatch refuses | store tests, tamper test | no secrets; licence required field | delete manifest | Claude | Codex |
3584:72:| P3-2 | Character sheet / location plate generation adapter (image provider), approval-gated | F-06 | P3-1, P4-1 | one image adapter, default provider stays whichever is already paid for; cost recorded in ledger | regenerating an unchanged asset is a no-op; new asset costs are ledgered | adapter unit tests with fake transport; offline | prompt injection from creative text; upload URL allowlist | disable adapter | Claude | Codex |
3585:73:| P3-3 | Bind references into per-shot prompt compilation and provider payloads | F-06, F-07 | P3-2, P4-2 | reference ids → provider-specific tags and limits | prompt shows `@imageN` mapping; provider limit violations rejected pre-submit | compiler golden tests | upload expiry checked before submit | remove binding fields | Claude | Codex |
3586:75:Exit gate: two shots share one character identity and the compiled prompts prove it; no asset
3587:76:regenerated without a hash change.
3588:78:### Phase 4 — Provider-independent generation
3589:80:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
3590:81:|---|---|---|---|---|---|---|---|---|---|---|
3591:82:| P4-1 | `VideoProvider` protocol: capabilities, payload compile, submit, poll, cost | F-08 | P1-1 | extract KIE into an adapter with byte-identical payloads | KIE adapter golden payload equals current `kie_payload` | adapter contract + golden payload tests | no new credentials path | interface unused until wired | Claude | Codex |
3592:83:| P4-2 | Provider-aware prompt compiler | F-07 | P4-1 | compile same IR to KIE / reference-tagging providers | per-provider golden outputs | compiler tests | injection-safe interpolation | old compiler default | Claude | Codex |
3593:84:| P4-3 | Capability-aware selection (cost, duration, resolution, refs, availability) | F-08, F-20 | P4-1 | pure selector with explicit inputs; no auto-upgrade | selector refuses ineligible provider; cost delta printed in plan | selector tests | none | remove selector | Claude | Codex |
3594:85:| P4-4 | HappyWan/Higgsfield adapter — gated on measured benefit | research register | P4-1, P4-2, benchmark | adapter + capability manifest; no subscription purchase | adapter passes contract tests against sandbox/mocks; live test only with budget approval | contract tests; live run marked blocked until approved | new vendor trust boundary reviewed | delete adapter | Claude | Codex |
3595:87:Exit gate: KIE default unchanged and byte-identical; a second provider selectable but off.
3596:89:### Phase 5 — Quality assurance and selective repair
3597:91:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
3598:92:|---|---|---|---|---|---|---|---|---|---|---|
3599:93:| P5-1 | Deterministic checks stay; add shot-level metrics (motion energy, cut continuity, black within shot bounds) | F-09 | P1-3 | metrics module, no verdicts | metrics reproducible on fixtures | metric unit tests with known clips | none | remove metrics | Claude | Codex |
3600:94:| P5-2 | Model-assisted rubric: narrative adherence, character/location/camera adherence, artifacts — per-shot score with reasons | F-09 | P5-1 | evaluator interface; scores are advisory, never auto-approve | rubric output includes evidence frames; low-confidence flagged | evaluator tests with recorded responses | frames may contain user content; no external upload without consent | disable evaluator | Claude | Codex |
3601:95:| P5-3 | Human review checkpoint in the run state | F-09 | P5-2 | `review.json` per shot: approve/regenerate; run cannot complete without it | a shot without review blocks `check` | state-machine tests | none | delete field | Claude | Codex |
3602:96:| P5-4 | Selective regeneration: per-shot budget, keeps approved clips, invalidates only dependent artifacts | F-10 | P5-3, P4-1 | regenerate one shot; ffmpeg splice; ledger event per attempt | approved shots are byte-identical after a regen of a neighbour | regen tests, hash-preservation test | budget ceiling enforced before submit | resume from snapshot | Claude | Codex |
3603:97:| P5-5 | Variable-duration assembly with transitions | F-05 | P1-3 | timeline assembly, xfade only where specified | frame-exact output for mixed durations | assembly golden tests | none | fixed-duration path | Claude | Codex |
3604:99:Exit gate: an approved shot cannot be silently replaced; a regenerated shot is the only thing
3605:100:that changes; the ledger shows every attempt.
3606:102:### Phase 6 — Dashboard, n8n, benchmark
3607:104:| Task | Objective | Evidence | Deps | Scope | Acceptance | Tests | Security | Rollback | Owner | Review |
3608:105:|---|---|---|---|---|---|---|---|---|---|---|
3609:106:| P6-1 | Dashboard: shot timeline, previz preview, asset browser, quality review, selective regen, final playback | F-15 | P5 | incremental routes + views; all logic stays in CLI/probe | every action exists as a CLI verb first; UI parity test | interaction tests, responsive checks, a11y | no secrets in DOM; CSP unchanged | hide routes | Claude | Codex |
3610:107:| P6-2 | n8n invocation via a CLI wrapper with idempotency key and no duplicate spend | F-14 | P0-4 | duplicate-then-edit workflow (`_cinematic_v1`); never edit live | workflow calls `plan` then stops; render requires explicit approval flag | dry-run flow test; duplicate-spend test | n8n credential store only; no keys in JSON | disable new workflow | Claude | Codex |
3611:108:| P6-3 | Benchmark execution per §2 | F-21 | P2-5, P4-4, P5 | run A–E only with explicit per-run budget approval | report states measured values and blocked cells | harness self-tests offline | budget approval recorded per run | stop after any run | Claude | Codex |
3612:109:| P6-4 | Scorecard refresh with evidence | §3 | P6-3 | `docs/SCORECARD-2026-12-10.md` update | each score cites evidence or says blocked | n/a | none | revert doc | Claude | Codex |
3613:111:## 2. Controlled benchmark methodology
3614:113:Fixture: `business-collapse-short-001` (6 shots, 94 s). Same script, narration and review
3615:114:verdict for every arm. Every arm records: previz wall time, render resource use, agent token
3616:115:use, provider cost (from receipts, not estimates), generation latency, failed submissions,
3617:116:regeneration cost, human minutes, and a blind quality score from two reviewers.
3618:
3619:hook: PostToolUse
3620:hook: PostToolUse
3621:hook: PostToolUse
3622:hook: PostToolUse
3623:hook: PostToolUse
3624:hook: PostToolUse
3625:hook: PostToolUse
3626:hook: PostToolUse
3627:hook: PostToolUse
3628:hook: PostToolUse
3629:hook: PostToolUse
3630:hook: PostToolUse Completed
3631:hook: PostToolUse Completed
3632:hook: PostToolUse Failed
3633:hook: PostToolUse Failed
3634:hook: PostToolUse Completed
3635:hook: PostToolUse Failed
3636:hook: PostToolUse Completed
3637:hook: PostToolUse Failed
3638:hook: PostToolUse Failed
3639:hook: PostToolUse Failed
3640:hook: PostToolUse Failed
3641: exited 1 in 9115ms:
3642:workflows\evolution_video.json:10
3643:workflows\FFPmeg_practice.json:4
3644:workflows\imagevideo2026.json:1
3645:workflows\StorySeries_Generator.json:4
3646:workflows\YoutubeRepost.json:2
3647:git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
3648:spelling of the name, or if a path was included, verify that the path is correct and try again.
3649:At line:2 char:113
3650:+ ... ipeline|ffmpeg|executeCommand' workflows --count-matches; git rev-par ...
3651:+                                                               ~~~
3652:    + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
3653:    + FullyQualifiedErrorId : CommandNotFoundException
3654: 
3655:git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
3656:spelling of the name, or if a path was included, verify that the path is correct and try again.
3657:At line:2 char:141
3658:+ ... d' workflows --count-matches; git rev-parse --short HEAD; git status  ...
3659:+                                                               ~~~
3660:    + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
3661:    + FullyQualifiedErrorId : CommandNotFoundException
3662: 
3663:
3664:hook: PostToolUse
3665:hook: PostToolUse
3666:hook: PostToolUse
3667:hook: PostToolUse
3668:hook: PostToolUse
3669:hook: PostToolUse
3670:hook: PostToolUse
3671:hook: PostToolUse
3672:hook: PostToolUse
3673:hook: PostToolUse
3674:hook: PostToolUse
3675:hook: PostToolUse Completed
3676:hook: PostToolUse Completed
3677:hook: PostToolUse Failed
3678:hook: PostToolUse Failed
3679:hook: PostToolUse Completed
3680:hook: PostToolUse Failed
3681:hook: PostToolUse Completed
3682:hook: PostToolUse Failed
3683:hook: PostToolUse Failed
3684:hook: PostToolUse Failed
3685:hook: PostToolUse Failed
3686:hook: PostToolUse Completed
3687:hook: PostToolUse Completed
3688:hook: PostToolUse Failed
3689:hook: PostToolUse Failed
3690:hook: PostToolUse Completed
3691:hook: PostToolUse Failed
3692:hook: PostToolUse Completed
3693:hook: PostToolUse Failed
3694:hook: PostToolUse Failed
3695:hook: PostToolUse Failed
3696:hook: PostToolUse Failed
3697:hook: PostToolUse Completed
3698:hook: PostToolUse Completed
3699:hook: PostToolUse Failed
3700:hook: PostToolUse Failed
3701:hook: PostToolUse Completed
3702:hook: PostToolUse Failed
3703:hook: PostToolUse Completed
3704:hook: PostToolUse Failed
3705:hook: PostToolUse Failed
3706:hook: PostToolUse Failed
3707:hook: PostToolUse Failed
3708:hook: PostToolUse Completed
3709:hook: PostToolUse Completed
3710:hook: PostToolUse Failed
3711:hook: PostToolUse Failed
3712:hook: PostToolUse Completed
3713:hook: PostToolUse Failed
3714:hook: PostToolUse Completed
3715:hook: PostToolUse Failed
3716:hook: PostToolUse Failed
3717:hook: PostToolUse Failed
3718:hook: PostToolUse Failed
3719:hook: PreToolUse
3720:hook: PreToolUse
3721:hook: PreToolUse
3722:hook: PreToolUse
3723:hook: PreToolUse
3724:hook: PreToolUse
3725:hook: PreToolUse
3726:hook: PreToolUse
3727:hook: PreToolUse
3728:hook: PreToolUse
3729:hook: PreToolUse
3730:hook: PreToolUse
3731:hook: PreToolUse
3732:hook: PreToolUse
3733:hook: PreToolUse
3734:hook: PreToolUse
3735:hook: PreToolUse
3736:hook: PreToolUse
3737:hook: PreToolUse
3738:hook: PreToolUse
3739:hook: PreToolUse
3740:hook: PreToolUse
3741:hook: PreToolUse
3742:hook: PreToolUse
3743:hook: PreToolUse
3744:hook: PreToolUse
3745:hook: PreToolUse
3746:hook: PreToolUse
3747:hook: PreToolUse Completed
3748:hook: PreToolUse Completed
3749:hook: PreToolUse Failed
3750:hook: PreToolUse Failed
3751:hook: PreToolUse Failed
3752:hook: PreToolUse Completed
3753:hook: PreToolUse Completed
3754:hook: PreToolUse Completed
3755:hook: PreToolUse Completed
3756:hook: PreToolUse Failed
3757:hook: PreToolUse Failed
3758:hook: PreToolUse Failed
3759:hook: PreToolUse Completed
3760:hook: PreToolUse Completed
3761:hook: PreToolUse Completed
3762:hook: PreToolUse Completed
3763:hook: PreToolUse Failed
3764:hook: PreToolUse Failed
3765:hook: PreToolUse Failed
3766:hook: PreToolUse Completed
3767:hook: PreToolUse Completed
3768:hook: PreToolUse Completed
3769:hook: PreToolUse Completed
3770:hook: PreToolUse Failed
3771:hook: PreToolUse Failed
3772:hook: PreToolUse Failed
3773:hook: PreToolUse Completed
3774:hook: PreToolUse Completed
3775:exec
3776:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^def |''^KIE_|''^SEGMENT'"' pipelines/blender_kie/long_pipeline.py pipelines/blender_kie/pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
3777:exec
3778:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'plan_hash|series_sha256|approval|preflight_report|ledger_reserve|write_report|expires|remaining|reconcile|status\\W.*unknown' pipelines/blender_kie/long_pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
3779:exec
3780:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '84 tests|129 tests|seedance|janction|blender|long_pipeline|short_pipeline' README.md; rg --files workflows; rg -li 'blender|janction|long_pipeline|short_pipeline' workflows; Get-Item -ErrorAction SilentlyContinue 'C:/Program Files/Git/cmd/git.exe','C:/Program Files/Git/bin/git.exe', '.git/HEAD'; rg -n 'Open|ACCEPT|COMPLETED|blocked|402|balance' pipelines/blender_kie/series/business-collapse-short-001/REVIEW.md | Select-Object -Last 25" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
3781:exec
3782:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '.' pipelines/blender_kie/build_scene.py pipelines/blender_kie/sculta_previz.py pipelines/blender_kie/short_pipeline.py | Select-String 'build_scene.py:(7|1[3-9][0-9])\\b|sculta_previz.py:(2[0-5]|[6-9][0-9]|10[0-9])\\b|short_pipeline.py:([1-9]|[1-7][0-9])\\b'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
3783: succeeded in 1229ms:
3784:pipelines/blender_kie/pipeline.py:25:KIE_API = "https://api.kie.ai/api/v1"
3785:pipelines/blender_kie/pipeline.py:26:KIE_FILES = "https://kieai.redpandaai.co/api/file-stream-upload"
3786:pipelines/blender_kie/pipeline.py:33:def compose_prompt(spec):
3787:pipelines/blender_kie/pipeline.py:59:def kie_payload(spec, video_url):
3788:pipelines/blender_kie/pipeline.py:94:def janction_bin():
3789:pipelines/blender_kie/pipeline.py:99:def render_command(scene_path, spec, out_dir, max_yen, test=False):
3790:pipelines/blender_kie/pipeline.py:117:def shot_manifest(spec, spec_path, out_dir, scene_path, frames):
3791:pipelines/blender_kie/pipeline.py:138:def find_previz(directory):
3792:pipelines/blender_kie/pipeline.py:145:def _request():
3793:pipelines/blender_kie/pipeline.py:150:def upload_to_kie(path, key, remote_name=None):
3794:pipelines/blender_kie/pipeline.py:168:def create_task(payload, key):
3795:pipelines/blender_kie/pipeline.py:183:def poll_task(task_id, key, timeout=900, interval=5):
3796:pipelines/blender_kie/pipeline.py:213:def download(url, destination):
3797:pipelines/blender_kie/pipeline.py:223:def main(argv=None):
3798:pipelines/blender_kie/long_pipeline.py:35:SEGMENTS = 32
3799:pipelines/blender_kie/long_pipeline.py:37:SEGMENT_SECONDS = 15
3800:pipelines/blender_kie/long_pipeline.py:38:SEGMENT_FRAMES = SEGMENT_SECONDS * FPS  # 360
3801:pipelines/blender_kie/long_pipeline.py:46:def total_frames(segment_count):
3802:pipelines/blender_kie/long_pipeline.py:50:def total_seconds(segment_count):
3803:pipelines/blender_kie/long_pipeline.py:58:KIE_BILLED_SECONDS_PER_TASK = 30
3804:pipelines/blender_kie/long_pipeline.py:59:KIE_CREDITS_PER_SECOND = 2.4  # seedance-2-mini 480p with video reference
3805:pipelines/blender_kie/long_pipeline.py:61:KIE_TASK_CREDITS = KIE_BILLED_SECONDS_PER_TASK * KIE_CREDITS_PER_SECOND  # 72
3806:pipelines/blender_kie/long_pipeline.py:79:KIE_CREDIT_URL = pipeline.KIE_API + "/chat/credit"
3807:pipelines/blender_kie/long_pipeline.py:107:def _reject_constant(value):
3808:pipelines/blender_kie/long_pipeline.py:111:def load_series(path):
3809:pipelines/blender_kie/long_pipeline.py:116:def _finite_number(value, label, minimum=0.0):
3810:pipelines/blender_kie/long_pipeline.py:124:def safe_component(value, label):
3811:pipelines/blender_kie/long_pipeline.py:133:def validate_run_path(path, series):
3812:pipelines/blender_kie/long_pipeline.py:154:def _redact_credentials(text):
3813:pipelines/blender_kie/long_pipeline.py:171:def narration_words(text):
3814:pipelines/blender_kie/long_pipeline.py:175:def series_voice_id(series):
3815:pipelines/blender_kie/long_pipeline.py:181:def validate_series(series, dry_run=False, check_music=True,
3816:pipelines/blender_kie/long_pipeline.py:270:def derive_scene_spec(series, segment):
3817:pipelines/blender_kie/long_pipeline.py:287:def narration_characters(series):
3818:pipelines/blender_kie/long_pipeline.py:291:def estimate(series, previz_provider="janction"):
3819:pipelines/blender_kie/long_pipeline.py:317:def plan_summary(series, previz_provider="janction"):
3820:pipelines/blender_kie/long_pipeline.py:342:def _write_json(path, data):
3821:pipelines/blender_kie/long_pipeline.py:349:def _read_json(path, default=None):
3822:pipelines/blender_kie/long_pipeline.py:356:def _sha256_file(path):
3823:pipelines/blender_kie/long_pipeline.py:364:def _sha256_bytes(data):
3824:pipelines/blender_kie/long_pipeline.py:368:def _sha256_lf(path):
3825:pipelines/blender_kie/long_pipeline.py:373:def review_binding(series_path):
3826:pipelines/blender_kie/long_pipeline.py:410:def run_lock(run_dir):
3827:pipelines/blender_kie/long_pipeline.py:444:def plan_hash(series=None):
3828:pipelines/blender_kie/long_pipeline.py:453:def init_run(run_dir, series, approved_budget, previz_provider="janction", review=None):
3829:pipelines/blender_kie/long_pipeline.py:485:def load_run(run_dir, segments_range=(SEGMENTS, SEGMENTS)):
3830:pipelines/blender_kie/long_pipeline.py:505:def op_key(approval, stage, ordinal, attempt=1):
3831:pipelines/blender_kie/long_pipeline.py:512:def ledger_state(ledger):
3832:pipelines/blender_kie/long_pipeline.py:527:def reserve(ledger, approved_usd, key, usd, stage, ordinal, attempt=1,
3833:pipelines/blender_kie/long_pipeline.py:547:def amend_reservation(ledger, approved_usd, key, usd):
3834:pipelines/blender_kie/long_pipeline.py:562:def set_provider(ledger, key, provider_id):
3835:pipelines/blender_kie/long_pipeline.py:570:def commit(ledger, key, usd=None, cost_status="estimated"):
3836:pipelines/blender_kie/long_pipeline.py:583:def release(ledger, key, note="terminal provider failure", charged_usd=0.0,
3837:pipelines/blender_kie/long_pipeline.py:597:def mark_unknown(ledger, key):
3838:pipelines/blender_kie/long_pipeline.py:605:def find_entry(ledger, key):
3839:pipelines/blender_kie/long_pipeline.py:612:def blocking_entries(ledger, stage):
3840:pipelines/blender_kie/long_pipeline.py:634:def assert_no_unknown(ledger, stage):
3841:pipelines/blender_kie/long_pipeline.py:643:def record_provider(run_dir, stage, ordinal, value):
3842:pipelines/blender_kie/long_pipeline.py:650:def _kie_actual(record, fallback_usd):
3843:pipelines/blender_kie/long_pipeline.py:658:def _upload_name(run_uuid, ordinal, generation, path):
3844:pipelines/blender_kie/long_pipeline.py:662:def _url_reachable(url):
3845:pipelines/blender_kie/long_pipeline.py:671:def ensure_reference(uploads, run_uuid, ordinal, path, key,
3846:pipelines/blender_kie/long_pipeline.py:710:def _run(command, **kwargs):
3847:pipelines/blender_kie/long_pipeline.py:716:def ffprobe(path):
3848:pipelines/blender_kie/long_pipeline.py:735:def normalize_video(src, dst, frames=SEGMENT_FRAMES, short_tolerance=0.2):
3849:pipelines/blender_kie/long_pipeline.py:763:def make_card(dst, color_hex, frames=CARD_FRAMES, text=None, accent=None):
3850:pipelines/blender_kie/long_pipeline.py:789:def normalize_voice(src, dst, seconds=SEGMENT_SECONDS):
3851:pipelines/blender_kie/long_pipeline.py:798:def make_silence(dst, seconds):
3852:pipelines/blender_kie/long_pipeline.py:807:def concat_files(paths, dst, reencode_video=False, frames=None):
3853:pipelines/blender_kie/long_pipeline.py:828:def mux(video, audio, dst, music=None):
3854:pipelines/blender_kie/long_pipeline.py:849:def mean_volume(path):
3855:pipelines/blender_kie/long_pipeline.py:863:def black_runs(path, duration=0.5, pix_th=0.10):
3856:pipelines/blender_kie/long_pipeline.py:880:def integrated_loudness(path):
3857:pipelines/blender_kie/long_pipeline.py:892:def black_errors(runs, duration=TOTAL_SECONDS):
3858:pipelines/blender_kie/long_pipeline.py:905:def mapping_errors(mapped, expected):
3859:pipelines/blender_kie/long_pipeline.py:916:def _requests():
3860:pipelines/blender_kie/long_pipeline.py:920:def elevenlabs_tts(series, text, key, speed=None):
3861:pipelines/blender_kie/long_pipeline.py:952:def _voice_env_id():
3862:pipelines/blender_kie/long_pipeline.py:958:def resolved_voice_id(series):
3863:pipelines/blender_kie/long_pipeline.py:976:def elevenlabs_tier(key):
3864:pipelines/blender_kie/long_pipeline.py:980:def elevenlabs_remaining(key):
3865:pipelines/blender_kie/long_pipeline.py:984:def elevenlabs_account(key):
3866:pipelines/blender_kie/long_pipeline.py:994:def kie_credits(key):
3867:pipelines/blender_kie/long_pipeline.py:1004:def _kill_process_tree(process):
3868:pipelines/blender_kie/long_pipeline.py:1013:def janction_balance_yen():
3869:pipelines/blender_kie/long_pipeline.py:1035:def janction_estimate(scene_path, max_yen):
3870:pipelines/blender_kie/long_pipeline.py:1058:def janction_status(job_id):
3871:pipelines/blender_kie/long_pipeline.py:1070:def _gpu_seconds_from_job(job):
3872:pipelines/blender_kie/long_pipeline.py:1086:def janction_render(scene_path, out_dir, max_yen, idem_key, estimate_id=None):
3873:pipelines/blender_kie/long_pipeline.py:1106:def _previz_path(run_dir, ordinal):
3874:pipelines/blender_kie/long_pipeline.py:1110:def _voice_path(run_dir, ordinal):
3875:pipelines/blender_kie/long_pipeline.py:1114:def _clip_path(run_dir, ordinal):
3876:pipelines/blender_kie/long_pipeline.py:1118:def _scene_path(run_dir, ordinal):
3877:pipelines/blender_kie/long_pipeline.py:1122:def previz_binding(run_dir, series, ordinal):
3878:pipelines/blender_kie/long_pipeline.py:1137:def recover_previz(run_dir, series, ordinal, job_id, ledger, ledger_path, key, entry):
3879:pipelines/blender_kie/long_pipeline.py:1168:def stage_previz(run_dir, series, approval, ledger_path, max_yen_per_job):
3880:pipelines/blender_kie/long_pipeline.py:1320:def _previz_still_path(run_dir, ordinal):
3881:pipelines/blender_kie/long_pipeline.py:1324:def _sculta_scene_path(run_dir, ordinal):
3882:pipelines/blender_kie/long_pipeline.py:1328:def stage_previz_sculta(run_dir, series, approval):
3883:pipelines/blender_kie/long_pipeline.py:1364:def previz_ok(path):
3884:pipelines/blender_kie/long_pipeline.py:1377:def voice_ok(path):
3885:pipelines/blender_kie/long_pipeline.py:1388:def _narration_sha(text):
3886:pipelines/blender_kie/long_pipeline.py:1392:def record_voice(run_dir, series, ordinal, attempt, request_id):
3887:pipelines/blender_kie/long_pipeline.py:1406:def voice_receipt(run_dir, series, ordinal):
3888:pipelines/blender_kie/long_pipeline.py:1423:def voice_binding_ok(run_dir, series, ordinal):
3889:pipelines/blender_kie/long_pipeline.py:1429:def tts_attempts_needed(run_dir, series, ledger, run_uuid, ordinal):
3890:pipelines/blender_kie/long_pipeline.py:1453:def stage_voice(run_dir, series, approval, ledger_path, eleven_key):
3891:pipelines/blender_kie/long_pipeline.py:1570:def clip_ok(path):
3892:pipelines/blender_kie/long_pipeline.py:1583:def _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key):
3893:pipelines/blender_kie/long_pipeline.py:1592:def _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key, ledger,
3894:pipelines/blender_kie/long_pipeline.py:1610:def _terminal(error):
3895:pipelines/blender_kie/long_pipeline.py:1614:def _record_clip(run_dir, series, ordinal, task_id, credits):
3896:pipelines/blender_kie/long_pipeline.py:1634:def reconcile_accepted_clip(run_dir, series, ordinal, approval, ledger, ledger_path,
3897:pipelines/blender_kie/long_pipeline.py:1684:def stage_clips(run_dir, series, approval, ledger_path, kie_key):
3898:pipelines/blender_kie/long_pipeline.py:1830:def binding_errors(run_dir, series):
3899:pipelines/blender_kie/long_pipeline.py:1850:def captured_music(run_dir, series, approval):
3900:pipelines/blender_kie/long_pipeline.py:1861:def music_problem(path):
3901:pipelines/blender_kie/long_pipeline.py:1873:def stage_assemble(run_dir, series, approval):
3902:pipelines/blender_kie/long_pipeline.py:1926:def assembly_errors(run_dir, series):
3903:pipelines/blender_kie/long_pipeline.py:1956:def check_run(run_dir, allow_candidate=False, segments_range=(SEGMENTS, SEGMENTS)):
3904:pipelines/blender_kie/long_pipeline.py:2044:def _streams(path):
3905:pipelines/blender_kie/long_pipeline.py:2052:def _safe_duration(path):
3906:pipelines/blender_kie/long_pipeline.py:2059:def write_report(run_dir, series, approval, status="completed", error=None):
3907:pipelines/blender_kie/long_pipeline.py:2106:def pending_work(series, run_dir, provider=None):
3908:pipelines/blender_kie/long_pipeline.py:2165:def command_plan(args, segments_range=(SEGMENTS, SEGMENTS)):
3909:pipelines/blender_kie/long_pipeline.py:2191:def preflight_report(series, approval=None, run_dir=None, provider=None):
3910:pipelines/blender_kie/long_pipeline.py:2290:def _preflight(series, approval, run_dir):
3911:pipelines/blender_kie/long_pipeline.py:2297:def _execute(out, series, approval, args, segments_range=(SEGMENTS, SEGMENTS),
3912:pipelines/blender_kie/long_pipeline.py:2330:def command_render(args, segments_range=(SEGMENTS, SEGMENTS)):
3913:pipelines/blender_kie/long_pipeline.py:2363:def command_resume(args, segments_range=(SEGMENTS, SEGMENTS)):
3914:pipelines/blender_kie/long_pipeline.py:2372:def command_check(args, segments_range=(SEGMENTS, SEGMENTS)):
3915:pipelines/blender_kie/long_pipeline.py:2385:def command_previz(args, segments_range=(SEGMENTS, SEGMENTS)):
3916:pipelines/blender_kie/long_pipeline.py:2409:def command_reconcile(args, segments_range=(SEGMENTS, SEGMENTS)):
3917:pipelines/blender_kie/long_pipeline.py:2444:def load_env_file(path=ENV_FILE, environ=None):
3918:pipelines/blender_kie/long_pipeline.py:2462:def main(argv=None):
3919:
3920:hook: PostToolUse
3921:hook: PostToolUse
3922:hook: PostToolUse
3923:hook: PostToolUse
3924:hook: PostToolUse
3925:hook: PostToolUse
3926:hook: PostToolUse
3927:hook: PostToolUse
3928:hook: PostToolUse
3929:hook: PostToolUse
3930:hook: PostToolUse
3931: succeeded in 1713ms:
3932:391:                       ("series JSON SHA256", "series_sha256")):
3933:403:        "series_sha256": recorded.get("series_sha256") or _sha256_lf(series_path),
3934:404:        "recorded": sorted(recorded) == ["script_sha256", "series_sha256"],
3935:444:def plan_hash(series=None):
3936:469:    approval = {
3937:472:        "series_sha256": _sha256_file(snapshot),
3938:473:        "plan_sha256": plan_hash(series),
3939:479:    _write_json(run_dir / "approval.json", approval)
3940:482:    return approval
3941:487:    approval = _read_json(run_dir / "approval.json")
3942:488:    if not approval:
3943:489:        raise SystemExit("not a run directory (approval.json missing): " + str(run_dir))
3944:491:    if _sha256_file(snapshot) != approval["series_sha256"]:
3945:495:    _finite_number(approval.get("approved_budget_usd"), "approved_budget_usd")
3946:496:    if approval.get("previz_provider", "janction") not in ("janction", "sculta"):
3947:497:        raise SystemExit("approval.json has an unknown previz_provider")
3948:498:    if approval.get("music_sha256"):
3949:500:        if captured is None or _sha256_file(captured) != approval["music_sha256"]:
3950:502:    return series, approval
3951:505:def op_key(approval, stage, ordinal, attempt=1):
3952:506:    return f"{approval['run_uuid']}-{stage}-{ordinal:02d}-a{attempt}"
3953:638:            "unreconciled submissions must be resolved before continuing: "
3954:684:    expires_at = slot.get("expires_at", 0)
3955:688:        and expires_at - UPLOAD_SAFETY_SECONDS > now
3956:702:        "expires_at": now + UPLOAD_TTL_SECONDS,
3957:980:def elevenlabs_remaining(key):
3958:990:    remaining = int(body.get("character_limit", 0)) - int(body.get("character_count", 0))
3959:991:    return remaining, str(body.get("tier", "")).lower()
3960:1162:        entry["note"] = {**note, "usage_unreconciled": True}
3961:1164:        entry["note"] = {**note, "usage_unreconciled": False}
3962:1168:def stage_previz(run_dir, series, approval, ledger_path, max_yen_per_job):
3963:1171:    if approval.get("previz_provider", "janction") == "sculta":
3964:1172:        return stage_previz_sculta(run_dir, series, approval)
3965:1177:        keys = [op_key(approval, "previz", ordinal),
3966:1178:                op_key(approval, "previz", ordinal, attempt=2)]
3967:1234:            key = op_key(approval, "previz", ordinal, attempt=attempt)
3968:1247:                reserve(ledger, approval["approved_budget_usd"], key, ceiling_usd,
3969:1252:                amend_reservation(ledger, approval["approved_budget_usd"], key, ceiling_usd)
3970:1276:                            "reconcile before retrying"
3971:1284:                            f"previz {ordinal:02d} failed twice; reconcile manually"
3972:1290:                    f"(job {job_id or 'unknown'}, status {status or 'unknown'}); "
3973:1328:def stage_previz_sculta(run_dir, series, approval):
3974:1453:def stage_voice(run_dir, series, approval, ledger_path, eleven_key):
3975:1461:            "unreconciled narration submission must be resolved: " + entry["key"]
3976:1465:        * tts_attempts_needed(run_dir, series, ledger, approval["run_uuid"], i)
3977:1468:    remaining = elevenlabs_remaining(eleven_key)
3978:1469:    if remaining < pending_chars:
3979:1470:        raise SystemExit(f"ElevenLabs quota too low: {remaining} characters left")
3980:1478:                f"{existing['state']}; reconcile manually"
3981:1482:            reserve(ledger, approval["approved_budget_usd"], key, usd, "tts", ordinal, attempt)
3982:1512:        first_key = op_key(approval, "tts", ordinal)
3983:1513:        retry_key = op_key(approval, "tts", ordinal, attempt=2)
3984:1534:                "reconcile manually"
3985:1544:                    "reconcile manually"
3986:1549:                    "record; reconcile manually"
3987:1583:def _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key):
3988:1585:    url = ensure_reference(uploads, approval["run_uuid"], ordinal, previz, kie_key)
3989:1634:def reconcile_accepted_clip(run_dir, series, ordinal, approval, ledger, ledger_path,
3990:1641:    keys = [op_key(approval, "kie", ordinal),
3991:1642:            op_key(approval, "kie", ordinal, attempt=2)]
3992:1684:def stage_clips(run_dir, series, approval, ledger_path, kie_key):
3993:1694:        payload = _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key)
3994:1696:            reserve(ledger, approval["approved_budget_usd"], key, usd, "kie", ordinal, attempt)
3995:1714:            reconcile_accepted_clip(run_dir, series, ordinal, approval, ledger, ledger_path, kie_key)
3996:1718:        key1 = op_key(approval, "kie", ordinal)
3997:1719:        key2 = op_key(approval, "kie", ordinal, attempt=2)
3998:1725:                    f"shot {ordinal:02d} has an unknown submission; reconcile manually"
3999:1731:                    f"shot {ordinal:02d} exhausted its KIE retry; reconcile manually"
4000:1776:                    f"KIE submission for shot {ordinal:02d} has no task ID; reconcile manually"
4001:1850:def captured_music(run_dir, series, approval):
4002:1856:    if approval.get("music_sha256") != _sha256_file(captured):
4003:1857:        raise SystemExit("captured music hash does not match the approval")
4004:1873:def stage_assemble(run_dir, series, approval):
4005:1914:    music = captured_music(run_dir, series, approval)
4006:1958:    series, approval = load_run(run_dir, segments_range=segments_range)
4007:2059:def write_report(run_dir, series, approval, status="completed", error=None):
4008:2072:        "run_uuid": approval["run_uuid"],
4009:2073:        "series_sha256": approval["series_sha256"],
4010:2074:        "plan_sha256": approval.get("plan_sha256"),
4011:2075:        "previz_provider": approval.get("previz_provider", "janction"),
4012:2076:        "approved_budget_usd": approval["approved_budget_usd"],
4013:2110:    approval = _read_json(run_dir / "approval.json", {})
4014:2111:    run_uuid = approval.get("run_uuid", "")
4015:2112:    provider = provider or approval.get("previz_provider", "janction")
4016:2191:def preflight_report(series, approval=None, run_dir=None, provider=None):
4017:2197:    approval = approval or {}
4018:2198:    provider = provider or approval.get("previz_provider", "janction")
4019:2235:    if pending and approval.get("approved_budget_usd") is not None:
4020:2237:        available = (approval["approved_budget_usd"]
4021:2241:            f"remaining work ${pending['usd']} exceeds available authorization "
4022:2242:            f"${available:.2f} (approved ${approval['approved_budget_usd']})",
4023:2257:            remaining, tier = elevenlabs_account(os.environ["ELEVENLABS_API_KEY"])
4024:2258:            add("elevenlabs:quota", remaining >= need, f">= {need} characters",
4025:2259:                remaining, f"ElevenLabs quota too low: {remaining} characters left",
4026:2290:def _preflight(series, approval, run_dir):
4027:2291:    report = preflight_report(series, approval, run_dir)
4028:2297:def _execute(out, series, approval, args, segments_range=(SEGMENTS, SEGMENTS),
4029:2302:            _preflight(series, approval, out)
4030:2304:        stage_previz(out, series, approval, ledger_path, args.max_yen)
4031:2305:        stage_voice(out, series, approval, ledger_path, os.environ["ELEVENLABS_API_KEY"])
4032:2306:        stage_clips(out, series, approval, ledger_path, os.environ["KIE_API_KEY"])
4033:2307:        stage_assemble(out, series, approval)
4034:2308:        write_report(out, series, approval, status="checking")
4035:2312:        record = write_report(out, series, approval)
4036:2319:            write_report(out, series, approval, status="failed", error=message)
4037:2346:                            ("series_sha256", series_path)):
4038:2357:        approval = init_run(out, series, approved, provider, review)
4039:2358:        _execute(out, series, approval, args, segments_range=segments_range,
4040:2365:    series, approval = load_run(out, segments_range=segments_range)
4041:2368:        _execute(out, series, approval, args, segments_range=segments_range)
4042:2378:    series, _approval = load_run(args.run, segments_range=segments_range)
4043:2388:    series, approval = load_run(out, segments_range=segments_range)
4044:2389:    provider = approval.get("previz_provider", "janction")
4045:2395:        stage_previz(out, series, approval, out / "ledger.json", 0)
4046:2409:def command_reconcile(args, segments_range=(SEGMENTS, SEGMENTS)):
4047:2428:            release(ledger, args.key, note=args.evidence or "reconciled manually",
4048:2430:        find_entry(ledger, args.key)["reconciled"] = {
4049:2491:    reconcile = sub.add_parser(
4050:2492:        "reconcile", help="record the real outcome of an intent or unknown entry")
4051:2493:    reconcile.add_argument("--run", required=True)
4052:2494:    reconcile.add_argument("--key", required=True, help="ledger operation key")
4053:2495:    reconcile.add_argument("--outcome", required=True, choices=("committed", "failed"))
4054:2496:    reconcile.add_argument("--usd", required=True, type=float,
4055:2498:    reconcile.add_argument("--evidence", default="",
4056:2500:    reconcile.set_defaults(fn=command_reconcile)
4057:
4058:hook: PostToolUse
4059:hook: PostToolUse
4060:hook: PostToolUse
4061:hook: PostToolUse
4062:hook: PostToolUse
4063:hook: PostToolUse
4064:hook: PostToolUse
4065:hook: PostToolUse
4066:hook: PostToolUse
4067:hook: PostToolUse
4068:hook: PostToolUse
4069: succeeded in 2863ms:
4070:
4071:pipelines/blender_kie/short_pipeline.py:1:"""Short-form pipeline: 1-32 shots, duration = 4 s + 15 s * N.
4072:pipelines/blender_kie/short_pipeline.py:2:
4073:pipelines/blender_kie/short_pipeline.py:3:Thin CLI over the shared, parameterized core in `long_pipeline.py`. Plan:
4074:pipelines/blender_kie/short_pipeline.py:4:PLAN-SHORT.md. The 8-minute pipeline keeps its exact-32 contract; this
4075:pipelines/blender_kie/short_pipeline.py:5:entry point accepts any 1-32 segment series and derives every frame total
4076:pipelines/blender_kie/short_pipeline.py:6:from the series itself.
4077:pipelines/blender_kie/short_pipeline.py:7:
4078:pipelines/blender_kie/short_pipeline.py:8:Nothing here spends money unless `render` is called with `--approve-budget`.
4079:pipelines/blender_kie/short_pipeline.py:9:"""
4080:pipelines/blender_kie/short_pipeline.py:10:
4081:pipelines/blender_kie/short_pipeline.py:11:import argparse
4082:pipelines/blender_kie/short_pipeline.py:12:import sys
4083:pipelines/blender_kie/short_pipeline.py:13:from functools import partial
4084:pipelines/blender_kie/short_pipeline.py:14:
4085:pipelines/blender_kie/short_pipeline.py:15:import long_pipeline as core
4086:pipelines/blender_kie/short_pipeline.py:16:
4087:pipelines/blender_kie/short_pipeline.py:17:SEGMENT_RANGE = (1, core.SEGMENTS)
4088:pipelines/blender_kie/short_pipeline.py:18:
4089:pipelines/blender_kie/short_pipeline.py:19:
4090:pipelines/blender_kie/short_pipeline.py:20:def main(argv=None):
4091:pipelines/blender_kie/short_pipeline.py:21:    core.load_env_file()
4092:pipelines/blender_kie/short_pipeline.py:22:    parser = argparse.ArgumentParser(description=__doc__)
4093:pipelines/blender_kie/short_pipeline.py:23:    sub = parser.add_subparsers(dest="command", required=True)
4094:pipelines/blender_kie/short_pipeline.py:24:
4095:pipelines/blender_kie/short_pipeline.py:25:    plan = sub.add_parser("plan", help="validate the series and print the 
4096:plan and cost")
4097:pipelines/blender_kie/short_pipeline.py:26:    plan.add_argument("--series", required=True)
4098:pipelines/blender_kie/short_pipeline.py:27:    plan.add_argument("--out", help="run directory the plan would use")
4099:pipelines/blender_kie/short_pipeline.py:28:    plan.add_argument("--dry-run", action="store_true", help="offline; no 
4100:keys, no network")
4101:pipelines/blender_kie/short_pipeline.py:29:    plan.add_argument("--previz-provider", choices=("janction", "sculta"),
4102:pipelines/blender_kie/short_pipeline.py:30:                      default="janction", help="janction cloud previz 
4103:(default) or local sculta")
4104:pipelines/blender_kie/short_pipeline.py:31:    plan.add_argument("--forma-preview", action="store_true",
4105:pipelines/blender_kie/short_pipeline.py:32:                      help="render the offline 4-view Forma proxy for shot 
4106:1 into --out/forma-preview")
4107:pipelines/blender_kie/short_pipeline.py:33:    plan.set_defaults(fn=partial(core.command_plan, 
4108:segments_range=SEGMENT_RANGE))
4109:pipelines/blender_kie/short_pipeline.py:34:
4110:pipelines/blender_kie/short_pipeline.py:35:    render = sub.add_parser("render", help="run the full pipeline; spends 
4111:money")
4112:pipelines/blender_kie/short_pipeline.py:36:    render.add_argument("--series", required=True)
4113:pipelines/blender_kie/short_pipeline.py:37:    render.add_argument("--out", required=True)
4114:pipelines/blender_kie/short_pipeline.py:38:    render.add_argument("--approve-budget", type=float, required=True, 
4115:help="USD ceiling")
4116:pipelines/blender_kie/short_pipeline.py:39:    render.add_argument("--max-yen", type=int, default=40, help="per-job 
4117:JANCTION ceiling")
4118:pipelines/blender_kie/short_pipeline.py:40:    render.add_argument("--previz-provider", choices=("janction", "sculta"),
4119:pipelines/blender_kie/short_pipeline.py:41:                        default="janction", help="janction cloud previz 
4120:(default) or local sculta")
4121:pipelines/blender_kie/short_pipeline.py:42:    render.set_defaults(fn=partial(core.command_render, 
4122:segments_range=SEGMENT_RANGE))
4123:pipelines/blender_kie/short_pipeline.py:43:
4124:pipelines/blender_kie/short_pipeline.py:44:    resume = sub.add_parser("resume", help="continue an existing run from 
4125:its snapshot")
4126:pipelines/blender_kie/short_pipeline.py:45:    resume.add_argument("--run", required=True)
4127:pipelines/blender_kie/short_pipeline.py:46:    resume.add_argument("--max-yen", type=int, default=40)
4128:pipelines/blender_kie/short_pipeline.py:47:    resume.set_defaults(fn=partial(core.command_resume, 
4129:segments_range=SEGMENT_RANGE))
4130:pipelines/blender_kie/short_pipeline.py:48:
4131:pipelines/blender_kie/short_pipeline.py:49:    check = sub.add_parser("check", help="verify artifacts without 
4132:spending")
4133:pipelines/blender_kie/short_pipeline.py:50:    check.add_argument("--run", required=True)
4134:pipelines/blender_kie/short_pipeline.py:51:    check.set_defaults(fn=partial(core.command_check, 
4135:segments_range=SEGMENT_RANGE))
4136:pipelines/blender_kie/short_pipeline.py:52:
4137:pipelines/blender_kie/short_pipeline.py:53:    previz = sub.add_parser(
4138:pipelines/blender_kie/short_pipeline.py:54:        "previz", help="refresh local sculta previz for an existing run; no 
4139:spend")
4140:pipelines/blender_kie/short_pipeline.py:55:    previz.add_argument("--run", required=True)
4141:pipelines/blender_kie/short_pipeline.py:56:    previz.set_defaults(fn=partial(core.command_previz, 
4142:segments_range=SEGMENT_RANGE))
4143:pipelines/blender_kie/short_pipeline.py:57:
4144:pipelines/blender_kie/short_pipeline.py:58:    reconcile = sub.add_parser(
4145:pipelines/blender_kie/short_pipeline.py:59:        "reconcile", help="record the real outcome of an intent or unknown 
4146:entry")
4147:pipelines/blender_kie/short_pipeline.py:60:    reconcile.add_argument("--run", required=True)
4148:pipelines/blender_kie/short_pipeline.py:61:    reconcile.add_argument("--key", required=True, help="ledger operation 
4149:key")
4150:pipelines/blender_kie/short_pipeline.py:62:    reconcile.add_argument("--outcome", required=True, 
4151:choices=("committed", "failed"))
4152:pipelines/blender_kie/short_pipeline.py:63:    reconcile.add_argument("--usd", required=True, type=float,
4153:pipelines/blender_kie/short_pipeline.py:64:                           help="amount the provider actually charged")
4154:pipelines/blender_kie/short_pipeline.py:65:    reconcile.add_argument("--evidence", default="",
4155:pipelines/blender_kie/short_pipeline.py:66:                           help="provider receipt id, statement line, or 
4156:URL")
4157:pipelines/blender_kie/short_pipeline.py:67:    reconcile.set_defaults(fn=partial(core.command_reconcile, 
4158:segments_range=SEGMENT_RANGE))
4159:pipelines/blender_kie/short_pipeline.py:68:
4160:pipelines/blender_kie/short_pipeline.py:69:    args = parser.parse_args(argv)
4161:pipelines/blender_kie/short_pipeline.py:70:    return args.fn(args)
4162:pipelines/blender_kie/short_pipeline.py:71:
4163:pipelines/blender_kie/short_pipeline.py:72:
4164:pipelines/blender_kie/short_pipeline.py:73:if __name__ == "__main__":
4165:pipelines/blender_kie/short_pipeline.py:74:    sys.exit(main())
4166:pipelines/blender_kie/sculta_previz.py:20:PAD_COLOR = "0xf2f2f2"
4167:pipelines/blender_kie/sculta_previz.py:21:VIEWS = {"orbit": "iso", "push": "front", "pan": "iso", "static": "front"}
4168:pipelines/blender_kie/sculta_previz.py:24:def _hex_rgb(value):
4169:pipelines/blender_kie/sculta_previz.py:25:    return tuple(round(int(value[i:i + 2], 16) / 255, 4) for i in (1, 3, 5))
4170:pipelines/blender_kie/sculta_previz.py:60:    stream = streams[0]
4171:pipelines/blender_kie/sculta_previz.py:61:    return (stream.get("codec_name") == "png"
4172:pipelines/blender_kie/sculta_previz.py:62:            and stream.get("width") == SCULTA_SIZE
4173:pipelines/blender_kie/sculta_previz.py:63:            and stream.get("height") == SCULTA_SIZE)
4174:pipelines/blender_kie/sculta_previz.py:66:def render_still(script_text, script_path, png_path, camera_move, 
4175:timeout=180):
4176:pipelines/blender_kie/sculta_previz.py:67:    """Render one square PNG with sculta; raises RuntimeError with provider 
4177:output."""
4178:pipelines/blender_kie/sculta_previz.py:68:    script_path = Path(script_path)
4179:pipelines/blender_kie/sculta_previz.py:69:    png_path = Path(png_path)
4180:pipelines/blender_kie/sculta_previz.py:70:    script_path.write_text(script_text, encoding="utf8")
4181:pipelines/blender_kie/sculta_previz.py:71:    npx = shutil.which("npx") or "npx"
4182:pipelines/blender_kie/sculta_previz.py:72:    command = [npx, "-y", "-p", SCULTA_PACKAGE, "sculta", "render", 
4183:"--scene",
4184:pipelines/blender_kie/sculta_previz.py:73:               "--view", VIEWS[camera_move], "--size", str(SCULTA_SIZE),
4185:pipelines/blender_kie/sculta_previz.py:74:               "--out", str(png_path), str(script_path)]
4186:pipelines/blender_kie/sculta_previz.py:75:    try:
4187:pipelines/blender_kie/sculta_previz.py:76:        result = subprocess.run(command, capture_output=True, text=True, 
4188:timeout=timeout)
4189:pipelines/blender_kie/sculta_previz.py:77:    except (OSError, subprocess.SubprocessError) as error:
4190:pipelines/blender_kie/sculta_previz.py:78:        raise RuntimeError("sculta render could not run: " + str(error)) 
4191:from error
4192:pipelines/blender_kie/sculta_previz.py:79:    if result.returncode != 0:
4193:pipelines/blender_kie/sculta_previz.py:80:        detail = (result.stdout + result.stderr).strip()[-800:]
4194:pipelines/blender_kie/sculta_previz.py:81:        raise RuntimeError("sculta render failed: " + detail)
4195:pipelines/blender_kie/sculta_previz.py:82:    if not still_ok(png_path):
4196:pipelines/blender_kie/sculta_previz.py:83:        raise RuntimeError("sculta render produced no valid still")
4197:pipelines/blender_kie/sculta_previz.py:86:def make_motion_video(still, dst, camera_move, frames, fps, width, height, 
4198:timeout=180):
4199:pipelines/blender_kie/sculta_previz.py:87:    """Turn the still into a previz clip with a synthetic camera move."""
4200:pipelines/blender_kie/sculta_previz.py:88:    pad_top = (height - width) // 2
4201:pipelines/blender_kie/sculta_previz.py:89:    if camera_move == "push":
4202:pipelines/blender_kie/sculta_previz.py:90:        zoom = (f"zoompan=z='1+0.25*on/{frames}':d=1:"
4203:pipelines/blender_kie/sculta_previz.py:91:                
4204:f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}")
4205:pipelines/blender_kie/sculta_previz.py:92:    elif camera_move == "pan":
4206:pipelines/blender_kie/sculta_previz.py:93:        zoom = (f"zoompan=z='1.08':d=1:x='(iw-iw/zoom)*on/{frames}':"
4207:pipelines/blender_kie/sculta_previz.py:94:                f"y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}")
4208:pipelines/blender_kie/sculta_previz.py:95:    elif camera_move == "orbit":
4209:pipelines/blender_kie/sculta_previz.py:96:        zoom = (f"zoompan=z='1.08':d=1:x='(iw-iw/zoom)*(1-on/{frames})':"
4210:pipelines/blender_kie/sculta_previz.py:97:                f"y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}")
4211:pipelines/blender_kie/sculta_previz.py:98:    else:
4212:pipelines/blender_kie/sculta_previz.py:99:        zoom = 
4213:(f"zoompan=z='1':d=1:x='0':y='0':s={width}x{height}:fps={fps}")
4214:pipelines/blender_kie/sculta_previz.py:100:    graph = (f"drawbox=x=0:y=0:w=64:h=48:color={PAD_COLOR}:t=fill,"
4215:pipelines/blender_kie/sculta_previz.py:101:             f"scale={width}:{width}:flags=lanczos,"
4216:pipelines/blender_kie/sculta_previz.py:102:             f"pad={width}:{height}:0:{pad_top}:color={PAD_COLOR},{zoom}")
4217:pipelines/blender_kie/sculta_previz.py:103:    command = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1",
4218:pipelines/blender_kie/sculta_previz.py:104:               "-framerate", str(fps), "-i", str(still), "-vf", graph,
4219:pipelines/blender_kie/sculta_previz.py:105:               "-frames:v", str(frames), "-pix_fmt", "yuv420p",
4220:pipelines/blender_kie/sculta_previz.py:106:               "-c:v", "libx264", "-r", str(fps), str(dst)]
4221:pipelines/blender_kie/sculta_previz.py:107:    try:
4222:pipelines/blender_kie/sculta_previz.py:108:        result = subprocess.run(command, capture_output=True, text=True, 
4223:timeout=timeout)
4224:pipelines/blender_kie/sculta_previz.py:109:    except (OSError, subprocess.SubprocessError) as error:
4225:pipelines/blender_kie/build_scene.py:7:CAMERA_MOVES = {"orbit", "push", "pan", "static"}
4226:pipelines/blender_kie/build_scene.py:130:def material(name, rgb, roughness=0.65):
4227:pipelines/blender_kie/build_scene.py:131:    mat = bpy.data.materials.new(name)
4228:pipelines/blender_kie/build_scene.py:132:    mat.use_nodes = True
4229:pipelines/blender_kie/build_scene.py:133:    bsdf = mat.node_tree.nodes["Principled BSDF"]
4230:pipelines/blender_kie/build_scene.py:134:    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
4231:pipelines/blender_kie/build_scene.py:135:    bsdf.inputs["Roughness"].default_value = roughness
4232:pipelines/blender_kie/build_scene.py:136:    return mat
4233:pipelines/blender_kie/build_scene.py:139:bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
4234:pipelines/blender_kie/build_scene.py:140:ground = bpy.context.object
4235:pipelines/blender_kie/build_scene.py:141:ground.name = "Ground"
4236:pipelines/blender_kie/build_scene.py:142:ground.data.materials.append(material("GroundMat", GROUND))
4237:pipelines/blender_kie/build_scene.py:144:# Subject is a simple capsule built from primitives so it reads as a 
4238:character.
4239:pipelines/blender_kie/build_scene.py:145:bpy.ops.mesh.primitive_uv_sphere_add(radius=0.45, location=(0, 0, 0.9))
4240:pipelines/blender_kie/build_scene.py:146:head = bpy.context.object
4241:pipelines/blender_kie/build_scene.py:147:head.name = "SubjectHead"
4242:pipelines/blender_kie/build_scene.py:148:head.data.materials.append(material("SubjectMat", SUBJECT))
4243:pipelines/blender_kie/build_scene.py:150:bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=1.1, location=(0, 0, 
4244:0.05))
4245:pipelines/blender_kie/build_scene.py:151:body = bpy.context.object
4246:pipelines/blender_kie/build_scene.py:152:body.name = "SubjectBody"
4247:pipelines/blender_kie/build_scene.py:153:body.data.materials.append(material("SubjectMat2", SUBJECT))
4248:pipelines/blender_kie/build_scene.py:155:# Friendly cube actor, fixed on the opposite side of the orbit path.
4249:pipelines/blender_kie/build_scene.py:156:bpy.ops.mesh.primitive_cube_add(size=1.2, location=(-1.8, 0, 0.6))
4250:pipelines/blender_kie/build_scene.py:157:cube = bpy.context.object
4251:pipelines/blender_kie/build_scene.py:158:cube.name = "Companion"
4252:pipelines/blender_kie/build_scene.py:159:cube.data.materials.append(material("AccentMat", ACCENT))
4253:pipelines/blender_kie/build_scene.py:161:bpy.ops.object.light_add(type="AREA", location=(-3.5, -3.5, 5.0))
4254:pipelines/blender_kie/build_scene.py:162:key = bpy.context.object
4255:pipelines/blender_kie/build_scene.py:163:key.name = "Key"
4256:pipelines/blender_kie/build_scene.py:164:key.data.energy = 900
4257:pipelines/blender_kie/build_scene.py:165:key.data.size = 5
4258:pipelines/blender_kie/build_scene.py:167:bpy.ops.object.light_add(type="AREA", location=(3.5, 2.0, 3.0))
4259:pipelines/blender_kie/build_scene.py:168:fill = bpy.context.object
4260:pipelines/blender_kie/build_scene.py:169:fill.name = "Fill"
4261:pipelines/blender_kie/build_scene.py:170:fill.data.energy = 250
4262:pipelines/blender_kie/build_scene.py:171:fill.data.size = 4
4263:pipelines/blender_kie/build_scene.py:173:world = bpy.data.worlds.new("World")
4264:pipelines/blender_kie/build_scene.py:174:world.use_nodes = True
4265:pipelines/blender_kie/build_scene.py:175:world.node_tree.nodes["Background"].inputs[0].default_value = (0.05, 0.06, 
4266:0.08, 1)
4267:pipelines/blender_kie/build_scene.py:176:scene.world = world
4268:pipelines/blender_kie/build_scene.py:178:bpy.ops.object.camera_add(location=CAM_START)
4269:pipelines/blender_kie/build_scene.py:179:cam = bpy.context.object
4270:pipelines/blender_kie/build_scene.py:180:cam.name = "Camera"
4271:pipelines/blender_kie/build_scene.py:181:scene.camera = cam
4272:pipelines/blender_kie/build_scene.py:183:target = bpy.data.objects.new("Target", None)
4273:pipelines/blender_kie/build_scene.py:184:scene.collection.objects.link(target)
4274:pipelines/blender_kie/build_scene.py:185:target.location = (-0.9, 0, 0.8)
4275:pipelines/blender_kie/build_scene.py:186:track = cam.constraints.new(type="TRACK_TO")
4276:pipelines/blender_kie/build_scene.py:187:track.target = target
4277:pipelines/blender_kie/build_scene.py:188:track.track_axis = "TRACK_NEGATIVE_Z"
4278:pipelines/blender_kie/build_scene.py:189:track.up_axis = "UP_Y"
4279:pipelines/blender_kie/build_scene.py:191:for frame, position in ((1, CAM_START), (FRAMES, CAM_END)):
4280:pipelines/blender_kie/build_scene.py:192:    cam.location = Vector(position)
4281:pipelines/blender_kie/build_scene.py:193:    cam.keyframe_insert(data_path="location", frame=frame)
4282:pipelines/blender_kie/build_scene.py:194:'''
4283:
4284:
4285:
4286:hook: PostToolUse
4287:hook: PostToolUse
4288:hook: PostToolUse
4289:hook: PostToolUse
4290:hook: PostToolUse
4291:hook: PostToolUse
4292:hook: PostToolUse
4293:hook: PostToolUse
4294:hook: PostToolUse
4295:hook: PostToolUse
4296:hook: PostToolUse
4297: succeeded in 5282ms:
4298:14:| Long-form pipeline | `pipelines/blender_kie/` | Script + `series.json` → 32 previz shots → voice → 32 clips → `final.mp4` |
4299:21:`pipelines/blender_kie/long_pipeline.py` produces a 480×854, 24 fps, 484-second video from
4300:33:cd pipelines/blender_kie
4301:36:python long_pipeline.py plan \
4302:41:python long_pipeline.py render \
4303:45:python long_pipeline.py check --run runs/business-collapse-001/2026-11-28-a
4304:97:cd pipelines/blender_kie
4305:101:129 tests cover validation, KIE payloads, upload expiry, budgets, retries, resume, bindings,
4306:workflows\StorySeries_Generator.json
4307:workflows\nanobananHailu.json
4308:workflows\sora2_setup.md
4309:workflows\TelegramBot.json
4310:workflows\Veo3longVideos.json
4311:workflows\YoutubeRepost.json
4312:workflows\FFPmeg_practice.json
4313:workflows\evolution_video.json
4314:workflows\imagevideo2026.json
4315:workflows\sora2.json
4316:
4317:
4318:    Directory: C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\.git
4319:
4320:
4321:Mode                 LastWriteTime         Length Name                                                                 
4322:----                 -------------         ------ ----                                                                 
4323:-a----        04/12/2026     17:14             21 HEAD                                                                 
4324:33:- A paid run remains blocked until the reviewer records an APPROVED verdict here and the user
4325:158:- Status: DRAFT. A paid run remains blocked until the independent reviewer records an
4326:177:  No web browsing, provider calls, balance probes, TTS, KIE/JANCTION calls, rendering, or
4327:297:- Status: DRAFT. A paid run remains blocked until the independent reviewer records an
4328:319:  browsing, provider calls, balance probes, TTS, KIE/JANCTION calls, rendering, or spend.
4329:440:KIE or JANCTION submission, no render, no spend. The 402 evidence from 2026-12-07 stands.
4330:
4331:
4332:
4333:hook: PostToolUse
4334:hook: PostToolUse
4335:hook: PostToolUse
4336:hook: PostToolUse
4337:hook: PostToolUse
4338:hook: PostToolUse
4339:hook: PostToolUse
4340:hook: PostToolUse
4341:hook: PostToolUse
4342:hook: PostToolUse
4343:hook: PostToolUse
4344:hook: PostToolUse Completed
4345:hook: PostToolUse Completed
4346:hook: PostToolUse Failed
4347:hook: PostToolUse Failed
4348:hook: PostToolUse Completed
4349:hook: PostToolUse Failed
4350:hook: PostToolUse Completed
4351:hook: PostToolUse Failed
4352:hook: PostToolUse Failed
4353:hook: PostToolUse Failed
4354:hook: PostToolUse Failed
4355:hook: PostToolUse Completed
4356:hook: PostToolUse Completed
4357:hook: PostToolUse Failed
4358:hook: PostToolUse Failed
4359:hook: PostToolUse Completed
4360:hook: PostToolUse Failed
4361:hook: PostToolUse Completed
4362:hook: PostToolUse Failed
4363:hook: PostToolUse Failed
4364:hook: PostToolUse Failed
4365:hook: PostToolUse Failed
4366:hook: PostToolUse Completed
4367:hook: PostToolUse Completed
4368:hook: PostToolUse Failed
4369:hook: PostToolUse Failed
4370:hook: PostToolUse Completed
4371:hook: PostToolUse Failed
4372:hook: PostToolUse Completed
4373:hook: PostToolUse Failed
4374:hook: PostToolUse Failed
4375:hook: PostToolUse Failed
4376:hook: PostToolUse Failed
4377:hook: PostToolUse Completed
4378:hook: PostToolUse Completed
4379:hook: PostToolUse Failed
4380:hook: PostToolUse Failed
4381:hook: PostToolUse Completed
4382:hook: PostToolUse Failed
4383:hook: PostToolUse Completed
4384:hook: PostToolUse Failed
4385:hook: PostToolUse Failed
4386:hook: PostToolUse Failed
4387:hook: PostToolUse Failed
4388:codex
4389:The plan puts variable duration ahead of provider-aware validation and makes the reference phase depend on work scheduled after it. I’m checking how those changes would affect preflight, pending submissions, and existing run snapshots.
4390:hook: PreToolUse
4391:hook: PreToolUse
4392:hook: PreToolUse
4393:hook: PreToolUse
4394:hook: PreToolUse
4395:hook: PreToolUse
4396:hook: PreToolUse
4397:hook: PreToolUse
4398:hook: PreToolUse
4399:hook: PreToolUse
4400:hook: PreToolUse
4401:hook: PreToolUse
4402:hook: PreToolUse
4403:hook: PreToolUse
4404:hook: PreToolUse
4405:hook: PreToolUse
4406:hook: PreToolUse
4407:hook: PreToolUse
4408:hook: PreToolUse
4409:hook: PreToolUse
4410:hook: PreToolUse
4411:hook: PreToolUse
4412:hook: PreToolUse
4413:hook: PreToolUse
4414:hook: PreToolUse
4415:hook: PreToolUse
4416:hook: PreToolUse
4417:hook: PreToolUse
4418:hook: PreToolUse
4419:hook: PreToolUse
4420:hook: PreToolUse
4421:hook: PreToolUse
4422:hook: PreToolUse
4423:hook: PreToolUse
4424:hook: PreToolUse
4425:hook: PreToolUse
4426:hook: PreToolUse
4427:hook: PreToolUse
4428:hook: PreToolUse
4429:hook: PreToolUse
4430:hook: PreToolUse
4431:hook: PreToolUse
4432:hook: PreToolUse Completed
4433:hook: PreToolUse Completed
4434:hook: PreToolUse Failed
4435:hook: PreToolUse Failed
4436:hook: PreToolUse Failed
4437:hook: PreToolUse Completed
4438:hook: PreToolUse Completed
4439:hook: PreToolUse Completed
4440:hook: PreToolUse Completed
4441:hook: PreToolUse Failed
4442:hook: PreToolUse Failed
4443:hook: PreToolUse Failed
4444:hook: PreToolUse Completed
4445:hook: PreToolUse Completed
4446:hook: PreToolUse Completed
4447:hook: PreToolUse Completed
4448:hook: PreToolUse Failed
4449:hook: PreToolUse Failed
4450:hook: PreToolUse Failed
4451:hook: PreToolUse Completed
4452:hook: PreToolUse Completed
4453:hook: PreToolUse Completed
4454:hook: PreToolUse Completed
4455:hook: PreToolUse Failed
4456:hook: PreToolUse Failed
4457:hook: PreToolUse Failed
4458:hook: PreToolUse Completed
4459:hook: PreToolUse Completed
4460:hook: PreToolUse Completed
4461:hook: PreToolUse Completed
4462:hook: PreToolUse Failed
4463:hook: PreToolUse Failed
4464:hook: PreToolUse Failed
4465:hook: PreToolUse Completed
4466:hook: PreToolUse Completed
4467:hook: PreToolUse Completed
4468:hook: PreToolUse Completed
4469:hook: PreToolUse Failed
4470:hook: PreToolUse Failed
4471:hook: PreToolUse Failed
4472:hook: PreToolUse Completed
4473:hook: PreToolUse Completed
4474:exec
4475:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p = Get-Content '"'pipelines/blender_kie/long_pipeline.py'; foreach ("'$i in @(181..205 + 240..285 + 291..341 + 373..408 + 444..545)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
4476:exec
4477:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p = Get-Content '"'pipelines/blender_kie/long_pipeline.py'; foreach ("'$i in @(612..708 + 1328..1361 + 1684..1710 + 2106..2190 + 2191..2288)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
4478:exec
4479:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p = Get-Content '"'pipelines/blender_kie/pipeline.py'; foreach ("'$i in @(33..91 + 150..222 + 251..322)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
4480:exec
4481:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'benchmark|wall.time|human.minutes|token.usage' -g '*.py' -g '*.rs' -g '*.js' pipelines dashboard; rg -n '4.?15|4.?30|seedance-2-5|seedance-2-fast' docs pipelines/blender_kie -g '*.md' -g '*.py' -g '"'!codex-review*'"' | Select-Object -First 55; rg -n 'test_.*(dry_run|preflight|retry|resume|ssrf|subprocess)' pipelines/blender_kie/tests" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
4482:exec
4483:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p = Get-Content '"'pipelines/blender_kie/long_pipeline.py'; foreach ("'$i in @(1873..1954 + 2297..2441)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
4484:exec
4485:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p = Get-Content '"'dashboard/src/main.rs'; foreach ("'$i in @(168..185 + 895..938 + 1040..1155)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
4486: succeeded in 1016ms:
4487:181: def validate_series(series, dry_run=False, check_music=True,
4488:182:                     segments_range=(SEGMENTS, SEGMENTS)):
4489:183:     if not isinstance(series, dict):
4490:184:         raise ValueError("series must be an object")
4491:185:     for key in ("series_id", "run_id", "title"):
4492:186:         if not str(series.get(key, "")).strip():
4493:187:             raise ValueError(key + " is required")
4494:188:     if series.get("fps") != FPS:
4495:189:         raise ValueError(f"fps must be {FPS}")
4496:190:     if list(series.get("resolution") or []) != [WIDTH, HEIGHT]:
4497:191:         raise ValueError(f"resolution must be [{WIDTH}, {HEIGHT}]")
4498:192:     if series.get("segment_seconds") != SEGMENT_SECONDS:
4499:193:         raise ValueError(f"segment_seconds must be {SEGMENT_SECONDS}")
4500:194:     kie = series.get("kie") or {}
4501:195:     if not isinstance(kie, dict):
4502:196:         raise ValueError("kie must be an object")
4503:197:     if kie.get("model") != "bytedance/seedance-2-mini":
4504:198:         raise ValueError("kie.model must be bytedance/seedance-2-mini")
4505:199:     if kie.get("resolution") != "480p":
4506:200:         raise ValueError("kie.resolution must be 480p")
4507:201:     if kie.get("aspect_ratio") != "9:16":
4508:202:         raise ValueError("kie.aspect_ratio must be 9:16")
4509:203:     if kie.get("generate_audio") is not False:
4510:204:         raise ValueError("kie.generate_audio must be false; narration is separate")
4511:205:     voice = series.get("voice") or {}
4512:240:         if not isinstance(segment, dict):
4513:241:             raise ValueError(where + " must be an object")
4514:242:         shot_id = segment.get("shot_id")
4515:243:         if not isinstance(shot_id, str) or not SHOT_ID.fullmatch(shot_id):
4516:244:             raise ValueError(where + ".shot_id must match ^[A-Za-z0-9_-]{1,32}$")
4517:245:         if shot_id.upper() in WINDOWS_RESERVED:
4518:246:             raise ValueError(where + ".shot_id is a Windows reserved name")
4519:247:         folded = shot_id.casefold()
4520:248:         if folded in seen:
4521:249:             raise ValueError("duplicate shot_id (case-insensitive): " + shot_id)
4522:250:         seen.add(folded)
4523:251:         narration = segment.get("narration")
4524:252:         if not isinstance(narration, str) or not narration.strip():
4525:253:             raise ValueError(where + ".narration is required")
4526:254:         if "\n" in narration or "\r" in narration or "<" in narration:
4527:255:             raise ValueError(where + ".narration must be one plain-text line")
4528:256:         if not 25 <= narration_words(narration) <= 42:
4529:257:             raise ValueError(where + ".narration must be 25-42 words")
4530:258:         palette = segment.get("palette") or {}
4531:259:         if not isinstance(palette, dict):
4532:260:             raise ValueError(where + ".palette must be an object")
4533:261:         if set(palette) != {"ground", "subject", "accent"}:
4534:262:             raise ValueError(where + ".palette must contain exactly ground, subject, accent")
4535:263:         for key in ("ground", "subject", "accent"):
4536:264:             if not re.fullmatch(r"#[0-9a-fA-F]{6}", str(palette.get(key, ""))):
4537:265:                 raise ValueError(f"{where}.palette.{key} must be a #rrggbb colour")
4538:266:         build_scene.validate(derive_scene_spec(series, segment))
4539:267:     return series
4540:268: 
4541:269: 
4542:270: def derive_scene_spec(series, segment):
4543:271:     """Copy a shot's visual fields and inject the series timing; snapshot untouched."""
4544:272:     spec = {
4545:273:         key: segment[key]
4546:274:         for key in ("shot_id", "prompt", "action", "camera_move", "camera_detail",
4547:275:                     "negative_prompt", "palette", "references")
4548:276:         if key in segment
4549:277:     }
4550:278:     spec["duration_seconds"] = series["segment_seconds"]
4551:279:     spec["fps"] = series["fps"]
4552:280:     spec["resolution"] = list(series["resolution"])
4553:281:     return spec
4554:282: 
4555:283: 
4556:284: # ---------------------------------------------------------------- estimates
4557:285: 
4558:291: def estimate(series, previz_provider="janction"):
4559:292:     count = len(series["segments"])
4560:293:     previz_yen = (
4561:294:         0.0 if previz_provider == "sculta" else
4562:295:         count * SEGMENT_FRAMES * JANCTION_GPU_SECONDS_PER_FRAME
4563:296:         * JANCTION_JPY_PER_GPU_SECOND
4564:297:     )
4565:298:     kie_credits = count * KIE_TASK_CREDITS
4566:299:     tts_credits = narration_characters(series)
4567:300:     previz_usd = previz_yen * JPY_PER_USD
4568:301:     kie_usd = kie_credits * USD_PER_CREDIT
4569:302:     tts_usd = tts_credits * TTS_USD_PER_CREDIT
4570:303:     return {
4571:304:         "janction_jobs": 0 if previz_provider == "sculta" else count,
4572:305:         "janction_yen": round(previz_yen, 2),
4573:306:         "janction_usd": round(previz_usd, 2),
4574:307:         "kie_tasks": count,
4575:308:         "kie_credits": round(kie_credits, 2),
4576:309:         "kie_usd": round(kie_usd, 2),
4577:310:         "tts_requests": count,
4578:311:         "tts_characters": tts_credits,
4579:312:         "tts_usd": round(tts_usd, 2),
4580:313:         "total_usd": round(previz_usd + kie_usd + tts_usd, 2),
4581:314:     }
4582:315: 
4583:316: 
4584:317: def plan_summary(series, previz_provider="janction"):
4585:318:     summary = estimate(series, previz_provider)
4586:319:     count = len(series["segments"])
4587:320:     summary.update({
4588:321:         "series_id": series["series_id"],
4589:322:         "run_id": series["run_id"],
4590:323:         "segments": count,
4591:324:         "frames_per_clip": SEGMENT_FRAMES,
4592:325:         "card_frames": CARD_FRAMES,
4593:326:         "total_frames": total_frames(count),
4594:327:         "total_seconds": total_seconds(count),
4595:328:         "shots": [
4596:329:             {"ordinal": i, "shot_id": s["shot_id"],
4597:330:              "narration_words": narration_words(s["narration"])}
4598:331:             for i, s in enumerate(series["segments"], start=1)
4599:332:         ],
4600:333:     })
4601:334:     if previz_provider != "janction":
4602:335:         summary["previz_provider"] = previz_provider
4603:336:     return summary
4604:337: 
4605:338: 
4606:339: # ---------------------------------------------------------------- atomic state
4607:340: 
4608:341: 
4609:373: def review_binding(series_path):
4610:374:     """Content release gate: the verdict and the bytes it approved.
4611:375: 
4612:376:     Returns None when there is no REVIEW.md beside the series. Hashes come from
4613:377:     the "Current raw-byte ... SHA256" section written by a review round; when a
4614:378:     review has a verdict but no hashes, the current files are bound instead.
4615:379:     """
4616:380:     series_path = Path(series_path)
4617:381:     series_dir = series_path.parent
4618:382:     review = series_dir / "REVIEW.md"
4619:383:     if not review.exists():
4620:384:         return None
4621:385:     text = review.read_text(encoding="utf8")
4622:386:     verdict = None
4623:387:     for match in re.finditer(r"(?:Verdict|Result):\s*\*{0,2}([A-Z]+)\*{0,2}", text):
4624:388:         verdict = match.group(1)
4625:389:     recorded = {}
4626:390:     for label, key in (("script SHA256", "script_sha256"),
4627:391:                        ("series JSON SHA256", "series_sha256")):
4628:392:         # Each review round appends its own block; the newest round wins.
4629:393:         matches = list(re.finditer(
4630:394:             r"Current raw-byte[^\n]{0,40}?" + label + r":\s*`?([0-9a-f]{64})`?", text))
4631:395:         if matches:
4632:396:             recorded[key] = matches[-1].group(1)
4633:397:     script = series_dir / "script.md"
4634:398:     binding = {
4635:399:         "review": str(review.name),
4636:400:         "verdict": verdict,
4637:401:         "script_sha256": recorded.get("script_sha256")
4638:402:         or (_sha256_lf(script) if script.exists() else None),
4639:403:         "series_sha256": recorded.get("series_sha256") or _sha256_lf(series_path),
4640:404:         "recorded": sorted(recorded) == ["script_sha256", "series_sha256"],
4641:405:     }
4642:406:     return binding
4643:407: 
4644:408: 
4645:444: def plan_hash(series=None):
4646:445:     short = series is not None and len(series["segments"]) != SEGMENTS
4647:446:     candidate = Path(__file__).resolve().parents[2] / (
4648:447:         "PLAN-SHORT.md" if short else "PLAN-8MIN.md")
4649:448:     if candidate.exists():
4650:449:         return _sha256_file(candidate)
4651:450:     return None
4652:451: 
4653:452: 
4654:453: def init_run(run_dir, series, approved_budget, previz_provider="janction", review=None):
4655:454:     if previz_provider not in ("janction", "sculta"):
4656:455:         raise SystemExit("previz_provider must be janction or sculta")
4657:456:     run_dir = Path(run_dir)
4658:457:     run_dir.mkdir(parents=True, exist_ok=True)
4659:458:     existing = [p for p in run_dir.iterdir() if p.name != "lock"]
4660:459:     if existing:
4661:460:         raise SystemExit("run directory is not empty; use resume: " + str(run_dir))
4662:461:     snapshot = run_dir / "series.snapshot.json"
4663:462:     _write_json(snapshot, series)
4664:463:     music = series.get("music")
4665:464:     music_sha = None
4666:465:     if music:
4667:466:         captured = run_dir / ("music" + Path(music).suffix.lower())
4668:467:         shutil.copyfile(Path(music).expanduser(), captured)
4669:468:         music_sha = _sha256_file(captured)
4670:469:     approval = {
4671:470:         "run_uuid": str(uuid.uuid4()),
4672:471:         "approved_budget_usd": round(_finite_number(approved_budget, "approved budget"), 2),
4673:472:         "series_sha256": _sha256_file(snapshot),
4674:473:         "plan_sha256": plan_hash(series),
4675:474:         "music_sha256": music_sha,
4676:475:         "previz_provider": previz_provider,
4677:476:         "review": review,
4678:477:         "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
4679:478:     }
4680:479:     _write_json(run_dir / "approval.json", approval)
4681:480:     _write_json(run_dir / "ledger.json", {"entries": []})
4682:481:     _write_json(run_dir / "uploads.json", {"uploads": {}})
4683:482:     return approval
4684:483: 
4685:484: 
4686:485: def load_run(run_dir, segments_range=(SEGMENTS, SEGMENTS)):
4687:486:     run_dir = Path(run_dir)
4688:487:     approval = _read_json(run_dir / "approval.json")
4689:488:     if not approval:
4690:489:         raise SystemExit("not a run directory (approval.json missing): " + str(run_dir))
4691:490:     snapshot = run_dir / "series.snapshot.json"
4692:491:     if _sha256_file(snapshot) != approval["series_sha256"]:
4693:492:         raise SystemExit("series snapshot hash mismatch; refusing to resume")
4694:493:     series = _read_json(snapshot)
4695:494:     validate_series(series, check_music=False, segments_range=segments_range)
4696:495:     _finite_number(approval.get("approved_budget_usd"), "approved_budget_usd")
4697:496:     if approval.get("previz_provider", "janction") not in ("janction", "sculta"):
4698:497:         raise SystemExit("approval.json has an unknown previz_provider")
4699:498:     if approval.get("music_sha256"):
4700:499:         captured = next(run_dir.glob("music.*"), None)
4701:500:         if captured is None or _sha256_file(captured) != approval["music_sha256"]:
4702:501:             raise SystemExit("captured music file is missing or changed; refusing to resume")
4703:502:     return series, approval
4704:503: 
4705:504: 
4706:505: def op_key(approval, stage, ordinal, attempt=1):
4707:506:     return f"{approval['run_uuid']}-{stage}-{ordinal:02d}-a{attempt}"
4708:507: 
4709:508: 
4710:509: # ---------------------------------------------------------------- ledger
4711:510: 
4712:511: 
4713:512: def ledger_state(ledger):
4714:513:     spent = 0.0
4715:514:     reserved = 0.0
4716:515:     unknown = []
4717:516:     for entry in ledger["entries"]:
4718:517:         if entry["state"] in ("committed", "failed"):
4719:518:             spent += entry.get("usd", 0.0)
4720:519:         elif entry["state"] in ("intent", "unknown"):
4721:520:             reserved += entry.get("usd", 0.0)
4722:521:         if entry["state"] == "unknown":
4723:522:             unknown.append(entry["key"])
4724:523:     return {"spent_usd": round(spent, 4), "reserved_usd": round(reserved, 4),
4725:524:             "unknown": unknown}
4726:525: 
4727:526: 
4728:527: def reserve(ledger, approved_usd, key, usd, stage, ordinal, attempt=1,
4729:528:             provider_id=None, note=None):
4730:529:     if any(entry["key"] == key for entry in ledger["entries"]):
4731:530:         raise RuntimeError("operation key already recorded: " + key)
4732:531:     state = ledger_state(ledger)
4733:532:     if state["spent_usd"] + state["reserved_usd"] + usd > approved_usd + 1e-9:
4734:533:         raise BudgetError(
4735:534:             f"{key}: budget {approved_usd} would be exceeded "
4736:535:             f"(spent {state['spent_usd']}, reserved {state['reserved_usd']}, need {usd})"
4737:536:         )
4738:537:     ledger["entries"].append({
4739:538:         "key": key, "stage": stage, "ordinal": ordinal, "attempt": attempt,
4740:539:         "state": "intent", "usd": round(usd, 4),
4741:540:         "reserved_usd": round(usd, 4), "actual_usd": None,
4742:541:         "cost_status": "estimated",
4743:542:         "provider_id": provider_id, "note": note,
4744:543:         "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
4745:544:     })
4746:545: 
4747:
4748:hook: PostToolUse
4749:hook: PostToolUse
4750:hook: PostToolUse
4751:hook: PostToolUse
4752:hook: PostToolUse
4753:hook: PostToolUse
4754:hook: PostToolUse
4755:hook: PostToolUse
4756:hook: PostToolUse
4757:hook: PostToolUse
4758:hook: PostToolUse
4759: succeeded in 1167ms:
4760:612: def blocking_entries(ledger, stage):
4761:613:     """Open submissions that cannot be reconstructed safely at stage start.
4762:614: 
4763:615:     JANCTION is idempotent, so an open previz intent is resubmitted with the
4764:616:     same key. A KIE intent with a task ID is polled instead of resubmitted.
4765:617:     Everything else (TTS, or a KIE intent with no task ID) is a hard stop.
4766:618:     """
4767:619:     blocking = []
4768:620:     for entry in ledger["entries"]:
4769:621:         if entry["stage"] != stage:
4770:622:             continue
4771:623:         if entry["state"] == "unknown":
4772:624:             blocking.append(entry)
4773:625:         elif entry["state"] == "intent":
4774:626:             if stage == "previz":
4775:627:                 continue
4776:628:             if stage == "kie" and entry.get("provider_id"):
4777:629:                 continue
4778:630:             blocking.append(entry)
4779:631:     return blocking
4780:632: 
4781:633: 
4782:634: def assert_no_unknown(ledger, stage):
4783:635:     blocking = blocking_entries(ledger, stage)
4784:636:     if blocking:
4785:637:         raise SystemExit(
4786:638:             "unreconciled submissions must be resolved before continuing: "
4787:639:             + ", ".join(entry["key"] for entry in blocking)
4788:640:         )
4789:641: 
4790:642: 
4791:643: def record_provider(run_dir, stage, ordinal, value):
4792:644:     path = Path(run_dir) / "long-run.json"
4793:645:     record = _read_json(path, {}) or {}
4794:646:     record.setdefault("providers", {}).setdefault(stage, {})[f"{ordinal:02d}"] = value
4795:647:     _write_json(path, record)
4796:648: 
4797:649: 
4798:650: def _kie_actual(record, fallback_usd):
4799:651:     credits = (record or {}).get("creditsConsumed")
4800:652:     return float(credits) * USD_PER_CREDIT if credits is not None else fallback_usd
4801:653: 
4802:654: 
4803:655: # ---------------------------------------------------------------- uploads
4804:656: 
4805:657: 
4806:658: def _upload_name(run_uuid, ordinal, generation, path):
4807:659:     return f"{run_uuid}_{ordinal:02d}_g{generation}_{_sha256_file(path)[:12]}.mp4"
4808:660: 
4809:661: 
4810:662: def _url_reachable(url):
4811:663:     try:
4812:664:         build_scene._validate_reference_url(url)
4813:665:         response = pipeline._request().head(url, timeout=15, allow_redirects=False)
4814:666:         return response.status_code == 200
4815:667:     except Exception:
4816:668:         return False
4817:669: 
4818:670: 
4819:671: def ensure_reference(uploads, run_uuid, ordinal, path, key,
4820:672:                      upload=None, now=None, probe=None):
4821:673:     """Return a live KIE reference URL, refreshing an expired or dead upload.
4822:674: 
4823:675:     KIE deletes uploads after 24 h. Reuse a stored URL only inside the safety
4824:676:     window and only when it still answers; otherwise upload the validated local
4825:677:     artifact under a new generation name so stale CDN state cannot serve the
4826:678:     expired object.
4827:679:     """
4828:680:     upload = upload or pipeline.upload_to_kie
4829:681:     probe = probe or _url_reachable
4830:682:     now = time.time() if now is None else now
4831:683:     slot = uploads["uploads"].setdefault(str(ordinal), {"generation": 0})
4832:684:     expires_at = slot.get("expires_at", 0)
4833:685:     usable = (
4834:686:         slot.get("url")
4835:687:         and slot.get("sha256") == _sha256_file(path)
4836:688:         and expires_at - UPLOAD_SAFETY_SECONDS > now
4837:689:         and probe(slot["url"])
4838:690:     )
4839:691:     if usable:
4840:692:         return slot["url"]
4841:693:     slot["generation"] = int(slot.get("generation", 0)) + 1
4842:694:     name = _upload_name(run_uuid, ordinal, slot["generation"], path)
4843:695:     url = upload(path, key, name)
4844:696:     build_scene._validate_reference_url(url)
4845:697:     slot.update({
4846:698:         "url": url,
4847:699:         "remote_name": name,
4848:700:         "sha256": _sha256_file(path),
4849:701:         "uploaded_at": now,
4850:702:         "expires_at": now + UPLOAD_TTL_SECONDS,
4851:703:     })
4852:704:     return url
4853:705: 
4854:706: 
4855:707: # ---------------------------------------------------------------- media
4856:708: 
4857:1328: def stage_previz_sculta(run_dir, series, approval):
4858:1329:     """Local previz: sculta still + ffmpeg motion proxy. No provider spend."""
4859:1330:     run_dir = Path(run_dir)
4860:1331:     for ordinal, segment in enumerate(series["segments"], start=1):
4861:1332:         final = _previz_path(run_dir, ordinal)
4862:1333:         still = _previz_still_path(run_dir, ordinal)
4863:1334:         record = _read_json(run_dir / "long-run.json", {}) or {}
4864:1335:         entry = ((record.get("providers") or {}).get("previz") or {}).get(f"{ordinal:02d}")
4865:1336:         same_revision = bool(entry and entry.get("provider") == "sculta"
4866:1337:                              and entry.get("revision") == sculta_previz.REVISION)
4867:1338:         if same_revision:
4868:1339:             if previz_ok(final) and entry.get("sha256") == _sha256_file(final):
4869:1340:                 continue
4870:1341:             raise SystemExit(f"previz {ordinal:02d} accepted artifact is missing or invalid")
4871:1342:         if previz_ok(final) and (not entry or entry.get("provider") != "sculta"):
4872:1343:             raise SystemExit(
4873:1344:                 f"previz {ordinal:02d} exists without an accepted sculta record"
4874:1345:             )
4875:1346:         # No sculta record, or a stale local revision: (re)render below.
4876:1347:         script = sculta_previz.build_script(series, segment)
4877:1348:         sculta_previz.render_still(script, _sculta_scene_path(run_dir, ordinal),
4878:1349:                                    still, segment["camera_move"])
4879:1350:         sculta_previz.make_motion_video(still, final, segment["camera_move"],
4880:1351:                                         SEGMENT_FRAMES, FPS, WIDTH, HEIGHT)
4881:1352:         if not previz_ok(final):
4882:1353:             raise RuntimeError(f"previz {ordinal:02d} failed frame validation")
4883:1354:         record_provider(run_dir, "previz", ordinal, {
4884:1355:             "provider": "sculta",
4885:1356:             "tool": sculta_previz.SCULTA_PACKAGE,
4886:1357:             "revision": sculta_previz.REVISION,
4887:1358:             "shot_id": segment["shot_id"],
4888:1359:             "sha256": _sha256_file(final),
4889:1360:             "still_sha256": _sha256_file(still),
4890:1361:         })
4891:1684: def stage_clips(run_dir, series, approval, ledger_path, kie_key):
4892:1685:     run_dir = Path(run_dir)
4893:1686:     (run_dir / "clips").mkdir(parents=True, exist_ok=True)
4894:1687:     ledger = _read_json(ledger_path)
4895:1688:     assert_no_unknown(ledger, "kie")
4896:1689:     uploads_path = run_dir / "uploads.json"
4897:1690:     uploads = _read_json(uploads_path)
4898:1691:     usd = KIE_TASK_CREDITS * USD_PER_CREDIT
4899:1692: 
4900:1693:     def submit(ordinal, segment, key, attempt):
4901:1694:         payload = _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key)
4902:1695:         if find_entry(ledger, key) is None:
4903:1696:             reserve(ledger, approval["approved_budget_usd"], key, usd, "kie", ordinal, attempt)
4904:1697:         _write_json(ledger_path, ledger)
4905:1698:         try:
4906:1699:             task_id = pipeline.create_task(payload, kie_key)
4907:1700:         except Exception:
4908:1701:             mark_unknown(ledger, key)
4909:1702:             _write_json(ledger_path, ledger)
4910:1703:             raise
4911:1704:         set_provider(ledger, key, task_id)
4912:1705:         _write_json(ledger_path, ledger)
4913:1706:         return task_id
4914:1707: 
4915:1708:     def finish(ordinal, task_id, key):
4916:1709:         _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key,
4917:1710:                          ledger, ledger_path, key, usd)
4918:2106: def pending_work(series, run_dir, provider=None):
4919:2107:     """Work that still needs a NEW paid submission, not polling or finalizing."""
4920:2108:     run_dir = Path(run_dir)
4921:2109:     ledger = _read_json(run_dir / "ledger.json", {"entries": []})
4922:2110:     approval = _read_json(run_dir / "approval.json", {})
4923:2111:     run_uuid = approval.get("run_uuid", "")
4924:2112:     provider = provider or approval.get("previz_provider", "janction")
4925:2113:     local_previz = provider == "sculta"
4926:2114:     previz = 0
4927:2115:     kie = 0
4928:2116:     voice_chars = 0
4929:2117:     for i in range(1, len(series["segments"]) + 1):
4930:2118:         if not local_previz and not previz_ok(_previz_path(run_dir, i)):
4931:2119:             entries = [find_entry(ledger, f"{run_uuid}-previz-{i:02d}-a{attempt}")
4932:2120:                        for attempt in (1, 2)]
4933:2121:             covered = any(
4934:2122:                 e and (
4935:2123:                     e["state"] == "committed"
4936:2124:                     or (e["state"] == "intent" and e.get("provider_id"))
4937:2125:                 )
4938:2126:                 for e in entries
4939:2127:             )
4940:2128:             exhausted = any(e and e["state"] == "failed" for e in entries[1:])
4941:2129:             if not covered and not exhausted:
4942:2130:                 previz += 1
4943:2131:         if not voice_binding_ok(run_dir, series, i):
4944:2132:             voice_chars += (
4945:2133:                 len(series["segments"][i - 1]["narration"])
4946:2134:                 * tts_attempts_needed(run_dir, series, ledger, run_uuid, i)
4947:2135:             )
4948:2136:         if not clip_ok(_clip_path(run_dir, i)):
4949:2137:             entries = [find_entry(ledger, f"{run_uuid}-kie-{i:02d}-a{attempt}")
4950:2138:                        for attempt in (1, 2)]
4951:2139:             covered = any(
4952:2140:                 e and (
4953:2141:                     e["state"] == "committed"
4954:2142:                     or (e["state"] == "intent" and e.get("provider_id"))
4955:2143:                 )
4956:2144:                 for e in entries
4957:2145:             )
4958:2146:             if not covered:
4959:2147:                 kie += 1
4960:2148:     previz_yen = (0.0 if local_previz else
4961:2149:                   previz * SEGMENT_FRAMES * JANCTION_GPU_SECONDS_PER_FRAME
4962:2150:                   * JANCTION_JPY_PER_GPU_SECOND)
4963:2151:     other_usd = (previz_yen * JPY_PER_USD
4964:2152:                  + kie * KIE_TASK_CREDITS * USD_PER_CREDIT)
4965:2153:     tts_usd = voice_chars * TTS_USD_PER_CREDIT
4966:2154:     retry_reserve = other_usd * RETRY_RESERVE_FRACTION
4967:2155:     return {
4968:2156:         "previz_jobs": previz,
4969:2157:         "voice_characters": voice_chars,
4970:2158:         "kie_tasks": kie,
4971:2159:         "previz_yen": previz_yen,
4972:2160:         "usd": round(other_usd + tts_usd + retry_reserve, 2),
4973:2161:         "retry_reserve_usd": round(retry_reserve, 2),
4974:2162:     }
4975:2163: 
4976:2164: 
4977:2165: def command_plan(args, segments_range=(SEGMENTS, SEGMENTS)):
4978:2166:     series = validate_series(load_series(args.series), dry_run=args.dry_run,
4979:2167:                              segments_range=segments_range)
4980:2168:     if args.out:
4981:2169:         validate_run_path(args.out, series)
4982:2170:     summary = plan_summary(series, getattr(args, "previz_provider", "janction"))
4983:2171:     if args.forma_preview:
4984:2172:         if not args.out:
4985:2173:             raise SystemExit("--forma-preview requires --out")
4986:2174:         preview = Path(args.out) / "forma-preview"
4987:2175:         preview.mkdir(parents=True, exist_ok=True)
4988:2176:         spec_path = preview / "scene_spec.json"
4989:2177:         # shortcut: shot 1 only; forma_preview.py --spec covers the other shots
4990:2178:         _write_json(spec_path, derive_scene_spec(series, series["segments"][0]))
4991:2179:         try:
4992:2180:             summary["forma_preview"] = forma_preview.render_preview(spec_path, preview)
4993:2181:         except RuntimeError as error:
4994:2182:             raise SystemExit("forma preview failed: " + str(error))
4995:2183:     estimated = summary["total_usd"]
4996:2184:     if args.dry_run:
4997:2185:         summary["dry_run"] = True
4998:2186:         summary["within_budget"] = estimated <= series["budget_usd"]
4999:2187:     print(json.dumps(summary, indent=2))
5000:2188:     return 0 if estimated <= series["budget_usd"] else 3
5001:2189: 
5002:2190: 
5003:2191: def preflight_report(series, approval=None, run_dir=None, provider=None):
5004:2192:     """Every feasibility gate in one place.
5005:2193: 
5006:2194:     The CLI raises on this report (_preflight); the dashboard only displays it,
5007:2195:     so the two can never disagree about whether a run may start.
5008:2196:     """
5009:2197:     approval = approval or {}
5010:2198:     provider = provider or approval.get("previz_provider", "janction")
5011:2199:     run_dir = Path(run_dir) if run_dir else Path(__file__).resolve().parent
5012:2200:     checks = []
5013:2201: 
5014:2202:     def add(cid, ok, required, actual, message, fix=""):
5015:2203:         checks.append({"id": cid, "ok": bool(ok), "required": required,
5016:2204:                        "actual": actual, "message": message, "fix": fix})
5017:2205: 
5018:2206:     binaries = ["ffmpeg", "ffprobe",
5019:2207:                 "janction-render" if provider == "janction" else "npx"]
5020:2208:     for binary in binaries:
5021:2209:         found = shutil.which(binary)
5022:2210:         add("binary:" + binary, bool(found), "on PATH",
5023:2211:             "found" if found else "missing",
5024:2212:             binary + " is not installed", "install " + binary)
5025:2213:     names = ["KIE_API_KEY", "ELEVENLABS_API_KEY"]
5026:2214:     if provider == "janction":
5027:2215:         names.append("JANCTION_RENDER_API_KEY")
5028:2216:     for name in names:
5029:2217:         present = bool(os.environ.get(name))
5030:2218:         add("env:" + name, present, "set", "set" if present else "missing",
5031:2219:             name + " is not set", "export " + name)
5032:2220:     run_dir.mkdir(parents=True, exist_ok=True)
5033:2221:     free = shutil.disk_usage(run_dir).free
5034:2222:     add("disk", free >= MIN_FREE_BYTES, f">= {MIN_FREE_BYTES} bytes", free,
5035:2223:         f"not enough free disk: {free} bytes", "free disk space")
5036:2224:     if series and series.get("music"):
5037:2225:         source = Path(series["music"]).expanduser()
5038:2226:         captured = next(run_dir.glob("music.*"), None)
5039:2227:         target = captured or source
5040:2228:         if target.exists():
5041:2229:             problem = music_problem(target)
5042:2230:         else:
5043:2231:             problem = f"music file not found: {target}"
5044:2232:         add("music", problem is None, "one audio stream with duration",
5045:2233:             problem or "ok", problem or "", "fix or remove the music path")
5046:2234:     pending = pending_work(series, run_dir, provider) if series else None
5047:2235:     if pending and approval.get("approved_budget_usd") is not None:
5048:2236:         state = ledger_state(_read_json(run_dir / "ledger.json", {"entries": []}))
5049:2237:         available = (approval["approved_budget_usd"]
5050:2238:                      - state["spent_usd"] - state["reserved_usd"])
5051:2239:         add("budget", pending["usd"] <= available + 1e-9,
5052:2240:             f"<= ${available:.2f}", f"${pending['usd']}",
5053:2241:             f"remaining work ${pending['usd']} exceeds available authorization "
5054:2242:             f"${available:.2f} (approved ${approval['approved_budget_usd']})",
5055:2243:             "raise the approved budget or trim the series")
5056:2244:     if pending and pending["kie_tasks"] and os.environ.get("KIE_API_KEY"):
5057:2245:         need = pending["kie_tasks"] * KIE_TASK_CREDITS * (1 + RETRY_RESERVE_FRACTION)
5058:2246:         try:
5059:2247:             credits = kie_credits(os.environ["KIE_API_KEY"])
5060:2248:             add("kie", credits >= need, f">= {need:.0f} credits", credits,
5061:2249:                 f"KIE balance too low: {credits} credits", "top up KIE")
5062:2250:         except Exception as error:  # noqa: BLE001 - shown to the operator
5063:2251:             add("kie", False, f">= {need:.0f} credits", "unreadable",
5064:2252:                 "KIE balance unavailable: " + _redact_credentials(str(error)),
5065:2253:                 "check KIE_API_KEY")
5066:2254:     if pending and pending["voice_characters"] and os.environ.get("ELEVENLABS_API_KEY"):
5067:2255:         need = pending["voice_characters"]
5068:2256:         try:
5069:2257:             remaining, tier = elevenlabs_account(os.environ["ELEVENLABS_API_KEY"])
5070:2258:             add("elevenlabs:quota", remaining >= need, f">= {need} characters",
5071:2259:                 remaining, f"ElevenLabs quota too low: {remaining} characters left",
5072:2260:                 "top up ElevenLabs")
5073:2261:             add("elevenlabs:tier", tier != "free",
5074:2262:                 "a paid plan", tier or "unknown",
5075:2263:                 "ElevenLabs API requires a paid plan (tier: free); "
5076:2264:                 "upgrade before generating narration", "upgrade ElevenLabs")
5077:2265:         except Exception as error:  # noqa: BLE001
5078:2266:             add("elevenlabs:quota", False, f">= {need} characters", "unreadable",
5079:2267:                 "ElevenLabs account unavailable: " + _redact_credentials(str(error)),
5080:2268:                 "check ELEVENLABS_API_KEY")
5081:2269:     if pending and pending["previz_jobs"] and provider == "janction":
5082:2270:         need = pending["previz_yen"] * (1 + RETRY_RESERVE_FRACTION)
5083:2271:         try:
5084:2272:             balance = janction_balance_yen()
5085:2273:             if balance is None:
5086:2274:                 add("janction", False, f">= {need:.0f} JPY", "unreadable",
5087:2275:                     "JANCTION balance could not be read; refusing to spend",
5088:2276:                     "check janction-render login")
5089:2277:             else:
5090:2278:                 add("janction", balance >= need, f">= {need:.0f} JPY", balance,
5091:2279:                     f"JANCTION balance too low: {balance} JPY", "top up JANCTION")
5092:2280:         except Exception as error:  # noqa: BLE001
5093:2281:             add("janction", False, f">= {need:.0f} JPY", "unreadable",
5094:2282:                 "JANCTION balance unavailable: " + _redact_credentials(str(error)),
5095:2283:                 "check janction-render login")
5096:2284:     failed = [check["id"] for check in checks if not check["ok"]]
5097:2285:     return {"ok": not failed, "checks": checks, "failed": failed,
5098:2286:             "provider": provider,
5099:2287:             "checked_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
5100:2288: 
5101:
5102:hook: PostToolUse
5103:hook: PostToolUse
5104:hook: PostToolUse
5105:hook: PostToolUse
5106:hook: PostToolUse
5107:hook: PostToolUse
5108:hook: PostToolUse
5109:hook: PostToolUse
5110:hook: PostToolUse
5111:hook: PostToolUse
5112:hook: PostToolUse
5113: succeeded in 1210ms:
5114:33: def compose_prompt(spec):
5115:34:     parts = [spec["prompt"].strip()]
5116:35: 
5117:36:     def clause(label, value):
5118:37:         value = (value or "").strip()
5119:38:         if not value:
5120:39:             return ""
5121:40:         if value[-1] not in ".!?":
5122:41:             value += "."
5123:42:         return f"{label}: {value}"
5124:43: 
5125:44:     for label, field in (
5126:45:         ("Action", "action"),
5127:46:         ("Camera", "camera_detail"),
5128:47:         ("Dialogue", "dialogue"),
5129:48:         ("Sound", "sound"),
5130:49:     ):
5131:50:         text = clause(label, spec.get(field))
5132:51:         if text:
5133:52:             parts.append(text)
5134:53:     negative = clause("Avoid", spec.get("negative_prompt"))
5135:54:     if negative:
5136:55:         parts.append(negative)
5137:56:     return " ".join(parts)
5138:57: 
5139:58: 
5140:59: def kie_payload(spec, video_url):
5141:60:     validate(spec)
5142:61:     kie = spec.get("kie") or {}
5143:62:     duration = spec["duration_seconds"]
5144:63:     if not 4 <= duration <= 30:
5145:64:         raise ValueError("KIE duration must be between 4 and 30 seconds")
5146:65:     references = spec.get("references") or []
5147:66:     images = [
5148:67:         ref["url"]
5149:68:         for ref in references
5150:69:         if ref.get("kind", "image") == "image" and ref.get("url")
5151:70:     ]
5152:71:     audios = [
5153:72:         ref["url"]
5154:73:         for ref in references
5155:74:         if ref.get("kind") == "audio" and ref.get("url")
5156:75:     ]
5157:76:     payload = {
5158:77:         "model": kie.get("model", "bytedance/seedance-2-5"),
5159:78:         "input": {
5160:79:             "prompt": compose_prompt(spec) + STYLE_SUFFIX,
5161:80:             "reference_video_urls": [video_url],
5162:81:             "duration": duration,
5163:82:             "resolution": kie.get("resolution", "720p"),
5164:83:             "aspect_ratio": kie.get("aspect_ratio", "9:16"),
5165:84:             "generate_audio": bool(kie.get("generate_audio", True)),
5166:85:         },
5167:86:     }
5168:87:     if images:
5169:88:         payload["input"]["reference_image_urls"] = images
5170:89:     if audios:
5171:90:         payload["input"]["reference_audio_urls"] = audios
5172:91:     return payload
5173:150: def upload_to_kie(path, key, remote_name=None):
5174:151:     requests = _request()
5175:152:     name = remote_name or Path(path).name
5176:153:     with open(path, "rb") as handle:
5177:154:         response = requests.post(
5178:155:             KIE_FILES,
5179:156:             headers={"Authorization": "Bearer " + key},
5180:157:             data={"uploadPath": "videos/user-uploads", "fileName": name},
5181:158:             files={"file": (name, handle, "video/mp4")},
5182:159:             timeout=600,
5183:160:         )
5184:161:     response.raise_for_status()
5185:162:     body = response.json()
5186:163:     if not body.get("success") or body.get("code") != 200:
5187:164:         raise RuntimeError("KIE upload failed: " + json.dumps(body)[:500])
5188:165:     return body["data"]["downloadUrl"]
5189:166: 
5190:167: 
5191:168: def create_task(payload, key):
5192:169:     requests = _request()
5193:170:     response = requests.post(
5194:171:         KIE_API + "/jobs/createTask",
5195:172:         headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
5196:173:         json=payload,
5197:174:         timeout=120,
5198:175:     )
5199:176:     response.raise_for_status()
5200:177:     body = response.json()
5201:178:     if body.get("code") != 200:
5202:179:         raise RuntimeError("KIE createTask failed: " + json.dumps(body)[:500])
5203:180:     return body["data"]["taskId"]
5204:181: 
5205:182: 
5206:183: def poll_task(task_id, key, timeout=900, interval=5):
5207:184:     requests = _request()
5208:185:     deadline = time.time() + timeout
5209:186:     while time.time() < deadline:
5210:187:         response = requests.get(
5211:188:             KIE_API + "/jobs/recordInfo",
5212:189:             headers={"Authorization": "Bearer " + key},
5213:190:             params={"taskId": task_id},
5214:191:             timeout=60,
5215:192:         )
5216:193:         response.raise_for_status()
5217:194:         body = response.json()
5218:195:         if body.get("code") != 200:
5219:196:             raise RuntimeError("KIE recordInfo failed: " + json.dumps(body)[:500])
5220:197:         data = body["data"]
5221:198:         state = data.get("state")
5222:199:         if state == "success":
5223:200:             result = data.get("response") or {}
5224:201:             if not result.get("resultUrls") and data.get("resultJson"):
5225:202:                 result = json.loads(data["resultJson"])
5226:203:             urls = result.get("resultUrls") or []
5227:204:             if not urls:
5228:205:                 raise RuntimeError("KIE task succeeded without resultUrls")
5229:206:             return urls[0], data
5230:207:         if state == "fail":
5231:208:             raise RuntimeError("KIE task failed: " + str(data.get("failMsg") or data.get("failCode")))
5232:209:         time.sleep(interval)
5233:210:     raise TimeoutError("KIE task " + task_id + " did not finish in " + str(timeout) + "s")
5234:211: 
5235:212: 
5236:213: def download(url, destination):
5237:214:     requests = _request()
5238:215:     with requests.get(url, stream=True, timeout=600) as response:
5239:216:         response.raise_for_status()
5240:217:         with open(destination, "wb") as handle:
5241:218:             for chunk in response.iter_content(chunk_size=1 << 20):
5242:219:                 handle.write(chunk)
5243:220:     return destination
5244:221: 
5245:222: 
5246:251:     if args.previz:
5247:252:         previz = Path(args.previz)
5248:253:         if not previz.exists():
5249:254:             raise SystemExit("previz not found: " + str(previz))
5250:255:     else:
5251:256:         command = render_command(scene_path, spec, prep_dir, args.max_yen, test=args.test)
5252:257:         print("blender:", " ".join(command))
5253:258:         if args.dry_run:
5254:259:             if args.test:
5255:260:                 print("test gate: dry run; no KIE call")
5256:261:                 return 0
5257:262:             previz = prep_dir / "output.mp4"
5258:263:         else:
5259:264:             if not shutil.which("janction-render"):
5260:265:                 raise SystemExit("janction-render not installed: pip install -r requirements.txt")
5261:266:             if not os.environ.get("JANCTION_RENDER_API_KEY"):
5262:267:                 raise SystemExit("JANCTION_RENDER_API_KEY is not set")
5263:268:             if args.test:
5264:269:                 result = subprocess.run(command, input=b"", capture_output=True, text=True)
5265:270:                 output = (result.stdout or "") + (result.stderr or "")
5266:271:                 print(output, end="")
5267:272:                 if result.returncode not in (0, 2):
5268:273:                     raise SystemExit(f"JANCTION test failed with exit code {result.returncode}")
5269:274:                 match = re.search(r"test job (j_[A-Za-z0-9]+)", output)
5270:275:                 if match:
5271:276:                     subprocess.run(
5272:277:                         [janction_bin(), "download", match.group(1), "--out", str(prep_dir)],
5273:278:                         check=False,
5274:279:                     )
5275:280:                 print("test gate complete; inspect previz before the full render and KIE call")
5276:281:                 return 0
5277:282:             subprocess.run(command, check=True)
5278:283:             previz = find_previz(prep_dir)
5279:284:     print("previz:", previz)
5280:285: 
5281:286:     if args.skip_kie:
5282:287:         return 0
5283:288: 
5284:289:     kie_key = os.environ.get("KIE_API_KEY")
5285:290:     if args.dry_run:
5286:291:         payload = kie_payload(spec, "https://example.invalid/previz.mp4")
5287:292:         print("kie upload:", KIE_FILES)
5288:293:         print("kie task:", json.dumps(payload, indent=2))
5289:294:         return 0
5290:295:     if not kie_key:
5291:296:         raise SystemExit("KIE_API_KEY is not set")
5292:297: 
5293:298:     video_url = upload_to_kie(previz, kie_key)
5294:299:     print("kie reference:", video_url)
5295:300:     payload = kie_payload(spec, video_url)
5296:301:     task_id = create_task(payload, kie_key)
5297:302:     print("kie task:", task_id)
5298:303:     result_url, record = poll_task(task_id, kie_key, timeout=args.timeout)
5299:304:     final = download(result_url, out_dir / "final.mp4")
5300:305:     print("final:", final)
5301:306: 
5302:307:     run = {
5303:308:         "spec": args.spec,
5304:309:         "shot": manifest,
5305:310:         "previz": str(previz),
5306:311:         "reference_video_url": video_url,
5307:312:         "task_id": task_id,
5308:313:         "credits_consumed": record.get("creditsConsumed"),
5309:314:         "cost_time_seconds": record.get("costTime"),
5310:315:         "final": str(final),
5311:316:         "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
5312:317:     }
5313:318:     (out_dir / "run.json").write_text(json.dumps(run, indent=2), encoding="utf8")
5314:319:     return 0
5315:320: 
5316:321: 
5317:322: if __name__ == "__main__":
5318:
5319:hook: PostToolUse
5320:hook: PostToolUse
5321:hook: PostToolUse
5322:hook: PostToolUse
5323:hook: PostToolUse
5324:hook: PostToolUse
5325:hook: PostToolUse
5326:hook: PostToolUse
5327:hook: PostToolUse
5328:hook: PostToolUse
5329:hook: PostToolUse
5330: succeeded in 2150ms:
5331:168:         .and_then(|value| value.to_str().ok())
5332:169:         .map(str::to_string);
5333:170:     if !host
5334:171:         .as_deref()
5335:172:         .map(|value| trusted_host(value, state.port))
5336:173:         .unwrap_or(false)
5337:174:     {
5338:175:         return (StatusCode::FORBIDDEN, "untrusted Host header").into_response();
5339:176:     }
5340:177:     // A cross-site page can trigger GET side effects (preflight calls providers),
5341:178:     // so refuse any browser-flagged cross-site request, whatever the method.
5342:179:     if let Some(site) = request
5343:180:         .headers()
5344:181:         .get("sec-fetch-site")
5345:182:         .and_then(|value| value.to_str().ok())
5346:183:     {
5347:184:         if site != "same-origin" && site != "none" {
5348:185:             return (StatusCode::FORBIDDEN, "cross-site request refused").into_response();
5349:895:     };
5350:896:     let start = if offset <= sanitized.len() && sanitized.is_char_boundary(offset) {
5351:897:         offset
5352:898:     } else {
5353:899:         0
5354:900:     };
5355:901:     Ok(Json(json!({
5356:902:         "status": status,
5357:903:         "exit_code": exit_code,
5358:904:         "log": &sanitized[start..],
5359:905:         "next": sanitized.len(),
5360:906:     })))
5361:907: }
5362:908: 
5363:909: async fn api_job_cancel(
5364:910:     State(state): State<Arc<AppState>>,
5365:911:     headers: HeaderMap,
5366:912:     Json(body): Json<Value>,
5367:913: ) -> ApiResult {
5368:914:     require_cockpit(&headers)?;
5369:915:     let id = body
5370:916:         .get("id")
5371:917:         .and_then(|value| value.as_str())
5372:918:         .ok_or_else(|| bad("id is required"))?;
5373:919:     if !safe_slug(id) {
5374:920:         return Err(bad("invalid job id"));
5375:921:     }
5376:922:     let pid = {
5377:923:         let mut jobs = state.jobs.lock().unwrap();
5378:924:         let job = jobs
5379:925:             .get_mut(id)
5380:926:             .ok_or_else(|| (StatusCode::NOT_FOUND, "no such job".to_string()))?;
5381:927:         if job.status != "running" {
5382:928:             return Err(bad(format!("job is already {}", job.status)));
5383:929:         }
5384:930:         job.status = "cancelled".to_string();
5385:931:         job.log.push_str("[cancelled by operator]\n");
5386:932:         job.pid
5387:933:     };
5388:934:     if let Some(pid) = pid {
5389:935:         kill_process_tree(pid);
5390:936:     }
5391:937:     Ok(Json(json!({"ok": true, "id": id, "status": "cancelled"})))
5392:938: }
5393:1040:         .and_then(|value| value.as_str())
5394:1041:         .ok_or_else(|| bad("id is required"))?;
5395:1042:     if !safe_slug(id) {
5396:1043:         return Err(bad("invalid series id"));
5397:1044:     }
5398:1045:     let mode = body
5399:1046:         .get("mode")
5400:1047:         .and_then(|value| value.as_str())
5401:1048:         .ok_or_else(|| bad("mode is required"))?;
5402:1049:     let series_path = format!("series/{id}/series.json");
5403:1050:     let series = read_json(&pipeline_dir(&state.root).join(&series_path))
5404:1051:         .ok_or_else(|| (StatusCode::NOT_FOUND, "series.json missing".to_string()))?;
5405:1052:     let series_run = series
5406:1053:         .get("run_id")
5407:1054:         .and_then(|value| value.as_str())
5408:1055:         .unwrap_or("run");
5409:1056:     let requested_run = body.get("run").and_then(|value| value.as_str());
5410:1057:     if let Some(run) = requested_run {
5411:1058:         if !safe_slug(run) {
5412:1059:             return Err(bad("invalid run id"));
5413:1060:         }
5414:1061:     }
5415:1062:     let run_id = if mode == "render" {
5416:1063:         series_run
5417:1064:     } else {
5418:1065:         requested_run.unwrap_or(series_run)
5419:1066:     };
5420:1067:     let out = format!("runs/{id}/{run_id}");
5421:1068:     safe_run_path(&pipeline_dir(&state.root), &out, id).map_err(bad)?;
5422:1069:     let provider = match body.get("provider").and_then(|value| value.as_str()) {
5423:1070:         None | Some("janction") => "janction",
5424:1071:         Some("sculta") => "sculta",
5425:1072:         Some(_) => return Err(bad("provider must be janction or sculta")),
5426:1073:     };
5427:1074:     let mut args = vec!["short_pipeline.py".to_string()];
5428:1075:     let mut effective_budget: Option<f64> = None;
5429:1076:     match mode {
5430:1077:         "render" => {
5431:1078:             let typed = body
5432:1079:                 .get("budget")
5433:1080:                 .and_then(|value| value.as_f64())
5434:1081:                 .unwrap_or(0.0);
5435:1082:             if !typed.is_finite() || typed <= 0.0 {
5436:1083:                 return Err(bad("budget must be a positive number"));
5437:1084:             }
5438:1085:             // The CLI approves min(series budget, typed); show the same number.
5439:1086:             let series_budget = series
5440:1087:                 .get("budget_usd")
5441:1088:                 .and_then(|value| value.as_f64())
5442:1089:                 .unwrap_or(typed);
5443:1090:             let effective = typed.min(series_budget);
5444:1091:             effective_budget = Some(effective);
5445:1092:             args.extend([
5446:1093:                 "render".to_string(),
5447:1094:                 "--series".to_string(),
5448:1095:                 series_path,
5449:1096:                 "--out".to_string(),
5450:1097:                 out.clone(),
5451:1098:                 "--approve-budget".to_string(),
5452:1099:                 format!("{effective}"),
5453:1100:                 "--previz-provider".to_string(),
5454:1101:                 provider.to_string(),
5455:1102:             ]);
5456:1103:         }
5457:1104:         "resume" => args.extend(["resume".to_string(), "--run".to_string(), out.clone()]),
5458:1105:         "check" => args.extend(["check".to_string(), "--run".to_string(), out.clone()]),
5459:1106:         _ => return Err(bad("mode must be render, resume, or check")),
5460:1107:     }
5461:1108:     let job = start_job(&state, mode, args.clone());
5462:1109:     Ok(Json(json!({
5463:1110:         "job": job, "mode": mode, "out": out, "command": args,
5464:1111:         "effective_budget": effective_budget,
5465:1112:     })))
5466:1113: }
5467:1114: 
5468:1115: fn now_nanos() -> u128 {
5469:1116:     SystemTime::now()
5470:1117:         .duration_since(UNIX_EPOCH)
5471:1118:         .map(|value| value.as_nanos())
5472:1119:         .unwrap_or(0)
5473:1120: }
5474:1121: 
5475:1122: /// Render jobs may legitimately run for hours; past this they are killed.
5476:1123: fn job_timeout() -> Duration {
5477:1124:     std::env::var("COCKPIT_JOB_TIMEOUT_SECS")
5478:1125:         .ok()
5479:1126:         .and_then(|value| value.parse::<u64>().ok())
5480:1127:         .map(Duration::from_secs)
5481:1128:         .unwrap_or(Duration::from_secs(4 * 60 * 60))
5482:1129: }
5483:1130: 
5484:1131: fn job_log_path(root: &Path, id: &str) -> PathBuf {
5485:1132:     root.join("dashboard")
5486:1133:         .join(".jobs")
5487:1134:         .join(format!("{id}.log"))
5488:1135: }
5489:1136: 
5490:1137: fn start_job(state: &Arc<AppState>, label: &str, args: Vec<String>) -> String {
5491:1138:     let id = format!("{:x}-{:x}", now_nanos(), std::process::id());
5492:1139:     let log_path = job_log_path(&state.root, &id);
5493:1140:     let _ = fs::create_dir_all(log_path.parent().unwrap());
5494:1141:     let _ = fs::write(&log_path, format!("[{label}] {}\n", args.join(" ")));
5495:1142:     state.jobs.lock().unwrap().insert(
5496:1143:         id.clone(),
5497:1144:         Job {
5498:1145:             status: "running".to_string(),
5499:1146:             exit_code: None,
5500:1147:             log: format!("[{label}] {}\n", args.join(" ")),
5501:1148:             pid: None,
5502:1149:         },
5503:1150:     );
5504:1151:     let jobs = state.jobs.clone();
5505:1152:     let root = state.root.clone();
5506:1153:     let secrets = state.secrets.clone();
5507:1154:     let job_id = id.clone();
5508:1155:     std::thread::spawn(move || {
5509:
5510:hook: PostToolUse
5511:hook: PostToolUse
5512:hook: PostToolUse
5513:hook: PostToolUse
5514:hook: PostToolUse
5515:hook: PostToolUse
5516:hook: PostToolUse
5517:hook: PostToolUse
5518:hook: PostToolUse
5519:hook: PostToolUse
5520:hook: PostToolUse
5521: succeeded in 2450ms:
5522:1873: def stage_assemble(run_dir, series, approval):
5523:1874:     run_dir = Path(run_dir)
5524:1875:     count = len(series["segments"])
5525:1876:     errors = binding_errors(run_dir, series)
5526:1877:     if errors:
5527:1878:         raise SystemExit("cannot assemble: " + "; ".join(errors))
5528:1879:     cards = run_dir / "cards"
5529:1880:     cards.mkdir(parents=True, exist_ok=True)
5530:1881:     first = series["segments"][0]["palette"]
5531:1882:     title = make_card(cards / "title.mp4", first["ground"],
5532:1883:                       text=series["title"], accent=first.get("accent"))
5533:1884:     outro = make_card(cards / "outro.mp4", series["segments"][-1]["palette"]["ground"])
5534:1885: 
5535:1886:     clips = [_clip_path(run_dir, i) for i in range(1, count + 1)]
5536:1887:     missing = [str(p) for p in clips if not p.exists()]
5537:1888:     if missing:
5538:1889:         raise SystemExit("missing clips: " + ", ".join(missing))
5539:1890:     manifest = {"segments": [
5540:1891:         {"ordinal": i, "shot_id": series["segments"][i - 1]["shot_id"],
5541:1892:          "clip": str(clip), "clip_sha256": _sha256_file(clip),
5542:1893:          "voice": str(_voice_path(run_dir, i)),
5543:1894:          "voice_sha256": _sha256_file(_voice_path(run_dir, i))}
5544:1895:         for i, clip in enumerate(clips, start=1)
5545:1896:     ]}
5546:1897:     _write_json(run_dir / "assembly.json", manifest)
5547:1898:     silent = concat_files([title] + clips + [outro], run_dir / "video.mp4",
5548:1899:                           reencode_video=True, frames=total_frames(count))
5549:1900: 
5550:1901:     voice_dir = run_dir / "voice"
5551:1902:     bad_voice = [i for i in range(1, count + 1)
5552:1903:                  if not voice_binding_ok(run_dir, series, i)]
5553:1904:     if bad_voice:
5554:1905:         raise SystemExit("voice artifacts missing or unbound: " + ", ".join(map(str, bad_voice)))
5555:1906:     lead = make_silence(voice_dir / "lead.wav", LEAD_SECONDS)
5556:1907:     tail = make_silence(voice_dir / "tail.wav", TAIL_SECONDS)
5557:1908:     padded = [
5558:1909:         normalize_voice(_voice_path(run_dir, i), voice_dir / f"pad_{i:02d}.wav")
5559:1910:         for i in range(1, count + 1)
5560:1911:     ]
5561:1912:     audio = concat_files([lead] + padded + [tail], run_dir / "voice.wav")
5562:1913: 
5563:1914:     music = captured_music(run_dir, series, approval)
5564:1915:     final = mux(silent, audio, run_dir / "final.mp4", music=music)
5565:1916:     probe = ffprobe(final)
5566:1917:     if probe["frames"] != total_frames(count):
5567:1918:         raise SystemExit(
5568:1919:             f"final has {probe['frames']} frames, expected {total_frames(count)}")
5569:1920:     return final
5570:1921: 
5571:1922: 
5572:1923: # ---------------------------------------------------------------- check
5573:1924: 
5574:1925: 
5575:1926: def assembly_errors(run_dir, series):
5576:1927:     manifest = _read_json(Path(run_dir) / "assembly.json") or {}
5577:1928:     entries = manifest.get("segments") or []
5578:1929:     errors = []
5579:1930:     count = len(series["segments"])
5580:1931:     if len(entries) != count:
5581:1932:         return [f"assembly manifest has {len(entries)} segments"]
5582:1933:     for i, entry in enumerate(entries, start=1):
5583:1934:         segment = series["segments"][i - 1]
5584:1935:         if entry.get("ordinal") != i or entry.get("shot_id") != segment["shot_id"]:
5585:1936:             errors.append(f"assembly entry {i} is out of order")
5586:1937:         clip = _clip_path(run_dir, i)
5587:1938:         stored_clip = Path(str(entry.get("clip") or ""))
5588:1939:         if not stored_clip.is_absolute():
5589:1940:             stored_clip = Path(run_dir) / stored_clip
5590:1941:         if stored_clip.resolve() != clip.resolve():
5591:1942:             errors.append(f"assembly entry {i} points at another clip")
5592:1943:         elif entry.get("clip_sha256") != _sha256_file(clip):
5593:1944:             errors.append(f"assembly entry {i} clip hash mismatch")
5594:1945:         voice = _voice_path(run_dir, i)
5595:1946:         stored_voice = Path(str(entry.get("voice") or ""))
5596:1947:         if not stored_voice.is_absolute():
5597:1948:             stored_voice = Path(run_dir) / stored_voice
5598:1949:         if stored_voice.resolve() != voice.resolve():
5599:1950:             errors.append(f"assembly entry {i} points at another voice")
5600:1951:         elif entry.get("voice_sha256") != _sha256_file(voice):
5601:1952:             errors.append(f"assembly entry {i} voice hash mismatch")
5602:1953:     return errors
5603:1954: 
5604:2297: def _execute(out, series, approval, args, segments_range=(SEGMENTS, SEGMENTS),
5605:2298:              gate=True):
5606:2299:     out = Path(out)
5607:2300:     try:
5608:2301:         if gate:
5609:2302:             _preflight(series, approval, out)
5610:2303:         ledger_path = out / "ledger.json"
5611:2304:         stage_previz(out, series, approval, ledger_path, args.max_yen)
5612:2305:         stage_voice(out, series, approval, ledger_path, os.environ["ELEVENLABS_API_KEY"])
5613:2306:         stage_clips(out, series, approval, ledger_path, os.environ["KIE_API_KEY"])
5614:2307:         stage_assemble(out, series, approval)
5615:2308:         write_report(out, series, approval, status="checking")
5616:2309:         errors = check_run(out, allow_candidate=True, segments_range=segments_range)
5617:2310:         if errors:
5618:2311:             raise SystemExit("check failed: " + "; ".join(errors))
5619:2312:         record = write_report(out, series, approval)
5620:2313:         errors = check_run(out, segments_range=segments_range)
5621:2314:         if errors:
5622:2315:             raise SystemExit("check failed: " + "; ".join(errors))
5623:2316:     except BaseException as error:
5624:2317:         message = _redact_credentials(str(error))
5625:2318:         try:
5626:2319:             write_report(out, series, approval, status="failed", error=message)
5627:2320:         except Exception:
5628:2321:             pass
5629:2322:         if isinstance(error, KeyboardInterrupt):
5630:2323:             raise
5631:2324:         if isinstance(error, SystemExit):
5632:2325:             raise SystemExit(message) from None
5633:2326:         raise SystemExit(message) from None
5634:2327:     print("final:", record["final"])
5635:2328: 
5636:2329: 
5637:2330: def command_render(args, segments_range=(SEGMENTS, SEGMENTS)):
5638:2331:     series_path = Path(args.series)
5639:2332:     series = validate_series(load_series(series_path), segments_range=segments_range)
5640:2333:     out = validate_run_path(args.out, series)
5641:2334:     approved = min(_finite_number(series["budget_usd"], "budget_usd"),
5642:2335:                    _finite_number(args.approve_budget, "approve budget", minimum=0.01))
5643:2336:     provider = getattr(args, "previz_provider", "janction")
5644:2337:     if provider not in ("janction", "sculta"):
5645:2338:         raise SystemExit("--previz-provider must be janction or sculta")
5646:2339:     review = review_binding(series_path)
5647:2340:     if review:
5648:2341:         if review["verdict"] != "APPROVED":
5649:2342:             raise SystemExit(
5650:2343:                 f"content review verdict is {review['verdict'] or 'missing'}, "
5651:2344:                 "not APPROVED; refusing to render")
5652:2345:         for field, path in (("script_sha256", series_path.parent / "script.md"),
5653:2346:                             ("series_sha256", series_path)):
5654:2347:             if path.exists() and _sha256_lf(path) != review[field]:
5655:2348:                 raise SystemExit(
5656:2349:                     f"{path.name} changed since the APPROVED review "
5657:2350:                     f"({_sha256_lf(path)[:8]} != {str(review[field])[:8]}); "
5658:2351:                     "re-review before rendering")
5659:2352:     out.mkdir(parents=True, exist_ok=True)
5660:2353:     with run_lock(out):
5661:2354:         # Gate first: a blocked render must not leave an "approved" run behind.
5662:2355:         _preflight(series, {"approved_budget_usd": approved,
5663:2356:                             "previz_provider": provider}, out)
5664:2357:         approval = init_run(out, series, approved, provider, review)
5665:2358:         _execute(out, series, approval, args, segments_range=segments_range,
5666:2359:                  gate=False)
5667:2360:     return 0
5668:2361: 
5669:2362: 
5670:2363: def command_resume(args, segments_range=(SEGMENTS, SEGMENTS)):
5671:2364:     out = Path(args.run)
5672:2365:     series, approval = load_run(out, segments_range=segments_range)
5673:2366:     out = validate_run_path(out, series)
5674:2367:     with run_lock(out):
5675:2368:         _execute(out, series, approval, args, segments_range=segments_range)
5676:2369:     return 0
5677:2370: 
5678:2371: 
5679:2372: def command_check(args, segments_range=(SEGMENTS, SEGMENTS)):
5680:2373:     errors = check_run(args.run, segments_range=segments_range)
5681:2374:     if errors:
5682:2375:         for error in errors:
5683:2376:             print("FAIL:", error)
5684:2377:         return 1
5685:2378:     series, _approval = load_run(args.run, segments_range=segments_range)
5686:2379:     count = len(series["segments"])
5687:2380:     print(f"OK: {count} clips, {total_frames(count)} frames, voice present, "
5688:2381:           "no black runs, mapping ordered")
5689:2382:     return 0
5690:2383: 
5691:2384: 
5692:2385: def command_previz(args, segments_range=(SEGMENTS, SEGMENTS)):
5693:2386:     """Refresh local previz only. Refuses any run not pinned to sculta."""
5694:2387:     out = Path(args.run)
5695:2388:     series, approval = load_run(out, segments_range=segments_range)
5696:2389:     provider = approval.get("previz_provider", "janction")
5697:2390:     if provider != "sculta":
5698:2391:         raise SystemExit(
5699:2392:             f"previz is local-only; this run is pinned to {provider}: {out}")
5700:2393:     out = validate_run_path(out, series)
5701:2394:     with run_lock(out):
5702:2395:         stage_previz(out, series, approval, out / "ledger.json", 0)
5703:2396:     record = _read_json(out / "long-run.json", {}) or {}
5704:2397:     shots = (record.get("providers") or {}).get("previz") or {}
5705:2398:     print(json.dumps({
5706:2399:         "run": str(out),
5707:2400:         "provider": "sculta",
5708:2401:         "revision": sculta_previz.REVISION,
5709:2402:         "shots": {k: {"shot_id": v.get("shot_id"), "sha256": v.get("sha256"),
5710:2403:                       "revision": v.get("revision")}
5711:2404:                   for k, v in sorted(shots.items())},
5712:2405:     }, indent=2))
5713:2406:     return 0
5714:2407: 
5715:2408: 
5716:2409: def command_reconcile(args, segments_range=(SEGMENTS, SEGMENTS)):
5717:2410:     """Record the real outcome of an intent/unknown entry; never guesses."""
5718:2411:     out = Path(args.run)
5719:2412:     ledger_path = out / "ledger.json"
5720:2413:     if not ledger_path.exists():
5721:2414:         raise SystemExit("no ledger.json in " + str(out))
5722:2415:     if args.outcome not in ("committed", "failed"):
5723:2416:         raise SystemExit("--outcome must be committed or failed")
5724:2417:     usd = _finite_number(args.usd, "usd", minimum=0.0)
5725:2418:     with run_lock(out):
5726:2419:         ledger = _read_json(ledger_path)
5727:2420:         entry = find_entry(ledger, args.key)
5728:2421:         if entry is None:
5729:2422:             raise SystemExit("no ledger entry for " + args.key)
5730:2423:         if entry["state"] not in ("intent", "unknown"):
5731:2424:             raise SystemExit(f"entry {args.key} is already {entry['state']}")
5732:2425:         if args.outcome == "committed":
5733:2426:             commit(ledger, args.key, usd, cost_status="provider")
5734:2427:         else:
5735:2428:             release(ledger, args.key, note=args.evidence or "reconciled manually",
5736:2429:                     charged_usd=usd, allow_unknown=True)
5737:2430:         find_entry(ledger, args.key)["reconciled"] = {
5738:2431:             "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
5739:2432:             "outcome": args.outcome,
5740:2433:             "evidence": args.evidence or "",
5741:2434:         }
5742:2435:         _write_json(ledger_path, ledger)
5743:2436:     state = ledger_state(ledger)
5744:2437:     print(json.dumps({"key": args.key, "state": args.outcome,
5745:2438:                       "spent_usd": state["spent_usd"],
5746:2439:                       "reserved_usd": state["reserved_usd"],
5747:2440:                       "unknown": state["unknown"]}, indent=2))
5748:2441:     return 0
5749:
5750:hook: PostToolUse
5751:hook: PostToolUse
5752:hook: PostToolUse
5753:hook: PostToolUse
5754:hook: PostToolUse
5755:hook: PostToolUse
5756:hook: PostToolUse
5757:hook: PostToolUse
5758:hook: PostToolUse
5759:hook: PostToolUse
5760:hook: PostToolUse
5761: succeeded in 7096ms:
5762:dashboard\src\main.rs:775:                "source": "https://render.janction.jp/benchmarks",
5763:docs\AUDIT-2026-12-10.md:111:| F-23 | P1 | Duration validation is model-blind: the code accepts 4–30 s for every KIE model, but `seedance-2-mini` supports **4–15 s** only (4–30 s belongs to `seedance-2-5`). Latent today because every segment is 15 s; it becomes live the moment variable duration lands. | `pipeline.py:63-64`; `pipeline.py:77`; `docs/RESEARCH-REGISTER-2026-12-10.md` R-06 | confirmed (source); upstream limit from provider docs |
5764:docs\AUDIT-REPORT.md:17:| 8-minute dry-run parity | sha256 `0666430b…a741` matches. The baseline hashes CRLF stdout; an LF platform gives `c9afed25…` |
5765:docs\claude-code\INDEX.md:72:- [Set up Code Review](pages/code-review-setup.md) - `49d44815113a`
5766:docs\claude-code\INDEX.md:195:- [Voice dictation](pages/voice-dictation.md) - `87a15cabf430`
5767:docs\claude-code\INDEX.md:229:- [Auto mode classifier request charges](pages/auto-mode-classifier-billing.md) - `6dddedb1e430`
5768:docs\claude-code\INDEX.md:337:- [Common workflows](pages/common-workflows.md) - `9d4463036241`
5769:docs\ELEVENLABS-VIDEO-COST-2026-11-28.md:53:| Seedance 2.5 | 4-30 s | 480p, 720p |
5770:docs\ELEVENLABS-VIDEO-COST-2026-11-28.md:54:| Seedance 2.0 | 4-15 s | 480p, 720p, 1080p |
5771:docs\ELEVENLABS-VIDEO-COST-2026-11-28.md:195:- Stratara measured Seedance 2.5 cost (2026-11): <https://stratara.ai/agent-notes/what-a-seedance-2-5-take-cost-in-elevenlabs-image-video-oct-nov-2026-720p-moved-in-an-evening-480p-held-at-0-21-a-second/>
5772:docs\JEV-VIDEO-MODEL-SCORE-2026-12-04.md:79:  https://kie.ai/blog/seedance-2-5-pricing
5773:docs\MIGRATION-PLAN-2026-12-10.md:47:| P1-3 | Variable shot duration through validate → frame math → assembly | F-05, F-20 | P1-1, P1-2 | per-shot `duration_seconds` (clamp 4–30); totals derived; KIE billing per task unchanged | 6×15 s fixture plans byte-identically; a 6/9/12 s fixture plans with correct totals | frame-math tests, plan parity tests | cost estimate must use per-shot billed seconds | keep v1 path default | Claude | Codex |
5774:docs\RESEARCH-REGISTER-2026-12-10.md:16:| R-04 | HappyWan leads Seedance 2.5 on Higgsfield Video Arena (~1194 vs 1152 Elo); Seedance 2.5 still leads acting, V2V, 4K | **Partially verified** | higgsfield.ai arena (2026-12); kie.ai/blog/happywan-vs-seedance-2-5 | direction holds; the exact 1152 ±16 figure is not reproducible on current pages (current snapshots ~1193–1196 vs ~1133–1143). **Elo is volatile; do not price on it** |
5775:docs\RESEARCH-REGISTER-2026-12-10.md:18:| R-06 | KIE exposes `bytedance/seedance-2-mini` and `seedance-2-5` via `/jobs/createTask` with `reference_video_urls` / `reference_image_urls` and `@image1`/`@video1` addressing | **Verified with a contract caveat** | docs.kie.ai/cn/market/bytedance/seedance-2-mini.md; docs.kie.ai/market/bytedance/seedance-2-fast.md | **`seedance-2-mini` accepts 4–15 s (≤3 reference videos, ≤15 s total), not 4–30 s. The 4–30 s range belongs to `seedance-2-5`.** The repo validates 4–30 for every model (`pipeline.py:63-64`) → a 16–30 s mini request would pass local validation and fail upstream |
5776:docs\SCALE-10X60S-2026-11-28.md:88:- KIE Seedance 2.5 price: <https://kie.ai/seedance-2-5>
5777:pipelines/blender_kie\pipeline.py:77:        "model": kie.get("model", "bytedance/seedance-2-5"),
5778:pipelines/blender_kie\series\business-collapse-short-001\REVIEW.md:436:  byte-identical (`0666430b...a741`).
5779:pipelines/blender_kie\tests\test_pipeline.py:97:        self.assertEqual(payload["model"], "bytedance/seedance-2-5")
5780:pipelines/blender_kie\series\business-collapse-001\REVIEW.md:116:- New script SHA256: `bfec734297598ce17161c12be2f2f614309354c93f4e40ae5c9263fde1aee235`.
5781:pipelines/blender_kie\series\business-collapse-001\REVIEW.md:123:- Script SHA256: `bfec734297598ce17161c12be2f2f614309354c93f4e40ae5c9263fde1aee235`.
5782:pipelines/blender_kie\series\business-collapse-001\REVIEW.md:146:- Script SHA256: `bfec734297598ce17161c12be2f2f614309354c93f4e40ae5c9263fde1aee235`.
5783:docs\VIDEO_INTELLIGENCE_PACKAGE.md:72:- **`E-07`** | Kie.ai Benchmark Analysis (Dec 7, 2026) | `https://kie.ai/blog/happywan-vs-seedance-2-5` | Medium-High | Independent breakdown: HappyWan 1194 ±15 Elo vs. Seedance 2.5 1152 ±16 Elo (58% head-to-head), Seedance 2.5 wins acting (63% vs 59%) and V2V; API rates $0.05/s (480p), $0.10/s (720p), $0.20/s (1080p).
5784:docs\VIDEO_INTELLIGENCE_PACKAGE.md:157:- **Independent Verification:** 14/15 (Verified HyperFrames, HappyWan, Nano Banana 3, Opus 5.5, Three.js, Blender MCP)
5785:docs\MAGI2-VS-SEEDANCE-2026-11-28.md:16:- Output: 1080p only, 4-30 seconds, audio included.
5786:docs\MAGI2-VS-SEEDANCE-2026-11-28.md:47:- `duration` maps directly to 4-30 seconds.
5787:docs\MAGI2-VS-SEEDANCE-2026-11-28.md:95:- KIE Seedance 2.5 price card: <https://kie.ai/seedance-2-5>
5788:docs\JANCTION-KIE-COST-2026-11-28.md:202:- Model: `bytedance/seedance-2-5`, 720p, 8 s output + 8 s reference.
5789:docs\JANCTION-KIE-COST-2026-11-28.md:278:- KIE Seedance 2.5 model page and price card: <https://kie.ai/seedance-2-5>
5790:pipelines/blender_kie\README.md:136:| `kie.model` | Defaults to `bytedance/seedance-2-5` |
5791:docs\SHORT-PIPELINE-DASHBOARD-BRIEF.md:16:- [x] Python tests green (125); 8-min dry-run byte-identical (sha256 `0666430b...a741`); 6-shot dry run $3.13 plain, $2.41 with sculta previz
5792:docs\claude-code\pages\changelog.md:482:* \[VSCode] Fixed advisor calls showing as "Unsupported content type" (anthropics/claude-code#73499, anthropics/claude-code#64158, anthropics/claude-code#90471, anthropics/claude-code#73637)
5793:docs\claude-code\pages\claude-apps-gateway-config.md:1680:After five consecutive failed deliveries to a destination, the gateway pauses forwarding to it in 30-second stretches, logging each pause, until a delivery succeeds. Any error response, timeout, or connection error counts as a failed delivery, except `400`, `413`, `415`, `422`, and `431`, which mean the collector refused that export's payload as malformed or too large.
5794:docs\claude-code\pages\desktop.md:1398:* **On an older version, leave Desktop open**: on Windows with Claude Desktop before v3.1623.0, you don't get the running task back after Desktop quits or restarts. The same is true with a third-party provider on macOS or Linux before v2.42304.0. In both cases, leave Desktop open during the task. To find your version, see [Check your version](#check-your-version).
5795:docs\claude-code\pages\desktop.md:1477:> * **Process gone**: the process ended while Desktop was disconnected, as when the remote machine restarts. Desktop can then start a new one from the conversation's saved history and tell Claude to continue the task. If the task stays stopped, send a message. With a third-party provider, update to Claude Desktop v2.42304.0 or later, because earlier versions never continue the task on their own.
5796:docs\claude-code\pages\desktop.md:1484:* **Third-party provider on macOS or Linux, task started in a version before v2.42304.0**: you don't get the task back. Start Desktop again only when you expect the task to be done.
5797:docs\claude-code\pages\how-claude-code-works.md:17:![Diagram of the agentic loop: Your prompt leads to Claude gathering context, taking action, verifying results, and repeating until task complete. You can interrupt at any point.](https://mintcdn.com/claude-code/ikqp3_70mqIahteV/images/agentic-loop.svg?fit=max\&auto=format\&n=ikqp3_70mqIahteV\&q=85\&s=4a30fb7ce2815012a9f27c955e2c6bb0)
5798:docs\claude-code\pages\plugins\mods\gallery.md:245:![The same three buttons, with the second one, n: Next, drawn in inverse video.](https://mintcdn.com/claude-code/EXkwf0kKMewZsyod/images/mods-el-button-plain-focused-light.png?fit=max\&auto=format\&n=EXkwf0kKMewZsyod\&q=85\&s=a6224e58d10752a894615047d9824ad9)
5799:docs\claude-code\pages\plugins\mods\gallery.md:272:![The same field holding the typed letters Rel, followed by the return sign and the word save.](https://mintcdn.com/claude-code/EXkwf0kKMewZsyod/images/mods-el-input-typed-light.png?fit=max\&auto=format\&n=EXkwf0kKMewZsyod\&q=85\&s=4eb6d4443763a21415dad4e426bc747a)
5800:docs\claude-code\pages\plugins\mods\reference.md:194:| A `$.http.fetch` response body | 4 MiB. `text` holds the first 4 MiB and the rest isn't read. When the `Content-Length` header declares more, the call rejects instead, with a reason that ends `is over the 4194304-byte limit`. The call ignores that header on a 204, 205, or 304 response, and when its last request after any redirects uses `HEAD`. The `HEAD` case requires Claude Code v2.1.296 or later, and the others v2.1.299 or later. |
5801:docs\claude-code\pages\scheduled-tasks.md:228:| `30 14 15 3 *` | March 15 at 2:30pm local |
5802:pipelines/blender_kie/tests\test_long_pipeline.py:23:    def test_fixture_is_valid_for_a_dry_run(self):
5803:pipelines/blender_kie/tests\test_long_pipeline.py:251:    def test_budget_refuses_the_second_retry_before_sending(self):
5804:pipelines/blender_kie/tests\test_long_pipeline.py:441:    def test_failed_attempt_is_recorded_as_failed_and_needs_a_retry(self):
5805:pipelines/blender_kie/tests\test_long_pipeline.py:496:    def test_janction_unresolved_outcome_does_not_spend_a_retry(self):
5806:pipelines/blender_kie/tests\test_long_pipeline.py:927:    def test_snapshot_tampering_blocks_a_resume(self):
5807:pipelines/blender_kie/tests\test_short_pipeline.py:79:    def test_short_dry_run_prints_the_derived_timeline(self):
5808:pipelines/blender_kie/tests\test_short_pipeline.py:99:    def test_short_snapshot_resumes_under_the_short_range_only(self):
5809:pipelines/blender_kie/tests\test_short_pipeline.py:110:    def test_budget_refuses_the_second_retry_before_sending(self):
5810:pipelines/blender_kie/tests\test_short_pipeline.py:176:    def test_sculta_approval_is_pinned_for_resume(self):
5811:pipelines/blender_kie/tests\test_short_pipeline.py:212:    def test_resume_after_402_reserves_the_retry_before_it_spends(self):
5812:pipelines/blender_kie/tests\test_short_pipeline.py:386:    def test_preflight_report_flags_the_free_tier(self):
5813:pipelines/blender_kie/tests\test_short_pipeline.py:401:    def test_render_preflight_failure_leaves_no_approval(self):
5814:
5815:hook: PostToolUse
5816:hook: PostToolUse
5817:hook: PostToolUse
5818:hook: PostToolUse
5819:hook: PostToolUse
5820:hook: PostToolUse
5821:hook: PostToolUse
5822:hook: PostToolUse
5823:hook: PostToolUse
5824:hook: PostToolUse
5825:hook: PostToolUse
5826:hook: PostToolUse Completed
5827:hook: PostToolUse Completed
5828:hook: PostToolUse Failed
5829:hook: PostToolUse Failed
5830:hook: PostToolUse Completed
5831:hook: PostToolUse Failed
5832:hook: PostToolUse Completed
5833:hook: PostToolUse Failed
5834:hook: PostToolUse Failed
5835:hook: PostToolUse Failed
5836:hook: PostToolUse Failed
5837:hook: PostToolUse Completed
5838:hook: PostToolUse Completed
5839:hook: PostToolUse Failed
5840:hook: PostToolUse Failed
5841:hook: PostToolUse Completed
5842:hook: PostToolUse Failed
5843:hook: PostToolUse Completed
5844:hook: PostToolUse Failed
5845:hook: PostToolUse Failed
5846:hook: PostToolUse Failed
5847:hook: PostToolUse Failed
5848:hook: PostToolUse Completed
5849:hook: PostToolUse Completed
5850:hook: PostToolUse Failed
5851:hook: PostToolUse Failed
5852:hook: PostToolUse Completed
5853:hook: PostToolUse Failed
5854:hook: PostToolUse Completed
5855:hook: PostToolUse Failed
5856:hook: PostToolUse Failed
5857:hook: PostToolUse Failed
5858:hook: PostToolUse Failed
5859:hook: PostToolUse Completed
5860:hook: PostToolUse Completed
5861:hook: PostToolUse Failed
5862:hook: PostToolUse Failed
5863:hook: PostToolUse Completed
5864:hook: PostToolUse Failed
5865:hook: PostToolUse Completed
5866:hook: PostToolUse Failed
5867:hook: PostToolUse Failed
5868:hook: PostToolUse Failed
5869:hook: PostToolUse Failed
5870:hook: PostToolUse Completed
5871:hook: PostToolUse Completed
5872:hook: PostToolUse Failed
5873:hook: PostToolUse Failed
5874:hook: PostToolUse Completed
5875:hook: PostToolUse Failed
5876:hook: PostToolUse Completed
5877:hook: PostToolUse Failed
5878:hook: PostToolUse Failed
5879:hook: PostToolUse Failed
5880:hook: PostToolUse Failed
5881:hook: PostToolUse Completed
5882:hook: PostToolUse Completed
5883:hook: PostToolUse Failed
5884:hook: PostToolUse Failed
5885:hook: PostToolUse Completed
5886:hook: PostToolUse Failed
5887:hook: PostToolUse Completed
5888:hook: PostToolUse Failed
5889:hook: PostToolUse Failed
5890:hook: PostToolUse Failed
5891:hook: PostToolUse Failed
5892:hook: PreToolUse
5893:hook: PreToolUse
5894:hook: PreToolUse
5895:hook: PreToolUse
5896:hook: PreToolUse
5897:hook: PreToolUse
5898:hook: PreToolUse
5899:hook: PreToolUse
5900:hook: PreToolUse
5901:hook: PreToolUse
5902:hook: PreToolUse
5903:hook: PreToolUse
5904:hook: PreToolUse
5905:hook: PreToolUse
5906:hook: PreToolUse
5907:hook: PreToolUse
5908:hook: PreToolUse
5909:hook: PreToolUse
5910:hook: PreToolUse
5911:hook: PreToolUse
5912:hook: PreToolUse
5913:hook: PreToolUse
5914:hook: PreToolUse
5915:hook: PreToolUse
5916:hook: PreToolUse
5917:hook: PreToolUse
5918:hook: PreToolUse
5919:hook: PreToolUse
5920:hook: PreToolUse Completed
5921:hook: PreToolUse Completed
5922:hook: PreToolUse Failed
5923:hook: PreToolUse Failed
5924:hook: PreToolUse Failed
5925:hook: PreToolUse Completed
5926:hook: PreToolUse Completed
5927:hook: PreToolUse Completed
5928:hook: PreToolUse Completed
5929:hook: PreToolUse Failed
5930:hook: PreToolUse Failed
5931:hook: PreToolUse Failed
5932:hook: PreToolUse Completed
5933:hook: PreToolUse Completed
5934:hook: PreToolUse Completed
5935:hook: PreToolUse Completed
5936:hook: PreToolUse Failed
5937:hook: PreToolUse Failed
5938:hook: PreToolUse Failed
5939:hook: PreToolUse Completed
5940:hook: PreToolUse Completed
5941:hook: PreToolUse Completed
5942:hook: PreToolUse Completed
5943:hook: PreToolUse Failed
5944:hook: PreToolUse Failed
5945:hook: PreToolUse Failed
5946:hook: PreToolUse Completed
5947:hook: PreToolUse Completed
5948:exec
5949:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'name.*(Execute Command|Webhook|Schedule Trigger)|n8n-nodes-base.executeCommand|ffmpeg' workflows -o | Select-Object -First 35; Get-Content .git/HEAD; Get-Content .git/refs/heads/main -ErrorAction SilentlyContinue; Get-Item -ErrorAction SilentlyContinue 'pipelines/blender_kie/.venv/Scripts/python.exe' | Select-Object FullName" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
5950:exec
5951:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p = Get-Content pipelines/blender_kie/long_pipeline.py; foreach($i in @(570..595 + 1238..1291 + 1583..1631 + 1830..1848 + 2385..2442)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
5952:exec
5953:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'text=True|negative_prompt|reference|duration_seconds' pipelines/blender_kie/build_scene.py pipelines/blender_kie/sculta_previz.py pipelines/blender_kie/pipeline.py; rg -n 'totals?|APPROVED|failed|balance|never' pipelines/blender_kie/series/business-collapse-short-001/REVIEW.md | Select-Object -Last 22; rg -n 'manual|stub|no-run|offline|tests' README.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
5954:exec
5955:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^#|P[012]|SSRF|preflight|secret'"' docs/AUDIT-REPORT.md; rg --files -g '*MISSION*' -g '*CINEMATIC*' -g '*BENCHMARK*' -g '"'!codex-review*'"'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
5956: succeeded in 627ms:
5957:570: def commit(ledger, key, usd=None, cost_status="estimated"):
5958:571:     for entry in reversed(ledger["entries"]):
5959:572:         if entry["key"] == key and entry["state"] in ("intent", "unknown"):
5960:573:             entry["state"] = "committed"
5961:574:             if usd is not None:
5962:575:                 entry["usd"] = round(usd, 4)
5963:576:                 entry["actual_usd"] = round(usd, 4)
5964:577:             entry["cost_status"] = cost_status
5965:578:             entry["committed_at"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
5966:579:             return
5967:580:     raise KeyError("no open intent for " + key)
5968:581: 
5969:582: 
5970:583: def release(ledger, key, note="terminal provider failure", charged_usd=0.0,
5971:584:             allow_unknown=False):
5972:585:     states = ("intent", "unknown") if allow_unknown else ("intent",)
5973:586:     for entry in reversed(ledger["entries"]):
5974:587:         if entry["key"] == key and entry["state"] in states:
5975:588:             entry["state"] = "failed"
5976:589:             entry["usd"] = round(charged_usd, 4)
5977:590:             entry["actual_usd"] = round(charged_usd, 4)
5978:591:             entry["cost_status"] = "provider"
5979:592:             entry["note"] = note
5980:593:             return
5981:594:     raise KeyError("no open intent for " + key)
5982:595: 
5983:1238:             if entry and entry["state"] == "failed":
5984:1239:                 if attempt == 2:
5985:1240:                     raise SystemExit(f"previz {ordinal:02d} exhausted its retry")
5986:1241:                 attempt = 2
5987:1242:                 continue
5988:1243: 
5989:1244:             estimate_value = janction_estimate(scene, max_yen_per_job)
5990:1245:             ceiling_usd = estimate_value["yen"] * JPY_PER_USD
5991:1246:             if entry is None:
5992:1247:                 reserve(ledger, approval["approved_budget_usd"], key, ceiling_usd,
5993:1248:                         "previz", ordinal, attempt,
5994:1249:                         note={"estimate_yen": estimate_value["yen"],
5995:1250:                               "estimate_id": estimate_value["estimate_id"]})
5996:1251:             else:
5997:1252:                 amend_reservation(ledger, approval["approved_budget_usd"], key, ceiling_usd)
5998:1253:                 entry["note"] = {"estimate_yen": estimate_value["yen"],
5999:1254:                                  "estimate_id": estimate_value["estimate_id"]}
6000:1255:             _write_json(ledger_path, ledger)
6001:1256: 
6002:1257:             try:
6003:1258:                 output = janction_render(scene, work, int(estimate_value["yen"]), key,
6004:1259:                                          estimate_value["estimate_id"])
6005:1260:             except JanctionError as error:
6006:1261:                 job = re.search(r"job (j_[A-Za-z0-9]+)", error.output)
6007:1262:                 job_id = job.group(1) if job else None
6008:1263:                 if job_id:
6009:1264:                     set_provider(ledger, key, job_id)
6010:1265:                     _write_json(ledger_path, ledger)
6011:1266:                 job_state = janction_status(job_id) if job_id else None
6012:1267:                 status = (job_state or {}).get("status")
6013:1268:                 if status in JANCTION_TERMINAL_FAILURES:
6014:1269:                     failure = (job_state or {}).get("failure") or {}
6015:1270:                     charged = failure.get("charged_yen")
6016:1271:                     if charged is None:
6017:1272:                         mark_unknown(ledger, key)
6018:1273:                         _write_json(ledger_path, ledger)
6019:1274:                         raise SystemExit(
6020:1275:                             f"previz {ordinal:02d} failed with unknown billing; "
6021:1276:                             "reconcile before retrying"
6022:1277:                         )
6023:1278:                     charged_usd = float(charged) * JPY_PER_USD
6024:1279:                     release(ledger, key, note="JANCTION terminal failure: " + status,
6025:1280:                             charged_usd=charged_usd)
6026:1281:                     _write_json(ledger_path, ledger)
6027:1282:                     if attempt == 2:
6028:1283:                         raise SystemExit(
6029:1284:                             f"previz {ordinal:02d} failed twice; reconcile manually"
6030:1285:                         )
6031:1286:                     attempt = 2
6032:1287:                     continue
6033:1288:                 raise SystemExit(
6034:1289:                     f"previz {ordinal:02d} outcome unresolved "
6035:1290:                     f"(job {job_id or 'unknown'}, status {status or 'unknown'}); "
6036:1291:                     "resume reissues the same idempotency key"
6037:1583: def _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key):
6038:1584:     previz = _previz_path(run_dir, ordinal)
6039:1585:     url = ensure_reference(uploads, approval["run_uuid"], ordinal, previz, kie_key)
6040:1586:     _write_json(Path(run_dir) / "uploads.json", uploads)
6041:1587:     derived = derive_scene_spec(series, segment)
6042:1588:     derived["kie"] = dict(series["kie"])
6043:1589:     return pipeline.kie_payload(derived, url)
6044:1590: 
6045:1591: 
6046:1592: def _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key, ledger,
6047:1593:                      ledger_path, key, fallback_usd):
6048:1594:     result_url, record = pipeline.poll_task(task_id, kie_key)
6049:1595:     raw = Path(run_dir) / "clips" / f"raw_{ordinal:02d}.mp4"
6050:1596:     pipeline.download(result_url, raw)
6051:1597:     clip = _clip_path(run_dir, ordinal)
6052:1598:     normalize_video(raw, clip)
6053:1599:     if not clip_ok(clip):
6054:1600:         raise RuntimeError(f"clip {ordinal:02d} failed frame validation")
6055:1601:     _record_clip(run_dir, series, ordinal, task_id, record.get("creditsConsumed"))
6056:1602:     entry = find_entry(ledger, key)
6057:1603:     if entry and entry["state"] == "intent":
6058:1604:         credits = record.get("creditsConsumed")
6059:1605:         commit(ledger, key, _kie_actual(record, fallback_usd),
6060:1606:                cost_status="provider" if credits is not None else "estimated")
6061:1607:         _write_json(ledger_path, ledger)
6062:1608: 
6063:1609: 
6064:1610: def _terminal(error):
6065:1611:     return isinstance(error, RuntimeError) and str(error).startswith("KIE task failed:")
6066:1612: 
6067:1613: 
6068:1614: def _record_clip(run_dir, series, ordinal, task_id, credits):
6069:1615:     clip = _clip_path(run_dir, ordinal)
6070:1616:     record = _read_json(Path(run_dir) / "long-run.json", {}) or {}
6071:1617:     existing = (record.get("providers") or {}).get("kie", {}).get(f"{ordinal:02d}")
6072:1618:     sha = _sha256_file(clip)
6073:1619:     if existing:
6074:1620:         if existing.get("sha256") != sha:
6075:1621:             raise SystemExit(
6076:1622:                 f"clip {ordinal:02d} bytes differ from the accepted artifact; refusing to "
6077:1623:                 "rewrite its provenance"
6078:1624:             )
6079:1625:         return
6080:1626:     record_provider(run_dir, "kie", ordinal, {
6081:1627:         "task_id": task_id,
6082:1628:         "shot_id": series["segments"][ordinal - 1]["shot_id"],
6083:1629:         "sha256": sha,
6084:1630:         "credits": credits,
6085:1631:     })
6086:1830: def binding_errors(run_dir, series):
6087:1831:     """Each accepted clip must be the recorded artifact for that shot ordinal."""
6088:1832:     record = _read_json(Path(run_dir) / "long-run.json") or {}
6089:1833:     providers = (record.get("providers") or {}).get("kie") or {}
6090:1834:     errors = []
6091:1835:     for ordinal, segment in enumerate(series["segments"], start=1):
6092:1836:         entry = providers.get(f"{ordinal:02d}")
6093:1837:         clip = _clip_path(run_dir, ordinal)
6094:1838:         if not entry:
6095:1839:             errors.append(f"shot {ordinal:02d} has no accepted KIE artifact record")
6096:1840:             continue
6097:1841:         if entry.get("shot_id") != segment["shot_id"]:
6098:1842:             errors.append(f"shot {ordinal:02d} artifact belongs to {entry.get('shot_id')}")
6099:1843:         if not clip.exists():
6100:1844:             errors.append(f"clip {ordinal:02d} missing")
6101:1845:         elif entry.get("sha256") != _sha256_file(clip):
6102:1846:             errors.append(f"clip {ordinal:02d} bytes do not match the accepted artifact")
6103:1847:     return errors
6104:1848: 
6105:2385: def command_previz(args, segments_range=(SEGMENTS, SEGMENTS)):
6106:2386:     """Refresh local previz only. Refuses any run not pinned to sculta."""
6107:2387:     out = Path(args.run)
6108:2388:     series, approval = load_run(out, segments_range=segments_range)
6109:2389:     provider = approval.get("previz_provider", "janction")
6110:2390:     if provider != "sculta":
6111:2391:         raise SystemExit(
6112:2392:             f"previz is local-only; this run is pinned to {provider}: {out}")
6113:2393:     out = validate_run_path(out, series)
6114:2394:     with run_lock(out):
6115:2395:         stage_previz(out, series, approval, out / "ledger.json", 0)
6116:2396:     record = _read_json(out / "long-run.json", {}) or {}
6117:2397:     shots = (record.get("providers") or {}).get("previz") or {}
6118:2398:     print(json.dumps({
6119:2399:         "run": str(out),
6120:2400:         "provider": "sculta",
6121:2401:         "revision": sculta_previz.REVISION,
6122:2402:         "shots": {k: {"shot_id": v.get("shot_id"), "sha256": v.get("sha256"),
6123:2403:                       "revision": v.get("revision")}
6124:2404:                   for k, v in sorted(shots.items())},
6125:2405:     }, indent=2))
6126:2406:     return 0
6127:2407: 
6128:2408: 
6129:2409: def command_reconcile(args, segments_range=(SEGMENTS, SEGMENTS)):
6130:2410:     """Record the real outcome of an intent/unknown entry; never guesses."""
6131:2411:     out = Path(args.run)
6132:2412:     ledger_path = out / "ledger.json"
6133:2413:     if not ledger_path.exists():
6134:2414:         raise SystemExit("no ledger.json in " + str(out))
6135:2415:     if args.outcome not in ("committed", "failed"):
6136:2416:         raise SystemExit("--outcome must be committed or failed")
6137:2417:     usd = _finite_number(args.usd, "usd", minimum=0.0)
6138:2418:     with run_lock(out):
6139:2419:         ledger = _read_json(ledger_path)
6140:2420:         entry = find_entry(ledger, args.key)
6141:2421:         if entry is None:
6142:2422:             raise SystemExit("no ledger entry for " + args.key)
6143:2423:         if entry["state"] not in ("intent", "unknown"):
6144:2424:             raise SystemExit(f"entry {args.key} is already {entry['state']}")
6145:2425:         if args.outcome == "committed":
6146:2426:             commit(ledger, args.key, usd, cost_status="provider")
6147:2427:         else:
6148:2428:             release(ledger, args.key, note=args.evidence or "reconciled manually",
6149:2429:                     charged_usd=usd, allow_unknown=True)
6150:2430:         find_entry(ledger, args.key)["reconciled"] = {
6151:2431:             "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
6152:2432:             "outcome": args.outcome,
6153:2433:             "evidence": args.evidence or "",
6154:2434:         }
6155:2435:         _write_json(ledger_path, ledger)
6156:2436:     state = ledger_state(ledger)
6157:2437:     print(json.dumps({"key": args.key, "state": args.outcome,
6158:2438:                       "spent_usd": state["spent_usd"],
6159:2439:                       "reserved_usd": state["reserved_usd"],
6160:2440:                       "unknown": state["unknown"]}, indent=2))
6161:2441:     return 0
6162:2442: 
6163:
6164:hook: PostToolUse
6165:hook: PostToolUse
6166:hook: PostToolUse
6167:hook: PostToolUse
6168:hook: PostToolUse
6169:hook: PostToolUse
6170:hook: PostToolUse
6171:hook: PostToolUse
6172:hook: PostToolUse
6173:hook: PostToolUse
6174:hook: PostToolUse
6175: succeeded in 1880ms:
6176:workflows\FFPmeg_practice.json:121:ffmpeg
6177:workflows\FFPmeg_practice.json:125:n8n-nodes-base.executeCommand
6178:workflows\FFPmeg_practice.json:212:ffmpeg
6179:workflows\FFPmeg_practice.json:216:n8n-nodes-base.executeCommand
6180:workflows\evolution_video.json:47:n8n-nodes-base.executeCommand
6181:workflows\evolution_video.json:187:ffmpeg
6182:workflows\evolution_video.json:189:n8n-nodes-base.executeCommand
6183:workflows\evolution_video.json:243:ffmpeg
6184:workflows\evolution_video.json:245:n8n-nodes-base.executeCommand
6185:workflows\evolution_video.json:256:ffmpeg
6186:workflows\evolution_video.json:258:n8n-nodes-base.executeCommand
6187:workflows\evolution_video.json:269:ffmpeg
6188:workflows\evolution_video.json:271:n8n-nodes-base.executeCommand
6189:workflows\evolution_video.json:1074:n8n-nodes-base.executeCommand
6190:workflows\imagevideo2026.json:22:name": "Schedule Trigger
6191:workflows\nanobananHailu.json:22:name": "Schedule Trigger
6192:workflows\sora2.json:114:name": "Schedule Trigger
6193:workflows\StorySeries_Generator.json:533:ffmpeg
6194:workflows\StorySeries_Generator.json:537:n8n-nodes-base.executeCommand
6195:workflows\StorySeries_Generator.json:621:ffmpeg
6196:workflows\StorySeries_Generator.json:625:n8n-nodes-base.executeCommand
6197:workflows\Veo3longVideos.json:25:name": "Schedule Trigger
6198:workflows\YoutubeRepost.json:22:name": "Schedule Trigger
6199:workflows\YoutubeRepost.json:212:n8n-nodes-base.executeCommand
6200:workflows\YoutubeRepost.json:278:n8n-nodes-base.executeCommand
6201:ref: refs/heads/main
6202:fa5067f5a35cea7023994c60841b10be87d51fd4
6203:
6204:FullName                                                                                            
6205:--------                                                                                            
6206:C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\.venv\Scripts\python.exe
6207:
6208:
6209:
6210:hook: PostToolUse
6211:hook: PostToolUse
6212:hook: PostToolUse
6213:hook: PostToolUse
6214:hook: PostToolUse
6215:hook: PostToolUse
6216:hook: PostToolUse
6217:hook: PostToolUse
6218:hook: PostToolUse
6219:hook: PostToolUse
6220:hook: PostToolUse
6221: exited 1 in 2460ms:
6222:1:# Audit: pipeline cockpit (dashboard/) and Blender/KIE pipeline (pipelines/blender_kie/)
6223:5:## 0. Scope and what could not be verified
6224:26:## A. Findings (C = confirmed, S = suspected)
6225:28:### P0
6226:55:### P1
6227:72:**F4. The dashboard's feasibility check duplicates the CLI preflight, and it missed the failure the real run actually hit.** C, measured with synthetic data.
6228:77:- Fix: one CLI `preflight_report` function that `_preflight` raises on, and that the probe and the UI only display.
6229:85:**F7. `render` writes approval before preflight runs.** C.
6230:86:- `:2190-2191` runs `init_run` before `_preflight` (`:2153`).
6231:106:### P2
6232:120:  - `GET /api/preflight` makes authenticated provider calls, and `/api/plan` spawns Python.
6233:135:### P3
6234:143:- Brief line 17 records a live 402, while line 18 says the run was blocked at preflight.
6235:146:### Accessibility (measured)
6236:157:## B. Parameter inventory
6237:176:## C. Content pipeline
6238:201:## D. Required sections
6239:229:## E. UI redesign brief
6240:246:- **Preflight:** a table of Check | Required | Actual | Result | Fix, filled from a single CLI preflight report.
6241:266:## F. Done definition and score
6242:271:3. One CLI preflight feeds the UI, which computes nothing. An automated parity test runs in CI.
6243:283:| Spend safety | 13/25 | − F1, no reconcile, approval before preflight |
6244:294:## Not covered
6245:
6246:hook: PostToolUse
6247:hook: PostToolUse
6248:hook: PostToolUse
6249:hook: PostToolUse
6250:hook: PostToolUse
6251:hook: PostToolUse
6252:hook: PostToolUse
6253:hook: PostToolUse
6254:hook: PostToolUse
6255:hook: PostToolUse
6256:hook: PostToolUse
6257: succeeded in 3784ms:
6258:pipelines/blender_kie/pipeline.py:7:  4. render a final clip with Seedance 2.5 using the playblast as motion reference
6259:pipelines/blender_kie/pipeline.py:53:    negative = clause("Avoid", spec.get("negative_prompt"))
6260:pipelines/blender_kie/pipeline.py:62:    duration = spec["duration_seconds"]
6261:pipelines/blender_kie/pipeline.py:65:    references = spec.get("references") or []
6262:pipelines/blender_kie/pipeline.py:68:        for ref in references
6263:pipelines/blender_kie/pipeline.py:73:        for ref in references
6264:pipelines/blender_kie/pipeline.py:80:            "reference_video_urls": [video_url],
6265:pipelines/blender_kie/pipeline.py:88:        payload["input"]["reference_image_urls"] = images
6266:pipelines/blender_kie/pipeline.py:90:        payload["input"]["reference_audio_urls"] = audios
6267:pipelines/blender_kie/pipeline.py:100:    frames = spec["duration_seconds"] * spec["fps"]
6268:pipelines/blender_kie/pipeline.py:128:        "negative_prompt": spec.get("negative_prompt") or "",
6269:pipelines/blender_kie/pipeline.py:129:        "duration_seconds": spec["duration_seconds"],
6270:pipelines/blender_kie/pipeline.py:133:        "references": spec.get("references") or [],
6271:pipelines/blender_kie/pipeline.py:245:    frames = spec["duration_seconds"] * spec["fps"]
6272:pipelines/blender_kie/pipeline.py:269:                result = subprocess.run(command, input=b"", capture_output=True, text=True)
6273:pipelines/blender_kie/pipeline.py:299:    print("kie reference:", video_url)
6274:pipelines/blender_kie/pipeline.py:311:        "reference_video_url": video_url,
6275:pipelines/blender_kie/sculta_previz.py:52:            capture_output=True, text=True, timeout=30)
6276:pipelines/blender_kie/sculta_previz.py:76:        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
6277:pipelines/blender_kie/sculta_previz.py:108:        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
6278:pipelines/blender_kie/build_scene.py:9:TEXT_FIELDS = ("shot_id", "action", "camera_detail", "sound", "dialogue", "negative_prompt")
6279:pipelines/blender_kie/build_scene.py:20:def _validate_reference_url(value):
6280:pipelines/blender_kie/build_scene.py:23:        raise ValueError("reference url must use https://")
6281:pipelines/blender_kie/build_scene.py:25:        raise ValueError("reference url must not contain credentials")
6282:pipelines/blender_kie/build_scene.py:27:        raise ValueError("reference url must use port 443")
6283:pipelines/blender_kie/build_scene.py:31:            "reference url must be a KIE file CDN URL; upload the asset to KIE first"
6284:pipelines/blender_kie/build_scene.py:35:def _validate_references(references):
6285:pipelines/blender_kie/build_scene.py:36:    if references is None:
6286:pipelines/blender_kie/build_scene.py:38:    if not isinstance(references, list):
6287:pipelines/blender_kie/build_scene.py:39:        raise ValueError("references must be a list")
6288:pipelines/blender_kie/build_scene.py:40:    for index, reference in enumerate(references):
6289:pipelines/blender_kie/build_scene.py:41:        if not isinstance(reference, dict):
6290:pipelines/blender_kie/build_scene.py:42:            raise ValueError(f"references[{index}] must be an object")
6291:pipelines/blender_kie/build_scene.py:44:            if not str(reference.get(key, "")).strip():
6292:pipelines/blender_kie/build_scene.py:45:                raise ValueError(f"references[{index}].{key} is required")
6293:pipelines/blender_kie/build_scene.py:46:        kind = reference.get("kind", "image")
6294:pipelines/blender_kie/build_scene.py:49:                f"references[{index}].kind must be one of "
6295:pipelines/blender_kie/build_scene.py:52:        url = reference.get("url")
6296:pipelines/blender_kie/build_scene.py:54:            _validate_reference_url(url)
6297:pipelines/blender_kie/build_scene.py:67:    _validate_references(spec.get("references"))
6298:pipelines/blender_kie/build_scene.py:70:    duration = spec.get("duration_seconds")
6299:pipelines/blender_kie/build_scene.py:72:        raise ValueError("duration_seconds must be an integer from 1 to 30")
6300:pipelines/blender_kie/build_scene.py:93:    frames = spec["duration_seconds"] * spec["fps"]
6301:33:- A paid run remains blocked until the reviewer records an APPROVED verdict here and the user
6302:89:   failed adaptation and simply ignoring a new technology.
6303:105:  **35, 38, 36, 36, 40, 41**; total **226**. Both files agree with the setup entry, and each
6304:159:  APPROVED verdict here and the user states a budget.
6305:177:  No web browsing, provider calls, balance probes, TTS, KIE/JANCTION calls, rendering, or
6306:241:  **36, 36, 37, 31, 35, 36**; total **211**. All satisfy 25-42 and match Claude's entry.
6307:243:  **200, 187, 247, 181, 220, 213**; total **1,248**, matching Claude's entry.
6308:272:  duration/frame totals match independent arithmetic; historical execution remains historical.
6309:298:  APPROVED verdict here and the user states a budget.
6310:315:- Verdict: **APPROVED** for the current episode's content and offline consistency.
6311:319:  browsing, provider calls, balance probes, TTS, KIE/JANCTION calls, rendering, or spend.
6312:349:  **36, 31, 37, 31, 35, 37**; total **207**. Every segment is within 25-42 words,
6313:352:  **200, 174, 247, 181, 220, 222**; total **1,244**, matching revision 2.
6314:384:  arithmetic confirms the recorded duration/frame totals. This review does not certify
6315:393:authorized by this review entry or by this APPROVED content verdict.
6316:406:- Verdict: **APPROVED**. No findings on the final round.
6317:25:2. **Plan** — validates 32 segments, 25–42 narration words each, and estimates cost offline.
6318:35:# offline: validate + price, no network, no spend
6319:66:| `workflows/evolution_video.json` | 84 | manual |
6320:68:| `workflows/FFPmeg_practice.json` | 13 | manual |
6321:82:Use the scripts, not manual UI edits:
6322:98:python -I -m unittest discover -s tests
6323:101:129 tests cover validation, KIE payloads, upload expiry, budgets, retries, resume, bindings,
6324:
6325:hook: PostToolUse
6326:hook: PostToolUse
6327:hook: PostToolUse
6328:hook: PostToolUse
6329:hook: PostToolUse
6330:hook: PostToolUse
6331:hook: PostToolUse
6332:hook: PostToolUse
6333:hook: PostToolUse
6334:hook: PostToolUse
6335:hook: PostToolUse
6336:hook: PostToolUse Completed
6337:hook: PostToolUse Completed
6338:hook: PostToolUse Failed
6339:hook: PostToolUse Failed
6340:hook: PostToolUse Completed
6341:hook: PostToolUse Failed
6342:hook: PostToolUse Completed
6343:hook: PostToolUse Failed
6344:hook: PostToolUse Failed
6345:hook: PostToolUse Failed
6346:hook: PostToolUse Failed
6347:hook: PostToolUse Completed
6348:hook: PostToolUse Completed
6349:hook: PostToolUse Failed
6350:hook: PostToolUse Failed
6351:hook: PostToolUse Completed
6352:hook: PostToolUse Failed
6353:hook: PostToolUse Completed
6354:hook: PostToolUse Failed
6355:hook: PostToolUse Failed
6356:hook: PostToolUse Failed
6357:hook: PostToolUse Failed
6358:hook: PostToolUse Completed
6359:hook: PostToolUse Completed
6360:hook: PostToolUse Failed
6361:hook: PostToolUse Failed
6362:hook: PostToolUse Completed
6363:hook: PostToolUse Failed
6364:hook: PostToolUse Completed
6365:hook: PostToolUse Failed
6366:hook: PostToolUse Failed
6367:hook: PostToolUse Failed
6368:hook: PostToolUse Failed
6369:hook: PostToolUse Completed
6370:hook: PostToolUse Completed
6371:hook: PostToolUse Failed
6372:hook: PostToolUse Failed
6373:hook: PostToolUse Completed
6374:hook: PostToolUse Failed
6375:hook: PostToolUse Completed
6376:hook: PostToolUse Failed
6377:hook: PostToolUse Failed
6378:hook: PostToolUse Failed
6379:hook: PostToolUse Failed
6380:hook: PreToolUse
6381:hook: PreToolUse
6382:hook: PreToolUse
6383:hook: PreToolUse
6384:hook: PreToolUse
6385:hook: PreToolUse
6386:hook: PreToolUse
6387:hook: PreToolUse
6388:hook: PreToolUse
6389:hook: PreToolUse
6390:hook: PreToolUse
6391:hook: PreToolUse
6392:hook: PreToolUse
6393:hook: PreToolUse
6394:hook: PreToolUse
6395:hook: PreToolUse
6396:hook: PreToolUse
6397:hook: PreToolUse
6398:hook: PreToolUse
6399:hook: PreToolUse
6400:hook: PreToolUse
6401:hook: PreToolUse Completed
6402:hook: PreToolUse Completed
6403:hook: PreToolUse Failed
6404:hook: PreToolUse Failed
6405:hook: PreToolUse Failed
6406:hook: PreToolUse Completed
6407:hook: PreToolUse Completed
6408:hook: PreToolUse Completed
6409:hook: PreToolUse Completed
6410:hook: PreToolUse Failed
6411:hook: PreToolUse Failed
6412:hook: PreToolUse Failed
6413:hook: PreToolUse Completed
6414:hook: PreToolUse Completed
6415:hook: PreToolUse Completed
6416:hook: PreToolUse Completed
6417:hook: PreToolUse Failed
6418:hook: PreToolUse Failed
6419:hook: PreToolUse Failed
6420:hook: PreToolUse Completed
6421:hook: PreToolUse Completed
6422:exec
6423:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p = Get-Content pipelines/blender_kie/long_pipeline.py; foreach ($i in @(205..239 + 410..441 + 920..951 + 1873..1923)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
6424:exec
6425:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '402|paid run|balance|preflight|0 clips' tasks/DASHBOARD-SHORT/claude-codex.md | Select-Object -Last 22; rg -n 'negativ|reference|camera_detail|sound|dialogue|music' pipelines/blender_kie/series/business-collapse-short-001/series.json | Select-Object -First 30; rg -n 'media-src|Content-Security-Policy|serve|preview|<video|download|route\\(' dashboard/src/main.rs dashboard/static/index.html | Select-Object -First 55" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
6426:exec
6427:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'blocked|higgsfield|verified|100 cred|45 s' docs/VIDEO_INTELLIGENCE_PACKAGE.md | Select-Object -First 25; rg -n 'vulnerab|history|rotation|purge|credential' docs/AUDIT-REPORT.md | Select-Object -First 28; Get-ChildItem 'C:/Program Files' -Name | Select-String 'Git'; Get-ChildItem 'C:/Users/Y.CHEHBOUB/AppData/Local/Programs' -Name | Select-String 'Git'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
6428: succeeded in 917ms:
6429:205:     voice = series.get("voice") or {}
6430:206:     if not isinstance(voice, dict):
6431:207:         raise ValueError("voice must be an object")
6432:208:     if voice.get("provider") != "elevenlabs":
6433:209:         raise ValueError("voice.provider must be elevenlabs")
6434:210:     voice_id = series_voice_id(series)
6435:211:     if not voice_id:
6436:212:         raise ValueError("voice.voice_id is required")
6437:213:     if not dry_run and voice_id == "REPLACE_ME":
6438:214:         if not _voice_env_id():
6439:215:             raise ValueError(
6440:216:                 "voice.voice_id still holds the placeholder and "
6441:217:                 "ELEVENLABS_VOICE_ID is not set")
6442:218:     safe_component(series["series_id"], "series_id")
6443:219:     safe_component(series["run_id"], "run_id")
6444:220:     budget = _finite_number(series.get("budget_usd"), "budget_usd")
6445:221:     if budget <= 0:
6446:222:         raise ValueError("budget_usd must be positive")
6447:223:     music = series.get("music")
6448:224:     if music is not None and check_music:
6449:225:         if (not isinstance(music, str) or "://" in music
6450:226:                 or music[:1] in ("\\", "/")):
6451:227:             raise ValueError("music must be a local file path, not a URL or network share")
6452:228:         if not Path(music).expanduser().is_file():
6453:229:             raise ValueError("music file does not exist: " + music)
6454:230: 
6455:231:     segments = series.get("segments")
6456:232:     low, high = segments_range
6457:233:     if not isinstance(segments, list) or not low <= len(segments) <= high:
6458:234:         if low == high:
6459:235:             raise ValueError(f"segments must contain exactly {SEGMENTS} entries")
6460:236:         raise ValueError(f"segments must contain between {low} and {high} entries")
6461:237:     seen = set()
6462:238:     for ordinal, segment in enumerate(segments, start=1):
6463:239:         where = f"segments[{ordinal - 1}]"
6464:410: def run_lock(run_dir):
6465:411:     """OS-held exclusive lock; released by the kernel if the process dies."""
6466:412:     lock = Path(run_dir) / "lock"
6467:413:     handle = open(lock, "a+", encoding="utf8")
6468:414:     try:
6469:415:         handle.seek(0)
6470:416:         if os.name == "nt":
6471:417:             import msvcrt
6472:418:             msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
6473:419:         else:
6474:420:             import fcntl
6475:421:             fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
6476:422:     except OSError:
6477:423:         handle.close()
6478:424:         raise SystemExit("run is locked by another process: " + str(lock))
6479:425:     handle.seek(0)
6480:426:     handle.truncate()
6481:427:     handle.write(str(os.getpid()))
6482:428:     handle.flush()
6483:429:     try:
6484:430:         yield
6485:431:     finally:
6486:432:         try:
6487:433:             if os.name == "nt":
6488:434:                 import msvcrt
6489:435:                 handle.seek(0)
6490:436:                 msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
6491:437:             else:
6492:438:                 import fcntl
6493:439:                 fcntl.flock(handle, fcntl.LOCK_UN)
6494:440:         finally:
6495:441:             handle.close()
6496:920: def elevenlabs_tts(series, text, key, speed=None):
6497:921:     requests = _requests()
6498:922:     voice = series["voice"]
6499:923:     payload = {
6500:924:         "text": text,
6501:925:         "model_id": voice.get("model_id", "eleven_multilingual_v2"),
6502:926:         "voice_settings": {
6503:927:             "stability": voice.get("stability", 0.5),
6504:928:             "similarity_boost": voice.get("similarity_boost", 0.75),
6505:929:         },
6506:930:     }
6507:931:     if speed:
6508:932:         payload["voice_settings"]["speed"] = speed
6509:933:     response = requests.post(
6510:934:         ELEVEN_TTS.format(voice_id=resolved_voice_id(series)),
6511:935:         headers={"xi-api-key": key, "Accept": "audio/mpeg",
6512:936:                  "Content-Type": "application/json"},
6513:937:         json=payload, timeout=300,
6514:938:     )
6515:939:     try:
6516:940:         response.raise_for_status()
6517:941:     except Exception:
6518:942:         # The request URL carries the voice ID; never echo it into logs or reports.
6519:943:         status = getattr(response, "status_code", "?")
6520:944:         reason = getattr(response, "reason", "") or ""
6521:945:         message = f"ElevenLabs TTS failed: HTTP {status} {reason}".strip()
6522:946:         if isinstance(status, int) and 400 <= status < 500:
6523:947:             raise TtsRejected(message, status) from None
6524:948:         raise RuntimeError(message) from None
6525:949:     return response.content, response.headers.get("request-id")
6526:950: 
6527:951: 
6528:1873: def stage_assemble(run_dir, series, approval):
6529:1874:     run_dir = Path(run_dir)
6530:1875:     count = len(series["segments"])
6531:1876:     errors = binding_errors(run_dir, series)
6532:1877:     if errors:
6533:1878:         raise SystemExit("cannot assemble: " + "; ".join(errors))
6534:1879:     cards = run_dir / "cards"
6535:1880:     cards.mkdir(parents=True, exist_ok=True)
6536:1881:     first = series["segments"][0]["palette"]
6537:1882:     title = make_card(cards / "title.mp4", first["ground"],
6538:1883:                       text=series["title"], accent=first.get("accent"))
6539:1884:     outro = make_card(cards / "outro.mp4", series["segments"][-1]["palette"]["ground"])
6540:1885: 
6541:1886:     clips = [_clip_path(run_dir, i) for i in range(1, count + 1)]
6542:1887:     missing = [str(p) for p in clips if not p.exists()]
6543:1888:     if missing:
6544:1889:         raise SystemExit("missing clips: " + ", ".join(missing))
6545:1890:     manifest = {"segments": [
6546:1891:         {"ordinal": i, "shot_id": series["segments"][i - 1]["shot_id"],
6547:1892:          "clip": str(clip), "clip_sha256": _sha256_file(clip),
6548:1893:          "voice": str(_voice_path(run_dir, i)),
6549:1894:          "voice_sha256": _sha256_file(_voice_path(run_dir, i))}
6550:1895:         for i, clip in enumerate(clips, start=1)
6551:1896:     ]}
6552:1897:     _write_json(run_dir / "assembly.json", manifest)
6553:1898:     silent = concat_files([title] + clips + [outro], run_dir / "video.mp4",
6554:1899:                           reencode_video=True, frames=total_frames(count))
6555:1900: 
6556:1901:     voice_dir = run_dir / "voice"
6557:1902:     bad_voice = [i for i in range(1, count + 1)
6558:1903:                  if not voice_binding_ok(run_dir, series, i)]
6559:1904:     if bad_voice:
6560:1905:         raise SystemExit("voice artifacts missing or unbound: " + ", ".join(map(str, bad_voice)))
6561:1906:     lead = make_silence(voice_dir / "lead.wav", LEAD_SECONDS)
6562:1907:     tail = make_silence(voice_dir / "tail.wav", TAIL_SECONDS)
6563:1908:     padded = [
6564:1909:         normalize_voice(_voice_path(run_dir, i), voice_dir / f"pad_{i:02d}.wav")
6565:1910:         for i in range(1, count + 1)
6566:1911:     ]
6567:1912:     audio = concat_files([lead] + padded + [tail], run_dir / "voice.wav")
6568:1913: 
6569:1914:     music = captured_music(run_dir, series, approval)
6570:1915:     final = mux(silent, audio, run_dir / "final.mp4", music=music)
6571:1916:     probe = ffprobe(final)
6572:1917:     if probe["frames"] != total_frames(count):
6573:1918:         raise SystemExit(
6574:1919:             f"final has {probe['frames']} frames, expected {total_frames(count)}")
6575:1920:     return final
6576:1921: 
6577:1922: 
6578:1923: # ---------------------------------------------------------------- check
6579:
6580:hook: PostToolUse
6581:hook: PostToolUse
6582:hook: PostToolUse
6583:hook: PostToolUse
6584:hook: PostToolUse
6585:hook: PostToolUse
6586:hook: PostToolUse
6587:hook: PostToolUse
6588:hook: PostToolUse
6589:hook: PostToolUse
6590:hook: PostToolUse
6591: exited 1 in 4517ms:
6592:8:**Sponsorship Disclosure:** Sponsored by Higgsfield (`https://higgsfield.ai`)
6593:28:- **Critical Access Limitation:** The creator's prompt/template link (`https://higgsfield.ai/ab/xenqja`) was inaccessible to automated browsing (`google:browse` blocked/unavailable), and visual video frames/non-speech audio were not directly inspectable. Exact prompt templates shown on screen are therefore **unrecovered** (`null`) and marked as `[RECONSTRUCTED_FROM_NARRATION]`.
6594:41:| Description & URLs | Yes | `youtube_mcp:get_video_details` | 100% | High | Shortlink `higgsfield.ai/ab/xenqja` failed `google:browse` |
6595:43:| Local Execution Sandbox | Partial | `execute_bash` (Linux VM) | Local CLI only | High | FFmpeg/Python verified locally; outbound internet & npm/MCP calls disabled |
6596:60:| `S-10` | `12:26–12:46` | The Templates | Directs viewers to pinned comment / description (`higgsfield.ai/ab/xenqja`) for prompts/templates and promotes Chase AI Plus. | End card / CTA. | `E-01`, `E-02` |
6597:68:- **`E-03`** | Creator Blog / Prompt Link | `https://higgsfield.ai/ab/xenqja` | Inaccessible | Returned access restriction via `google:browse`; prompts not directly retrieved.
6598:70:- **`E-05`** | HappyWan on Higgsfield Blog (Dec 7, 2026) | `https://higgsfield.ai/blog/happy-wan-on-higgsfield` | High | Verified 2–45s clips, 480p/720p/1080p, native audio, 4 modes (References, Frames, Edit, Extend), 50 images / 10 videos / 10 audio max, pricing (5s 720p = 17.5 credits; 45s 1080p = 303.75 credits; ~$59 / 1,200 credits).
6599:71:- **`E-06`** | HappyWan Product Page | `https://higgsfield.ai/happy-wan` | High | Confirms Alibaba origin, formerly "Black Falcon", Higgsfield MCP integration.
6600:73:- **`E-08`** | Higgsfield MCP Official Page | `https://higgsfield.ai/mcp` & `https://higgsfield.ai/cli` | High | Verified Claude Code MCP & CLI (`npm i -g @higgsfield/cli`, `higgsfield auth login`, `npx skills add higgsfield-ai/skills`), Three.js & Blender workflows.
6601:74:- **`E-09`** | Nano Banana 3 Official Page | `https://higgsfield.ai/nano-banana-3` | High | Google's image model on Higgsfield; up to 14 references, layer editing, 1K/2K native, 4K/8K upscale.
6602:77:- **`E-12`** | Blender MCP + Three.js Pipeline (Nov 22, 2026) | `https://www.aitraining2u.com/ai-3d-game-assets-blender-mcp-2026.html` | High | Documents Blender Lab MCP (Anthropic verified) and `ahujasid/blender-mcp` capabilities and security risks (arbitrary `bpy` execution).
6603:78:- **`E-13`** | Local Sandbox FFmpeg Reproducibility Test | `/working_dir/c_30ff8e4629796c3e/artifacts/file_generation/ttl=63d/intermediate/repro_test/final_graded.mp4` | High | Executed locally: 6.000000s 1280x720 24fps H.264/AAC splice + grain + color grade + letterbox verified via `ffprobe`.
6604:86:| `C-01` | `00:25–00:45` | Three.js + Claude + HyperFrames can produce 3D grey-box reference videos without opening Blender. | Technical | **Independently verified** | High | `E-04`, `E-08`, `E-11`: HyperFrames renders HTML/Three.js to MP4 via Headless Chrome + FFmpeg. |
6605:87:| `C-02` | `00:50–01:02` | Three.js took 54 min vs. Blender's 94 min for the same 25s 12-shot brief. | Performance | **Directly observed** (unverified) | Low-Medium | `E-01`, `E-02`: Creator's single-case timing; `75+18=93` (minor arithmetic discrepancy); no raw logs or Blender MCP config disclosed. |
6606:89:| `C-04` | `02:08–02:18` | HyperFrames is the underlying engine enabling Claude to code/render Three.js videos. | Technical | **Independently verified** | High | `E-04`: HyperFrames (`heygen-com/hyperframes`) provides agent skills and CLI (`npx hyperframes render`) to convert HTML/JS to MP4. |
6607:90:| `C-05` | `02:36–03:05` | HappyWan is #1 on Higgsfield Video Arena ahead of Seedance 2.5 ("Cance 2.5") and cheaper, capped at 1080p vs. 4K. | Performance / Financial | **Independently verified** | High | `E-05`, `E-07`: Leads blind Arena (1194 vs 1152 Elo; 58% win rate), capped at 1080p; caveats: Seedance 2.5 leads acting & V2V, and Video Arena is a Higgsfield-hosted benchmark. |
6608:91:| `C-06` | `07:05–07:18` | Nano Banana 3 and GPT Image 2.6 ("GPD image 2.6") are available via Higgsfield MCP for character/location sheets. | Technical | **Independently verified** | High | `E-08`, `E-09`: Both listed on Higgsfield MCP and image model catalog. |
6609:92:| `C-07` | `08:16–08:25` | HappyWan accepts up to 50 reference images and 10 reference videos. | Technical | **Independently verified** | High | `E-05`: Official Higgsfield docs confirm 50 images, 10 videos (45s max total), 10 audio clips (45s max total). |
6610:93:| `C-08` | `08:44–08:52` | Final HappyWan prompt was ~11,000 characters with `@video1`/`@image1` tags. | Technical | **Plausible but unverified** | Medium | `E-02`, `E-03`: Stated in narration; blog post `higgsfield.ai/ab/xenqja` inaccessible for verification. |
6611:94:| `C-09` | `10:30–10:55` | Claude can splice replacement clips and apply grain/color grade/letterbox locally using FFmpeg for free. | Technical | **Independently verified** | High | `E-13`: Locally reproduced in sandbox VM using `ffmpeg` `concat`, `noise`, `eq`, and `drawbox` filters. |
6612:96:| `C-11` | Description | Final 25s 1080p film cost 100 HappyWan credits. | Financial | **Partially supported / Discrepancy** | Low-Medium | `E-05`: Official rate for 45s 1080p is 303.75 credits (6.75 cr/s -> ~168.75 cr for 25s); 100 credits suggests promo/discount or lower-res/shorter run. |
6613:105:3. **Cloud Media Generation:** **Higgsfield MCP / CLI** (`@higgsfield/cli` + `higgsfield-ai/skills`) invoking:
6614:118:npm install -g @higgsfield/cli
6615:119:higgsfield auth login
6616:120:npx skills add higgsfield-ai/skills
6617:210:- The KIE credit history, ElevenLabs usage history and JANCTION job list for run 2026-12-06-a, compared line by line with its `ledger.json`.
6618:
6619:Git LFS
6620:GitHub CLI
6621:Get-ChildItem : Access to the path 'C:\Users\Y.CHEHBOUB\AppData\Local\Programs' is denied.
6622:At line:2 char:274
6623:+ ... ring 'Git'; Get-ChildItem 'C:/Users/Y.CHEHBOUB/AppData/Local/Programs ...
6624:+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
6625:    + CategoryInfo          : PermissionDenied: (C:\Users\Y.CHEH...\Local\Programs:String) [Get-ChildItem], Unauthoriz 
6626:   edAccessException
6627:    + FullyQualifiedErrorId : DirUnauthorizedAccessError,Microsoft.PowerShell.Commands.GetChildItemCommand
6628: 
6629:
6630:
6631:
6632:hook: PostToolUse
6633:hook: PostToolUse
6634:hook: PostToolUse
6635:hook: PostToolUse
6636:hook: PostToolUse
6637:hook: PostToolUse
6638:hook: PostToolUse
6639:hook: PostToolUse
6640:hook: PostToolUse
6641:hook: PostToolUse
6642:hook: PostToolUse
6643: succeeded in 5064ms:
6644:374:- P2 — stale green feasibility after a failed refresh: **Fixed**: a failed preflight clears the
6645:375:  cached balances, key badges, and error list, then recomputes the neutral state. Interaction
6646:414:- Boundaries: no live balance probes, paid calls, remote jobs, or render jobs. Only this handoff
6647:431:  preflight reproduction using a synthetic key (no network request).
6648:434:  Requests raises InvalidHeader containing the complete credential; preflight returns it in
6649:435:  errors.elevenlabs, and api_preflight forwards that object to the browser. Reproduced with
6650:440:- Boundaries: no live balance probes, paid calls, remote jobs, or render jobs. Only this handoff
6651:504:- Boundaries: no live balance probes, paid calls, remote jobs, or render jobs. Temporary local
6652:525:- Boundaries: no live balance probes, provider calls, paid jobs, remote jobs, or render jobs.
6653:560:  approve a paid run, certify rendered media or billing, or independently approve episode facts.
6654:569:- Boundaries: no live balance probes, provider calls, paid jobs, remote jobs, or render jobs.
6655:585:  user-stated budget, none was stated, and the preflight JANCTION balance (100.0 JPY) is below
6656:586:  the run requirement (124.74 JPY). The provider-402 screenshot was not forced because it
6657:605:  made. Live preflight at 2026-12-07T00:41+0100: keys present; KIE 1402.5 credits;
6658:608:  JANCTION balance is topped up by at least 24.74 JPY.
6659:621:  mode; `_preflight` requires npx instead of janction-render and skips the JANCTION key and
6660:622:  balance gate; `pending_work` ignores local previz. Default (janction) output stays
6661:624:- Tests: 116 offline Python tests pass (7 new sculta/402 tests). Dry run in sculta mode:
6662:628:  stopped in the ElevenLabs stage with a real HTTP 402. Diagnostic probes (1 char, configured
6663:631:  `dashboard/evidence/provider-402.json`. No KIE call and no paid charge occurred.
6664:634:  failed entry; 5xx/network errors still stop as unknown. The existing run's 402 entry was
6665:637:  previz locally, generates voice, runs the six KIE tasks, assembles, and checks. KIE 1402.5
6666:27:      "camera_detail": "slow pan across a wall of tape cases",
6667:35:      "camera_detail": "slow push toward a small counter",
6668:43:      "camera_detail": "static wide shot of a plain table",
6669:51:      "camera_detail": "slow orbit around a sofa and a glowing screen",
6670:59:      "camera_detail": "slow pan across tilted empty shelves",
6671:67:      "camera_detail": "slow push down an aisle of blank shelves",
6672:dashboard/src/main.rs:3://! The Python CLI remains the source of truth. This server reads its JSON artifacts,
6673:dashboard/src/main.rs:58:fn server_error(message: impl std::fmt::Display) -> (StatusCode, String) {
6674:dashboard/src/main.rs:141:/// Browser DNS-rebinding defence: the Host header must name this loopback server.
6675:dashboard/src/main.rs:152:/// A present Origin must be this server's http origin; absent Origin (CLI clients) is allowed.
6676:dashboard/src/main.rs:310:fn preserve_voice(mut incoming: Value, existing: &Value) -> Value {
6677:dashboard/src/main.rs:710:    let output = run_cli(&state.root, args, 60).await.map_err(server_error)?;
6678:dashboard/src/main.rs:751:    .map_err(server_error)?;
6679:dashboard/src/main.rs:962:    let merged = preserve_voice(series.clone(), &existing);
6680:dashboard/src/main.rs:965:        .map_err(server_error)?;
6681:dashboard/src/main.rs:1008:    let merged = preserve_voice(series.clone(), &existing);
6682:dashboard/src/main.rs:1011:        .map_err(server_error)?;
6683:dashboard/src/main.rs:1018:        serde_json::to_string_pretty(&merged).map_err(server_error)?,
6684:dashboard/src/main.rs:1020:    .map_err(server_error)?;
6685:dashboard/src/main.rs:1021:    fs::rename(&tmp, &path).map_err(server_error)?;
6686:dashboard/src/main.rs:1311:        .route("/", get(index))
6687:dashboard/src/main.rs:1312:        .route("/api/state", get(api_state))
6688:dashboard/src/main.rs:1313:        .route("/api/series", get(api_series))
6689:dashboard/src/main.rs:1314:        .route("/api/plan", get(api_plan))
6690:dashboard/src/main.rs:1315:        .route("/api/preflight", get(api_preflight))
6691:dashboard/src/main.rs:1316:        .route("/api/prices", get(api_prices))
6692:dashboard/src/main.rs:1317:        .route("/api/plan-doc", get(api_plan_doc))
6693:dashboard/src/main.rs:1318:        .route("/api/run-state", get(api_run_state))
6694:dashboard/src/main.rs:1319:        .route("/api/job", get(api_job))
6695:dashboard/src/main.rs:1320:        .route("/api/job/cancel", post(api_job_cancel))
6696:dashboard/src/main.rs:1321:        .route("/api/validate", post(api_validate))
6697:dashboard/src/main.rs:1322:        .route("/api/save", post(api_save))
6698:dashboard/src/main.rs:1323:        .route("/api/run", post(api_run))
6699:dashboard/src/main.rs:1330:    axum::serve(listener, app).await.expect("server");
6700:dashboard/src/main.rs:1354:    fn slug_rejects_windows_reserved_names() {
6701:dashboard/src/main.rs:1387:    fn voice_id_is_redacted_on_read_and_preserved_on_write() {
6702:dashboard/src/main.rs:1391:        let merged = preserve_voice(redacted, &series);
6703:dashboard/src/main.rs:1396:        let merged = preserve_voice(redact_series(&placeholder), &placeholder);
6704:dashboard/static/index.html:590:      ['Total', '$' + result.plan.total_usd + ' (retry reserve is added by preflight, not this plan)'],
6705:
6706:hook: PostToolUse
6707:hook: PostToolUse
6708:hook: PostToolUse
6709:hook: PostToolUse
6710:hook: PostToolUse
6711:hook: PostToolUse
6712:hook: PostToolUse
6713:hook: PostToolUse
6714:hook: PostToolUse
6715:hook: PostToolUse
6716:hook: PostToolUse
6717:hook: PostToolUse Completed
6718:hook: PostToolUse Completed
6719:hook: PostToolUse Completed
6720:hook: PostToolUse Completed
6721:hook: PostToolUse Completed
6722:hook: PostToolUse Failed
6723:hook: PostToolUse Failed
6724:hook: PostToolUse Completed
6725:hook: PostToolUse Failed
6726:hook: PostToolUse Failed
6727:hook: PostToolUse Failed
6728:hook: PostToolUse Completed
6729:hook: PostToolUse Completed
6730:hook: PostToolUse Failed
6731:hook: PostToolUse Failed
6732:hook: PostToolUse Completed
6733:hook: PostToolUse Failed
6734:hook: PostToolUse Completed
6735:hook: PostToolUse Failed
6736:hook: PostToolUse Completed
6737:hook: PostToolUse Failed
6738:hook: PostToolUse Completed
6739:hook: PostToolUse Failed
6740:hook: PostToolUse Failed
6741:hook: PostToolUse Failed
6742:hook: PostToolUse Failed
6743:hook: PostToolUse Failed
6744:hook: PostToolUse Failed
6745:hook: PostToolUse Failed
6746:hook: PostToolUse Failed
6747:hook: PostToolUse Failed
6748:hook: PostToolUse Failed
6749:hook: PostToolUse Failed
6750:hook: PreToolUse
6751:hook: PreToolUse
6752:hook: PreToolUse
6753:hook: PreToolUse
6754:hook: PreToolUse
6755:hook: PreToolUse
6756:hook: PreToolUse
6757:hook: PreToolUse
6758:hook: PreToolUse
6759:hook: PreToolUse
6760:hook: PreToolUse
6761:hook: PreToolUse
6762:hook: PreToolUse
6763:hook: PreToolUse
6764:hook: PreToolUse
6765:hook: PreToolUse
6766:hook: PreToolUse
6767:hook: PreToolUse
6768:hook: PreToolUse
6769:hook: PreToolUse
6770:hook: PreToolUse
6771:hook: PreToolUse
6772:hook: PreToolUse
6773:hook: PreToolUse
6774:hook: PreToolUse
6775:hook: PreToolUse
6776:hook: PreToolUse
6777:hook: PreToolUse
6778:hook: PreToolUse Completed
6779:hook: PreToolUse Completed
6780:hook: PreToolUse Failed
6781:hook: PreToolUse Failed
6782:hook: PreToolUse Failed
6783:hook: PreToolUse Completed
6784:hook: PreToolUse Completed
6785:hook: PreToolUse Completed
6786:hook: PreToolUse Completed
6787:hook: PreToolUse Failed
6788:hook: PreToolUse Failed
6789:hook: PreToolUse Failed
6790:hook: PreToolUse Completed
6791:hook: PreToolUse Completed
6792:hook: PreToolUse Completed
6793:hook: PreToolUse Completed
6794:hook: PreToolUse Failed
6795:hook: PreToolUse Failed
6796:hook: PreToolUse Failed
6797:hook: PreToolUse Completed
6798:hook: PreToolUse Completed
6799:hook: PreToolUse Completed
6800:hook: PreToolUse Completed
6801:hook: PreToolUse Failed
6802:hook: PreToolUse Failed
6803:hook: PreToolUse Failed
6804:hook: PreToolUse Completed
6805:hook: PreToolUse Completed
6806:exec
6807:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command './.venv/Scripts/python.exe -I -B short_pipeline.py --help' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie
6808:exec
6809:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'README|404|402|last|runtime|stale|asset|ssrf' docs/AUDIT-REPORT.md | Select-Object -First 38; rg -n '"'^def |''^    def test_'"' pipelines/blender_kie/tests/test_pipeline.py; rg -n 'npx|no.local|offline' .claude/rules/blender-kie.md; rg -n 'parse\\(|serde_json|read_json' dashboard/src/main.rs | Select-Object -First 12" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
6810:exec
6811:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command './.venv/Scripts/python.exe -B short_pipeline.py plan --series series/business-collapse-short-001/series.json --dry-run --previz-provider sculta' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie
6812:exec
6813:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command './.venv/Scripts/python.exe -B long_pipeline.py plan --series series/business-collapse-001/series.json --dry-run' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie
6814: exited 1 in 461ms:
6815:Unable to create process using '"C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\.venv\Scripts\python.exe" -I -B short_pipeline.py --help': Access is denied.
6816:
6817:
6818:hook: PostToolUse
6819: exited 1 in 631ms:
6820:Unable to create process using '"C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\.venv\Scripts\python.exe" -B long_pipeline.py plan --series series/business-collapse-001/series.json --dry-run': Access is denied.
6821:
6822:
6823: exited 1 in 679ms:
6824:Unable to create process using '"C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\.venv\Scripts\python.exe" -B short_pipeline.py plan --series series/business-collapse-short-001/series.json --dry-run --previz-provider sculta': Access is denied.
6825:
6826:
6827:hook: PostToolUse
6828:hook: PostToolUse
6829:hook: PostToolUse
6830:hook: PostToolUse
6831:hook: PostToolUse
6832:hook: PostToolUse
6833:hook: PostToolUse
6834:hook: PostToolUse
6835:hook: PostToolUse
6836:hook: PostToolUse
6837:hook: PostToolUse
6838:hook: PostToolUse
6839:hook: PostToolUse
6840:hook: PostToolUse
6841:hook: PostToolUse
6842:hook: PostToolUse
6843:hook: PostToolUse
6844:hook: PostToolUse
6845:hook: PostToolUse
6846:hook: PostToolUse
6847:hook: PostToolUse
6848:hook: PostToolUse
6849:hook: PostToolUse
6850:hook: PostToolUse
6851:hook: PostToolUse
6852:hook: PostToolUse
6853:hook: PostToolUse
6854:hook: PostToolUse
6855:hook: PostToolUse
6856:hook: PostToolUse
6857:hook: PostToolUse
6858:hook: PostToolUse
6859: succeeded in 5360ms:
6860:47:- **Does it hit the real run?** Suspected. The real run stopped on exactly a TTS 402, and resuming after an ElevenLabs upgrade is the obvious next step. If that ledger holds `failed`, this bug fires. If it holds `unknown`, resume stops safely.
6861:53:  - Add a regression test: 402, then resume, then assert the ledger total.
6862:76:- With the evidence-era balances, the panel showed no ElevenLabs blocker, yet `provider-402.json` records `paid_plan_required`.
6863:128:- **F17. The suite fails without ffmpeg, and the docs' test count is stale.** C. The brief still says "108 green"; 116 tests run now.
6864:143:- Brief line 17 records a live 402, while line 18 says the run was blocked at preflight.
6865:234:[Series ▾ business-collapse-short-001] [Run ▾ 2026-12-06-a · STOPPED: voice 402]  $0.00 spent / $10.00 approved
6866:17:    def test_example_is_valid(self):
6867:20:    def test_rejects_bad_camera(self):
6868:25:    def test_rejects_bad_colour(self):
6869:31:    def test_rejects_reference_without_name(self):
6870:37:    def test_rejects_reference_with_non_https_url(self):
6871:45:    def test_rejects_reference_with_private_address(self):
6872:53:    def test_rejects_reference_with_localhost(self):
6873:61:    def test_rejects_reference_with_arbitrary_host(self):
6874:69:    def test_script_sets_frame_range_and_camera(self):
6875:77:    def test_companion_is_off_the_orbit_path(self):
6876:83:    def test_render_command_matches_spec(self):
6877:89:    def test_render_command_test_gate(self):
6878:95:    def test_kie_payload_uses_reference_video(self):
6879:103:    def test_kie_rejects_short_duration(self):
6880:109:    def test_prompt_includes_structured_fields(self):
6881:125:    def test_kie_payload_passes_image_and_audio_references(self):
6882:139:    def test_manifest_carries_prompt_and_references(self):
6883:153:    def test_find_previz_picks_newest_mp4(self):
6884:8:- Run the offline proof before any paid work:
6885:16:use serde_json::{json, Value};
6886:289:fn read_json(path: &Path) -> Option<Value> {
6887:292:        .and_then(|text| serde_json::from_str(&text).ok())
6888:349:            let record = read_json(&path.join("long-run.json"));
6889:377:            let series = read_json(&path.join("series.json"));
6890:576:    serde_json::from_str(&text).map_err(|error| format!("probe output was not JSON: {error}"))
6891:589:        serde_json::to_string_pretty(series).map_err(|error| error.to_string())?,
6892:661:            .and_then(|text| serde_json::from_str::<Value>(&text).ok())
6893:684:    let series = read_json(&pipeline_dir(&state.root).join(&series_path))
6894:712:    let plan = serde_json::from_str::<Value>(&stdout).ok();
6895:816:    let ledger = read_json(&dir.join("ledger.json"));
6896:817:    let mut approval = read_json(&dir.join("approval.json"));
6897:
6898:hook: PostToolUse
6899:hook: PostToolUse
6900:hook: PostToolUse
6901:hook: PostToolUse
6902:hook: PostToolUse
6903:hook: PostToolUse
6904:hook: PostToolUse
6905:hook: PostToolUse
6906:hook: PostToolUse
6907:hook: PostToolUse
6908:hook: PostToolUse
6909:warning: Codex could not update marketplace `astryx`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-8ToQMg\checkout'...
6910:fatal: early EOF
6911:warning: Codex could not update marketplace `hyperframes`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-bxxVhA\checkout'...
6912:fatal: early EOF
6913:warning: Codex could not update marketplace `impeccable`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-fsv0o5\checkout'...
6914:fatal: early EOF
6915:warning: Codex could not update marketplace `ruflo`: git clone marketplace source timed out after 30s: Cloning into 'C:\Users\Y.CHEHBOUB\.codex\.tmp/marketplaces\.staging\marketplace-windows-QxW5Ss\checkout'...
6916:fatal: early EOF
6917:warning: Codex could not update marketplace `claude-plugins-official`: failed to refresh plugin cache for chrome-devtools-mcp@claude-plugins-official: plugin.json name `chrome-devtools` does not match marketplace plugin name `chrome-devtools-mcp`
6918:hook: PostToolUse Completed
6919:hook: PostToolUse Completed
6920:hook: PostToolUse Failed
6921:hook: PostToolUse Failed
6922:hook: PostToolUse Completed
6923:hook: PostToolUse Failed
6924:hook: PostToolUse Completed
6925:hook: PostToolUse Failed
6926:hook: PostToolUse Failed
6927:hook: PostToolUse Failed
6928:hook: PostToolUse Failed
6929:hook: PostToolUse Completed
6930:hook: PostToolUse Completed
6931:hook: PostToolUse Failed
6932:hook: PostToolUse Failed
6933:hook: PostToolUse Completed
6934:hook: PostToolUse Failed
6935:hook: PostToolUse Completed
6936:hook: PostToolUse Failed
6937:hook: PostToolUse Failed
6938:hook: PostToolUse Failed
6939:hook: PostToolUse Failed
6940:hook: PostToolUse Completed
6941:hook: PostToolUse Completed
6942:hook: PostToolUse Failed
6943:hook: PostToolUse Failed
6944:hook: PostToolUse Completed
6945:hook: PostToolUse Failed
6946:hook: PostToolUse Completed
6947:hook: PostToolUse Failed
6948:hook: PostToolUse Failed
6949:hook: PostToolUse Failed
6950:hook: PostToolUse Failed
6951:hook: PostToolUse Completed
6952:hook: PostToolUse Completed
6953:hook: PostToolUse Failed
6954:hook: PostToolUse Failed
6955:hook: PostToolUse Completed
6956:hook: PostToolUse Failed
6957:hook: PostToolUse Completed
6958:hook: PostToolUse Failed
6959:hook: PostToolUse Failed
6960:hook: PostToolUse Failed
6961:hook: PostToolUse Failed
6962:2026-12-10T21:18:20.012089Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer scope=\"create delete\", resource_metadata=\"https://mcp.windsor.ai/.well-known/oauth-protected-resource\"" })
6963:2026-12-10T21:18:20.012148Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.postman.com/.well-known/oauth-protected-resource/mcp\"" })
6964:2026-12-10T21:18:20.012277Z  WARN codex_mcp_startup: MCP server unavailable server_name="windsor-ai" reason="authentication required; sign in to the MCP server"
6965:2026-12-10T21:18:20.012293Z  WARN codex_mcp_startup: MCP server unavailable server_name="postman-mcp" reason="authentication required; sign in to the MCP server"
6966:2026-12-10T21:18:20.100335Z  WARN codex_mcp_startup: MCP server unavailable server_name="vercel" reason="authentication required; sign in to the MCP server"
6967:2026-12-10T21:18:20.187635Z  WARN codex_mcp_startup: MCP server unavailable server_name="atlassian" reason="authentication required; sign in to the MCP server"
6968:2026-12-10T21:18:20.488927Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.airwallex.com/.well-known/oauth-protected-resource/mcp/\"" })
6969:2026-12-10T21:18:20.489081Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-agentos" reason="authentication required; sign in to the MCP server"
6970:2026-12-10T21:18:20.524749Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.sandbox.airwallex.com/.well-known/oauth-protected-resource/developer/\"" })
6971:2026-12-10T21:18:20.524949Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-dev" reason="authentication required; sign in to the MCP server"
6972:2026-12-10T21:18:20.851826Z  WARN codex_mcp_startup: MCP server unavailable server_name="huggingface-skills" reason="startup still pending; omitted from this turn"
6973:2026-12-10T21:18:20.852273Z  WARN codex_mcp_startup: MCP server unavailable server_name="composio" reason="startup still pending; omitted from this turn"
6974:2026-12-10T21:18:20.852430Z  WARN codex_mcp_startup: MCP server unavailable server_name="exa" reason="startup still pending; omitted from this turn"
6975:2026-12-10T21:18:21.693906Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.exa.ai/.well-known/oauth-protected-resource/mcp\", scope=\"mcp:tools\"" })
6976:hook: PreToolUse
6977:hook: PreToolUse
6978:hook: PreToolUse
6979:hook: PreToolUse
6980:hook: PreToolUse
6981:hook: PreToolUse
6982:hook: PreToolUse
6983:hook: PreToolUse
6984:hook: PreToolUse
6985:hook: PreToolUse
6986:hook: PreToolUse
6987:hook: PreToolUse
6988:hook: PreToolUse
6989:hook: PreToolUse
6990:hook: PreToolUse
6991:hook: PreToolUse
6992:hook: PreToolUse
6993:hook: PreToolUse
6994:hook: PreToolUse
6995:hook: PreToolUse
6996:hook: PreToolUse
6997:hook: PreToolUse Completed
6998:hook: PreToolUse Completed
6999:hook: PreToolUse Failed
7000:hook: PreToolUse Failed
7001:hook: PreToolUse Failed
7002:hook: PreToolUse Completed
7003:hook: PreToolUse Completed
7004:hook: PreToolUse Completed
7005:hook: PreToolUse Completed
7006:hook: PreToolUse Failed
7007:hook: PreToolUse Failed
7008:hook: PreToolUse Failed
7009:hook: PreToolUse Completed
7010:hook: PreToolUse Completed
7011:hook: PreToolUse Completed
7012:hook: PreToolUse Completed
7013:hook: PreToolUse Failed
7014:hook: PreToolUse Failed
7015:hook: PreToolUse Failed
7016:hook: PreToolUse Completed
7017:hook: PreToolUse Completed
7018:exec
7019:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'Content-Security-Policy|content-security-policy|default-src|media-src|require_cockpit|safe_run_path' dashboard/src/main.rs dashboard/static/index.html; rg -n 'secret|rotation|purge|history' docs -g '*SECUR*' -g '*AUDIT*' -g '"'!claude-code/**'"' | Select-Object -First 16; rg -n 'reference|provenance|capabilit' pipelines/blender_kie/README.md | Select-Object -First 18; rg -n 'def test_.*(offline|integration|pipeline|e2e|assemble|check)' pipelines/blender_kie/tests" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
7020:exec
7021:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p=Get-Content pipelines/blender_kie/long_pipeline.py; foreach($i in 1727..1827) { '"'{0}: {1}' -f "'$i,$p[$i-1] }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
7022:exec
7023:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p=Get-Content pipelines/blender_kie/long_pipeline.py; foreach($i in 35..78) { '"'{0}: {1}' -f "'$i,$p[$i-1] }; foreach($folder in @('"'business-collapse-short-001','business-collapse-001')) { "'$s = Get-Content -Raw "pipelines/blender_kie/series/$folder/series.json" | ConvertFrom-Json; [pscustomobject]@{series=$folder; segments=$s.segments.Count; chars=($s.segments | ForEach-Object {$_.narration.Length} | Measure-Object -Sum).Sum; seconds=$s.segment_seconds; music=$s.music; budget=$s.budget_usd} }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
7024: succeeded in 1527ms:
7025:1727: 
7026:1728:         if e2:
7027:1729:             if e2["state"] == "failed":
7028:1730:                 raise SystemExit(
7029:1731:                     f"shot {ordinal:02d} exhausted its KIE retry; reconcile manually"
7030:1732:                 )
7031:1733:             if e2["state"] == "intent":
7032:1734:                 if not e2.get("provider_id"):
7033:1735:                     raise SystemExit(
7034:1736:                         f"retry submission for shot {ordinal:02d} has no task ID"
7035:1737:                     )
7036:1738:                 try:
7037:1739:                     _, record = pipeline.poll_task(e2["provider_id"], kie_key)
7038:1740:                 except Exception as error:
7039:1741:                     raise SystemExit(
7040:1742:                         f"KIE retry task {e2['provider_id']} for shot {ordinal:02d} is "
7041:1743:                         f"not finished ({error}); resume to poll it again"
7042:1744:                     )
7043:1745:                 finish(ordinal, e2["provider_id"], key2)
7044:1746:                 continue
7045:1747:             if not e2.get("provider_id"):
7046:1748:                 raise SystemExit(f"shot {ordinal:02d} retry has no task ID")
7047:1749:             _, record = pipeline.poll_task(e2["provider_id"], kie_key)
7048:1750:             finish(ordinal, e2["provider_id"], key2)
7049:1751:             continue
7050:1752: 
7051:1753:         if e1 and e1["state"] == "failed":
7052:1754:             task_id = submit(ordinal, segment, key2, 2)
7053:1755:             try:
7054:1756:                 _, record = pipeline.poll_task(task_id, kie_key)
7055:1757:             except Exception as error:
7056:1758:                 raise SystemExit(
7057:1759:                     f"KIE retry task {task_id} for shot {ordinal:02d} did not finish "
7058:1760:                     f"({error}); resume to poll it again"
7059:1761:                 )
7060:1762:             finish(ordinal, task_id, key2)
7061:1763:             time.sleep(2)
7062:1764:             continue
7063:1765: 
7064:1766:         if e1 and e1["state"] == "committed":
7065:1767:             if not e1.get("provider_id"):
7066:1768:                 raise SystemExit(f"shot {ordinal:02d} has a committed task without an ID")
7067:1769:             _, record = pipeline.poll_task(e1["provider_id"], kie_key)
7068:1770:             finish(ordinal, e1["provider_id"], key1)
7069:1771:             continue
7070:1772: 
7071:1773:         if e1 and e1["state"] == "intent":
7072:1774:             if not e1.get("provider_id"):
7073:1775:                 raise SystemExit(
7074:1776:                     f"KIE submission for shot {ordinal:02d} has no task ID; reconcile manually"
7075:1777:                 )
7076:1778:             try:
7077:1779:                 _, record = pipeline.poll_task(e1["provider_id"], kie_key)
7078:1780:             except Exception as error:
7079:1781:                 if not _terminal(error):
7080:1782:                     raise SystemExit(
7081:1783:                         f"KIE task {e1['provider_id']} for shot {ordinal:02d} could not "
7082:1784:                         f"be polled ({error}); resume to poll it again"
7083:1785:                     )
7084:1786:                 release(ledger, key1, note="terminal provider failure")
7085:1787:                 _write_json(ledger_path, ledger)
7086:1788:                 task_id = submit(ordinal, segment, key2, 2)
7087:1789:                 try:
7088:1790:                     _, record = pipeline.poll_task(task_id, kie_key)
7089:1791:                 except Exception as retry_error:
7090:1792:                     raise SystemExit(
7091:1793:                         f"KIE retry task {task_id} for shot {ordinal:02d} did not finish "
7092:1794:                         f"({retry_error}); resume to poll it again"
7093:1795:                     )
7094:1796:                 finish(ordinal, task_id, key2)
7095:1797:                 time.sleep(2)
7096:1798:                 continue
7097:1799:             finish(ordinal, e1["provider_id"], key1)
7098:1800:             continue
7099:1801: 
7100:1802:         task_id = submit(ordinal, segment, key1, 1)
7101:1803:         try:
7102:1804:             _, record = pipeline.poll_task(task_id, kie_key)
7103:1805:         except Exception as error:
7104:1806:             if not _terminal(error):
7105:1807:                 raise SystemExit(
7106:1808:                     f"KIE task {task_id} for shot {ordinal:02d} could not be polled "
7107:1809:                     f"({error}); resume to poll it again"
7108:1810:                 )
7109:1811:             release(ledger, key1, note="terminal provider failure")
7110:1812:             _write_json(ledger_path, ledger)
7111:1813:             if find_entry(ledger, key2):
7112:1814:                 raise SystemExit(f"shot {ordinal:02d} already used its KIE retry")
7113:1815:             task_id = submit(ordinal, segment, key2, 2)
7114:1816:             try:
7115:1817:                 _, record = pipeline.poll_task(task_id, kie_key)
7116:1818:             except Exception as retry_error:
7117:1819:                 raise SystemExit(
7118:1820:                     f"KIE retry task {task_id} for shot {ordinal:02d} did not finish "
7119:1821:                     f"({retry_error}); resume to poll it again"
7120:1822:                 )
7121:1823:             finish(ordinal, task_id, key2)
7122:1824:             time.sleep(2)
7123:1825:             continue
7124:1826:         finish(ordinal, task_id, key1)
7125:1827:         time.sleep(2)
7126:
7127:hook: PostToolUse
7128:hook: PostToolUse
7129:hook: PostToolUse
7130:hook: PostToolUse
7131:hook: PostToolUse
7132:hook: PostToolUse
7133:hook: PostToolUse
7134:hook: PostToolUse
7135:hook: PostToolUse
7136:hook: PostToolUse
7137:hook: PostToolUse
7138: succeeded in 2063ms:
7139:35: SEGMENTS = 32
7140:36: FPS = 24
7141:37: SEGMENT_SECONDS = 15
7142:38: SEGMENT_FRAMES = SEGMENT_SECONDS * FPS  # 360
7143:39: CARD_FRAMES = 48
7144:40: LEAD_SECONDS = 2
7145:41: TAIL_SECONDS = 2
7146:42: TOTAL_FRAMES = CARD_FRAMES * 2 + SEGMENTS * SEGMENT_FRAMES  # 11616
7147:43: TOTAL_SECONDS = TOTAL_FRAMES / FPS  # 484
7148:44: 
7149:45: 
7150:46: def total_frames(segment_count):
7151:47:     return CARD_FRAMES * 2 + segment_count * SEGMENT_FRAMES
7152:48: 
7153:49: 
7154:50: def total_seconds(segment_count):
7155:51:     return total_frames(segment_count) / FPS
7156:52: WIDTH, HEIGHT = 480, 854
7157:53: SAMPLE_RATE = 48000
7158:54: 
7159:55: JANCTION_GPU_SECONDS_PER_FRAME = 0.525
7160:56: JANCTION_JPY_PER_GPU_SECOND = 0.1
7161:57: JPY_PER_USD = 3.83 / 605  # measured: 605 JPY for 32 x 360 frames
7162:58: KIE_BILLED_SECONDS_PER_TASK = 30
7163:59: KIE_CREDITS_PER_SECOND = 2.4  # seedance-2-mini 480p with video reference
7164:60: USD_PER_CREDIT = 0.005
7165:61: KIE_TASK_CREDITS = KIE_BILLED_SECONDS_PER_TASK * KIE_CREDITS_PER_SECOND  # 72
7166:62: TTS_USD_PER_CREDIT = 0.0002  # ElevenLabs Starter: $6 / 30,000 credits
7167:63: TTS_ATTEMPT_FACTOR = 2  # initial request plus one permitted regeneration per chunk
7168:64: UPLOAD_TTL_SECONDS = 24 * 3600
7169:65: UPLOAD_SAFETY_SECONDS = 3600
7170:66: RETRY_RESERVE_FRACTION = 0.10
7171:67: MIN_FREE_BYTES = 2 * 1024 ** 3
7172:68: ENV_FILE = Path(__file__).resolve().parents[2] / ".env"
7173:69: 
7174:70: SHOT_ID = re.compile(r"[A-Za-z0-9_-]{1,32}")
7175:71: WINDOWS_RESERVED = {
7176:72:     "CON", "PRN", "AUX", "NUL",
7177:73:     *(f"COM{i}" for i in range(1, 10)),
7178:74:     *(f"LPT{i}" for i in range(1, 10)),
7179:75: }
7180:76: 
7181:77: ELEVEN_TTS = "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
7182:78: ELEVEN_SUBSCRIPTION = "https://api.elevenlabs.io/v1/user/subscription"
7183:
7184:
7185:series   : business-collapse-short-001
7186:segments : 6
7187:chars    : 1244
7188:seconds  : 15
7189:music    : 
7190:budget   : 20
7191:
7192:series   : business-collapse-001
7193:segments : 32
7194:chars    : 6492
7195:seconds  : 15
7196:music    : 
7197:budget   : 20
7198:
7199:
7200:
7201:
7202:hook: PostToolUse
7203:hook: PostToolUse
7204:hook: PostToolUse
7205:hook: PostToolUse
7206:hook: PostToolUse
7207:hook: PostToolUse
7208:hook: PostToolUse
7209:hook: PostToolUse
7210:hook: PostToolUse
7211:hook: PostToolUse
7212:hook: PostToolUse
7213: succeeded in 6688ms:
7214:dashboard/src/main.rs:79:fn safe_run_path(pipeline_root: &Path, out: &str, slug: &str) -> Result<PathBuf, String> {
7215:dashboard/src/main.rs:126:fn require_cockpit(headers: &HeaderMap) -> Result<(), (StatusCode, String)> {
7216:dashboard/src/main.rs:814:        safe_run_path(&pipeline_dir(&state.root), &format!("runs/{id}/{run}"), id).map_err(bad)?;
7217:dashboard/src/main.rs:914:    require_cockpit(&headers)?;
7218:dashboard/src/main.rs:945:    require_cockpit(&headers)?;
7219:dashboard/src/main.rs:974:    require_cockpit(&headers)?;
7220:dashboard/src/main.rs:1037:    require_cockpit(&headers)?;
7221:dashboard/src/main.rs:1068:    safe_run_path(&pipeline_dir(&state.root), &out, id).map_err(bad)?;
7222:dashboard/src/main.rs:1364:        assert!(safe_run_path(root, "runs/demo/2026-12-06-a", "demo").is_ok());
7223:dashboard/src/main.rs:1373:                safe_run_path(root, bad, "demo").is_err(),
7224:dashboard/src/main.rs:1489:        assert!(require_cockpit(&headers).is_err());
7225:dashboard/src/main.rs:1491:        assert!(require_cockpit(&headers).is_ok());
7226:docs\AGENT-CONFIG-AUDIT-2026-11-30.md:156:Rollback is `git revert <migration-commit>` (history-preserving) or
7227:docs\AGENT-CONFIG-AUDIT-2026-11-30.md:158:rewrite history after push.
7228:docs\AGENT-CONFIG-AUDIT-2026-11-30.md:183:   untouched. Verify no secret path matches an allow rule before committing.
7229:docs\AGENT-CONFIG-AUDIT-2026-11-30.md:290:`api_key`/`secret`/`token`/`password` assignments, `Bearer` values, and `xi-api-key`. Zero real
7230:docs\AGENT-CONFIG-AUDIT-2026-11-30.md:303:- **Deeper secret deny paths**: `Read(./**/.env)`, `Read(./**/.env.*)`, plus a deny on
7231:docs\AUDIT-REPORT.md:210:- The KIE credit history, ElevenLabs usage history and JANCTION job list for run 2026-12-06-a, compared line by line with its `ledger.json`.
7232:docs\AUDIT-2026-11-27.md:120:### R10 — No observability, no history **[C]**
7233:docs\AUDIT-2026-11-27.md:121:No Error Trigger workflow. `n8n_data/database.sqlite` is gitignored, so execution history and
7234:docs\AUDIT-2026-11-27.md:206:2. Execution history: `n8n_data/database.sqlite` is gitignored — export `execution_entity` for
7235:10:  -> Seedance 2.5 reference-video render
7236:102:hash), `ledger.json` (reservations and actuals), `uploads.json` (KIE reference URLs with
7237:130:| `references` | Optional list of `{name, role, kind, url, rights}` reference assets |
7238:145:spec cannot turn KIE into an SSRF proxy. Image references are passed as
7239:146:`reference_image_urls`; audio references as `reference_audio_urls`. Keep the list small:
7240:148:playlist research. The playblast itself stays the single video reference.
7241:158:  frames, references, and output paths
7242:161:- `runs/<name>/run.json` - shot manifest, spec path, reference video URL, KIE task ID, credits
7243:170:- Keep references to the approved character sheet, location, and prop. The playblast is the
7244:171:  only video reference; do not add a second video reference unless the shot needs it.
7245:180:- KIE Seedance 2.5 reference-video pricing is the "with video input" rate and bills input plus
7246:186:- KIE reference videos must total 30 seconds or less.
7247:pipelines/blender_kie/tests\test_long_pipeline.py:533:    def test_approved_music_is_hash_checked(self):
7248:pipelines/blender_kie/tests\test_long_pipeline.py:625:    def test_checking_report_does_not_promote_the_candidate_hash(self):
7249:
7250:hook: PostToolUse
7251:hook: PostToolUse
7252:hook: PostToolUse
7253:hook: PostToolUse
7254:hook: PostToolUse
7255:hook: PostToolUse
7256:hook: PostToolUse
7257:hook: PostToolUse
7258:hook: PostToolUse
7259:hook: PostToolUse
7260:hook: PostToolUse
7261:hook: PostToolUse Completed
7262:hook: PostToolUse Completed
7263:hook: PostToolUse Failed
7264:hook: PostToolUse Failed
7265:hook: PostToolUse Completed
7266:hook: PostToolUse Failed
7267:hook: PostToolUse Completed
7268:hook: PostToolUse Failed
7269:hook: PostToolUse Failed
7270:hook: PostToolUse Failed
7271:hook: PostToolUse Failed
7272:hook: PostToolUse Completed
7273:hook: PostToolUse Completed
7274:hook: PostToolUse Failed
7275:hook: PostToolUse Failed
7276:hook: PostToolUse Completed
7277:hook: PostToolUse Failed
7278:hook: PostToolUse Completed
7279:hook: PostToolUse Failed
7280:hook: PostToolUse Failed
7281:hook: PostToolUse Failed
7282:hook: PostToolUse Failed
7283:hook: PostToolUse Completed
7284:hook: PostToolUse Completed
7285:hook: PostToolUse Failed
7286:hook: PostToolUse Failed
7287:hook: PostToolUse Completed
7288:hook: PostToolUse Failed
7289:hook: PostToolUse Completed
7290:hook: PostToolUse Failed
7291:hook: PostToolUse Failed
7292:hook: PostToolUse Failed
7293:hook: PostToolUse Failed
7294:hook: PreToolUse
7295:hook: PreToolUse
7296:hook: PreToolUse
7297:hook: PreToolUse
7298:hook: PreToolUse
7299:hook: PreToolUse
7300:hook: PreToolUse
7301:hook: PreToolUse
7302:hook: PreToolUse
7303:hook: PreToolUse
7304:hook: PreToolUse
7305:hook: PreToolUse
7306:hook: PreToolUse
7307:hook: PreToolUse
7308:hook: PreToolUse Completed
7309:hook: PreToolUse Completed
7310:hook: PreToolUse Failed
7311:hook: PreToolUse Failed
7312:hook: PreToolUse Failed
7313:hook: PreToolUse Completed
7314:hook: PreToolUse Completed
7315:hook: PreToolUse Completed
7316:hook: PreToolUse Completed
7317:hook: PreToolUse Failed
7318:hook: PreToolUse Failed
7319:hook: PreToolUse Failed
7320:hook: PreToolUse Completed
7321:hook: PreToolUse Completed
7322:exec
7323:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'renders|frames|output|remote|offline|no local' .claude/rules/blender-kie.md pipelines/blender_kie/forma_preview.py | Select-Object -First 18; rg -n 'KIE|seedance-2-mini|reference' docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md | Select-Object -First 15" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
7324:exec
7325:"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p=Get-Content pipelines/blender_kie/long_pipeline.py; foreach($i in @(763..786 + 958..975 + 1956..1975)) { '"'{0}: {1}' -f "'$i,$p[$i-1] }; rg -n '"'\"name\"|\"type\"' workflows/FFPmeg_practice.json | Select-Object -First 12" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
7326: exited 1 in 1449ms:
7327:763: def make_card(dst, color_hex, frames=CARD_FRAMES, text=None, accent=None):
7328:764:     if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(color_hex)):
7329:765:         raise ValueError("card colour must be #rrggbb")
7330:766:     binary = os.environ.get("FFRAMES_CARD_BIN")
7331:767:     if binary and text:
7332:768:         if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(accent)):
7333:769:             accent = color_hex
7334:770:         _run([
7335:771:             binary, "render", "--output", str(dst), "--title", text,
7336:772:             "--ground", color_hex, "--accent", accent,
7337:773:         ])
7338:774:     else:
7339:775:         color = "0x" + color_hex.lstrip("#")
7340:776:         _run([
7341:777:             "ffmpeg", "-y", "-loglevel", "error",
7342:778:             "-f", "lavfi", "-i",
7343:779:             f"color=c={color}:s={WIDTH}x{HEIGHT}:r={FPS}:d={frames / FPS}",
7344:780:             "-frames:v", str(frames), "-c:v", "libx264", "-pix_fmt", "yuv420p",
7345:781:             "-r", str(FPS), str(dst),
7346:782:         ])
7347:783:     probe = ffprobe(dst)
7348:784:     if probe["frames"] != frames:
7349:785:         raise ValueError(f"{dst}: card has {probe['frames']} frames, expected {frames}")
7350:786:     return dst
7351:958: def resolved_voice_id(series):
7352:959:     """Configured id, or the env id that replaces the placeholder â€” never a guess.
7353:960: 
7354:961:     The env fallback applies to the placeholder only; a blank or non-string
7355:962:     configured value is an error even when ELEVENLABS_VOICE_ID is set.
7356:963:     """
7357:964:     voice_id = series_voice_id(series)
7358:965:     if voice_id and voice_id != "REPLACE_ME":
7359:966:         return voice_id
7360:967:     if voice_id == "REPLACE_ME":
7361:968:         env_id = _voice_env_id()
7362:969:         if env_id:
7363:970:             return env_id
7364:971:         raise SystemExit(
7365:972:             "voice.voice_id is REPLACE_ME and ELEVENLABS_VOICE_ID is not set")
7366:973:     raise SystemExit("voice.voice_id is empty; validation must reject this series")
7367:974: 
7368:975: 
7369:1956: def check_run(run_dir, allow_candidate=False, segments_range=(SEGMENTS, SEGMENTS)):
7370:1957:     run_dir = Path(run_dir)
7371:1958:     series, approval = load_run(run_dir, segments_range=segments_range)
7372:1959:     count = len(series["segments"])
7373:1960:     errors = []
7374:1961:     ledger = _read_json(run_dir / "ledger.json")
7375:1962:     report = _read_json(run_dir / "long-run.json") or {}
7376:1963:     status = report.get("status")
7377:1964:     candidate = allow_candidate and status == "checking"
7378:1965:     if status != "completed" and not candidate:
7379:1966:         errors.append("run is not marked completed: " + str(status))
7380:1967:     errors.extend("unknown submission: " + entry["key"]
7381:1968:                   for entry in blocking_entries(ledger, "tts")
7382:1969:                            + blocking_entries(ledger, "kie"))
7383:1970: 
7384:1971:     for ordinal in range(1, count + 1):
7385:1972:         previz = _previz_path(run_dir, ordinal)
7386:1973:         if not previz_ok(previz):
7387:1974:             errors.append(f"previz {ordinal:02d} missing or outside 360 frames 480x854 24 fps")
7388:1975:         clip = _clip_path(run_dir, ordinal)
7389:5:  "name": "FFPmeg_practice",
7390:13:      "name": "When clicking \"Execute Workflow\"",
7391:14:      "type": "n8n-nodes-base.manualTrigger",
7392:15:      "typeVersion": 1,
7393:26:      "name": "Define Task IDs",
7394:27:      "type": "n8n-nodes-base.code",
7395:28:      "typeVersion": 2,
7396:43:              "name": "taskId",
7397:51:      "name": "Get Task Info (Kie.ai)",
7398:52:      "type": "n8n-nodes-base.httpRequest",
7399:53:      "typeVersion": 4.2,
7400:62:          "name": "Kie AI"
7401:
7402:hook: PostToolUse
7403:hook: PostToolUse
7404:hook: PostToolUse
7405:hook: PostToolUse
7406:hook: PostToolUse
7407:hook: PostToolUse
7408:hook: PostToolUse
7409:hook: PostToolUse
7410:hook: PostToolUse
7411:hook: PostToolUse
7412:hook: PostToolUse
7413: succeeded in 2395ms:
7414:.claude/rules/blender-kie.md:8:- Run the offline proof before any paid work:
7415:pipelines/blender_kie/forma_preview.py:4:build_scene.py into Forma-Pipe, renders a still 4-view PNG (zero GPU), and
7416:pipelines/blender_kie/forma_preview.py:90:    result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
7417:6:where a 15 s bpy blockout MP4 is sent as the reference video and a final clip
7418:12:- 14 models described from reported Oct-Dec 2026 prices (KIE price card, fal,
7419:16:  - `ref_video` (noul): does the model accept an uploaded video as a reference
7420:29:| PASS | 3.00 | 0.36 | 0.93 | Seedance 2 Mini (KIE, current) |
7421:31:| PASS | 3.00 | 0.57 | 0.88 | Seedance 2.0 Mini (KIE) |
7422:33:| PASS | 1.73 | 1.50 | 0.95 | Hailuo H3 reference-to-video |
7423:36:| PASS | 1.01 | 2.14 | 0.96 | Kling 4 reference-to-video |
7424:45:cannot consume the blockout reference video without redesigning previz.
7425:49:Keep `bytedance/seedance-2-mini` 480p at $0.36 per 15 s clip. It is the cheapest
7426:50:model that accepts a video reference.
7427:54:- Seedance 2.0 Mini is +$0.21 per clip. Same KIE provider; cheapest real quality
7428:60:- Prices are reported Oct-Dec 2026 and KIE reprices often. Re-verify on
7429:63:  video-reference support; "not stated" is treated as not supported.
7430:66:- Billing nuance: KIE bills reference input plus output seconds, so Seedance 2
7431:78:- KIE pricing: https://kie.ai/pricing,
7432:
7433:hook: PostToolUse
7434:hook: PostToolUse
7435:hook: PostToolUse
7436:hook: PostToolUse
7437:hook: PostToolUse
7438:hook: PostToolUse
7439:hook: PostToolUse
7440:hook: PostToolUse
7441:hook: PostToolUse
7442:hook: PostToolUse
7443:hook: PostToolUse
7444:hook: PostToolUse Completed
7445:hook: PostToolUse Completed
7446:hook: PostToolUse Failed
7447:hook: PostToolUse Failed
7448:hook: PostToolUse Completed
7449:hook: PostToolUse Failed
7450:hook: PostToolUse Completed
7451:hook: PostToolUse Failed
7452:hook: PostToolUse Failed
7453:hook: PostToolUse Failed
7454:hook: PostToolUse Failed
7455:hook: PostToolUse Completed
7456:hook: PostToolUse Completed
7457:hook: PostToolUse Failed
7458:hook: PostToolUse Failed
7459:hook: PostToolUse Completed
7460:hook: PostToolUse Failed
7461:hook: PostToolUse Completed
7462:hook: PostToolUse Failed
7463:hook: PostToolUse Failed
7464:hook: PostToolUse Failed
7465:hook: PostToolUse Failed
7466:codex
7467:VERDICT: REVISE
7468:
7469:1. **P0 — Phase 1 can admit requests that the selected model cannot render, and its billing rules conflict.** F-23 identifies a model-blind `4–30` check in `kie_payload`. The short and long series paths currently pin Seedance 2 Mini to 15 seconds. The standalone `pipeline.py` path already accepts variable duration and an explicit Mini model, so the gap exists there today. The upstream Mini `4–15 s` limit is reported from a search extract. R-06 cites a `seedance-2-fast` page for the separate Seedance 2.5 `4–30 s` claim. P1-3 nevertheless proposes a `4–30` clamp, says billing per task stays fixed, and requires per-shot billed seconds in the same row. **Required change.** Establish exact-model constraints for output duration and reference count and duration, validate before uploads or other spend, and reject unsupported values explicitly. Use one documented quote calculation for plan, preflight, and reservation, including billable reference input and retry allowance. Test 4, 15, and 16 seconds for Mini under the documented provisional contract, the standalone path, and both v1 fixture prices. Keep variable-duration paid execution gated until those tests pass. [KIE payload](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/pipeline.py:59) · [Series validation](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:181) · [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:47)
7470:
7471:2. **P0 — The audit overstates the spend guarantees, and the adapter plan has no acceptance gate for preserving them.** `pipeline.py` can submit JANCTION and KIE work outside the series ledger. In the series path, unknown checks are stage-scoped, JANCTION can replay an open intent using its idempotency key, and KIE can poll an intent with a saved task ID. The reservation checks the ceiling before submission, while `commit` can record a higher actual charge. A resumed terminal failure on KIE attempt two can also stay in `intent` and be polled repeatedly. P4-1’s payload golden test exercises none of those behaviors. **Required change.** Scope the audit to the series entry points and record these exceptions. Before any new paid adapter, reference generator, evaluator, or repair path is reachable, specify shared preflight and ledger behavior, provider-specific idempotency and terminal-state semantics, and how overages and unknown charges are handled. Require tests across process death before and after the provider ID is saved, cancellation, charged terminal failure, low balance, exhausted retries, and concurrent resume. Preserve the existing preflight-before-approval order. [Standalone submit path](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/pipeline.py:262) · [Ledger settlement](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:570) · [KIE retry recovery](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1728)
7472:
7473:3. **P0 — The new approval and repair contracts can lose the connection between what was authorized and what gets produced.** The current content gate is conditional. A missing `REVIEW.md` skips it, and missing recorded digests can be replaced with current file hashes. `plan_sha256` hashes a Markdown plan. Resume verifies the series snapshot and captured music, while some execution choices still resolve at runtime, including the placeholder voice ID. P1-4 adds an IR digest without specifying which inputs the operator authorizes. P5-3 and P5-4 add human approval and regeneration over a clip recorder that deliberately refuses to replace accepted bytes. **Required change.** Define versioned approval and resume contracts before introducing v2 submissions. Bind approved review digests, the compiled IR, reference versions, resolved provider/model and configuration, and the approved quote and budget. Keep legacy runs readable with their original operation IDs and an explicit compatibility path. Bind per-shot approval to the exact candidate and its inputs. Keep regeneration attempts and receipts append-only, invalidate dependent output and final approval on promotion, and test tampering and interrupted promotion. [Review binding](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:373) · [Snapshot and approval](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:444) · [Clip record](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1614)
7474:
7475:4. **P1 — The dependency graph cannot pass its own exit gates.** Phase 3 requires P4-1 and P4-2 before it can generate or bind references. P4-4 requires benchmark evidence, while P6-3 and benchmark arm E require P4-4. P1-3 promises assembly integration before P5-5 delivers it. P2’s six-shot exit gate also lacks a clearly identified offline execution route and visual acceptance test. **Required change.** Publish an acyclic task graph. Move the provider and compiler contracts ahead of reference integration, separate a mock alternative adapter from live qualification, and make each benchmark arm depend only on the capabilities it measures. Keep mixed durations at the schema and planning level until normalization, assembly, checking, and resume work together. Give P2 a concrete offline fixture and distinguish generated-script checks from visual render evidence. [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:45)
7476:
7477:5. **P1 — The mission acceptance criteria stop at schema fields, prompt strings, and mocked scores.** P2 tests a small geometry and action library, but does not show that the six shots express their distinct scenes, blocking, lighting, and composition. P3 generates character sheets and location plates without a prop workflow or a test of identity preservation in generated media. P4 supplies a video protocol while TTS validation and preflight still require ElevenLabs and reference transport is built around KIE. P5 tests recorded evaluator responses without calibrating against human judgments or defining how continuity and episode-level narrative failures are reviewed. **Required change.** Map each mission requirement to an executable acceptance case. Include one mixed-duration sequence with timed camera, action, transition, and audio cues. Demonstrate versioned character, location, and prop reuse through a provider payload and resulting media. Either include swappable video, image, and TTS paths in the release criteria or state which remain vendor-bound. For semantic QA, require human-labeled examples, evaluator provenance and confidence handling, and a review that can catch failures across adjacent shots. [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:52) · [Provider preflight](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2191)
7478:
7479:6. **P1 — Dashboard and n8n acceptance omits the operational failure cases.** F-14 establishes that the nine checked-in workflow JSON files lack a cinematic invocation. Existing workflows already use command execution, so it does not establish that n8n cannot invoke the pipeline. P6-2 proves a planning call only, and the proposed approval flag has no specified binding to a reviewed plan, budget, or durable run identity. P6-1 adds media and repair controls without a media-access contract or tests for cancellation and recovery. The current dashboard cancels a local process tree, which provides no evidence of provider cancellation or settlement. **Required change.** Define the worker execution boundary, authenticated approval, durable request-to-run mapping, replay behavior, and status and reconciliation flow. Test duplicate deliveries and worker restarts with a fake provider. For the dashboard, test access to approved run artifacts, CLI parity, stale approvals, and cancellation followed by resume or reconciliation. [Existing n8n command node](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/workflows/FFPmeg_practice.json:125) · [Dashboard cancellation](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/dashboard/src/main.rs:909) · [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:102)
7480:
7481:7. **P1 — The benchmark cannot isolate the effects it claims to measure.** A versus B changes scene construction, renderer, and local versus cloud execution. Arm C has a one-shot prototype as its prerequisite, while the benchmark fixture spans six shots. Arm A can produce a local previz with dependencies already installed. A cold `npx` invocation can fetch the package, and final-video quality and provider-receipt metrics require paid generation. **Required change.** Define paired comparisons that hold the other inputs constant, with separate previz-only and end-to-end protocols. Pin reference assets, audio, output settings, and retry policy. Specify repetitions or report single-run uncertainty, define how reviewer disagreements are handled, and record costs per accepted finished second including failed attempts. Make offline dependency provisioning explicit. [Benchmark methodology](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:111) · [Sculta invocation](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/sculta_previz.py:66)
7482:
7483:8. **P1 — The scorecard adds correctly, but its precision exceeds its evidence.** The weights total 100 and the listed contributions total 46.75. That total includes provisional points for blocked output dimensions, assigns exact scores without scoring anchors, and uses dry-run estimates as evidence of cost efficiency. The claimed 81.5% safety, integrity, and recovery subtotal has no reproducible grouping. The 92 for financial safety misses the limitations in findings 2 and 3. **Required change.** Publish observable scoring anchors and a mission-based rationale for each weight, including how cinematic quality, scene fidelity, and character consistency avoid double-counting. Report inspected capability and measured output separately, show assessed weight, and leave the mission total pending until the evidence exists. Treat spend safety, content approval, integrity, and recovery as release gates independent of the weighted score. [Scorecard](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/SCORECARD-2026-12-10.md:3)
7484:
7485:9. **P1 — The research register assigns verification language to evidence it cannot reproduce.** It says every external verdict rests on search extracts. R-02 and R-03 give firm capability and tariff claims, and R-08 extrapolates a single 45-second 1080p price to 25 seconds without establishing a linear tariff. R-04 mixes a vendor-hosted arena snapshot with claims about acting, video-to-video performance, and 4K. In the local contract table, the ElevenLabs subscription endpoint provides tier and quota. The separate TTS request is where the documented 402 occurred. **Required change.** Record the exact source passage or preserved extract, capture date, model ID, mode, and plan for each decision-relevant claim. Describe vendor-reported capabilities as such, make the credit discrepancy conditional on the tariff assumption, and distinguish provider specifications from empirical results. Mark production limits, billing, and routing as unresolved where the evidence is incomplete. This review used local evidence only. [Research register](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/RESEARCH-REGISTER-2026-12-10.md:3) · [ElevenLabs client](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:920) · [402 record](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/tasks/DASHBOARD-SHORT/claude-codex.md:628)
7486:
7487:10. **P2 — Several audit rows overreach their citations or describe stale state.** F-01/F-02/F-04 describe the Blender template, with a fixed `TRACK_TO` target and no animated subject tracking. F-03’s still-image crop moves have no depth-dependent parallax. F-05/F-20 apply to the series paths, while the standalone builder accepts configurable duration. F-06 overlooks existing reference metadata and the hash/expiry cache for previz uploads. F-07 cites the wrong lines for the suffix, which is appended in `kie_payload`. F-12 identifies two decoding sites but misses others in Sculta and Forma, and the cited calls alone do not identify which produced the recorded exception. F-17 overlooks `negative_prompt` and series-level music. F-11’s 84-test claim is stale against the current README. F-18 should distinguish the documented short-episode stop and historical provider blockers from a repository-wide claim about all past runs. **Required change.** Correct those rows and their downstream plan tasks. Cite the applicable execution path, date historical observations, and identify coverage gaps explicitly. I independently recalculated the two fixture estimates and frame totals from the checked-in JSON and source constants. The sandbox denied the Python launch, so the reported test counts and CLI outputs remain prior-run evidence. [Audit register](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:81) · [Scene builder](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/build_scene.py:178) · [Upload binding](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:671) · [README test count](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/README.md:101)
7488:
7489:
7490:2026-12-10T21:20:13.163548Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=node_repl tool="turn_ended"
7491:2026-12-10T21:20:13.163664Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=node_repl tool="turn_ended"
7492:2026-12-10T21:20:13.164074Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=cua_repl (environment local) tool="turn_ended"
7493:hook: Stop
7494:hook: Stop
7495:hook: Stop
7496:hook: Stop
7497:hook: Stop
7498:hook: Stop
7499:hook: Stop
7500:hook: Stop
7501:hook: Stop Completed
7502:hook: Stop Completed
7503:hook: Stop Completed
7504:hook: Stop Completed
7505:hook: Stop Failed
7506:hook: Stop Completed
7507:hook: Stop Completed
7508:hook: Stop Failed
7509:tokens used
7510:114,011
7511:VERDICT: REVISE
7512:
7513:1. **P0 — Phase 1 can admit requests that the selected model cannot render, and its billing rules conflict.** F-23 identifies a model-blind `4–30` check in `kie_payload`. The short and long series paths currently pin Seedance 2 Mini to 15 seconds. The standalone `pipeline.py` path already accepts variable duration and an explicit Mini model, so the gap exists there today. The upstream Mini `4–15 s` limit is reported from a search extract. R-06 cites a `seedance-2-fast` page for the separate Seedance 2.5 `4–30 s` claim. P1-3 nevertheless proposes a `4–30` clamp, says billing per task stays fixed, and requires per-shot billed seconds in the same row. **Required change.** Establish exact-model constraints for output duration and reference count and duration, validate before uploads or other spend, and reject unsupported values explicitly. Use one documented quote calculation for plan, preflight, and reservation, including billable reference input and retry allowance. Test 4, 15, and 16 seconds for Mini under the documented provisional contract, the standalone path, and both v1 fixture prices. Keep variable-duration paid execution gated until those tests pass. [KIE payload](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/pipeline.py:59) · [Series validation](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:181) · [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:47)
7514:
7515:2. **P0 — The audit overstates the spend guarantees, and the adapter plan has no acceptance gate for preserving them.** `pipeline.py` can submit JANCTION and KIE work outside the series ledger. In the series path, unknown checks are stage-scoped, JANCTION can replay an open intent using its idempotency key, and KIE can poll an intent with a saved task ID. The reservation checks the ceiling before submission, while `commit` can record a higher actual charge. A resumed terminal failure on KIE attempt two can also stay in `intent` and be polled repeatedly. P4-1’s payload golden test exercises none of those behaviors. **Required change.** Scope the audit to the series entry points and record these exceptions. Before any new paid adapter, reference generator, evaluator, or repair path is reachable, specify shared preflight and ledger behavior, provider-specific idempotency and terminal-state semantics, and how overages and unknown charges are handled. Require tests across process death before and after the provider ID is saved, cancellation, charged terminal failure, low balance, exhausted retries, and concurrent resume. Preserve the existing preflight-before-approval order. [Standalone submit path](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/pipeline.py:262) · [Ledger settlement](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:570) · [KIE retry recovery](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1728)
7516:
7517:3. **P0 — The new approval and repair contracts can lose the connection between what was authorized and what gets produced.** The current content gate is conditional. A missing `REVIEW.md` skips it, and missing recorded digests can be replaced with current file hashes. `plan_sha256` hashes a Markdown plan. Resume verifies the series snapshot and captured music, while some execution choices still resolve at runtime, including the placeholder voice ID. P1-4 adds an IR digest without specifying which inputs the operator authorizes. P5-3 and P5-4 add human approval and regeneration over a clip recorder that deliberately refuses to replace accepted bytes. **Required change.** Define versioned approval and resume contracts before introducing v2 submissions. Bind approved review digests, the compiled IR, reference versions, resolved provider/model and configuration, and the approved quote and budget. Keep legacy runs readable with their original operation IDs and an explicit compatibility path. Bind per-shot approval to the exact candidate and its inputs. Keep regeneration attempts and receipts append-only, invalidate dependent output and final approval on promotion, and test tampering and interrupted promotion. [Review binding](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:373) · [Snapshot and approval](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:444) · [Clip record](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:1614)
7518:
7519:4. **P1 — The dependency graph cannot pass its own exit gates.** Phase 3 requires P4-1 and P4-2 before it can generate or bind references. P4-4 requires benchmark evidence, while P6-3 and benchmark arm E require P4-4. P1-3 promises assembly integration before P5-5 delivers it. P2’s six-shot exit gate also lacks a clearly identified offline execution route and visual acceptance test. **Required change.** Publish an acyclic task graph. Move the provider and compiler contracts ahead of reference integration, separate a mock alternative adapter from live qualification, and make each benchmark arm depend only on the capabilities it measures. Keep mixed durations at the schema and planning level until normalization, assembly, checking, and resume work together. Give P2 a concrete offline fixture and distinguish generated-script checks from visual render evidence. [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:45)
7520:
7521:5. **P1 — The mission acceptance criteria stop at schema fields, prompt strings, and mocked scores.** P2 tests a small geometry and action library, but does not show that the six shots express their distinct scenes, blocking, lighting, and composition. P3 generates character sheets and location plates without a prop workflow or a test of identity preservation in generated media. P4 supplies a video protocol while TTS validation and preflight still require ElevenLabs and reference transport is built around KIE. P5 tests recorded evaluator responses without calibrating against human judgments or defining how continuity and episode-level narrative failures are reviewed. **Required change.** Map each mission requirement to an executable acceptance case. Include one mixed-duration sequence with timed camera, action, transition, and audio cues. Demonstrate versioned character, location, and prop reuse through a provider payload and resulting media. Either include swappable video, image, and TTS paths in the release criteria or state which remain vendor-bound. For semantic QA, require human-labeled examples, evaluator provenance and confidence handling, and a review that can catch failures across adjacent shots. [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:52) · [Provider preflight](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2191)
7522:
7523:6. **P1 — Dashboard and n8n acceptance omits the operational failure cases.** F-14 establishes that the nine checked-in workflow JSON files lack a cinematic invocation. Existing workflows already use command execution, so it does not establish that n8n cannot invoke the pipeline. P6-2 proves a planning call only, and the proposed approval flag has no specified binding to a reviewed plan, budget, or durable run identity. P6-1 adds media and repair controls without a media-access contract or tests for cancellation and recovery. The current dashboard cancels a local process tree, which provides no evidence of provider cancellation or settlement. **Required change.** Define the worker execution boundary, authenticated approval, durable request-to-run mapping, replay behavior, and status and reconciliation flow. Test duplicate deliveries and worker restarts with a fake provider. For the dashboard, test access to approved run artifacts, CLI parity, stale approvals, and cancellation followed by resume or reconciliation. [Existing n8n command node](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/workflows/FFPmeg_practice.json:125) · [Dashboard cancellation](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/dashboard/src/main.rs:909) · [Migration plan](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:102)
7524:
7525:7. **P1 — The benchmark cannot isolate the effects it claims to measure.** A versus B changes scene construction, renderer, and local versus cloud execution. Arm C has a one-shot prototype as its prerequisite, while the benchmark fixture spans six shots. Arm A can produce a local previz with dependencies already installed. A cold `npx` invocation can fetch the package, and final-video quality and provider-receipt metrics require paid generation. **Required change.** Define paired comparisons that hold the other inputs constant, with separate previz-only and end-to-end protocols. Pin reference assets, audio, output settings, and retry policy. Specify repetitions or report single-run uncertainty, define how reviewer disagreements are handled, and record costs per accepted finished second including failed attempts. Make offline dependency provisioning explicit. [Benchmark methodology](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:111) · [Sculta invocation](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/sculta_previz.py:66)
7526:
7527:8. **P1 — The scorecard adds correctly, but its precision exceeds its evidence.** The weights total 100 and the listed contributions total 46.75. That total includes provisional points for blocked output dimensions, assigns exact scores without scoring anchors, and uses dry-run estimates as evidence of cost efficiency. The claimed 81.5% safety, integrity, and recovery subtotal has no reproducible grouping. The 92 for financial safety misses the limitations in findings 2 and 3. **Required change.** Publish observable scoring anchors and a mission-based rationale for each weight, including how cinematic quality, scene fidelity, and character consistency avoid double-counting. Report inspected capability and measured output separately, show assessed weight, and leave the mission total pending until the evidence exists. Treat spend safety, content approval, integrity, and recovery as release gates independent of the weighted score. [Scorecard](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/SCORECARD-2026-12-10.md:3)
7528:
7529:9. **P1 — The research register assigns verification language to evidence it cannot reproduce.** It says every external verdict rests on search extracts. R-02 and R-03 give firm capability and tariff claims, and R-08 extrapolates a single 45-second 1080p price to 25 seconds without establishing a linear tariff. R-04 mixes a vendor-hosted arena snapshot with claims about acting, video-to-video performance, and 4K. In the local contract table, the ElevenLabs subscription endpoint provides tier and quota. The separate TTS request is where the documented 402 occurred. **Required change.** Record the exact source passage or preserved extract, capture date, model ID, mode, and plan for each decision-relevant claim. Describe vendor-reported capabilities as such, make the credit discrepancy conditional on the tariff assumption, and distinguish provider specifications from empirical results. Mark production limits, billing, and routing as unresolved where the evidence is incomplete. This review used local evidence only. [Research register](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/RESEARCH-REGISTER-2026-12-10.md:3) · [ElevenLabs client](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:920) · [402 record](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/tasks/DASHBOARD-SHORT/claude-codex.md:628)
7530:
7531:10. **P2 — Several audit rows overreach their citations or describe stale state.** F-01/F-02/F-04 describe the Blender template, with a fixed `TRACK_TO` target and no animated subject tracking. F-03’s still-image crop moves have no depth-dependent parallax. F-05/F-20 apply to the series paths, while the standalone builder accepts configurable duration. F-06 overlooks existing reference metadata and the hash/expiry cache for previz uploads. F-07 cites the wrong lines for the suffix, which is appended in `kie_payload`. F-12 identifies two decoding sites but misses others in Sculta and Forma, and the cited calls alone do not identify which produced the recorded exception. F-17 overlooks `negative_prompt` and series-level music. F-11’s 84-test claim is stale against the current README. F-18 should distinguish the documented short-episode stop and historical provider blockers from a repository-wide claim about all past runs. **Required change.** Correct those rows and their downstream plan tasks. Cite the applicable execution path, date historical observations, and identify coverage gaps explicitly. I independently recalculated the two fixture estimates and frame totals from the checked-in JSON and source constants. The sandbox denied the Python launch, so the reported test counts and CLI outputs remain prior-run evidence. [Audit register](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:81) · [Scene builder](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/build_scene.py:178) · [Upload binding](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:671) · [README test count](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/README.md:101)
7532:
7533:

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
 succeeded in 3120ms:
{
  "captured_at": "2026-12-07T23:24:00+0100",
  "context": "Live 6-shot sculta-previz run, ElevenLabs TTS stage",
  "request": "POST /v1/text-to-speech/<voice_id>, 1-character diagnostic probe, eleven_multilingual_v2",
  "status": 402,
  "provider_body": {
    "detail": {
      "type": "payment_required",
      "code": "paid_plan_required",
      "message": "Free users cannot use library voices via the API. Please upgrade your subscription to use this voice.",
      "status": "payment_required"
    }
  },
  "subscription": {
    "tier": "free",
    "character_count": 0,
    "character_limit": 10000
  },
  "probes": [
    {"voice": "configured", "status": 402, "bytes": 256},
    {"voice": "elevenlabs_default", "status": 402, "bytes": 256}
  ],
  "notes": "Both voices returned the same payment_required body. No audio was returned and no characters were consumed. The run stopped before any KIE submission; all six previz clips are local sculta renders. Account upgrade to a paid plan is required before narration can be generated."
}
125:      "type": "n8n-nodes-base.executeCommand",
216:      "type": "n8n-nodes-base.executeCommand",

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
 exited 1 in 8008ms:
git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
spelling of the name, or if a path was included, verify that the path is correct and try again.
At line:2 char:1
+ git status --short; git rev-parse --short HEAD
+ ~~~
    + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
 
git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
spelling of the name, or if a path was included, verify that the path is correct and try again.
At line:2 char:21
+ git status --short; git rev-parse --short HEAD
+                     ~~~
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
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n -i 'janction|sculta|gemini|fallback|api key|def main' pipelines/blender_kie/forma_preview.py pipelines/blender_kie/sculta_previz.py; rg -n 'cancel_job|kill|api/' dashboard/src/main.rs | Select-Object -Last 35" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'credit|billed|reference' docs/jev-video-models-2026-12-04.csv docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md | Select-Object -First 24; rg --files --hidden -g '"'!**/.git/**'"' -g '*seedance*' -g '*hyperframes*' -g '*extract*' -g '*pricing*'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n '"'^(def |KIE_)'"' pipelines/blender_kie/long_pipeline.py pipelines/blender_kie/pipeline.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Content tasks/CINEMATIC-UPGRADE/claude-codex.md | Select-Object -Skip 55 -First 55; rg -n -i 'paid.plan|402|sculta|provider keys' pipelines/blender_kie/series/business-collapse-short-001/REVIEW.md pipelines/blender_kie/series/business-collapse-001/REVIEW.md | Select-Object -Last 25" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'TRACK_TO|keyframe_insert|primitive_|zoompan|STYLE_SUFFIX|negative_prompt|plan_sha256|resume_unknown|test_|129 tests' pipelines/blender_kie/build_scene.py pipelines/blender_kie/sculta_previz.py pipelines/blender_kie/pipeline.py pipelines/blender_kie/long_pipeline.py README.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 1420ms:
README.md:101:129 tests cover validation, KIE payloads, upload expiry, budgets, retries, resume, bindings,
pipelines/blender_kie/build_scene.py:9:TEXT_FIELDS = ("shot_id", "action", "camera_detail", "sound", "dialogue", "negative_prompt")
pipelines/blender_kie/build_scene.py:139:bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
pipelines/blender_kie/build_scene.py:145:bpy.ops.mesh.primitive_uv_sphere_add(radius=0.45, location=(0, 0, 0.9))
pipelines/blender_kie/build_scene.py:150:bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=1.1, location=(0, 0, 0.05))
pipelines/blender_kie/build_scene.py:156:bpy.ops.mesh.primitive_cube_add(size=1.2, location=(-1.8, 0, 0.6))
pipelines/blender_kie/build_scene.py:186:track = cam.constraints.new(type="TRACK_TO")
pipelines/blender_kie/build_scene.py:193:    cam.keyframe_insert(data_path="location", frame=frame)
pipelines/blender_kie/long_pipeline.py:80:STYLE_SUFFIX = pipeline.STYLE_SUFFIX
pipelines/blender_kie/long_pipeline.py:275:                    "negative_prompt", "palette", "references")
pipelines/blender_kie/long_pipeline.py:473:        "plan_sha256": plan_hash(series),
pipelines/blender_kie/long_pipeline.py:2074:        "plan_sha256": approval.get("plan_sha256"),
pipelines/blender_kie/sculta_previz.py:90:        zoom = (f"zoompan=z='1+0.25*on/{frames}':d=1:"
pipelines/blender_kie/sculta_previz.py:93:        zoom = (f"zoompan=z='1.08':d=1:x='(iw-iw/zoom)*on/{frames}':"
pipelines/blender_kie/sculta_previz.py:96:        zoom = (f"zoompan=z='1.08':d=1:x='(iw-iw/zoom)*(1-on/{frames})':"
pipelines/blender_kie/sculta_previz.py:99:        zoom = (f"zoompan=z='1':d=1:x='0':y='0':s={width}x{height}:fps={fps}")
pipelines/blender_kie/pipeline.py:27:STYLE_SUFFIX = (
pipelines/blender_kie/pipeline.py:53:    negative = clause("Avoid", spec.get("negative_prompt"))
pipelines/blender_kie/pipeline.py:79:            "prompt": compose_prompt(spec) + STYLE_SUFFIX,
pipelines/blender_kie/pipeline.py:128:        "negative_prompt": spec.get("negative_prompt") or "",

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
 succeeded in 2079ms:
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
 succeeded in 2126ms:
## 2026-12-10 â€” Codex (independent planning review, round 1)

Role: independent reviewer. Read-only; no provider calls; local evidence only. Codex recorded
that its sandbox denied the Python launch, so the reported test counts and CLI outputs remain
Claude's prior-run evidence in the review.

- Verdict: **REVISE** (10 findings: 3 Ã— P0, 6 Ã— P1, 1 Ã— P2).
- P0-1: Phase 1 can admit requests the selected model cannot render; P1-3's 4â€“30 clamp and
  billing statement conflict; quote must include reference input and retry allowance; the
  standalone `pipeline.py` path already accepts variable duration.
- P0-2: audit overstates spend guarantees; standalone path has no ledger; commit can exceed the
  reservation; KIE attempt-2 intent can be re-polled forever; adapter plan lacks tests for
  these.
- P0-3: the content gate is conditional (missing REVIEW.md / missing digests), `plan_sha256`
  is a markdown hash, and the new approval/repair contract was underspecified.
- P1: cyclic dependency graph (P3 needs P4, benchmark needs P4-4); acceptance stops at schema
  and mocks; n8n/dashboard failure cases missing; benchmark confounded; scorecard precision
  exceeds evidence; research register overstates extract-based verdicts.
- P2: several audit rows overreach citations or describe stale state.
- Full text: `tasks/CINEMATIC-UPGRADE/codex-review-1.md`.

## 2026-12-10 â€” Claude Code (response to round 1)

Role: implementation owner. Each finding was re-checked in source before changing anything.

- Accepted and fixed in the audit: scope note for series entry points; F-03 (crop/zoom, not
  parallax); F-05/F-20 (series-path scope); F-06 (upload hash/expiry cache exists); F-07
  (suffix appended in `kie_payload`); F-12 (all unencoded `text=True` sites listed; culprit
  unattributable); F-14 (integration gap, not platform limit); F-17 (`negative_prompt` and
  `music` exist); F-18 (scoped to the cinematic pipeline); F-11 marked fixed.
- Added findings the review implied: F-24 (standalone `pipeline.py` bypasses the ledger, P0),
  F-25 (conditional content gate, P1), F-26 (KIE attempt-2 intent re-poll, P2).
- Plan rewritten (rev 2): acyclic phase graph; provider capability registry and single quote
  function before any reference work; variable duration restricted to schema/planning until
  P5-5; approval/resume v2 binds review digests, IR, references, provider/model/config and the
  approved quote; mock alternative adapter separated from live qualification; benchmark split
  into previz-only and end-to-end paired protocols with repetition/uncertainty rules and cost
  per accepted finished second; mission acceptance cases table added.
- Scorecard rewritten (rev 2): gates separated from points; anchors published; blocked output
  dimensions carry no points; inspected capability reported as 41.30 over 72 assessed weight
  (57.4 normalised); mission total left pending.
- Research register rewritten (rev 2): evidence type per claim; vendor-reported vs reproducible
  vs empirical separated; R-08 conditional on the tariff assumption; R-04 reduced to direction
  only; 402 attributed to the TTS endpoint, not the subscription endpoint.

No source or pipeline behaviour changed in this round. No spend.

Next owner: Codex round 2 on the hash-bound rev 2 documents.
pipelines/blender_kie/series/business-collapse-short-001/REVIEW.md:440:KIE or JANCTION submission, no render, no spend. The 402 evidence from 2026-12-07 stands.

 succeeded in 2339ms:
pipelines/blender_kie/forma_preview.py:116:def main(argv=None):
pipelines/blender_kie/sculta_previz.py:1:"""Local blockout previz with sculta-3d (external GPL tool) + ffmpeg motion proxy.
pipelines/blender_kie/sculta_previz.py:3:sculta-3d is used strictly as an external subprocess (`npx -p sculta-3d@0.4.6`);
pipelines/blender_kie/sculta_previz.py:4:no sculta code is vendored or linked into this repository. The pipe script
pipelines/blender_kie/sculta_previz.py:15:SCULTA_PACKAGE = "sculta-3d@0.4.6"
pipelines/blender_kie/sculta_previz.py:16:SCULTA_SIZE = 512
pipelines/blender_kie/sculta_previz.py:19:# sculta renders square studio images on a light backdrop; pad with the same tone.
pipelines/blender_kie/sculta_previz.py:29:    """Return a Sculta-Pipe script matching build_scene.py's subject layout."""
pipelines/blender_kie/sculta_previz.py:62:            and stream.get("width") == SCULTA_SIZE
pipelines/blender_kie/sculta_previz.py:63:            and stream.get("height") == SCULTA_SIZE)
pipelines/blender_kie/sculta_previz.py:67:    """Render one square PNG with sculta; raises RuntimeError with provider output."""
pipelines/blender_kie/sculta_previz.py:72:    command = [npx, "-y", "-p", SCULTA_PACKAGE, "sculta", "render", "--scene",
pipelines/blender_kie/sculta_previz.py:73:               "--view", VIEWS[camera_move], "--size", str(SCULTA_SIZE),
pipelines/blender_kie/sculta_previz.py:78:        raise RuntimeError("sculta render could not run: " + str(error)) from error
pipelines/blender_kie/sculta_previz.py:81:        raise RuntimeError("sculta render failed: " + detail)
pipelines/blender_kie/sculta_previz.py:83:        raise RuntimeError("sculta render produced no valid still")
410:/// Job object bound to the child: dropping it kills any surviving descendants on Windows.
424:fn create_kill_on_close_job(pid: u32) -> Option<JobGuard> {
467:fn kill_process_tree(pid: u32) {
470:        let _ = Command::new("taskkill")
478:        let _ = Command::new("kill").args(["-9", &pid.to_string()]).status();
491:/// Run a child with a hard deadline; on timeout the whole tree is killed and reaped.
507:    let job = create_kill_on_close_job(child.id());
523:                // let the job guard (Windows) kill it when this function returns.
539:                kill_process_tree(child.id());
540:                let _ = child.kill();
545:                    "command timed out after {}s and its tree was killed",
789:        "balances_endpoint": "/api/preflight",
935:        kill_process_tree(pid);
1122:/// Render jobs may legitimately run for hours; past this they are killed.
1188:                                kill_process_tree(pid);
1192:                                        "[timeout] killed after {}s\n",
1312:        .route("/api/state", get(api_state))
1313:        .route("/api/series", get(api_series))
1314:        .route("/api/plan", get(api_plan))
1315:        .route("/api/preflight", get(api_preflight))
1316:        .route("/api/prices", get(api_prices))
1317:        .route("/api/plan-doc", get(api_plan_doc))
1318:        .route("/api/run-state", get(api_run_state))
1319:        .route("/api/job", get(api_job))
1320:        .route("/api/job/cancel", post(api_job_cancel))
1321:        .route("/api/validate", post(api_validate))
1322:        .route("/api/save", post(api_save))
1323:        .route("/api/run", post(api_run))
1413:    fn timed_out_command_kills_the_tree_and_returns() {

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
 exited 1 in 3197ms:
docs/jev-video-models-2026-12-04.csv:6:4,Kling 4 reference-to-video (KIE),2.14,[],0.96,1.01,1,True,2.4612e-05,0.706
docs/jev-video-models-2026-12-04.csv:9:7,Hailuo H3 reference-to-video,1.5,[],0.96,1.7,0.75,True,2.3898e-05,0.663
docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md:6:where a 15 s bpy blockout MP4 is sent as the reference video and a final clip
docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md:16:  - `ref_video` (noul): does the model accept an uploaded video as a reference
docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md:33:| PASS | 1.73 | 1.50 | 0.95 | Hailuo H3 reference-to-video |
docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md:36:| PASS | 1.01 | 2.14 | 0.96 | Kling 4 reference-to-video |
docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md:45:cannot consume the blockout reference video without redesigning previz.
docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md:50:model that accepts a video reference.
docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md:63:  video-reference support; "not stated" is treated as not supported.
docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md:66:- Billing nuance: KIE bills reference input plus output seconds, so Seedance 2
docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md:67:  Mini's 15 s clip bills as 30 s (72 credits, $0.36).
docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md:83:- Hailuo H3 reference-to-video: https://github.com/MiniMax-AI/MiniMax-H3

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
codex
The declared dependencies point forward. I found an execution dependency the graph omits: paid arm E needs a live alternative adapter, while P7-3 places live qualification after that arm. I’ll check the approval and scorecard claims against the implementation next.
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
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-Content -Encoding utf8 docs/MIGRATION-PLAN-2026-12-10.md' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-Content -Encoding utf8 docs/SCORECARD-2026-12-10.md' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'text=True|REPLACE_ME|def _sha256_lf|C-11|100 credits' pipelines/blender_kie/long_pipeline.py pipelines/blender_kie/pipeline.py pipelines/blender_kie/forma_preview.py pipelines/blender_kie/sculta_previz.py docs/VIDEO_INTELLIGENCE_PACKAGE.md; Get-Content .git/HEAD; Get-Command git.exe -All -ErrorAction SilentlyContinue; Test-Path 'C:/Program Files/Git/cmd/git.exe'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p=Get-Content pipelines/blender_kie/pipeline.py; foreach($ranges in @('"'59,92','253,319')) { "'$a,$b=$ranges.Split('"','); foreach("'$i in ([int]$a..[int]$b)) { '"'{0}: {1}' -f "'$i,$p[$i-1] } }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p=Get-Content pipelines/blender_kie/long_pipeline.py; foreach($ranges in @('"'373,406','444,512','570,642','1728,1746','2330,2371')) { "'$a,$b=$ranges.Split('"','); foreach("'$i in ([int]$a..[int]$b)) { '"'{0}: {1}' -f "'$i,$p[$i-1] } }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 688ms:
# Migration Plan — Cinematic Production Engine (2026-12-10, rev 2)

Status: **rev 2 after Codex round 1 (REVISE)**. Companion to `docs/AUDIT-2026-12-10.md`
(rev 2). Nothing starts until this plan is reviewed and the user authorizes the phase; no phase
spends money or touches a live n8n workflow.

Baseline it must preserve (verified in the audit, series entry points only):

- 129 offline Python tests green; 8-minute dry run $16.65; short dry run $2.41.
- Ledger with intent/committed/failed/unknown, reservation before spend, preflight before a run.
- Hash-bound artifacts, snapshot resume, content review gate, credential redaction.
- CLI is the single source of truth; dashboard renders, never re-implements.

## 0. Design principles

1. **Vertical slices, acyclic.** The dependency graph below must stay acyclic; a task never
   depends on a later phase. Each slice is shippable and reversible.
2. **Contracts before consumers.** Provider capability and approval contracts land before the
   reference engine or repair loop can submit anything.
3. **New capability behind an interface, old path default.** Every backend keeps its current
   implementation as default until a measured comparison wins.
4. **Schema first, renderers second.** Geometry, camera and references are data.
5. **Append-only promotion.** A paid artifact is never overwritten; a replacement is a new
   attempt that must be approved and invalidates only its dependents.
6. **Financial and integrity machinery is invariant.** Any new paid path (image, video, TTS,
   evaluator, repair) must express itself in the same preflight → reserve → provider id →
   commit/release/unknown model.
7. **Blocked is a result.** Unmeasured or unauthorized comparisons are reported blocked.

## 1. Capability and quote contract (P1-0)

One registry, one quote function, used by plan, preflight and reservation:

| Provider / model | Max duration | Max reference inputs | Billing rule | Evidence |
|---|---|---|---|---|
| KIE `bytedance/seedance-2-mini` | **4–15 s (provisional)** | ≤3 reference videos, ≤15 s total (provisional) | billed input + output seconds; current repo assumes 30 billed s per 15 s task | provider docs extract; **validate with one live call before paid use** |
| KIE `bytedance/seedance-2-5` | 4–30 s (provisional) | per provider docs | as above | provider docs extract |
| KIE (task creation) | task per shot; retry per shot | — | 2.4 credits/s at 480p; $0.005/credit | repo constant, re-verify page |

Rules:

- Validation happens **before upload or any paid call**, per resolved model.
- `quote(shot, model, refs)` returns one number used by `estimate`, `preflight_report`,
  `pending_work` and `reserve`; retry allowance and billable reference input are explicit
  arguments, not hidden constants.
- A model without a known capability entry is rejected, not defaulted.
- Tests: 4 s, 15 s, 16 s on `seedance-2-mini`; 4 s, 16 s, 30 s, 31 s on `seedance-2-5`; both v1
  fixtures keep their current prices ($2.41 short, $16.65 long) in the default path.

## 2. Phases, epics and tasks

### Phase 0 — Baseline hygiene

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P0-1 | Fix subprocess decoding (all `text=True` sites without `encoding`) | none | no reader-thread `UnicodeDecodeError`; deterministic failures | suite | revert per file | Claude | Codex |
| P0-2 | Correct README status and test count | P0-1 | README matches 129 tests and current provider status | doc diff | revert | Claude | Codex |
| P0-3 | Rename/document `plan_hash` as plan-document hash | none | approval JSON field stable; name or doc truthful | ledger/resume | keep old name | Claude | Codex |
| P0-4 | Benchmark fixture layout and manifest schema | none | offline validation of manifest; no paid run | schema test | delete dir | Claude | Codex |

### Phase 1 — IR, approval contract, and capability registry

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P1-0 | Capability registry + single quote function (§1) | P0 | plan/preflight/reserve agree on one number; unknown model rejected | model-limit tests (4/15/16, 4/30/31); quote parity | keep constants | Claude | Codex |
| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, subject actions, lighting, transition, dialogue, audio cues, negative constraints, reference bindings) | P1-0 | schema validates the v1 fixture through the adapter; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
| P1-2 | v1→v2 adapter, lossless for existing fields | P1-1 | every existing field round-trips; v1 snapshot hashes unchanged | adapter golden tests | remove adapter | Claude | Codex |
| P1-3 | Variable duration at **schema and planning only**; paid execution stays gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations plan with correct quote; render refuses mixed durations until P5-5 | frame/quote tests; refusal test | v1 path unchanged | Claude | Codex |
| P1-4 | Approval/resume contract v2: bind required review digests (no current-file fallback), compiled IR, reference versions, resolved provider/model/config, quote and budget; legacy runs readable with original operation IDs | P1-1 | tampering any bound input blocks resume/render; legacy run resumes unchanged | tamper tests, interrupted-write tests | additive fields; v1 loader | Claude | Codex |

Note: P1-4 closes audit F-25; the v1 conditional gate stays for legacy runs but is recorded as a
compatibility exception, never used for new approvals.

### Phase 2 — Previz engine

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P2-1 | Parametric scene library: subject rig, props, environment builders, palette | P1-1 | two different shots produce structurally different scenes | generated-source token tests | old builder fallback | Claude | Codex |
| P2-2 | Camera rig: orbit, pan, push, pull, dolly, tracking, crane, static | P1-1 | golden keyframe table per move; invalid paths rejected | keyframe golden tests | 4-preset path selectable | Claude | Codex |
| P2-3 | Subject action primitives with frame ranges | P2-1 | `place` produces non-camera keyframes | generated-source assertions | static subject | Claude | Codex |
| P2-4 | Renderer interface; Sculta marked still-proxy and refuses motion shots | P2-1..3 | backend recorded in approval; wrong backend refuses | backend contract tests | current stage functions | Claude | Codex |
| P2-5 | Offline fixture: six-shot previz with a stated execution route (local sculta/forma for geometry existence; Blender optional) | P2-1..4 | generated script for all six shots; **script checks and visual renders recorded separately** | fixture test; visual evidence file | delete fixture | Claude | Codex |
| P2-6 | Three.js + HyperFrames spike (pinned deps, no paid calls) | P2-1..3 | one IR shot renders to MP4; build time and token cost recorded | spike test | delete spike | Claude | Codex |

### Phase 3 — Provider layer

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P3-1 | `VideoProvider` protocol + KIE adapter (byte-identical payloads), with explicit idempotency, terminal-state and unknown-charge semantics | P1-0, P1-4 | KIE golden payload equals current output; failure semantics documented | contract + golden payload | interface unused until wired | Claude | Codex |
| P3-2 | Provider-aware prompt compiler (KIE limits, `@imageN` tags, negatives) | P1-1, P3-1 | per-provider golden outputs | compiler tests | old compiler default | Claude | Codex |
| P3-3 | Capability-aware selector (cost, duration, resolution, refs, availability) | P1-0, P3-1 | ineligible provider refused; cost delta shown in plan | selector tests | remove selector | Claude | Codex |
| P3-4 | Mock alternative adapter for tests (no vendor) | P3-1 | duplicate delivery, restart, terminal failure, unknown charge exercised against the mock | adapter contract tests | delete adapter | Claude | Codex |

Live alternative-provider qualification belongs to P7, not here.

### Phase 4 — Reference engine

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P4-1 | Asset store: stable id, content hash, provenance, licence, provider, expiry | P1-1 | reuse across runs; hash mismatch refuses; licence required | store + tamper tests | delete manifest | Claude | Codex |
| P4-2 | Character sheet / location plate / prop generation adapter, approval-gated, ledgered | P3-1, P3-2, P4-1 | unchanged asset is a no-op; new asset cost appears in ledger | fake-transport tests | disable adapter | Claude | Codex |
| P4-3 | Bind references into compiled prompts and payloads | P3-2, P4-2 | identity preserved through payload **and** resulting media evidence | golden payload + identity fixture | remove binding | Claude | Codex |

### Phase 5 — Quality assurance and selective repair

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P5-1 | Deterministic shot metrics (motion energy, cut continuity, black inside bounds) | P1-3 | reproducible on fixtures | metric tests | remove | Claude | Codex |
| P5-2 | Model-assisted rubric with provenance, confidence and human-labeled calibration set | P5-1 | evaluator measured against human labels; low confidence flagged; never auto-approves | calibration report; fixture responses | disable evaluator | Claude | Codex |
| P5-3 | Per-shot human approval, bound to exact candidate and its inputs | P5-2, P1-4 | shot without approval blocks completion | state-machine + tamper tests | delete field | Claude | Codex |
| P5-4 | Selective regeneration: append-only attempts, per-shot budget, dependent invalidation, interrupted-promotion handling | P5-3 | approved neighbours byte-identical; promotion invalidates final approval; receipts append-only | regen, interruption, hash-preservation | resume from snapshot | Claude | Codex |
| P5-5 | Variable-duration assembly, transitions, resume and checks together | P1-3, P5-4 | mixed-duration sequence frame-exact through assemble → check → resume | assembly golden + resume tests | fixed-duration path | Claude | Codex |

### Phase 6 — Dashboard and n8n

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P6-1 | Dashboard: timeline, previz preview, assets, quality review, selective regen, final playback; media-access contract for approved run artifacts | P5 | every action has a CLI verb first; stale approval and cancellation-then-resume behave correctly | interaction, a11y, parity, cancel/resume tests | hide routes | Claude | Codex |
| P6-2 | n8n worker boundary: authenticated approval, durable request→run mapping, idempotency key, replay, status/reconcile flow; duplicate workflow file only | P0-4, P1-4 | duplicate delivery cannot double-submit; worker restart recovers; approval binds reviewed plan + budget + run id | fake-provider tests | disable new workflow | Claude | Codex |

Note: the audit shows no cinematic invocation in the checked-in workflows (F-14). It does not
show n8n is incapable — existing workflows use command nodes — so this is an integration task,
not a platform limitation.

### Phase 7 — Benchmark and qualification

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P7-1 | Previz-only paired benchmark: A vs B vs C with identical inputs and renderer held constant where the arm isolates it | P2-5, P2-6 | report separates scene-construction effect from renderer effect | harness self-tests | stop | Claude | Codex |
| P7-2 | End-to-end benchmark D (references) and E (alternative provider) with budget approval per arm | P4-3, P5-5, P7-1, P3-4 | receipts, retries and failed attempts included; costs per accepted finished second | harness + receipt checks | stop after any arm | Claude | Codex |
| P7-3 | Live qualification of the alternative adapter (promote mock to live only after P7-2) | P3-4, P7-2 | live adapter passes contract tests; subscription decision recorded | live contract run, budget-gated | disable adapter | Claude | Codex |
| P7-4 | Scorecard refresh with evidence | P7-1..3 | every score cites an artifact or is marked blocked | n/a | revert doc | Claude | Codex |

## 3. Dependency graph (acyclic)

```
P0 ─► P1 ─► P2 ─► P3 ─► P4 ─► P5 ─► P6 ─► P7
        │     └────► P3 (compiler needs IR; P2 not required for P3)
        │                 │
        └────────────► P4 (refs need provider contracts, not previz)
                          │
P2 ──────────────────────►P7-1
P4,P5 ───────────────────►P7-2 ─► P7-3 ─► P7-4
```

No task depends on a later phase. P3 may start once P1 lands; P4 requires P3; P5 requires P4;
P7 requires P2, P4, P5.

## 4. Mission acceptance cases (each must be executable)

| Mission requirement | Acceptance case | Phase |
|---|---|---|
| Cinematic IR | one mixed-duration sequence (e.g. 6/9/12 s) with timed camera, action, transition and audio cues validates, plans, assembles, checks and resumes | P5-5 |
| Scene fidelity | the six-shot fixture's generated scenes differ in geometry and blocking per shot; visual evidence archived separately from script assertions | P2-5 |
| Character consistency | one character version reused in ≥2 shots, proven in the provider payload and in the resulting media evidence | P4-3 |
| Provider independence | video swap demonstrated by the mock adapter at P3; image and TTS remain vendor-bound unless a later phase adds adapters — stated in release criteria, not implied | P3, P7 |
| Semantic QA | evaluator calibrated against a human-labeled set; provenance and confidence recorded; review catches failures across adjacent shots | P5-2 |
| Financial safety | every new paid path passes the same preflight/reserve/unknown tests, including process death before and after the provider ID is saved | P3-1, P4-2 |
| Automation | n8n duplicate-delivery test proves no double spend; approval binds plan+budget+run | P6-2 |
| Benchmark | paired previz-only and end-to-end arms; single-run uncertainty or repetitions reported | P7 |

## 5. Benchmark protocol

Design: paired comparisons, one variable per pair. Previz-only and end-to-end are separate
protocols; an arm that changes renderer **and** execution is reported as a combined change, not
attributed to one.

Controls held constant across arms: script and narration, reference assets (or explicit
"none"), output resolution/fps/duration, retry policy, model version, and audio. Offline
dependency provisioning (npm/npx cache, package pins) is stated per arm.

Measurements: previz wall time, resource use, agent tokens, provider cost from receipts,
generation latency, failed submissions, regeneration cost, human minutes, blind rubric score.
Cost metric: **USD per accepted finished second, including failed attempts**.

Uncertainty: at least two repetitions per affordable arm; if only one run is affordable, report
"single run, no repetition" and do not claim a stable difference. Reviewer disagreement: two
independent reviewers, disagreements above one rubric point are adjudicated by a third or
reported as unresolved.

Arms: A (Sculta still control), B (Blender/JANCTION + IR geometry), C (Three.js + HyperFrames),
D (best previz + reference assets), E (best arm + alternative video provider). Each arm runs
only with a stated budget and the user's explicit approval for that arm.

## 6. Release gates (independent of the weighted score)

Spend safety, content approval, artifact integrity and recovery are gates, not points. A phase
cannot ship if any gate test fails, whatever its scorecard number.

## 7. Architecture decision records

ADR-001 IR v2 · ADR-002 previz renderer interface · ADR-003 Three.js/HyperFrames verdict ·
ADR-004 reference asset contract · ADR-005 video provider interface and quoting ·
ADR-006 quality scoring and human checkpoint · ADR-007 regeneration and invalidation ·
ADR-008 approval/resume contract v2 · ADR-009 n8n worker boundary.

## 8. Explicit non-goals

- No service split of `long_pipeline.py` for its own sake.
- No new paid subscription before P7 shows a benefit.
- No live n8n workflow edit; duplicates only.
- No local-render default without measurement.
- No AI score used as quality proof without human confirmation.
- No variable-duration paid execution before P5-5 and P1-0 tests pass.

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
 succeeded in 709ms:
# Quality Scorecard — Baseline 2026-12-10 (rev 2)

Rev 2 after Codex round 1. Changes: separate **inspected capability** from **measured output**;
add observable anchors; keep blocked dimensions unscored; publish the weight rationale; treat
spend safety, content approval, integrity and recovery as **release gates**, not points.

## 1. Release gates (pass/fail, independent of any score)

| Gate | Status | Evidence |
|---|---|---|
| Spend safety, series path | **PASS** | reserve-before-spend, preflight balance gate, unknown reconciliation (`long_pipeline.py:527-643`, `2191-2288`) |
| Spend safety, standalone `pipeline.py` | **FAIL (open)** | no ledger, reservation or preflight (audit F-24) |
| Content approval | **CONDITIONAL** | missing `REVIEW.md` skips the gate; missing digests fall back to current files (F-25) |
| Artifact integrity | **PASS** | hash-bound previz/clips, substitution refused (`1168-1205`, `1634-1681`) |
| Recovery | **PASS with caveat** | snapshot/resume; KIE attempt-2 terminal failure can stay `intent` (F-26) |

A phase cannot ship if any gate regresses, whatever the weighted score says.

## 2. Scoring anchors (applied to every dimension)

| Band | Meaning |
|---|---|
| 0–25 | absent or contradicted by source |
| 26–50 | partial, manual, or untested in the real path |
| 51–75 | implemented and tested offline, not exercised live |
| 76–90 | implemented, tested, and exercised on a real run with recorded evidence |
| 91–100 | implemented, tested, live-exercised, independently reviewed, and regression-guarded |

Exact scores below are the midpoint of the band their evidence supports; they are not
measurements.

## 3. Inspected capability (source, tests, dry runs)

| # | Dimension | Weight | Score | Weighted | Evidence |
|---|---|---|---|---|---|
| 4 | Prompt compilation | 7 | 30 | 2.10 | labeled clauses + constant suffix; no provider compilation, no reference tags (F-07) |
| 5 | Rendering reliability | 6 | 55 | 3.30 | normalize/validate every artifact; 2-attempt cap; never live (F-18) |
| 6 | Provider flexibility | 6 | 15 | 0.90 | KIE only; no interface (F-08) |
| 7 | Cost efficiency | 8 | 60 | 4.80 | dry-run estimates, not receipts; fixed 15 s and single provider block optimization (F-05, F-20) |
| 8 | Financial safety | 10 | 80 | 8.00 | strong series ledger; deducted for standalone bypass (F-24), conditional content gate (F-25), overage commit, attempt-2 loop (F-26) |
| 9 | Security | 7 | 85 | 5.95 | CDN allowlist, path guards, redaction; credential rotation is a repo-level open item |
| 10 | Recovery | 7 | 80 | 5.60 | snapshot/hash resume; F-26 loop; never exercised on a live failure |
| 11 | Automation | 4 | 25 | 1.00 | no cinematic invocation in checked-in workflows (F-14) |
| 12 | Dashboard usability | 5 | 45 | 2.25 | plan/preflight/run; no timeline, assets, review, preview (F-15) |
| 13 | Maintainability | 4 | 50 | 2.00 | 2,507-line core, duplicated price constants, many unencoded subprocess calls (F-12, F-13) |
| 14 | Test coverage | 4 | 70 | 2.80 | 129 offline tests; no end-to-end or live-path test |
| 15 | Documentation | 2 | 65 | 1.30 | strong trail; README count fixed, status lines pending; `plan_hash` naming (F-11, F-22) |
| 16 | Reproducibility (offline) | 2 | 65 | 1.30 | deterministic dry runs and hashes; no live artifact to reproduce |
| | **Assessed capability** | **72** | | **41.30** | **57.4/100 normalised to assessed weight** |

## 4. Measured output (not scored yet)

| # | Dimension | Weight | Status | Why |
|---|---|---|---|---|
| 1 | Cinematic quality | 10 | **BLOCKED** | no completed episode exists |
| 2 | Scene fidelity | 10 | **BLOCKED** | no rendered previz with scene-specific geometry yet |
| 3 | Character consistency | 8 | **BLOCKED** | no reference system and no generated media |

These three carry no provisional points. They become scorable only after a completed, approved
episode and the Phase 2/4 benchmarks. **Mission total: pending** until then.

## 5. Weight rationale and double-counting

Weights (sum 100): cinematic 10, scene fidelity 10, character consistency 8, prompt compilation
7, rendering reliability 6, provider flexibility 6, cost efficiency 8, financial safety 10,
security 7, recovery 7, automation 4, dashboard 5, maintainability 4, test coverage 4,
documentation 2, reproducibility 2.

- **Cinematic quality** measures the finished, published-level output.
- **Scene fidelity** measures whether previz geometry and camera express the shot — an input to
  output, measured on previz artifacts, not on the final video.
- **Character consistency** measures identity across shots — measured on reference bindings and
  generated media, not on overall quality.
Each has a distinct artifact and is not counted twice.

## 6. How a score may move

Only by new evidence: a test, a receipt, a measurement, an archived render, or a human review.
Self-assessment and model scores never raise a dimension. A dimension may drop when new evidence
contradicts it; that is the intended behaviour.

## 7. Targets by phase

| After | Expected movement |
|---|---|
| P0 | Documentation 65→75; maintainability 50→55 |
| P1 | Contract gates: content approval CONDITIONAL→PASS; financial safety 80→88 |
| P2 | Scene fidelity becomes scorable (previz artifacts) |
| P3 | Provider flexibility 15→45 (mock adapter, protocol) |
| P4 | Character consistency becomes scorable |
| P5 | Rendering reliability and recovery become measurable on real repair runs |
| P6 | Automation 25→55; dashboard 45→70 |
| P7 | Output dimensions scorable for the first time; mission total published |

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
 succeeded in 1523ms:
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
92: 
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
 succeeded in 1988ms:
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
596: 
597: def mark_unknown(ledger, key):
598:     for entry in ledger["entries"]:
599:         if entry["key"] == key and entry["state"] == "intent":
600:             entry["state"] = "unknown"
601:             return
602:     raise KeyError("no open intent for " + key)
603: 
604: 
605: def find_entry(ledger, key):
606:     for entry in reversed(ledger["entries"]):
607:         if entry["key"] == key:
608:             return entry
609:     return None
610: 
611: 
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
 succeeded in 8142ms:
pipelines/blender_kie/pipeline.py:269:                result = subprocess.run(command, input=b"", capture_output=True, text=True)
pipelines/blender_kie/long_pipeline.py:213:    if not dry_run and voice_id == "REPLACE_ME":
pipelines/blender_kie/long_pipeline.py:368:def _sha256_lf(path):
pipelines/blender_kie/long_pipeline.py:712:    return subprocess.run(command, capture_output=True, text=True, check=True,
pipelines/blender_kie/long_pipeline.py:853:        capture_output=True, text=True,
pipelines/blender_kie/long_pipeline.py:867:        capture_output=True, text=True,
pipelines/blender_kie/long_pipeline.py:884:        capture_output=True, text=True,
pipelines/blender_kie/long_pipeline.py:955:    return "" if value == "REPLACE_ME" else value
pipelines/blender_kie/long_pipeline.py:965:    if voice_id and voice_id != "REPLACE_ME":
pipelines/blender_kie/long_pipeline.py:967:    if voice_id == "REPLACE_ME":
pipelines/blender_kie/long_pipeline.py:972:            "voice.voice_id is REPLACE_ME and ELEVENLABS_VOICE_ID is not set")
pipelines/blender_kie/long_pipeline.py:1016:                               text=True)
pipelines/blender_kie/long_pipeline.py:1040:        capture_output=True, text=True,
pipelines/blender_kie/long_pipeline.py:1061:                                capture_output=True, text=True, timeout=60)
pipelines/blender_kie/long_pipeline.py:1094:    result = subprocess.run(command, capture_output=True, text=True)
pipelines/blender_kie/sculta_previz.py:52:            capture_output=True, text=True, timeout=30)
pipelines/blender_kie/sculta_previz.py:76:        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
pipelines/blender_kie/sculta_previz.py:108:        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
pipelines/blender_kie/forma_preview.py:90:    result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
docs/VIDEO_INTELLIGENCE_PACKAGE.md:96:| `C-11` | Description | Final 25s 1080p film cost 100 HappyWan credits. | Financial | **Partially supported / Discrepancy** | Low-Medium | `E-05`: Official rate for 45s 1080p is 303.75 credits (6.75 cr/s -> ~168.75 cr for 25s); 100 credits suggests promo/discount or lower-res/shorter run. |
ref: refs/heads/main
False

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
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'hyperframes|Migration-Guide|seedance-2-fast|happy-wan-on-higgsfield|about-claude/pricing' docs -g '"'!**/claude-code/**'"' -m 4; Get-ChildItem docs -Filter '*JEV*' | Select-Object -ExpandProperty Name; Get-Content .git/refs/heads/main -ErrorAction SilentlyContinue" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'raw-byte|\\b402\\b|Sculta|missing.*key|JANCTION' pipelines/blender_kie/series -g REVIEW.md -m 18; rg -n 'rendered|live|preflight|fallback' README.md -m 20; rg -n 'references|REFERENCE_HOSTS|music|text=True' pipelines/blender_kie/build_scene.py pipelines/blender_kie/long_pipeline.py -m 14" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$p=Get-Content pipelines/blender_kie/long_pipeline.py; foreach($ranges in @('"'55,62','291,315','932,991','1583,1591','1767,1813','2225,2258')) { "'$a,$b=$ranges.Split('"','); foreach("'$i in ([int]$a..[int]$b)) { '"'{0}: {1}' -f "'$i,$p[$i-1] } }' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 503ms:
55: JANCTION_GPU_SECONDS_PER_FRAME = 0.525
56: JANCTION_JPY_PER_GPU_SECOND = 0.1
57: JPY_PER_USD = 3.83 / 605  # measured: 605 JPY for 32 x 360 frames
58: KIE_BILLED_SECONDS_PER_TASK = 30
59: KIE_CREDITS_PER_SECOND = 2.4  # seedance-2-mini 480p with video reference
60: USD_PER_CREDIT = 0.005
61: KIE_TASK_CREDITS = KIE_BILLED_SECONDS_PER_TASK * KIE_CREDITS_PER_SECOND  # 72
62: TTS_USD_PER_CREDIT = 0.0002  # ElevenLabs Starter: $6 / 30,000 credits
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
952: def _voice_env_id():
953:     """ELEVENLABS_VOICE_ID, treating the placeholder as unset."""
954:     value = os.environ.get("ELEVENLABS_VOICE_ID", "").strip()
955:     return "" if value == "REPLACE_ME" else value
956: 
957: 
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
976: def elevenlabs_tier(key):
977:     return elevenlabs_account(key)[1]
978: 
979: 
980: def elevenlabs_remaining(key):
981:     return elevenlabs_account(key)[0]
982: 
983: 
984: def elevenlabs_account(key):
985:     """Remaining characters and plan tier from a single subscription call."""
986:     requests = _requests()
987:     response = requests.get(ELEVEN_SUBSCRIPTION, headers={"xi-api-key": key}, timeout=60)
988:     response.raise_for_status()
989:     body = response.json()
990:     remaining = int(body.get("character_limit", 0)) - int(body.get("character_count", 0))
991:     return remaining, str(body.get("tier", "")).lower()
1583: def _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key):
1584:     previz = _previz_path(run_dir, ordinal)
1585:     url = ensure_reference(uploads, approval["run_uuid"], ordinal, previz, kie_key)
1586:     _write_json(Path(run_dir) / "uploads.json", uploads)
1587:     derived = derive_scene_spec(series, segment)
1588:     derived["kie"] = dict(series["kie"])
1589:     return pipeline.kie_payload(derived, url)
1590: 
1591: 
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
 succeeded in 1617ms:
docs\RESEARCH-REGISTER-2026-12-10.md:16:| R-01 | HyperFrames (`heygen-com/hyperframes`, Apache-2.0) renders HTML/Three.js to MP4 with headless Chrome + FFmpeg | Reproducible document (repo metadata) | **Confirmed** | github.com/heygen-com/hyperframes README v0.6.66; hyperframes.heygen.com/guides/skills | `engines.node` is `>=22`, not `>=22.19`; the stricter figure appears only in third-party notes |
docs\RESEARCH-REGISTER-2026-12-10.md:17:| R-02 | HappyWan exists on Higgsfield as an Alibaba model (formerly "Black Falcon"), 2–45 s, 480p/720p/1080p, native audio, References mode with ≤50 images / ≤10 videos / ≤10 audio | **Vendor-reported capability** | **Reported, not independently tested** | higgsfield.ai/blog/happy-wan-on-higgsfield, 2026-12-07 | Capabilities are the vendor's; no API call verified limits, audio, or reference counts |
docs\RESEARCH-REGISTER-2026-12-10.md:20:| R-05 | Claude Opus 5.5: $4/MTok in, $20/MTok out, $0.20/MTok cache read | Reproducible document (pricing page) | **Confirmed** | platform.claude.com/docs/en/about-claude/pricing | 5-min cache write $5/MTok, 1-hour $8/MTok, batch 50% off |
docs\RESEARCH-REGISTER-2026-12-10.md:21:| R-06 | KIE models `bytedance/seedance-2-mini` and `seedance-2-5` accept `reference_video_urls` / `reference_image_urls` with `@image1`/`@video1`; mini duration 4–15 s, 2.5 duration 4–30 s | Reproducible document (provider docs) + **unverified production behaviour** | **Documented; production limit unresolved** | docs.kie.ai/cn/market/bytedance/seedance-2-mini.md; docs.kie.ai/market/bytedance/seedance-2-fast.md | 4–15 s and ≤3 reference videos (≤15 s total) are what the docs say; the repo validates 4–30 for all models (`pipeline.py:63-64`). **Confirm with one live, low-cost call before relying on it**; that call needs budget approval |
docs\VIDEO_INTELLIGENCE_PACKAGE.md:18:  - **Step 0 (Tooling):** Claude Code + Three.js + HyperFrames (`heygen-com/hyperframes`) + Higgsfield MCP.
docs\VIDEO_INTELLIGENCE_PACKAGE.md:69:- **`E-04`** | HyperFrames Official Site | `https://hyperframes.heygen.com` | High | Verified Apache-2.0 open-source HTML/CSS/GSAP-to-MP4 engine (`github.com/heygen-com/hyperframes`), Node 22.19+ & FFmpeg, `npx skills add heygen-com/hyperframes`.
docs\VIDEO_INTELLIGENCE_PACKAGE.md:70:- **`E-05`** | HappyWan on Higgsfield Blog (Dec 7, 2026) | `https://higgsfield.ai/blog/happy-wan-on-higgsfield` | High | Verified 2–45s clips, 480p/720p/1080p, native audio, 4 modes (References, Frames, Edit, Extend), 50 images / 10 videos / 10 audio max, pricing (5s 720p = 17.5 credits; 45s 1080p = 303.75 credits; ~$59 / 1,200 credits).
docs\VIDEO_INTELLIGENCE_PACKAGE.md:75:- **`E-10`** | Anthropic Claude API Pricing Docs | `https://platform.claude.com/docs/en/about-claude/pricing` | High | Claude Opus 5.5: $4/MTok input, $20/MTok output, $0.20/MTok cache read (0.05x).
JEV-VIDEO-MODEL-SCORE-2026-12-04.md
jev-video-models-2026-12-04.csv
fa5067f5a35cea7023994c60841b10be87d51fd4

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
 succeeded in 2629ms:
pipelines/blender_kie/series\business-collapse-001\REVIEW.md:16:- Authorization: script review only. No render, no TTS call, no KIE/JANCTION call, no spend.
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:14:- Authorization: local validation only. No render, no TTS call, no KIE/JANCTION call, no spend.
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:21:- `short_pipeline.py plan --dry-run` exit 0: 6 JANCTION jobs, 6 KIE tasks, 6 TTS requests.
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:25:- Estimated dry-run cost: $3.14 (JANCTION $0.72, KIE $2.16, TTS $0.27), within the $20 budget.
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:49:  browsing, provider calls, TTS, KIE/JANCTION calls, render, or spend. Factual assessment uses
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:156:  - short_pipeline.py plan --dry-run exit 0: 6 JANCTION jobs, 6 KIE tasks, 6 TTS requests,
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:177:  No web browsing, provider calls, balance probes, TTS, KIE/JANCTION calls, rendering, or
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:229:- Current raw-byte script SHA256:
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:233:- Current raw-byte series JSON SHA256:
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:295:  - short_pipeline.py plan --dry-run exit 0: 6 JANCTION jobs, 6 KIE tasks, 6 TTS requests,
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:319:  browsing, provider calls, balance probes, TTS, KIE/JANCTION calls, rendering, or spend.
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:338:- Current raw-byte script SHA256:
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:342:- Current raw-byte series JSON SHA256:
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:431:- Current raw-byte (LF-canonical) script SHA256:
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:433:- Current raw-byte (LF-canonical) series JSON SHA256:
pipelines/blender_kie/series\business-collapse-short-001\REVIEW.md:440:KIE or JANCTION submission, no render, no spend. The 402 evidence from 2026-12-07 stands.
3:n8n workflows for AI short-form video, plus a cloud-rendered 8-minute long-form pipeline.
51:Status: built and independently reviewed; **no full live 8-minute run yet**. The episode still
81:The instance at <https://n8n.youcisla.dev> owns the live workflows; this repo mirrors them.
pipelines/blender_kie/build_scene.py:13:REFERENCE_HOSTS = {
pipelines/blender_kie/build_scene.py:29:    if host not in REFERENCE_HOSTS:
pipelines/blender_kie/build_scene.py:35:def _validate_references(references):
pipelines/blender_kie/build_scene.py:36:    if references is None:
pipelines/blender_kie/build_scene.py:38:    if not isinstance(references, list):
pipelines/blender_kie/build_scene.py:39:        raise ValueError("references must be a list")
pipelines/blender_kie/build_scene.py:40:    for index, reference in enumerate(references):
pipelines/blender_kie/build_scene.py:42:            raise ValueError(f"references[{index}] must be an object")
pipelines/blender_kie/build_scene.py:45:                raise ValueError(f"references[{index}].{key} is required")
pipelines/blender_kie/build_scene.py:49:                f"references[{index}].kind must be one of "
pipelines/blender_kie/build_scene.py:67:    _validate_references(spec.get("references"))
pipelines/blender_kie/long_pipeline.py:7:  4. render 32 x 15 s Seedance 2 Mini 480p clips on KIE from the previz references
pipelines/blender_kie/long_pipeline.py:181:def validate_series(series, dry_run=False, check_music=True,
pipelines/blender_kie/long_pipeline.py:223:    music = series.get("music")
pipelines/blender_kie/long_pipeline.py:224:    if music is not None and check_music:
pipelines/blender_kie/long_pipeline.py:225:        if (not isinstance(music, str) or "://" in music
pipelines/blender_kie/long_pipeline.py:226:                or music[:1] in ("\\", "/")):
pipelines/blender_kie/long_pipeline.py:227:            raise ValueError("music must be a local file path, not a URL or network share")
pipelines/blender_kie/long_pipeline.py:228:        if not Path(music).expanduser().is_file():
pipelines/blender_kie/long_pipeline.py:229:            raise ValueError("music file does not exist: " + music)
pipelines/blender_kie/long_pipeline.py:275:                    "negative_prompt", "palette", "references")
pipelines/blender_kie/long_pipeline.py:463:    music = series.get("music")
pipelines/blender_kie/long_pipeline.py:464:    music_sha = None
pipelines/blender_kie/long_pipeline.py:465:    if music:
pipelines/blender_kie/long_pipeline.py:466:        captured = run_dir / ("music" + Path(music).suffix.lower())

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
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'test_.*(unknown|reconcile|preflight|hash|ledger|retry|approval|cancel)' pipelines/blender_kie/tests dashboard/tests | Select-Object -First 55" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'theme|eye|build_scene_script|CAMERA_MOVES|FRAMES|track.target' pipelines/blender_kie/build_scene.py; rg -n 'C-11|E-04|E-05|E-10' docs/VIDEO_INTELLIGENCE_PACKAGE.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'RETRY_RESERVE_FRACTION|def submit|reserve\\(|max_yen_per_job|force|--assemble' pipelines/blender_kie/long_pipeline.py | Select-Object -Last 35; rg -n -i 'janction|blender gpu|402|sculta' tasks/DASHBOARD-SHORT/claude-codex.md | Select-Object -Last 15" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 1278ms:
pipelines/blender_kie/tests\test_long_pipeline.py:251:    def test_budget_refuses_the_second_retry_before_sending(self):
pipelines/blender_kie/tests\test_long_pipeline.py:257:    def test_unknown_outcome_blocks_continuation(self):
pipelines/blender_kie/tests\test_long_pipeline.py:441:    def test_failed_attempt_is_recorded_as_failed_and_needs_a_retry(self):
pipelines/blender_kie/tests\test_long_pipeline.py:496:    def test_janction_unresolved_outcome_does_not_spend_a_retry(self):
pipelines/blender_kie/tests\test_long_pipeline.py:512:    def test_failed_report_does_not_overwrite_the_accepted_final_hash(self):
pipelines/blender_kie/tests\test_long_pipeline.py:533:    def test_approved_music_is_hash_checked(self):
pipelines/blender_kie/tests\test_long_pipeline.py:625:    def test_checking_report_does_not_promote_the_candidate_hash(self):
pipelines/blender_kie/tests\test_long_pipeline.py:715:    def test_tts_attempts_use_ledger_state(self):
pipelines/blender_kie/tests\test_short_pipeline.py:93:    def test_short_approval_binds_plan_short(self):
pipelines/blender_kie/tests\test_short_pipeline.py:110:    def test_budget_refuses_the_second_retry_before_sending(self):
pipelines/blender_kie/tests\test_short_pipeline.py:116:    def test_unknown_outcome_blocks_continuation(self):
pipelines/blender_kie/tests\test_short_pipeline.py:176:    def test_sculta_approval_is_pinned_for_resume(self):
pipelines/blender_kie/tests\test_short_pipeline.py:194:    def test_provider_402_releases_the_reservation_instead_of_unknown(self):
pipelines/blender_kie/tests\test_short_pipeline.py:212:    def test_resume_after_402_reserves_the_retry_before_it_spends(self):
pipelines/blender_kie/tests\test_short_pipeline.py:297:    def test_review_binding_reads_verdict_and_recorded_hashes(self):
pipelines/blender_kie/tests\test_short_pipeline.py:341:    def test_render_refuses_a_series_edited_after_approval(self):
pipelines/blender_kie/tests\test_short_pipeline.py:386:    def test_preflight_report_flags_the_free_tier(self):
pipelines/blender_kie/tests\test_short_pipeline.py:401:    def test_render_preflight_failure_leaves_no_approval(self):
pipelines/blender_kie/tests\test_short_pipeline.py:424:    def test_reconcile_records_the_real_charge(self):
dashboard/tests\probe_test.py:34:    def test_probe_preflight_always_returns_a_report(self):

hook: PostToolUse
 succeeded in 1503ms:
7:CAMERA_MOVES = {"orbit", "push", "pan", "static"}
68:    if spec.get("camera_move") not in CAMERA_MOVES:
69:        raise ValueError("camera_move must be one of " + ", ".join(sorted(CAMERA_MOVES)))
90:def build_scene_script(spec):
107:FRAMES = {frames}
127:scene.frame_end = FRAMES
187:track.target = target
191:for frame, position in ((1, CAM_START), (FRAMES, CAM_END)):
53:| `S-03` | `02:02–03:25` | The Tools | Step 0 stack: Three.js (installed by Claude Code), HyperFrames (headless HTML/Three.js-to-video engine), Higgsfield MCP (image + video gen). Claims HappyWan is #1 on Higgsfield Video Arena ahead of Seedance 2.5 ("Cance 2.5") and cheaper, capped at 1080p vs. 4K. Shows Higgsfield MCP install UI. | Tool stack slide, Video Arena leaderboard, Higgsfield.ai MCP install page. | `E-02`, `E-04`, `E-05`, `E-06`, `E-08` |
56:| `S-06` | `06:41–08:30` | Step 3: References | Uses Higgsfield MCP with Nano Banana 3 (or GPT Image 2.6) to generate character sheets and empty location plates from the shot list + grey-box video. Notes HappyWan accepts up to 50 images and 10 videos. | Reference-generation prompt template; generated character/location sheets. | `E-02`, `E-05`, `E-09` |
57:| `S-07` | `08:30–09:54` | Step 4: The Prompt | Combines Three.js video + character/location images into a dense prompt (~11,000 chars) tagging `@video1`, `@image1`, etc., plus visual design, audio design, and exclusions. Recommends manual review before submitting; suggests 480p test runs to save credits. | 11,000-char prompt template & example. | `E-02`, `E-05` |
59:| `S-09` | `11:09–12:26` | What It Cost | Cost/time breakdown on Claude Opus 5.5: Three.js (~40m build, 14m edit, 54m total, 3M tokens, $11.48) vs. Blender (75m build, 18m edit, 94m total, 47M tokens, $15). Explains 47M vs 3M token gap via cache reads. | Cost/token comparison table; final side-by-side videos. | `E-02`, `E-10` |
69:- **`E-04`** | HyperFrames Official Site | `https://hyperframes.heygen.com` | High | Verified Apache-2.0 open-source HTML/CSS/GSAP-to-MP4 engine (`github.com/heygen-com/hyperframes`), Node 22.19+ & FFmpeg, `npx skills add heygen-com/hyperframes`.
70:- **`E-05`** | HappyWan on Higgsfield Blog (Dec 7, 2026) | `https://higgsfield.ai/blog/happy-wan-on-higgsfield` | High | Verified 2–45s clips, 480p/720p/1080p, native audio, 4 modes (References, Frames, Edit, Extend), 50 images / 10 videos / 10 audio max, pricing (5s 720p = 17.5 credits; 45s 1080p = 303.75 credits; ~$59 / 1,200 credits).
75:- **`E-10`** | Anthropic Claude API Pricing Docs | `https://platform.claude.com/docs/en/about-claude/pricing` | High | Claude Opus 5.5: $4/MTok input, $20/MTok output, $0.20/MTok cache read (0.05x).
86:| `C-01` | `00:25–00:45` | Three.js + Claude + HyperFrames can produce 3D grey-box reference videos without opening Blender. | Technical | **Independently verified** | High | `E-04`, `E-08`, `E-11`: HyperFrames renders HTML/Three.js to MP4 via Headless Chrome + FFmpeg. |
89:| `C-04` | `02:08–02:18` | HyperFrames is the underlying engine enabling Claude to code/render Three.js videos. | Technical | **Independently verified** | High | `E-04`: HyperFrames (`heygen-com/hyperframes`) provides agent skills and CLI (`npx hyperframes render`) to convert HTML/JS to MP4. |
90:| `C-05` | `02:36–03:05` | HappyWan is #1 on Higgsfield Video Arena ahead of Seedance 2.5 ("Cance 2.5") and cheaper, capped at 1080p vs. 4K. | Performance / Financial | **Independently verified** | High | `E-05`, `E-07`: Leads blind Arena (1194 vs 1152 Elo; 58% win rate), capped at 1080p; caveats: Seedance 2.5 leads acting & V2V, and Video Arena is a Higgsfield-hosted benchmark. |
92:| `C-07` | `08:16–08:25` | HappyWan accepts up to 50 reference images and 10 reference videos. | Technical | **Independently verified** | High | `E-05`: Official Higgsfield docs confirm 50 images, 10 videos (45s max total), 10 audio clips (45s max total). |
95:| `C-10` | `11:15–11:55` | Opus 5.5 cost $11.48 (3M tokens) for Three.js vs. $15 (47M tokens) for Blender due to cache reads. | Financial | **Partially supported** | Medium | `E-10`: Opus 5.5 cache reads are $0.20/MTok (5% of $4/MTok input), making 47M tokens ~\$15 plausible; exact token/cache split not shown. |
96:| `C-11` | Description | Final 25s 1080p film cost 100 HappyWan credits. | Financial | **Partially supported / Discrepancy** | Low-Medium | `E-05`: Official rate for 45s 1080p is 303.75 credits (6.75 cr/s -> ~168.75 cr for 25s); 100 credits suggests promo/discount or lower-res/shorter run. |
141:- **Sponsorship & Benchmark Bias:** Video is sponsored by Higgsfield (`E-01`). Video Arena is a Higgsfield-operated leaderboard, and HappyWan credit costs vary by plan/promo (`E-05`).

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
 succeeded in 2152ms:
66:RETRY_RESERVE_FRACTION = 0.10
527:def reserve(ledger, approved_usd, key, usd, stage, ordinal, attempt=1,
745:        f"fps={FPS},scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=decrease,"
1168:def stage_previz(run_dir, series, approval, ledger_path, max_yen_per_job):
1244:            estimate_value = janction_estimate(scene, max_yen_per_job)
1247:                reserve(ledger, approval["approved_budget_usd"], key, ceiling_usd,
1482:            reserve(ledger, approval["approved_budget_usd"], key, usd, "tts", ordinal, attempt)
1693:    def submit(ordinal, segment, key, attempt):
1696:            reserve(ledger, approval["approved_budget_usd"], key, usd, "kie", ordinal, attempt)
2154:    retry_reserve = other_usd * RETRY_RESERVE_FRACTION
2245:        need = pending["kie_tasks"] * KIE_TASK_CREDITS * (1 + RETRY_RESERVE_FRACTION)
2270:        need = pending["previz_yen"] * (1 + RETRY_RESERVE_FRACTION)
608:  JANCTION balance is topped up by at least 24.74 JPY.
611:## 2026-12-07 — Claude Code (sculta previz provider; first live run)
614:  provider. New `pipelines/blender_kie/sculta_previz.py` renders the blockout still with
615:  sculta-3d (`npx -p sculta-3d@0.4.6`, external GPL-3.0 subprocess, no vendoring) and turns it
619:- Provider plumbing: `--previz-provider janction|sculta` on plan/render; approval.json pins the
620:  provider; resume reads it; `estimate`/`plan_summary` zero the JANCTION units only in sculta
621:  mode; `_preflight` requires npx instead of janction-render and skips the JANCTION key and
622:  balance gate; `pending_work` ignores local previz. Default (janction) output stays
624:- Tests: 116 offline Python tests pass (7 new sculta/402 tests). Dry run in sculta mode:
625:  6 KIE tasks, 432 credits, 1,244 chars, $2.41, zero JANCTION.
627:  --previz-provider sculta`: all six previz clips rendered locally and recorded; the run
628:  stopped in the ElevenLabs stage with a real HTTP 402. Diagnostic probes (1 char, configured
631:  `dashboard/evidence/provider-402.json`. No KIE call and no paid charge occurred.
634:  failed entry; 5xx/network errors still stop as unknown. The existing run's 402 entry was
637:  previz locally, generates voice, runs the six KIE tasks, assembles, and checks. KIE 1402.5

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
codex
## Verified SHA‑256 hashes

All four local files matched the supplied hashes byte for byte.

| File | SHA‑256 |
|---|---|
| `docs/AUDIT-2026-12-10.md` | `1e6d6505d7d3ad34668ca1d86fbee0f38e5bd3edf60a10bc9d22a05549064ee6` |
| `docs/MIGRATION-PLAN-2026-12-10.md` | `271da91c0959f67dfaf7ce19c821ccf96231d1b2b2c6daff4e2cc4c59f88ac0c` |
| `docs/SCORECARD-2026-12-10.md` | `8a694e3aa39b1c682ea3ea70f50f366ad36f33ab6784ff440a691e66946c1167` |
| `docs/RESEARCH-REGISTER-2026-12-10.md` | `59d8684829236df921f92767d4ecba41549400a6a2b835538bec94628cb70bcb` |

I used local source, fixtures, and recorded evidence. I made no edits or network calls and ran no providers. The test counts remain prior-run evidence.

## Round‑2 findings

1. **P0 — Model capabilities and quoting remain underspecified.** Rev 2 removes the blanket duration clamp from the plan, requires a shared quote function, and defers variable-duration paid execution. The 2.5 row still says “per provider docs” for reference limits and “as above” for billing. R‑06 still cites a `seedance-2-fast` URL for the `seedance-2-5` claim, with no preserved extract establishing that they share a contract. The local code confirms the model-blind 4–30 s check and the current Mini tariff assumption only. The standalone command can run JANCTION and upload to KIE before `kie_payload` validates the request. The two published prices are base estimates, while preflight includes retry exposure. **Required change.** Establish exact-model rules for duration, reference types/counts/durations, and billing, or fail closed for unverified combinations. Name both entry points in the pre-spend validation tests. Define how the same quote calculation distinguishes base estimate, retry allowance, and per-attempt reservation, preserving the two fixture estimates. Specify the separately approved Mini qualification probe and what its result can establish. [Migration plan §1](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:30) · [Standalone submission order](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/pipeline.py:253) · [Preflight retry allowance](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2234)

2. **P0 — The adapter release gate still permits incomplete spend and recovery handling.** F‑24 and F‑26 correctly identify the standalone bypass and stuck second attempt. The audit’s summary still says an unknown outcome is recorded and blocks resume until reconciliation. The implementation checks by stage, can replay a JANCTION intent with the same key, and can poll a KIE intent with a saved task ID. A crash can also leave an unresolved `intent`. P3‑1 requires documentation and payload parity, P3‑4 exercises some failure cases on a mock, and §4 adds process death before and after the provider ID. These provisions still leave no executable release criterion covering every new paid path. **Required change.** Correct the audit summary and name the task that owns standalone hardening or keeps that path outside the new paid surface. Make the shared gate mandatory for video, references, paid evaluation, and repair. Require coverage for cancellation, charged terminal failure, overage with further spending blocked, unknown charge, low balance, exhausted retry, concurrent resume, and both crash windows. Preserve preflight before committing a new run’s approval. [Audit spend summary](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:74) · [Stage-scoped recovery](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:612) · [Financial acceptance](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:158)

3. **P0 — P1‑4 lists what to bind but leaves the approval and resume protocol open.** F‑25 matches `review_binding` and `command_render`. P1‑4 removes current-file fallback for v2, and P5 adds candidate-bound approval and append-only promotion. P1‑4 still leaves open which persisted bytes constitute authorization, how the verdict and digests are tied to the same review, and how resume treats changed runtime configuration. Today, a placeholder voice can resolve from the environment, while `load_run` verifies the series snapshot and captured music and operation keys derive from the original run UUID. A v2 loader that re-resolves the voice, recompiles with a changed compiler, or treats a partial v2 write as legacy could break those guarantees. **Required change.** Specify the versioned approval manifest, canonical serialization, trusted approval source, frozen execution inputs, and atomic publication and recovery rules. Define how resume verifies and uses captured inputs, handles expiring upload URLs without changing asset identity, and preserves v1 behavior and operation IDs only for existing runs. Add acceptance tests for missing or mixed-round review digests, changed environment configuration, interrupted publication, and attempted v2 downgrade. [P1‑4](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:69) · [Review parsing](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:373) · [Persisted approval and operation keys](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:453) · [Voice resolution](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:952)

4. **P1 — The declared graph is acyclic, but its acceptance dependencies make it unbuildable as written.** I expanded the phase and range dependencies and topologically sorted all 33 task rows. The original cycle is gone from the declared edges. P7‑2 nevertheless requires real arm E receipts using an alternative provider, while P7‑3 permits the live adapter only after P7‑2. P4‑3 likewise requires resulting-media evidence before the benchmark that could produce it. P1‑1’s exit test requires the adapter delivered by its dependent P1‑2. The phase diagram also draws P2→P3 while its explanation says P2 is optional for P3. **Required change.** Separate offline integration, explicitly approved limited live qualification, paid comparison, and production promotion. Put a qualified experimental adapter before arm E and promotion after the comparison. Move the P1‑1 adapter acceptance to P1‑2 or provide a standalone v2 fixture. Identify the authorized evidence producer for P4‑3 and align the diagram with the task dependencies. [IR tasks](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:63) · [Reference-media acceptance](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:98) · [P7 and phase graph](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:125)

5. **P1 — Mission acceptance still allows narrower evidence than the stated outcomes.** The mixed-duration end-to-end case, human-labeled QA, and explicit limits on image/TTS portability address parts of round 1. P2‑5 can still pass with six generated scripts and separate still-proxy evidence despite the renderer refusing motion shots. The reference acceptance demonstrates character reuse only. The QA criteria cover adjacent shots but leave the round‑1 episode-level narrative check without an acceptance case. **Required change.** Define what the six-shot motion-capable fixture must visibly demonstrate for geometry, blocking, lighting, composition, and timed action. Give location and prop reuse concrete payload and media checks alongside character reuse. Add a human-reviewed sequence failure that exercises episode-level narrative continuity. Mark any paid or unavailable visual evidence blocked until it exists. [Previz tasks](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:74) · [Mission acceptance](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:149)

6. **P1 — Dashboard and n8n address the named failure cases only in part.** F‑14’s correction matches the workflows. `FFPmeg_practice.json` contains command nodes, and the checked-in JSON has no cinematic invocation. P6 adds authenticated approval, request-to-run mapping, replay, and restart and cancellation tests. It still leaves the critical cancellation outcome undefined. The current dashboard kills the local process tree, so the provider may still hold a running or chargeable job. The dashboard row also names a media-access contract without an acceptance test for access to an unapproved artifact. **Required change.** Require a fake-provider scenario that cancels after submission, restarts or redelivers, and safely polls or reconciles the original operation without a second spend. Define the durable authorization boundary for replay and test that media access rejects artifacts outside the approved run. [n8n command node](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/workflows/FFPmeg_practice.json:125) · [Dashboard cancellation](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/dashboard/src/main.rs:909) · [P6 acceptance](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:114)

7. **P1 — The benchmark has controls on paper but lacks executable pairs and a consistent spending rule.** Rev 2 separates previz from end-to-end metrics, specifies uncertainty and reviewer disagreement, and includes failed attempts in cost. A, B, and C still change renderer, scene construction, or execution together. No listed pair isolates scene construction on one renderer, and the arm C prerequisite proves one shot while the companion fixture spans six. The plan opens with “no phase spends money,” uses JANCTION in B, and requires paid receipts for D/E under per-arm approval. Even with the P7 dependency repaired, that wording gives no consistent route to run the paid arms. The research question about one 45 s pass versus multiple 15 s clips also changes segmentation alongside provider, while §5 says to hold duration and model version constant. **Required change.** Specify the control, treatment, fixture size, execution route, and held-constant inputs for each pair. Provide a same-renderer geometry pair or label the difference as a combined change. Define the paid exception explicitly, subject to separate capped user approval for each probe or arm. Until approval and prerequisites exist, run the offline protocol only and report paid outcomes blocked. Treat 45 s versus 15 s segmentation as a separate comparison or a combined treatment. [Plan spending rule](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:3) · [Benchmark protocol](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:162) · [Research question](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/RESEARCH-REGISTER-2026-12-10.md:47)

8. **P1 — The scorecard arithmetic checks out, but the ratings violate the stated anchors.** The assessed weights sum to 72, the contributions sum to 41.30, and the normalized figure rounds to 57.4. The mission total correctly remains pending. Most exact scores are not band midpoints. Financial safety 80, security 85, and recovery 80 fall in a band that requires recorded real-run evidence for the capability being scored. Recovery explicitly says it has never been exercised on a live failure. Cost efficiency 60 relies on dry-run estimates, and the weights section mostly repeats weights without explaining their relative importance. The scorecard also permits shipping if gates merely do not regress, while the plan says a failed gate test prevents shipping. **Required change.** Use evidence-supported bands or apply the declared midpoint rule consistently and recalculate. Leave cost efficiency unscored until measured, or score a narrower capability such as quote coverage. Tie each gate status to a defined scope, including the existing spend and recovery exceptions, and reconcile the release rule and phase targets across both documents. [Scorecard gates, anchors, and scores](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/SCORECARD-2026-12-10.md:7) · [Weight rationale and targets](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/SCORECARD-2026-12-10.md:62) · [Plan release gates](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:185)

9. **P1 — The research register qualifies several claims, but external citation closure is blocked.** R‑02–04 now distinguish vendor reports, tariffs, and benchmark provenance. R‑08 makes the tariff extrapolation conditional. The local 402 artifact and client code confirm that the failing request was TTS and the subscription call supplies tier and quota. The register states that no primary pages were preserved, and the local package contains summaries. Those summaries cannot verify the “Confirmed” external rows, the corrected HyperFrames Node requirement, or the exact-model limits in R‑06 within this review’s local-only scope. **Required change.** Attach the dated, versioned passages or preserved extracts for decision-relevant claims, with exact model, mode, and plan where applicable. Otherwise mark the claims as reported or unverified. Keep the 2.5 capability disabled until its exact-model evidence is available. [Research register](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/RESEARCH-REGISTER-2026-12-10.md:7) · [Local source summaries](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/VIDEO_INTELLIGENCE_PACKAGE.md:69) · [402 evidence](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/dashboard/evidence/provider-402.json:1)

10. **P2 — Several audit corrections match source, but the audit still contradicts its own evidence.** The local checks support the revised still-image motion description, fixed series duration versus configurable standalone duration, reference metadata and upload cache, prompt suffix call site, decoding candidates and unknown culprit, README test count, and existing negative prompts and music. The Blender template still merits an explicit citation to its fixed `TRACK_TO` target. The audit summary and comparison table still present content approval as unconditional despite F‑25. F‑18’s “no live artifact” wording conflicts with the six locally rendered Sculta previz clips recorded before the short run’s 402 stop. F‑20 points to a CSV for the billing explanation found in the companion Markdown, and the improvement list still says “two subprocess calls” after F‑12 identifies more. **Required change.** Align those rows and summaries with the cited code and local run record. Scope F‑18 to missing generated final clips and completed episodes, while recording the existing previz artifacts. Cite the Markdown billing note as historical analysis. [Audit summary and findings](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:72) · [Blender tracking target](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/build_scene.py:186) · [Recorded short run](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/tasks/DASHBOARD-SHORT/claude-codex.md:626) · [Billing note](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md:66)

VERDICT: REVISE
2026-12-10T21:36:21.575129Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=node_repl tool="turn_ended"
2026-12-10T21:36:21.575201Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=node_repl tool="turn_ended"
2026-12-10T21:36:21.575763Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=cua_repl (environment local) tool="turn_ended"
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
98,962
## Verified SHA‑256 hashes

All four local files matched the supplied hashes byte for byte.

| File | SHA‑256 |
|---|---|
| `docs/AUDIT-2026-12-10.md` | `1e6d6505d7d3ad34668ca1d86fbee0f38e5bd3edf60a10bc9d22a05549064ee6` |
| `docs/MIGRATION-PLAN-2026-12-10.md` | `271da91c0959f67dfaf7ce19c821ccf96231d1b2b2c6daff4e2cc4c59f88ac0c` |
| `docs/SCORECARD-2026-12-10.md` | `8a694e3aa39b1c682ea3ea70f50f366ad36f33ab6784ff440a691e66946c1167` |
| `docs/RESEARCH-REGISTER-2026-12-10.md` | `59d8684829236df921f92767d4ecba41549400a6a2b835538bec94628cb70bcb` |

I used local source, fixtures, and recorded evidence. I made no edits or network calls and ran no providers. The test counts remain prior-run evidence.

## Round‑2 findings

1. **P0 — Model capabilities and quoting remain underspecified.** Rev 2 removes the blanket duration clamp from the plan, requires a shared quote function, and defers variable-duration paid execution. The 2.5 row still says “per provider docs” for reference limits and “as above” for billing. R‑06 still cites a `seedance-2-fast` URL for the `seedance-2-5` claim, with no preserved extract establishing that they share a contract. The local code confirms the model-blind 4–30 s check and the current Mini tariff assumption only. The standalone command can run JANCTION and upload to KIE before `kie_payload` validates the request. The two published prices are base estimates, while preflight includes retry exposure. **Required change.** Establish exact-model rules for duration, reference types/counts/durations, and billing, or fail closed for unverified combinations. Name both entry points in the pre-spend validation tests. Define how the same quote calculation distinguishes base estimate, retry allowance, and per-attempt reservation, preserving the two fixture estimates. Specify the separately approved Mini qualification probe and what its result can establish. [Migration plan §1](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:30) · [Standalone submission order](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/pipeline.py:253) · [Preflight retry allowance](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:2234)

2. **P0 — The adapter release gate still permits incomplete spend and recovery handling.** F‑24 and F‑26 correctly identify the standalone bypass and stuck second attempt. The audit’s summary still says an unknown outcome is recorded and blocks resume until reconciliation. The implementation checks by stage, can replay a JANCTION intent with the same key, and can poll a KIE intent with a saved task ID. A crash can also leave an unresolved `intent`. P3‑1 requires documentation and payload parity, P3‑4 exercises some failure cases on a mock, and §4 adds process death before and after the provider ID. These provisions still leave no executable release criterion covering every new paid path. **Required change.** Correct the audit summary and name the task that owns standalone hardening or keeps that path outside the new paid surface. Make the shared gate mandatory for video, references, paid evaluation, and repair. Require coverage for cancellation, charged terminal failure, overage with further spending blocked, unknown charge, low balance, exhausted retry, concurrent resume, and both crash windows. Preserve preflight before committing a new run’s approval. [Audit spend summary](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:74) · [Stage-scoped recovery](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:612) · [Financial acceptance](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:158)

3. **P0 — P1‑4 lists what to bind but leaves the approval and resume protocol open.** F‑25 matches `review_binding` and `command_render`. P1‑4 removes current-file fallback for v2, and P5 adds candidate-bound approval and append-only promotion. P1‑4 still leaves open which persisted bytes constitute authorization, how the verdict and digests are tied to the same review, and how resume treats changed runtime configuration. Today, a placeholder voice can resolve from the environment, while `load_run` verifies the series snapshot and captured music and operation keys derive from the original run UUID. A v2 loader that re-resolves the voice, recompiles with a changed compiler, or treats a partial v2 write as legacy could break those guarantees. **Required change.** Specify the versioned approval manifest, canonical serialization, trusted approval source, frozen execution inputs, and atomic publication and recovery rules. Define how resume verifies and uses captured inputs, handles expiring upload URLs without changing asset identity, and preserves v1 behavior and operation IDs only for existing runs. Add acceptance tests for missing or mixed-round review digests, changed environment configuration, interrupted publication, and attempted v2 downgrade. [P1‑4](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:69) · [Review parsing](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:373) · [Persisted approval and operation keys](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:453) · [Voice resolution](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/long_pipeline.py:952)

4. **P1 — The declared graph is acyclic, but its acceptance dependencies make it unbuildable as written.** I expanded the phase and range dependencies and topologically sorted all 33 task rows. The original cycle is gone from the declared edges. P7‑2 nevertheless requires real arm E receipts using an alternative provider, while P7‑3 permits the live adapter only after P7‑2. P4‑3 likewise requires resulting-media evidence before the benchmark that could produce it. P1‑1’s exit test requires the adapter delivered by its dependent P1‑2. The phase diagram also draws P2→P3 while its explanation says P2 is optional for P3. **Required change.** Separate offline integration, explicitly approved limited live qualification, paid comparison, and production promotion. Put a qualified experimental adapter before arm E and promotion after the comparison. Move the P1‑1 adapter acceptance to P1‑2 or provide a standalone v2 fixture. Identify the authorized evidence producer for P4‑3 and align the diagram with the task dependencies. [IR tasks](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:63) · [Reference-media acceptance](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:98) · [P7 and phase graph](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:125)

5. **P1 — Mission acceptance still allows narrower evidence than the stated outcomes.** The mixed-duration end-to-end case, human-labeled QA, and explicit limits on image/TTS portability address parts of round 1. P2‑5 can still pass with six generated scripts and separate still-proxy evidence despite the renderer refusing motion shots. The reference acceptance demonstrates character reuse only. The QA criteria cover adjacent shots but leave the round‑1 episode-level narrative check without an acceptance case. **Required change.** Define what the six-shot motion-capable fixture must visibly demonstrate for geometry, blocking, lighting, composition, and timed action. Give location and prop reuse concrete payload and media checks alongside character reuse. Add a human-reviewed sequence failure that exercises episode-level narrative continuity. Mark any paid or unavailable visual evidence blocked until it exists. [Previz tasks](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:74) · [Mission acceptance](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:149)

6. **P1 — Dashboard and n8n address the named failure cases only in part.** F‑14’s correction matches the workflows. `FFPmeg_practice.json` contains command nodes, and the checked-in JSON has no cinematic invocation. P6 adds authenticated approval, request-to-run mapping, replay, and restart and cancellation tests. It still leaves the critical cancellation outcome undefined. The current dashboard kills the local process tree, so the provider may still hold a running or chargeable job. The dashboard row also names a media-access contract without an acceptance test for access to an unapproved artifact. **Required change.** Require a fake-provider scenario that cancels after submission, restarts or redelivers, and safely polls or reconciles the original operation without a second spend. Define the durable authorization boundary for replay and test that media access rejects artifacts outside the approved run. [n8n command node](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/workflows/FFPmeg_practice.json:125) · [Dashboard cancellation](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/dashboard/src/main.rs:909) · [P6 acceptance](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:114)

7. **P1 — The benchmark has controls on paper but lacks executable pairs and a consistent spending rule.** Rev 2 separates previz from end-to-end metrics, specifies uncertainty and reviewer disagreement, and includes failed attempts in cost. A, B, and C still change renderer, scene construction, or execution together. No listed pair isolates scene construction on one renderer, and the arm C prerequisite proves one shot while the companion fixture spans six. The plan opens with “no phase spends money,” uses JANCTION in B, and requires paid receipts for D/E under per-arm approval. Even with the P7 dependency repaired, that wording gives no consistent route to run the paid arms. The research question about one 45 s pass versus multiple 15 s clips also changes segmentation alongside provider, while §5 says to hold duration and model version constant. **Required change.** Specify the control, treatment, fixture size, execution route, and held-constant inputs for each pair. Provide a same-renderer geometry pair or label the difference as a combined change. Define the paid exception explicitly, subject to separate capped user approval for each probe or arm. Until approval and prerequisites exist, run the offline protocol only and report paid outcomes blocked. Treat 45 s versus 15 s segmentation as a separate comparison or a combined treatment. [Plan spending rule](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:3) · [Benchmark protocol](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:162) · [Research question](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/RESEARCH-REGISTER-2026-12-10.md:47)

8. **P1 — The scorecard arithmetic checks out, but the ratings violate the stated anchors.** The assessed weights sum to 72, the contributions sum to 41.30, and the normalized figure rounds to 57.4. The mission total correctly remains pending. Most exact scores are not band midpoints. Financial safety 80, security 85, and recovery 80 fall in a band that requires recorded real-run evidence for the capability being scored. Recovery explicitly says it has never been exercised on a live failure. Cost efficiency 60 relies on dry-run estimates, and the weights section mostly repeats weights without explaining their relative importance. The scorecard also permits shipping if gates merely do not regress, while the plan says a failed gate test prevents shipping. **Required change.** Use evidence-supported bands or apply the declared midpoint rule consistently and recalculate. Leave cost efficiency unscored until measured, or score a narrower capability such as quote coverage. Tie each gate status to a defined scope, including the existing spend and recovery exceptions, and reconcile the release rule and phase targets across both documents. [Scorecard gates, anchors, and scores](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/SCORECARD-2026-12-10.md:7) · [Weight rationale and targets](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/SCORECARD-2026-12-10.md:62) · [Plan release gates](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/MIGRATION-PLAN-2026-12-10.md:185)

9. **P1 — The research register qualifies several claims, but external citation closure is blocked.** R‑02–04 now distinguish vendor reports, tariffs, and benchmark provenance. R‑08 makes the tariff extrapolation conditional. The local 402 artifact and client code confirm that the failing request was TTS and the subscription call supplies tier and quota. The register states that no primary pages were preserved, and the local package contains summaries. Those summaries cannot verify the “Confirmed” external rows, the corrected HyperFrames Node requirement, or the exact-model limits in R‑06 within this review’s local-only scope. **Required change.** Attach the dated, versioned passages or preserved extracts for decision-relevant claims, with exact model, mode, and plan where applicable. Otherwise mark the claims as reported or unverified. Keep the 2.5 capability disabled until its exact-model evidence is available. [Research register](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/RESEARCH-REGISTER-2026-12-10.md:7) · [Local source summaries](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/VIDEO_INTELLIGENCE_PACKAGE.md:69) · [402 evidence](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/dashboard/evidence/provider-402.json:1)

10. **P2 — Several audit corrections match source, but the audit still contradicts its own evidence.** The local checks support the revised still-image motion description, fixed series duration versus configurable standalone duration, reference metadata and upload cache, prompt suffix call site, decoding candidates and unknown culprit, README test count, and existing negative prompts and music. The Blender template still merits an explicit citation to its fixed `TRACK_TO` target. The audit summary and comparison table still present content approval as unconditional despite F‑25. F‑18’s “no live artifact” wording conflicts with the six locally rendered Sculta previz clips recorded before the short run’s 402 stop. F‑20 points to a CSV for the billing explanation found in the companion Markdown, and the improvement list still says “two subprocess calls” after F‑12 identifies more. **Required change.** Align those rows and summaries with the cited code and local run record. Scope F‑18 to missing generated final clips and completed episodes, while recording the existing previz artifacts. Cite the Markdown billing note as historical analysis. [Audit summary and findings](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/AUDIT-2026-12-10.md:72) · [Blender tracking target](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/build_scene.py:186) · [Recorded short run](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/tasks/DASHBOARD-SHORT/claude-codex.md:626) · [Billing note](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/docs/JEV-VIDEO-MODEL-SCORE-2026-12-04.md:66)

VERDICT: REVISE
