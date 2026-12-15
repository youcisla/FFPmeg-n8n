# Pipeline boundary

This repository has two separate architectures. Do not mix them.

- **Agent tooling** (`.claude/`, `CLAUDE.md`, `AGENTS.md`) shapes how an agent edits the repo.
  It never renders, uploads, or publishes anything.
- **Video pipeline** (`pipelines/blender_kie/`) is runtime code. It calls paid providers and
  owns its own run state under `runs/<series_id>/<run_id>/`.

Rules for working here:

1. Local Three.js/HyperFrames rendering and local Kokoro narration are authorized at $0 under
the owner's standing briefs. Never call JANCTION, KIE, ElevenLabs or any other paid provider
without explicit user approval for that run and a stated budget.
2. Keys come from environment variables only. Never write a key, token, cookie, or password
   into a tracked file; use a placeholder such as `REPLACE_ME`.
3. Do not edit a workflow or episode in place when the repository convention says duplicate
   first. See `docs/CONVENTIONS.md`.
4. Ticket work follows `.claude/skills/ticket-collaboration/SKILL.md` and keeps one attributed
   record under `tasks/<TICKET-KEY>/claude-codex.md`.

Pipeline-specific commands and checks load only under `pipelines/blender_kie/` from
`.claude/rules/blender-kie.md`. `AGENTS.md` holds the behavioural rules.

Routine Git/GitHub operations are authorized for `github.com/youcisla/FFPmeg-n8n` only; see
`.claude/rules/github-autonomy.md`.
