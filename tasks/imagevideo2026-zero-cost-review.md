# imagevideo2026 — current review and zero-cost validation plan

Date: 2026-11-28, Europe/Paris  
Author: Codex — reviewer and planner  
Reviewed revision: `b663d72`; workflow SHA-256: `4e905ad4ec3159cb6f135e3241c8709b98d1b9f6d38659b6cf26ae2a4950d274`  
Constraint: zero provider charges for current validation; plan and review only  
Verdict: **improved, but known defects remain; do not spend generation credits on this revision yet**

## What changed since the first review

The current source has 54 nodes and 84 total connections. Commit `40dfe58` applied targeted fixes; the source has since been re-exported. Compare node semantics rather than position/ID churn.

- `Get Celebrity Trends.executeOnce = true`: the previous history-driven request multiplication is addressed in configuration.
- The creative prompt now names MiniMax H3 and Seedance 2.5.
- `IF Published?` now accepts `draft` and `pending_approval`; `Log Success` records their actual status instead of calling them published. Isolated routing checks pass.
- `Check Media Ready` now rejects an explicitly failed asset. It does not establish readiness for other states.
- Fixed `0.25` logging was replaced by a `creditsConsumed`-based calculation, but cost does not survive the full status path.
- Workflow metadata/settings are still absent from this canvas export. Twelve BrightBean/Sheets nodes still have no credential binding in the supplied file. Live bindings/settings remain unverified, irrespective of the commit message's restoration claim.

## Where the configured bill comes from

`Create Video (Seedance 2.5)` requests 30 seconds at 1080p with generated audio, using a first-frame image and no reference video. `MiniMax H3` separately requests a 2K image.

Kie's current public [Seedance 2.5 price card](https://kie.ai/seedance-2-5), fetched directly during this review, lists the no-video-input rates below. The dollar amounts are arithmetic estimates for video generation only; account discounts, image generation, language-model calls, retries, and later price changes are excluded.

| Configuration | Listed rate per second | Estimated video charge |
|---|---:|---:|
| Current: 30 seconds, 1080p | $0.790 | **$23.70** |
| 30 seconds, 720p | $0.315 | $9.45 |
| 10 seconds, 720p | $0.315 | $3.15 |
| 5 seconds, 480p | $0.140 | $0.70 |

These are options for a later budget decision, not settings changed or jobs run. No saving is attributed to disabling audio: its separate price effect has not been established. The public price card warns that prices can change. A cached web extraction returned older page content; direct anonymous HTTPS retrieval confirmed the current price-card text used here.

Changing BrightBean `publishMode` to draft does not bypass the upstream image/video calls. The current `publishMode` is `now`; this export must not be treated as a free test workflow.

## Local checks performed without external calls

Executed the actual Code-node JavaScript in an isolated fixture harness with mocked n8n inputs/helpers/lookups. Compiled all 15 Code nodes, parsed both parser examples, and checked graph references. No LLM, image, video, upload, posting, or Sheets endpoint was invoked.

**20 checks: 13 passed, 7 failed.** This is a count of focused checks, not a coverage percentage or n8n engine certification.

| Check | Expected | Observed | Result |
|---|---|---|---|
| Code-node syntax, 15 nodes | All compile | All compile | PASS |
| Parser example JSON, two parsers | Both parse | Both parse | PASS |
| Asset `ready` | Forward | Forward | PASS |
| Asset `failed` | Stop | Stop | PASS |
| Asset `pending` | Do not publish | Forwarded toward posting | **FAIL** |
| Asset `processing` | Do not publish | Forwarded toward posting | **FAIL** |
| Asset with missing processing status | Establish readiness before posting | Forwarded toward posting | **FAIL** |
| Synthetic 202-credit usage calculation | $1.01 at the code's conversion | $1.01 | PASS |
| Current five-way cost allocation | $0.202 per item in this fixture | $0.202 | PASS for arithmetic only |
| Cost through status envelope/classifier | Preserve $0.202 | Becomes zero | **FAIL** |
| Missing provider usage | Unknown cost | Zero cost | **FAIL** |
| Draft accepted-result routing | Record draft, not generic failure | Correct route | PASS |
| Approval-required routing | Record approval requirement | Correct route | PASS |
| Published result with URL | Accepted route | Correct route | PASS |
| Failed post | Failure route | Correct route | PASS |
| Error response with saved `post_id` | Retain ID for reconciliation | Dropped | **FAIL** |
| Reordered status responses | Match post/account identities | URLs attached to wrong metadata | **FAIL** |
| Temporary status-check failure | Keep polling before deadline | Keeps polling | PASS |
| Unsettled result past deadline | Settle as timeout | Settles | PASS |
| Graph references | No dangling node references | None | PASS |

The reordered fixture establishes positional fragility; it does not prove the live HTTP node currently reorders responses. The synthetic usage values are not a measured bill.

## Required fixes before any paid run

### Z1 — Correct media readiness

