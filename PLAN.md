# Plan — replace Blotato with Brightbean in imagevideo2026

Status: revision 4 (addresses Codex review round 3 findings R3-01…R3-04; built under explicit
user override before the round-3 verdict was incorporated into an approved plan)
Date: 2026-11-27
Scope: one workflow, `workflows/imagevideo2026.json` / instance `IDEy6eNDba5io6E1`

## Goal

Retarget the `imagevideo2026` pipeline from Blotato to the Brightbean REST API
(`https://api-platform.brightbean.xyz/api/v1`), keep the Kie.ai image→video stages unchanged,
publish the rendered video to the five connected Brightbean channels, and reconcile each
publication to a terminal state before logging. No ffmpeg anywhere.

## Acceptance criteria

1. `workflows/imagevideo2026.json` contains zero `@blotato/*` nodes and zero X/Twitter nodes.
2. The canonical file is a normalized single-workflow export of `IDEy6eNDba5io6E1`:
   `id`, `name`, `shared[0].workflowId` match the instance. `versionId` is whatever the server
   generates on the last import and is not asserted across imports.
3. Every Brightbean call carries the `Brightbean API` HTTP Header Auth credential and a
   `User-Agent`; every write carries an `Idempotency-Key` derived from execution identity and
   action (`$execution.id + action + channel + publishMode`), never from date alone.
4. Draft run (delivery omitted) creates five Brightbean posts with `status === "draft"`
   (FB Mixelc, FB Jarche, IG cute.baby_family, TikTok JC SHOP, YouTube Tiny Encounters), each
   with the uploaded asset, platform caption, and channel-required options. No public post.
5. Live run (`delivery.mode = "now"`) is polled until terminal: every channel writes a success
   row only after `status === "published"` with a channel `url`; `pending_approval`,
   `partially_published`, `failed`, `rejected`, `changes_requested`, `on_hold`, or a 10-minute
   timeout writes a `FailedPosting` row carrying the observed status/error. One channel never
   blocks another.
6. A Kie `state=fail` ends the run with an explicit error instead of looping to timeout.
7. Round-trip: push normalized local file → import → re-export → node/connection/parameter diff
   empty; post-import export becomes the canonical local file.
8. TikTok preflight runs `GET /accounts/{id}/tiktok-creator-info` before every TikTok post;
   `canPost === false` fails that channel with `cannotPostReason`; `privacyLevel` is chosen from
   `privacyLevelOptions`; comment/duet/stitch flags come from the response.

## Evidence collected

- Instance: n8n 2.8.4, no ffmpeg binary, `n8n-sync.timer` inactive
  (`systemctl is-active` → `inactive`). Manual SSH export/import is the live mechanism;
  CONVENTIONS §7 is stale and gets corrected.
- Instance database `/home/opc/.n8n/database.sqlite`: `credentials_entity` count = **0**. Every
  credentialed node currently references a missing credential. Live verification is blocked
  until the credentials in §Preconditions are recreated in the instance UI.
- `workflows/imagevideo2026.json` today is an untracked byte-copy of `nanobananHailu.json`
  (id `LYDX638oAIHVPZk2`). Never a base. Step 0 replaces it from the instance.
- Instance vs that stale copy: same 36 nodes/connections; three parameter drifts (Google Sheets
  node missing explicit `operation`/`returnAllMatches`; both parsers missing `schemaType`).
  Fresh export is authoritative; explicit fields are written and must survive round-trip.
- Brightbean OpenAPI (live spec) verified:
  - `POST /api/v1/posts/` body as previously noted; **omission of `delivery` is the documented
    draft path** ("A create saves the draft first, then sends it on when it has a `delivery`").
  - `post.status` enum `draft|pending_approval|approved|changes_requested|rejected|queued|
    scheduled|publishing|published|partially_published|failed|on_hold`; `channels[]` carries
    per-channel `status`, `url`, `error`, `warnings`.
  - Publication is asynchronous: create can return `publishing`; `GET /posts/{id}` must be
    polled. `GET` responses also carry ETag/`If-None-Match` support.
  - `GET /accounts/{id}/tiktok-creator-info`: `canPost`, `cannotPostReason`,
    `privacyLevelOptions[]`, `commentDisabled`, `duetDisabled`, `stitchDisabled`,
    `maxVideoPostDurationSec`.
  - Media upload as documented: initiate → parts (max 8 initial URLs) → complete; complete
    returns the asset object whose `id` is used in `mediaAssetIds`.
  - `perAccount.options` is keyed by the account's `capabilities.optionsKey`
    (`{youtube:{...}}`, `{tiktok:{...}}`, `{instagram:{...}}`), not flat.
  - Cloudflare rejects Python default UA; send `User-Agent: ffpmeg-n8n/1.0`.
  - Accounts verified with the key (`GET /api/v1/accounts/` → 200). Five UUIDs match the
    workspace exactly; table below.
