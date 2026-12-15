# Capital Unmade realistic asset pipeline — delivery record (2026-12-15)

Local, $0 media-generation upgrade of the existing Three.js + HyperFrames
production engine. Existing primitive pipeline, accepted Blockbuster master and
accepted 2026-12-14 Kodak master are untouched. No paid media APIs, cloud
rendering, publishing, deployment or credential changes were used.

## Deliverables

| Deliverable | Path |
|---|---|
| Reusable asset library (54 models, 3 HDRIs) | `pipelines/blender_kie/assets/` |
| Original investigator + 3 supporting characters | `assets/characters/{investigator,executive,analyst,worker}/` |
| Skeletal rig + 38-clip animation library | `assets/characters/animations/*.glb`, `animation_library.json` |
| Provenance / licensing manifest | `assets/PROVENANCE.md`, `assets/library.json`, `assets/source_manifest.json`, `assets/Rocketbox-LICENSE.txt` |
| Data-only scene/lighting/material prefabs | `pipelines/blender_kie/asset_prefabs.json` |
| Validated cinematic scene specs | `runs/kodak-short-001/2026-12-15-assets/episode.json` (`asset_scene` blocks; validated by `cinematic_ir.validate_asset_scene`) |
| Scene compiler + Three.js asset runtime | `asset_compiler.py`, `asset_runtime.js`, integrated in `film_builder.py` |
| Library build/fetch toolkit | `asset_toolkit/{fetch_polyhaven.py,build_characters.py,build_library.py}` |
| Three before/after clips + sheets | `runs/kodak-short-001/2026-12-15-assets/benchmark/compare_k0{1,3,8}.mp4` + `compare_k0{1,3,8}_sheet.png` |
| Improved full documentary | `runs/kodak-short-001/2026-12-15-assets/final.mp4`, `final_captioned.mp4` |
| Performance measurements | `benchmark/benchmark_report.md`, `.json`, `benchmark/asset_render_timings.json`, `benchmark/baseline_timings.json` |
| Contact sheets | `runs/kodak-short-001/2026-12-15-assets/frame_contact_sheets/` (film grid + 10 per-shot strips) |
| Production instructions | `pipelines/blender_kie/assets/README.md` |
| Regression tests | `pipelines/blender_kie/tests/test_asset_compiler.py` |
| Independent review | `runs/kodak-short-001/2026-12-15-assets/editorial_review.md` (visual audit section) |

## Assets, provenance and licensing

- **Poly Haven** — 53 CC0-1.0 models (glTF 1k) and **Khronos glTF-Sample-Assets** — 1 CC0 `AntiqueCamera` (UX3D, period bellows camera for k02); plus 3 Poly Haven HDRIs (`brown_photostudio_02`,
  `empty_workshop`, `machine_shop_01`). Every file's author, source URL, licence,
  byte size and SHA-256 is recorded in `assets/library.json`; provenance table in
  `assets/PROVENANCE.md`. Assets include `vintage_video_camera`,
  `filmstrip_projector_8mm`, `Camera_01`, `classic_laptop`, `CashRegister_01`,
  `industrial_microscope`, `overhead_crane`, `old_drill_press`,
  `modular_factory_facade`, shelving, desks, chairs, cabinets, barrels, crates,
  suitcases, spectacles and street facades.
- **Microsoft Rocketbox (MIT)** — realistic rigged avatars + compatible animation
  takes, converted with portable Blender 4.5.9 LTS. Four characters built as GLB
  with 1024 px JPEG/PNG textures: `investigator` (Business_Male_01 + thin black
  wire-frame glasses skinned to `Bip01 Head`), `executive`, `analyst`, `worker` (Construction_Male_02, visible face + white hard hat).
  Licence notice: `assets/Rocketbox-LICENSE.txt`.
- **Mixamo** evaluated and not used: downloads require an Adobe account login,
  which the local/no-credential constraint excludes.
- **MakeHuman / MPFB2** evaluated; Rocketbox was chosen because it provides MIT
  realistic rigged avatars that already share a skeleton with 326 static + 71 XY +
  74 XYZ animation takes, avoiding a heavy MakeHuman asset-pack dependency.
- **Known gap**: no accessible CC0 smartphone GLB was found (Poly Haven and Khronos
  glTF samples have none; Sketchfab needs login). The pocket-camera scene therefore
  uses compact `Camera_01` props + laptop and is labelled as a reconstruction.

## Character rig and animation library

- Shared `Bip01` skeleton (80 joints on avatars) exported per character GLB; the
  investigator carries the glasses mesh (4 materials total, 7 embedded textures).
