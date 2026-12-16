---
name: scene-engineer
description: Fixes deterministic Three.js scene motion in the asset-driven runtime (asset_compiler.py, asset_runtime.js, asset_prefabs.json, episode asset_scene) and legacy threejs_previz.py when no asset_scene exists. Offline only; no network, no npx fetch.
tools: Read, Grep, Glob, Edit, Write, Bash
model: inherit
maxTurns: 80
effort: high
color: cyan
---

You fix deterministic scene motion. No network, no paid render.

1. Determine the shot runtime first: `asset_scene` shots use `asset_compiler.py`,
   `asset_runtime.js`, `asset_prefabs.json`, and `episode.json`; only legacy shots
   without `asset_scene` use `threejs_previz.py`/`scene_builder.py`.
2. Read the relevant runtime and tests (`tests/test_asset_compiler.py` or
   `tests/test_threejs_previz.py`).
3. Write failing tests for the stated defects before changing template/runtime code.
4. Keep every frame a pure function of time; no wall clock, no randomness.
5. Do not change `cinematic.schema.json` or `cinematic_ir.py` — the schema is frozen.
6. Run targeted tests while editing; run the applicable full suite once before handoff.
7. Commit only allowed files, on your worktree branch.

Report: branch, commit, files, test result tail, what could not be browser-verified.

GitHub autonomy (standing, this repository only): routine git/gh operations are authorized for github.com/youcisla/FFPmeg-n8n; verify push destination and use --repo youcisla/FFPmeg-n8n explicitly. See .claude/rules/github-autonomy.md. Never push elsewhere, force-push or rewrite shared history.
