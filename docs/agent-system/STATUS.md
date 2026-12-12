# Agent-system status

| ID | Title | Status | Evidence |
|---|---|---|---|
| B01 | Workspace baseline | verified | bootstrap-report.md |
| B02 | Documentation coverage | verified | docs-coverage.md |
| B03 | Provider capability checks | verified | bootstrap-report.md |
| B04 | Instruction reconciliation | verified | AGENTS.md §5, CLAUDE.md; release-reviewer APPROVE |
| B05 | Agents, skills, hook | verified | agents, skills, guard_paths.py; release-reviewer APPROVE |
| B06 | Local orchestration state | verified | tasks.json, agent_tasks.py; release-reviewer APPROVE |

Verification: 27 script tests OK, baseline 305 OK, validator exit 0, hook deny matrix
(`git show HEAD:.env`, `cat *.env`, `cat .[e]nv`, `dd if=.env`, `sort .env`, PowerShell) passes,
benign commands and `.env.example` pass. Two review rounds of fixes preceded the APPROVE.

Known limitations:
- Shell writes to `.claude/hooks/` bypass the Edit/Write guard (defense-in-depth only).
- Hook wiring uses the documented command+args exec form; verified in this harness only.
- Five new agents load only after a session restart; `release-reviewer` has run once.

Next ready: none. Next phase per plan is A01 (repository audit), awaiting owner authorization.
