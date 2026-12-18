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

## Realistic asset lane (2026-12-15)

Kodak `kodak-short-001` re-rendered through the new reusable asset-driven compiler
at 0 USD: 54 CC0 models (53 Poly Haven + Khronos AntiqueCamera), 3 HDRIs, 4 MIT
Rocketbox characters (original recurring investigator with thin glasses), 38
skeletal clips, 10 data-only prefab environments; JSON-only `asset_scene` blocks
on the existing cinematic IR. Delivery run:
`runs/kodak-short-001/2026-12-15-assets/` (1466 frames, 61.083 s, 1080x1920,
-15.29 LUFS, 0 decode/black/freeze; narration identical to 2026-12-14-local;
accepted master untouched). Benchmark vs primitive scenes: asset renders are
1.10x-2.90x baseline HyperFrames time; cached shots relink in <=1 ms; new
JSON-only scene compiles in 0.31 s. Record:
`docs/agent-system/DELIVERY-2026-12-15-ASSETS.md`; instructions:
`pipelines/blender_kie/assets/README.md`. Independent visual review round 1
REVISE -> repaired/re-rendered -> round 2 PASS; technical audit round 2 PASS.
Tests: 457 pipeline (9 new asset tests), 93 tooling, 37 dashboard Rust baseline.

## Cinematic quality + acceleration + autonomy lane (2026-12-15)

Kodak benchmark shots k01/k03/k08 upgraded in a new run `runs/kodak-short-001/2026-12-15-cinematic/`
(2026-12-14-local and 2026-12-15-assets masters untouched; no full documentary re-rendered).
Investigator rebuilt with fitted closed overcoat/buttons and roughness fix; 8 CC0 PBR texture
sets and 7-8 light rigs added; new camera/action specs. 540p draft previews inspected, final
1080x1920 24fps clips rendered, before/after compare clips + sheets + motion strips in
`benchmark/`. Independent visual review round1 REVISE -> repairs -> round2: k03 PASS,
k01/k08 REVISE; second bounded repair applied, no third review (2-attempt cap). Performance:
default 3 workers cuts peak RSS 23-36% vs asset baseline; wall -52% k03, -22.7% k08, +10.2%
k01 final run (noisy). 458 pipeline tests OK, 19 guard tests OK. Record:
`docs/agent-system/DELIVERY-2026-12-15-CINEMATIC.md`.
Next: optional third visual pass/polish on low-poly character skin/hands & coat silhouette;
owner decisions on prior blockers unchanged.

## Plan 1.5 workstreams (2026-12-17)

H/V/R/Q/P/L executed with disjoint ownership/worktrees (initial agents hit transient API outage;
P recovered, Q/R/V/L retried). Integrated: H audit/simplification + docs qualification; restored
52 glTF files corrupted by line-ending commit; P latest-only deliverables publisher/policy with
38 tests; R browser_gpu switch/profile test; Q independent QA verdict REVISE (k03 PASS, k01/k08
character defects) + 4 tests; V k03 crane/walker composition fix re-rendered 1080p (159f);
L offline learning CLI + evolve skill + 21 tests (SDK gate failed, JSONL fallback only).
Verification: 458 pipeline tests OK (1 skipped) after asset restore; targeted post-merge:
asset_compiler 11 OK, independent_qa 4 OK, learning 21 OK, publisher 38 OK (1 skipped),
guard 19 OK. Migration blocked: Q revised + preserved owner working-tree changes prevent
clean-worktree promotion; no manifest fabricated. Full record:
`docs/agent-system/DELIVERY-2026-12-17-PLAN15.md`; H audit: `docs/agent-system/H-AUDIT-2026-12-16.md`.

Character repair (2026-12-17): investigator coat V-neckline/sloped shoulders, hair crown seam
removed via head specular fix, k01 gesture changed to talk_relaxed; k01/k08 re-rendered 1080p;
fresh independent review round3 **ACCEPTED** benchmark scope (k01/k03/k08; 30 artifact hashes).
463 pipeline tests OK (1 skipped). Manifest still pending clean owner worktree.

## Desktop engineering profile (2026-12-18)

Project-scoped Desktop profile verified in a fresh local Code session: `.claude/settings.json`
sets `effortLevel: "high"` and `env.CLAUDE_CODE_EFFORT_LEVEL=high` (global user settings
unchanged at medium). Session `local_6d256dd2-edea-4b07-b285-69108a3e2dfd` sent
`output_config.effort: "high"` with model `claude-sonnet-5` via the Desktop DeepSeek custom
endpoint. Native subagent (`claude-code-guide` + project `architect`), Workflow (2 agents,
0 errors), and worktree isolation/cleanup verified; loops/scheduled-task surface present;
advisor not active in this deployment; full app-restart `/resume` UI not exercised.
Record: `docs/agent-system/DESKTOP-ENGINEERING-PROFILE.md`.
