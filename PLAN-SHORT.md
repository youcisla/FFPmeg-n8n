# PLAN-SHORT - parameterized short-form pipeline (1-32 shots)

Status: approved 2026-12-06 via `docs/SHORT-PIPELINE-DASHBOARD-BRIEF.md`. No implementation,
no live run, no spend until the brief's evidence gates are met.

## Goal

One command plans and, after approval, produces a vertical business case-study video of any
length from 19 s (1 shot) to 8:04 (32 shots) using the same stages as the 8-minute pipeline:

    total_frames  = 96 + 360 * N     (2 x 48-frame cards + N x 15 s at 24 fps)
    total_seconds = total_frames / 24
    duration      = 4 s + 15 s * N

The short-form default is N = 6, a 94 s episode with 6 Seedance 2 Mini 480p clips, 6 Blender
previz renders, and 6 ElevenLabs narration chunks. `long_pipeline.py` keeps its exact-32 CLI
contract; `short_pipeline.py` is the multi-length CLI over the same core.

## Acceptance criteria

1. `plan` validates 1-32 segments with unique shot IDs, 15 s each, 25-42 word narration chunks,
   and rejects 0, 33, duplicates, traversal IDs, or a duration mismatch.
2. `plan --dry-run` prints N JANCTION jobs, N KIE tasks, N TTS requests, the narration character
   count, and a fixture-specific cost within the configured budget.
3. No network call and no spend in `--dry-run`.
4. The 8-minute CLI still rejects any segment count other than 32, and its dry-run output for
   `series/business-collapse-001` is byte-identical to the pre-change output.
5. Frame counts are derived per series: every previz and clip is 360 frames, cards are 48
   frames, and the final video is exactly `96 + 360 * N` frames.
6. `check` rejects wrong frame totals, black frames inside the story interval, silent
   narration, duplicated mappings, and loudness outside -16..-12 LUFS for the series length.
7. Resume reads only the persisted snapshot; a short snapshot validates on resume.
8. Approval binds the plan file: runs with N != 32 record `PLAN-SHORT.md`'s SHA256.
9. Offline tests cover segmentation math, range validation, budget refusal before a retry,
   and the unknown-outcome stop.

## Assumptions

- Same providers and models: JANCTION EEVEE previz, ElevenLabs TTS, KIE
  `bytedance/seedance-2-mini` 480p, 9:16, `generate_audio: false`.
- One KIE task and one TTS chunk per 15 s shot; no sub-15 s shots and no 30 s KIE tasks.
- 480x854, 24 fps, H.264 + AAC stereo, about -14 LUFS.
- Music stays optional and is captured into the run directory when configured.
- The dashboard is the recommended (not required) way to edit N and the series.

## Cost model

Formulas are unchanged from `PLAN-8MIN.md`; only N varies.

| Item | Formula | N = 6 (94 s) |
|---|---|---|
| JANCTION previz | N x 360 frames x 0.525 GPU-s x 0.1 JPY | 113.4 JPY = $0.72 |
| KIE Mini 480p | N x 30 billed s x 2.4 credits x $0.005 | 432 credits = $2.16 |
| ElevenLabs | narration characters x $0.0002 | ~1,200 chars = $0.24 |
| **Total** | | **~$3.12 per episode** |

Per-output-second cost is constant (~$0.034/s); a shorter video is cheaper only because it is
shorter. At the EUR 50/month frame, N = 6 yields roughly 15 episodes/month.

## Input contract

Same `series.json` schema as `PLAN-8MIN.md`, with 1-32 `segments`. `segment_seconds` must stay
15. `voice.voice_id` must not be `REPLACE_ME` for a real run.

## Architecture

- `long_pipeline.py` keeps the shared implementation: validation, ledger, provider adapters,
  stages, assembly, checks. Segment count is read from the series; module constants remain the
  32-shot defaults for compatibility.
- `short_pipeline.py` is a thin CLI (plan/render/resume/check) that calls the same functions
  with a 1-32 segment range. No duplicated stage logic.
- Approval records `PLAN-SHORT.md`'s hash when N != 32, so a short run is bound to this plan.

## Failure, idempotency, and resume

Identical to `PLAN-8MIN.md`: intent before every paid call, one retry per operation, unknown
outcome stops the run, expired KIE uploads refresh under a new generation, snapshots are
hash-checked on resume, and a partial video is never assembled or published.

## Verification

```powershell
cd pipelines/blender_kie
python -m unittest discover -s tests -v
python short_pipeline.py plan --series series/business-collapse-short-001/series.json `
  --out runs/business-collapse-short-001/2026-12-06-a --dry-run
python long_pipeline.py plan --series series/business-collapse-001/series.json --dry-run `
  --out runs/business-collapse-001/2026-11-28-a   # must stay byte-identical
```

Expected: 94+ tests pass; the short dry run prints 6 jobs/tasks/requests, 2,256 frames, 94.0 s,
and the dry-run cost; the 8-minute plan hash is unchanged from `.baseline_8min_plan.json`
during the change window.

## Non-goals

- No sub-15 s KIE tasks, no 30 s Seedance tasks, no 1080p, no MAGI.
- No automatic publishing or thumbnail generation.
- No script generation inside the pipeline; scripts stay reviewed files.
- No change to the 8-minute CLI's accepted input.
