# IT roles worth implementing as Claude Code subagents

Date: 2026-12-01
Research window: 2026-10-31 to 2026-11-30
Question: which IT/software project roles should become permanent subagents in this repository,
with what responsibilities, tools, and handoffs, and which roles add coordination cost instead
of value.

## Method and coverage

- `/last30days` v3.31.0 engine: 39 items from Reddit (5 threads), Hacker News (23 stories),
  dev.to (5 articles), and GitHub (6 issues/PRs).
- YouTube failed with an SSL certificate error from `yt-dlp`; Reddit's direct search returned
  403 and its keyless fallback supplied the 5 threads. X was not configured. Coverage is
  therefore partial by source, not evidence that those platforms are silent.
- Three post-engine web searches covered practitioner subagent patterns, AI-native role
  definitions, and adversarial evidence on multi-agent coordination.
- An earlier `agent-reach` sweep covered the OpenAI "AI-native engineering team" material, an
  Anthropic article on subagents, and practitioner write-ups on generator/evaluator separation.
  Titles only are cited where the original URL was not retained.
- Raw last30days output:
  `~/Documents/Last30Days/it-and-software-project-roles-worth-implementing-as-claude-code-subagents-for-a-small-video-pipeline-and-n8n-repository-including-responsibilities-tools-handoffs-and-coordination-c-553a8f95c6-raw-v3.md`

## What the evidence says

### Specialization works at verification boundaries, not everywhere

The strongest pattern across independent sources is a producer/checker split. An implementer
writes; a separate reviewer with fresh context checks the diff against the issue, not the
author's reasoning. Owain Lewis's nested-subagent lesson states the rule directly: the session
that wrote the code is a poor reviewer, and the reviewer should be spawned by the coordinator
and briefed only with the issue and diff. PubNub's pipeline chains architect-review,
implementer-tester, and QA, with hooks and human approval at handoffs. freeCodeCamp's software
factory adds explicit `test-verifier` and `implementation-validator` roles and restricts tools
per role. [1][2][3]

The merge-gate case is the clearest production evidence. A team running several Claude Code
engineers found that an agent's tests passed while CI would have failed; the independent merge
gate caught it. Commenters added two refinements: check that each PR still matches the original
decision, and pin input commit SHAs plus the verified tree ID so a late fix cannot ride on an
earlier approval. [4]

### The bottleneck moved to review, so review is the role to staff

Harvard researchers reported that AI coding agents shifted the bottleneck to code review.
GitLab's AI-native playbook says the same: review, approvals, and environments now constrain
delivery more than coding, and every workflow needs a named accountable human. Coderio describes
the tech lead's job as managing review capacity and integration risk, not assigning more code.
[5][6][7]

This repository already reflects that shape. It has 84 offline tests, a `check` subcommand,
SHA256 bindings, and a ledger. The missing piece is not another code writer; it is a repeatable,
independent way to prove a change is safe before a paid run.

### More agents usually lose to one agent plus gates

The adversarial evidence is strong and consistent:

- A 400-experiment governance study found a single agent achieved 100% success on coding tasks
  with 8-12x fewer tokens than multi-agent alternatives; debate introduced conflicting partial
  solutions and coordination overhead. [8]
- A reported Cursor long-range experiment with 20 concurrent agents degraded to the effective
  throughput of 1-3 agents because of lock contention; an "integrator" role added more
  bottlenecks than it removed. [9]
- Anthropic's multi-agent experiments, as summarized in the same analysis, used about 27M tokens
  versus 6.5M for independent parallel search, and 18 of 30 same-model agents created
  identically named Git branches. [9]
- "When Agents Coordinate" (1,902 runs) measured direct messaging growing near-quadratically
  with team size; naming a coordinator created no communication hub and no reliable success
  gain. [10]
- Reported Anthropic guidance caps useful agent teams at 3-5 agents, with negative marginal
  returns beyond that. [9]
- 36Kr documents herding, sycophancy, premature consensus, and blame shifting that harnesses do
  not manage. GitHub Next's Ace critique names coordination debt, merge conflicts, duplicated
  work, and PR backlogs in the "one man, two dozen Claudes" model. [11]