Evidence: [Check Media Ready](../workflows/imagevideo2026.json#L1286) rejects only `failed`. It lets pending, processing, and missing statuses continue.

Plan: permit posting only when readiness is established. Record and stop or use a documented bounded continuation for other states. Confirm the actual BrightBean readiness contract; do not invent a polling endpoint.

Acceptance: all five readiness fixtures pass; no post request is emitted for an asset whose readiness is unconfirmed. Provider failure reasons remain visible.

### Z2 — Preserve usage and represent unknown cost honestly

Evidence: [Collect Post IDs](../workflows/imagevideo2026.json#L1048) adds cost; [Merge Status Envelope](../workflows/imagevideo2026.json#L1187) omits it; [Classify Post Status](../workflows/imagevideo2026.json#L1108) defaults it to zero. [Validate Video URL](../workflows/imagevideo2026.json#L382) also defaults missing provider usage to zero.

Plan: carry usage/checkpoint metadata through every response and retry; retain unknowns as unknown. Record generation cost once per logical job. Five-way allocation alone undercounts if a channel is refused before producing a post ID and cannot account for pre-render failures. Kie's [task-details contract](https://docs.kie.ai/market/common/get-task-detail) includes `creditsConsumed`; validate the actual received fields and account conversion rather than silently accepting absence.

Acceptance: nonzero fixture usage remains nonzero at the ledger; missing usage remains unknown; partial channel failure does not lose or duplicate job cost.

### Z3 — Reconcile by identity and recover saved posts

Evidence: `Collect Post IDs` ignores `post_id`; `Merge Status Envelope` pairs arrays by position and chooses the first channel URL it finds.

Plan: preserve job/account/post identity explicitly. Normalize saved-post errors into reconciliation work. Match a returned post by post ID and its channel by account ID. An ambiguous create outcome must not trigger a new paid render or an unexamined second create.

Acceptance: saved-post and reordered-response fixtures pass; failed/retried channels never lose identity; successful channels are not reposted during recovery.

### Z4 — Put explicit spend control before paid work

Evidence: no durable `jobId` or generation-spend gate is present. BrightBean keys use execution identity, which changes on a fresh run. Publication mode is configured after generation.

Plan: in a later implementation, make validation mode the default, with zero permitted generation spend. Place the decision before the first billable model call, including DeepSeek. A paid run must name the permitted model/settings, call count, and maximum spend. Preserve task IDs and an immutable logical job identity. Do not blindly retry paid submission on an ambiguous timeout. Check the budget again before video generation so an image cannot accidentally lead into an unauthorized video charge.

Acceptance: validation mode emits zero external requests; attempted paid actions are blocked. A deliberate new run cannot reuse authorization intended for a different job. Known task IDs resume status reconciliation instead of creating replacements.

### Z5 — Verify the full workflow against mocks

Plan: first fix the known deterministic defects, then run the inactive candidate in the actual n8n version against local mocked dependencies, with outbound egress blocked and no production credentials. Mock every external dependency: model/agents, trends, Kie, BrightBean, and Sheets. Merely disabling a trigger or choosing draft delivery is insufficient.

Cover queued/success/failed generation; invalid results; request timeouts; 429 responses; malformed JSON; one/nine-part uploads; missing ETags; TikTok refusal; saved-post errors; mixed channel results; deadline expiry; and recovery after each paid-work checkpoint. Replay the scenario suite twice to check duplicate handling.

Acceptance: zero outbound provider calls; all focused fixtures and n8n engine scenarios pass; five intended channels produce five traceable outcomes; an existing render can be reused without generation. Exact multipart bytes, binary retention, expressions, credentials bindings, and installed node semantics are validated.

### Z6 — Separate offline readiness from later provider acceptance

Plan: complete Z1–Z5 before discussing a paid canary. Existing responses or original MP4s can be reused if available. Historical executions, analytics, and newly generated benchmark videos are not prerequisites for zero-cost correctness checks. Do not create them merely to satisfy the earlier evidence request.

Acceptance: report **offline validated** only for checks actually executed. Actual provider acceptance, account permissions, billing behavior, and generated visual quality remain explicitly unverified. Any later paid canary is a separate user decision with a stated maximum charge; it is not authorized by this review. Successful fixtures cannot establish that a future generative output will be visually perfect.

## Order and rationale

1. Z1–Z3: close demonstrated correctness defects using local fixtures.
2. Z4: make accidental spending impossible within the proposed validation mode.
3. Z5: test n8n orchestration, binary data, partial failure, and replay using mocks.
4. Z6: present the remaining provider/visual uncertainties and actual budget options.

The cost constraint changes priority. Correct recovery, spend controls, and a mockable workflow come before broad simplification or new output comparisons. The two-agent reduction, single download, multipart continuation, and shared channel definitions remain useful planned changes. They do not by themselves remove the configured video-generation charge.

No implementation was applied during this review. The workflow file stayed byte-for-byte unchanged. Only review/planning documents were updated; no commit, push, import, activation, credential change, or external write was performed.
