# imagevideo2026 — full workflow decision record

Date: 2026-11-28 (Europe/Paris)
Workflow: `IDEy6eNDba5io6E1` — 57 nodes, 17 HTTP, executionOrder v1, timezone Europe/Paris
Reviewer: Claude, with JEV (`~typesafe/jev-latest`) as the decision model
Status: analysis and decisions; no node was changed by this document

## Method

Two JEV runs plus one resolution run:

1. `workflow-node-action` — choice over 57 nodes, labels `keep | update | merge | remove`.
   State per node: type, role, overlap, risk if removed, known issue. Threshold 0.7.
2. `video-resolution-fit` — score over 9 model/resolution options, 30 s clips.
3. Earlier: `kie-video-fit` and `kie-image-fit` scores for model choice.

JEV cost: $0.0012 (nodes) + $0.0002 (resolution) + $0.0003 (models). 57 node items: 35 update,
17 keep, 3 remove, 2 merge; 22 answers below the 0.7 confidence bar. Low-confidence answers are
recorded as `defer` or overridden with a stated reason. JEV labels text; it does not judge pixels,
audio realism, or platform performance.

## Decision summary

| Decision | JEV signal | Final |
|---|---|---|
| Video model | Kling 4.0 4.00/1.00; Wan 3.0 3.95/0.95; Seedance 2.5 3.00/0.99 | **Kling 4.0**, 30 s |
| Resolution | 1080p level 3.00; 720p level 2.00; 480p level 0.00 | **1080p** (720p is the budget fallback) |
| Image model | nano-banana-pro / seedream 5.5 / qwen 3 Pro / gpt-image-2.6 tie at ~2.98 | **nano-banana-pro** (flagship tie-break) |
| Duration | 30 s is the longest available for image-to-video | **30 s** |
| 480p publish | all 480p options score level 0 | **No** — preview only |
| Spend gate | Run Config default false | **Keep** |
| Agents | keep/update, no confident remove | **Keep two** until A/B |
| Ledger | keep | **Google Sheets**, cost split caveat |
| Trends | update only for secret handling | **Keep** per user decision |

Projected cost per video at Kling 4.0 1080p + nano-banana-pro: **$6.38 + $0.09 = $6.47**,
about **$194/month** at one per day. Kling 4.0 720p would be $4.37/video (~$131/month).

## Node decisions (all 57)

Counts: keep 32, update 22, defer 3.

