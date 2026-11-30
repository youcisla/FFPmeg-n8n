# Agent configuration migration — 2026-11-30

Controlled migration of the Claude Code configuration contract into this repository. Source of
truth: <https://code.claude.com/docs/llms.txt>, mirrored in
[docs/claude-code/](claude-code/) (221 pages, SHA256 manifest). This report records the state
after the migration; the earlier audit is
[AGENT-CONFIG-AUDIT-2026-11-30.md](AGENT-CONFIG-AUDIT-2026-11-30.md).

## Inventory at HEAD

| Component | State | Evidence |
|---|---|---|
| `CLAUDE.md` | Present | One line: `@AGENTS.md` |
| `AGENTS.md` | Present | Behavioural rules + ticket handoff |
| `.claude/settings.json` | Present | `$schema`, 5 deny rules, 2 ask rules, no allow rules |
| `.claude/settings.local.json` | Present, ignored | Empty personal layer; `.gitignore:63` |
| `.claude/rules/pipeline.md` | Present, global | Runtime-vs-tooling boundary; genuinely repo-wide |
| `.claude/rules/blender-kie.md` | Present, path-scoped | `paths: ["pipelines/blender_kie/**"]` |
| `.claude/skills/ticket-collaboration/SKILL.md` | Present | Fixes the dead reference from `AGENTS.md:73` |
| `.claude/agents/pipeline-inspector.md` | Present | `Read, Grep, Glob`; plan mode; no memory (read-only boundary) |
| `.claude/agents/claude-docs-sync.md` | Present | `Read, Glob, Grep, Bash, Write`; project memory |
| `.claude/agent-memory/claude-docs-sync/MEMORY.md` | Present | Memory only for the write-capable docs agent |
| `.worktreeinclude` | Present | Copies personal instructions/settings only |
| `.claude/proven-config.json` + version | Present, foreign | Ruflo state, not Claude config; documented in `docs/CONVENTIONS.md` |
| Docs mirror + refresh script | Present | `docs/claude-code/`, `scripts/update-claude-docs.py` |

Deliberately absent, with reasons:

| Component | Reason |
|---|---|
| `.claude/commands/` | New prompts belong in skills; no legacy single-file command needed |
| `.claude/output-styles/` | No custom response style requested or needed |
| `.claude/workflows/` | No dynamic multi-agent workflow authored; ad-hoc Workflow remains available |
| `.mcp.json` | No team-shared project MCP server; the 20 loaded servers are personal scope |
| `.claude/hooks/` + hook settings | No hook passes the "test its failure behavior" bar yet; a secret guard was written and tested, but installing it as a persistent `PreToolUse` hook was denied by the permission classifier. It is not committed. |
| Plugins | Global `~/.claude/plugins`, not repository content |
| Managed settings | Organization-level, outside the repository |
| `CLAUDE.local.md` | Personal, gitignored; none needed |

## Verification

| Check | Result |
|---|---|
| Settings schema | `npx ajv-cli@5 validate -s claude-code-settings.json -d .claude/settings.json --strict=false` → `.claude/settings.json valid` |
| `claude doctor` | No ignored/invalid project entries; only the expected "managed settings not fetched with custom base URL" note |
| Fresh session | `CONFIG-PROBE-FINAL-OK`; 892 skills (`ticket-collaboration` present), 243 agents (`pipeline-inspector`, `claude-docs-sync` present); debug: 371 unique skills, project 1 |
| Project settings loaded | Debug: 5 deny + 2 ask rules applied to `projectSettings` |
| Permission test | Read of `.claude/settings.local.json` returned `File is in a directory that is denied by your permission settings.` |
| Subagent validation | `claude plugin validate .claude/agents` → Validation passed |
| Docs drift | `python -I scripts/update-claude-docs.py --check` → 221 pages, 0 added/changed/removed, 221 unchanged, 0 local drift. Local integrity is hashed; canonical LF normalization on both sides. |
| Secret scan | All tracked files scanned for OpenAI/Anthropic, GitHub, AWS, Google, Slack, Telegram, Discord, JWT, JANCTION, private keys: only two Slack webhook placeholders (`YOUR/WEBHOOK/URL`) inside official docs examples |
| Tool least privilege | `pipeline-inspector`: Read/Grep/Glob, plan mode, no memory (true read-only). `claude-docs-sync`: explicit Read/Glob/Grep/Bash/Write; `memory: project` additionally enables Read/Write/Edit per the subagent contract, which is acceptable for a write-capable docs agent |

Run the checks again after any change:

```bash
npx --yes ajv-cli@5 validate -s <schema> -d .claude/settings.json --strict=false
claude doctor
claude -p "Reply with exactly CONFIG-PROBE-OK" --debug --debug-file "$TEMP/probe.log" --no-session-persistence
claude plugin validate .claude/agents
python -I scripts/update-claude-docs.py --check
python -I -m unittest discover -s pipelines/blender_kie/tests
```

## Baseline and rollback

Baseline tag (pre-migration): `agent-config-baseline-2026-11-30` at `9c42204`.

One-commit rollback, from a clean tree:

```bash
git read-tree -u --reset agent-config-baseline-2026-11-30
git commit -m "revert: Claude Code agent-config migration"
```

This creates a single commit whose tree equals the baseline. It does not rewrite history; the
migration commits remain reachable from the reflog/tag.

## Refresh procedure

```bash
python -I scripts/update-claude-docs.py --check   # drift report, writes nothing
python -I scripts/update-claude-docs.py           # update pages + manifest + index + log
```

`MANIFEST.json` stores a SHA256 per page; `SYNC-LOG.md` records each refresh. The
`claude-docs-sync` subagent runs this and summarizes material changes. If a contract changed,
update the affected `.claude/` file and [CLAUDE-CODE-KNOWLEDGE.md](CLAUDE-CODE-KNOWLEDGE.md).

## Independent review

Codex (`gpt-6.1-sol`, effort `high`, read-only) reviewed this mapping in two rounds.

Round 1: **REVISE**, 4 findings, all fixed:

- `ACM-001` high — inspector had `memory: project`, which widened its read-only boundary.
  Removed the field and its memory index.
- `ACM-002` medium — drift check ignored local page integrity. Now hashes the local page,
  reports `local_drift`, and exits nonzero.
- `ACM-003` medium — docs-sync refreshed only on added/changed. Now refreshes on any drift,
  including removals and local drift.
- `ACM-004` medium — fetch followed redirects off-host. Now uses a redirect handler that
  validates every hop against an exact HTTPS host allowlist.

Round 2 reply (runner network failure; captured): **REVISE**, 2 findings, both fixed:

- `ACM-004` again — sync agent still said "code.claude.com only" while the script permitted the
  official `claude.com` redirect. Agent instruction now matches the three-host policy.
- `ACM-005` medium — remote digest was not newline-canonicalized, so an upstream CRLF page could
  report permanent local drift. Both sides now hash LF-normalized text; refresh re-canonicalized
  19 pages and the next check is clean.

Status: no final APPROVED verdict is claimed; a third review was not run.

## Unverified

- Path-scoped rule activation is not logged; only the rule content was confirmed.
- Hooks were not installed, so no hook failure behavior is exercised in production.
- Subagents were validated and one was invoked; `pipeline-inspector` was not live-invoked.
- Managed settings and plugin scope are outside the repository and were not audited.
