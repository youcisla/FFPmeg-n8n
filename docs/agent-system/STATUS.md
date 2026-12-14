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
32 verified, 0 pending, 6 blocked; `validate` exit 0.

| Lane | State |
|---|---|
| A coverage | A1 pending semantic sampling; coverage.csv exists |
| B hardening | B1, B4, B5, B6 verified; B2, B3 blocked by secret gate |
| C editorial/timing | C1, C2, C3 verified; C4 blocked (no semantic frame review) |
| D scene | D1, D2, D3 verified |
| E assembly | E1–E6 verified |
| F providers | F1 blocked (no account quote; docs verified) |
| G dashboard/n8n | timeout test, `/api/assembly`, captions/provenance, timeline and ledger cost merged; G1, G4 verified; G2, G3 blocked |
| H tool register | T-01–T-20 verified; local smoke tests verified |

## Stop the line — open

Committed secrets, recorded in `docs/audit/findings.json` (values never reproduced).
`Dockerfile` TLS bypass removed and n8n pinned to 3.5.6; the leaked keys are not
rotated. Owner holds rotation, scrub and history rewrite.

## Known limitations

- Shell writes to `.claude/hooks/` still bypass the Edit/Write guard (defense in depth only).
- FFmpeg is now 9.1-full_build: winget replaced 8.1.1 during the 2026-12-13 video run,
  which clears the 8.1.1 CVE note. The PATH entry still points at the deleted 8.1.1
  folder, so bare `ffmpeg` fails until PATH is repaired.
- `title_card` cannot build without an FFmpeg development tree (`FFMPEG_DIR`).
- No browser raster check for Three.js previz; no semantic frame review of the 94 s master.
- Concat audio-resample path lacks `asetpts` (latent; not reached by current callers).
- Repair's partial-write guard is code-reviewed but not regression-pinned by a test.

## Video lane (2026-12-13)

First film produced end to end by the local Three.js + HyperFrames path, at 0 USD:
`business-collapse-short-002` local cut, 1080x1920, 24 fps, 1372 frames, 57.17 s.
Delivery report: `docs/agent-system/DELIVERY-2026-12-13-VIDEO.md`. Builders:
`pipelines/blender_kie/shortfilm.py`, `shortfilm_post.py` (commits `5a4f4cd`, `85cfa6c`).
Independent round-2 review returned ACCEPT WITH MINOR FIXES; the owner accepted the cut
on 2026-12-13. Publish, deploy and credential rotation remain unauthorized and undone.

## Video lane 2 (2026-12-14)

Second short (`kodak-short-001`, subject: Kodak) built through the new episode-driven
`film_builder.py` at 0 USD: 1080x1920, 24 fps, 1466 frames, 61.08 s. Delivery record:
`docs/agent-system/DELIVERY-2026-12-14-KODAK.md`. Blockbuster Kokoro master independently
requalified (media audit passed, editorial verdict REVISE on the closing comparison); a
separately versioned candidate lives in `runs/business-collapse-short-002/2026-12-14-candidate/`
and the accepted master is untouched. Assessments: `docs/research/2026-12-14/`. FFmpeg 9.1 is
resolved at OS level (user PATH correct; only long-running shells held a stale entry). Rust
title-card still blocked on FFmpeg development files (exact error recorded).

Tests: 448 pipeline, 93 tooling, 37 dashboard Rust;
manifest valid.
Next: owner decisions on B2/B3, C4/F1/G2/G3 blockers, and whether to publish the short.
