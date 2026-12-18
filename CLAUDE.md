@AGENTS.md

Claude-specific pointers:

- Plan of record: `docs/agent-system/MASTER-PLAN.md`
- Task state: `docs/agent-system/tasks.json`, `docs/agent-system/STATUS.md`
- Repo rules: `.claude/rules/pipeline.md`, `.claude/rules/blender-kie.md`
- Ticket records: `.claude/skills/ticket-collaboration/SKILL.md`
- Local film builders: `pipelines/blender_kie/film_builder.py` (episode-driven scenes) and `shortfilm_post.py` (narration, captions, assembly, gate).
- R&D assessments and delivery records: `docs/research/2026-12-14/`, `docs/agent-system/DELIVERY-2026-12-14-KODAK.md`.
- Realistic asset pipeline: `pipelines/blender_kie/assets/README.md` (library, characters, JSON-only scene compiler), `asset_compiler.py`, `asset_prefabs.json`, `asset_toolkit/`, delivery records `docs/agent-system/DELIVERY-2026-12-15-ASSETS.md`, `docs/agent-system/DELIVERY-2026-12-15-CINEMATIC.md`, `docs/agent-system/DELIVERY-2026-12-17-PLAN15.md`; latest-only publisher `scripts/publish_run.py` / `deliverables/policy.json`.
- GitHub autonomy rule: `.claude/rules/github-autonomy.md` (repo-scoped git/gh guard `.claude/guards/git_github_guard.py`).
- Desktop engineering profile: `docs/agent-system/DESKTOP-ENGINEERING-PROFILE.md` (project-scoped high effort and Desktop Code interface notes).
