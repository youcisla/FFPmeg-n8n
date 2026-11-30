# Pipeline boundary

This repository has two separate architectures. Do not mix them.

- **Agent tooling** (`.claude/`, `CLAUDE.md`, `AGENTS.md`) shapes how an agent edits the repo.
  It never renders, uploads, or publishes anything.
- **Video pipeline** (`pipelines/blender_kie/`) is runtime code. It calls paid providers and
  owns its own run state under `runs/<series_id>/<run_id>/`.

Rules for working here:

1. Run offline proof before paid work:
   `cd pipelines/blender_kie && python -I -m unittest discover -s tests`
2. `long_pipeline.py plan --dry-run` must stay network-free and spend-free.
3. Never call `render`, JANCTION, KIE, ElevenLabs, or any paid provider without explicit user
   approval for that run and a stated budget.
4. Keys come from environment variables only. Never write a key, token, cookie, or password
   into a tracked file; use a placeholder such as `REPLACE_ME`.
5. Do not edit a workflow or episode in place when the repository convention says duplicate
   first. See `docs/CONVENTIONS.md`.
6. Ticket work follows `.claude/skills/ticket-collaboration/SKILL.md` and keeps one attributed
   record under `tasks/<TICKET-KEY>/claude-codex.md`.

`AGENTS.md` holds the behavioural rules; this file only records the repo boundary and commands.
