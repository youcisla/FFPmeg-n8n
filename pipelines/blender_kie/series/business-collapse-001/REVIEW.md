# Script review log - business-collapse-001

Append-only. Do not rewrite prior entries.

## 2026-11-28 - setup

- Host: Claude Code.
- Planner: Claude.
- Reviewer: Codex (independent CLI, read-only).
- Builder: Claude (no build for this artifact; later series JSON).
- Inspector: Codex (fresh session, after a JSON is generated; not started).
- Plan file: `pipelines/blender_kie/series/business-collapse-001/script.md`
- Log file: `pipelines/blender_kie/series/business-collapse-001/REVIEW.md`
- Max review rounds: 3.
- Research depth: none; facts from general knowledge, flagged in the script.
- Authorization: script review only. No render, no TTS call, no KIE/JANCTION call, no spend.
- Scope: 32 x 15 s narration segments for an 8-minute Kodak case study, 25-42 words each,
  retention, factual accuracy at the documented confidence level, production fit with the
  approved `long_pipeline.py` blockout.

Local pre-checks before review:

- 32 segments parsed; all narrations 25-42 words (min 26, max 38).
- Total narration 1,015 words, 6,441 characters.
- Estimated TTS cost at $0.0002/credit: $1.29 for this episode.

## Round 1

- Result: REVISE, 10 findings (`BC-001`..`BC-010`). Codex CLI 0.172.0, `gpt-6.1-sol`,
  effort `xhigh`.
- Script SHA256: `3889b22aef160d6d08283d8e5eb21541e2dcea33ab2b37d06d8cdbb99014ee90`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-script-r1\claudex-i2x12bxi\result.json`.
- Limitations: read-only; no tests or production operations executed.

Findings and dispositions:

- `BC-001` high - segments 2/24/32 asserted single-cause digital suppression; organization
  history is more nuanced. **Accepted.** Segment 2 now separates the early market judgement
  from continued digital research; segment 24 says digital units competed for investment in a
  film-standard company; segment 32 says "developed too slowly". Fact notes record the 1984
  Consumer Electronics unit, 1986 Electronic Photography rename, multiple digital units, and
  the cost/resolution/customer-interest context.
- `BC-002` high - resume could overwrite an accepted clip binding with replaced local bytes.
  **Accepted.** `reconcile_accepted_clip` now verifies recorded shot ID and SHA256, refuses a
  mismatch, and rebuilds a missing record from the persisted provider task instead of trusting
  local bytes. `_record_clip` never overwrites a conflicting record. Regression test added;
  suite now 57 tests, all pass.
- `BC-003` medium - text-bearing and out-of-vocabulary visual directions. **Accepted.** Price
  tags, labels, scoreboard, staircase, anchor, and castle replaced with unmarked blocks,
  shelves, boards, and walls; vocabulary line expanded; no text or numbers on props.
- `BC-004` medium - pullback camera not supported. **Accepted.** Segment 32 uses a static
  camera, which the blockout supports.
- `BC-005` medium - 10 s minimum vs padding policy conflict. **Accepted.** Production
  constraints now state 25-42 words and a 10.0-14.5 s target, with silence padding as the
  documented pipeline fallback. No hard minimum is claimed.
- `BC-006` medium - 1888 was the Kodak camera launch, not company formation. **Accepted.**
  Segment 4 and the fact note now credit the 1888 camera introduction; the 1881 partnership and
  1892 company name are recorded.
- `BC-007` medium - filing did not end independence. **Accepted.** Segment 18 now says the
  filing began a court-supervised reorganization; emergence date 2013 in fact notes.
- `BC-008` medium - Kodak Alaris covered two businesses; retiree-loss claim unsupported.
  **Accepted.** Segment 22 names Personalized Imaging and Document Imaging, describes the sale
  to the UK pension plan as intended to protect retiree benefits, and drops the loss claim.
- `BC-009` medium - patents as one-time asset conflated sale with licensing. **Accepted.**
  Segment 17 distinguishes a portfolio sale from licensing income and its limits; fact notes
  add the licensing nuance.
- `BC-010` low - patent sale date was agreement vs completion. **Accepted.** Fact notes now
  say agreement December 2012, completion February 1, 2013.

Local re-checks after revision: 32 segments, all 25-42 words (min 26, max 38), 1,018 words,
6,505 characters; 57 pipeline tests pass.

## Round 2 attempt

- Runner status: **failed** (`Codex reported a failed turn`), with websocket connection errors
  in stderr. This is not an approval and not a clean review round.
- Captured reply was complete and schema-shaped; verdict **REVISE** with 2 findings
  (`BC-003` remainder, `BC-011`). Treated as review evidence, not as a passing process.
- Script SHA256 in reply: `c97e065910bbad234cdf80531233357c40efc8c231c8ad2ec092b2f56d393d9a`.
- Artifacts: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-script-r2\claudex-wlad4rx1\`.
- Coverage per reply: full script, episode REVIEW.md, clip-recovery path, related tests.
- Limitations per reply: static review; no tests executed; series JSON still absent.

Findings and dispositions:

- `BC-003` medium (remainder) - vocabulary list still excluded curtain, chain, sand, toolbox,
  cassette, pedestal. **Accepted.** Constraint now separates Blender reference geometry (fixed
  list) from KIE prompt props (may add the named abstract props), with text/logos/crowds/real
  people still banned.
- `BC-011` medium - recovery committed the reservation before authoritative credits were read.
  **Accepted.** Reconciliation leaves the intent open, then either settles a verified binding
  with the recorded credits or lets `_finish_kie_clip` poll and commit the provider charge.
  Regression test asserts the entry is still an intent during recovery and settles 60 credits
  at $0.30, not the $0.36 reservation. Suite now 58 tests, all pass.

Round 3 will resume the successful Round 1 session with these dispositions.

## Round 3

- Result: **APPROVED**, zero findings. Codex CLI 0.172.0, `gpt-6.1-sol`, effort `xhigh`.
- Script SHA256: `eab53947af258f7c04796da55ff508c7a7400f188baaf6a32f0e6b8d2b72dfd4`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-script-r3\claudex-9gymkmql\result.json`.
- Coverage: full script, episode REVIEW.md, clip recovery and accounting path, related tests.
- Limitations: static review; no tests executed; generated series JSON and live production
  behavior remain unverified.
