# 8-minute video pipeline map

One page for the `pipelines/blender_kie` long-form pipeline: script to `final.mp4`.
No code reading required. Interactive version: [pipeline-workflow.html](pipeline-workflow.html)
(download and open in a browser).

Short-form mode: the same stages run for 1-32 shots via `short_pipeline.py`, where
`duration = 4 s + 15 s x N` (19 s to 8:04) and costs scale with N. See `PLAN-SHORT.md`.
The local Rust dashboard (`dashboard/`) shows and controls both modes.

Live on Vercel: <https://vercel-pipeline-workflow.vercel.app> — Vercel Authentication is
enabled, so visitors must sign in with an authorised Vercel account.

![8-minute pipeline workflow](pipeline-workflow.png)

## What it does

Turns an approved episode script into a 484-second vertical video using 32 shots.

| Stage | What happens | Provider |
|---|---|---|
| Inputs | 32 narration beats become `series.json` with prompts, palettes and camera moves | local files |
| Plan & preflight | Validates 32 × 15 s, prices the run, checks keys, quota, disk and approved budget | `long_pipeline.py` |
| Previz | Renders 32 short Blender blockouts that fix camera motion | JANCTION cloud Blender |
| Voice | Speaks each narration chunk, 10–14.5 s target | ElevenLabs |
| Clips | Restyles each previz into a 15 s 480p vertical clip | KIE Seedance 2 Mini |
| Assembly | Normalizes every clip to 360 frames, adds 2 s cards, concatenates 11,616 frames, muxes voice at −14 LUFS | ffmpeg (local) |
| Checks | Frame counts, black runs, silence, loudness, segment order, SHA256 bindings | `long_pipeline.py` |
| Output | `final.mp4` at 480×854, 24 fps, 484 s, AAC stereo, plus `long-run.json` | local files |

## Safety rails

- Every paid call is reserved in the ledger before it is sent; retries are budgeted.
- Inputs are frozen in `series.snapshot.json` with a run UUID; resume reads only that snapshot.
- A lost provider outcome stops the run for reconciliation; it never auto-resubmits.
- One retry per operation; JANCTION and KIE retries use distinct idempotency keys.
- KIE reference uploads are refreshed after 24 h or when unreachable.
- The final video hash is promoted only after all checks pass.

## Cost for the Kodak episode

| Item | Estimate |
|---|---|
| JANCTION previz (32 jobs) | $3.83 |
| KIE Mini 480p (32 clips, 2,304 credits) | $11.52 |
| ElevenLabs (6,492 characters) | $1.30 |
| **Total** | **$16.65** |

## Run it

```bash
cd pipelines/blender_kie
python long_pipeline.py plan --series series/business-collapse-001/series.json \
  --out runs/business-collapse-001/2026-11-28-a --dry-run
python long_pipeline.py render --series series/business-collapse-001/series.json \
  --out runs/business-collapse-001/2026-11-28-a --approve-budget 20
python long_pipeline.py check --run runs/business-collapse-001/2026-11-28-a
```

Render needs `JANCTION_RENDER_API_KEY`, `KIE_API_KEY`, `ELEVENLABS_API_KEY`, and a real
`voice.voice_id` in `series.json`. The dry run needs none of them.

## Regenerate the diagram

Source: [`.archify/workflow-8min-pipeline-20261130-121402/candidate.json`](../.archify/workflow-8min-pipeline-20261130-121402/candidate.json)

```bash
node <archify>/bin/archify.mjs finalize workflow \
  .archify/workflow-8min-pipeline-20261130-121402/candidate.json \
  .archify/workflow-8min-pipeline-20261130-121402/8min-pipeline.html \
  --repo-root . --quality showcase --json
```
