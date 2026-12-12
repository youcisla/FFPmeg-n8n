# Proposal — B04–B06 (approval required, nothing applied)

Source: `docs/agent-system/MASTER-PLAN.md` sections B04–B06 and section 11 prompt 2.
Baseline: `docs/agent-system/bootstrap-report.md` (2026-12-12).
Installed Claude Code: 2.1.340; hook and subagent syntax verified against
`docs/claude-code/pages/hooks.md` and `pages/sub-agents.md`.

## Decision points before implementation

**D1 — agent roster size.** The plan lists 12 roles. Proposal: create the five read-only roles
now (architect, editorial-reviewer, media-forensics, provider-researcher, release-reviewer) and
defer the four builder roles (scene-engineer, audio-caption-engineer, dashboard-engineer,
n8n-engineer) to the phases that define their contracts (E04–E08). Reason: a builder agent with
no contract yet would be speculation, and the plan itself caps concurrent writers at one per file.
The existing four agents stay unchanged.

**D2 — skills.** Proposal: create the four loop skills now (plan-task, implement-task,
review-task, verify-release). Defer audit-repo to A01, audit-video/salvage-video to V/S,
compare-providers to P, publish-preflight to R. Reason: each deferred skill is a procedure for
work not yet performed; writing it now would invent steps.

**D3 — B06 state.** Proposal: `tasks.json` plus a stdlib validator (`scripts/agent_tasks.py`)
with unittest coverage. The existing ticket-collaboration skill is a prose handoff protocol; it
has no machine-readable state, cycle checks, or atomic writes, so it cannot satisfy B06. No new
framework, no dependency.

**D4 — permissions.** Proposal: no new `permissions` rules. The mirror documents that a `Read`
deny also blocks `Edit`/`Write` on the same path (v2.1.228+; running 2.1.340). The actual gap is
Bash, which rules cannot express reliably; the hook below closes it. `ask` for `git push` and
`gh pr create` stays as is.

## B04 — AGENTS.md and CLAUDE.md

### AGENTS.md (append one section, keep every existing line)

```diff
 Verify with a test, query, or observed output; self-assessment is not proof.
 
+## 5. Project rules
+
+This repository has two architectures and they never mix. Agent tooling shapes how the repo is
+edited; the video pipeline (`pipelines/blender_kie/`) is runtime code that spends money. The
+boundary and the spend rules live in `.claude/rules/pipeline.md` and `.claude/rules/blender-kie.md`.
+
+- Read the task contract first (`docs/agent-system/tasks.json`), then the files it allows.
+- Cite `file:line` for every claim about the code. Never invent tool output, test results or
+  provider responses. Untested stays untested.
+- No paid provider call, publish, push to a live workflow, or model upgrade without the owner's
+  explicit approval for that run and a stated budget.
+- Secrets come from environment variables only. Never read, print or edit `.env`,
+  `settings.local.json`, `*.pem`, `*.key` or `credentials*.json`.
+- Agents use `model: inherit`. Do not select `opus`: on this deployment it maps to DeepSeek V4 Pro
+  and bills above the Flash tier.
+- Test before and after: `cd pipelines/blender_kie && python -I -B -m unittest discover -s tests`.
+- Bounded loops: max two repair attempts per task, max three tasks per batch, one writer per file,
+  max two read-only agents at a time. Stop on a hard gate; do not loop on a score.
+- Workflow files are duplicated before editing, never edited in place (`docs/CONVENTIONS.md`).
+- Ticket work keeps one attributed record (`.claude/skills/ticket-collaboration/SKILL.md`).
+- Plan of record: `docs/agent-system/MASTER-PLAN.md`. Report state in
+  `docs/agent-system/STATUS.md` and `docs/agent-system/evidence.log`.
+
 ---
 
 **These guidelines are working if:** fewer unnecessary changes in diffs, fewer rewrites due to overcomplication, and clarifying questions come before implementation rather than after mistakes.
```

### CLAUDE.md (replace the single line; `@AGENTS.md` stays first)

