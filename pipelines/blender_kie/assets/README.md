# Capital Unmade realistic asset library and production instructions

Local, $0 media-generation asset library for the Three.js + HyperFrames pipeline.
Everything here is either CC0-1.0 (Poly Haven models/HDRIs) or MIT (Microsoft
Rocketbox avatars/animations, processed into GLB). See `PROVENANCE.md` and
`library.json` for per-file provenance, authors, licences and SHA-256 checksums.

## Layout

- `models/<polyhaven-id>/` — 1k glTF props (film, lab, office, factory, retail, street).
- `textures/<polyhaven-id>/` — 1k PBR texture sets (`*_diff`, `*_nor_gl`, `*_arm` JPGs)
  for shell/material surfaces: herringbone parquet, painted plaster, dark paneled
  wood, worn concrete, damaged plaster, brick, dirty carpet, wooden panels.
- `hdri/*.hdr` — 1k HDRIs used for image-based lighting (`brown_photostudio_02`,
  `empty_workshop`, `machine_shop_01`).
- `characters/investigator/investigator.glb` — Capital Unmade recurring investigator:
  dark hair, red tie, thin wire-frame glasses skinned to the head bone, and a closed
  dark double-breasted overcoat shell skinned to the torso bones (encloses the base
  suit mesh; buttons placed on the coat surface).
- `characters/{executive,analyst,worker}/*.glb` — reusable supporting characters.
- `characters/animations/<clip>.glb` — 38 skeletal clips exported one file per clip
  (`idle_breathe`, `walk`, `sit_idle`, `read_documents`, `present_right`, `hand_out`,
  `talk_neutral`, ...). Each clip targets the shared `Bip01` skeleton by bone name so
  any character can play it; `character.animations` in `library.json` lists valid clips.
- `library.json` — catalogue consumed by `asset_compiler.py` (kind, file, bounds, files).
- `source_manifest.json` — raw Poly Haven download manifest.
- `asset_toolkit/` (one level up) — reproducible fetch/build scripts:
  `fetch_polyhaven.py`, `build_characters.py` (Blender), `build_library.py`.

## Rebuild the library

```powershell
cd pipelines\blender_kie
python -I -B asset_toolkit\fetch_polyhaven.py
python -I -B asset_toolkit\build_library.py
```

Character rebuild needs the Rocketbox FBX sources (`rb_src`) and portable Blender:

```powershell
& 'C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\_tools\blender\blender.exe' -b `
  --python asset_toolkit\build_characters.py -- `
  src=C:/Users/Y.CHEHBOUB/AppData/Local/Temp/rb_src out=<abs path to assets> `
  chars=investigator,executive,analyst,worker anim_lib=1
