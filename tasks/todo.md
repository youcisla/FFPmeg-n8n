# imagevideo2026 simplification — implementation checklist

Date: 2026-11-28  
Author: Codex — planner and reviewer  
Status: proposed work; no implementation started  
Plan and evidence: [plan.md](plan.md)

- [ ] **T1 — Establish an accurate, recoverable base.** Obtain the full export/version, reconcile settings and credential references, and prepare a distinct inactive candidate without literal secrets. Verify import/export semantic equivalence. Dependencies: none. Finding coverage: F01, F02, F05.
- [ ] **Checkpoint A.** Baseline export is identified; existing runtime and earlier acceptance gaps are recorded; original workflow is preserved.
- [ ] **T2 — Simplify content generation.** Aggregate history first, remove or single-fetch trends, replace the two agents with one chain/schema, and retain deterministic validation plus a bounded repair. Verify 0/1/100-row cases and 20-brief independent comparison. Dependency: T1. Finding coverage: F03–F05, F12.
- [ ] **T3 — Download once and validate upload/media handling.** Preserve binary references, support required multipart continuation, establish asset readiness, and check media. Verify one source download, byte integrity, one/nine-part fixtures, invalid-media stops, and actual-host memory. Dependency: T1; integrate with T2. Finding coverage: F06, F12.
- [ ] **Checkpoint B.** Content comparison is acceptable; valid media reaches one reusable asset; unsafe or invalid inputs stop before posting.
- [ ] **T4 — Share publishing logic and correct outcomes.** Use a channel list and one request definition, retain separate account posts and TikTok preflight, submit all before reconciliation, and preserve keyed identity. Verify five outcomes under mixed failures, saved-post errors, reordered responses, drafts, and approval requirements. Dependencies: T1, T3. Finding coverage: F07, F08.
- [ ] **T5 — Add durable recovery and honest measurement.** Reuse a logical job identity and checkpoints, define single-writer behavior, reconcile ambiguous creates, bound retries/deadlines, reuse an error handler, and replace fixed costs. Verify recovery without duplicate generation/posts, overlapping-job handling, failure records, and provider cost reconciliation. Dependency: T1; integrate with T2–T4. Finding coverage: F09–F11.
- [ ] **Checkpoint C.** Failure/replay fixtures preserve all outcomes and create no duplicates; spend is measured or explicitly unknown.
- [ ] **T6 — Validate against a baseline.** Collect raw evidence, complete technical fixtures and an authorized draft-only runtime check, then assess separately authorized publication and audience trials. Verify downloads fall from two to one, planned content generation falls to one pass, and cost/maintenance remain acceptable without quality regression. Dependencies: T2–T5. Finding coverage: all.
- [ ] **Checkpoint D.** Review actual execution, provider, media, and platform evidence before any activation decision. Record remaining limits and rollback path. Publication/activation are separate actions outside this plan-only request.
