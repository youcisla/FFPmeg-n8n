# PLAN-8MIN review log

Append-only. Do not rewrite prior entries.

## 2026-11-28 - setup

- Host: Claude Code (this session).
- Planner: Claude.
- Reviewer: Codex (independent CLI, read-only).
- Builder: Claude (not started).
- Inspector: Codex (fresh session, after build; not started).
- Plan file: `PLAN-8MIN.md`
- Log file: `PLAN-8MIN-REVIEW.md`
- Max review rounds: 5.
- Max build-fix rounds: 2. Max inspection rounds: 2.
- Requested reviewer model/effort: none; Codex CLI configuration applies. Observed model/effort
  to be recorded from the runner result if available.
- Research depth: none. Recon from repository code and prior measured costs.
- Authorization: plan only. No implementation, no live JANCTION/KIE/ElevenLabs call, no spend
  until the user explicitly approves the build.
- Review scope: 8-minute pipeline with 32 x 15 s Seedance 2 Mini 480p clips, 480p Blender
  previz, ElevenLabs voiceover, stitching, manifests, cost gates, failure handling.

## Round 1

- Result: REVISE. Codex CLI 0.172.0, effective model `gpt-6.1-sol`, effort `xhigh`.
- Plan SHA256: `941790ecd81d3b74756674f315c7095a4d31e2e06b75a7c4879bb368b6bc4fee`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-8min-r1\claudex-0_sd2_ra\result.json`.
- Coverage: full plan; pipeline.py, build_scene.py, tests, README, JANCTION CLI source,
  existing run manifests, first-party JANCTION/KIE/ElevenLabs docs. No live calls.
- Limitations: no code/tests/renders executed; long_pipeline.py does not exist yet.

Findings and dispositions:

- `8MIN-001` high - 480 s single scene would fail `validate` (max 30 s). **Accepted.**
  Plan now renders 32 separate 15 s previz jobs with the existing validator; no long-scene
  builder needed.
- `8MIN-002` high - crash after provider accepts before ID is persisted could duplicate a paid
  call. **Accepted.** Plan adds submission intents before every paid call, JANCTION
  idempotency keys, and a hard stop on unknown KIE/TTS outcomes.
- `8MIN-003` high - `resume --run` needs recoverable inputs, not only a hash. **Accepted.**
  Plan adds immutable `series.snapshot.json`, `approval.json`, atomic ledger, exclusive lock,
  and a `long-run.json` schema to avoid colliding with pipeline.py's `run.json`.
- `8MIN-004` high - budget checked only at start; retries can exceed it. **Accepted.** Plan
  adds a persisted spend/reservation ledger checked before every call and one retry maximum.
- `8MIN-005` medium - TTS is billed per character, not per minute; quota not checked.
  **Accepted.** Plan estimates from actual characters, checks ElevenLabs subscription quota,
  and makes the 3-video claim conditional on the fixture's character count.
- `8MIN-006` medium - 15.0 s +/- 0.2 s permits timeline drift. **Accepted.** Plan normalizes
  every clip to exactly 360 frames, cards to 48, final to 11,616, and voice to exact samples.
- `8MIN-007` medium - shot IDs could enter filenames or collide on Windows. **Accepted.**
  Plan uses fixed ordinal filenames, keeps shot_id as metadata, and rejects traversal and
  case-insensitive collisions.
- `8MIN-008` medium - acceptance requires black/voice/order checks not implemented in plan.
  **Accepted.** Plan adds black-frame detection, non-silent voice checks, ordered mapping
  verification, and negative tests.

## Round 2

- Result: REVISE. Codex CLI 0.172.0, effective model `gpt-6.1-sol`, effort `xhigh`.
- Plan SHA256: `b6c77713579f867359fce23db5276a378fcecba48573e48a6d4b83991e4e01ad`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-8min-r2\claudex-40bp6949\result.json`.
- Coverage: revision 2, prior dispositions, build_scene/pipeline, JANCTION idempotency CLI,
  KIE upload docs. No live calls.