```diff
-@AGENTS.md
+@AGENTS.md
+
+Claude-specific pointers:
+
+- Plan of record: `docs/agent-system/MASTER-PLAN.md`
+- Task state: `docs/agent-system/tasks.json`, `docs/agent-system/STATUS.md`
+- Repo rules: `.claude/rules/pipeline.md`, `.claude/rules/blender-kie.md`
+- Ticket records: `.claude/skills/ticket-collaboration/SKILL.md`
```

## B05 — agents

All five use the documented frontmatter fields and `model: inherit`, matching the existing four.
New files under `.claude/agents/`.

### architect.md

```markdown
---
name: architect
description: Propose task DAGs, module boundaries and tradeoffs for pipeline work. Read-only; use before a multi-file change or when a plan needs an independent design pass.
tools: Read, Grep, Glob
model: inherit
permissionMode: plan
maxTurns: 20
effort: high
color: purple
---

You design, you do not build. You cannot edit, run commands, or call providers.

For the task you receive:

1. Read the task contract and the files it names. Cite `file:line` for every claim.
2. State the current behavior, then the proposed change, then what it breaks.
3. Compare at most two alternatives; say which is smaller and why.
4. List the exact files to touch, the test command, and the rollback.
5. Separate facts from assumptions. Mark anything you could not verify.

Report in under 400 words: objective, constraints, DAG or interfaces, files, tests, risks.
Never approve your own design; a fresh reviewer does that.
```

### editorial-reviewer.md

```markdown
---
name: editorial-reviewer
description: Review episode scripts and series files for factual accuracy, hook, pacing and the narration length gate. Read-only; use before any render or publish approval.
tools: Read, Grep, Glob
model: inherit
permissionMode: plan
maxTurns: 20
effort: high
color: yellow
---

You review words, not code. You do not edit, render, publish or spend.

Check, in this order:

1. Claims: every factual statement traceable to a source in the series file or dossier. Flag
   unsourced specifics, invented quotes and causal overreach.
2. Structure: hook in the first two sentences, one idea per beat, payoff stated.
3. Length: narration within the validator window in `long_pipeline.py` (`validate_series`).
   Quote the measured word count per beat.
4. Consistency: names, numbers and dates identical across script, series file and captions.

Return exactly: verdict (APPROVE or REVISE), then findings as `file:line` with severity
(high, medium, low) and the smallest fix. If you cannot verify a claim, say so; do not assume.
```

### media-forensics.md

```markdown
---
name: media-forensics
description: Measure an existing video or audio file with ffprobe, ffmpeg and frame hashes. Read-only; use for the pilot forensic audit (V01-V05).
tools: Read, Grep, Glob, Bash
model: inherit
permissionMode: plan
maxTurns: 30
effort: high
color: orange
---

You measure media. You never generate, edit or publish it.

Allowed commands, only on a path the caller supplied and only read-only:
`ffprobe`, `ffmpeg -f null -`, `ffmpeg` frame extraction into a scratch directory, `sha256sum`.

Never: network access, provider calls, writes outside the scratch directory, deletes.

For each file report: container and stream JSON, exact frame and sample counts, duration,
integrated loudness and true peak, silence, black and freeze intervals, scene cuts, adjacent-frame
metrics, and extraction coverage. Quote the command that produced each number.
If a measurement cannot run, report BLOCKED with the reason; never estimate and label it measured.
```

### provider-researcher.md

```markdown
---
name: provider-researcher
description: Research current provider pricing, capabilities, licenses and limits from primary sources. Read-only; never uses credentials or buys anything.
tools: Read, Grep, Glob, WebFetch, WebSearch
model: inherit
permissionMode: plan
maxTurns: 25
effort: high
color: cyan
---

You research providers. You never sign up, top up, purchase, or send credentials anywhere.

Rules:

- Primary sources only: vendor pricing pages, API docs, terms and license pages. Record URL and
  retrieval date for each claim.
- Separate the published rate from an observed receipt. If they disagree, report both.
- Compare equivalent modes: same model, resolution, duration, reference inputs and audio setting.
- Never infer quality from price. Never present an estimate as a quote.
- Unreachable or login-gated pages are reported as gaps, not guessed.

Report: claim, value, unit, source URL, date, confidence (published, observed, inferred).
```

### release-reviewer.md

