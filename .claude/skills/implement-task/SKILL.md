---
name: implement-task
description: Implement one approved task plan with the smallest diff, run its tests, and record evidence. Use after plan-task and owner approval.
---

# Implement a task

1. Re-read the plan and confirm the files still match what the plan named.
2. Write the smallest change that satisfies the acceptance criteria. Touch nothing outside
   `allowed_paths`.
3. Run the task's test command exactly. Then run the repo baseline:
   `cd pipelines/blender_kie && python -I -B -m unittest discover -s tests`.
4. Inspect `git diff` before reporting. Every changed line must trace to the task.
5. Record in `docs/agent-system/evidence.log`: task ID, files, commands, exit codes, diff hash.
6. Hand the diff to a fresh reviewer. Never mark the task verified yourself.

Max two repair attempts. On the third failure, set the task `blocked` and stop.