- Review provenance: round 1 was a Claude review caused by a wrong `--host` flag; treated as
  supplementary. Round 2 is the Codex review of revision 2 (verdict REVISE, 8 findings).

| Channel | Account UUID | title supported | mediaRequired | optionsKey |
|---|---|---|---|---|
| facebook Mixelc | b7b8793e-8d41-447b-a188-9f12ac440460 | no | null | facebook |
| facebook Jarche | a026961f-27b7-437d-8c81-bff69887fe76 | no | null | facebook |
| instagram cute.baby_family | 9b7923a6-8531-4895-979a-ac4d88bcfe07 | no | visual | instagram |
| tiktok JC SHOP | bb79d3e5-ecf6-4977-b133-11271819b48f | no | visual | tiktok |
| youtube Tiny Encounters | f6fc4ff0-4936-48a6-987a-6bac32af2682 | yes | video | youtube |

## Preconditions (must be true before live verification; not before build)

Create these credentials in the instance UI; the DB currently has none:

| Credential name in workflow | Type | Used by |
|---|---|---|
| `Kie AI` | HTTP Header Auth | Create Image, Check Image Status, Create Video, Check Video Status |
| `DeepSeek API` | DeepSeek API | both LangChain agents |
| `SerpAPI` | HTTP Query Auth | Get Celebrity Trends |
| `Malika` | Google Sheets OAuth2 | 3 Google Sheets nodes |
| `Brightbean API` | HTTP Header Auth (`Authorization: Bearer bb_live_…`) | all Brightbean nodes |

The Brightbean key was pasted into chat and must be rotated before production activation; the
rotation updates this credential and the MCP registration only.

## Decisions (user-confirmed)

- Drop X/Twitter; Brightbean has no X. 9 post nodes → 5.
- Publish to the five connected Brightbean channels.
- Sync: CLI primary (SSH export/import), opencli browser for visual verification.
- In-place update of `imagevideo2026` is an explicit exception to CONVENTIONS §2
  ("never edit in place"). Rollback: `backups/imagevideo2026_pre-brightbean_2026-11-27.json`
  committed before the edit, plus the baseline git commit. Exception recorded in the log and
  commit message.
- User authorized build after the review passes; live runs still need explicit go-ahead because
  they spend Kie credits and publish publicly.

## Approach

### Step 0 — establish the real base and normalization

```
ssh … 'export PATH=/opt/node/bin:$PATH && /opt/npm-global/bin/n8n export:workflow \
  --id=IDEy6eNDba5io6E1 --output=/tmp/iv2026-base.json'
scp …:/tmp/iv2026-base.json /tmp/iv2026-base.json
```

Then normalize with a small Node step implemented in `scripts/sync-n8n.ps1`:

- `n8n 2.8.4 export` writes a JSON **array** even with `--id`. Parse, assert `length === 1`,
  unwrap to a single object.
- Assert `id === "IDEy6eNDba5io6E1"`, `name === "imagevideo2026"`,
  `shared[0].workflowId === id`, non-empty `versionId`.
- Write `backups/imagevideo2026_pre-brightbean_2026-11-27.json` (array form, as exported) and
  `workflows/imagevideo2026.json` (normalized object).
- Commit the baseline before structural edits.

`versionId` is import-generated: after every successful import the post-import export is adopted
as the canonical local file, and equality is asserted for `id`/`name`/`shared.workflowId` and for
nodes/connections/parameters — never for `versionId`.

### Node graph changes

