# Editorial and technical review of record

Subject: `final_captioned.mp4`, 1080x1920, 24 fps, 1372 frames, 57.17 s.
Builder: this session. The reviews below were run by two read-only agents with fresh
context that did not build anything here, so the verdicts are independent of the builder.
Reviewers measured the artifact themselves; their numbers are quoted, not assumed.

## Round 1 — first cut (55.67 s, 1336 frames)

**Editorial reviewer: REVISE.** Findings:

1. b01 asserted "opened its first store in Dallas", which `docs/audit/source-dossier-2026-12-12.md`
   rates *Reported*, and carried `claim_id: c01`, a claim about the Netflix offer. No register entry
   covered the 1985 sentence.
2. b05 "Broadband turned a trip to the store into a click at home" stated causality the dossier calls
   analysis (B-05b), and rated the claim `high`.
3. b09 made the blocked $50M claim the thesis, never named Netflix, and oversold with "the whole collapse".
4. `media_quality_report.json` reported 16 cues sourced from the timeline while the burned ASS carried 18.
5. Craft (optional): b06's "online service" had no screen cue; b03 coins were hard to read.

**Media reviewer: all measurements reproduce, one false claim.** Freeze list was empty at the
gate's 2.0 s threshold while holds of 0.5–1.7 s existed, and the report did not state the threshold,
so "no freezes" was not a supportable reading. Caption cue count overstated as above. Everything else
— streams, 1336 frames, decode, loudness −15.22 LUFS / −1.32 dBTP, black none, 8 silences,
hash agreement — reproduced exactly.

## Fixes applied after round 1

- b01 rewritten to the verified founding fact and re-registered as `c10`; the Dallas detail dropped.
- b05 rewritten to "mail-order and broadband began turning…"; `c05` downgraded to reported.
- b09 rewritten to name Netflix, hedge the amount, and drop the oversell: "In 2000, Netflix
  reportedly offered itself for fifty million. That is the gap, in two numbers."
- Film extended to 57.17 s so the reworked last line fits with a 1.24 s closing hold.
- Gate now records detector thresholds, lists every hold below the freeze threshold (22), reports
  SRT and burned cue counts separately, and states its coverage basis.
- Manifest gained hashes for all three masters and an honest note that the FFmpeg build claim
  cannot be proven from the artifacts.

## Round 2 — this cut

**Editorial reviewer: ACCEPT WITH MINOR FIXES.** Four of five prior findings fixed; b06's screen cue
was still open at that pass. Verified independently: runtime 57.166667 s, 1080x1920, shot boundaries
contiguous and frame-exact, ASS 18/18 cues at ≤2 lines and ≥1.917 s, cue text identical to the 138-word
script, independent `medium.en` transcription matches every beat, all 15 manifest hashes verify.

Residual items it raised, and what was done:

| Item | Action |
|---|---|
| b06 online-service clause had no screen cue | **Fixed.** A mint "ONLINE" screen band was added to the storefront itself and is in frame for the whole shot (verified at 1.5 s and 6.0 s of the shot). |
| `$320,000,000` prop implied more precision than "about $320M" | **Fixed.** Prop now reads "$320 MILLION". |
| Cost report said 55.67 s | **Fixed.** Now 57.17 s. |
| `c01` registry text still said "Blockbuster declined" unhedged | **Fixed.** Registry now states the decline is reported only and is not spoken. |
| b05 has no explicit attribution word ("began turning") | **Accepted.** The dossier calls the direction well established; the sentence names both drivers and asserts no single cause. |
| End tail 1.24 s | **Accepted.** Deliberate closing hold after the last line; the last caption ends at 56.21 s. |

**Media reviewer (round 2): every numeric claim reproduces**, including 1372 frames, 0.0 ms A/V end
drift, −15.32 LUFS / 3.50 LU / −1.43 dBTP, no black frames, 9 silence intervals totalling 8.62 s
(all at beat boundaries), 22 short holds, and 15/15 hashes. Its findings were omissions and naming
(black `pic_th`, loudness filter settings, a misleadingly named `speech_frames` field), all now
addressed in the report.

## What is honestly not verified

- No human watched the film end to end. Judgements of imagery come from extracted frames and contact
  sheets, and from the reviewers' own extractions.
- The primary sources behind the Blockbuster facts were **not re-fetched** in this run; factual status
  is the repo dossier's. The $50M offer remains unverified and is only ever spoken with "reportedly".
- The visuals are a stylised capsule-diorama built from procedural geometry. No real footage, logos
  or people appear. Whether that style is good enough for publication is an owner decision, not a
  measurable property.
- Loudness sits at −15.3 LUFS, inside the gate's ±2 LU tolerance but 1.3 LU below the −14 target;
  raising it further would push true peak past the −1.0 dBTP ceiling without a limiter.

## Owner acceptance

Accepted as delivered on 2026-12-13 by the repository owner, after round-2 review
(ACCEPT WITH MINOR FIXES). The two accepted residuals stay as they are: b05 carries no
explicit attribution word, and the closing hold runs 1.24 s. No further render was made.


## Voice swap — 2026-12-14 (after acceptance)

At owner request the narration was re-synthesized with Kokoro `am_adam` (local, speed 0.92)
instead of Piper `en_US-ryan-high`. Script, beats, shot starts, picture and captions are
unchanged; only the voice and the audio gaps moved. The two independent reviewers did not
re-run on this voice; their verdicts cover the Piper master. Builder re-checks on the Kokoro
master: 1372 frames, 57.167 s, medium.en alignment 141/141 tokens with no missing or extra
speech, captions identical to the 138-word script, decode 0 errors, 0 black frames,
−15.22 LUFS, −1.31 dBTP, 15 silence intervals totalling 11.25 s (8 beat turns + 7 sentence
pauses of 0.41–0.55 s).
