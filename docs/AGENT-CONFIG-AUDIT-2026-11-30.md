# Agent configuration audit — FFPmeg-n8n

Date: 2026-11-30. Scope: project agent configuration at commit `afb6ffa`, plus the runtime
video pipeline kept separate from it. Read-only audit; the migration is a plan, not applied.

Official contract: <https://code.claude.com/docs/en/claude-directory>. Citations marked `doc:N`
refer to the page's Markdown source, fetched 2026-11-30 (493 lines) from
<https://code.claude.com/docs/en/claude-directory.md>. Doc text is quoted, never paraphrased
where the rule matters.

## 1. What the official contract says

- Project and global configuration both load: "Claude Code reads instructions, settings,
  skills, subagents, and memory from your project directory and from `~/.claude` in your home
  directory. Commit project files to git to share them; files in `~/.claude` are personal
  configuration" (doc:9).
- `CLAUDE.md` is "Loaded into context at session start" (doc:23). `AGENTS.md` may be read in
  place of it: "If your repository already has an `AGENTS.md` for other coding agents, Claude
  Code can read that in place of a `CLAUDE.md`" (doc:13); it may live at the project root,
  `.claude/`, or any directory (doc:213).
- `.claude/settings.json` is read at session start; permissions and hooks "are enforced whether
  Claude follows them or not" (doc:43-47). `.claude/settings.local.json` is the personal,
  gitignored layer (doc:51-57).
- Precedence for settings: managed settings above `--settings`, above
  `.claude/settings.local.json`, above `.claude/settings.json`, above `~/.claude/settings.json`;
  single values take the highest rank, lists such as `permissions.allow` merge (doc:43-57,
  doc:239-247).
- `.claude/rules/*.md` are topic rules; rules without `paths:` load at session start, rules with
  `paths:` load on matching file access (doc:59-63).
- Skills are folders with `SKILL.md`, invoked by `/name` or by Claude (doc:65-69). Single-file
  commands live in `.claude/commands/*.md`; for new commands the doc points to skills (doc:71-75).
- Subagents live in `.claude/agents/*.md`, one context window each (doc:83-87). Dynamic
  workflows are `.claude/workflows/*.js` (doc:89-93). Subagent memory is
  `.claude/agent-memory/<name>/MEMORY.md` (doc:95-105).
- `.mcp.json` holds team-shared MCP servers (doc:27-31). `.worktreeinclude` lists gitignored files
  copied into new worktrees (doc:33-37).
- Project files should be committed; personal files such as `settings.local.json` stay out
  (doc:9, doc:41, doc:55). Plugins are global under `~/.claude/plugins`, not a project file
  (doc:214).

## 2. Current repository state at HEAD `afb6ffa`

Tracked agent files:

```
CLAUDE.md
AGENTS.md
.claude/.proven-config-version
.claude/proven-config.json
```

`CLAUDE.md` contains exactly one line, `@AGENTS.md` (`CLAUDE.md:1`, no trailing newline).
`AGENTS.md` is 74 lines of generic behavioural rules (`AGENTS.md:1-67`) plus a ticket-handoff
paragraph (`AGENTS.md:69-74`) that points at
`.claude/skills/ticket-collaboration/SKILL.md` (`AGENTS.md:73`). That skill does not exist in
the repo or in `~/.claude`; the reference is dead.

`.claude/proven-config.json` is a ruflo `ruflo.proven-config/v1` manifest
(`.claude/proven-config.json:1-35`) with its version file
(`.claude/.proven-config-version:1`). The official directory contract does not define either
file; they belong to the ruflo tool, not to Claude Code.

No project file exists for settings, rules, skills, commands, agents, workflows, output styles,
agent memory, MCP, or worktree inclusion. Working tree at audit time was clean.

### Runtime pipeline is separate

The video pipeline is runtime code, not agent tooling:

- `pipelines/blender_kie/long_pipeline.py:137-1922` — validation, preflight, stages, assembly,
  checks, reports.
- `pipelines/blender_kie/pipeline.py:145-205` — KIE upload, task creation, polling.
- `pipelines/blender_kie/series/business-collapse-001/script.md` and `series.json` — episode input.
- `docs/PIPELINE-WORKFLOW.md` — its diagram and stage table.

Nothing in `.claude/` or the instruction files executes or configures this pipeline at runtime;
they only shape how an agent edits and runs it. The migration below must not touch pipeline
files.

## 3. (a) Contract-to-repo table

