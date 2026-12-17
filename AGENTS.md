# AGENTS.md

Behavioral guidelines to reduce common LLM coding mistakes. Merge with project-specific instructions as needed.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

Verify with a test, query, or observed output; self-assessment is not proof.

## 5. Project rules

This repository has two architectures and they never mix. Agent tooling shapes how the repo is
edited; the video pipeline (`pipelines/blender_kie/`) is runtime code. Local Three.js/HyperFrames
rendering and local Kokoro narration are authorized at $0 under the owner's standing briefs; paid
providers remain blocked without explicit approval and a stated budget.

The boundary, spend and secret rules live in `.claude/rules/pipeline.md` and
`.claude/rules/blender-kie.md`; workflow storage in `docs/CONVENTIONS.md`; ticket records in
`.claude/skills/ticket-collaboration/SKILL.md`. This section adds to them, it does not restate them.

- Read the task contract first (`docs/agent-system/tasks.json`), then the files it allows.
- Cite `file:line` for every claim about the code. Never invent tool output, test results or
  provider responses. Untested stays untested.
- Agents use `model: inherit`. Do not select `opus`: on this deployment it maps to DeepSeek V4 Pro
  and bills above the Flash tier.
- Run targeted tests for each edit; run the full applicable suite:
  `cd pipelines/blender_kie && python -I -B -m unittest discover -s tests` once before
  integration. Report exact commands and results; untested stays untested.
- Bounded loops: max two repair attempts per task, max three tasks per batch, one writer per file,
  max two read-only agents at a time. Stop on a hard gate; do not loop on a score.
- Plan of record: `docs/agent-system/MASTER-PLAN.md`. Report state in
  `docs/agent-system/STATUS.md` and `docs/agent-system/evidence.log`.
- Latest-only Git deliverables: generated `runs/` stay ignored; promote only allowlisted
  accepted artifacts through `scripts/publish_run.py` with an independent review receipt
  (`deliverables/policy.json`, `deliverables/<series>/manifest.json`), and run
  `python -I -B scripts/publish_run.py check` before push. Never manually force-add run
  media or delete local masters. Git artifact promotion is not social publishing.

---

**These guidelines are working if:** fewer unnecessary changes in diffs, fewer rewrites due to overcomplication, and clarifying questions come before implementation rather than after mistakes.

## 6. Permanent GitHub autonomy (youcisla/FFPmeg-n8n)

Standing owner authorization covers routine Git and GitHub operations for
`github.com/youcisla/FFPmeg-n8n` only: fetch, pull, branches/worktrees, staging, commits,
pushes, PRs, reviews, merge conflicts, Actions inspection/reruns, issues/labels/milestones,
merging verified PRs, deleting our merged temporary branches and reverting via reviewed
commits. Do not ask for approval for those routine operations in this repository; this
supersedes earlier approval requirements here. Other repositories, force-pushing, history
rewrites, deleting `main`/protected branches, visibility/ownership/permission/billing
changes, secret exposure, publishing, deployment and paid services remain prohibited.
Verify repository root, every push destination (including pushurl), branch and staged
diff before every remote write; pass `--repo youcisla/FFPmeg-n8n` explicitly to `gh`.
Full rule: `.claude/rules/github-autonomy.md`; enforced by
`.claude/guards/git_github_guard.py` with tests in `scripts/tests/test_git_github_guard.py`.
