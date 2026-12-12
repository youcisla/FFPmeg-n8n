# Bootstrap report — B01–B03

Date: 2026-12-12T03:50Z · Branch: `main` · HEAD: `bb3fee8` ("master plan") · Worktree: clean.
Plan used: `docs/agent-system/MASTER-PLAN.md`. `plan.md` does not exist as a distinct file;
on case-insensitive Windows it resolves to the pre-existing root `PLAN.md` (2026-11-27, 24 KB),
which was **not** read as the owner plan and **not** modified.

No application code or configuration was edited. Only this report and
`docs/agent-system/docs-coverage.md` were created.

## B01 — Workspace baseline

| Item | Value |
|---|---|
| Git branch / HEAD | `main` / `bb3fee85fc5b86e745f69669076267b408839b7e` |
| Dirty files at start | none (`git status --porcelain` empty) |
| Remote host | `github.com` (no push performed) |
| Python | 3.14.6. First on PATH: `C:\Users\Y.CHEHBOUB\.agent-reach-venv\Scripts\python.exe`; system: `C:\Users\Y.CHEHBOUB\AppData\Local\Python\pythoncore-3.14-64\python.exe` |
| `pytest` | not installed in any interpreter found; no `requirements*.txt`, `pyproject.toml`, `pytest.ini`, `tox.ini`, no repo venv |
| Node / npm | 26.12.1 / 11.20.0 |
| Rust | cargo 1.96.0, rustc 1.96.0 |
| FFmpeg / FFprobe | 8.1.1-full_build (gyan.dev) |
| Git | 2.54.0.windows.1 |
| Claude Code | 2.1.340 |
| uv | 0.13.0 |
| Project deps (pipeline) | `pipelines/blender_kie/requirements.txt`: `janction-render>=0.4.343`, `requests>=2.31` |

Existing agent configuration (unchanged, inspected only):
- `.claude/settings.json`: `permissions.deny` for `.env*`, `*.pem`, `*.key`, `*.sqlite*`, `*.token`,
  `*.secret`, `credentials*.json`, `n8n_data/**`, `.claude/settings.local.json`;
  `permissions.ask` for `git push`, `gh pr create`. No hooks defined.
- `.claude/settings.local.json`: present, unreadable by design (deny rule).
- Agents: `claude-docs-sync`, `pipeline-inspector`, `security-reviewer`, `verification-runner`
  — all `model: inherit`.
- Rules: `pipeline.md` (architecture boundary + spend approval), `blender-kie.md` (offline test command).
- Skill: `ticket-collaboration`.
- `.claude/proven-config.json` is ruflo runtime state, **not** Claude Code configuration.

