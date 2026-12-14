# Video delivery — business-collapse-short-002, local cut (2026-12-13)

First actual film produced by the local Three.js + HyperFrames path. No paid provider,
no cloud render, no publishing. Cost 0 USD.

- Builder commits: `5a4f4cd` (builder + post-production), `85cfa6c` (review fixes).
- Artifacts: `pipelines/blender_kie/runs/business-collapse-short-002/2026-12-13-local/`
  (the `runs/` tree is gitignored; the delivery masters and reports are force-added).
- Owner accepted the cut on 2026-12-13 after round-2 review.

## Masters

| File | Spec |
|---|---|
| `final_captioned.mp4` | 1080x1920, 24 fps, 1372 frames, 57.166667 s, h264 yuv420p + AAC 48 kHz mono, captions burned |
| `final.mp4` | same picture and audio, no captions |
| `animatic.mp4` | 540x960 draft, same cut and audio |

Measured by an independent reviewer, not by the builder: −15.32 LUFS integrated,
LRA 3.5 LU, true peak −1.43 dBTP, 0 decode errors, 0 black frames, 9 silence intervals
totalling 8.62 s (all at beat boundaries), A/V end drift 0.0 ms, concat frame count
201+148+158+136+122+173+137+119+178 = 1372 exactly.

## How it was built

- Narration first, locally: Piper `en_US-ryan-high`, `length_scale` 1.06, one WAV per beat.
- Alignment: faster-whisper `medium.en` on CPU; 141/141 script tokens matched, no missing
  speech. The single "extra" ASR token is a decoder artifact on the plosive onset of
  "Blockbuster" (reproduced on an isolated synth of the same phrase).
- Timeline: `cinematic_timeline.json` under the frozen `timeline-v1` contract; 9 beats,
  integer frames, no overlaps.
- Picture: nine Three.js compositions (`shortfilm.py`), one per beat — storefront street,
  store aisle, counter with accumulating coins, shelf maze, living room, tilted storefront
  with an ONLINE screen band, empty aisle, $320 million document, 50-vs-320 monoliths.
  Capsule characters with walk/sit rigs; keyed and orbiting cameras; deterministic
  frame-indexed animation.
- Render: `hyperframes@0.10.36`, hardware GPU capture, delivery CRF, ~10 min for nine
  1080p shots.
- Post: concat filter with CFR, loudness normalisation, AAC mux, burned ASS captions,
  media-gate report.

## Reports

`media_quality_report.json`, `render_manifest.json` (hashes for all three masters),
`approved_script.md`, `research_dossier.md`, `production_cost_report.md`,
`editorial_review.md`, `frame_contact_sheets/`, `script.json`, `word_timestamps.json`,
`subtitles.srt`, `subtitles.ass`, `narration.wav`.

## Review outcome

Round 1: REVISE — the hook asserted the blocked $50M claim, b05 overreached on causality,
b09 made the blocked claim the thesis, and the media report overstated the freeze result.
Round 2, after fixes: ACCEPT WITH MINOR FIXES — all numeric claims reproduced by an
independent measurement agent; remaining items were b06's missing screen cue (fixed after
the review) and two accepted residuals (b05 has no explicit attribution word; the closing
hold runs 1.24 s).

## Residuals carried forward

- The $50M offer remains unverified; it is spoken once, hedged with "reportedly".
- Primary sources were not re-fetched in this run; factual status is
  `docs/audit/source-dossier-2026-12-12.md`'s.
- Stylised capsule-diorama visuals; no real footage, logos or people.
- Loudness is 1.3 LU below the −14 LUFS target, held back by the −1.0 dBTP ceiling.

## Reproduce

```
cd pipelines/blender_kie
export PIPER_BIN=... PIPER_VOICE=...
python -I -B shortfilm.py build   run=<run dir> width=1080 height=1920
python -I -B shortfilm.py render  run=<run dir> width=1080 height=1920 quality=delivery
python -I -B shortfilm_post.py narration run=<run dir> total=57.167
python -I -B shortfilm_post.py align     run=<run dir> model=medium.en
python -I -B shortfilm_post.py timeline  run=<run dir>
python -I -B shortfilm_post.py captions  run=<run dir>
python -I -B shortfilm_post.py assemble  run=<run dir>
python -I -B shortfilm_post.py manifest  run=<run dir>
python -I -B shortfilm_post.py gate      run=<run dir>
```
