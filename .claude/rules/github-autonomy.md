# GitHub autonomy (repository-scoped, permanent)

Standing authorization from the owner applies to routine Git and GitHub operations for
**github.com/youcisla/FFPmeg-n8n only** (repository identifier `youcisla/FFPmeg-n8n`).
It applies to the principal agent and all subagents while working in this repository.
It does not apply to any other repository, organization, account or project.

This rule supersedes earlier instructions to ask for approval for ordinary commits,
pushes, pull requests, branches, worktrees, issues and verified PR merges in this
repository. Financial, secret, deployment and publishing restrictions remain active:
paid media generation, paid cloud rendering and paid narration stay at $0; do not
publish social content, purchase services, deploy production changes, revoke
credentials or rewrite shared history without explicit authorization.

## Authorized without asking

Fetch, pull, create branches and isolated worktrees, stage reviewed changes, commit,
push, open/update/review PRs, answer review comments, resolve conflicts, inspect and
rerun GitHub Actions within existing usage, manage issues/labels/milestones, merge
verified PRs, close completed issues, delete our own merged temporary branches,
synchronize branches, revert defects with normal reviewed commits.

## Prohibited

Force-pushing, rewriting shared history, deleting `main` or protected branches,
deleting the repository, changing visibility/ownership/access permissions, disabling
branch protection, bypassing required checks, changing billing, creating paid
infrastructure, exposing secrets, modifying `.claude/hooks/`, or touching any other
repository. Inspect Actions triggers before pushing/merging; stop the specific
operation if it would deploy, publish or spend.

## Before every remote write

1. Verify the Git root (`git rev-parse --show-toplevel`).
2. Verify every push destination, including configured `remote.*.pushurl`
   (`git remote get-url --push --all <remote>` and explicit push URLs).
3. Confirm every destination resolves to `github.com/youcisla/FFPmeg-n8n`.
4. Confirm the intended branch.
5. Inspect staged changes, ownership and secrets; never stage unrelated files or
   whole directories blindly.

For `gh`, pass `--repo youcisla/FFPmeg-n8n` (or `-R`) explicitly where supported; for
`gh api`, endpoint paths must start with `repos/youcisla/FFPmeg-n8n`. Fail closed when
identity cannot be verified. Never modify or push to another repository.

## Automatic commits and pushes

Commit and push meaningful completed work instead of waiting for the end of a sprint:
after a coherent implementation, a significant defect fix, passing verification,
before an architectural step, at long-task checkpoints, before ending a session and
before reporting completion. Use descriptive commit messages; push incomplete-but-safe
work to feature branches or draft PRs; never push broken experiments to `main`.
Verify the actual remote commit SHA after push.

## Enforcement

`.claude/guards/git_github_guard.py` (registered in `.claude/settings.json`) enforces
this on `Bash`/`PowerShell` tool calls: it validates explicit and configured push URLs
(including pushurl overrides), requires explicit repo scope on `gh`, blocks
force/history-rewriting/destructive git operations, forbidden `gh repo`/`gh auth`/
settings endpoints, secret-named paths, and staged diff credential patterns. It fails
closed on guard errors. Regression tests: `scripts/tests/test_git_github_guard.py`.
Hooks are defense in depth, not a security sandbox.