The practical rule for this repository: keep the main session as the single convergence owner,
add only read-only evaluator roles, and cap the permanent roster at five agents total.

### Classic roles do not map one-to-one onto agents

The 2026 role literature renames and merges roles rather than multiplying them. Coderio's
AI-native shift: developer becomes agent operator; tester becomes evaluation engineer; architect
becomes context architect; tech lead manages review capacity. The Agentic Dev Handbook adds
Context Architect and Principal Systems Architect. PingCAP's product/quality/tech tri-ownership
keeps three accountable owners and has one engineer orchestrate a pack. GitLab's playbook
organizes around an autonomy ladder and one accountable human per workflow. [7][12][13][6]

That is an argument for fewer, clearer roles, not a 12-agent org chart. One GitHub project
literally lists 12 agent roles plus critical QA; the research score treats it as an example of
role proliferation, not a model to copy. [14]

## Role-by-role verdict

| Classic role | Verdict for this repo | Why |
|---|---|---|
| Tech lead / manager | Do not create | The main session already owns convergence, user communication, spend approval, and final decisions. A separate orchestrator adds a second authority and the coordinator evidence shows no reliable gain. |
| Architect | Do not create a permanent agent | Architecture decisions are rare and need conversation with the user. Use the built-in Plan agent or a Codex plan review through `claudex-loop`; a read-only permanent architect would overlap `pipeline-inspector`. |
| Developer / implementer | Do not create | The main session is the builder. Splitting implementation across subagents fragments context and creates merge conflicts; use worktrees only for genuinely disjoint parallel tasks. |
| Tester / QA | **Create** | Independent execution of offline proof checks is the highest-value missing role. It catches the "agent tests passed, CI failed" class and keeps paid runs behind evidence. |
| Code reviewer | Keep existing `pipeline-inspector` | Read-only, plan mode, pipeline-scoped. Do not duplicate it with a general reviewer; Codex already provides a second-provider review through `claudex-loop`. |
| Security engineer | **Create** | The repository handles provider keys, n8n credential exports, and a public remote. A read-only secrets and credential-boundary review before commit/push is concrete and recurring. |
| DevOps / release engineer | Do not create yet | Live sync and deploy are consequential and need user approval. Offline checks belong to `verification-runner`; a release agent would be an approval bypass risk. |
| n8n workflow specialist | **Create only if workflow edits continue** | Nine exported workflows and no validator for eight of them. A structural reviewer adds value, but a deterministic script covers most checks; an agent is justified only for design/wiring judgment. |
| Technical artist / Blender reviewer | Defer | The cozy-aquarium example supports a domain agent that checks its own renders and hands them to code review. This repo has no full live run yet, so there is nothing stable to review. Revisit after the first complete 8-minute render. |
| Product owner / business analyst | Do not create | The user owns niche, budget, and publish decisions. An agent cannot approve spend or strategy. |
| Scrum master / project manager | Do not create | No sprint ceremony, backlog, or standup exists. The ticket-collaboration skill already records handoffs. |
| Documentation writer | Keep existing `claude-docs-sync` | It owns the docs mirror. Research and decision docs stay with the main session because they depend on the conversation. |
| Cost / FinOps reviewer | Fold into verifier | `long_pipeline.py plan --dry-run` already prices a run. The verifier should confirm the dry-run result and budget flag; a separate agent would duplicate it. |

## Recommended roster

Five permanent agents total: two existing, three new. This stays inside the 3-5 useful range
and keeps one convergence owner.

| Agent | Role | Tools | Mode | Handoff |
|---|---|---|---|---|
| `pipeline-inspector` (existing) | Pipeline code reviewer | Read, Grep, Glob | plan | Main session asks for a review of a pipeline diff; returns file:line findings. |
| `claude-docs-sync` (existing) | Documentation mirror maintainer | Read, Glob, Grep, Bash, Write | default | Main session asks for a docs refresh; it updates the mirror and summarizes changes. |
| `verification-runner` (new) | Tester / QA evaluator | Read, Grep, Glob, Bash | default | Main session asks for offline proof after a change; returns commands, exit codes, failures, and checks not run. |
| `security-reviewer` (new) | Security and secrets reviewer | Read, Grep, Glob, Bash | plan | Main session asks for a pre-commit or pre-push scan; returns file:line findings with severity and redacted evidence. |
| `n8n-workflow-reviewer` (new, conditional) | Workflow structural reviewer | Read, Grep, Glob, Bash | plan | Main session asks for a review of workflow JSON changes; returns graph, credential-reference, and convention findings. |

