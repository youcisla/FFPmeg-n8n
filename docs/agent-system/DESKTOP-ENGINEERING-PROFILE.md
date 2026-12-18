# FFPmeg-n8n desktop engineering profile

Scope: local Claude Code **Desktop → Code** sessions opened in this repository on
Windows. The profile is persistent project configuration; it needs no CLI flag, shell alias,
launcher, or global settings edit.

Verified live on 2026-12-18 against the installed desktop app and a fresh desktop Code session.

## Activation

Opening `FFPmeg-n8n` in Claude Code Desktop loads these repository files automatically:

- `.claude/settings.json` — project effort, permissions, and PreToolUse guards
- `CLAUDE.md`, `AGENTS.md`, `.claude/rules/*.md` — operating rules and scoped pipeline rules
- `.claude/agents/*.md` — 13 specialist subagents
- `.claude/skills/*/SKILL.md` — 6 repository workflow skills
- `.claude/hooks/guard_paths.py`, `.claude/guards/git_github_guard.py` — security guards

The Desktop child process was observed with:

```text
--setting-sources=user,project,local
--model=claude-sonnet-5[1m]
--permission-prompt-tool=stdio
--managed-settings {availableModels: [claude-opus-5, claude-sonnet-5, claude-haiku-5], ...}
```

Desktop also passes host-managed settings and a `--settings` JSON (denied MCP servers,
`CLAUDE_CODE_MAX_CONTEXT_TOKENS=200000`, and tool-search settings). `settings_load_completed`
reported `source_count: 4`, `error_count: 0`.

## Project-scoped effort configuration

`.claude/settings.json` now sets:

```json
{
  "effortLevel": "high",
  "env": {
    "CLAUDE_CODE_EFFORT_LEVEL": "high"
  }
}
```

Why both keys:

- User settings at `~/.claude/settings.json` set `env.CLAUDE_CODE_EFFORT_LEVEL=medium`.
- Claude Code resolves effort in this order: `CLAUDE_CODE_EFFORT_LEVEL` →
  in-session pick → `--effort` → `effortLevel`/`modelSettings` → model default.
  The environment variable therefore outranks project `effortLevel` and even the Desktop
  launch flag `--effort=max`.
- Between settings files, `env` values follow settings precedence. The shared project
  entry overrides the user entry for this repository only; the user's global settings file
  was not edited (SHA-256 unchanged: `80c37d95fb280a1f899ab220e7009560603d0d668c69f88e22d8394844dc3031`).

Verified effect:

- Before the change, this session's launch flag was `--effort=max` and the desktop session
  record said `max`, but the transcript's API request body had
  `output_config.effort = "medium"` and assistant metadata `effort = "medium"`.
- After the change, a fresh desktop Code session in this repository (session
  `local_6d256dd2-edea-4b07-b285-69108a3e2dfd`, CLI session
  `aa8ba4b4-5435-41ad-ae46-6aa98cd28d24`) inherited `--effort=max`, yet its API request
  body had `output_config.effort = "high"` and assistant metadata `effort = "high"`.
  It read `.claude/settings.json` and reported `effortLevel is high; no files were edited`.

