---
paths:
  - "pipelines/blender_kie/**"
---

# Blender/KIE pipeline rules

- Run the offline proof before any paid work:
  `cd pipelines/blender_kie && python -I -m unittest discover -s tests`.
- `python long_pipeline.py plan --dry-run` must stay network-free and spend-free.
- Local Three.js/HyperFrames renders and local Kokoro narration are authorized at $0 under the
  owner's standing briefs. Never call JANCTION, KIE, ElevenLabs or another paid provider without
  explicit approval for that run and a stated budget.
- Treat `runs/<series_id>/<run_id>/` as durable state. Do not delete artifacts manually to
  force a retry; use `resume` and reconcile unknown outcomes first.
- Keep `series.snapshot.json`, `ledger.json`, `uploads.json`, `assembly.json`, and
  `long-run.json` consistent with the code paths that write them.
- The generated bpy source is intentional. Keep its interpolation inputs validated; do not add
  free-form user text to generated Python.
- Latest-only deliverables: generated `runs/` stay ignored; only one accepted run per series is
  tracked in HEAD. Promote allowlisted artifacts with independent review receipt via
  `python -I -B scripts/publish_run.py publish --series <id> --run <run> --status accepted --reviewed-by <who> [--commit] [--push]`
  (policy `deliverables/policy.json`, manifest `deliverables/<series>/manifest.json`). Run
  `python -I -B scripts/publish_run.py check` before commits/pushes. Never manually force-add
  run media, delete local masters, or treat benchmark acceptance as a full documentary/publication
  approval. Publishing here is Git artifact promotion only.

- GitHub autonomy (youcisla/FFPmeg-n8n only): `.claude/rules/github-autonomy.md`.