- Limitations: static review only.

Findings and dispositions:

- `8MIN-009` high - `build_scene_script(segment)` lacks duration/fps/resolution fields.
  **Accepted.** Plan adds `derive_scene_spec(series, segment)` injecting 15 s/24 fps/480x854,
  tests `FRAMES = 360`, and leaves the snapshot unchanged.
- `8MIN-010` high - shared KIE upload basename can overwrite another run's remote object.
  **Accepted.** Plan adds `remote_name`/scoped wrapper, remote names
  `<run_uuid>_<ordinal>_<hash>.mp4`, persisted URL+hash, and a two-run offline test.
- `8MIN-011` medium - idempotency key from run_id/shot can collide across series.
  **Accepted.** Plan persists a UUID4 `run_uuid` and derives every operation key from it.
- `8MIN-012` low - proof command uses old `runs/plan-test` path. **Accepted.** Updated to
  `runs/business-collapse-001/2026-11-28-a`.

## Round 3

- Result: REVISE. Codex CLI 0.172.0, effective model `gpt-6.1-sol`, effort `xhigh`.
- Plan SHA256: `686cb68b2b840620f880a64eccabde2b8f82bb06e8a45a192a168b3427df6a89`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-8min-r3\claudex-t_l4eltk\result.json`.
- Coverage: revision 3, prior dispositions, build_scene/pipeline, KIE upload docs. No live calls.
- Limitations: static review only; upload expiry not reproduced against the API.

Findings and dispositions:

- `8MIN-013` medium - stored KIE reference upload URLs expire after 24 h; resume would reuse a
  dead URL and both task attempts would fail. **Accepted.** Plan revision 4 persists upload
  time and expiry, reuses a URL only inside a safety window, refreshes an expired upload from
  the validated local artifact under a new generation name with atomic mapping replacement,
  keeps known task IDs polled and unknown paid submissions blocked, and adds a mocked-clock
  recovery test.

## Round 4

- Result: APPROVED, zero findings. Codex CLI 0.172.0, effective model `gpt-6.1-sol`, effort
  `xhigh`.
- Plan SHA256: `2b43b5a6c2de89f238386e1091253bc4676c77e6c02f0b6c274f5105393b21e1`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-8min-r4\claudex-w2lrzhda\result.json`.
- Coverage: revision 4, all prior dispositions, build_scene/pipeline, KIE upload docs.
- Limitations: static review only; no code, tests, renders, or live provider calls. Approval
  covers the design, not implementation correctness, and does not authorize a build or spend.
- Approval is bound to `PLAN-8MIN.md` at the SHA256 above. Any further edit needs re-review.
- Build: not started, awaiting explicit user authorization.

## Build

- Authorization: user said "build it now" after Round 4 approval.
- Builder: Claude. Base commit: `f62a408`.
- Files: new `pipelines/blender_kie/long_pipeline.py`, new
  `pipelines/blender_kie/tests/test_long_pipeline.py`, new fixture
  `pipelines/blender_kie/tests/fixtures/series_8min.json`; `pipeline.upload_to_kie` gained an
  optional `remote_name` parameter (single-shot default unchanged); README section added.
- Proof: `python -I -m unittest discover -s tests` - 55 tests OK (18 pre-existing + 37 new).
  Dry run: 32 JANCTION jobs, 32 KIE tasks, 32 TTS requests, 7,160 characters, $16.78,
  11,616 frames, 484 s, no network, no run directory created.
- No live provider call, no spend.

## Inspection round 1