| # | Requirement (doc line) | Current state | Status |
|---|---|---|---|
| 1 | Root `CLAUDE.md` loaded at session start (doc:21-25) | Present; one line `@AGENTS.md` (`CLAUDE.md:1`) | Present |
| 2 | `AGENTS.md` allowed in place of / alongside `CLAUDE.md` (doc:13, doc:213) | Present, generic rules (`AGENTS.md:1-74`) | Present, with dead internal reference |
| 3 | `.claude/settings.json` committed (doc:43-49) | Missing; probe log: `Broken symlink or missing file ... .claude\settings.json` | Missing |
| 4 | `.claude/settings.local.json` personal, gitignored (doc:51-57) | Missing; same probe log line for `settings.local.json` | Missing |
| 5 | `.claude/rules/*.md` (doc:59-63) | No `.claude/rules/` | Missing |
| 6 | `.claude/skills/<name>/SKILL.md` (doc:65-69) | No project skills; probe reports `project: 0` skills | Missing |
| 7 | `.claude/commands/*.md` (doc:71-75) | No project commands; probe reports 14 legacy commands, all user-level | Missing (not required; skills preferred) |
| 8 | `.claude/output-styles/*.md` (doc:77-81) | No directory | Missing (optional) |
| 9 | `.claude/agents/*.md` (doc:83-87) | No project agents; probe's 241 agents come from user/plugins | Missing (optional) |
| 10 | `.claude/workflows/*.js` (doc:89-93) | No project workflows | Missing (optional) |
| 11 | `.claude/agent-memory/<name>/` (doc:95-105) | Absent; no project subagent declares `memory: project` | Missing (optional) |
| 12 | `.mcp.json` team MCP (doc:27-31) | Missing; probe loads 20 MCP servers from user config | Missing (no project need established) |
| 13 | `.worktreeinclude` (doc:33-37) | Missing | Missing (optional) |
| 14 | Permissions/hooks enforced via settings (doc:43-49, doc:225-227) | No project settings; probe applies 17 allow + 2 ask rules from `userSettings`, plus 1 additional directory from `localSettings` | Conflicting: effective policy comes from global config, not this repo |
| 15 | Commit project config, exclude personal (doc:9, doc:41, doc:55) | Only the two ruflo files are tracked under `.claude/`; no project settings to commit | Partly present |
| 16 | `AGENTS.md`'s ticket skill path exists (repo contract, not doc) | Reference at `AGENTS.md:73` is dead | Conflicting |
| 17 | Foreign tool state not in the Claude contract | `proven-config.json`, `.proven-config-version` sit inside `.claude/` | Conflicting / unclassified |
| 18 | Settings precedence chain (doc:43-57, doc:239-247) | Managed settings missing; CLI none; project files missing; `~/.claude/settings.json` is the effective settings layer | Present but only via global tier |

## 4. (b) Target tree and fresh-session load order

Target project tree (minimum compliant, no speculative files):

```
CLAUDE.md                              keep: @AGENTS.md import
AGENTS.md                              keep: project rules; fix the ticket-skill line
.claude/
├── settings.json                      new: committed permissions (+ hooks only if needed)
├── settings.local.json                new: personal, gitignored
├── rules/
│   └── pipeline.md                    new: runtime-vs-tooling boundary + commands
├── skills/
│   └── ticket-collaboration/
│       └── SKILL.md                   new: satisfies AGENTS.md:73
├── agents/                            absent until a real subagent is needed
├── commands/                          absent; use skills for new prompts
├── workflows/                         absent until a real workflow is needed
├── agent-memory/                      created only by a subagent with memory: project
├── proven-config.json                 kept, documented as ruflo state (not Claude config)
└── .proven-config-version             kept with it
.mcp.json                              only if a project-scoped server is actually shared
.worktreeinclude                       only if gitignored files must enter worktrees
```

Fresh session, precedence and load order:

1. Managed settings (absent: probe log
   `C:\Program Files\ClaudeCode\managed-settings.json` missing).
2. CLI flags (`--settings`, `--permission-mode`) — not set in normal sessions.
3. `.claude/settings.local.json` — personal, gitignored.
4. `.claude/settings.json` — committed project policy.
5. `~/.claude/settings.json` — global layer; lists merge with the layers above.
6. Instructions: `~/.claude/CLAUDE.md` loads alongside project `CLAUDE.md`, which imports
   `AGENTS.md` via `@AGENTS.md`; conflicting statements may follow either file (doc:117-121).
7. Rules: `.claude/rules/*.md` without `paths:` load at start; path-gated rules load on matching
   file access.
