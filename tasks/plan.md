# imagevideo2026 — simpler, more effective workflow plan

Date: 2026-11-28, Europe/Paris  
Author: Codex — planner and reviewer  
Status: proposed plan only; implementation and live validation have not started  
Scope: [workflows/imagevideo2026.json](../workflows/imagevideo2026.json)

## Current revision and zero-cost constraint

**Latest review:** [imagevideo2026-zero-cost-review.md](imagevideo2026-zero-cost-review.md).
The source has changed to 54 nodes, SHA-256
`4e905ad4ec3159cb6f135e3241c8709b98d1b9f6d38659b6cf26ae2a4950d274`.
Trend fan-out, model naming, and draft/approval routing were addressed; readiness, cost
propagation, and reconciliation still have demonstrated gaps. The latest review records
20 local checks: 13 passed, 7 failed.

The user's current requirement is **zero spending on tests**. The Z1–Z6 sequence in the
latest review takes priority over the original implementation/testing order below.
Use fixtures, mocked dependencies, and existing outputs; do not generate new images,
videos, language-model benchmarks, or publication records for validation. Existing history
and analytics are optional inputs, not prerequisites for the free correctness review.
Any later paid canary requires a separate decision and explicit cost ceiling. The original
53-node findings below remain an attributed baseline; consult the latest review for status.

## Recommendation

Keep the existing image-to-video pipeline and BrightBean publishing. Simplify the repeated work: use one content-generation chain, download the video once, and process channel records through shared publishing logic. Preserve TikTok preflight, bounded polling, credential separation, and publication confirmation.

Make success mean **a usable video and an accurately recorded outcome for every intended channel, at a measured cost**. Fewer nodes are useful only if they reduce maintenance without losing those guarantees.

Assumptions: retain the current family/pet concept, five destination accounts across four platforms, daily cadence, existing providers, and Google Sheets as the initial ledger. Do not add ffmpeg to the production workflow, a new database, a queue service, or more agents. Audience growth is a separate outcome to measure; this review cannot establish it from workflow JSON.

## Evidence and limits

Reviewed the supplied JSON, `README.md`, `docs/CONVENTIONS.md`, `docs/AUDIT-2026-11-27.md`, `PLAN.md`, and `PLAN-REVIEW-LOG.md`. Also checked relevant official n8n/Kie documentation and anonymously fetched BrightBean's current public OpenAPI specification.

The supplied file has **53 nodes, 17 HTTP Request nodes, 14 Code nodes, two AI agents, two Think tools, and five post-creation nodes**. Its graph has 84 connections including AI attachments, with no duplicate node names or dangling node references. These checks establish structural consistency, not runtime correctness.

Source SHA-256: `76fae748097f779a6ac4f9e5704bfa2dbb9dd31f2cd529118237c0fd8fd50b80`.

This is a canvas export containing only `nodes`, `connections`, `pinData`, and `meta`. Workflow identity, settings, activation state, execution order, and error-workflow binding are absent. Twelve nodes that need BrightBean or Google Sheets credentials have no credential binding in this file. That does **not** establish the state of the live instance. `pinData` is empty; no execution history, generated media, invoices, or analytics were supplied.

Evidence labels below: **C** = confirmed in this file or by an isolated code check; **I** = consequence or improvement hypothesis requiring execution evidence. Line references point to node names in the unchanged JSON; some relevant parameters appear immediately before the name.

## Findings

