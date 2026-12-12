---
name: review-task
description: Independently review one task's raw diff and logs against its contract, then return APPROVE, REVISE or BLOCKED. Use in a fresh context, never by the implementer.
---

# Review a task

1. Read the contract and the evidence log entry. Do not read the implementer's reasoning first;
   inspect `git diff` and the raw command output.
2. Check each acceptance criterion: pass, fail, or blocked with the evidence line.
3. Check scope: changed files inside `allowed_paths`, no unrelated reformatting, no removed tests.
4. Check safety: no secret values, no paid calls, no writes outside the run directory.
5. Re-run the contract's offline test command when cheap; otherwise say it was not re-run.
6. Return the verdict and findings as `file:line`. On REVISE, list only fixes required to pass.

Self-review does not count. A reviewer who cannot inspect the raw diff reports BLOCKED.
