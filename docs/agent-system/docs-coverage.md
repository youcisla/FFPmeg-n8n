# Documentation coverage — Claude Code on DeepSeek

Retrieved: 2026-12-12 (index fetched 2026-12-12T03:45Z; mirror fetched 2026-11-30T19:16:42Z).
Claude Code installed: 2.1.340. Mirror: `docs/claude-code/` (221 pages, see `MANIFEST.json`).
Live index `https://code.claude.com/docs/llms.txt`: 228 pages.

Status values: **supported** (observed here), **partial** (documented, some parts ignored by the provider),
**untested** (no evidence yet), **blocked** (cannot test under current constraints).

## Drift between mirror and live index
added since mirror (8): `eval-builder`, `sandbox-admin-config`, `sandbox-reference`,
`sandbox-setup`, `sandbox-troubleshooting`, `vs-code-guide`, `vs-code-settings`,
`vs-code-troubleshooting`.
removed (1): `slack`.
Mirror does not cover sandbox admin/setup or the VS Code extension docs. Refresh with
`python scripts/update-claude-docs.py` before relying on those areas.

## Claude Code feature areas

| Area | Mirror pages | Status | Evidence |
|---|---|---|---|
| Memory / CLAUDE.md | `memory.md`, `claude-md.md` | supported | `CLAUDE.md` imports `AGENTS.md`; both load in-session |
| Settings / scopes | `settings.md` | supported | `.claude/settings.json` deny+ask rules load; project scope active |
| Permissions | `permissions.md`, `iam*.md` | partial | Read-deny on `.env` enforced; Bash `sed` on `.env` succeeded → deny rule is Read-tool-only |
| Hooks | `hooks*.md`, `hooks-guide.md` | untested | No project hook authored; harness hooks observed but not repository hooks |
| Skills | `skills.md` | supported | `.claude/skills/ticket-collaboration/SKILL.md` present and referenced by rules |
| Subagents | `sub-agents.md`, `agents.md`, `agent-view.md` | supported | One read-only `pipeline-inspector` ran, returned file:line evidence |
| Worktrees | `worktrees.md` | untested | Not used in B01–B03; repo is on `main` |
| MCP | `mcp.md`, `mcp-*.md` | partial | Many MCP servers configured; `mcp_*` content blocks are rejected by DeepSeek (provider-side), client tools unverified |
| Plugins | `plugins*.md` | untested | Plugins loaded by user config; no repository plugin work |
| Headless / `-p` | `headless.md`, `cli-reference.md` | untested | Would spend tokens; not run |
| Sandbox | `sandboxing.md` (new pages missing from mirror) | untested | Not configured in repo |
| Costs | `costs.md`, `analytics.md` | partial | No prompt caching: DeepSeek ignores `cache_control`; cache hits still reported in usage |
| Scheduling / cron | `scheduling.md` | untested | Not used |
| Security | `security.md`, `iam.md` | supported/partial | Secret redaction rules present; Bash read path gap above |
| Agent SDK | `agent-sdk/*` (32 pages) | untested | Not used by this repository |
| Changelog | `changelog.md` | partial | Installed 2.1.340; mirror reflects ≤2026-11-30 |

## DeepSeek Anthropic-compatibility facts used here
Source: `https://api-docs.deepseek.com/guides/anthropic_api/` and
`.../quick_start/agent_integrations/claude_code/` (fetched 2026-12-12).

- Base URL: `https://api.deepseek.com/anthropic`; `POST /anthropic/v1/messages`.
- Model mapping: `claude-opus*` → `deepseek-v4-pro` (billed at V4 Pro price);
  `claude-sonnet*`, `claude-haiku*` → `deepseek-flash`. Non-`claude` unknown names return 400.
- Recommended env sets **all** aliases to `deepseek-flash`, including `CLAUDE_CODE_SUBAGENT_MODEL`.
- Images: `deepseek-flash` supports images in user messages and tool_result;
  images in assistant messages return 400; `deepseek-v4-pro` replaces images with
  `[Unsupported Image]`.
- `cache_control` ignored; `metadata.user_id` supported; `x-api-key` differs (Bearer supported).
- `thinking` supported; `budget_tokens` ignored; `output_config` supports effort only;
  `max_tokens` is not a strict limit in thinking mode for main-agent requests.
- Content blocks not supported: `mcp_tool_use`, `mcp_tool_result`, `container_upload`,
  `code_execution_tool_result`, `search_result`, `redacted_thinking`.
- Server tools `deepseek_web_search` / `deepseek_read_url` exist; must not be combined with
  `defer_loading`.

## Gaps to close before relying on a feature
1. Claude Code hooks in this repository — untested (B05 will author and test them).
2. Sandbox docs absent from mirror — refresh before configuring.
3. Headless/JSON output on DeepSeek — untested; provider docs describe JSON output separately.
4. `CLAUDE_CODE_SUBAGENT_MODEL` is unset here; subagents inherit the session alias, which is
   currently `claude-sonnet-4[1m]` → `deepseek-flash`. Do not select `opus` for agents.