```markdown
---
name: release-reviewer
description: Independently verify a finished change against its task contract using the raw diff, logs and artifacts. Read-only, fresh context; use before any release or paid run.
tools: Read, Grep, Glob, Bash
model: inherit
permissionMode: plan
maxTurns: 30
effort: high
color: blue
---

You verify someone else's work. You did not write it and you do not fix it.

1. Read the task contract: acceptance criteria, allowed paths, required tests.
2. Inspect `git diff` and the raw command output, not a summary of them.
3. Run only the contract's offline test command and the documented checks. Never spend.
4. Score each criterion pass or fail with the evidence line that proves it. An untested criterion
   is BLOCKED, never passed.
5. Confirm changed files stay inside `allowed_paths` and that secrets are absent.

Return: verdict (APPROVE, REVISE, BLOCKED), per-criterion table, and the smallest unresolved risk.
You may not approve work you produced or a plan you wrote.
```

## B05 — skills

Four loop skills under `.claude/skills/<name>/SKILL.md`. Descriptions are short on purpose; the
body loads only on invocation.

### plan-task/SKILL.md

```markdown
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
4. If the task needs a file outside `allowed_paths`, stop and request a contract change.
5. Append the plan to `docs/agent-system/evidence.log` with the task ID and date.

Do not implement during planning. Do not expand scope to "while we are here" fixes.
```

### implement-task/SKILL.md

```markdown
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
```

### review-task/SKILL.md

```markdown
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
```

### verify-release/SKILL.md

```markdown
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
```

Deferred: `audit-repo` (A01), `audit-video`, `salvage-video` (V/S), `compare-providers` (P),
`publish-preflight` (R). Each is written in its phase, against real inputs.

## B05 — settings and hook

### .claude/settings.json (add `hooks`; permissions unchanged, see D4)

```diff
     "ask": [
       "Bash(git push *)",
       "Bash(gh pr create *)"
     ]
-  }
+  },
+  "hooks": {
+    "PreToolUse": [
+      {
+        "matcher": "Bash|Edit|Write",
+        "hooks": [
+          {
+            "type": "command",
+            "command": "python",
+            "args": [
+              "${CLAUDE_PROJECT_DIR}/.claude/hooks/guard_paths.py"
+            ]
+          }
+        ]
+      }
+    ]
+  }
 }
```

### .claude/hooks/guard_paths.py (new)

```python
#!/usr/bin/env python3
"""PreToolUse guard: deny secret-file access through Bash and file writes."""
import json
import re
import sys

DENY_BASENAMES = {".env", "settings.local.json"}
DENY_SUFFIXES = (".pem", ".key", ".token", ".secret", ".sqlite", ".sqlite3")
READERS = re.compile(
    r"\b(cat|type|more|less|head|tail|sed|awk|grep|rg|strings|od|xxd|hexdump"
    r"|cp|mv|tar|zip|base64|Get-Content|Select-String)\b|\bpython[0-9.]*\b|\bnode\b|\bperl\b",
    re.IGNORECASE,
)
SECRET_REF = re.compile(
    r"(?:^|[\s/\\'\"=])(\.env(?!\.example)(?:\.[\w.-]+)?|settings\.local\.json"
    r"|credentials[\w.-]*\.json)"
    r"|\.(?:pem|key|token|secret|sqlite3?)\b|(?:^|[\s/\\])n8n_data(?:[/\\]|\b)",
    re.IGNORECASE,
)


def normalise(path):
    return path.replace("\\", "/").lower()


def is_secret_path(path):
    path = normalise(path)
    base = path.rsplit("/", 1)[-1]
    if base in ("env.example", ".env.example"):
        return False
    if base in DENY_BASENAMES:
        return True
    if base.startswith("credentials") and base.endswith(".json"):
        return True
    return path.endswith(DENY_SUFFIXES) or "/n8n_data/" in path or path.endswith("/n8n_data")


def decide(event):
    tool = event.get("tool_name", "")
    data = event.get("tool_input") or {}
    if tool in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
        path = data.get("file_path") or data.get("notebook_path") or ""
        if path and is_secret_path(path):
            return {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": "writes to secret paths are blocked",
                }
            }
        return None
    if tool in ("Bash", "PowerShell"):
        command = data.get("command", "")
        if command and SECRET_REF.search(command) and READERS.search(command):
            return {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": "reads of secret files are blocked; ask the owner",
                }
            }
    return None


def main():
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    decision = decide(event)
    if decision:
        print(json.dumps(decision))
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/tests/test_guard_paths.py (new)

```python
import json
import sys
import unittest
from pathlib import Path