- Approval bound to the SHA256 above. Any further script edit needs another review.

## 2026-11-29 - revision after independent BCR review

- Trigger: Codex BCR-014 flagged that "the first digital photograph" was stronger than the
  supporting note. User asked to qualify the line.
- Change: segment 01 now says the camera "recorded a digital image on a cassette tape"; the
  fact note states the narration does not claim the first digital photograph.
- `series.json` narration updated identically; 32 segments, all 25-42 words, 1,017 words,
  6,492 characters.
- New script SHA256: `bfec734297598ce17161c12be2f2f614309354c93f4e40ae5c9263fde1aee235`.
- The prior approval was bound to `eab53947…dfd4` and no longer applies. Fresh review below.

## 2026-11-29 - fresh review of revision 2

- Result: REVISE, 2 findings (`KODAK-REVIEW-001`, `KODAK-REVIEW-002`). Codex CLI 0.172.0,
  `gpt-6.1-sol`, `xhigh`.
- Script SHA256: `bfec734297598ce17161c12be2f2f614309354c93f4e40ae5c9263fde1aee235`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-script-r4\claudex-6vmx30ry\result.json`.
- Script content: reviewer confirmed all 32 narrations match series.json, 26-38 words each,
  1,017 words, 6,492 characters, and the timeline arithmetic.
- Limitations: static review; no tests executed; no render or voice.

Findings and dispositions:

- `KODAK-REVIEW-001` medium - failure reporting could overwrite the accepted final-video hash
  with a stale replacement. **Accepted.** `write_report` now keeps `final_sha256` as the
  accepted hash and records `observed_final_sha256` separately; a completed report sets the
  accepted hash, a failed report never replaces it. `check_run` requires status `completed`
  and a recorded accepted hash, and rejects a changed final.
- `KODAK-REVIEW-002` medium - assembly globbed `music.*`, so a stray file could be mixed into
  a no-music episode. **Accepted.** `captured_music` returns None unless the snapshot specifies
  music; when it does, assembly uses the captured file and verifies its hash against
  `approval.music_sha256`.

Proof after fixes: 70 tests pass. Script unchanged at `bfec7342…e235`; series narration matches.

## 2026-11-29 - re-review after pipeline fixes

- Result: **APPROVED**, zero findings. Codex CLI 0.172.0, `gpt-6.1-sol`, `xhigh`.
- Script SHA256: `bfec734297598ce17161c12be2f2f614309354c93f4e40ae5c9263fde1aee235`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-script-r5\claudex-8nm57kz4\result.json`.
- Coverage: both prior findings and their fixes, report writers, music capture path, checks,
  new regression sources, episode settings and timeline.
- Limitations: static re-review; no tests executed; no render or provider call.
- Approval bound to the SHA256 above. Any further script edit invalidates it.