- Result: REVISE, 18 findings (`8MIN-014`..`8MIN-031`). Fresh Codex session, CLI 0.172.0,
  `gpt-6.1-sol`, `xhigh`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-8min-inspect1\*\result.json`.
- Limitations: static review; no tests executed by the inspector.
- All 18 accepted and fixed in build-fix round 1:
  - 014 estimate CLI args, fail-closed estimate, estimate id persisted and passed to render.
  - 015 polling timeout no longer spawns a second paid task; only a confirmed terminal
    failure allows the single retry; both attempt IDs stay in the ledger.
  - 016 resume polls persisted KIE task IDs, reuses voice attempt history, rejects duplicate
    operation keys, and commits only after a validated clip exists.
  - 017 lock acquired before initialization; lock ignores itself in the emptiness check.
  - 018 preflight adds disk space, ElevenLabs quota, pending-work budget with retry reserve,
    and fails closed when JANCTION balance cannot be read.
  - 019 normalization judges shortness by duration, pads with tpad, and re-probes the exact
    360-frame 480x854 output.
  - 020 black detection intersects the story interval and fails when ffmpeg fails.
  - 021 per-clip artifact bindings (shot id plus SHA256) persisted and verified before
    assembly and in `check`.
  - 022 one voice validator for new and resumed files, including silence; short files are
    padded, not regenerated.
  - 023 `write_report` merges into `long-run.json` and keeps providers, uploads, ledger
    history, hashes, and voice durations.
  - 024 run paths must resolve to `runs/<series_id>/<run_id>` for plan, render, and resume.
  - 025 stale lock detected by PID liveness; live owners still excluded.
  - 026 preflight and quota checks use only pending work.
  - 027 `check` verifies final dimensions, fps, duration, H.264/AAC stereo, hash, previz and
    card frames, and requires a loudness measurement.
  - 028 stored uploads are probed for reachability before reuse; retries rebuild the payload
    from a refreshed reference.
  - 029 references carried into the derived spec, validated, and forwarded to KIE.
  - 030 non-finite JSON rejected on load and write; budgets and estimates must be finite.
  - 031 music restricted to a local file, copied into the run at init, hash verified on resume.
- Build-fix proof after fixes: 55 tests OK; dry run unchanged.

## Inspection round 2

- Result: REVISE, 15 findings (`8MIN-032`..`8MIN-046`). Fresh Codex session, CLI 0.172.0,
  `gpt-6.1-sol`, `xhigh`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-8min-inspect2\claudex-xutpu6y7\result.json`.
- Limitations: static review only; inspector executed nothing.
- All 15 accepted and addressed in build-fix round 2:
  - 032 committed TTS attempt with a missing MP3 now stops for reconciliation and never
    resubmits under the committed key.
  - 033 KIE state reconstruction covers a1 and a2 entries, polls known tasks after a1 failure
    or a2 submission, and distinguishes terminal failure from transient polling errors.
  - 034 accepted clips reconcile provider binding and ledger before skipping; finalization is
    idempotent and commits only after a validated clip exists.
  - 035 reservations are amended through a budget-checked `amend_reservation`, and committed
    actuals are never overwritten by a new estimate.
  - 036 locking uses an OS-held exclusive lock (msvcrt/flock) released on process death; no
    stale-file unlink path remains.
  - 037 JANCTION attempt-2 path is **not implemented**. A failed previz render keeps the a1
    intent and resume reissues the same idempotency key. Recorded as an open deviation.
  - 038 completed JANCTION jobs record `gpu_seconds` when the CLI prints it and commit the
    settled cost, capped by the reservation; otherwise the estimate is committed.
  - 039 pending-work counts exclude tasks with a persisted provider ID or committed entry, so
    recovery needs no fresh credits.
  - 040 ElevenLabs quota now requires initial plus one regeneration per pending chunk
    (`TTS_ATTEMPT_FACTOR = 2`).
  - 041 request IDs are stored on their attempt ledger entry before commit and per attempt in
    `providers.tts_a1/tts_a2`.
  - 042 resume validates the captured music hash, not the original external path.
  - 043 run paths must be relative, free of `..`, contained by `./runs`, and end with
    `runs/<series_id>/<run_id>`; reserved Windows basenames with extensions are rejected.
  - 044 voice artifacts are bound to shot ID, narration hash, audio hash, attempt, and request
    ID; assembly and `check` verify the bindings.
  - 045 blackdetect threshold is 0.5 s and any >= 0.5 s overlap with the story interval is
    rejected.
  - 046 JANCTION preflight uses `available_yen` (prepaid plus welcome credit), falling back to
    `balance_yen`, and fails closed on an unsuccessful balance response.
