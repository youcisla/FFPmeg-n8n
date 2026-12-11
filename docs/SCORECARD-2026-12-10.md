# Quality Scorecard — Baseline 2026-12-10 (rev 4)

Rev 3 after Codex round 2. Changes: scores now follow the published band midpoints; the
release rule is identical to the migration plan's; gates name their scope and owner task.

## 1. Release gates (pass/fail, independent of any score)

| Gate | Scope | Status | Owner task (to close) | Evidence |
|---|---|---|---|---|
| Spend safety | series entry points | **PASS with exceptions** | P3-1/P3-4 for recovery semantics | reserve-before-spend, preflight, unknown reconcile (`long_pipeline.py:527-643`, `2191-2288`); stage-scoped checks, overage `commit`, attempt-2 loop (F-26) |
| Spend safety | standalone `pipeline.py` | **FAIL (open)** | P0-5 | no ledger, reservation or preflight (F-24) |
| Content approval | new runs (v2) | **FAIL (open)** | P1-4 | v2 requires recorded digests; v1 remains conditional (F-25) |
| Content approval | legacy v1 runs | **CONDITIONAL** | P1-4 compatibility path | missing `REVIEW.md` skips; missing digests bind current files (F-25) |
| Artifact integrity | all runs | **PASS** | — | hash-bound previz/clips, substitution refused (`1168-1205`, `1634-1681`) |
| Recovery | series runs | **PASS with caveat** | P3-1 | snapshot/resume; KIE attempt-2 terminal failure can stay `intent` (F-26) |

Release rule (same as the plan): **a phase cannot ship if any gate test for the surface it
changes fails.** An open exception must be closed by its owner task, or that path excluded from
the new paid surface, before the phase that touches it ships. Gates never become points.

## 2. Scoring anchors and the rule used

| Band | Midpoint used | Meaning |
|---|---|---|
| 0–25 | 13 | absent or contradicted by source |
| 26–50 | 38 | partial, manual, or untested in the real path |
| 51–75 | 63 | implemented and tested offline, not exercised live |
| 76–90 | 83 | implemented, tested, and exercised on a real run with recorded evidence |
| 91–100 | 95 | live-exercised, independently reviewed, regression-guarded |

Every score below is the midpoint of the band its evidence supports. No score is an average of
opinions.

## 3. Inspected capability (source, tests, recorded dry runs)

| # | Dimension | Weight | Band | Score | Weighted | Evidence |
|---|---|---|---|---|---|---|
| 4 | Prompt compilation | 7 | 51–75 | 63 | 4.41 | implemented and tested; limited vocabulary (F-07) |
| 5 | Rendering reliability | 6 | 51–75 | 63 | 3.78 | normalize/validate; never live (F-18) |
| 6 | Provider flexibility | 6 | 26–50 | 38 | 2.28 | one provider, hard-coupled (F-08) |
| 7 | Cost efficiency | 8 | 26–50 | 38 | 3.04 | dry-run estimates only, no receipts/benchmark (F-21) |
| 8 | Financial safety | 10 | 51–75 | 63 | 6.30 | strong series ledger; open exceptions F-24/F-25/F-26 |
| 9 | Security | 7 | 51–75 | 63 | 4.41 | allowlist, path guards, redaction; no live review |
| 10 | Recovery | 7 | 51–75 | 63 | 4.41 | snapshot/hash resume; never exercised on a live failure |
| 11 | Automation | 4 | 0–25 | 13 | 0.52 | no cinematic invocation in checked-in workflows (F-14) |
| 12 | Dashboard usability | 5 | 26–50 | 38 | 1.90 | plan/preflight/run only (F-15) |
| 13 | Maintainability | 4 | 26–50 | 38 | 1.52 | 2,507-line core, duplicated constants (F-12, F-13) |
| 14 | Test coverage | 4 | 51–75 | 63 | 2.52 | 129 offline tests; no end-to-end (F-18) |
| 15 | Documentation | 2 | 51–75 | 63 | 1.26 | strong trail; README status lines pending |
| 16 | Reproducibility (offline) | 2 | 51–75 | 63 | 1.26 | deterministic dry runs; no live artifact |
| | **Assessed capability** | **72** | | | **37.61** | **52.2/100 normalised to assessed weight** |

## 4. Measured output (not scored)

| # | Dimension | Weight | Status |
|---|---|---|---|
| 1 | Cinematic quality | 10 | **BLOCKED** — no completed episode |
| 2 | Scene fidelity | 10 | **BLOCKED** — no rendered scene-specific previz; six still-proxy clips exist |
| 3 | Character consistency | 8 | **BLOCKED** — no reference system, no generated media |