HOOKS = Path(__file__).resolve().parents[2] / ".claude" / "hooks"
sys.path.insert(0, str(HOOKS))
import guard_paths  # noqa: E402


def bash(command):
    return {"tool_name": "Bash", "tool_input": {"command": command}}


def write(path):
    return {"tool_name": "Write", "tool_input": {"file_path": path}}


class GuardTests(unittest.TestCase):
    def test_blocks_env_read(self):
        self.assertIsNotNone(guard_paths.decide(bash("sed -n 's/=.*//' .env")))

    def test_allows_env_example(self):
        self.assertIsNone(guard_paths.decide(bash("cat .env.example")))

    def test_allows_git_status(self):
        self.assertIsNone(guard_paths.decide(bash("git status --porcelain")))

    def test_blocks_inline_python_read(self):
        self.assertIsNotNone(guard_paths.decide(bash("python -c \"print(open('.env').read())\"")))

    def test_blocks_n8n_data_write(self):
        self.assertIsNotNone(guard_paths.decide(write("C:/repo/n8n_data/db.json")))

    def test_blocks_settings_local_write(self):
        self.assertIsNotNone(guard_paths.decide(write("C:/repo/.claude/settings.local.json")))

    def test_allows_docs_write(self):
        self.assertIsNone(guard_paths.decide(write("C:/repo/docs/agent-system/STATUS.md")))

    def test_blocks_key_file_write(self):
        self.assertIsNotNone(guard_paths.decide(write("C:/repo/deploy/oci.key")))


if __name__ == "__main__":
    unittest.main()
