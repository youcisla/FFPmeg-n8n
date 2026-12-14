# Blockbuster Kokoro master — independent requalification and candidate (2026-12-14)

Baseline preserved untouched: `pipelines/blender_kie/runs/business-collapse-short-002/2026-12-13-local/`
(accepted 2026-12-13; Kokoro voice swapped 2026-12-14 by its builder only).
Candidate: `pipelines/blender_kie/runs/business-collapse-short-002/2026-12-14-candidate/`.

## Independent technical audit of the Kokoro master (media-forensics worker)

- `final_captioned.mp4`, `final.mp4`, `animatic.mp4`: h264 High 1080x1920 (animatic 540x960),
  24/1, yuv420p, **1372 frames exact**, 57.166667 s, AAC LC 48 kHz mono 57.166667 s, A/V end
  drift 0.000 ms, full decode exit 0 with no error lines.
- Loudness: **−15.22 LUFS, LRA 2.40 LU, −1.31 dBTP** (loudnorm I=-14:TP=-1:LRA=11).
- Black frames: none. Freezedetect (−60 dB, 0.5 s): **18 intervals** 0.50–1.50 s; at the gate's
  2.0 s threshold none. Silencedetect (−35 dB, 0.4 s): **15 intervals, 11.248 s** (7 at beat
  turns, 7 inside beats, 1 trailing).
- Scene cuts detected at 8 cuts matching shot boundaries exactly (frames 201, 349, 507, 643,
  765, 938, 1075, 1194).
- Captions burned in (verified at 2.0 s, 12.0 s, 30.0 s); SRT 17 cues and ASS 18 cues both
  ≤2 lines, ≥1 s, monotonic, text identical to the script.
- Shot frame sum 201+148+158+136+122+173+137+119+178 = 1372; **15/15 manifest hashes match**
  disk; all report numbers reproduce.

### Defects found by the audit (fixed or documented this sprint)

1. `render_manifest.json` claimed `voice.engine = piper` on the Kokoro master — **fixed**:
   `shortfilm_post.manifest()` now reads `script.json` voice; Blockbuster manifest regenerated.
2. `freeze: []` is only true at the gate's 2.0 s threshold; all 18 shorter holds are listed under
   `holds_below_freeze_threshold`. Report now states thresholds; no change needed.
3. Caption coverage is computed on SRT cues, not the burned ASS; disclosed in `captions` block.
4. `word_timestamps.json` counts looked inconsistent (`matched_words` 141 > `asr_words` 137)
   because one ASR number token expands to several script tokens — **documented** with a
   `matched_note` field in both runs' files.
5. Manifest `ffmpeg_masters` claim is not provable from files; already flagged in the manifest.

## Independent editorial review (release-reviewer worker): REVISE

The reviewer fetched Netflix 2002 424B4, Blockbuster FY2000 10-K, Newsweek, Fortune, DISH
2011-04-06 8-K/exhibit, DISH Q2 2011 10-Q, DISH FY2011 10-K and 2011 NYT/Hollywood Reporter
coverage. Key finding: the closing line put a **2000 private asking price for Netflix** beside a
**2011 bankruptcy asset bid for Blockbuster** and called it "the gap, in two numbers", implying
comparable values. DISH's 8-K says the winning bid was *valued at ~$320M*, with expected cash
at closing ~$228M after adjustments; the FY2011 10-K shows ~$238M paid. Their proposed fix:
b08 "bid valued at about…" not "bought … for"; b09 must say different company/year/deal.
The worker stopped at its turn limit before transcription or frame inspection, so its audio and
visual criteria were left unverified; the technical audit above covers frame/caption facts.

## Candidate (separate run, same picture, same 1372 frames, 57.167 s)

Only two spoken lines changed; beats b01–b07 are byte-identical (narration cache) and the nine
picture shots are the accepted master's files:

- b08: "Dish won the bankruptcy auction with a bid valued near three hundred twenty million dollars."
- b09: "The Netflix offer was reportedly fifty million. Different company, different year, different deal."

b09 start moved +0.16 s (49.74 → 49.90) so the longer b08 fits its slot; the cut at frame 1194
is unchanged. Verified on the candidate: alignment 141/141 tokens, missing [], extra [];
1372 frames, 57.167 s, −15.20 LUFS, −1.31 dBTP, 0 decode errors, captions regenerated (17 SRT,
burned ASS refit), manifest and gate written. Not independently re-reviewed yet; the original
accepted master stays untouched.