**Mission total: pending.** It is published only once these dimensions have evidence.

## 5. Weight rationale

| Weight | Why this size |
|---|---|
| 10 each: cinematic quality, financial safety | The mission is a cinematic engine that must not lose money. One is why it exists; the other is the guarantee it must keep. |
| 10: scene fidelity | The audit's largest confirmed gap; previz drives every downstream clip. |
| 8: character consistency, cost efficiency | Persistent identity and unit economics decide whether episodes are producible at scale. |
| 7: prompt compilation, security, recovery | Controls that translate intent and protect the run; failures here are expensive but recoverable. |
| 6: rendering reliability, provider flexibility | Delivery and avoidable lock-in. |
| 5: dashboard | Usability of the control plane, not the product. |
| 4: automation, maintainability, test coverage | Operability and long-term cost. |
| 2: documentation, reproducibility | Necessary, rarely the cause of a failed episode. |

**Double-counting avoided:** cinematic quality is measured on the finished video; scene fidelity
on previz artifacts and generated scene structure; character consistency on reference bindings
and media evidence. Three different artifacts, three different measurements.

## 6. How a score may move

Only by new evidence: a test, a receipt, a measurement, an archived render, or a human review.
Self-assessment and model scores never raise a dimension. New contrary evidence may lower one.

## 7. Targets by phase

Targets are stated as band transitions, not invented numbers. Inside a band, the recorded score
stays whatever the evidence supports.

| After | Expected band movement |
|---|---|
| P0 | Documentation, maintainability: stay 51–75 / move 26–50 → 51–75 |
| P1 | Content-approval gate FAIL→PASS (new runs); financial safety stays 51–75 until live evidence exists |
| P2 | Scene fidelity becomes scorable (previz artifacts with geometry evidence) |
| P3 | Provider flexibility 26–50 → 51–75 (protocol + mock adapter) |
| P4 | Character consistency becomes scorable |
| P5 | Rendering reliability and recovery may reach 76–90 only after real repair runs |
| P6 | Automation 0–25 → 26–50; dashboard 26–50 → 51–75 |
| P7 | Output dimensions scorable; mission total published |

## 8. Refresh — 2026-12-11 (rev 4, P7-5)

Every movement below cites an artifact in this repository; a blocked cell is stated as blocked
and never scored as passed. The original baseline table is left unchanged.

Gate changes since rev 3:

| Gate | Was | Now | Evidence |
|---|---|---|---|
| Spend safety, standalone `pipeline.py` | FAIL (P0-5) | **PASS** (paid path removed) | `pipeline.py:240-245` refuses any non-dry-run submission |
| Content approval, new runs (v2) | FAIL (P1-4) | **PASS on contract** | `approval_v2.py`, `tests/test_approval_v2.py`; closed without an independent Codex verdict after the spend cap, recorded in `tasks/CINEMATIC-UPGRADE/claude-codex.md` |
| Recovery, series runs | PASS with caveat | **PASS with caveat** | terminal retry persistence in `long_pipeline.py`; no live run exercises it yet |

Capability evidence added:

| Dimension | New evidence | Band effect |
|---|---|---|
| Provider flexibility | `video_providers.py` protocol, KIE adapter, mock, selector; `tests/test_video_providers.py`; probe path `probe.py` | stays 51–75: no live qualification (P7-0a blocked on user-approved spend) |
| Scene fidelity | generated-source metrics only: `benchmarks/results/pair-1.json`, `pair-6.json`; no rendered stills (Forma/Blender not run) | not scorable beyond source evidence |
| Character consistency | payload-side reuse proven: `tests/test_reference_engine.py`; media-side blocked (no approved local previz) | payload half only |
| Semantic QA | rubric validation and calibration gate: `tests/test_shot_qa.py`; no evaluator invoked against human labels | not scorable yet |
| Automation | worker duplicate/restart/cancel tests: `tests/test_p6.py`; no live n8n delivery | 0–25 → 26–50 |
| Dashboard | v2 endpoints + shots panel; live smoke: timeline 200, unapproved media 403, traversal 400 | 26–50 → 51–75 |

Blocked, explicitly:

- P7-0a live capability probe: requires a user-approved, capped paid call; not run.
- P7-0b alternative adapter qualification: no alternative adapter exists; not run.
- P7-2 end-to-end pairs 3/4: depend on P7-0a approval; not run.
- P7-3 provider comparison and P7-4 promotion: depend on P7-0b; not run.
- P2-5 visual render evidence, P2-6 Three.js spike, P4-3 media half: unchanged.

Mission total is not published as a live-evidence score; the inspected-capability figure from
§3 remains the honest number until the blocked cells above have artifacts.