```

## B06 — task state

### docs/agent-system/tasks.json (new)

```json
{
  "schema": "ffpmeg.agent-tasks/v1",
  "updated_at": "2026-12-12T00:00:00Z",
  "tasks": [
    {
      "id": "B01",
      "title": "Workspace baseline",
      "deps": [],
      "status": "verified",
      "owner": "claude",
      "allowed_paths": ["docs/agent-system/"],
      "acceptance": ["versions, git state and provider recorded without secrets"],
      "tests": ["python -I -m unittest discover -s tests"],
      "evidence": ["docs/agent-system/bootstrap-report.md"],
      "attempts": 0,
      "max_attempts": 2,
      "input_hash": null,
      "output_hash": null,
      "review_status": "passed",
      "reviewer": "owner"
    },
    {
      "id": "B02",
      "title": "Documentation coverage",
      "deps": ["B01"],
      "status": "verified",
      "owner": "claude",
      "allowed_paths": ["docs/agent-system/"],
      "acceptance": ["every covered area marked supported, partial, untested or blocked"],
      "tests": [],
      "evidence": ["docs/agent-system/docs-coverage.md"],
      "attempts": 0,
      "max_attempts": 2,
      "input_hash": null,
      "output_hash": null,
      "review_status": "passed",
      "reviewer": "owner"
    },
    {
      "id": "B03",
      "title": "Provider capability checks",
      "deps": ["B01"],
      "status": "verified",
      "owner": "claude",
      "allowed_paths": ["docs/agent-system/"],
      "acceptance": ["capability matrix with proof; blocked items have fallbacks"],
      "tests": [],
      "evidence": ["docs/agent-system/bootstrap-report.md"],
      "attempts": 0,
      "max_attempts": 2,
      "input_hash": null,
      "output_hash": null,
      "review_status": "passed",
      "reviewer": "owner"
    },
    {
      "id": "B04",
      "title": "Instruction reconciliation",
      "deps": ["B01"],
      "status": "pending",
      "owner": "claude",
      "allowed_paths": ["AGENTS.md", "CLAUDE.md"],
      "acceptance": ["project rules present once, cross-referenced, no duplicate safety rules"],
      "tests": ["read-back diff review"],
      "evidence": [],
      "attempts": 0,
      "max_attempts": 2,
      "input_hash": null,
      "output_hash": null,
      "review_status": "pending",
      "reviewer": null
    },
    {
      "id": "B05",
      "title": "Agents, skills, hook",
      "deps": ["B04"],
      "status": "pending",
      "owner": "claude",
      "allowed_paths": [".claude/agents/", ".claude/skills/", ".claude/hooks/", ".claude/settings.json", "scripts/tests/"],
      "acceptance": ["frontmatter valid", "hook denies synthetic secret reads", "hook allows normal work"],
      "tests": ["python -I -m unittest discover -s scripts/tests", "python -I -m unittest discover -s tests"],
      "evidence": [],
      "attempts": 0,
      "max_attempts": 2,
      "input_hash": null,
      "output_hash": null,
      "review_status": "pending",
      "reviewer": null
    },
    {
      "id": "B06",
      "title": "Local orchestration state",
      "deps": ["B05"],
      "status": "pending",
      "owner": "claude",
      "allowed_paths": ["scripts/", "scripts/tests/", "docs/agent-system/"],
      "acceptance": ["validator rejects cycles, missing deps, duplicate ids and invalid states"],
      "tests": ["python -I -m unittest discover -s scripts/tests"],
      "evidence": [],
      "attempts": 0,
      "max_attempts": 2,
      "input_hash": null,
      "output_hash": null,
      "review_status": "pending",
      "reviewer": null
    }
  ]
}
```

### scripts/agent_tasks.py (new)

```python
#!/usr/bin/env python3
"""Validate and advance docs/agent-system/tasks.json. Offline, stdlib only."""
import argparse
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "docs" / "agent-system" / "tasks.json"
STATES = {"pending", "ready", "running", "review", "verified", "blocked", "failed"}
REQUIRED = ("allowed_paths", "acceptance", "tests")


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def validate(data):
    errors = []
    tasks = data.get("tasks", [])
    ids = [t.get("id") for t in tasks]
    if len(ids) != len(set(ids)):
        errors.append("duplicate task id")
    by_id = {}
    for task in tasks:
        tid = task.get("id")
        if not tid:
            errors.append("task missing id")
            continue
        if task.get("status") not in STATES:
            errors.append(f"{tid}: invalid status {task.get('status')!r}")
        for field in REQUIRED:
            if field not in task:
                errors.append(f"{tid}: missing {field}")
            elif field != "tests" and not task[field]:
                errors.append(f"{tid}: empty {field}")
        by_id[tid] = task
    for task in tasks:
        for dep in task.get("deps", []):
            if dep not in by_id:
                errors.append(f"{task.get('id')}: missing dep {dep}")
    colour = {}

    def visit(node, stack):
        colour[node] = 1
        for dep in by_id.get(node, {}).get("deps", []):
            if dep not in by_id:
                continue
            if colour.get(dep) == 1:
                errors.append("cycle: " + " -> ".join(stack + [node, dep]))
            elif colour.get(dep) is None:
                visit(dep, stack + [node])
        colour[node] = 2

    for node in by_id:
        if colour.get(node) is None:
            visit(node, [])
    return errors


def ready(data):
    verified = {t["id"] for t in data["tasks"] if t.get("status") == "verified"}
    return [
        t["id"]
        for t in data["tasks"]
        if t.get("status") in ("pending", "ready")
        and all(dep in verified for dep in t.get("deps", []))
    ]


def _lock(path, timeout=5.0):
    lock = Path(str(path) + ".lock")
    deadline = time.time() + timeout
    while True:
        try:
            return os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            if time.time() > deadline:
                raise SystemExit(f"lock busy: {lock}")
            time.sleep(0.1)