Remove 10 Blotato nodes (`Upload to Blotato`, `Post Twitter`, `Post Instagram`,
`Post Facebook`, `Post Tiktok`, 5× `Post YouTube …`).

Media and publish path (after `Validate Video URL`):

1. `Publish Config` — Set node, `includeOtherFields: true`, `publishMode: "now"`.
2. `Download Video` — HTTP GET `{{ $('Validate Video URL').first().json.videoUrl }}`,
   file response, binary `data`. Retry 3×.
3. `Video Size` — Code: `await this.helpers.getBinaryDataBuffer(0,'data')`; returns
   `{mediaType:"video", sizeBytes}`; throws above 200 MB.
4. `Initiate Upload` — HTTP POST `/media/uploads`, JSON `{mediaType,sizeBytes}`,
   `User-Agent`, `Idempotency-Key: {{ $execution.id }}-media-init`.
5. `Download Video For Upload` — HTTP GET of the same `videoUrl`, binary `data`
   (second GET; avoids cross-node binary access).
6. `Split Parts` — Code: `await this.helpers.getBinaryDataBuffer(0,'data')`, split by
   `$('Initiate Upload').first().json.partSize`, each item
   `binary.data = await this.helpers.prepareBinaryData(slice,…)`, `pairedItem:{item:0}`.
   Throws when `partCount > urls.length` with a `shortcut:` comment (max 8 initial URLs).
7. `Split Parts In Batches` — Split In Batches, batch size **1**, so every `Upload Part`
   invocation handles one part and `retryOnFail` actually retries it.
8. `Upload Part` — HTTP PUT `{{ $json.url }}`, binary `data`, full response, retry 2×,
   `onError: continueErrorOutput` → `Log Media Failure`. Loops back to node 7.