```

`build_characters.py` retargets Rocketbox FK clips to the avatars' A-pose rest
skeleton by solving absolute armature-space bone orientations into each avatar's
local rest frames (Rocketbox animation armatures use a different rest pose).
Walk clips are flattened to in-place cycles at runtime (`in_place: true`).

## Authoring a shot with zero new rendering code

Shots without `asset_scene` keep the original primitive `film_builder.py` path.
To use realistic assets, add an `asset_scene` block to a shot in `episode.json`:

```json
"asset_scene": {
  "environment": "cam_lab_1975",
  "lighting": "lab_warm",
  "characters": [
    {"id": "investigator", "asset": "investigator", "pos": [0.95, 0, 0], "rot": [0, 18, 0],
     "clips": [{"clip": "idle_breathe", "start": 0, "loop": true}],
     "look_at": {"target": "camera_prop", "weight": 0.45}}
  ],
  "props": [
    {"id": "extra", "asset": "clipboard", "pos": [0.4, 0.79, -0.4], "fit_width": 0.24}
  ]
}
```

Reference units/ids:
- `environment` / `lighting` — ids in `asset_prefabs.json`.
- `asset` — ids in `assets/library.json` (models, `investigator`, `executive`,
  `analyst`, `worker`).
- `clips[].clip` — clip ids in `library.json` (`anim_<clip>` entries).
- Positions are metres; rotations are degrees `[rx, ry, rz]`; `fit_height` /
  `fit_width` / `fit_depth` normalise a model's bounding box; `anchor` is `bottom`
  (default) or `center`.
- Per-character motion: `clips` (start frame, loop, speed, `in_place`), `move`
  (`from`, `to`, `start`, `end`, `ease`, `face_move`), `look_at` (target id or
  `[x,y,z]`, `weight`).
- Per-prop motion: `motion` type `spin`, `slide`, `bob`, `scale_in`.
- Labels (`labels` in prefabs) render adjustable wall signage/reconstruction
  disclaimers via canvas textures; shell entries are boxes with named materials.
- Shell materials in `asset_prefabs.json` (`materials`) accept an optional
  `textures` object (`map`, `normal_map`, `roughness_map`, `metalness_map`) with
  `assets/`-relative paths, plus `repeat: [u, v]` and `normal_scale`. The compiler
  validates every texture path and includes its SHA-256 in the shot cache key.

Validate, build and render:

```powershell
python -I -B asset_compiler.py validate run=runs/<series>/<run>
python -I -B asset_compiler.py build    run=runs/<series>/<run>
python -I -B asset_compiler.py render   run=runs/<series>/<run> only=k01 quality=delivery
```

`render` passes `--browser-gpu` to HyperFrames, preloads every GLB/HDR/texture
before timeline registration, caches shots by content hash in
`<run>/.shot_cache/`, and records timings, peak process-tree RSS/private commit
and per-role memory (`memory_profile.json`, `memory_roles` in
`asset_render_state.json`) in `<run>/asset_render_state.json`. Unchanged shots
are relinked from cache in milliseconds; changing the JSON changes only the
affected shot hash. Render logs are written to `<run>/render_logs/`.

Workers default to `--workers 3` (override with `workers=N`). Measured on the
three enriched 1080x1920 benchmark scenes, 3 workers beat HyperFrames' auto
5-6 workers on wall time and cut peak RSS by ~23-36% versus the earlier asset
baseline (see `runs/kodak-short-001/2026-12-15-cinematic/benchmark/measurements.json`).
Optional draft preview: `width=540 height=960 quality=draft subdir=renders_draft`.
Standalone profiler: `python -I -B asset_toolkit/profile_render.py episode=runs/<series>/<run>/episode.json shot=k03 workers=3,6`.

## Latest-only Git deliverables

Generated `runs/` stay ignored. Only the latest accepted run per series is tracked in HEAD;
promote allowlisted artifacts only through the publisher after an independent review receipt
exists at `benchmark/review_receipt.json` (`ffpmeg.review-receipt/v1`, scope `benchmark` or
`full_master`):

```powershell
python -I -B scripts/publish_run.py publish --series kodak-short-001 `
  --run pipelines/blender_kie/runs/kodak-short-001/<run> --status accepted `
  --reviewed-by <reviewer> [--commit] [--push]
python -I -B scripts/publish_run.py check
python -I -B scripts/publish_run.py show --series kodak-short-001
```

Policy allowlist/excludes and caps live in `deliverables/policy.json`; the manifest is
`deliverables/<series>/manifest.json`. Previous manifest artifacts are untracked from the
index with `git rm --cached` (local files and history preserved). Source ZIP stays lean;
Git history still retains old blobs. Never force-add run media or label a benchmark-only
acceptance as a full master.

## Scaling and checks

- Avatars are ~1.8 m tall; `anchor: bottom` props sit on `pos.y`.
- Shared geometry/materials are reused across prop clones; skinned characters use
  `SkeletonUtils.clone`; textures stay 1k JPEG/PNG so the library loads locally
  without downloads during rendering. Rendering never fetches from the network.
- Add new assets by appending ids to `fetch_polyhaven.py` (or extending
  `build_library.py` for new character/clip sources), rerun the scripts and the
  tests in `tests/test_asset_compiler.py`.
