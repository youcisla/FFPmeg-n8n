---
name: implement-task
description: Implement one planned or owner-authorized task with the smallest diff, run targeted tests, and record evidence. Routine authorized work does not need separate owner approval; spend, security, destructive and ambiguous consequential decisions still do.
---

# Implement a task

1. Re-read the plan and confirm the files still match what the plan named.
2. Write the smallest change that satisfies the acceptance criteria. Touch nothing outside
   `allowed_paths`; if a write outside the plan boundary is needed, record the boundary
   expansion and notify the coordinator/owner before editing.
3. Run the task's targeted test command while editing. Run the full applicable suite once
   before integration: `cd pipelines/blender_kie && python -I -B -m unittest discover -s tests`.
4. Inspect `git diff` before reporting. Every changed line must trace to the task.
5. Record in `docs/agent-system/evidence.log`: task ID, files, commands, exit codes, diff hash.
6. Hand the diff to a fresh reviewer. Never mark the task verified yourself.

Max two repair attempts. On the third failure, set the task `blocked` and stop.
Approval is required only for explicit paid spend, security/credential changes, destructive or
irreversible operations, publishing/deployment, and materially ambiguous consequential decisions.
