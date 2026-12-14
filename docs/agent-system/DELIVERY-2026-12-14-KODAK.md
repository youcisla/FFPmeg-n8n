# Video delivery — kodak-short-001, local cut (2026-12-14)

Second film from the local Three.js + HyperFrames path, and the first built with the
episode-driven `film_builder.py` (new subject, new scene registry, JSON spec). Cost 0 USD;
no paid provider, no cloud render, no publishing.

- Artifacts: `pipelines/blender_kie/runs/kodak-short-001/2026-12-14-local/`
- Builders: `film_builder.py` (new), `shortfilm.py` / `shortfilm_post.py` (camera-key rebase,
  episode shot-id support, narration cache, loudness compression).

## Masters

| File | Spec |
|---|---|
| `final_captioned.mp4` | 1080x1920, 24 fps, 1466 frames, 61.083333 s, h264 yuv420p + AAC 48 kHz mono, captions burned |
| `final.mp4` | same picture/audio, clean |
| `animatic.mp4` | 540x960 draft |

Builder-measured (media gate): integrated loudness -15.28 LUFS,
LRA 2.6, true peak -1.44 dBTP, decode errors
0, black frames 0, 13 silence
intervals, captions 15 SRT / 19 burned.
Runtime 61.083333 s clears the 60 s floor with 1.08 s margin.

## Subject and evidence

Kodak, chosen because `docs/audit/source-dossier-2026-12-12.md` already holds a Kodak claim
register (K-01..K-28) built from SEC filings. Claims spoken: c01–c10 in `script.json` and
`research_dossier.md`. Primary sources were not re-fetched this run; statuses are the dossier's.
Hedges kept: "reportedly" on the 145,000 workforce; EasyShare share attributed to the company;
"dividends" not spoken (false after 2009); no "first ever" superlative.

## Production

- 123-word script, Kokoro `am_adam` at speed 0.92 (local), 10 beats, 60–65 s target.
- faster-whisper `medium.en` alignment: 121/127 script tokens matched (95.3%); the 6 misses are
  ASR segmentation of "145 ,000" and "you S" for "U.S." — no missing speech.
- 10 scene-specific Three.js environments: 1975 camera lab, 1888 shop, film factory with
  spinning reels, declining bar chart warehouse, EasyShare table, smartphone + fading cameras,
  patent wall + coins, Chapter 11 boardroom, $525M/2013 handoff, motion-picture-film line.
- HyperFrames 0.10.36, hardware GPU capture, delivery CRF.
- Independent editorial review dispatched 2026-12-14 (see `editorial_review.md` when the verdict
  lands; this file records builder measurements only).

## Known limits

- Stylised capsule-diorama look; no real footage or logos.
- 9 `caption_gap` and 13 `silence_gap` warnings are intentional pauses (beat turns and short
  sentence pauses).
- 1080p pass took ~25 min under load (user Chrome + workers); no benchmark claim.
