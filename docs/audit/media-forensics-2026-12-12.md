# Media forensics — business-collapse-short-002 / 2026-12-12-b

Read-only measurement. Source untouched; scratch frames kept outside the repo.
No semantic content, narration or caption claim is made.

## Source

`pipelines/blender_kie/runs/business-collapse-short-002/2026-12-12-b/final.mp4`

- size 8,291,699 bytes
- sha256 `9e7a7bc12cab6691618a6180253c5b173c8adb8c4fa2a091add4acf4488be6fa`

## Measured

| Item | Value |
|---|---|
| Container / duration | mp4, 94.000000 s, 705,676 b/s |
| Video | h264 High, yuv420p, 480x854, 24 fps, 2256 frames, 561,982 b/s |
| Audio | AAC LC, fltp, 96,000 Hz, 2 ch, 94.000000 s, 136,290 b/s |
| Full decode | exit 0, zero error lines |
| Black | 92.000–93.958 s, total 1.958 s (single interval) |
| Freeze (n=0.003, d=0.5) | 0–2.0 s; 32.167–47.0 s; 92.0–94.0 s; unique total 18.833 s |
| Silence (−35 dB, 0.4 s) | 7 intervals, total 29.330 s; longest 85.664–94.005 s (8.342 s) |
| Loudness | I −14.22 LUFS, LRA 5.80 LU, TP −1.44 dBTP |
| Project targets | −14 LUFS, ≤ −1 dBTP — measured, not a verdict |
| A/V drift | audio 94.005333 s vs video 94.000000 s = +5.333 ms = 0.128 frame at 24 fps |
| Scene cuts (>0.4) | 17.0 s, 47.0 s, 77.0 s |
| Frame samples | t=0, 23.5, 47, 70.5, 93.95; hashes distinct; t=0 and t=93.95 uniform dark |

## What this supports

- Earliest silence findings (94 s runtime, ~29.3 s silence) reproduce on this file.
- The tail is a real 1.958 s black interval ending at 93.958 s, with ~2 s of freeze into EOF.
- Audio loudness sits 0.22 LU below the project target; true peak is inside the −1 dBTP limit.
- Drift is sub-frame; AAC priming/padding may explain it. No perceptual sync test was run.

## Limitations

- Freeze/black detection identifies static or dark picture only; whether long statics are
  intended graphics is unverified without viewing.
- Silence intervals are level-based; gaps over 0.7 s are hypotheses, not defects.
- The first frame is uniform dark gray, not blackdetect-flagged; an opener may read as blank
  by eye even though it passes the black check.
- No listening, no caption coverage, no semantic frame review. Five samples over 94 s.
- 96 kHz audio is unusual but was measured as-is; nothing was resampled or re-encoded.
