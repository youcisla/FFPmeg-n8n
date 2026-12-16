---
name: plan-task
description: Turn one task ID from docs/agent-system/tasks.json into a bounded plan with files, steps, tests and stop conditions. Use before implementing any task in the agent-system loop.
---

# Plan a task

Inputs: task ID. Read `docs/agent-system/tasks.json`, `docs/agent-system/STATUS.md` and the
task's dependency records.

1. Verify every dependency is `verified`; otherwise stop and say which one is open.
2. Read only the files named in `allowed_paths` plus their tests.
3. Produce: objective, exact files, ordered steps, test command, expected result, rollback,
   and the stop conditions (test failure, permission prompt, missing input, budget limit).
4. If the task needs to write outside `allowed_paths`, record the narrow boundary expansion
   in the plan and notify the coordinator/owner before editing; never touch another writer's
   files, guards or security configuration without authorization.
5. Append the plan to `docs/agent-system/evidence.log` with the task ID and date.

Do not implement during planning. Do not expand scope to "while we are here" fixes.
