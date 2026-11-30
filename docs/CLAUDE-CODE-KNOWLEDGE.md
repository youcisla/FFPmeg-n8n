# Claude Code knowledge base

Official docs mirrored under [docs/claude-code/](claude-code/). Source index:
<https://code.claude.com/docs/llms.txt>. 221 pages, fetched 2026-11-30. The generated
[INDEX](claude-code/INDEX.md) lists every page; [MANIFEST](claude-code/MANIFEST.json) carries
SHA256 for drift detection.

## How to keep this current

```bash
python -I scripts/update-claude-docs.py --check   # drift?
python -I scripts/update-claude-docs.py           # update mirror
```

`.claude/agents/claude-docs-sync` runs this and summarizes changes. After a material change,
update this file and the affected `.claude/` file, then record the change in
[AGENT-CONFIG-AUDIT-2026-11-30.md](AGENT-CONFIG-AUDIT-2026-11-30.md).

## Core contracts

| Topic | Contract | Mirrored page |
|---|---|---|
| Directory | Project config lives in `.claude/`; global in `~/.claude`; project files are committed, personal ones are not | [claude-directory](claude-code/pages/claude-directory.md) |
| Instructions | `CLAUDE.md` loads at start; if it imports `AGENTS.md`, the import loads once; if both exist without an import, only `CLAUDE.md` files load | [memory](claude-code/pages/memory.md) |
| Rules | `.claude/rules/*.md`; no `paths` = always loaded; `paths` = loaded when matching files are read | [memory](claude-code/pages/memory.md) |
| Settings | Precedence: managed > `--settings` > `settings.local.json` > `settings.json` > user; lists merge | [settings](claude-code/pages/settings.md) |
| Permissions | `Tool(specifier)`; Bash `*` matches spaces and separators; file deny rules use gitignore syntax; project allow rules wait for workspace trust | [permissions](claude-code/pages/permissions.md) |
| Skills | `.claude/skills/<name>/SKILL.md`; frontmatter `description` recommended; `paths` scopes activation | [skills](claude-code/pages/skills.md) |
| Subagents | `.claude/agents/*.md`; required `name` + `description`; optional `tools`, `model`, `permissionMode`, `maxTurns`, `skills`, `mcpServers`, `memory`, `effort`, `isolation` | [sub-agents](claude-code/pages/sub-agents.md) |
| Hooks | Configured in settings, skills, agents, or plugins; JSON input on stdin, exit code 2 blocks | [hooks](claude-code/pages/hooks.md) |
| Workflows | Dynamic `.claude/workflows/*.js` scripts spawned to coordinate subagents | [workflows](claude-code/pages/workflows.md) |
| MCP | `.mcp.json` is project scope; user scope lives in `~/.claude.json`; env expansion supported | [mcp](claude-code/pages/mcp.md) |
| Worktrees | `.worktreeinclude` copies gitignored files into new worktrees | [worktrees](claude-code/pages/worktrees.md) |
| Output styles | `.claude/output-styles/*.md`; changes instruction set, selected via `/output-style` | [output-styles](claude-code/pages/output-styles.md) |
| Plugins | Installed globally under `~/.claude/plugins`; can ship skills, agents, hooks, MCP | [plugins](claude-code/pages/plugins.md) |
| Auto memory | Project memory index at `~/.claude/projects/<project>/memory/MEMORY.md`; first 200 lines load | [claude-directory](claude-code/pages/claude-directory.md) |
| Debug | `/context`, `/doctor`, `claude --debug`, `claude doctor` show resolved config | [debug-your-config](claude-code/pages/debug-your-config.md) |
| Agent SDK | Separate SDK docs for programmatic agents; not the same as project `.claude/` config | [agent-sdk/overview](claude-code/pages/agent-sdk/overview.md) |

## Applied to this repository

| File | Why |
|---|---|
| `CLAUDE.md` | One-line `@AGENTS.md` import, so Claude reads the shared rules once |
| `AGENTS.md` | Shared behavioural rules and ticket handoff |
| `.claude/settings.json` | Secret-read denials, push/PR asks, no wildcard Bash allows |
| `.claude/settings.local.json` | Personal layer, gitignored |
| `.claude/rules/pipeline.md` | Repo-wide agent-tooling vs video-pipeline boundary |
| `.claude/rules/blender-kie.md` | Path-scoped to `pipelines/blender_kie/**` |
| `.claude/skills/ticket-collaboration/SKILL.md` | Ticket record protocol referenced by `AGENTS.md` |
| `.claude/agents/pipeline-inspector.md` | Read-only pipeline review, plan mode, no persistent memory |
| `.claude/agents/claude-docs-sync.md` | Refreshes the docs mirror and reports drift |
| `.claude/agent-memory/claude-docs-sync/MEMORY.md` | Project memory only for the write-capable docs agent |
| `.worktreeinclude` | Copies only personal instructions/settings into worktrees |

## Deliberate non-goals

- `.claude/commands/`: legacy single-file prompts; use a skill for anything new.
- `.claude/output-styles/`: no custom response style requested.
- `.claude/workflows/`: no dynamic workflow authored; Workflow tool can still be used ad hoc.
- `.mcp.json`: no team-shared project MCP server; personal servers are global.
- Managed settings and `~/.claude.json`: outside the repository.

## Known limits

- Mirror covers `code.claude.com/docs` only; external links (GitHub, API reference) are not
  downloaded.
- The docs can lag the installed CLI; verify behavior with `claude doctor` and `--debug`.
- A path-scoped rule's activation is not printed in debug logs; its content can be confirmed,
  not the trigger.
- Project `permissions.allow` entries are ignored until the workspace trust dialog is accepted.
