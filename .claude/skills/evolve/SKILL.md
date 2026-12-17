---
name: evolve
description: Run the offline local-session learning workflow manually. Reads only authorized project transcripts through a privacy-safe JSONL fallback adapter, proposes ranked subtraction-first candidates, and requires explicit reviewed transitions. Never auto-modifies repository rules, guards, permissions, financial/publishing settings or global config.
---

# Evolve (manual continuous learning)

Deterministic, stdlib-only CLI at `scripts/learning/evolve.py`. No network, no model
calls, no paid reflection, no hooks. The official Agent SDK local-session utilities
are unavailable offline/credential-free here (gate failed; see
`scripts/learning/SDK_GATE.md`), so only the versioned tolerant JSONL fallback is
used. Provenance is recorded on every scan (`method: jsonl-fallback`, adapter
version, transcript CLI versions).

## Boundaries (never bypass)

- Never auto-modify repository files, hooks, settings or state outside the chosen
  state directory. All application is manual and reviewed.
- Refuse proposals or transitions that touch permissions, guards/hooks,
  financial/billing/spend, publishing/deployment/social upload, or global config
  (`settings.json`, `CLAUDE.md`, `~/.claude`). The CLI fails closed with
  `protected_rule_refused`.
- Read only transcripts for explicit project roots and their git worktrees.
  Unrelated paths, ambiguous encoded aliases and junctions/symlinks are rejected.
- Never commit raw transcripts, state files, secrets, absolute paths or aliases.
  Outputs use pseudonymous session refs (`s-<hash>:L<n>`) and tool-name signals only.

## Manual workflow

1. Qualify the adapter/gate:
   `python -I -B scripts/learning/evolve.py qualify`
2. Scan into a local, untracked state directory (for example a temp directory):
   `python -I -B scripts/learning/evolve.py scan --project-root <repo-root> --state-dir <local-state>`
   Optional: `--transcript <jsonl>` (must reside under the allowed project's
   encoded transcript directory), `--projects-home <dir>` for synthetic fixtures,
   `--cli-version <version>`.
3. Review ranked proposals:
   `python -I -B scripts/learning/evolve.py show --state-dir <local-state>`
   Each proposal has a stable ID, evidence refs, session count, confidence,
   subtraction-first suggestion, target surface, status and version history.
4. Accept or reject manually with optimistic concurrency:
   `python -I -B scripts/learning/evolve.py transition --state-dir <local-state> --proposal <id> --to accepted --expect-version <n>`
5. Apply any accepted change by hand in a reviewed PR (never through this CLI).
   Then mark `applied` with the current expected version.
6. Roll back with `--to rolled_back --expect-version <current>`; a stale version
   fails closed with `conflict` and leaves the store unchanged.

Lifecycle: `proposed -> accepted|rejected`; `accepted -> applied|rejected`;
`applied -> rolled_back`; `rolled_back -> accepted|rejected`.

## Budgets and limits

Hard caps enforced even though analysis is deterministic and makes no model call:
max 5 sessions, 20k tokens, 5 minutes, and 5 proposals per run. Callers may lower
them (`--max-sessions`, `--max-tokens`, `--max-minutes`, `--max-proposals`) but
cannot raise them. Scans stop with `budget_stopped` (`sessions`, `tokens` or
`time`).

## Privacy and tolerance

- Tolerant of partial final lines, malformed lines and unknown record types;
  unknown transcript schema versions fail closed and are never stored.
- Incremental checkpoints track byte offsets and prefix hashes; truncation resets
  the session, exact duplicate records are skipped, and unchanged files consume no
  token budget.
- Secret-like strings and prompt-injection text are detected only as counters;
  raw content is never persisted or printed.

## Limitations

- SDK gate failed: no official SDK local-session reader was qualified; fallback
  schema is `learning.transcript.v1`.
- Analysis is deterministic heuristics (repeated failed tools, duplicate tool
  calls), not semantic reflection.
- Session/token caps may leave older local history unscanned; report gaps honestly.