9. `Collect Parts` — Code (runs from the batch node's `done` output): for
   `i = 0 .. partCount-1` read `$('Upload Part').all(0, i)[0].json.headers` and take
   `etag`/`ETag`; assert count, order `1..partCount`, every etag non-empty; emit one item
   `{mediaAssetId, parts:[{partNumber:i+1, etag}]}`, `pairedItem:{item:0}`.
10. `Complete Upload` — HTTP POST `/media/uploads/{{ $json.mediaAssetId }}/complete`,
    body `{parts}`, `User-Agent`, `Idempotency-Key: {{ $execution.id }}-media-complete`,
    retry 3×.
11. `TikTok Creator Info` — HTTP GET `/accounts/<tiktok-uuid>/tiktok-creator-info`, no cache,
    `User-Agent`, on the TikTok branch only.
12. `TikTok Can Post?` — IF `$json.canPost`; false → `Prep Failed Row` with
    `Error = cannotPostReason`.

Post nodes (each `onError: continueErrorOutput`), all bodies produced by **one
`JSON.stringify({...})` expression** — never string interpolation into JSON text, so captions
containing newlines/quotes serialize correctly:

| Node | Account UUID | Caption | Body additions |
|---|---|---|---|
| Post Facebook Mixelc | b7b8793e-…-440460 | `platforms.facebook.caption` | — |
| Post Facebook Jarche | a026961f-…-fe76 | `platforms.facebook.caption` | — |
| Post Instagram | 9b7923a6-…-fe07 | `platforms.instagram.caption` | `options:{instagram:{aiGenerated:true}}` |
| Post TikTok | bb79d3e5-…-f48f | `platforms.tiktok.caption` | privacy/interaction options from creator info, `aiGenerated:true`; **no title** (title.supported=false) |
| Post YouTube | f6fc4ff0-…-2682 | `platforms.youtube.caption` | `title` (title.supported=true), `options:{youtube:{containsSyntheticMedia:true}}` |

YouTube body (shape applies to all five):

```js
={{ JSON.stringify({
  accounts: ["f6fc4ff0-4936-48a6-987a-6bac32af2682"],
  caption: $('Content Validator Agent').first().json.output.platforms.youtube.caption,
  mediaAssetIds: [$('Complete Upload').first().json.id],
  perAccount: {
    "f6fc4ff0-4936-48a6-987a-6bac32af2682": {
      title: $('Content Validator Agent').first().json.output.platforms.youtube.title,
      options: { youtube: { containsSyntheticMedia: true } }
    }
  },
  ...($('Publish Config').first().json.publishMode === 'now' ? { delivery: { mode: 'now' } } : {}),
  idempotencyKey: $execution.id + '-youtube-' + $('Publish Config').first().json.publishMode
}) }}
```

TikTok adds from `$('TikTok Creator Info').first().json`:

```js
privacyLevel: json.privacyLevelOptions.includes('PUBLIC_TO_EVERYONE')
  ? 'PUBLIC_TO_EVERYONE' : json.privacyLevelOptions[0],
allowComment: !json.commentDisabled,
allowDuet: !json.duetDisabled,
allowStitch: !json.stitchDisabled,
aiGenerated: true
```

Headers on all five: `User-Agent: ffpmeg-n8n/1.0`,
`Idempotency-Key: {{ $execution.id }}-<channel>-{{ $('Publish Config').first().json.publishMode }}`.
Idempotency covers retries **within one execution** and separates draft from live. Whole-run
re-execution creates a new execution id and therefore new posts — documented limitation; the
operator checks Brightbean before re-running.

Publication reconciliation (fixes async status):

13. `Merge Posts` — Merge (append), 5 inputs.
14. `Collect Post IDs` — Code: for each response emit
    `{postId: $json.post.id, platform: <label>, title, cameraStyle, attemptStart: Date.now()}`
    from `$('Content Validator Agent').first()` and a static account→label map.
15. `Wait Publish` — Wait 30 s (single node, all items).
16. `Check Post Status` — HTTP GET `/posts/{{ $json.postId }}`, `User-Agent`,
    full response; retry 2×.
17. `Classify Post Status` — Code: merge GET response with per-item metadata (platform, title,
    cameraStyle). Terminal set: `published`, `partially_published`, `failed`, `rejected`,
    `changes_requested`, `on_hold`. Emit `{settled, published, platform, title, cameraStyle,
    status, error, url, attemptStart}`. If not settled and elapsed > 10 min, mark settled with
    `status = "timeout_<lastStatus>"` and `error = "publish not confirmed within 10 min"`.
    Channel `error` from `post.channels[].error` wins over post-level error.
18. `IF Settled?` — false → back to `Wait Publish`; true → `IF Published?`.
19. `IF Published?` — true → `Log Success`; false → `Prep Failed Row` → `Log Failed Post`.
20. `Prep Failed Row` — Code, also receives the five post nodes' error outputs: normalizes to
    `{title, platform, error, status}`; platform from the node's account label when missing.
21. `Log Success` — uses per-item fields: `Title = $json.title`,
    `CameraStyle = $json.cameraStyle`, `Platform = $json.platform`, `Status = "success"`,
    `Cost = 0.25` (single row per channel after confirmed publication).
22. `Log Failed Post` — `{Date, Title, Platform, Error, Status, Cost}` from item fields.
23. `Log Media Failure` — append to `FailedPosting` with `Platform = "media"`, from the upload
    chain's error outputs.
24. `Image Failed?` / `Video Failed?` — Code on the false branch of each status IF: throw on
    `state === 'fail'`, pass through otherwise.

Poll timers: `staticData.pollTimers[$execution.id]` with pruning of entries older than 30 min.
Wait `webhookId`s regenerated to unique UUIDs.

Expected final node count: **55** (verified by import round-trip).
Breakdown: 36 − 10 Blotato + 29 added (Publish Config; Download Video; Video Size;
Initiate Upload; Download Video For Upload; Split Parts; Split Parts In Batches; Upload Part;
Collect Parts; Complete Upload; TikTok Creator Info; TikTok Can Post?; Build TikTok Failure;
5 post nodes; Merge Posts; Collect Post IDs; Wait Publish; Split Status In Batches;
Check Post Status; Classify Post Status; IF Settled?; IF Published?; Log Media Failure;
Image Failed?; Video Failed?).

Round-3 refinements applied at build time:

- `Classify Post Status` echoes `postId`, `accountId`, `platform`, `title`, `cameraStyle`,
  `attemptStart` on every output, so the second poll iteration still has a post id.
- Status checks run one item per `Split Status In Batches` invocation; `retryOnFail` applies per
  item, and an exhausted GET degrades to `check_failed` (settled, failure row) instead of
  aborting reconciliation for every channel.
- `TikTok Creator Info` error output feeds `Build TikTok Failure`; `canPost === false` and HTTP
  failure both produce a TikTok failure row.
- Terminal classification is mode-aware: `draft` settles (verification outcome) instead of
  polling for 10 minutes; `pending_approval` settles immediately as a failure in live mode;
  only `publishing`/`queued`/`scheduled`/`approved` can time out.
- `Validate Video URL` hardening restored: https only, rejects localhost/`.local`/IPv6 literals
  and private, loopback, link-local, CGNAT, multicast IPv4 ranges. Verified by executing the
  embedded code on 7 positive/negative cases.
- Credential references for Kie/DeepSeek/SerpAPI/Sheets are absent from the instance export
  because the instance credential store is empty; n8n import preserves that absence. They must
  be selected in the UI after the credentials are recreated.

### Sync tooling and docs

`scripts/sync-n8n.ps1` (~60 lines):

- `pull`: export by ID → normalize (unwrap single-element array, validate identity) → write
  `workflows/imagevideo2026.json`; prints id/name/versionId.
- `push`: abort if `n8n-sync.timer` is active; write a temp **array** `[workflow]` and
  `n8n import:workflow --input=<tmp>`; on success re-export and overwrite the local file with
  the normalized post-import export; print node/connection/parameter diff (expected empty).
- No git commands. Commit/push is a separate explicit step per CONVENTIONS §3.
- Then opencli browser opens the workflow URL and screenshots the canvas.

Docs: correct `CLAUDE.md` sync section (timer measured inactive; CLI primary) and replace the
stale §7 claims in `docs/CONVENTIONS.md`. No duplication.

## Verification

Static:

1. `node -e "JSON.parse(require('fs').readFileSync('workflows/imagevideo2026.json','utf8'))"` —
   single object, parses.
2. Asserts: `id/name/shared[0].workflowId` equal instance; node count **54**; zero
   `/blotato/i` types; zero `platform === 'twitter'`; every Brightbean node references credential
   name `Brightbean API`; no `bb_live_` or `Bearer ` string; `User-Agent` and `Idempotency-Key`
   present; unique `webhookId`s; bodies use `JSON.stringify`; no `delivery` key in the
   `publishMode !== 'now'` path (static check of the expression).
3. `git add -N workflows/imagevideo2026.json`; `git diff` inspected.

Round-trip:

4. `powershell -File scripts/sync-n8n.ps1 -Mode push` → import exit 0.
5. Canonical local file replaced by the post-import export; assert identity fields and empty
   node/connection/parameter diff against the pushed object; name count is 1.
6. `git status` shows only intended files; commit + push to `origin main` (explicit step).

Live (needs credentials from §Preconditions + user approval; each run spends Kie credits):

7. Preflight: `GET /api/v1/accounts/` returns the five UUIDs with expected handle/platform.
8. Record `active`/`triggerCount` before import and after; import must leave `active === false`.
9. Scratch helper step: a one-node test workflow with a Code node asserting
   `typeof this.helpers.getBinaryDataBuffer === 'function'` and
   `typeof this.helpers.prepareBinaryData === 'function'`; delete afterwards.
10. `publishMode = "draft"`, push, `n8n execute --id=IDEy6eNDba5io6E1` (server, explicit PATH).
    Expected: five posts `status: "draft"`, captions/titles/options correct, asset
    `processingStatus` ready/processing, five sheet rows with non-success status, zero public
    posts. No Kie re-run is needed for the live step if the same run's asset is reused? No —
    each execution regenerates; cost accepted.
11. `publishMode = "now"`, push, execute once. Expected within the poll window: all five
    `published` with `url`, five `success` rows, no `FailedPosting`. Any `pending_approval` is
    logged as failure with that status and reported as a permission problem.
12. opencli screenshots: Brightbean `/publish` and the n8n canvas.
13. Activate only after step 11 passes; re-export to confirm `active: true` when the user wants
    the 18:00 schedule.

Failure-path checks (scratch workflow only):

14. Scratch copy `imagevideo2026_brightbean_scratch`: new id/name, **Manual Trigger** replacing
    the schedule trigger (wired to the original first node), `publishMode="draft"`, no schedule,
    bogus UUID for one channel. Expected: one `FailedPosting`, four drafts. Delete scratch;
    re-export production to confirm unchanged.
15. Bad download URL in scratch: expect one `Log Media Failure` row (`Platform = media`), no
    posts. Also test a non-first-part transient failure if a multi-part asset is available.

## Risks and open questions

- **Credentials absent on instance**: live steps blocked until all five are recreated.
- **Key rotation** before production activation.
- **Idempotency scope** is single-execution; whole-run rerun duplicates (documented; operator
  checks Brightbean first).
- **Async publish** may exceed 10 min on platform side; classified as timeout failure, not
  silently success.
- **TikTok privacy choice**: `PUBLIC_TO_EVERYONE` when allowed, else first allowed option.
  A stricter privacy policy would need a user decision.
- **maxVideoPostDurationSec** cannot be checked without ffprobe; Brightbean/conversion is the
  enforcement point.
- **Part count > 8** unsupported; explicit error, `shortcut:` comment.
- **Two downloads** of the Kie asset (bandwidth for reliability).
- **DNS rebinding / redirects** beyond literal https/private-host checks are out of scope.
- Sheet `Cost` stays 0.25 per row; cost accuracy is a separate ticket.

## Review round 3 dispositions (Codex, revision 3 → REVISE)

| Finding | Disposition |
|---|---|
| R3-01 poll loop loses `postId` | Accepted — classifier echoes all metadata on every item |
| R3-02 no error handling on TikTok info / status check | Accepted — error output → `Build TikTok Failure`; status checks run one per batch, exhausted GET becomes `check_failed` |
| R3-03 draft/approval misclassified | Accepted — `draft` and `pending_approval` settle immediately; timeout reserved for in-flight states |
| R3-04 URL hardening dropped | Accepted — hardening restored in `Validate Video URL`, 7 positive/negative cases executed |

Earlier rounds: round 1 (Claude, wrong `--host`) 18 findings — all accepted in revision 2;
round 2 (Codex) R2-01…R2-08 — all accepted in revision 3.

## Build record

- Built under the user's explicit "build it now" instruction while round 3 was still in flight.
  This overrides plan approval: the build is **not reviewer-approved**; a fresh Codex inspection
  of the diff is required before activation.
- Static verification: `verify-brightbean.cjs` PASS — 55 nodes, 17 HTTP nodes, identity fields,
  no Blotato/X, credentials/headers/idempotency present, no key strings, unique wait webhookIds,
  all nodes reachable, URL-hardening cases correct.
- Import: `n8n import:workflow` succeeded. Post-import export: 55 nodes, connections and
  parameters identical, `versionId` regenerated to `c250318c-8f59-49a6-be69-3f3f192e205a`.
- Canonical local file adopted from the post-import export.
- opencli canvas check: 55 rendered nodes, 78 edges.
- Credential references for Kie/DeepSeek/SerpAPI/Sheets are absent from the instance export
  because the credential store is empty; import preserves that absence. They must be selected
  in the UI after credentials are recreated.
- Live verification remains blocked on the five credentials in §Preconditions.
  Order of operations after creating them: select each credential in the instance UI, then
  `sync-n8n.ps1 -Mode pull`, then make local edits, then push. Pushing a pre-selection file
  erases the UI credential mappings.

Inspection round 2 (Codex, post-fix): REVISE with 4 findings, all addressed in the local build:
explicit `executionOrder: v1` plus every channel's error output wired into its Merge input
(R5-01); transient status-check failures stay eligible for polling until the 10-minute deadline
(R5-02); credential-selection ordering documented (R5-03); comparator now covers
`alwaysOutputData`, `executeOnce`, `continueOnFail`, workflow settings and `active` (R5-04).
Inspection budget (2 rounds) is exhausted, so these last edits are **unreviewed by the
inspector** and must be treated as such until a fresh inspection is run.

## Non-goals

- ffmpeg assembly, trimming, cover frames, duration probing.
- Kie callback webhook rework (AUDIT R1) or the job table (AUDIT §2).
- Other workflows.
- Deleting stale `workflows/nanobananHailu.json` (report only).
- X/Twitter publishing.
- A persistent job ledger for cross-execution idempotency.