8. Skills: project `.claude/skills`, then user `~/.claude/skills`, then global plugins; a project
   skill with the same name wins (doc:65-69, doc:167-171).
9. Subagents/workflows: project `.claude/agents`, `.claude/workflows` load when invoked/startup;
   global counterparts apply otherwise (doc:83-93).
10. `.mcp.json` project servers load only after approval; personal servers come from
    `~/.claude.json` (doc:27-31, doc:107-111).

## 5. (c) Reversible migration plan

Baseline and rollback:

```bash
git rev-parse HEAD                 # afb6ffa before the migration
git tag agent-config-baseline-2026-11-30
```

Rollback is `git revert <migration-commit>` (history-preserving) or
`git reset --hard agent-config-baseline-2026-11-30` before the migration is pushed. Do not
rewrite history after push.

Exact changes, all additive except one reference fix:

1. Create `.claude/settings.json`:
   - `permissions.deny`: `Read(./.env)`, `Read(./.env.*)`, `Read(./**/*.pem)`,
     `Read(./**/credentials*.json)`.
   - `permissions.ask`: `Bash(git push *)`, `Bash(gh pr create *)`.
   - `permissions.allow`: the exact test/dry-run commands used by this repo, e.g.
     `Bash(python -I -m unittest discover -s pipelines/blender_kie/tests:*)`,
     `Bash(python long_pipeline.py plan:*)`.
   - No `model`, `env`, or hooks unless separately needed; global settings already supply them.
2. Create `.claude/settings.local.json` with `{}` and add
   `.claude/settings.local.json` to `.gitignore`; never commit it.
3. Create `.claude/rules/pipeline.md`: runtime-vs-tooling boundary, test command, dry-run rule,
   "no live provider call without approval". Quote, don't duplicate, `AGENTS.md`.
4. Create `.claude/skills/ticket-collaboration/SKILL.md` with `name` and `description`
   frontmatter and the ticket record format already described at `AGENTS.md:73`. This fixes the
   dead reference; alternatively delete that sentence, but that weakens the Codex handoff rule.
5. Keep `.claude/proven-config.json` and `.claude/.proven-config-version` in place and add one
   line to `docs/CONVENTIONS.md` that they are ruflo state, not Claude Code configuration.
   Moving them risks breaking ruflo; do not move without checking its config path.
6. Do not add `.mcp.json`, `.worktreeinclude`, `agents/`, `commands/`, `workflows/`, or
   `agent-memory/` until a concrete need exists. The contract marks them optional (doc:13).
7. Permission changes are confined to `.claude/settings.json`; global `~/.claude` stays
   untouched. Verify no secret path matches an allow rule before committing.

Commit shape: one commit `chore(agent-config): adopt documented .claude layout`, containing
settings, rule, skill, gitignore line, conventions note. Rollback is one revert.

## 6. (d) Updated architecture diagram

Generated from the audited state, with the target agent layout beside the unchanged video
pipeline:

![Agent tooling and video pipeline](agent-tooling-architecture.png)

- Interactive: [agent-tooling-architecture.html](agent-tooling-architecture.html)
- Source: [`.archify/architecture-agent-tooling-20261130-131926/candidate.json`](../.archify/architecture-agent-tooling-20261130-131926/candidate.json)
- Checks: Archify showcase `validate`, `deliver`, `check`, `browser-check` all pass.
- The video pipeline nodes are unchanged from the earlier workflow map:
  [PIPELINE-WORKFLOW.md](PIPELINE-WORKFLOW.md).

## 7. Verification evidence

### 7.1 Current-state probe (already run)

Command, from the repo root, 2026-11-30:

```bash
claude -p "Reply with exactly CONFIG-PROBE-OK and nothing else." \
  --debug --debug-file "$TEMP/claude-probe-debug.log" \
  --no-session-persistence --output-format json
```

Result: exit 0; result `CONFIG-PROBE-OK`; one turn. Debug log evidence:

- `.claude\settings.json` and `.claude\settings.local.json`:
  `Broken symlink or missing file encountered` — both absent.
- Managed settings `C:\Program Files\ClaudeCode\managed-settings.json` missing.
- `Loaded 370 unique skills (370 unconditional, 0 conditional, managed: 0, user: 356, project: 0,
  legacy commands: 14)` — zero project skills.
- Permission updates applied from `userSettings` (17 allow, 2 ask) and one additional directory
  from `localSettings` — no project permission layer.
- Initialisation metadata: `permissionMode: auto`, 20 MCP servers, 241 agents, all from
  user/plugin scope.

