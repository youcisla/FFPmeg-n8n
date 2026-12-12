---
name: verify-release
description: Run the release acceptance matrix and produce the fixed-weight scorecard with evidence per dimension. Use at R01-R03, after implementation and independent review.
---

# Verify a release

Dimensions and weights come from MASTER-PLAN R02. Score each dimension from a checklist of
pass/total; an untested item is BLOCKED, not passed.

1. Regression: full baseline suite, new tests for each fixed defect, Rust and UI checks when the
   task touches them.
2. Offline end-to-end with synthetic or cached assets; no network, no spend.
3. Reproducibility: hashes for timeline, captions and rendered output where the pipeline allows.
4. Failure injection: crash, timeout, unknown provider result, duplicate submit, stale cache.
5. Independent review findings resolved or explicitly accepted.

Report actual versus target, costs, hashes, known limitations, rollback and manual steps.
Target is >= 95 with zero critical blockers. No score substitutes for a failed gate.