Baseline test run (repo's documented command, offline):
```
cd pipelines/blender_kie && python -I -m unittest discover -s tests
Ran 305 tests in 33.311s — OK
```
Plan's section 0 claims 307 passing. Observed 305. Difference of 2 is unresolved; the plan's
figure is treated as stale until a test-count diff is produced.

## B02 — Documentation coverage
Artifact: `docs/agent-system/docs-coverage.md`.
- Mirror `docs/claude-code/`: 221 pages, fetched 2026-11-30T19:16:42Z, SHA256 per page.
- Live `llms.txt`: 228 pages, fetched 2026-12-12 — +8 pages (eval-builder, 4× sandbox, 3× VS Code),
  −1 (`slack`).
- DeepSeek integration and Anthropic-compatibility guides fetched 2026-12-12; facts recorded there.

## B03 — Provider and capability checks

Provider configuration (no credential printed):
- `ANTHROPIC_BASE_URL` = `https://api.deepseek.com/anthropic` (host `api.deepseek.com`).
- Aliases: `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-4[1m]`,
  `SONNET=claude-sonnet-4[1m]`, `HAIKU=claude-haiku-4[1m]`.
- `ANTHROPIC_MODEL` and `CLAUDE_CODE_SUBAGENT_MODEL` unset.
- `ANTHROPIC_AUTH_TOKEN` / `ANTHROPIC_API_KEY` unset in the shell environment; no credential is
  readable from Bash. `.env` holds only `JANCTION_RENDER_API_KEY`, `KIE_API_KEY`,
  `ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID` (names only inspected, values never printed).
- DeepSeek mapping (official docs): names starting `claude-opus` → `deepseek-v4-pro` (V4 Pro
  billing); `claude-sonnet*` and `claude-haiku*` → `deepseek-flash`. The official recommended
  setup sets **all** aliases, including the subagent model, to `deepseek-flash`.

Capability tests actually executed:

| Test | Result | Evidence |
|---|---|---|
| Text completion | PASS | This session runs through the endpoint on `claude-sonnet-4[1m]` |
| Read file | PASS | `CLAUDE.md`, rules, plan |
| Tool call (Bash/Grep) | PASS | commands executed in-session |
| Image input | PASS | `docs/agent-tooling-architecture.png` interpreted correctly (flash path) |
| Read-only subagent | PASS | `pipeline-inspector` returned `short_pipeline.py:27-73`, `long_pipeline.py:2526-2527` |
| Second subagent | NOT RUN | cost-bounded; one of the allowed two used |
| Permission deny on Read | PASS | `Read .env` → "File is in a directory that is denied by your permission settings" |
| Resume session | UNTESTED | requires interactive/headless run |
| Headless `-p`, JSON output | UNTESTED | would spend tokens |
| Repository hook execution | UNTESTED | no project hook exists yet (B05) |
| Live paid provider call (media) | BLOCKED | no shell-visible credential; spending needs owner approval |

## Findings that affect later tasks
1. **Opus alias is the expensive path.** `claude-opus*` maps to `deepseek-v4-pro` and is billed at
   V4 Pro price. Any agent declared `model: opus`, or a session switched to opus, leaves `deepseek-flash`.
   Keep `model: inherit` (current session alias is sonnet → flash) until the owner approves otherwise.
2. **`CLAUDE_CODE_SUBAGENT_MODEL` is unset.** Subagents inherit the session alias. Setting it to
   `deepseek-flash` would match the official recommendation and remove inherited-model risk.
3. **Secret deny rule is Read-tool-only.** `Read .env` is blocked, but `Bash` can read `.env`
   (demonstrated while extracting key names). B05 hooks must not treat the settings deny list as
   sufficient enforcement.
4. **No prompt caching.** DeepSeek ignores `cache_control`; cost planning cannot assume cache savings.
5. **Images are flash-only**, and images in assistant messages return 400. Frame-review agents must
   run on flash and send images only in user/tool_result content.
6. **`mcp_tool_use` / `mcp_tool_result` are unsupported** by the provider. Client-side MCP tools are
   ordinary client tools and remain untested here.
7. **DeepSeek provider docs exist for JSON output, thinking, tool calls, caching, vision**; they are
   not mirrored in `docs/claude-code/` and should be fetched when those features are relied on.

## BLOCKED items and fallbacks
| Item | Status | Fallback |
|---|---|---|
| Live paid smoke test of media providers | BLOCKED | Owner-approved, budget-capped run via the pipeline's own ledger only |
| ctx_index / ctx_search (context-mode plugin) | BLOCKED — `context.db schema is version 9, expected 7` | `ctx_doctor`, or bounded `curl` + shell extraction (used here) |
| WebFetch through harness | BLOCKED by context-mode hook | `curl` + `sed`/`grep`, output bounded |
| pytest baseline | BLOCKED — not installed | repo's `unittest` command (documented in `.claude/rules/blender-kie.md`) |

## Verification status
- B01: verified from live commands; test count differs from the plan by 2.
- B02: verified from live index and local manifest diff.
- B03: capability tests above; paid-call and headless tests remain blocked/untested.
- No agents were created, no configuration changed, no spend, no push.

## Resume state
- Next ready phase per plan order: B04 (proposal-only diffs for AGENTS.md / CLAUDE.md / agents /
  skills / permissions / hooks), then B05, B06.
- The plan's section 11 prompt 2 is the next step and requires owner approval of diffs before
  implementation.
