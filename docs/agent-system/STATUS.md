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

## Parallel implementation (2026-12-12)

Contract: `docs/parallel-implementation-plan.md`. Coordinator baseline commit
`224917a`. Task graph: 26 `IMP-*` tasks registered, `validate` exit 0.

| Lane | Tasks | State |
|---|---|---|
| A coverage | IMP-A1 | coverage.csv generated (503 hashed, 13 excluded); semantic sampling pending |
| B hardening | IMP-B1, IMP-B5, IMP-B6 | running in isolated worktree |
| B secrets | IMP-B2 | blocked — owner-only release gate |
| C editorial/timing | IMP-C3 | running; C1, C2, C4 pending |
| D scene | IMP-D2 | running; D1, D3 pending |
| E assembly/QA | IMP-E1 | running; E2–E6 pending |
| F providers | IMP-F1 | pending |
| G dashboard/n8n | IMP-G1–G4 | pending |
| H tool register | IMP-H1 | pending |

No lane result is verified yet. Measured baseline is 305 pipeline + 27 tooling
tests (the parallel contract claims 307 + 27; the two-test discrepancy is
recorded in `evidence.log`).

Lane A artifact: `docs/audit/coverage.csv` (path, sha256, owner, type, bytes).
The excluded aggregate is 13 tracked n8n export/runtime files; no secret value
is hashed or reproduced.

## Stop the line — open

Committed secrets, recorded in `docs/audit/findings.json` (values never reproduced):
`workflows/imagevideo2026.json` (API key literal in an HTTP request node),
`workflows/evolution_video.json` (Cloudinary key fallback), and the two tracked
`all_workflows*.json` dumps. `Dockerfile` disables TLS for package installs (lines 8, 27, 40).
Owner chose to hold: no rotation, scrub or history rewrite has been performed.
Lane B1 removes the TLS bypass in code; that does not rotate the leaked keys.

## Known limitations

- Shell writes to `.claude/hooks/` bypass the Edit/Write guard (defense-in-depth only).
- Four builder agents were added on 2026-12-12 and load at the next session start.
- `assembly_v2.py:61` stale-segment reuse: fix in progress (IMP-E1), unverified.
- `title_card` Rust crate cannot build without `FFMPEG_DIR`.
- Lane A semantic review of every file is not complete; coverage.csv records
  hashes and owners, not a per-file semantic verdict.

Tests: 305 pipeline, 27 tooling, 16 dashboard Rust; manifest valid.
Next: integrate wave-1 commits after independent review; then lanes F, G, H.