### `verification-runner`

Purpose: produce evidence, not opinions. It runs only offline commands and never calls a paid
provider.

```yaml
---
name: verification-runner
description: Run offline proof checks for this repository and report evidence. Use after a code or pipeline change, before a paid run or commit.
tools: Read, Grep, Glob, Bash
model: inherit
permissionMode: default
maxTurns: 25
effort: high
color: green
---
```

Operating contract:

- Run `python -I -B -m unittest discover -s tests` from `pipelines/blender_kie`.
- Run `python long_pipeline.py check --run <run>` only when the run directory exists and the
  user has named it.
- Never run `render`, never call JANCTION, KIE, ElevenLabs, or any paid provider, and never
  modify files.
- Report each command, its exit code, the shortest decisive failure output, files inspected,
  and every check not run with the reason.
- Do not propose fixes unless asked; the main session owns the patch.

Why this role: the merge-gate evidence and the 84-test suite make execution the cheapest
independent signal. A fresh context also avoids the author's bias about which tests matter.

### `security-reviewer`

Purpose: catch credentials and trust-boundary mistakes before they reach GitHub. It complements,
and does not replace, the read-deny rules in `.claude/settings.json`.

```yaml
---
name: security-reviewer
description: Review tracked files and workflow exports for credentials, secret placeholders, and trust-boundary mistakes. Use before commit or push, or after changing provider configuration.
tools: Read, Grep, Glob, Bash
model: inherit
permissionMode: plan
maxTurns: 20
effort: high
color: red
---
```

Operating contract:

- Inspect `git ls-files`, workflow JSON, scripts, and `.gitignore`; do not read ignored local
  settings or environment files.
- Check for provider key patterns, bearer tokens, private keys, JWTs, webhook URLs, and literal
  credentials in n8n exports.
- Distinguish a real value from a placeholder such as `REPLACE_ME`; never print a full secret.
- Report file:line, pattern class, severity, and whether the value is tracked.
- Do not edit, rotate, or transmit anything; the user decides remediation.

Why this role: the user has repeatedly required that no key reach GitHub. A fixed, read-only
checklist run by a separate context is more reliable than relying on the same session that just
edited the files.

### `n8n-workflow-reviewer` (conditional)

Create only if workflow edits continue. A deterministic script is the better first step; this
agent adds judgment on wiring and convention.

```yaml
---
name: n8n-workflow-reviewer
description: Review n8n workflow JSON for structural integrity, credential references, and repository conventions. Use after editing or syncing a workflow.
tools: Read, Grep, Glob, Bash
model: inherit
permissionMode: plan
maxTurns: 20
effort: medium
color: yellow
---
```

Operating contract:

- Parse every file in `workflows/` and report invalid JSON, missing `id`/`name`, malformed
  `nodes` or `connections`, and duplicate node names.
- Confirm credential objects reference stored credentials rather than literal values.
- Check the duplicate-before-edit convention and the canonical `imagevideo2026` invariants used
  by `scripts/sync-workflow.mjs`.
- Never run the n8n instance, push, import, activate, or deactivate a workflow.

## Coordination contract

1. **One convergence owner.** The main session owns requirements, edits, commits, spend
   approval, and the final answer. Agents never merge, push, publish, or approve budget.
2. **Read-only evaluators.** New agents get no Write or Edit tool, no `Agent` tool, and no
   persistent memory. They cannot spawn other agents.
3. **One bounded brief per handoff.** State the goal, the exact paths or diff, the commands
   allowed, the output format, and the stop conditions. Do not ask an agent to "review
   everything."
4. **Fresh evaluator, not author.** A reviewer sees the issue and the diff, not the author's
   rationale. After a fix, rerun the affected check; do not treat the earlier review as covering
   new edits.