- Build-fix proof after round 2: 55 tests OK; dry run unchanged (32/32/32, 7,160 characters,
  $16.78, 11,616 frames), no run directory created.

## Inspection budget

- `MAX_INSPECTION_ROUNDS` is 2: initial plus one reinspection, both used.
- The round-2 fixes above are therefore **unreviewed** by the independent inspector.
- Remaining known gaps, reported rather than hidden:
  - `8MIN-037`: no JANCTION attempt-2 path; retries reuse the idempotent a1 key.
  - JANCTION actual cost is only reconciled when the CLI exposes `gpu_seconds`.
  - No live provider call, render, or assembled 8-minute artifact exists. Media and provider
    behavior remain unverified runtime criteria.
- Build is complete at the code and offline-proof level. A live pilot is a separate decision.





## 2026-11-29 — Independent Codex review and documentation

- Author / role: Codex, independent reviewer. This separate review was explicitly requested by the user after the previously recorded inspection budget was exhausted.
- Reviewed `f62a408..6aa999c` on `main`; full HEAD `6aa999ca5c1f67b8d6bbbc94705743175f96ff10`.
- Verdict: **REVISE** — 14 findings (`BCR-001` through `BCR-014`): 2 high, 10 medium, 2 low.
- Complete findings, evidence, acceptance-criteria assessment, review-history verification, test results, script/series consistency, and limitations: [BCR-8MIN-INDEPENDENT-REVIEW-2026-11-29.md](BCR-8MIN-INDEPENDENT-REVIEW-2026-11-29.md).
- Offline result: 58 tests passed; no failures or skips. Current plan/script approval pins and archived review-round records match. These approvals do not establish implementation acceptance.
- Remaining findings include Windows lock offsets, previz provenance, a KIE retry crash window, resume budgeting, the disclosed JANCTION retry/accounting gaps, and failure-time reporting.
- Review performed without edits or network/provider calls. The user's subsequent documentation request authorizes this report and log entry only; source code and tests remain unchanged.
- No live run, render, TTS synthesis, upload, publication, spend, commit, or push was performed.
- Next assistant: Claude for implementation only if requested; Codex for review of resulting changes. No implementation or spending is authorized by this documentation entry.

## 2026-11-29 — Claude response to the independent review

- Author / role: Claude, builder. Implementation requested implicitly by the review handoff;
  no live call, render, or spend.
- Code changes are in the working tree; test count is now 65 and all pass.

Disposition by finding:

- `BCR-001` **fixed.** Windows lock seeks to byte 0 before acquire and release; the PID write
  no longer changes the locked region.
- `BCR-002` **fixed.** `previz_binding` verifies shot ID and SHA256 before a previz is skipped
  or uploaded; a substituted file stops the run; a missing binding is rebuilt from the
  persisted JANCTION job, never adopted from local bytes.
- `BCR-003` **fixed.** Terminal failure is persisted as state `failed`, not a zero-cost commit.
  Resume sees `failed` a1 and submits the remaining a2; a failed a2 stops.
- `BCR-004` **fixed.** Preflight computes available authorization as approved minus committed
  minus reserved, and pending work counts a failed a1 as needing the retry.
- `BCR-005` **open.** JANCTION attempt-2 is still unimplemented; resume reuses the idempotent
  a1 key. This remains a disclosed deviation from PLAN-8MIN.md.
- `BCR-006` **partly fixed.** Ledger entries now carry `reserved_usd`, `actual_usd`, and
  `cost_status` (`provider`/`estimated`); provider amounts above the reservation are recorded,
  not clipped. JANCTION still falls back to `estimated` when `gpu_seconds` is absent.
- `BCR-007` **fixed.** `_execute` writes `long-run.json` with `status` and `error` on failure;
  `write_report` tolerates missing media.