This proves the current load set; it does not prove the target layout, which is not applied.

Schema checks run now: `.claude/proven-config.json` parses as JSON; both Archify candidates
(the workflow map and this architecture diagram) parse as JSON and pass Archify schema
validation during `finalize`. There is no project `settings.json` to validate yet; the planned
settings schema is exercised by Claude Code at startup after the migration.

### 7.2 Planned post-migration checks

- `python -m json.tool .claude/settings.json` (syntax).
- Fresh `claude -p` probe as above; require the debug log to stop reporting
  `.claude\settings.json` as missing, and report `project: 1` skill (ticket-collaboration).
- Re-run the same probe with the settings renamed away, confirming the global layer still
  applies (rollback behavior).
- Commit the probe summary, never the full debug log (it contains environment data).

### 7.3 Second-provider review

Status: **BLOCKED — not reviewed.**

A fresh Codex session was launched through the claudex-loop runner with this document as the
review input (`gpt-6.1-sol`, effort `high`, read-only). It exited before reviewing:

```text
{"type":"error","message":"You hit your spend cap set by the owner of your workspace. Ask an
owner to increase your spend cap to continue."}
```

Artifacts: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-agent-audit-r1\claudex-9k1g90i7\`.
No verdict exists. Do not treat this document as independently reviewed. Raise the Codex spend
cap, or explicitly accept a different reviewer, then rerun the review and append the verdict
below.

## 8. Review record

Pending.

## 9. Migration applied (2026-11-30)

The plan in section 5 was applied after this audit. Baseline tag:
`agent-config-baseline-2026-11-30` at `9c42204`.

Added:

- `.claude/settings.json` — 4 deny rules (`.env`, `.env.*`, `*.pem`, `credentials*.json`)
  and 2 ask rules (`git push`, `gh pr create`). No prefix-wildcard allow rules: an automated
  security review flagged them as a separator-bypass surface, so they were removed.
- `.claude/settings.local.json` — empty personal layer, now gitignored (`.gitignore:63`).
- `.claude/rules/pipeline.md` — runtime-versus-tooling boundary and command rules.
- `.claude/skills/ticket-collaboration/SKILL.md` — fixes the dead reference at `AGENTS.md:73`.
- `docs/CONVENTIONS.md` — notes that the two `proven-config` files are Ruflo state.

Post-migration fresh-session probe (`claude -p`, `--debug`, one turn) returned
`CONFIG-PROBE-2-OK`:

- `Loaded 371 unique skills (... user: 356, project: 1 ...)` and `ticket-collaboration` is in
  the init skill list.
- Debug log watches project `.claude/settings.json` and `.claude/settings.local.json`.
- Project settings applied: 4 deny rules and 2 ask rules; global `userSettings` still supplies
  17 allow and 2 ask rules, and one additional directory from `localSettings`.
- After removing the allow rules, `claude doctor` no longer reports ignored project allow
  entries.

Secret scan before commit: tracked files scanned for OpenAI/Anthropic keys, GitHub tokens, AWS
and Google keys, Slack/Discord/Telegram tokens, JWTs, JANCTION `jr_` keys, private-key blocks,
`api_key`/`secret`/`token`/`password` assignments, `Bearer` values, and `xi-api-key`. Zero real
credentials found; only SHA256 hashes and `jr_...` documentation placeholders matched.
No credential or API key exists in the tracked tree at this commit.

## 10. Second pass against the linked documentation

The first pass read the directory page only. This pass fetched and checked the linked pages:
`memory`, `skills`, `sub-agents`, `workflows`, `output-styles`, `hooks`, `permissions`,
`settings`, `settings-reference`, `mcp`, `worktrees`, `debug-your-config`, `permission-modes`,
and `plugins` (Markdown versions, 2026-11-30). Changes made from those contracts:

- **Settings schema**: added `"$schema": "https://json.schemastore.org/claude-code-settings.json"`
  as shown in the settings doc. The file now validates in editors.
- **Deeper secret deny paths**: `Read(./**/.env)`, `Read(./**/.env.*)`, plus a deny on
  `.claude/settings.local.json`. The earlier root-only patterns missed nested env files.
- **Path-scoped rule**: `.claude/rules/blender-kie.md` uses `paths: ["pipelines/blender_kie/**"]`
  and loads only when a matching file is read or edited. The repo-wide boundary stays in
  `.claude/rules/pipeline.md`.
- **Project subagent**: `.claude/agents/pipeline-inspector.md` with `name`, `description`,
  `tools: Read, Grep, Glob`, `memory: project`. It inspects money safety, resume, media
  contract, and security; it cannot edit or call providers.
- **Agent memory**: `.claude/agent-memory/pipeline-inspector/MEMORY.md` initial index for the
  subagent.
- **Worktrees**: `.worktreeinclude` copies `CLAUDE.local.md` and
  `.claude/settings.local.json` into new worktrees; credentials are deliberately excluded.
- **Local instruction files**: `.gitignore` now excludes `CLAUDE.local.md` and
  `AGENTS.local.md`.
- **Skill frontmatter**: added `when_to_use` to the ticket skill, matching the skills
  frontmatter reference.

Deliberately absent, with reasons:

| File | Reason |
|---|---|
| `.claude/commands/` | Documented as legacy single-file prompts; new commands belong in skills, and one skill already exists |
| `.claude/output-styles/` | No custom response style requested; built-in styles are available |
| `.claude/workflows/` | No dynamic multi-agent workflow has been authored or saved |
| `.mcp.json` | No team-shared project MCP server; the 20 loaded servers are personal scope |
| `~/.claude.json` | Global app state, outside the repository |
| Managed settings | Organization-level, outside the repository |
| Plugins | Global `~/.claude/plugins`, not project content |

Post-second-pass probe (`claude -p`, one turn, `CONFIG-PROBE-3-OK`): 892 skills loaded
(`ticket-collaboration` present), 242 agents loaded (`pipeline-inspector` present), project
settings applied 5 deny + 2 ask rules. `claude doctor` reports no ignored or invalid project
entries.

Path-scoped rule check: a fresh session asked to read `pipelines/blender_kie/README.md`
returned the exact unittest command from `.claude/rules/blender-kie.md:9`. Limitation: the
model could have read that file directly, so this shows the rule content, not proof that the
harness auto-activated it; no debug log line exposes conditional rule activation.

Second-provider review remains BLOCKED by the Codex workspace spend cap (section 7.3). This
second pass is therefore not independently reviewed.

## 11. Documentation mirror and full subagent implementation

The complete official index (`https://code.claude.com/docs/llms.txt`, 221 Markdown pages) is
mirrored under `docs/claude-code/`:

