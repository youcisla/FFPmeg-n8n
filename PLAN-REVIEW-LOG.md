# Plan review log — imagevideo2026 Blotato → Brightbean

Append-only. One entry per CLI turn.

## Setup

- Date: 2026-11-27
- Host: Claude Code (planner/coordinator, builder)
- Reviewer: Codex (runner `review` mode, read-only sandbox)
- Inspector: fresh Codex session after build
- Plan: `PLAN.md`
- Repo: `c:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n`
- Model request: none (inherit Codex CLI configuration); observed model recorded from result
- Round limits: 5 review rounds, 2 build-fix rounds, 2 inspection rounds
- Inspection: on
- Authorization: plan only. Build/import/execute not authorized yet; live runs need explicit
  approval because they spend Kie credits and publish publicly.

## Evidence used for the plan

- Instance export via SSH (`n8n export:workflow --id=IDEy6eNDba5io6E1`), n8n 2.8.4.
- `n8n-sync.timer` measured inactive; no ffmpeg binary on host.
- Brightbean OpenAPI at `https://api-platform.brightbean.xyz/api/v1/openapi.json` fetched in an
  authenticated browser tab; post/media/accounts schemas read directly from the spec.
- Brightbean workspace account list read from the live app session (tRPC bootstrap batch).
- User decisions recorded in `PLAN.md` §Decisions.

## Round 1 — provider misconfiguration (not the agreed reviewer)

- Invocation error: `review --host codex` was passed although the host is Claude Code. The runner
  therefore resolved `planner=codex, reviewer=claude, builder=codex, inspector=claude` and ran a
  Claude CLI review. Recorded as supplementary review, not an approved Codex review.