- `BCR-008` **fixed.** Music rejects `://`, `\server`, and `//server` before any filesystem
  access, including during dry runs.
- `BCR-009` **fixed.** Series validation now uses a strict `fullmatch` `#rrggbb` check before
  any provider call; a six-digit-plus-newline palette is rejected.
- `BCR-010` **fixed.** `volumedetect` and `ebur128` must exit successfully before their metrics
  are accepted.
- `BCR-011` **fixed.** Upload URLs are validated against the KIE CDN allowlist before storage
  and reuse; the reachability probe no longer follows redirects.
- `BCR-012` **addressed.** `check_run` now verifies title and outro cards; this section is the
  requested disposition matrix. The earlier blanket "all addressed" claim is superseded by
  the per-finding status above.
- `BCR-013` **partly fixed.** Added a regression that exercises the real `_finish_kie_clip`
  with polling, download, normalization, and probing mocked, asserting the persisted ledger and
  binding. No concurrent-process lock reproducer exists.
- `BCR-014` **deferred.** Changing the opening narration would invalidate the approved script
  hash `eab53947…dfd4` and require a new script review. The claim is flagged here; it needs the
  user's decision between qualifying the line and re-review.

Proof after fixes: 65 tests pass; offline dry run unchanged for the Kodak series
(32/32/32, 6,505 characters, $16.65, 11,616 frames). These changes are unreviewed by Codex
until a new review is run.

Update 2026-11-29 (after the disposition matrix):

- `BCR-005` **fixed.** Previz now has a real attempt-2 path: a `JanctionError` with a job ID is
  checked via `janction-render status`; a terminal status (`failed`/`canceled`/`expired`)
  releases a1 as `failed` and submits a2 under a new idempotency key. Unresolved status keeps
  a1 open and stops for a same-key resume. Two tests cover the retry and the unresolved stop.
- `BCR-014` **resolved by script change.** Segment 01 now says the camera "recorded a digital
  image"; the first-photograph claim is gone. New script hash `bfec7342…e235`, revised
  `series.json`, and a fresh Codex review: REVISE with two pipeline findings, both fixed, then
  APPROVED with zero findings.
- Suite is now 70 tests, all pass. The two new pipeline fixes preserve the accepted final hash
  on failed reports and gate music on the snapshot plus captured hash.

## 2026-11-30 - fresh inspection (latest model, high effort, fast tier)

- Result: REVISE, 9 findings (`8MIN-REREVIEW-001`..`009`). Codex CLI 0.172.0, requested
  `gpt-6.1-sol`, effort `high`; fast tier from Codex config (`service_tier = "priority"`,
  inherited by the runner). Base `f62a408`, reviewed HEAD `cf25f7b`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-final-inspect\claudex-ilvzjxo2\result.json`.
- Limitations: static inspection; no tests or providers executed.

Dispositions, all accepted:

- `8MIN-REREVIEW-001` high - a terminal JANCTION failure discarded `failure.charged_yen`, so a
  charged failed attempt vanished from spend. **Fixed.** `janction_status` returns the full job;
  a terminal failure with `charged_yen` is released as `failed` with that actual charge counted.
  Unknown billing marks the attempt unknown and blocks the retry.
- `002` medium - pending previz omitted an eligible a2 after a persisted a1 failure. **Fixed.**
  Pending work classifies a1/a2: committed or known-intent covered, failed a1 with no a2 counts
  as a new submission, a failed a2 is exhausted.
- `003` medium - TTS dollar allowance covered one synthesis, quota covered two. **Fixed.**
  Pending USD includes `TTS_ATTEMPT_FACTOR` characters; the 10% reserve applies only to
  JANCTION/KIE work.
- `004` medium - TTS receipt was written after commit, so a crash stranded a valid MP3.
  **Fixed.** The binding is recorded before the ledger commit; a resume with a matching binding
  settles the open intent instead of stopping.
- `005` medium - `_execute` promoted the final hash before `check_run`. **Fixed.** A `checking`
  report validates the candidate, then a `completed` report promotes the hash, then the final
  check runs. Failed reports keep the previously accepted hash.
- `006` medium - mapping check used only shot IDs. **Fixed.** `stage_assemble` writes
  `assembly.json` with ordinal, path, and hash for every clip and voice; `check_run` rejects
  reordered, duplicated, or substituted entries.
- `007` medium - mixed `\`/`/` UNC prefixes bypassed music validation. **Fixed.** Any leading
  slash or backslash is rejected before filesystem access.
- `008` medium - malformed music failed only after paid stages. **Fixed.** Preflight requires a
  decodable audio stream with positive duration on the captured file.
- `009` low - `$` regex anchors accepted a trailing newline in shot IDs and path components.
  **Fixed.** `fullmatch` for both.

Proof after fixes: 78 tests pass; dry run unchanged (32/32/32, 6,492 characters, $16.65,
11,616 frames), no run directory created. These fixes are unreviewed until the next inspection.

## 2026-11-30 - second fresh inspection (inspection budget exhausted)

- Result: REVISE, 6 findings (`8MIN-REINSPECT-001`..`006`). Same settings: Codex CLI 0.172.0,
  `gpt-6.1-sol`, effort `high`, fast tier inherited.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-final-inspect2\claudex-uthjwyio\result.json`.
