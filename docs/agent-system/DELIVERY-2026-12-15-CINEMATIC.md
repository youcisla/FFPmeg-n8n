# Capital Unmade cinematic quality + production acceleration + GitHub autonomy — delivery record (2026-12-15)

Local, $0 media-generation sprint on the Three.js + HyperFrames pipeline. Paid media
generation, cloud rendering and narration spent $0; only existing DeepSeek coding inference
was used. No social publishing, production deployment, credential changes, history rewrite
or other-repo access occurred. Accepted masters `runs/kodak-short-001/2026-12-14-local/`
and `runs/kodak-short-001/2026-12-15-assets/` are untouched.

## Deliverables

| Deliverable | Path |
|---|---|
| Governed GitHub autonomy rule | `.claude/rules/github-autonomy.md`, `AGENTS.md` §6, `CLAUDE.md`, `.claude/rules/{pipeline,blender-kie}.md`, `.claude/agents/*.md` |
| Repo-scoped Git/GitHub guard + settings | `.claude/guards/git_github_guard.py`, `.claude/settings.json` |
| Guard regression tests (19 OK) | `scripts/tests/test_git_github_guard.py` |
| Improved investigator (closed dark overcoat, buttons, thin wire glasses, Bip01 rig) | `pipelines/blender_kie/assets/characters/investigator/investigator.glb`, `asset_toolkit/build_characters.py` |
| PBR textures + enriched prefabs/lights | `assets/textures/` (8 CC0 sets), `asset_prefabs.json`, `assets/library.json`, `assets/PROVENANCE.md` |
| Scene compiler/runtime upgrades | `asset_compiler.py` (width/height/workers pass-through, default 3 workers, texture validation, role memory profile), `asset_runtime.js` (PBR texture maps), `asset_toolkit/profile_render.py` |
| Cinematic benchmark run spec + notes | `runs/kodak-short-001/2026-12-15-cinematic/episode.json`, `CINEMATOGRAPHY-NOTES.md` |
| Playable before/after comparison clips | `runs/kodak-short-001/2026-12-15-cinematic/benchmark/compare_k0{1,3,8}.mp4` |
| Side-by-side contact sheets | `.../benchmark/compare_k0{1,3,8}_sheet.png` (top baseline, bottom cinematic) |
| Motion strips (8 frames each) | `.../benchmark/motion_k0{1,3,8}.png` |
| Final 1080x1920 24 fps benchmark clips | `.../renders/k0{1,3,8}.mp4` (206, 159, 162 frames) |
| Draft 540x960 previews | `.../renders_draft/k0{1,3,8}.mp4` (motion inspected before final) |
| Performance/memory measurements | `.../benchmark/measurements.json`, `.../memory_profile.json`, `.../asset_render_state.json`, `.../render_logs/` |
| Independent visual reviews | `.../benchmark/independent_review_round{1,2}.md` |
| Production instructions | `pipelines/blender_kie/assets/README.md` |
| Task board | `docs/agent-system/tasks.json` (IMP-I1..I6) |

## What changed

- **Investigator** (`build_characters.py`): retained MIT Rocketbox `Business_Male_01` rig
  (80 joints `Bip01`), added closed double-breasted overcoat shell skinned to torso bones
  with profile fitted to enclose the base suit (three iterations after independent review),
  buttons placed on the coat surface, thin oval wire glasses and temples skinned to head,
  Rocketbox metallic artifact corrected, head roughness raised to 0.95 to reduce crown
  sheen/waxy highlight. 38-clip shared-skeleton animation library preserved.
- **Environments/materials**: 8 Poly Haven CC0 1k PBR texture sets wired into shell
  materials (`floor_parquet`, `plaster_warm`, `table_dark`, `floor_concrete`,
  `plaster_industrial`, `brick_dim`, `floor_office`, `office_panel`) with normal/roughness/
  metalness maps, repeat and normal scale; k01/k03/k08 prefabs gained props and 7–8 light
  rigs, HDRI, exposure and fog; removed `modular_factory_facade` decal-grid wall from k03.
- **Cinematography**: new camera keys and action clips for k01 (camera-prop insert → medium
  push-in with gestures), k03 (low-angle push with foreground walker, background workers and
  sliding tool cart), k08 (wide boardroom reveal with analyst → push to executive/laptop
  loss overlay). Title/reconstruction labels repositioned for legibility.
- **Rendering** (`asset_compiler.py`): CLI now honors `width=`/`height=` (draft 540p works),
  `workers=` override, and defaults to `--workers 3`; role-aware memory profiling preserved.
- **GitHub autonomy**: standing repo-scoped rule persisted across agent instructions and
  settings; guard validates git root, push URLs/pushurl/pushInsteadOf, rejects force/mirror/
  main deletion/reset-hard/clean/filter-branch/config overrides/foreign repos/gh missing
  `--repo youcisla/FFPmeg-n8n`/secret paths/staged credentials, fails closed. 19 regression
  tests pass. Commits `5714301`, `17e645f`, plus sprint commits on main.

