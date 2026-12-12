# Agent-system status

## Bootstrap

| ID | Title | Status | Evidence |
|---|---|---|---|
| B01 | Workspace baseline | verified | bootstrap-report.md |
| B02 | Documentation coverage | verified | docs-coverage.md |
| B03 | Provider capability checks | verified | bootstrap-report.md |
| B04 | Instruction reconciliation | verified | AGENTS.md §5, CLAUDE.md |
| B05 | Agents, skills, hook | verified | .claude/agents, .claude/skills, guard_paths.py |
| B06 | Local orchestration state | verified | tasks.json, agent_tasks.py |

## Audit

| ID | Title | Status | Evidence |
|---|---|---|---|
| A01 | Repository inventory | verified | docs/audit/inventory.md (506/506 classified) |
| A02 | Runtime trace | verified | docs/audit/runtime.md |
| A03 | Offline baseline | verified | docs/audit/test-baseline.md |
| A04 | Security review | verified | docs/audit/findings.json |
| A05 | Plan crosswalk | verified | docs/audit/plan-crosswalk.md |
| A06 | Independent review | verified | release-reviewer APPROVE (round 2) |

## Stop the line — open

Committed secrets, recorded in `docs/audit/findings.json` (values never reproduced):
`workflows/imagevideo2026.json` (API key literal in an HTTP request node),
`workflows/evolution_video.json` (Cloudinary key fallback), and the two tracked
`all_workflows*.json` dumps. `Dockerfile` disables TLS for package installs (lines 8, 27, 40).
Owner chose to hold: no rotation, scrub or history rewrite has been performed.

## Known limitations

- Shell writes to `.claude/hooks/` bypass the Edit/Write guard (defense-in-depth only).
- Five new agents load after a session restart; `release-reviewer` and `security-reviewer` have run.
- `assembly_v2.py:61` stale-segment reuse is reproduced but has no failing test yet (E03).
- `title_card` Rust crate cannot build without `FFMPEG_DIR`.

Tests: 305 pipeline, 27 tooling, 16 dashboard Rust; manifest valid.
Next ready: none. E01–E08 or secret remediation await owner authorization.