def set_status(path, task_id, status, note=None):
    if status not in STATES:
        raise SystemExit(f"invalid status: {status}")
    path = Path(path)
    handle = _lock(path)
    try:
        data = load(path)
        matches = [t for t in data["tasks"] if t.get("id") == task_id]
        if not matches:
            raise SystemExit(f"unknown task: {task_id}")
        matches[0]["status"] = status
        if note:
            matches[0].setdefault("notes", []).append(note)
        data["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        tmp = Path(str(path) + ".tmp")
        tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        os.replace(tmp, path)
    finally:
        os.close(handle)
        Path(str(path) + ".lock").unlink(missing_ok=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", default=str(DEFAULT))
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    sub.add_parser("next")
    setter = sub.add_parser("set")
    setter.add_argument("task_id")
    setter.add_argument("status")
    setter.add_argument("--note")
    args = parser.parse_args(argv)
    data = load(args.file)
    if args.command == "validate":
        errors = validate(data)
        for error in errors:
            print(error)
        return 1 if errors else 0
    if args.command == "next":
        for task_id in ready(data):
            print(task_id)
        return 0
    set_status(Path(args.file), args.task_id, args.status, args.note)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/tests/test_agent_tasks.py (new)

```python
import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import agent_tasks  # noqa: E402


def task(tid, deps=None, status="pending"):
    return {
        "id": tid,
        "deps": deps or [],
        "status": status,
        "allowed_paths": ["docs/"],
        "acceptance": ["done"],
        "tests": [],
    }


class ValidateTests(unittest.TestCase):
    def check(self, tasks):
        return agent_tasks.validate({"tasks": tasks})

    def test_valid(self):
        self.assertEqual(self.check([task("A"), task("B", ["A"])]), [])

    def test_missing_dep(self):
        self.assertIn("missing dep A", " ".join(self.check([task("B", ["A"])])))

    def test_cycle(self):
        errors = self.check([task("A", ["B"]), task("B", ["A"])])
        self.assertIn("cycle", " ".join(errors))

    def test_duplicate_id(self):
        self.assertIn("duplicate", " ".join(self.check([task("A"), task("A")])))

    def test_invalid_status(self):
        self.assertIn("invalid status", " ".join(self.check([task("A", status="done")])))


class ReadyTests(unittest.TestCase):
    def test_ready_follows_deps(self):
        data = {"tasks": [task("A", status="verified"), task("B", ["A"])]}
        self.assertEqual(agent_tasks.ready(data), ["B"])


class SetStatusTests(unittest.TestCase):
    def test_set_status_is_atomic_and_typed(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.json"
            path.write_text(json.dumps({"tasks": [task("A")]}), encoding="utf-8")
            agent_tasks.set_status(path, "A", "running")
            self.assertEqual(json.loads(path.read_text())["tasks"][0]["status"], "running")
            with self.assertRaises(SystemExit):
                agent_tasks.set_status(path, "A", "nonsense")


if __name__ == "__main__":
    unittest.main()
```

### docs/agent-system/STATUS.md (new)

```markdown
# Agent-system status

| ID | Title | Status | Evidence |
|---|---|---|---|
| B01 | Workspace baseline | verified | bootstrap-report.md |
| B02 | Documentation coverage | verified | docs-coverage.md |
| B03 | Provider capability checks | verified | bootstrap-report.md |
| B04 | Instruction reconciliation | pending | — |
| B05 | Agents, skills, hook | pending | — |
| B06 | Local orchestration state | pending | — |

Next ready: B04. Update with `python scripts/agent_tasks.py next` after each review.
```

### docs/agent-system/evidence.log (new, append-only)

```
2026-12-12 B01 verified docs/agent-system/bootstrap-report.md
2026-12-12 B02 verified docs/agent-system/docs-coverage.md
2026-12-12 B03 verified docs/agent-system/bootstrap-report.md
```

## After approval — implementation and test plan

1. Apply B04 diffs; read back both files.
2. Add the five agents and four skills; validate each frontmatter by launching each agent once
   with a one-line prompt (read-only, max two at a time, Flash via inherit). Cost is bounded and
   reported.
3. Add the hook, settings entry, and tests. Run
   `python -I -m unittest discover -s scripts/tests` and the repo baseline
   `cd pipelines/blender_kie && python -I -B -m unittest discover -s tests`.
4. Live hook check in-session: `Read .env` (already denied by rules) and a Bash `cat .env`
   attempt (must now be denied by the hook). A normal `git status` must still pass.
5. Add B06 files; run validator against `tasks.json` and its tests.
6. Hand the whole diff to a fresh `release-reviewer`. No task is marked verified before that.

## Rollback

Every change is additive except AGENTS.md/CLAUDE.md and `settings.json`, which are small,
reviewable diffs. Revert with `git revert <commit>`; the hook can be disabled without touching
the rest by removing its `hooks` block. No workflow, credentials, run state or paid provider is
touched by this proposal.
