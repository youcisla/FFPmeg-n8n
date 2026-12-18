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

## Plan 2 (2026-12-18)

| Task | Status | Evidence |
|---|---|---|
| CU01 paid boundary | verified (independent security re-review APPROVE) | `tests/test_paid_boundary.py` 30 OK; direct provider/stage/probe/CLI env guards |
| CU02 portable evidence | verified (independent release review APPROVE) | `scripts/tests/test_publish_run.py` 44 OK (1 skip); strict raw-byte/LF checks |
| CU03 sourced graphic | verified (independent release review APPROVE) | chapter_11 label FY2011 OPERATING CASH OUTFLOW $998M; claims/rights; `test_claim_labels.py` 7 OK |
| CU04 cache integrity | verified (independent release review APPROVE) | versioned key/registry/vendor/KIT/GPU/workers, atomic validated cache; `test_asset_compiler.py` 20 OK |
| CU05 deterministic motion | verified (independent release review APPROVE, residual limitations documented) | contacts/schedule schema/validation, deterministic runtime sampling, pure-JS seek tests, offline joint CSV; rendered crops not produced |
| CU06 directed benchmark | verified (independent technical + motion/narrative APPROVE after repair) | fresh run=2026-12-18-cu06; k01 fov36 height1.25m 0.22m push f0-f48, hand/paper centered f125; k08 fov32 height1.42m 15.0deg off-axis linear 0.22m push, no freeze/black; k03 unchanged; probes 206/159/162f 1080x1920 24/1, decode OK; U untouched; `test_asset_compiler.py` 20 OK |
| CU07 profile-aware post | verified (independent release review APPROVE) | `test_shortfilm.py` 24 OK; portrait/landscape ASS, glyph wrapping, caption/shot validation, measured mix/CLI |
| CU08 render trial | blocked (trials completed; host-contended, inconclusive) | 23 bench rows: k03 screening w3 98.2s, w1 156.1s, w2 128.3s, w4 383.1s; finalist repeats w3 vs w2 all shots, every cell spread 46.9–377.8% >15%; warm-hit cache true matches forced; all outputs 206/159/162f 1080x1920 24/1 delivery; independent analyst BLOCKED, no worker change, baseline 3 retained |
| CU09 independent controls | verified (independent release review APPROVE) | `test_release_evidence.py` 13 OK; `test_independent_qa_fixtures.py` 5 OK; publisher-valid receipt |
| CU10 editorial delivery | blocked (not executed) | requires accepted short/chapter build and viewer/audience evidence; no audience claim, no expansion beyond chapter, no receipt issued |
| CU11 operator parity | verified (independent release review APPROVE) | `main.rs` projection/confined reads; node 28 passed; cargo 40 passed; local 375px/Tab browser check |
| CU12 H/L handoff | verified fallback | SDK gate failed offline/credential-free; jsonl fallback retained; `test_learning.py` 21 OK; `test_git_github_guard.py` 19 OK |

Plan 2 constraints held locally: $0 paid media/narration/cloud spend, no live provider calls,
no config/global changes, no social publishing. Full pipeline suite passed: 550 tests OK (2
skipped, 1014.14s); full tooling suite 177 tests OK (2 skipped, 623.5s); dashboard cargo 40
passed and node interaction 28 passed.

Publisher migration (2026-12-18, owner-approved): the 55 legacy run index entries were untracked
(commit `be59d8d`, local masters preserved), a raw-byte rule `pipelines/blender_kie/runs/** -text`
was added to `.gitattributes` (commit `3c0b359`) so CRLF evidence is not normalized, and
`scripts/publish_run.py publish --commit` promoted the accepted round3 benchmark receipt into
latest-only manifest commit `4c9b4a5` (`ok: true`, 30 allowlisted artifacts + manifest).
`python -I -B scripts/publish_run.py check` passes (`ok: deliverables check passed`). This is Git
artifact promotion only, not a full documentary/publication approval.

CU06 repair (2026-12-18): the rejected k01 framing and k08 camera were repaired in the fresh
`2026-12-18-cu06` episode only (U masters untouched). k01 now uses 36° vertical, 1.25 m camera
height, an exact 0.22 m eased push over frames 0–48 followed by a framing rack to the hand/paper
at f125, with the title label repositioned clear of the presenter. k08 now uses 32°, 1.42 m
height, 15.0° off-frontal-axis camera over the full near-frontal lineup with a linear 0.22 m
axial push; the first repaired render exposed a 0.42 s head freeze, which was removed by
linear per-frame key interpolation. Final probes/decode pass for k01/k03/k08 (206/159/162
frames, 1080x1920, 24/1, no freeze/black events). Independent technical and motion/narrative
reviews both returned APPROVE. CU08 and CU10 remain blocked (partial trial only / no
viewer evidence).

CU08 render trials (2026-12-18): the frozen copy was refreshed from the accepted CU06
final artifact and the old pre-repair partial trial archived under `history/`. The
23-row `bench.jsonl` records k03 screening (workers 3, 1, 2, 4), counterbalanced
three-repeat finalists workers 3 vs 2 across k01/k03/k08, and a separate warm-hit cache
row. All forced outputs passed exact 206/159/162-frame, 1080x1920, 24/1 delivery
validation and are quality-equivalent; warm-hit matched the forced k08 w2 bytes. Every
finalist cell had run spread 46.9–377.8% of median (threshold >15% inconclusive) under
observed host contention, so the independent analyst returned BLOCKED: no worker-count
change is supported and the baseline 3-worker default is retained. Evidence:
`pipelines/blender_kie/runs/kodak-short-001/2026-12-18-cu08/README.md` and
`independent_analysis.md`.