- `pages/` keeps each official page at its docs-relative path.
- `MANIFEST.json` records source URL, local path, SHA256, bytes, and llms.txt section.
- `INDEX.md` is generated, grouped by the official 39 sections.
- `SYNC-LOG.md` records each refresh.
- `scripts/update-claude-docs.py` fetches the index, updates changed pages, reports added,
  changed, and removed pages, and exits 1 on failures or `--check` drift.

Initial snapshot: 221 pages, 11,223,361 bytes, fetched 2026-11-30T16:10:56Z. Provenance and
refresh contract are in `docs/claude-code/README.md`; the applied knowledge map is
`docs/CLAUDE-CODE-KNOWLEDGE.md`.

Subagents were completed against `sub-agents.md`:

- `.claude/agents/pipeline-inspector.md` now sets `tools`, `model: inherit`,
  `permissionMode: plan`, `maxTurns: 25`, `effort: high`, `memory: project`, `color`.
- `.claude/agents/claude-docs-sync.md` adds a docs-refresh subagent with
  `Read, Glob, Grep, Bash, Write, Edit`, project memory, and a bounded refresh procedure.
- `.claude/agent-memory/<agent>/MEMORY.md` exists for both.
- `claude plugin validate .claude/agents` passes.

Verification after this pass:

- `python -I scripts/update-claude-docs.py --check` → 221 pages, 0 added, 0 changed,
  221 unchanged, 0 removed, exit 0.
- The docs mirror is a snapshot; docs can lag the installed CLI. Refresh with the script, not
  by editing `pages/`.
- JEV was not used: the crawl is deterministic and scoring would not improve it.

Second-provider review of this documentation work remains BLOCKED on the Codex workspace
spend cap (section 7.3); no approval is claimed.

Correction, 2026-11-30 review round 1: `pipeline-inspector` does **not** have persistent memory.
The `memory: project` field and its `agent-memory` index were removed so the inspector's
read-only tool list is the actual boundary. Only `claude-docs-sync` keeps project memory.

Correction, 2026-11-30 review completion: the Codex spend-cap block cleared. The migration
mapping was reviewed for five rounds under `gpt-6.1-sol` / high. Round 4 returned APPROVED with
zero findings at SHA256 `539f864a…f1a8b11b`; ACM-001 through ACM-006 were resolved. See
`docs/AGENT-CONFIG-MIGRATION-REVIEW.md`.