Tradeoff: `CLAUDE_CODE_EFFORT_LEVEL` is the highest-precedence effort source, so this
project is **pinned** to `high`. The Desktop effort menu, `/effort`, `--effort`, and
subagent `effort` frontmatter (for example `claude-docs-sync`'s `medium`) do not override it
while the project `env` entry exists. To return to changeable per-session effort, remove the
project `env.CLAUDE_CODE_EFFORT_LEVEL` entry and accept the inherited global `medium` (or
change the user setting), leaving `effortLevel: "high"` as the fallback default.

## Verified live configuration

| Item | Observed value |
|---|---|
| Desktop app | Windows Store package `Claude_19.28495.1.0_x64__pzs8sxrjxfjjc` |
| Bundled Claude Code | `2.1.347` (`%LOCALAPPDATA%\Claude-3p\claude-code\2.1.347\...\claude.exe`) |
| Standalone CLI | `2.1.352` (separate binary; CLI checks do not prove Desktop behavior) |
| Entry point | `claude-desktop-3p`, host-managed provider |
| Provider route | DeepSeek Anthropic-compatible `https://api.deepseek.com/anthropic` via Desktop `custom-3p` gateway |
| Routing evidence | `main.log`: `[custom-3p] inference apiHost=https://api.deepseek.com/anthropic`, `ConfigHealth ... provider_answered_a_test`; diagnostics `cli_api_route_observed`: HTTP 200 `event-stream`, `base_url: custom`; transcript `api-request-route`: `provider: customEndpoint` |
| Effective model | Desktop record `claude-sonnet-5[1m]`; API request model `claude-sonnet-5` |
| Model selection | Desktop host-managed model picker; host allowlist `claude-opus-5`, `claude-sonnet-5`, `claude-haiku-5`. Global `model: deepseek-flash[1m]` and family model env vars are overridden by the host. |
| Context window | Model catalog `claude-sonnet-5` runtime `max_input_tokens: 1000000`; session model carries `[1m]`. Host passes `CLAUDE_CODE_MAX_CONTEXT_TOKENS=200000`, but for a recognized `[1m]` ID that variable does not shrink the window on its own; inherited `CLAUDE_CODE_AUTO_COMPACT_WINDOW=786432` sets compaction at 786,432 tokens. |
| Effective effort | `high` in the validation session request body (see above). |
| Permission mode | `auto` for this folder (project permissions and hooks preserved). |

### Unverified / caveats

- The actual upstream DeepSeek context limit and any server-side model alias mapping are not
  visible in Desktop logs. The 1M/786K figures are what Claude Code assumes and uses; they
  are not proof that DeepSeek accepts a >200K prompt. Do not test near the limit in production.
- The model mapping from the wire ID `claude-sonnet-5` to a particular DeepSeek backend
  model is not exposed by the gateway configuration read here.

## What the Desktop session loads

### Configuration sources

- User: `~/.claude/settings.json` (23 KB), `~/.claude/settings.local.json`,
  `~/.claude/CLAUDE.md`, and the project's auto-memory index under `~/.claude/projects/`.
- Project: `.claude/settings.json` (our profile), `.claude/settings.local.json` (`{}`),
  `CLAUDE.md`, `AGENTS.md`, `.claude/rules/`, `.claude/agents/`, `.claude/skills/`,
  and `.claude/hooks/`/`.claude/guards/`.
- Desktop: `%LOCALAPPDATA%\Claude-3p\claude_desktop_config.json` (deployment mode `3p`,
  preferences, no `mcpServers`), session records under
  `%LOCALAPPDATA%\Claude-3p\claude-code-sessions\`, model catalog under
  `%LOCALAPPDATA%\Claude-3p\model-catalog\catalog.json`.
- Credential files (`~/.claude.json`, `.credentials.json`, `ccd-session-secrets`) were not
  read.

### Plugins and skills

- Global `enabledPlugins` has 106 entries; **42 enabled**: `claude-mem`, `claude-security`,
  `context-mode`, `ecc`, `hookify`, `rust-analyzer-lsp`, `security-guidance`,
  `typescript-lsp`, and 34 `ruflo-*` packs.
- The session's skill listing contains 656 skill entries total from global, plugin, and
  project sources; the 6 project skills are: `evolve`, `implement-task`, `plan-task`,
  `review-task`, `ticket-collaboration`, `verify-release`.
- The project agent roster (13) all uses `model: inherit`; 12 use `effort: high`,
  `claude-docs-sync` uses `effort: medium`. The project's `CLAUDE_CODE_EFFORT_LEVEL=high`
  currently wins over subagent frontmatter.

### Hooks

- Project PreToolUse guards: `guard_paths.py` (secret-path deny list, writes to secret paths,
  self-protection of `.claude/hooks/`) and `git_github_guard.py` (repo-scoped Git/GitHub
  policy) matched on `Bash|PowerShell|Edit|Write|MultiEdit|NotebookEdit`.
- User-level hooks: Orca agent hooks on session/tool/permission lifecycle events, and
  GitNexus PreToolUse/PostToolUse hooks.
- Plugin hooks loaded (`load_plugin_hooks_completed`); observed in-session ECC GateGuard
  "Fact-Forcing Gate" and the project secret-file guard.
- Desktop launch-provided denied MCP servers cover desktop-only surfaces and duplicate
  names; they do not remove the configured user/plugin servers.

### MCP servers and desktop tool surfaces

`claude mcp list` reported these 9 connected user/plugin servers, matching tools exposed in
the session:

- `plugin:ruflo-core:ruflo`
- `plugin:context-mode:context-mode`
- `plugin:claude-mem:mcp-search`
- `plugin:ecc:chrome-devtools`
- `gitnexus`
- `context7`
- `scoria`
- `brightbean`
- `janction-render`

Desktop also provides built-in tool surfaces (not from `.mcp.json`): `ccd_*` session/view/
settings tools, `Claude_Browser`, `terminal`, `visualize`, `scheduled-tasks`, and
`mcp-registry`. The Roaming Claude desktop config's `rea` server was not loaded by this
Code tab; local `Claude-3p` config has no `mcpServers`.

## Native capabilities in Desktop

| Capability | Status | Evidence / notes |
|---|---|---|
| Subagents | Verified | `claude-code-guide` research agent and project `architect` inside a workflow completed successfully. Project agent roster is visible in the session. |
| Dynamic workflows | Verified | `Workflow` ran `desktop-profile-review`: 2 agents, 0 errors, project `architect` returned APPROVE. `/workflows` progress view is available. |
| Worktrees | Verified | A workflow agent with `isolation: "worktree"` ran in `.claude/worktrees/wf_87c3ca47-7fe-2` on branch `worktree-wf_87c3ca47-7fe-2`; `git worktree list` returned only `main` after cleanup. Desktop's UI Worktree toggle is the supported session-worktree path; `worktree.baseRef`, `sparsePaths`, and `symlinkDirectories` are not used for Code-tab worktrees. |
| Advisor | Not active | No advisor tool in session tools; request betas lack advisor. Docs require Anthropic API/advisor-forwarding gateway plus feature-flag fetching; this deployment has `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` and a custom deepseek endpoint. Use independent reviewer subagents/skills instead. |
| Loops / scheduled tasks | Available | `/loop` bundled skill present; `ScheduleWakeup`, `CronList` and Desktop `mcp__scheduled-tasks__*` available. `list_scheduled_tasks` returned the existing weekly `update-all-tooling` task; no loops or new tasks were started in validation. |
| Session recovery | Partially verified | Desktop persisted session records and CLI transcripts exist; `get_session`/`list_sessions` worked; app logs report 297 persisted sessions loaded. `/resume` is documented for local Desktop sessions. Full app-restart resume and `/rewind` UI were not exercised during this validation. |
| Agent teams / Code Mode | Not available | Documented as CLI-only in the Desktop Code tab; use dynamic workflows and subagents instead. |

## Accessing the profile through the Desktop interface

No launcher is needed: open **FFPmeg-n8n** in the Code tab and send a prompt. The project
settings, instructions, agents, skills, rules, and guards load automatically.

- **Model**: use the model picker in the row under the prompt box (Windows shortcut:
  `Ctrl+Shift+I`). Model choice is Desktop-host managed; project `model` does not override it.
- **Effort**: open the effort menu (`Ctrl+Shift+E` on Windows; `Cmd+Shift+E` on macOS).
  This project currently pins `high` via `.claude/settings.json`; the menu shows the session
  choice but the environment override controls the effective level.
- **Subagents**: ask directly, for example “Use `architect` to review this design” or
  “Delegate the pipeline audit to `pipeline-inspector`”. Project agents are available by
  name; background tasks appear in the task panel.
- **Workflows**: enable/use the `ultracode` keyword in a prompt or explicitly ask for a
  dynamic workflow; open `/workflows` in the prompt box to watch or resume a run. Workflows
  can consume many tokens; use them for substantive fan-out/review, not routine edits.
- **Worktree**: before starting a session, turn on **Worktree** in the project-folder control
  row under the prompt box (or ask Claude to work in one). Use it for parallel sessions and
  let cleanup remove the worktree when finished.
- **Loops / scheduled tasks**: use `/loop 5m <prompt>` in an open session for bounded polling
  (stop/cancel explicitly; loops require the session/app to stay open). For persisted local
  tasks, use the Desktop Scheduled tasks UI; runs only occur while Desktop is open and awake.
- **Skills**: type `/` in the prompt box or use the **+** menu → **Slash commands**.
- **Plugins / connectors**: use the sidebar **Customize**/**Plugins** or the **+** menu next
  to the prompt box. The 42 enabled user plugins and nine connected MCP servers are inherited
  from your global configuration; no project `.mcp.json` is needed.
- **Session recovery**: use `/resume` in the prompt box for local CLI/Desktop sessions, or
  reopen from the sidebar. Prefer Git commits for durable recovery; checkpoints are
  session-local and subagent edits are not always restored.
- **Permissions**: use the mode selector under the prompt box. This folder is set to `auto`;
  keep the existing guards and deny rules in place. Do not enable Bypass permissions for
  routine work.

## Desktop vs CLI behavior differences observed

1. **Different binaries**: Desktop bundled `2.1.347`; standalone CLI is `2.1.352`. Validate
   settings changes in Desktop, not only with `claude` in a terminal.
2. **Host-managed model/provider**: Desktop sets `CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST=1`
   and passes its own `--model`/model catalog; settings `model`, `ANTHROPIC_BASE_URL`, and
   family model env vars do not drive Desktop model routing. Desktop uses its third-party
   gateway (`custom-3p`) pointing at DeepSeek.
3. **Settings shared, behavior surface differs**: Desktop reads the same user/project/local
   settings files and hooks/skills/agents as CLI, but terminal-dialog commands are replaced by
   app UI (`/config` opens Settings > Code; `/permissions` is unavailable as a dialog), and
   `--print`/scripting, Agent teams, and Code Mode are not available in Desktop.
4. **Effort precedence**: a user-settings `CLAUDE_CODE_EFFORT_LEVEL` can override Desktop's
   `--effort` and project `effortLevel`; the project must set its own env entry to pin a
   different level.
5. **Worktrees**: Desktop's session Worktree toggle creates `.claude/worktrees/...` sessions;
   it ignores `worktree.baseRef`/`sparsePaths`/`symlinkDirectories`. Workflow agent isolation
   and `EnterWorktree` still work through Claude Code.
6. **MCP**: Desktop additionally reads `claude_desktop_config.json` (no `mcpServers` in the
   active `Claude-3p` profile) and injects desktop tool surfaces; the CLI does not read
   `claude_desktop_config.json`.

## Security controls preserved

- `.claude/settings.json` change only adds `effortLevel` and `env.CLAUDE_CODE_EFFORT_LEVEL`;
  the 11 read-deny rules, 16 allow rules, hook wiring, `guard_paths.py`, and
  `git_github_guard.py` are byte-for-byte unchanged.
- No global settings file, credential, or project `.claude/settings.local.json` was changed.
- The $0 paid-media/cloud/narration boundary and Git/GitHub autonomy constraints remain in
  `AGENTS.md`, `.claude/rules/`, and the guards.