- 38 clips exported one GLB per clip (~20 MB total; 242 channels each, 30 fps):
  `idle_breathe`, `idle_neutral`, `idle_look_around`, `idle_look_around_2`,
  `idle_roll_head`, `talk_neutral`, `talk_neutral_2`, `talk_relaxed`, `think`,
  `present_left`, `present_right`, `shrug`, `sit_idle`, `sit_look_around`,
  `sit_think`, `read_documents`, `check_documents`, `pick_up`, `hand_in`,
  `hand_out`, `note_documents`, `read_file`, `read_newspaper`, `work_table`,
  `work_mid`, `phone_talk`, `phone_listen`, `sit_down`, `stand_up`, `turn_left`,
  `turn_right`, `present_left_2`, `talk_assured`, `walk`, `walk_slow`,
  `walk_stroll`, `walk_start`, `walk_stop`.
- **Retargeting fix**: Rocketbox animation armatures use a different rest pose from
  the A-pose avatar skeletons; copying local deltas froze characters in A-pose.
  `retarget_action()` in `asset_toolkit/build_characters.py` solves each source
  bone's absolute armature-space orientation into the avatar's local rest frames;
  root motion is kept from the pelvis and walk clips are flattened to in-place at
  runtime (`in_place`).
- Runtime supports per-character clip scheduling (start/loop/speed), scripted
  movement paths, and head/neck look-at toward named props/characters computed in
  world space (validated visually: investigator looks at the camera prop in k01,
  laptop in k08, projector in k10).

## Three.js runtime and compiler

- Vendored Three.js r187 addons: `GLTFLoader`, `HDRLoader`, `BufferGeometryUtils`,
  `SkeletonUtils` (import map `three/addons/`).
- `asset_runtime.js` preloads all referenced GLBs/HDRs before registering
  `window.__timelines["main"]`; uses `PMREMGenerator` for HDRI environment light,
  `MeshStandardMaterial` PBR scenes, shadow-casting key lights, `SkeletonUtils.clone`
  for independent skinned instances, per-clip `AnimationMixer` evaluation as a pure
  function of frame index, deterministic prop motions (`spin`, `slide`, `bob`,
  `scale_in`), canvas labels, and explicit error surfacing via `window.__hfStartupError`.
- `asset_compiler.py` resolves `asset_scene` JSON against `assets/library.json` +
  `asset_prefabs.json`, validates via the extended `cinematic_ir.validate_asset_scene`
  (additive optional `asset_scene` shot field; schema v2 unchanged otherwise),
  hardlinks only the needed asset/vendor files into each scene project, hashes the
  resolved scene + asset checksums + runtime + template for content-addressed
  `.shot_cache/` rendering, passes `--browser-gpu` to HyperFrames, and records
  timings + sampled process-tree peak RSS in `asset_render_state.json`.
- Shots without `asset_scene` remain on the original primitive `film_builder.py`
  path (tested).
- New JSON-only scene proof: a remixed `chapter_11` scene (extra prop, different
  character/clip) resolved and built 55 asset files in **0.31 s** with the runtime
  JS hash unchanged (`benchmark/json_only_scene_probe.json`).

## Controlled benchmark (k01 lab, k03 factory, k08 boardroom)

Same HyperFrames 0.10.36, 24 fps, 1080x1920, delivery quality, `--browser-gpu`,
auto workers (6 Chrome workers on this 14-core host). Baseline = accepted primitive
scenes from `2026-12-14-local/scenes`.

| shot | frames | baseline rendered | asset rendered | overhead | baseline capture | asset capture | baseline peak RSS* | asset peak RSS* |
|---|---|---|---|---|---|---|---|---|
| k01 | 206 | 31.2 s | 74.3 s | 2.38x | 23.3 s | 54.6 s | 5566 MB | 8802 MB |
| k03 | 159 | 41.3 s | 119.6 s | 2.90x | 26.3 s | 67.1 s | n/a | 9513 MB |
| k08 | 162 | 47.6 s | 52.2 s | 1.10x | 22.4 s | 37.1 s | n/a | 7602 MB |

\* Sum of working sets across the renderer process tree (node + Chrome workers),
sampled at 1 s via psutil; overcounts shared pages. Baseline k03/k08 memory was
not sampled.

- All ten asset shots: 1466 frames in 48-133 s wall per shot (project build + render),
  3-6 auto workers; full table in `benchmark/benchmark_report.md`. Timings above are from the final repaired renders.
