# Review of record — kodak-short-001 (2026-12-14)

Subject: final_captioned.mp4, 1080x1920, 24 fps, 1466 frames, 61.083 s (first build).
Builder: this session. Reviewer: release-reviewer, read-only, fresh context, did not build.

## Round 1 — independent verdict: REVISE

| Check | Result | Evidence quoted by reviewer |
|---|---|---|
| Factual | **FAIL** | b05 "In 2006, EasyShare led U.S. unit share." had no company attribution (dossier K-08 is company-reported). b06 "Then prices fell" stated K-09 (reported) as fact. b03 K-12 partly documented. Hedges that passed: "reportedly … one hundred forty-five thousand workers"; "dividends" absent; hook dates K-01/K-18 verified. |
| Hook | PASS | frame 0 already shows the lab scene with the first caption; no title delay. |
| Captions | PASS (minor) | ASS 19 cues, all 2 lines, min 1.58 s, monotonic, text == script exactly; sampled frames readable. Minor orphan line breaks. |
| Transcript | PASS | independent medium.en on ffmpeg-decoded PCM recovered all 10 beats; misses are ASR numeral normalisation only (145,000; $998M; $525M; $3B; "you S" for U.S.). |
| Visuals | FAIL (minor) | low-poly scenes match lines but are dark; clipped on-screen type: EasyShare sign showed "Eas", "CHAPTER 11" clipped, "$525M" showed "25M", "2013" clipped. |

Reviewer notes: primary filings not re-fetched (dossier taken as given); no files modified.

## Fixes applied after round 1

1. b05 -> "Kodak reported that EasyShare led U.S. unit share in 2006." (attribution in the spoken line).
2. b06 -> "Kodak reported falling camera prices, and the iPhone put a camera in every pocket."
   (dossier K-09 is the 10-K MD&A; phrased as company-reported). Text is 13 words because the
   14-word form did not fit its spoken slot; b07/b08 starts moved later by 0.7 s so the wording
   stays intact.
3. k05: sign plane reduced to 2.0 wide / font 88 and orbit radius 5.0->4.2 so the full
   "EasyShare" label is in frame; k08: camera pulled back (start z 5.7, end z 3.6) so the
   whole "CHAPTER 11" paper stays in frame; k09: monoliths moved to +/-0.86 with 1.0 text
   planes and camera end z 6.9 so "525M" and "2013" are not cut.
4. Narration, alignment, timeline, captions, masters and gate rebuilt; only b05/b06 re-spoken.

## Status after fixes

Final rebuild after all fixes: 1466 frames, 61.083 s, loudness -15.29 LUFS, TP -1.44, 0 decode errors, 0 black frames; k05 EasyShare label verified whole at 0.6 s and 4.5 s; k08 CHAPTER 11 and k09 525M/2013 verified whole in frame.

Not independently re-reviewed: the fixes are verified by the builder's own gate and frame
checks (recorded in media_quality_report.json and frame_contact_sheets/). Known residual:
the orphan caption line breaks noted by the reviewer remain; scenes are still dark by design.
