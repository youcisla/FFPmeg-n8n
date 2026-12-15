# Controlled visual benchmark — primitive baseline vs asset-driven scenes

Three representative Kodak shots re-rendered with the same HyperFrames 0.10.36 settings (24 fps, 1080x1920, delivery quality, `--browser-gpu`, auto workers). Baseline = accepted primitive scenes; asset = `asset_compiler.py` + `assets/` + `asset_prefabs.json` (final repaired renders).

| shot | frames | baseline rendered s | asset rendered s | overhead | baseline capture s | asset capture s | baseline peak RSS MB* | asset peak RSS MB* |
|---|---|---|---|---|---|---|---|---|
| k01 | 206 | 31.2 | 74.3 | 2.38x | 23.3 | 54.6 | 5566.1 | 8801.6 |
| k03 | 159 | 41.3 | 119.6 | 2.9x | 26.3 | 67.1 | n/a | 9513.0 |
| k08 | 162 | 47.6 | 52.2 | 1.1x | 22.4 | 37.1 | n/a | 7602.1 |

\* Peak RSS is the sum of working sets across the renderer process tree (node + Chrome workers), sampled at 1 s intervals with psutil; overcounts shared pages. Baseline k01 memory sampled in a separate run; baseline k03/k08 memory not sampled.

Comparison clips: `compare_k01.mp4`, `compare_k03.mp4`, `compare_k08.mp4` (left = baseline, right = asset, 1080x960). Contact sheets: `compare_k01_sheet.png`, `compare_k03_sheet.png`, `compare_k08_sheet.png` (top row baseline, bottom row asset, 4 timestamps per shot).

## All ten asset shots

| shot | frames | wall s (project build + render) | HyperFrames rendered s | setup s | capture s | workers | peak RSS MB* |
|---|---|---|---|---|---|---|---|
| k01 | 206 | 103.44 | 74.3 | 12.3 | 54.6 | 6 | 8801.6 |
| k02 | 117 | 123.114 | 50.1 | 16.4 | 31.5 | 3 | 5951.0 |
| k03 | 159 | 132.444 | 119.6 | 23.8 | 67.1 | 5 | 9513.0 |
| k04 | 117 | 48.534 | 33.9 | 8.3 | 23.5 | 3 | 4487.0 |
| k05 | 149 | 56.943 | 42.8 | 10.3 | 31.0 | 4 | 6034.0 |
| k06 | 107 | 55.465 | 41.1 | 10.6 | 28.7 | 3 | 4890.6 |
| k07 | 140 | 89.712 | 74.0 | 17.4 | 34.7 | 4 | 5786.8 |
| k08 | 162 | 77.001 | 52.2 | 12.3 | 37.1 | 5 | 7602.1 |
| k09 | 143 | 56.089 | 41.4 | 8.8 | 30.2 | 4 | 5875.3 |
| k10 | 166 | 96.545 | 79.9 | 17.2 | 43.2 | 5 | 7239.6 |

## Asset loading and caching

- Cold page asset preload + first frame (headless Chrome probe, local HTTP, GPU): 1.6-3.8 s per scene.
- Cached selective rerender: `asset_compiler.py render only=k01,k02,k03,k08` relinked all four shots from the content-addressed `.shot_cache/` in 0-1 ms each.
- New scene from JSON only: a remixed chapter_11 scene compiled and built 55 asset files in 0.31 s with the runtime JS hash unchanged.

## What was not measured

- Historical AI code-writing time, scene-preparation time, debugging time, narration/alignment time and revision time from earlier sessions were never instrumented, so no numbers are claimed or estimated for them.
- Rendering, peak memory, asset preload and cached relink times were measured fresh on this machine on 2026-12-15.