- Reviewer: Claude Code CLI 2.1.330 (observed), model "CLI default (unresolved)".
- Artifacts: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-ir11j8uu`
- Plan SHA256: 27b256408a41b6c0db36fda95a7f8cfadca2ed11abbebfabcf479e5a77799fd9
- Verdict: REVISE (18 findings, 4 high / 10 medium / 4 low)
- Coverage: plan plus repository files; static only, no executions.
- Dispositions: all 18 accepted; see `PLAN.md` §Review round 1 dispositions. Plan revised to
  revision 2, SHA changes.

## Round 2 — Codex review of revision 2

- Command: `runner.py review --host claude --repo … --plan PLAN.md`
- Expected roles: planner ci=claude, reviewer=codex, builder=claude, inspector=codex.
- Model request: none (inherit Codex CLI config).
- Result: Codex CLI 0.172.0, provider `codex`, model "CLI default (unresolved)",
  roles `{host:claude, planner:claude, reviewer:codex, builder:claude, inspector:codex}`.
- Plan SHA256: 230cfdf6702230ba8d35ae273aaddd98174e84b51859f1c08a07e7f1a4a6d6bf
- Verdict: REVISE — 8 findings (3 high / 5 medium): R2-01 idempotency reuse, R2-02 async publish
  reconciliation, R2-03 TikTok creator preflight, R2-04 JSON serialization, R2-05 export array
  normalization, R2-06 versionId regeneration, R2-07 multi-item retry, R2-08 scratch trigger.
- Dispositions: all accepted; plan revision 3 written. Feedback file:
  `C:/Users/Y.CHEHBOUB/AppData/Local/Temp/claudex-feedback-r3.md`.
- Coverage/limits recorded: static review only; instance export not in repo; live OpenAPI could
  not be fetched by the reviewer, used public repo snapshot.

## Round 3 — Codex review of revision 3 (resume)

- Command: `runner.py review --host claude --repo … --plan PLAN.md --resume <round-2 result> --feedback <file>`
- Result: Codex CLI 0.172.0, provider `codex`; roles `{host:claude, planner:claude,
  reviewer:codex, builder:claude, inspector:codex}`. Plan SHA256
  `76d02435670723a1f0643b2bd5ce33a0506f87350bafcc122804ec9309f0c2c0`.
- Verdict: REVISE — 4 findings (3 high / 1 medium): R3-01 poll loop loses postId, R3-02 missing
  error handling on TikTok info / status check, R3-03 draft+approval misclassification,
  R3-04 URL hardening dropped from the plan.
- Dispositions: all accepted; implemented in the build (see `PLAN.md` §Review round 3
  dispositions and §Build record).

## Build (user override)

- User instructed "build it now" while round 3 was in flight, overriding the "build once review
  passes" condition. Build proceeds unapproved; import done; activation waits on a fresh Codex
  inspection and on credentials.
- Base: fresh export of `IDEy6eNDba5io6E1` (36 nodes) normalized into
  `workflows/imagevideo2026.json`; pre-change array backup at
  `backups/imagevideo2026_pre-brightbean_2026-11-27.json`.
- Built: 55 nodes. Static checks PASS. Import succeeded. Post-import export diff: nodes,
  connections, parameters, credentials identical; versionId `c250318c-8f59-49a6-be69-3f3f192e205a`.
- Instance canvas: 55 nodes / 78 edges via opencli.
- Not done: live execution (no credentials), activation, fresh Codex inspection.

## Inspection round 1 (Codex, fresh session, build commit 0ceece8)

- Verdict: REVISE — 12 findings (6 high / 6 medium): R4-01 video URL extraction removed,
  R4-02 credential on media/storage hosts, R4-03 SplitInBatches outputs reversed, R4-04
  classifier metadata lost, R4-05 batch loop not reset, R4-06 TikTok failure leaves merge input
  empty, R4-07 published without URL, R4-08 Download Video lacks onError, R4-09 sync push compares
  uploaded input, R4-10 no native exit checks, R4-11 weak normalization/compare, R4-12 per-run
  poll timers not implemented.
- All accepted. Fix round 1 applied: URL extraction restored with hardening; Brightbean
  credential removed from downloads and presigned PUT; batch wiring corrected
  (0=done, 1=loop); status batching replaced by `Merge Status Envelope` carrying metadata;
  classifier reads envelopes and requires a channel URL for success; TikTok failure feeds merge
  input 3; poll timers keyed by `$execution.id` with pruning and success resets; sync script uses
  a remote `mktemp -d`, checks every exit code, exports after import to a distinct file, and
  compares full node semantics; sync-workflow validates exact id/name/versionId.
- Automated security review (plugin): SSRF/credential-leak accepted and fixed (no credential on
  media hosts, redirects disabled, upload-URL validation, size/part caps); Sheets formula
  injection accepted (append nodes now `cellFormat: RAW`); prompt-injection risk partially
  mitigated (trend/history strings capped) with residual risk documented; predictable remote
  temp path replaced by `mktemp -d`.
- Verification after fix: static PASS (55 nodes); push round-trip `changed: []`,
  `connectionsEqual: true`, version `c5a16e83-a285-4583-8641-c4fc40a376f0`.
- Inspection round 2 requested (fresh Codex, base 0ceece8).

## Inspection round 2 (Codex, fresh session, fixes commit 1058c2f)

- First attempt timed out at 600 s; rerun with `--timeout 1800` completed in 528.7 s.
- Verdict: REVISE — 4 findings (1 high / 3 medium): R5-01 legacy execution order + empty merge
  input on channel failure, R5-02 transient status-check failure ends reconciliation,
  R5-03 credential selection lost on next push, R5-04 comparator misses runtime fields/settings.
- Fix round 2 applied locally: `settings.executionOrder = "v1"`; every post node's error output
  feeds its Merge input; classifier keeps polling after a failed GET until the 10-minute
  deadline; comparator covers `alwaysOutputData`, `executeOnce`, `continueOnFail`, `settings`,
  `active`; credential pull-before-edit ordering documented.
- Verification: static PASS; push round-trip `changed: []`, `connectionsEqual: true`,
  `workflowEqual: true`, version `9c849fb4-fd5e-4524-aed6-5e2a4644dac2`.
- Inspection budget (2 rounds) exhausted. These final edits are **unreviewed**; a fresh
  inspection is required before activation.

## 2026-11-28 — Codex simplification plan, analysis only

- Author / role: Codex, planner and reviewer. User requested a simpler, effective workflow,
  findings in Markdown, decision rationale, and an explicit request for raw validation evidence.
- Plan: [tasks/plan.md](tasks/plan.md); implementation checklist:
  [tasks/todo.md](tasks/todo.md). These supplement the migration record; they do not replace
  its history or close its live acceptance gaps.
- Evidence: supplied JSON SHA-256
  `76fae748097f779a6ac4f9e5704bfa2dbb9dd31f2cd529118237c0fd8fd50b80`;
  53 nodes / 84 total connections, no duplicate names or dangling node references.
  This canvas export lacks workflow settings/identity and 12 required credential bindings;
  current live settings and credentials were not verified.
- Confirmed by six isolated classifier fixtures: valid drafts and approval-required posts
  route to `Log Failed Post`; published+URL succeeds; temporary GET failure keeps polling;
  missing URL and unsettled publication become errors after deadline.
- Proposed changes and reasons: one content chain, one source download, shared per-account
  publishing, explicit outcome states, durable recovery identity, and measured costs. Each
  recommendation has evidence, dependencies, and acceptance checks in the plan.
- Public BrightBean OpenAPI checked anonymously; no workflow, remote resource, credential,
  schedule, or activation was changed. No commit or push was made.
- Next assistant: Claude for requirements confirmation and implementation only if requested;
  Codex retains plan/review responsibility. Raw execution/media/cost/analytics evidence is
  requested before making runtime or performance claims. Existing activation review remains open.

## 2026-11-28 — Codex review of current revision, zero-cost constraint

- Author / role: Codex, reviewer and planner. User said generation is too expensive to test
  before correctness is established. Current work stays at zero provider charges and plan-only scope.
- Reviewed `b663d72`, workflow SHA-256
  `4e905ad4ec3159cb6f135e3241c8709b98d1b9f6d38659b6cf26ae2a4950d274`:
  54 nodes / 84 total connections. Compared semantic changes against `d531536`.
- Confirmed improvements: trend `executeOnce`, current model naming, and accepted-result
  routing for draft/approval states. Explicit processing failure now stops the media path.
- Ran 20 local checks against extracted JavaScript and graph/schema data: 13 passed, 7 failed.
  Remaining failures: pending/processing/missing readiness passes; cost is lost in the status
  envelope; missing usage becomes zero; saved `post_id` is dropped; reordered response fixtures
  mismatch identity. Reordering is a fixture-demonstrated fragility, not a claimed live observation.
- Current video request is 30s / 1080p. Direct public price-card retrieval gives an estimated
  $23.70 video-only charge at the listed no-video-input rate; no generation was submitted.
- Detailed evidence, method, and revised sequence:
  [tasks/imagevideo2026-zero-cost-review.md](tasks/imagevideo2026-zero-cost-review.md).
  Updated the plan/checklist to prioritize zero-cost fixes and mock-engine checks; historical
  outputs are optional and must not be newly generated merely to satisfy the original request.
- Verdict: known defects remain; paid-run readiness is not established. Current JSON left
  unchanged. No external writes, credentials changes, import, activation, commit, or push.
- Next assistant: Claude for implementation if requested; Codex for review and verification
  of the resulting candidate. Any later paid canary requires a separate budgeted decision.