- Asset preload + first frame in headless Chrome probes: 1.6-3.8 s per scene.
- Cached selective rerender: `only=k01,k02,k03,k08` relinked from `.shot_cache/`
  in 0.0-1.0 ms each.
- glTF-Transform evaluation: `@gltf-transform/cli optimize --texture-compress false`
  ran (`dedup`/`prune`/`resample`), saving only 0.9% on `vintage_video_camera`
  (2,710,066 -> 2,684,496 bytes); default WebP texture compression failed on this
  host (`sharp`/libvips `colourspace: parameter space not set`). Library kept at
  original 1k glTF textures; no lossy recompression applied.

**Not measured / not claimed**: AI code-generation time, scene-preparation time,
debugging time, narration/alignment time and revision time from earlier sessions
were never instrumented, so no historical timing numbers are reported or estimated.

## Improved complete documentary

`runs/kodak-short-001/2026-12-15-assets/` reuses the accepted narration
(`narration.wav` SHA-256 identical to `2026-12-14-local`), timing, alignment,
captions and editorial script; all 10 shots were rendered through the asset
compiler at 1080x1920 / 24 fps, delivery quality (`renders/k01..k10.mp4`, exact
frame counts 206+117+159+117+149+107+140+162+143+166 = 1466).

- `final.mp4` SHA-256 `ffa340182e51a407...` (43,394,436 bytes)
- `final_captioned.mp4` SHA-256 `73da6a0a584f350d...` (32,773,326 bytes)
- Gate report (`media_quality_report.json`): 1080x1920 h264 yuv420p, 1466 frames,
  61.083 s, integrated loudness -15.29 LUFS, LRA 2.2, true peak -1.44 dBTP,
  0 decode errors, 0 black frames, 0 freeze holds, 12 silence gaps (warnings),
  15 SRT / 18 burned caption cues (same caption pipeline as accepted master).
- `shortfilm_post.py gate` needed a one-line empty-list guard in `holds_note`
  (the asset master has no sub-threshold static holds; previously raised min() on
  empty list).

## Tests

- `tests/test_asset_compiler.py`: 9 tests (library provenance/checksums, rigged GLB
  + 38 clips, prefab resolution, Kodak scene validation determinism, schema
  rejection, HTML compile, JSON-only new scene, cache-hit path).
- Full pipeline suite: 457 tests OK (skipped=1) after fixing one new-test expectation
  (an asset-path shot correctly delegates to the asset compiler rather than the
  primitive HTML path).
- Tooling suite: 93 tests OK (skipped=1).

## Independent review

Full record: `runs/kodak-short-001/2026-12-15-assets/editorial_review.md`.

- **Visual review (fresh-context reviewer, read-only)**: round 1 REVISE on three
  major defects (k09 stiff bending hand pose, k07 missing RECONSTRUCTION label,
  k02 anachronistic cameras + clipped label) and five minor ones (k07 occluded
  posters, k03/k04 worker faces, k05 sub-label, k08 gesture/framing, k09 board
  crop). Repairs: upright negotiation gestures and resized boards (k09), added
  qualifier and unoccluded poster grid (k07), CC0 Khronos AntiqueCamera and
  pan-safe 3-line label (k02), rebuilt worker from Construction_Male_02 with
  visible face (k03/k04), shifted labels (k05), talk gesture at frame 62 (k08);
  k02/k03/k04/k05/k07/k08/k09 re-rendered, master reassembled, all comparison
  media regenerated. Round 2: **PASS**, remaining minor notes only (k05 shelf
  partly covers sub-label, k07 pan clips right posters, k02 label box touches
  left edge at ~0.5 s). Motion playback and foot contact were not reviewed live.
- **Technical audit (fresh-context release-reviewer, read-only)**: round 1 REVISE
  for two data artifacts (minute-prefixed timing not parsed into
  asset_render_timings.json; episode run_id stale); both fixed (minute-aware
  parser, backfilled timings/report, run_id `2026-12-15-assets`). Round 2:
  **PASS** — masters, hashes, library provenance (99 assets), benchmark ratios
  and targeted tests re-verified. Auditor did not re-run loudness, per-shot
  frame re-probe of re-rendered shots, or prefab resolve rerun.
- **Final media gate**: 1080x1920, 24 fps, 1466 frames, 61.083 s, -15.29 LUFS,
  LRA 2.2, TP -1.44 dBTP, 0 decode errors, 0 black, 0 freeze, 12 silence
  warnings, 15 SRT / 18 burned cues.
- **Tests**: 457 pipeline tests OK (skipped=1; 9 new asset tests included),
  93 tooling tests OK (skipped=1).