| Node | Type | JEV | Conf | Decision | Reason |
|---|---|---|---:|---|---|
| Get Content History | googleSheets | update | 0.99 | **update** | Bind the Malika credential; sheet tab still named CelebrityHistory. |
| AI Brain (DeepSeek) | agent | update | 0.84 | **update** | Prompts now name MiniMax H3 and Seedance; tighten the JSON contract. Keep two agents until the A/B. |
| Structured Parser | outputParserStructured | update | 0.77 | **update** | Use an explicit schemaType and length limits, not only an example. |
| Content Validator Agent | agent | update | 0.95 | **update** | Platform limits need deterministic validation; keep until the one-agent A/B. |
| Validator Output Parser | outputParserStructured | update | 0.68 | **update** | Use an explicit schemaType and length limits, not only an example. |
| MiniMax H3 | httpRequest | update | 0.85 | **update** | Replace with nano-banana-pro for the first frame (JEV image tie, flagship choice). |
| Check Image Status | httpRequest | update | 0.79 | **update** | Add bounded retry for transient Kie errors. |
| Create Video (Seedance 2.5) | httpRequest | update | 0.92 | **update** | Replace with Kling 4.0; resolution decision below. |
| Check Video Status | httpRequest | update | 0.87 | **update** | Add bounded retry for transient Kie errors. |
| Initiate Upload | httpRequest | update | 0.97 | **update** | Bind the Brightbean API credential. |
| Split Parts | code | update | 0.88 | **update** | Add the multipart continuation call only if assets exceed 8 parts; current 30 s videos fit. |
| Complete Upload | httpRequest | update | 0.96 | **update** | Bind the Brightbean API credential. |
| Check Media Ready | code | update | 0.79 | **update** | JEV update, confidence 0.79: No API to poll asset status; strict failure chosen. |
| TikTok Creator Info | httpRequest | update | 0.97 | **update** | Bind the Brightbean API credential; add retry for transient GET. |
| Post Facebook Mixelc | httpRequest | update | 0.95 | **update** | Bind the Brightbean API credential. |
| Post Instagram | httpRequest | update | 1 | **update** | Bind the Brightbean API credential; validate caption length. |
| Post TikTok | httpRequest | update | 0.89 | **update** | Bind the Brightbean API credential. |
| Post YouTube | httpRequest | update | 0.99 | **update** | Bind the Brightbean API credential. |
| Check Post Status | httpRequest | update | 0.89 | **update** | Bind the Brightbean API credential; transient failures stay in the poll loop. |
| Classify Post Status | code | update | 0.96 | **update** | JEV update, confidence 0.96: Deadline 10 minutes; no channel-id matching when multiple channels per post. |
| Log Success | googleSheets | update | 0.99 | **update** | Bind the Malika credential; cost is split across five channels. |
| Log Failed Post | googleSheets | update | 0.96 | **update** | Bind the Malika credential. |
| Run Config | set | update | 0.41 | **keep** | JEV update 0.41 (unsure); the toggle is the spend gate. |
| Paid Run Allowed? | if | keep | 0.93 | **keep** | JEV keep, confidence 0.93. |
| Paid Run Blocked | noOp | remove | 0.36 | **keep** | Explicit terminal for blocked runs; JEV remove at 0.36 confidence. |
| Schedule Trigger | scheduleTrigger | keep | 0.97 | **keep** | JEV keep, confidence 0.97. |
| Get Celebrity Trends | httpRequest | update | 0.77 | **keep** | User decision: inline SerpAPI key stays in the private repo; executeOnce already applied. JEV wanted update for credential risk only. |
| Format History for Exclusion | code | keep | 0.71 | **keep** | JEV keep, confidence 0.71. |
| DeepSeek Chat Model | lmChatDeepSeek | keep | 0.96 | **keep** | JEV keep, confidence 0.96. |
| Think | toolThink | remove | 0.35 | **keep** | JEV remove at 0.35 confidence (unsure); user previously kept. Revisit after the one-agent A/B. |
| Think2 | toolThink | remove | 0.44 | **keep** | JEV remove at 0.44 confidence (unsure); same as Think. |
| Wait Image | wait | update | 0.72 | **keep** | JEV update 0.72 but only suggests timing change; no measured reason. |
| Image Poll Timeout | code | keep | 0.91 | **keep** | JEV keep, confidence 0.91. |
| Image Ready? | if | update | 0.52 | **keep** | JEV update below 0.7 confidence; no evidence-backed change. |
| Image Failed? | code | keep | 0.76 | **keep** | JEV keep, confidence 0.76. |
| Validate Image URL | code | keep | 0.88 | **keep** | JEV keep, confidence 0.88. |
| Wait Video | wait | update | 0.45 | **keep** | JEV update 0.45 (unsure); no measured reason. |
| Video Poll Timeout | code | keep | 0.8 | **keep** | JEV keep, confidence 0.8. |
| Video Ready? | if | update | 0.68 | **keep** | JEV update below 0.7 confidence; no evidence-backed change. |
| Video Failed? | code | keep | 0.71 | **keep** | JEV keep, confidence 0.71. |
| Validate Video URL | code | keep | 0.45 | **keep** | JEV keep 0.45 (unsure); hardening and cost capture already present. |
| Publish Config | set | update | 0.48 | **keep** | Manual draft/live toggle is the testing mechanism. |
| Split Parts In Batches | splitInBatches | keep | 0.68 | **keep** | Needed for per-part retry. |
| Upload Part | httpRequest | update | 0.69 | **keep** | JEV update 0.69 (unsure); retried, credential-free by design. |
| Collect Parts | code | update | 0.6 | **keep** | JEV update 0.60 (unsure); completeness assertions already present. |
| TikTok Can Post? | if | keep | 0.84 | **keep** | JEV keep, confidence 0.84. |
| Build TikTok Failure | code | keep | 0.69 | **keep** | JEV keep 0.69; merge candidate deferred. |
| Post Facebook Jarche | httpRequest | merge | 0.23 | **keep** | JEV merge at 0.23 confidence is invalid: a second account needs its own post node. |
| Merge Posts | merge | keep | 0.41 | **keep** | JEV keep 0.41 (unsure); required aggregation. |
| Wait Publish | wait | update | 0.35 | **keep** | JEV update 0.35 (unsure); fixed 30 s interval is acceptable. |
| Merge Status Envelope | code | update | 0.48 | **keep** | JEV update 0.48 (unsure); id matching already implemented. |
| IF Settled? | if | keep | 0.75 | **keep** | JEV keep, confidence 0.75. |
| IF Published? | if | keep | 0.97 | **keep** | JEV keep, confidence 0.97. |
| Download Video | httpRequest | merge | 0.4 | **defer** | JEV merge 0.55 (unsure). Removing the duplicate GET needs binary reuse; deferred to the single-download refactor. |
| Video Size | code | update | 0.6 | **defer** | Part of the single-download refactor; keep until binary reuse exists. |
| Download Video For Upload | httpRequest | update | 0.61 | **defer** | Same single-download refactor. |
| Collect Post IDs | code | keep | 0.67 | **keep** | Necessary aggregation for reconciliation; JEV keep at 0.67 (unsure) but no alternative exists. |


