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

## Parallel implementation (2026-12-12 → 2026-12-13)

Contract: `docs/parallel-implementation-plan.md`. Delivery report:
`docs/agent-system/DELIVERY-2026-12-12.md`. Task graph: 38 tasks —
31 verified, 1 pending, 6 blocked; `validate` exit 0.

| Lane | State |
|---|---|
| A coverage | A1 pending semantic sampling; coverage.csv exists |
| B hardening | B1, B4, B5, B6 verified; B2, B3 blocked by secret gate |
| C editorial/timing | C1, C2, C3 verified; C4 blocked (no semantic frame review) |
| D scene | D1, D2, D3 verified |
| E assembly | E1–E6 verified |
| F providers | F1 blocked (no account quote; docs verified) |
| G dashboard/n8n | timeout test, `/api/assembly`, captions/provenance merged; G4 verified; G1 timeline/cost surfaces pending; G2, G3 blocked |
| H tool register | T-01–T-20 verified; local smoke tests verified |

## Stop the line — open

Committed secrets, recorded in `docs/audit/findings.json` (values never reproduced).
`Dockerfile` TLS bypass removed and n8n pinned to 3.5.6; the leaked keys are not
rotated. Owner holds rotation, scrub and history rewrite.

## Known limitations

- Shell writes to `.claude/hooks/` still bypass the Edit/Write guard (defense in depth only).
- FFmpeg 8.1.1 predates CVE-2026-8461/CVE-2026-30999 fixed in 8.1.2; upgrade pending.
- `title_card` cannot build without an FFmpeg development tree (`FFMPEG_DIR`).
- No browser raster check for Three.js previz; no semantic frame review of the 94 s master.
- Concat audio-resample path lacks `asetpts` (latent; not reached by current callers).
- Repair's partial-write guard is code-reviewed but not regression-pinned by a test.

Tests: 436 pipeline, 93 tooling, 28 dashboard Rust; manifest valid.
Next: G1 timeline/cost surfaces; owner decisions on B2/B3, C4/F1/G2/G3 blockers.