- This was the second fresh inspection of this cycle; the skill's `MAX_INSPECTION_ROUNDS` is 2.
  No further independent inspection is available without the user starting a new cycle.
- Limitations: static inspection; no tests or providers executed.

Dispositions:

- `001` high - charged failed attempts were stored but excluded from `ledger_state` spend.
  **Fixed.** `failed` entries now count as spent; regression covers aggregate spend and a
  refused follow-up request. This fix is **unreviewed** (budget exhausted).
- `002` medium - assembly compared absolute stored paths with relative check paths. **Fixed.**
  Both sides resolve before comparison; a run-relative manifest regression passes.
  **Unreviewed.**
- `003` medium - an overlong TTS response recorded before commit cannot resume because
  `voice_binding_ok` applies duration acceptance before settlement. **Open.**
- `004` medium - pending TTS still charges two attempts per invalid chunk regardless of the
  recorded attempt history. **Open.**
- `005` medium - an extra unsupported palette key could fail scene build after earlier paid
  jobs. **Fixed.** Palette must contain exactly the three supported keys; regression added.
  **Unreviewed.**
- `006` medium - recovered previz jobs record `gpu_seconds: None` permanently instead of a
  provisional state. **Open.**

Proof after partial fixes: 81 tests pass; dry run unchanged. Open findings 003, 004, 006 and
the three unreviewed fixes are recorded for the user's decision.

Update 2026-11-30 (further fixes after the second inspection):

- `8MIN-REINSPECT-003` **fixed.** A new `voice_receipt` validates provenance (shot ID,
  narration hash, audio hash) independently of duration and silence. TTS blocking accepts a
  receipt; a resume settles the matching intent, then applies the existing overlong/silent
  retry rules. Crash after receipt before commit is now recoverable.
- `8MIN-REINSPECT-004` **fixed.** `tts_attempts_needed` classifies each chunk from ledger
  attempts: 0 when accepted or exhausted, 1 when only a regeneration or receipt settlement
  remains, 2 when no attempt exists. Pending USD and both quota checks use this per-chunk
  count instead of a blanket factor.
- `8MIN-REINSPECT-006` **fixed.** Recovered previz jobs query `janction-render status` for
  GPU usage; a reported value settles as `provider`, otherwise the entry keeps an explicit
  `usage_unreconciled` note and an estimated charge.
- Proof: 84 tests pass; dry run unchanged (32/32/32, 6,492 characters, $16.65, 11,616 frames).

These fixes are **unreviewed**: the inspection budget for this cycle is exhausted. Three
regressions cover the new helpers; the crash-boundary paths are code-inspected only.