5. **Parallel only for disjoint checks.** `verification-runner` and `security-reviewer` may run
   in parallel because they read different evidence. Do not fan out multiple code writers.
6. **Deterministic before probabilistic.** A workflow-shape or secret-pattern check belongs in
   a script or hook; an agent is for judgment that a script cannot supply. The prior attempt to
   install a persistent secret-guard hook was denied, so keep such checks as user-run scripts
   until a hook is explicitly approved.

## Status

`verification-runner` and `security-reviewer` were drafted on 2026-12-01 and validated with
`claude plugin validate .claude/agents` (passed). `n8n-workflow-reviewer` is not created.

## Implementation sequence, after user selection

1. Create the selected files under `.claude/agents/`. Verify with
   `claude plugin validate .claude/agents`.
2. Invoke each new agent once on current HEAD and record the baseline output in this document.
3. Add a short roster section to `README.md` only if the agents are actually created.
4. No settings, permissions, hooks, or workflow files change as part of this step.
5. Rollback is deleting the new agent files; the two existing agents are untouched.

## Non-goals

- No 12-role org chart, no scrum master, no product owner agent.
- No implementation subagents writing code in parallel.
- No agent with permission to call paid providers or push.
- No new hook in this step; the secret-guard hook remains uninstalled.

## Sources

1. Owain Lewis, nested subagents lesson: <https://github.com/owainlewis/youtube-tutorials/blob/main/tutorials/nested-subagents-claude-code/LESSON.md>
2. PubNub, best practices for Claude Code subagents: <https://www.pubnub.com/blog/best-practices-for-claude-code-sub-agents/>
3. freeCodeCamp, software factory with Claude Code: <https://www.freecodecamp.org/news/how-to-build-software-factory-with-claude-code/>
4. dev.to, agent tests passed but CI would have failed: <https://dev.to/rodrigo-duarte/our-agents-tests-passed-ci-would-have-failed-what-our-merge-gate-caught-last-week-14d0>
5. Complex Discovery, Harvard researchers on the code-review bottleneck: <https://complexdiscovery.com/harvard-researchers-find-ai-coding-agents-shifted-the-bottleneck-to-code-review/>
6. GitLab, redesign how your team ships software with AI agents: <https://about.gitlab.com/blog/redesign-how-your-team-ships-software-with-ai-agents/>
7. Coderio, how to build an AI-native engineering team in 2026: <https://www.coderio.com/blog/innovation/ai-native-the-stack-has-changed-your-team/>
8. Zenodo, governance structures in heterogeneous multi-agent systems: <https://zenodo.org/records/19002025>
9. Tencent Cloud, why AI coding is becoming a distributed-systems problem: <https://cloud.tencent.com.cn/developer/article/2657592>
10. arXiv 2608.16801, When Agents Coordinate: <https://arxiv.org/abs/2608.16801>
11. 36Kr, multi-agent popularity and unresolved organizational issues: <https://www.36kr.com/p/3823897433460871>
12. Agentic Dev Handbook, roles in agentic development: <https://www.agentic-dev.org/pt/handbook/team-model/roles>
13. AgentZone, PingCAP AI-native software team: <https://www.agentszone.ai/en/articles/pingcap-ai-native-team>
14. GitHub, ETERNAL SUMMONER AI task center (12 roles): <https://github.com/lightingfff/eternal-sunmmoner/issues/39>
15. Reddit r/ClaudeAI, rebuilding a portfolio with a team of Claude Code agents: <https://www.reddit.com/r/ClaudeAI/comments/1xqbnap/i_rebuilt_my_portfolio_with_a_small_team_of/>
16. GitHub, `/build` skill routing research, implementation, verification, review: <https://github.com/weave-os/router/pull/2014>
17. GitHub, technical-artist agent and art checks in code review: <https://github.com/PeterSallai90/cozy-aquarium/issues/110>
18. Ethan Flow, what broke in 27 days of running an AI agent team: <https://ethanflow.com/writing/what-broke-ai-agent-team/>
19. claude.dev, how the Claude Code team thinks about verification: <https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/>
20. arXiv 2611.26668, how developers split roles with a coding agent: <https://arxiv.org/abs/2611.26668>
