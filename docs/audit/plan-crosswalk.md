# Plan crosswalk (A05) — 2026-12-10 documents vs 2026-12-12 code

Old plan: `docs/MIGRATION-PLAN-2026-12-10.md` (rev 3). Old scorecard:
`docs/SCORECARD-2026-12-10.md` (rev 4). Neither is current truth; this file marks what the code
and recorded runs now support. Evidence paths are in `runtime.md` and `test-baseline.md`.

## Scorecard gates

| Gate | Scorecard rev 4 | Now (2026-12-12) | Evidence |
|---|---|---|---|
| Spend safety, standalone `pipeline.py` | FAIL (P0-5) | **PASS** | `pipeline.py:240-246` refuses non-dry-run submission |
| Spend safety, series entry points | PASS with exceptions | **PASS with the same exceptions** | reserve/settle/unknown paths in `long_pipeline.py`; live ledger for short-002 |
| Content approval, new runs | FAIL (P1-4) | **PARTIAL** — contract implemented and tested, but short-002 has no independent approval on record | `approval_v2.py`, `tests/test_approval_v2.py`; run `runs/business-collapse-short-002/2026-12-12-b` |
| Content approval, legacy v1 | CONDITIONAL | CONDITIONAL (unchanged) | compatibility path in `long_pipeline.py` |
| Artifact integrity | PASS | **PASS with one defect** | sha-bound clips/uploads; **stale-segment reuse** `assembly_v2.py:61` |
| Recovery | PASS with caveat | PASS with caveat (still no live failure exercise) | `resume`, `reconcile`, unknown-outcome tests |

## Scorecard claims that are now stale

| Claim | Stale because | Evidence |
|---|---|---|
| "P7-0a live capability probe not run" | A capped seedance-2-mini probe succeeded 2026-12-12 | `qualifications/2026-12-12-qualification-bytedance-seedance-2-mini-15s.json`, `ledger-2026-12-12.json` |
| "P2-6 Three.js spike unchanged" | Three.js previz ran inside a real short episode | `runs/business-collapse-short-002/2026-12-12-b` |
| "129 offline tests" | 305 pipeline tests + 27 tooling + 16 dashboard | `test-baseline.md` |
| Provider flexibility stays 51–75 "no live qualification" | Qualification receipt and live render exist | as above |
| Scene fidelity "not scorable" | Scene-specific previz artifacts now exist for one episode | run directory, `assembly.json` |
| Automation 0–25 | Unchanged: n8n still never calls the pipeline | `runtime.md` n8n row |

## Migration-plan phases

| Phase | Status | Basis |
|---|---|---|
| P0 baseline hygiene | **done** | paid v1 path removed; tests green |
| P1 IR, approval, capability registry | **partial** | IR + approval v2 implemented; registry exists; no live v2 approval |
| P2 previz engine | **done (local)** | Three.js/HyperFrames used in a live short render; Blender path retained |
| P3 provider layer | **partial** | protocol + KIE adapter + mock + qualification; one provider only |
| P4 reference engine | **partial** | payload-side binding tested; media-side unproven |
| P5 QA and selective repair | **implemented, not live** | rubric/calibration tests; no evaluator run on human labels |
| P6 dashboard and n8n | **partial** | dashboard implemented and smoke-tested; n8n has no pipeline invocation |
| P7 benchmark and qualification | **partial** | capping probe + one pair; promotion blocked on alternatives |

## Obsolete or superseded

- The fixed 32-segment, 11,616-frame assumption in the scorecard's dimension 1 is superseded by
  variable-duration planning (`assembly_v2.plan_frames`), though the legacy total remains the
  long-pipeline default.
- "No cinematic invocation in workflows" stays true; nothing in this audit changes it.
