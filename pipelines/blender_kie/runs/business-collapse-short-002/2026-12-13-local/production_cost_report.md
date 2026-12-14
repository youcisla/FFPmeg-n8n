# Production cost report — 2026-12-13 local cut

## Money spent

| Item | Provider | Cost |
|---|---|---|
| Narration (local Kokoro `am_adam` via kokoro-onnx) | none, local CPU | 0.00 USD |
| Word alignment (faster-whisper small/medium.en, local) | none, local CPU | 0.00 USD |
| Scene rendering (Three.js via HyperFrames CLI, local GPU) | none, local | 0.00 USD |
| Assembly, captions, encoding (FFmpeg 8.1.1, local) | none, local | 0.00 USD |
| Stock footage, music, images, generative video | none used | 0.00 USD |
| **Total** | | **0.00 USD** |

No API key was read from the environment for this run. No KIE, ElevenLabs, Higgsfield,
JANCTION or other paid endpoint was called. The HyperFrames CLI printed
`.env: ignoring JANCTION_RENDER_API_KEY, KIE_API_KEY, ELEVENLABS_VOICE_ID`, so no
provider credential was even loaded into the render process.

## Time spent (measured)

| Stage | Wall clock |
|---|---|
| Kokoro narration, 9 beats + layout (Piper build before it) | ~2 min |
| faster-whisper alignment (small.en, then medium.en) | ~4 min |
| Draft renders, 9 shots at 540x960 | ~3.5 min |
| Delivery renders, 9 shots at 1080x1920 | 10 min 13 s (first pass, sum of per-shot timings) |
| Re-renders after review (s01, s08 x3, s06 x3, s09 x2) | ~4 min |
| Assembly, caption burn, gate | ~2 min |
| **Render total** | **~23 min** |

Per-shot delivery renders: s01 1m17, s02 0m41, s03 0m56, s04 0m57, s05 2m16, s06 0m54,
s07 1m29, s08 0m51, s09 1m30. Hardware GPU capture, 1080x1920, 24 fps, delivery CRF.

## What this buys compared with generative video

A 57.17 s vertical master for 0 USD and about 23 minutes of local compute, at the cost
of a stylised capsule-diorama look rather than photoreal footage. The same runtime from
a paid video model would cost per generated second times a retry factor; that comparison
was **not** measured in this run because no priced benchmark generation was authorised or
purchased. Any per-second figure would be an estimate, not evidence.

Cost per accepted second here: 0.00 USD. The real currency is local compute time.

## Not included

- Electricity and machine depreciation.
- My own review time.
- The paid lanes from the earlier sprint (pricing registry, credential rotation) which
  remain blocked and unrelated to this film.