## Setup decisions outside the node list

| Area | Finding | Decision |
|---|---|---|
| Credentials | 12 nodes have no credential binding in the export: 9 Brightbean, 3 Google Sheets | Bind `Brightbean API` and `Malika` before any live run |
| Kie auth | Kie nodes use the `Kie Bearer Auth account` credential; no inline token | Keep |
| SerpAPI | Inline 64-char key in parameters, user decision for a private repo | Keep; rotate if the repo is ever shared |
| Error workflow | None bound | Add one small Error Trigger workflow (P1) |
| Job identity | Idempotency keys use `$execution.id`; restart repeats paid work | Defer durable job ledger until recovery matters |
| Media readiness | No Brightbean asset-status endpoint; strict `ready` gate | Keep strict; failures are explicit |
| Cost ledger | `creditsConsumed` × $0.005, split across 5 channel rows | Keep; a failed channel's row carries 0 |
| Partial upload | More than 8 parts unsupported | Defer continuation call until a 30 s asset needs it |
| Duplicate download | Video fetched twice because `Video Size` drops binary | Defer single-download refactor (P1) |

## 480p question

Costs for 30 s, no video input:

| Option | 30 s cost | JEV level |
|---|---:|---:|
| Wan 3.0 480p | $1.20 | 0.00 |
| Seedance 2.5 480p | $2.78 | 0.01 |
| Seedance 2.5 flash 480p | $2.78 | 0.01 |
| Kling 4.0 480p | not offered (720p minimum) | — |
| Wan 3.0 720p | $2.40 | 2.00 |
| Kling 4.0 720p | $4.28 | 2.00 |
| Kling 4.0 1080p | $6.38 | 3.00 |

480p saves $3–5 per day versus Kling 720p but every 480p option landed at the bottom of the
resolution scale. On phones and in YouTube Shorts it reads soft, and softness plus compression
makes motion artifacts and fake fur/water detail more visible, not less. Use 480p only as an
internal preview: Seedance 2.5 draft mode generates a 480p preview with a task ID valid for
7 days; generate the publishable clip at 720p or 1080p after the prompt is settled.

If the hard ceiling is $2/video, Wan 3.0 720p at $2.40 is cheaper than Seedance 480p at $2.78
and is publishable. There is no quality reason to publish 480p while Wan 720p exists.

## Implementation queue

P0 — configuration, no new paid test required:
1. Bind `Brightbean API` (9 nodes) and `Malika` (3 nodes).
2. Add bounded retries to Check Image Status and Check Video Status.
3. Set explicit `schemaType` and max lengths on both parsers.
4. Switch the image node to `nano-banana-pro` and the video node to Kling 4.0, 30 s, 1080p
   (or 720p if the budget is $131/month rather than $194/month). Pull Kling's keyframe-to-video
   schema first; field names differ from Seedance.

P1 — structural, needs fixtures:
5. Single download with binary reuse; remove one GET and possibly `Video Size`.
6. Multipart continuation when `partCount > 8`.
7. Add an Error Trigger workflow.
8. One-agent A/B against the current two-agent output; keep the winner.

P2 — deferred until volume or recovery needs justify it:
9. Durable job identity across executions; reuse Kie task IDs and Brightbean asset/post IDs.
10. Kie callbacks to replace polling.
11. Publisher sub-workflow if another workflow needs the same five-channel logic.

## Limits

- JEV scored attributes supplied by this review; it cannot verify visual realism or audience fit.
- Prices are list prices from the live KIE price cards on 2026-11-28; top-up bonuses and beta
  pricing can lower them.
- No paid generation or workflow execution was performed for this record. Model quality remains
  an unverified hypothesis until the A/B.
- The current file's node count is 57; the previous Codex review used the 54-node revision.
