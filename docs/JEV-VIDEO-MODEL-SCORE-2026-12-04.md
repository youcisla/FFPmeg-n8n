# Jev video-model cost comparison (2026-12-04)

## Question

Which video-generation model is cheapest while still fitting this pipeline,
where a 15 s bpy blockout MP4 is sent as the reference video and a final clip
comes back at 480x854?

## Method

- `claude-x-jev` `score` + `noul` preset, model `typesafe/jev-1.13`.
- 14 models described from reported Oct-Dec 2026 prices (KIE price card, fal,
  vendor pages). Each item carried modes, per-second price, billing rule,
  estimated 15 s clip cost, audio support, notes.
- Two questions per item:
  - `ref_video` (noul): does the model accept an uploaded video as a reference
    or motion input?
  - `cost_level` (score, 5 bands): 0 = over $3.00 per 15 s clip, 1 = $1.50 to
    $3.00, 2 = $0.75 to $1.50, 3 = $0.30 to $0.75, 4 = under $0.30.
- Ranking rule: keep `ref_video >= 0.8`, sort by `cost_level` descending, then
  by clip cost ascending.
- Lint clean. Dry-run 1 item, five-item eyeball matched the facts, then full run.
- Cost: two full runs, $0.0003 each, about 1 s wall, 14/14 sure, 0 errors.

## Results

| Gate | Cost level | $/15 s | Ref p | Model |
|---|---|---|---|---|
| PASS | 3.00 | 0.36 | 0.93 | Seedance 2 Mini (KIE, current) |
| PASS | 3.00 | 0.45 | 0.96 | Wan 2.2 Animate |
| PASS | 3.00 | 0.57 | 0.88 | Seedance 2.0 Mini (KIE) |
| PASS | 2.01 | 1.20 | 0.94 | MAGI-2 hosted API |
| PASS | 1.73 | 1.50 | 0.95 | Hailuo H3 reference-to-video |
| PASS | 1.02 | 2.55 | 0.96 | Seedance 2.5 with video input |
| PASS | 1.01 | 1.77 | 0.91 | Seedance 2.0 Fast |
| PASS | 1.01 | 2.14 | 0.96 | Kling 4 reference-to-video |
| FAIL | 4.00 | 0.15 | 0.04 | Hailuo 02 Standard |
| FAIL | 4.00 | 0.15 | 0.06 | Seedance v1 Lite |
| FAIL | 3.00 | 0.45 | 0.08 | Veo 3.1 Lite |
| FAIL | 3.00 | 0.60 | 0.19 | Wan 3.0 480p |
| FAIL | 2.00 | 1.05 | 0.19 | Kling 3.0 Standard |
| FAIL | 2.00 | 1.35 | 0.07 | LTX-2.5 |

Gate-fail models are cheap but text/image-only on current evidence, so they
cannot consume the blockout reference video without redesigning previz.

## Verdict

Keep `bytedance/seedance-2-mini` 480p at $0.36 per 15 s clip. It is the cheapest
model that accepts a video reference.

- Wan 2.2 Animate is +$0.09 per clip (+25%). Character motion transfer, no
  audio, different visual mode; not worth re-integration.
- Seedance 2.0 Mini is +$0.21 per clip. Same KIE provider; cheapest real quality
  upgrade path if Seedance 2 Mini output degrades.
- Seedance 2.5 video input is 7x current cost. Only for a final-quality jump.

## Caveats

- Prices are reported Oct-Dec 2026 and KIE reprices often. Re-verify on
  kie.ai/pricing before locking a budget.
- Gate probabilities are low by design for models whose sources did not state
  video-reference support; "not stated" is treated as not supported.
- Jev scores cost only. Visual quality and provider reliability were judged by
  Claude from the model descriptions, not measured.
- Billing nuance: KIE bills reference input plus output seconds, so Seedance 2
  Mini's 15 s clip bills as 30 s (72 credits, $0.36).

## Files

- CSV: [jev-video-models-2026-12-04.csv](jev-video-models-2026-12-04.csv)
- Preset: `~/.claude/jev-presets/cheapest-video-model.json`
- Items: `~/jev-video-items.json`
- Raw JSONL: `~/AppData/Local/Temp/jev-models.jsonl`

## Sources

- KIE pricing: https://kie.ai/pricing,
  https://kie.ai/blog/seedance-2-5-pricing
- Model price survey: https://wavespeed.ai/blog/posts/ai-video-generation-models-2026/,
  https://genativity.com/radar/platform/kie-ai,
  https://www.revid.ai/ai-video-models
- Hailuo H3 reference-to-video: https://github.com/MiniMax-AI/MiniMax-H3
- MAGI-2 pricing: https://wavespeed.ai/magi-2-api
