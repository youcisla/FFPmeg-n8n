# Independent QA report — workstream Q (2026-12-17)

Reviewer: fresh-context independent QA workstream Q, read-only on runtime/compiler/assets/episode/scripts.
Scope: current tracked benchmark run `kodak-short-001 / 2026-12-15-cinematic`.
Method: full ffmpeg decode of all three renders; ffprobe metadata; full-resolution frames extracted
with ffmpeg to an external temp directory; benchmark compare sheets and motion strips inspected;
round-1/round-2 reviews and measurements read as secondary evidence only.

## Verdict: REVISE (benchmark not accepted)

- **k01 (`renders/k01.mp4`, 206 f, 1080x1920, 24 fps): REVISE.** Blocking/major defects remain:
  overcoat still reads as a rigid chest barrel/plate with hard horizontal clavicle edge and wide
  slab shoulders (f40, f100, f170, f200); hair still shows a two-tone cap/patch seam (f40, f100,
  f170); raised gesture hand at f125 is still a fused/fist-like malformed hand. Title
  "1975 · LAB RECONSTRUCTION" is fully inside frame from f40 through f200 (prior title clipping
  appears resolved). Suit poke-through/buttons not seen in sampled frames.
- **k03 (`renders/k03.mp4`, 159 f, 1080x1920, 24 fps): PASS (minor only).** Brick wall continuous,
  title legible, workers separated, walker crosses cleanly; minor crane hook crosses the title
  band (f55, f78, f90) and foreground walker occludes/overlaps cart near f90.
- **k08 (`renders/k08.mp4`, 162 f, 1080x1920, 24 fps): REVISE.** Major defects remain: investigator
  overcoat is the same rigid barrel/plate with hard clavicle edge and slab shoulders (f0, f10,
  f110, f145, f155, f161); hair still shows a two-tone cap seam (f0, f110, f145, f155). Title
  "CHAPTER 11 · BOARDROOM RECONSTRUCTION" is fully inside frame at f0 (prior clipping fixed);
  analyst is visible left (f0-f60); laptop "2011 LOSS / $998M" legible from f82 to end; executive
  single-hand gesture f145/f155 is less splayed but still stiff; clipboard sits left of laptop
  beside the investigator's hand, not near the executive (minor, unresolved from round 2).

## Commands and observed results

- `ffprobe` on each render: k01 h264 yuv420p 1080x1920 24/1 206 frames 8.583333 s; k03 159 frames
  6.625 s; k08 162 frames 6.75 s.
- `ffmpeg -v error -i renders/kXX.mp4 -map 0:v:0 -f null -`: exit 0, no error output for all three.
- `ffmpeg ... -f framemd5 -`: decoded frame counts 206 / 159 / 162, matching nb_frames.
- Frame extraction (`select=eq(n,...)`) to external temp dir; full-res inspection of k01
  f40/f125/f170, k03 f55/f78/f90, k08 f0/f10/f145/f155/f161 plus benchmark sheets/strips.
- Compare clips: compare_k01 206 f 1080x960 24fps; compare_k03 159 f; compare_k08 162 f.
- `narration.wav`: pcm_s16le 24000 Hz mono 61.081333 s; `narration_norm.wav`: pcm_s16le 48000 Hz
  mono 61.081333 s. `timing.json`: 24 fps, 1466 frames, beats b01-b10 contiguous to 59.331 s
  (shot starts in `episode.json` align with rounded beat starts; trailing silence to 61.081 s).
- Render logs: no runtime errors; each logs one non-fatal HyperFrames lint warning (0 errors).
- Fixture test: `cd pipelines/blender_kie && python -I -B -m unittest discover -s tests -p "test_independent_qa_fixtures.py" -v`
  -> Ran 4 tests, OK (0.079 s). Covers synthetic caption gap/silence math at 24 and 23.976 fps,
  half-up ms rounding, 1 s cue floor, and deterministic frame-index seek model plus runtime source
  contract (asset_runtime.js is a browser IIFE, so seek math is checked synthetically).

## Defects with frame references

| Shot | Severity | Frame refs | Defect |
|---|---|---|---|
| k01 | major | f40, f100, f170, f200 | Overcoat reads as rigid chest plate/barrel; hard clavicle edge, slab shoulders |
| k01 | major | f40, f100, f170 | Two-tone cap/patch seam in hair persists |
| k01 | major | f125 | Raised-gesture hand malformed/fused |
| k08 | major | f0, f10, f110, f145, f155, f161 | Overcoat rigid barrel/plate, hard clavicle edge, slab shoulders |
| k08 | major | f0, f110, f145, f155 | Two-tone cap/patch seam in hair persists |
| k08 | minor | f0, f145, f155 | Clipboard left of laptop near investigator, not near executive |
| k08 | minor | f145, f155 | Executive one-hand gesture still stiff/mannequin-like |
| k03 | minor | f55, f78, f90 | Crane hook crosses title band |
| k03 | minor | f90 | Foreground walker overlaps/occludes cart |

