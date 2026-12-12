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

Contract: `docs/parallel-implementation-plan.md`. Delivery report:
`docs/agent-system/DELIVERY-2026-12-12.md`. Coordinator baseline `224917a`.
Task graph: 38 tasks — 20 verified, 13 pending, 5 blocked; `validate` exit 0.

| Lane | State |
|---|---|
| B hardening | B1, B5 and B6 verified and merged; B2/B3 blocked by the secret gate |
| C timeline | C3 verified and merged; C1, C2, C4 blocked/pending |
| D scene | D2 verified and merged; D1, D3 pending |
| E assembly | E1, E2, E4 verified and merged; E3, E5, E6 pending |
| G dashboard | timeout test fixed and merged; broad G1 surfaces pending; G2 blocked by hook |
| A/F/H | coverage ledger done; provider and tool registers partially verified; remaining blocked or pending |

## Stop the line — open

Committed secrets, recorded in `docs/audit/findings.json` (values never reproduced):
the two workflow exports with embedded credentials and the two tracked export dumps.
`Dockerfile` TLS bypass was removed in code (`f88ea7f`); that does not rotate the
leaked keys. Owner chose to hold: no rotation, scrub or history rewrite performed.

## Known limitations

- Guard-path hardening is merged (`83c7390`) after owner approval and security review.
- Shell writes to `.claude/hooks/` still bypass the Edit/Write guard (defense in depth only).
- Hardlinks are not resolved by the guard; shell-branch parsing is unchanged.
- Four builder agents load at the next session start.
- `timeline=None` reassembly drops the caption manifest record while stale caption
  files may remain (LOW, recorded by the caption reviewer).
- `title_card` Rust crate cannot build without `FFMPEG_DIR` (not retested).
- Lane A records hashes and owners; per-file semantic review is incomplete.
- No browser raster check for the Three.js previz; no semantic frame review of the
  94 s master; no narration/caption audit of that file.

Tests: 362 pipeline, 59 tooling, 16 dashboard Rust; manifest valid.
Next: owner decision on the B5 hook edit; remaining lanes per DELIVERY-2026-12-12.md.