| ID | Priority / status | Evidence and implication | Plan step |
|---|---|---|---|
| F01 | High — C, live state unknown | Export metadata/settings are absent. All nine BrightBean HTTP nodes and all three Google Sheets nodes lack credential references. The previous review required `settings.executionOrder = "v1"`; this file cannot demonstrate that requirement. A fresh full export is the starting point. | T1 |
| F02 | High — C | `Get Celebrity Trends` has a literal `api_key` query value ([line 66](../workflows/imagevideo2026.json#L66)). Keep secrets in the credential store; do not reproduce the value in documentation or fixtures. | T1 |
| F03 | Medium — C path, I volume | `Get Content History` feeds `Get Celebrity Trends` before `Format History for Exclusion` aggregates the rows ([lines 1215](../workflows/imagevideo2026.json#L1215), [66](../workflows/imagevideo2026.json#L66), [82](../workflows/imagevideo2026.json#L82)). The trend node has no `executeOnce`. Multiple history items can therefore cause repeated identical SerpAPI requests. History already records one row per platform, magnifying that risk. Actual request counts need execution data. | T2 |
| F04 | Medium — C structure, I benefit | Two agents rewrite the same concept and captions, each with a Think tool and output parser ([lines 94](../workflows/imagevideo2026.json#L94), [165](../workflows/imagevideo2026.json#L165)). Both use the same DeepSeek model; neither inspects the resulting video. They add model interactions without providing independent media verification. One chain is a simplification hypothesis to benchmark. | T2 |
| F05 | Medium — C | Prompts/parser examples still refer to nano-banana and Hailuo, while requests use MiniMax H3 and Seedance 2.5 ([lines 94](../workflows/imagevideo2026.json#L94), [130](../workflows/imagevideo2026.json#L130), [1236](../workflows/imagevideo2026.json#L1236), [1264](../workflows/imagevideo2026.json#L1264)). Parser examples specify shape, but not maximum string lengths or editorial quality. Neither parser has an explicit `schemaType`; compatibility must be checked against the installed version. | T1, T2 |
| F06 | Medium — C | `Download Video` and `Download Video For Upload` fetch the same URL ([lines 578](../workflows/imagevideo2026.json#L578), [658](../workflows/imagevideo2026.json#L658)). `Video Size` drops the binary from its output, so the later path downloads it again. `Split Parts` also rejects uploads requiring more URLs than initially returned. There is no check of the completed asset's `processingStatus` before publishing. | T3 |
| F07 | Medium — C structure, I failure risk | Five similar post nodes converge through a five-input Merge ([lines 869](../workflows/imagevideo2026.json#L869)–[1034](../workflows/imagevideo2026.json#L1034)). Account IDs are repeated in request bodies and the labels map. `Collect Post IDs` silently skips records without `post.id`/`id`; it does not recover an error response's `post_id`. Status metadata is paired by array position in `Merge Status Envelope`. Mixed failures and repeated poll iterations need explicit tests. | T4 |
| F08 | High — C, reproduced locally | `Classify Post Status` settles `draft` and `pending_approval` with `published=false`; `IF Published?` then routes both into `Log Failed Post` ([lines 1107](../workflows/imagevideo2026.json#L1107), [1147](../workflows/imagevideo2026.json#L1147)). A valid draft run and an approval-required result are consequently recorded as failures. The classifier also treats `on_hold` as settled; retain that status explicitly. | T4 |
| F09 | High — C gap, I duplicate incidence | BrightBean idempotency keys use `$execution.id`. They protect retries within the same intent/key, but a new execution produces new keys. There is no durable logical job identity or saved checkpoint for reuse of existing Kie tasks, media assets, or posts. Re-running from the trigger can repeat paid generation and posting. | T5 |
| F10 | Medium — C implementation, I resilience | Image/video poll timers live in workflow-global static data keyed by execution ID ([lines 219](../workflows/imagevideo2026.json#L219), [315](../workflows/imagevideo2026.json#L315)). Generation errors throw upstream of the posting ledger. No error-workflow binding can be verified from this export. Most generation/status HTTP nodes have no explicit timeout or transient retry policy. | T5 |
| F11 | High for measurement — C | Both log nodes write `Cost: 0.25` ([lines 459](../workflows/imagevideo2026.json#L459), [535](../workflows/imagevideo2026.json#L535)). Five successful destinations produce a total of 1.25 in that column regardless of the actual generation bill. Failure rows add the same constant. Those values cannot support cost optimization. | T5 |
| F12 | Medium — C checks absent, I impact | URL checks and a 200 MiB post-download size cap exist, but there is no decoded-media quality gate or audience feedback loop. The 20–30 Instagram hashtags and 150+ word YouTube description are prompt prescriptions, with no supplied performance evidence. A second text agent cannot prove visual plausibility, valid audio, or retention. | T3, T6 |

### Safeguards to preserve

The current file already stops on Kie `state=fail`, bounds polling, checks TikTok creator permissions, polls asynchronous publications, requires a URL before calling a post published, keeps BrightBean authorization off downloads and presigned PUTs, disables redirects on video downloads, and writes Sheets cells as RAW. Simplification must preserve these behaviors.

## Proposed shape

```mermaid
flowchart TD
    A[Daily trigger] --> B[Config and durable job identity]
    B --> C[Aggregate recent content]
    C --> D[One LLM chain and deterministic checks]
    D --> E[Create or resume image task]
    E --> F[Create or resume video task]
    F --> G[Download once and check media]
    G --> H[Upload once and retain asset ID]
    H --> I[Build channel records and TikTok preflight]
    I --> J[Submit eligible channels through shared logic]
    J --> K[Reconcile each post by account and post ID]
    K --> L[Record every channel outcome and one run summary]
```

Start with one main workflow. One small Error Trigger workflow is justified if none is already configured. Keep image and video polling visible initially. Extract a publisher sub-workflow only if another workflow actually needs it or the main canvas becomes harder to understand.

## Ordered implementation plan

Tasks and checkpoints are tracked in [todo.md](todo.md). Every change below is proposed, not applied.

### T1 — Establish an accurate, recoverable base

**Addresses:** F01, F02, F05. **Dependencies:** none. **Scope:** small.

- Obtain a fresh full n8n export and installed n8n version. Compare it with this file and the last reviewed version before choosing the implementation base. Preserve credential references and runtime settings; exclude credential values.
- Create an inactive candidate such as `workflows/imagevideo2026_simple_v1.json` with a distinct identity. Preserve the original and current schedules. Check the full export for execution order, timezone, parser configuration, and error-workflow binding.
- Move the SerpAPI key into credentials if that integration is retained. If it is removed in T2, remove its literal from the candidate. Have the owner assess rotation if the key is active; credential rotation requires separate authorization.

**Acceptance:** the candidate imports on the actual n8n version, retains intended settings and credential bindings, and round-trips without semantic drift. No literal secret appears in the candidate or documentation. Record which export is authoritative.

### T2 — Reduce content generation to one deliberate pass

**Addresses:** F03–F05, F12. **Dependencies:** T1. **Scope:** medium.

- Aggregate recent history into one content record before any external request. Distinguish an empty history from an unreadable history. Use an explicit Europe/Paris date for the creative rotation.
- Default to removing the trend request: it is optional flavor, introduces a paid dependency, and has no supplied evidence of improving these posts. If raw analytics justify retaining it, fetch it once per run after aggregation and expose fallback use in the summary.
- Replace the two agents/Think tools with one Basic LLM Chain, the existing model connection, one explicit schema, and deterministic validation. Generate the concept and platform copy together. Align prompts with the actual image/video models and configured duration.
- Check required fields, lengths, selected camera style, and normalized title duplication in code. Keep semantic safety instructions and human evaluation: string/schema validation cannot establish safe or compelling content. Allow at most one repair attempt before stopping ahead of paid rendering.
- Simplify the long caption/hashtag formulas into a concise baseline, then test copy choices against channel metrics. Do not claim a universally optimal hashtag count.

**Acceptance:** with 0, 1, and 100 history rows, exactly one brief is produced and the trend request count is zero, or exactly one if retained. Saved or synthetic response fixtures pass schema checks or produce a recorded rejection before rendering. If existing paired outputs are available, use a shuffled independent comparison to assess specificity, safety, and caption quality. Otherwise leave creative equivalence unverified; do not incur model charges to create a benchmark under the current zero-cost constraint.

The [Basic LLM Chain](https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.chainllm/) supports a prompt with an output parser. An [explicit Structured Output Parser schema](https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.outputparserstructured) can express stronger structural constraints than an example alone.

### T3 — Download once and make upload/media handling explicit

**Addresses:** F06, F12. **Dependencies:** T1; integrate with T2 afterward. **Scope:** medium.

- Retain the original binary reference alongside `sizeBytes` through upload initiation. Reuse those exact bytes for splitting; remove the second download. Use the installed n8n version's supported binary-storage behavior.
- Keep multipart upload. The current [BrightBean API specification](https://api-platform.brightbean.xyz/api/v1/openapi.json) returns at most eight initial part URLs, supports requesting additional URLs, and returns ETags for completion. It does not expose a URL-import shortcut. Request extra URLs only when required; validate full part coverage and ETags.
- Treat `processingStatus=failed` as a media failure. Publish only when readiness is established. If completion returns `pending` or `processing`, establish the documented readiness mechanism before implementing an automatic continuation; do not invent a media-status endpoint.
- Check MIME type, actual byte size, decodability, portrait framing, expected duration, and expected audio. Use available trustworthy metadata in the workflow. Validate original files independently with `ffprobe` and a full decode outside the production workflow; adding ffmpeg to production is not required by this plan.
- Keep current resolution and duration initially. Test cheaper settings only after a baseline exists and only if output quality survives the comparison. The model names are not assumed invalid: current [Kie documentation](https://docs.kie.ai/market/bytedance/seedance-2-5) documents Seedance 2.5; exact request constraints still need a real response fixture.

**Acceptance:** one MP4 causes one source download and one completed asset; downloaded and uploaded bytes agree. One-part and nine-part fixtures complete correctly; missing ETags, corrupt media, excessive size, and processing failure stop before posting. A valid sample passes independent playback/decode and agreed duration/audio checks. Measure peak memory on the actual host; do not assume removing a download fixes all memory pressure.

### T4 — Use shared channel logic and truthful outcomes

**Addresses:** F07, F08. **Dependencies:** T1, T3. **Scope:** medium.

- Keep one channel configuration list: account ID, label, platform, caption/title source, and required options. Produce one item per account and use one shared post-request definition.
- Keep one post per account. A single multi-account post is shorter, but makes validation and selective recovery more coupled. Preserve TikTok preflight, privacy/interaction settings from its response, and existing synthetic-media options.
- Submit every eligible account before beginning reconciliation. Do not put a ten-minute wait for the first channel ahead of submitting the others. Preserve one explicit result envelope per account, including preflight rejection and request failure.
- Carry `jobId`, `accountId`, `postId`, mode, deadline, observed channel status, error detail, and URL with each item. Match response channels by account ID; avoid position-based identity and first-channel assumptions.
- Handle `post_id` on an error response by reading/reconciling that saved post. Keep `draft`, `pending_approval`, `on_hold`, `published`, `failed`, and `timed_out/unknown` distinguishable. An expected draft is saved successfully but is not published. An approval-required result needs action but is not a transport failure. A timeout does not prove that publication never occurred.

**Acceptance:** five intended accounts yield five explicit outcomes. Fixtures with one rejected account, a TikTok preflight refusal, an error containing `post_id`, reordered status responses, and mixed pending/published results lose no identity or outcome. Healthy channels proceed. Only the matching channel's published status plus URL counts as confirmed publication. Draft and approval-required fixtures never enter the generic failure bucket.

### T5 — Make retries, recovery, and cost understandable

**Addresses:** F09–F11. **Dependencies:** T1; integrate with T2–T4. **Scope:** medium.

- Persist one logical `jobId` and content revision before generation. Carry them across recovery executions. Store Kie task IDs immediately after acceptance, then the video reference, BrightBean asset ID, and each post ID. Use the existing ledger initially, separating one video/job record from channel-delivery records.
- Derive each BrightBean write key from the durable job, action, account, mode, and revision. Reuse it only for an unchanged intent. Reconcile saved IDs before replay; BrightBean's documented idempotency window is 24 hours. Kie submission idempotency is unverified: an ambiguous create timeout becomes an unknown outcome to investigate, not an automatic second paid submission.
- Start with a single writer for each logical job. Do not treat a Sheets lookup-then-append as an atomic lock. If the actual deployment permits overlapping writers that cannot be serialized, use an existing store with an atomic unique claim; that requirement would justify a storage change.
- Carry stage start/deadline values in execution data through HTTP responses and Wait nodes. Persist the checkpoints needed for recovery. Keep bounded image/video/post loops, explicit request timeouts, and limited retries for safe transient failures; respect `Retry-After`. Avoid blind retries of paid or non-idempotent creates.
- Reuse or add a small error workflow that records stage, execution link, job/task IDs, and a concise failure notice. Include handled channel failures in the final summary because handled errors do not necessarily fail an n8n execution.
- Replace fixed costs with provider usage linked to task IDs, recorded once per job. Keep measured, estimated, and unknown costs distinct. Record actual duration and repair/retry counts. A delivery failure must not create another fictional generation charge.

**Acceptance:** replay after rendering reuses the render; replay after four successful channels does not repost those four. An ambiguous create response triggers reconciliation rather than resubmission. An overlapping duplicate job cannot acquire a second active writer. A transient status GET failure preserves identity/deadline and continues within bounds. Generation failure reaches the error record. Recorded generation spend reconciles to provider usage within its reporting precision, with unknowns explicitly marked.

The [n8n error-handling documentation](https://docs.n8n.io/flow-logic/error-handling/) describes Error Trigger workflows and saved execution evidence. Confirm manual versus production behavior on the installed version. Treat static data as a separate persistence mechanism whose [documented limitations](https://docs.n8n.io/code/cookbook/builtin/get-workflow-static-data/) must be checked before relying on it for recovery.

### T6 — Prove the simplification works

**Addresses:** all findings, especially F12. **Dependencies:** T2–T5. **Scope:** medium.

1. Establish a baseline from existing executions if available: paid task count, usable videos, source downloads, delivery outcomes, elapsed time, actual cost, and manual recovery effort. Missing history does not block the offline work.
2. Run the fixture checks above with saved/sanitized or synthetic responses. Validate the inactive candidate against mocked dependencies with outbound egress blocked and no production credentials. A saved video may be reused locally. Draft-only delivery alone does not make a full workflow execution free; paid generation and all external writes remain outside the current validation scope.
3. Confirm technical quality with original media, decoder output, provider records, and BrightBean responses. Verify live platform URLs and statuses only during a separately authorized publication trial.
4. After technical acceptance, compare native retention/watch-time, completion, and shares/saves where available. Use 28 days of per-post analytics to select one content hypothesis, then change one variable at a time. Compare within the same platform and observation window; platform view counts are not interchangeable. A small pilot identifies direction, not statistical certainty.

**Acceptance:** all fixture invariants pass; every intended destination has a traceable outcome; there are no duplicate tasks/posts in replay fixtures; source downloads drop from two to one; the content stage uses one planned generation interaction plus at most one repair. Actual cost per usable video and median recovery effort improve or remain acceptable against the measured baseline. Report audience results separately, including sample size and uncertainty. No speed, cost, or engagement percentage is promised before measurement.

## Decision rationale and review process

This records the review method, observable evidence, alternatives, and reasons for the recommendations.

1. Parse the original export and inventory nodes, connections, credentials, and settings rather than infer behavior from canvas labels.
2. Trace item counts, binary ownership, external side effects, and identity across branches and polling loops.
3. Read previous reviews to preserve safeguards and distinguish fixed issues from missing current evidence.
4. Check primary API contracts before proposing shortcuts. BrightBean's live upload contract rules out assuming a direct video-URL attachment.
5. Exercise the isolated status-classification code with fixtures, then rank changes by correctness, paid work avoided, and maintenance saved.
6. Define external acceptance evidence for each change; leave runtime and audience claims open until measured.

| Decision | Reason | What could change it |
|---|---|---|
| One LLM chain | The task is bounded generation; both current agents share a model and neither verifies media. | A blinded comparison shows a meaningful quality loss. |
| Remove trends by default | They are optional, add a dependency, and can fan out over history rows. | Native analytics show a repeatable benefit from that input. |
| Shared logic, separate account posts | Removes duplicated definitions while keeping channel recovery independent. | Multi-account error/approval semantics prove equally recoverable and materially simpler. |
| Retain bounded polling initially | Callback delivery needs an endpoint, verification, deduplication, and missed-event recovery. At one scheduled video daily, added machinery has no measured benefit yet. | Measured polling load/latency or greater volume justifies callbacks. Kie's recommendation to use callbacks remains relevant when that tradeoff changes. |
| Keep the existing ledger initially | A new database is unnecessary for a serialized, small pipeline. | Concurrent claims or recovery requirements exceed what the existing store can safely guarantee. |
| Keep providers and render settings initially | Provider switching and cheaper rendering add variables before a baseline exists. | Measured cost or blind quality comparisons justify a focused experiment. |

## Relationship to earlier work

The November 27 repository audit covered other workflows and recommended callbacks plus a job table. This plan narrows the proposal to the supplied workflow: durable identity and truthful measurement are still necessary, while new callback/database infrastructure needs evidence of benefit. Its Docker TLS/build findings remain visible in those deployment files, but their applicability to the current live host is unverified and they are outside this workflow simplification scope.

The migration review already identified lost metadata, empty Merge inputs, credential leakage to media hosts, false publication success, execution-order sensitivity, and retry problems. Several protective fixes are visible here and must remain. The old log's final entry says the last edits were unreviewed before activation. This 53-node canvas export is not the previously recorded 55-node full export; it cannot close that earlier runtime acceptance work.

`docs/CONVENTIONS.md` contains conflicting statements about synchronization direction. Decide from the current full export and observed runtime before any later import. This plan does not resolve deployment configuration by assumption.

## What an expert would add, and the exact evidence to request

1. **What a top professional would do beyond simplifying the canvas:** define the primary outcome and cost ceiling, baseline the existing system, distinguish content quality from delivery correctness, exercise partial-failure/replay paths, and retain an independent media/editorial check before scaling publication.
2. **The rawest starting material:** full exports and node-level execution records; original generated MP4s paired with exact prompts and task/post IDs; provider usage transactions; and native per-post analytics. Prefer these over dashboard summaries, model self-reviews, and fixed cost columns.
3. **Specific methods and tools:** Python/Node JSON and graph inspection; n8n execution viewer and sanitized fixtures; explicit JSON Schema plus deterministic validation; Kie task/usage records; BrightBean's OpenAPI and post/channel statuses; `ffprobe` plus full decoder checks outside production; a shuffled human quality comparison; and native platform analytics for a controlled single-variable content trial.
4. **Independent proof:** provider records establish paid-task counts and costs; replay fixtures establish duplicate prevention; decoder output and original-file playback establish technical media validity; BrightBean channel records and native platform URLs establish delivery; an independent reviewer and native audience metrics assess creative usefulness. No single one proves all the others.

**Original optional evidence request:** the following existing material can improve later runtime and audience assessment. The current zero-cost review does not require creating any of it, and missing history does not block local fixtures:

- A full export of the running workflow, its installed n8n version and workflow settings. Retain credential references but remove secrets.
- The last 20 raw execution records, including node inputs/outputs, timings, errors/retries and provider IDs, plus the corresponding Kie usage/credit records. If fewer exist, provide all available.
- Three original videos you consider good and three you consider bad, each paired with the exact prompt, Kie task ID, BrightBean post ID, and final platform URL where one exists.
- The last 28 days of native per-post analytics for the five destination accounts, plus your one primary success metric, maximum acceptable cost per usable video, and acceptable amount of manual review.

## Checks completed for this plan

- Parsed the source and checked node-name uniqueness and connection references: passed for 53 nodes / 84 total connections.
- Enumerated missing credential bindings and export metadata without inferring live credential availability.
- Ran six isolated fixtures against the existing `Classify Post Status` JavaScript: draft and approval-required route to the failure log; published+URL routes to success; published without URL settles as an error after deadline; a temporary status-check failure continues polling; an unsettled publication times out after deadline. These are code-level checks, not n8n engine tests.
- Fetched BrightBean's public OpenAPI without credentials. Retrieved specification SHA-256: `1a4e3d002d785e9b7c1ce3687cded5d0931ba2a84f78fa97e92863fd7111b2b2`. Confirmed current multi-account inputs, per-account overrides, `post_id` error recovery, multipart continuation, asset processing statuses, and 24-hour write-key semantics.
- No workflow implementation, import, paid generation, draft creation, public posting, activation, credential change, commit, or push was performed.