## Unverified items

- Continuous real-time playback, motion smoothness, and temporal pop/flicker between extracted
  frames were not watched (still frames only).
- Audio/voice quality, narration-to-action sync, caption timing/rendering in a final assembled
  video, and media gate report were not verified; no full assembly/final renders exist in this
  allowlisted benchmark run.
- Only the 3 benchmark shots k01/k03/k08 were rendered/inspected; other 7 episode shots were not
  rendered in this run.
- FFmpeg encoder version provenance for the masters is not provable from files (decodes cleanly
  with ffmpeg 9.1).

## Artifact SHA-256 (repo-relative paths)

| Path | SHA-256 |
|---|---|
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/CINEMATOGRAPHY-NOTES.md` | `7bebe57f37bd4bbde909bb8064b4ed09adfd1ab42ef3c9ec622e79688a1c2314` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/approved_script.md` | `37721c4238e9ac4eaa9e9b26e75cd43bd77c93721efbe3bdb8f6381a6f2b9a13` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/asr_words.json` | `35de08a3d7c1ab51be0e8316b3b49ce802ca1c543dab7f14f5d334a9a0901510` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/asset_render_state.json` | `7d3c4a6e550d24ddb05e82dd135b65d32a29c5699f72f90d9c1d8e25cd61d04b` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/benchmark/compare_k01.mp4` | `e779a73716eab79503498c6013ef70d317934303c0b07908d08c525a79e6bf6e` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/benchmark/compare_k01_sheet.png` | `04be1f9092a5dca350471cbdce05644fdeab743d108f472b32319c4e53f9f90f` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/benchmark/compare_k03.mp4` | `3888036bbc542d149686b124b1fe4f195c419de775a98ae4a34c30b097495d2c` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/benchmark/compare_k03_sheet.png` | `3e04fd98e2ab9fa713f86aea451588f814cc0f299d78df285d2dbb63a7ff783c` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/benchmark/compare_k08.mp4` | `c456ee0727cde3a85018364b17134377b1494d186bae66a3c849406d9c2569d4` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/benchmark/compare_k08_sheet.png` | `ede73bfb65630353359aa72fcfab6cdcd62aaeafd1722f95ac25282c7879e593` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/benchmark/independent_review_round1.md` | `8bce937605567a3cb8e2973da09aca4b73cb26ec246bf6f52f02abefc83095e5` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/benchmark/independent_review_round2.md` | `25e0dfc391f6c36c12dddf7242db8aa26f099af19bdaee7b17ccf497122db459` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/benchmark/measurements.json` | `7bae8bbfc3e6b2462fb9479efa9b2f72632e3cc5ca37504e9d32377eca058387` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/benchmark/motion_k01.png` | `62ee5ff66ff4d471346597f32092873688d7b05a0420c8703566fb1a48c50ab5` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/benchmark/motion_k03.png` | `7960ab750f7208429b6216850340dbf88d3116e1f9111c232999f208e56839c7` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/benchmark/motion_k08.png` | `f9d4850e51a1078d14396deddbfc1ac5861fb11351ae34b82ae9b867e29c960a` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/episode.json` | `90f66a02d998864a48ba3493f2565d0fb3b8d73963e2427d93ed2b26950beac0` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/memory_profile.json` | `525278f0ed63a5b895904abfd2e70442e51c5713b0e335ad3e82112f34be9586` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/narration.wav` | `576f76be5194bde1ef791c4338dac091677edafa8946b68c872f36703c3c916d` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/narration_norm.wav` | `e5b0e2ee57e4434d3e129d8d8677ec9c7d99b72dcdb83eeee015d5dc7a3b7b56` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/render_logs/k01.log` | `f3855a4b768abedf944321e3ce13e3f8cbeede9a40ef2ce48e5a9de0bea0d0bc` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/render_logs/k03.log` | `d0b4e31e054e7e7e147437b183358925ce6f79a394be66aefc1803e73bb46acb` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/render_logs/k08.log` | `dda8a5a4e58aedf492154f2394cd8461386365482c87b3b0e44ca240406db8ca` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/renders/k01.mp4` | `f54b8c9a85d2accfa10ee9b0e167612516ee07f68b8ab54109a6a35be5eb297b` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/renders/k03.mp4` | `2011a928e58d109b0b8044c4bd905a15a3b945a2aacc8906807397667a5a9fbc` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/renders/k08.mp4` | `b7f5e2229f800d7f5fcb7e12fd736585e97955bec8cc03b7479ae86be68b3b42` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/timing.json` | `9adfd4ee47403dc49b94160bd5eac58f710d89e8f19f8844878bf0c6aaacfdf8` |
| `pipelines/blender_kie/runs/kodak-short-001/2026-12-15-cinematic/word_timestamps.json` | `6b540684c283683f254fe313f47bfd2fa72627d5be8b824549352335e891098d` |
