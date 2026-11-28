# imagevideo2026 simplification — implementation checklist

Date: 2026-11-28  
Author: Codex — planner and reviewer  
Status: proposed work; no implementation started  
Plan and evidence: [plan.md](plan.md)

## Current priority — zero-cost validation

Latest evidence and acceptance checks: [imagevideo2026-zero-cost-review.md](imagevideo2026-zero-cost-review.md).
All current validation must incur zero provider charges. These steps take priority over
the original simplification checklist below. No implementation has been made in this review.

- [ ] **Z1:** fix readiness handling for pending/processing/missing status; rerun five local fixtures.
- [ ] **Z2:** preserve cost metadata and unknown usage; verify job cost survives partial failure.
- [ ] **Z3:** reconcile saved-post errors and match responses by post/account ID; rerun identity fixtures.
- [ ] **Z4:** add a default-zero spend gate before the first billable model call and before video generation; verify ambiguous submissions cannot be blindly replayed.
- [ ] **Z5:** pass the full n8n scenario suite against mocks, with outbound egress blocked and no production credentials; verify zero provider requests and replay behavior.
- [ ] **Z6:** record offline readiness and remaining provider/visual uncertainties. Any paid canary is a separate decision with an explicit maximum charge.

## Original simplification checklist

- [ ] **T1 — Establish an accurate, recoverable base.** Obtain the full export/version, reconcile settings and credential references, and prepare a distinct inactive candidate without literal secrets. Verify import/export semantic equivalence. Dependencies: none. Finding coverage: F01, F02, F05.
- [ ] **Checkpoint A.** Baseline export is identified; existing runtime and earlier acceptance gaps are recorded; original workflow is preserved.
- [ ] **T2 — Simplify content generation.** Aggregate history first, remove or single-fetch trends, replace the two agents with one chain/schema, and retain deterministic validation plus a bounded repair. Verify 0/1/100-row cases with fixtures; assess creative equivalence only from existing paired outputs or record it as unverified. Dependency: T1. Finding coverage: F03–F05, F12.
- [ ] **T3 — Download once and validate upload/media handling.** Preserve binary references, support required multipart continuation, establish asset readiness, and check media. Verify one source download, byte integrity, one/nine-part fixtures, invalid-media stops, and actual-host memory. Dependency: T1; integrate with T2. Finding coverage: F06, F12.
- [ ] **Checkpoint B.** Content comparison is acceptable; valid media reaches one reusable asset; unsafe or invalid inputs stop before posting.
- [ ] **T4 — Share publishing logic and correct outcomes.** Use a channel list and one request definition, retain separate account posts and TikTok preflight, submit all before reconciliation, and preserve keyed identity. Verify five outcomes under mixed failures, saved-post errors, reordered responses, drafts, and approval requirements. Dependencies: T1, T3. Finding coverage: F07, F08.
- [ ] **T5 — Add durable recovery and honest measurement.** Reuse a logical job identity and checkpoints, define single-writer behavior, reconcile ambiguous creates, bound retries/deadlines, reuse an error handler, and replace fixed costs. Verify recovery without duplicate generation/posts, overlapping-job handling, failure records, and provider cost reconciliation. Dependency: T1; integrate with T2–T4. Finding coverage: F09–F11.
- [ ] **Checkpoint C.** Failure/replay fixtures preserve all outcomes and create no duplicates; spend is measured or explicitly unknown.
- [ ] **T6 — Validate against a baseline.** Use existing evidence where available and complete technical fixtures plus n8n engine checks against mocks with egress blocked. Record quality/cost questions that require real outputs as unverified; any later paid or publication trial is separately scoped. Verify one planned source download, one planned content-generation pass, and recovery invariants offline. Dependencies: T2–T5. Finding coverage: all.
- [ ] **Checkpoint D.** Review actual execution, provider, media, and platform evidence before any activation decision. Record remaining limits and rollback path. Publication/activation are separate actions outside this plan-only request.