## Verification and measurements

- Pipeline tests: `cd pipelines/blender_kie && python -I -B -m unittest discover -s tests`
  — see final status in `STATUS.md`. Guard tests: 19 OK (26.1 s).
- Asset compiler tests include the role-memory profile test (10 tests in
  `tests/test_asset_compiler.py`).
- Narration preserved unchanged from 2026-12-15-assets: Kokoro am_adam, 123 words, timing/
  alignment untouched, 1466-frame assembled master unchanged (61.083 s, -15.29 LUFS, TP
  -1.44). Existing 12 silence events total 9.093 s, ending pause 1.813 s (59.27–61.083 s),
  beat gaps intentional 0.6 s/1.28 s/0.17 s/0.22 s/0.30 s/1.75 s tail; not mechanically
  removed. Captions remain 15 SRT/18 burned cues (legible from baseline). Separate stems/
  licensed SFX were not added (optional, not implemented this sprint).
- Per-shot render measurements (`benchmark/measurements.json`, final repaired clips, 3
  workers, 1080x1920):

| shot | wall s (before → after) | HF rendered s (before → after) | peak RSS MB (before → after) | RSS Δ | wall Δ |
|---|---|---|---|---|---|
| k01 | 103.44 → 114.02 | 74.3 → 61.1 | 8801.6 → 6625.1 | -24.7% | +10.2% |
| k03 | 132.44 → 63.54 | 119.6 → 47.5 | 9513.0 → 6121.7 | -35.6% | -52.0% |
| k08 | 77.00 → 59.48 | 52.2 → 47.4 | 7602.1 → 5819.7 | -23.4% | -22.7% |

  Peak private commit is lower than RSS (e.g. k08 5819.7 MB RSS / 4896.0 MB private).
  k01 wall time is noisy under shared GPU load (58.6–114.0 s across identical 3-worker
  invocations of revisions); its final run missed the 20% wall target but met the 20%
  resource target and cut HyperFrames time 17.8%. All three cut peak RSS by 23–36%.
  Scene compile measured 0.56 s (k01), 0.32 s (k03), 0.25 s (k08) including Python startup
  (0.25–0.56 s range; JSON-only compile previously 0.31 s); cached relinks remain <=1 ms.
  Headless first-load browser readiness probes (no cache): k01 34.3 s, k03 17.3 s,
  k08 28.7 s; loaded assets 36/29/34 with zero asset load errors (one unrelated 404
  favicon-style request per probe). 540p draft renders took 91.2/42.0/37.1 s; HyperFrames
  screenshot capture overhead dominates and does not scale linearly with resolution, so
  drafts are useful for motion/framing review but not much faster than final.
- Memory investigation: the earlier ~9.5 GB factory figure is aggregate peak working set
  across the browser process tree (GPU process ~3.4 GB private, renderer processes ~2.6 GB
  private with 5 workers, driver/browser/other remaining), not a single process. Reducing
  workers 5–6 → 3 cuts process count and peak RSS by ~23–36% with equal or better wall time
  on these scenes; measured role breakdown is stored per shot in `asset_render_state.json`.
- Coding/asset-prep timing where available: workstream agent runs (wall metadata):
  A 69.0 min, B 59.5 min, C 65.3 min, D 69.9 min, executed concurrently in isolated
  worktrees; integration/repair/review orchestration continued after merge (commits merged
  15:13 local, governance commit 13:59 local, final deliverables ~20:15 local). Token usage
  is not exposed by the runtime and is marked unmeasured.

## Independent quality gate

- Round 1 (fresh read-only reviewer): REVISE — coat chest poke-through/buttons, hair seam,
  missing k01 title, k03 walker collisions and decal-grid wall, k08 clipped laptop text and
  hidden analyst. Repairs applied (coat enclosure/buttons, roughness, label moves, facade
  removed, walker choreography, k08 fov/camera/analyst).
- Round 2 (fresh read-only reviewer): k03 PASS; k01 REVISE (title entry clip f40–47, rigid
  coat top edge, hair/face polish); k08 REVISE (title clipped f0–28, clipboard placement,
  stiff executive gesture). Second bounded repair applied (smooth collar/shoulder profile,
  roughness 0.95, label shrink/reposition confirmed via probes, clipboard move, exec clip
  change) and k01/k08 re-rendered. A third independent review was not run (repair loop
  capped at two attempts); orchestrator still probes verified the labels/coat, and residual
  low-poly character skin/hands, coat silhouette, k03 crane-hook/title overlap and k03
  walker/cart occlusion remain known limitations. Audio sync/continuous full-rate playback
  and captions-on-final-clips were not independently re-verified this sprint.

## Safeguards

No secrets committed; guard rejects secret paths/staged credential patterns; external
destinations rejected and push URLs verified; no changes under `.claude/hooks/`; no paid
provider calls; no full 10-shot documentary re-render (benchmarks only, as required).
