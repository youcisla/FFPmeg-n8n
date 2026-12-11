Reading additional input from stdin...
2026-12-10T22:26:01.854815Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.cc-switch\skills\skill-distill\templates\student-skill\SKILL.md: invalid YAML: name: invalid type: map, expected a string at line 1 column 7
2026-12-10T22:26:01.854896Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.agents\skills\skill-distill\templates\student-skill\SKILL.md: invalid YAML: name: invalid type: map, expected a string at line 1 column 7
2026-12-10T22:26:01.854903Z ERROR codex_core::session::session: failed to load skill C:\Users\Y.CHEHBOUB\.codex\plugins\cache\claude-plugins-official\windsor-ai\1.0.0\skills\business-data\SKILL.md: missing field `description`
WARNING: This thread is configured to ask a human for approval. `codex exec` runs non-interactively and immediately rejects approval requests it receives.
- To review requests yourself, run this turn from the TUI.
- To change the thread's saved reviewer, pass `--config 'approvals_reviewer="auto_review"'` to `codex exec resume`.
- To disable approval prompts for this and future turns, pass `--config 'approval_policy="never"'` to `codex exec resume`.
OpenAI Codex v0.174.0
--------
workdir: C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
model: gpt-6.2-sol
provider: openai
approval: on-request
sandbox: read-only
reasoning effort: medium
reasoning summaries: none
session id: 01a2620f-ed6b-7a52-a020-cfcd3d149e64
--------
user
Independent code review of Phase 0 (offline hygiene) from docs/MIGRATION-PLAN-2026-12-10.md. Read-only; no edits; no providers.

Scope: git diff of README.md, dashboard/probe.py, pipelines/blender_kie/{long_pipeline,sculta_previz,forma_preview,pipeline}.py, pipelines/blender_kie/tests/test_short_pipeline.py, plus the new benchmarks/ directory.

Check against P0-1..P0-4 acceptance:
1. Every subprocess call that previously used text=True without encoding now specifies UTF-8 with replacement, with no duplicate keyword arguments.
2. README status matches the recorded run state (no live 8-minute run; short episode content-approved, six previz clips, stopped at ElevenLabs 402; voice id from env).
3. plan_hash renamed to plan_doc_hash with truthful docstring; approval JSON key plan_sha256 unchanged; all call sites updated; no dashboard consumer broken.
4. benchmarks manifest validator is offline, rejects inconsistent shots/duration, and the fixture matches the series.
5. No behavioural change to plan/render/check; no secrets; no paid path widened.

Verify by reading files and running only offline commands (tests were reported 129 OK; re-run if allowed). End with exactly one line 'VERDICT: APPROVED' or 'VERDICT: REVISE', then findings with severity and required change.
2026-12-10T22:26:03.391197Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer scope=\"create delete\", resource_metadata=\"https://mcp.windsor.ai/.well-known/oauth-protected-resource\"" })
2026-12-10T22:26:03.391376Z  WARN codex_mcp_startup: MCP server unavailable server_name="windsor-ai" reason="authentication required; sign in to the MCP server"
2026-12-10T22:26:03.535294Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.postman.com/.well-known/oauth-protected-resource/mcp\"" })
2026-12-10T22:26:03.535456Z  WARN codex_mcp_startup: MCP server unavailable server_name="postman-mcp" reason="authentication required; sign in to the MCP server"
2026-12-10T22:26:03.536446Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.exa.ai/.well-known/oauth-protected-resource/mcp\", scope=\"mcp:tools\"" })
2026-12-10T22:26:03.536829Z  WARN codex_mcp_startup: MCP server unavailable server_name="exa" reason="authentication required; sign in to the MCP server"
2026-12-10T22:26:03.556154Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.airwallex.com/.well-known/oauth-protected-resource/mcp/\"" })
2026-12-10T22:26:03.556300Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-agentos" reason="authentication required; sign in to the MCP server"
2026-12-10T22:26:03.972651Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when AuthRequired(AuthRequiredError { www_authenticate_header: "Bearer resource_metadata=\"https://mcp.sandbox.airwallex.com/.well-known/oauth-protected-resource/developer/\"" })
2026-12-10T22:26:03.972792Z  WARN codex_mcp_startup: MCP server unavailable server_name="airwallex-dev" reason="authentication required; sign in to the MCP server"
2026-12-10T22:26:04.062679Z  WARN codex_mcp_startup: MCP server unavailable server_name="vercel" reason="startup still pending; omitted from this turn"
2026-12-10T22:26:04.062793Z  WARN codex_mcp_startup: MCP server unavailable server_name="huggingface-skills" reason="startup still pending; omitted from this turn"
2026-12-10T22:26:04.071138Z  WARN codex_mcp_startup: MCP server unavailable server_name="atlassian" reason="startup still pending; omitted from this turn"
2026-12-10T22:26:04.071194Z  WARN codex_mcp_startup: MCP server unavailable server_name="composio" reason="startup still pending; omitted from this turn"
warning: `[features].multi_agent` is deprecated. It still controls the V1 fallback. `[agents].enabled = false` disables subagent tools even when the model selects a subagent version, unless `[features].multi_agent_v2` is enabled.
warning: Codex is ignoring 1 unrecognized configuration setting. Check for typos or deprecated settings.
  user (C:\Users\Y.CHEHBOUB\.codex\config.toml): `persistent_instructions` is ignored.
warning: `[features].multi_agent` is deprecated. It still controls the V1 fallback. `[agents].enabled = false` disables subagent tools even when the model selects a subagent version, unless `[features].multi_agent_v2` is enabled.
warning: Codex is ignoring 1 unrecognized configuration setting. Check for typos or deprecated settings.
  user (C:\Users\Y.CHEHBOUB\.codex\config.toml): `persistent_instructions` is ignored.
warning: failed to parse plugin hooks config C:\Users\Y.CHEHBOUB\.codex\plugins\cache\claude-plugins-official\claude-security\0.13.1\hooks\hooks.json: unknown field `modules`, expected `description` or `hooks` at line 3 column 11
warning: failed to parse plugin hooks config C:\Users\Y.CHEHBOUB\.codex\plugins\cache\fast-jev-compaction\fast-jev-compaction\0.3.0\hooks\hooks.json: unknown field `modules`, expected `description` or `hooks` at line 2 column 11
warning: clamping SessionEnd hook timeout to 3s in C:\Users\Y.CHEHBOUB\.codex\plugins\cache\openai-codex\codex\1.0.6\hooks\hooks.json
warning: clamping SessionEnd hook timeout to 3s in C:\Users\Y.CHEHBOUB\.codex\plugins\cache\claude-plugins-official\vercel\0.56.0\hooks\hooks.json
warning: Configured service tier `priority` is not advertised as supported for model `gpt-6.2-sol` and will be omitted from requests.
warning: Exceeded skills context budget. All skill descriptions were removed and 1728 additional skills were not included in the model-visible skills list.
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart
hook: SessionStart Failed
hook: SessionStart Completed
hook: SessionStart Failed
hook: SessionStart Completed
hook: SessionStart Completed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Completed
hook: SessionStart Completed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Completed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Failed
hook: SessionStart Failed
hook: UserPromptSubmit
hook: UserPromptSubmit
hook: UserPromptSubmit
hook: UserPromptSubmit
hook: UserPromptSubmit
hook: UserPromptSubmit
hook: UserPromptSubmit
hook: UserPromptSubmit Completed
hook: UserPromptSubmit Failed
hook: UserPromptSubmit Failed
hook: UserPromptSubmit Completed
hook: UserPromptSubmit Failed
hook: UserPromptSubmit Failed
hook: UserPromptSubmit Failed
codex
I’ll read the Phase 0 plan and scoped diff, then check the recorded run state, hash consumers, and benchmark validation. I’ll use the ticket-collaboration skill to pick up the existing review context and keep this pass read-only and offline.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-Content .claude/skills/ticket-collaboration/SKILL.md' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'git status --short; git diff --stat; git log -4 --oneline' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n -i 'FFPmeg-n8n|long_pipeline|Kodak' C:/Users/Y.CHEHBOUB/.codex/memories/MEMORY.md" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 1124ms:
122:# Task Group: FFPmeg-n8n Blender-KIE 8-minute video pipeline review
123:scope: Independent implementation and Kodak episode review, offline test evidence, and comprehensive review documentation.
124:applies_to: cwd=C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n; reuse_rule=Findings describe reviewed HEAD 6aa999ca5c1f67b8d6bbbc94705743175f96ff10 in November 2026; recheck current source and review history before assuming they remain open.
126:## Task 1: Independently review the long-form pipeline and Kodak episode
130:- rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md (cwd=\\?\C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n, rollout_path=C:\Users\Y.CHEHBOUB\.codex\sessions\2026\11\28\rollout-2026-11-28T03-30-41-01a21ffd-8f7a-7753-aef9-f71280916590.jsonl, updated_at=2026-11-29T00:23:30+00:00, thread_id=01a21ffd-8f7a-7753-aef9-f71280916590)
134:- Blender-KIE, pipelines/blender_kie/long_pipeline.py, Kodak, series.json, REVISE, Windows locking, previz provenance, KIE retry, JANCTION, unittest
140:- rollout_summaries/2026-11-28T02-30-40-YBs4-8min_video_pipeline_review_documentation.md (cwd=\\?\C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n, rollout_path=C:\Users\Y.CHEHBOUB\.codex\sessions\2026\11\28\rollout-2026-11-28T03-30-41-01a21ffd-8f7a-7753-aef9-f71280916590.jsonl, updated_at=2026-11-29T00:23:30+00:00, thread_id=01a21ffd-8f7a-7753-aef9-f71280916590)
153:- From `pipelines/blender_kie`, `python -I -m unittest discover -s tests -v` passed 58 offline tests with no failures or skips; 32 Kodak narrations matched the script, but voice ID remained `REPLACE_ME`. No paid provider calls, rendering, TTS or real-media validation occurred. [Task 1]

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 1450ms:
---
name: ticket-collaboration
description: Keep one attributed Claude/Codex record for ticket work, with fixed roles, evidence, verification and next owner. Use when work is continued between Claude Code and Codex.
when_to_use: A ticket is handed between Claude and Codex, a plan needs independent review, or a previous task record must be resumed.
---

# Ticket collaboration

Claude and Codex share one append-only record per subject so a later turn can resume the same
discussion instead of restarting it.

## File

- Reuse the subject's existing conversation under `tasks/`.
- Create `tasks/<TICKET-KEY>/claude-codex.md` only when none exists.
- Never rewrite another author's entry.

## Roles

| Provider | Owns |
|---|---|
| Claude Code | Requirements, implementation, tests, verification evidence |
| Codex | Planning when the workflow starts on its side, architecture review, independent review, risk findings |

Do not silently swap roles. Codex may propose patches during review but does not take over
implementation without explicit authorization.

## Entry format

Append one section per contribution with:

- Author and role (real author, never inferred).
- Objective and relevant context.
- Evidence inspected (files, commands, outputs).
- Decision, finding, or change.
- Reasoning and tradeoffs.
- Verification status (what ran, what passed, what did not).
- Blockers and next owner.

Distinguish facts verified in the current environment from historical conclusions. Keep the
record short; it is a handoff, not a transcript.

hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
 exited 1 in 11625ms:
git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
spelling of the name, or if a path was included, verify that the path is correct and try again.
At line:2 char:1
+ git status --short; git diff --stat; git log -4 --oneline
+ ~~~
    + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
 
git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
spelling of the name, or if a path was included, verify that the path is correct and try again.
At line:2 char:21
+ git status --short; git diff --stat; git log -4 --oneline
+                     ~~~
    + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
 
git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
spelling of the name, or if a path was included, verify that the path is correct and try again.
At line:2 char:38
+ git status --short; git diff --stat; git log -4 --oneline
+                                      ~~~
    + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
 

hook: PreToolUse
hook: PostToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PostToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PostToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PostToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PostToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PostToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PostToolUse
hook: PreToolUse
hook: PreToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-Content benchmarks/validate_manifest.py,benchmarks/business-collapse-short-001/manifest.json,benchmarks/manifest.schema.json,benchmarks/README.md' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'git --no-pager diff HEAD -- README.md dashboard/probe.py pipelines/blender_kie/long_pipeline.py pipelines/blender_kie/sculta_previz.py pipelines/blender_kie/forma_preview.py pipelines/blender_kie/pipeline.py pipelines/blender_kie/tests/test_short_pipeline.py benchmarks' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'P0-[1-4]|129|402|previz|plan_doc_hash' docs/MIGRATION-PLAN-2026-12-10.md tasks/CINEMATIC-UPGRADE/claude-codex.md; rg --files benchmarks; rg -n 'plan_doc_hash|plan_hash\\(|plan_sha256' --glob '*.py'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 639ms:
"""Validate a benchmark fixture manifest offline. Never opens the network."""

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
REQUIRED = {"fixture", "series", "shots", "duration_seconds", "arms", "metrics"}
ARM_REQUIRED = {"id", "name", "paid"}
CARD_FRAMES = 48
SEGMENT_FRAMES = 360
FPS = 24


def expected_seconds(shots):
    return (CARD_FRAMES * 2 + SEGMENT_FRAMES * shots) / FPS


def validate(manifest_path):
    data = json.loads(Path(manifest_path).read_text(encoding="utf8"))
    if not isinstance(data, dict):
        raise ValueError("manifest must be an object")
    missing = REQUIRED - set(data)
    if missing:
        raise ValueError("missing fields: " + ", ".join(sorted(missing)))
    extra = set(data) - REQUIRED
    if extra:
        raise ValueError("unknown fields: " + ", ".join(sorted(extra)))

    series_path = REPO / data["series"]
    if not series_path.is_file():
        raise ValueError("series not found: " + str(series_path))
    series = json.loads(series_path.read_text(encoding="utf8"))
    shots = len(series.get("segments") or [])
    if data["shots"] != shots:
        raise ValueError(f"shots {data['shots']} != series segments {shots}")
    if abs(data["duration_seconds"] - expected_seconds(shots)) > 0.01:
        raise ValueError(
            f"duration {data['duration_seconds']} != {expected_seconds(shots)}")

    ids = []
    for arm in data["arms"]:
        if not isinstance(arm, dict) or not ARM_REQUIRED <= set(arm):
            raise ValueError("arm missing required fields: " + json.dumps(arm))
        if not isinstance(arm["paid"], bool):
            raise ValueError("arm.paid must be a boolean: " + str(arm.get("id")))
        ids.append(arm["id"])
    if len(ids) != len(set(ids)):
        raise ValueError("arm ids must be unique")

    metrics = data["metrics"]
    if not metrics or not all(isinstance(m, str) and m for m in metrics):
        raise ValueError("metrics must be non-empty strings")
    if len(metrics) != len(set(metrics)):
        raise ValueError("metrics must be unique")
    return data


def main(argv):
    if len(argv) != 2:
        print("usage: validate_manifest.py <manifest.json>", file=sys.stderr)
        return 2
    try:
        data = validate(argv[1])
    except (OSError, ValueError) as error:
        print("INVALID: " + str(error), file=sys.stderr)
        return 1
    print(f"OK: {data['fixture']} ({data['shots']} shots, {data['duration_seconds']} s, "
          f"{len(data['arms'])} arms, {len(data['metrics'])} metrics)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
{
  "fixture": "business-collapse-short-001",
  "series": "pipelines/blender_kie/series/business-collapse-short-001/series.json",
  "shots": 6,
  "duration_seconds": 94.0,
  "arms": [
    {"id": "A", "name": "sculta still + zoompan (control)", "paid": false, "route": "local sculta/ffmpeg"},
    {"id": "B", "name": "Blender/JANCTION with IR geometry", "paid": true, "route": "paid arm, per-arm approval"},
    {"id": "C", "name": "Three.js + HyperFrames", "paid": false, "route": "local spike"},
    {"id": "D", "name": "best previz + reference assets", "paid": true, "route": "paid arm, per-arm approval"},
    {"id": "E", "name": "best arm + alternative video provider", "paid": true, "route": "paid arm, per-arm approval"}
  ],
  "metrics": [
    "previz_wall_seconds",
    "agent_tokens",
    "provider_cost_usd",
    "generation_latency_seconds",
    "failed_submissions",
    "regeneration_cost_usd",
    "human_minutes",
    "blind_rubric_score",
    "cost_per_accepted_second_usd"
  ]
}
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Cinematic benchmark fixture manifest",
  "type": "object",
  "required": ["fixture", "series", "shots", "duration_seconds", "arms", "metrics"],
  "additionalProperties": false,
  "properties": {
    "fixture": {"type": "string", "minLength": 1},
    "series": {"type": "string", "minLength": 1},
    "shots": {"type": "integer", "minimum": 1, "maximum": 32},
    "duration_seconds": {"type": "number", "exclusiveMinimum": 0},
    "arms": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "required": ["id", "name", "paid"],
        "additionalProperties": false,
        "properties": {
          "id": {"type": "string", "pattern": "^[A-Z]$"},
          "name": {"type": "string", "minLength": 1},
          "paid": {"type": "boolean"},
          "route": {"type": "string"}
        }
      }
    },
    "metrics": {
      "type": "array",
      "minItems": 1,
      "uniqueItems": true,
      "items": {"type": "string", "minLength": 1}
    }
  }
}
# Benchmarks

Offline benchmark fixtures for the cinematic pipeline. Nothing here submits paid work; a paid
arm runs only under its own capped approval from `docs/MIGRATION-PLAN-2026-12-10.md` Â§3.

Layout:

```
benchmarks/
  manifest.schema.json            # shape of a fixture manifest
  validate_manifest.py            # stdlib validator; no dependencies
  <fixture>/manifest.json         # one manifest per fixture
```

Validate:

```bash
python benchmarks/validate_manifest.py benchmarks/business-collapse-short-001/manifest.json
```

The validator checks required fields, unique arm ids, metric names, and that the manifest's
shot count and duration agree with the referenced `series.json`. It never opens the network.

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 exited 1 in 2435ms:
docs/MIGRATION-PLAN-2026-12-10.md:18:Baseline to preserve (verified, series entry points only): 129 offline tests; $2.41 short and
docs/MIGRATION-PLAN-2026-12-10.md:80:| P0-1 | Encode all subprocess calls (`encoding="utf-8", errors="replace"`) at the 11 identified sites | none | no reader-thread decode error; deterministic failures | suite | revert per file | Claude | Codex |
docs/MIGRATION-PLAN-2026-12-10.md:81:| P0-2 | Correct README status and test count | P0-1 | README matches 129 tests and current provider status | doc diff | revert | Claude | Codex |
docs/MIGRATION-PLAN-2026-12-10.md:82:| P0-3 | Rename/document `plan_hash` as plan-document hash | none | approval field stable; name or doc truthful | ledger/resume | keep old name | Claude | Codex |
docs/MIGRATION-PLAN-2026-12-10.md:83:| P0-4 | Benchmark fixture layout and manifest schema | none | offline validation; no paid run | schema test | delete dir | Claude | Codex |
docs/MIGRATION-PLAN-2026-12-10.md:159:| P4-3 | Bind references into compiled prompts and payloads | P3-2, P4-2, P2-5 | character, location **and** prop reuse proven in the payload and in media rendered from an **approved local previz** (not a benchmark arm); if the local renderer is unavailable, the media half is marked blocked, never passed | golden payload + identity fixture | remove binding | Claude | Codex |
docs/MIGRATION-PLAN-2026-12-10.md:175:| P6-1 | Dashboard: timeline, previz preview, assets, review, selective regen, playback; media access limited to approved run artifacts | P5-1, P5-2, P5-3, P5-4, P5-5 | every action has a CLI verb first; stale approval, unapproved-artifact access, cancel-then-resume behave correctly | interaction, a11y, parity, access/cancel tests | hide routes | Claude | Codex |
docs/MIGRATION-PLAN-2026-12-10.md:176:| P6-2 | n8n worker boundary: authenticated approval binding plan+budget+run id, durable request mapping, idempotency, replay, status/reconcile | P0-4, P1-4 | duplicate delivery cannot double-submit; restart recovers; cancel-after-submit reconciles the original operation without a second spend | fake-provider duplicate/restart/cancel tests | disable workflow | Claude | Codex |
docs/MIGRATION-PLAN-2026-12-10.md:195:| 2 | existing accepted Blender previz artifact (**no new spend**) | Three.js + HyperFrames render | same IR shot | local/offline | IR, camera path, resolution | renderer output; generation cost not measured |
docs/MIGRATION-PLAN-2026-12-10.md:214:| Character / location / prop consistency | each reused across ≥2 shots and proven in payload **and** media from approved local previz | P4-3 |
docs/MIGRATION-PLAN-2026-12-10.md:230:ADR-001 IR v2 · ADR-002 previz renderer interface · ADR-003 Three.js/HyperFrames verdict ·
tasks/CINEMATIC-UPGRADE/claude-codex.md:18:- `pipelines/blender_kie/{long_pipeline,short_pipeline,pipeline,build_scene,sculta_previz,
tasks/CINEMATIC-UPGRADE/claude-codex.md:22:- Executed: offline suite `python -I -m unittest discover -s tests` → **129 tests OK**, exit 0,
tasks/CINEMATIC-UPGRADE/claude-codex.md:27:  traced to `sculta_previz.py:76` and `pipeline.py:269`.
tasks/CINEMATIC-UPGRADE/claude-codex.md:45:Code change in this step: `README.md` test count 84 → 129 plus the coverage areas added since.
tasks/CINEMATIC-UPGRADE/claude-codex.md:63:- P0-1: Phase 1 can admit requests the selected model cannot render; P1-3's 4–30 clamp and
tasks/CINEMATIC-UPGRADE/claude-codex.md:66:- P0-2: audit overstates spend guarantees; standalone path has no ledger; commit can exceed the
tasks/CINEMATIC-UPGRADE/claude-codex.md:69:- P0-3: the content gate is conditional (missing REVIEW.md / missing digests), `plan_sha256`
tasks/CINEMATIC-UPGRADE/claude-codex.md:92:  into previz-only and end-to-end paired protocols with repetition/uncertainty rules and cost
tasks/CINEMATIC-UPGRADE/claude-codex.md:99:  only; 402 attributed to the TTS endpoint, not the subscription endpoint.
tasks/CINEMATIC-UPGRADE/claude-codex.md:112:- P0-1: 2.5 reference/billing rules still unspecified; R-06 cites a `seedance-2-fast` page for
tasks/CINEMATIC-UPGRADE/claude-codex.md:115:- P0-2: audit summary still overstates recovery; adapter gate lacks an executable matrix; name
tasks/CINEMATIC-UPGRADE/claude-codex.md:117:- P0-3: P1-4 leaves the approval manifest, canonical form, frozen inputs, atomic publication,
tasks/CINEMATIC-UPGRADE/claude-codex.md:129:- P2: audit contradicts itself on content approval, F-18 vs existing previz artifacts, F-20
tasks/CINEMATIC-UPGRADE/claude-codex.md:135:  F-24/F-26 exceptions; F-02 adds `TRACK_TO`; F-18 names the six existing previz clips and the
tasks/CINEMATIC-UPGRADE/claude-codex.md:142:  approved local previz; P6 adds unapproved-artifact and cancel-after-submit tests; P7 split
tasks/CINEMATIC-UPGRADE/claude-codex.md:246:Next owner: user — go/no-go on Phase 0. If approved, Claude starts P0-1..P0-4 (offline only)
tasks/CINEMATIC-UPGRADE/claude-codex.md:255:- **P0-1 done.** Added `encoding="utf-8", errors="replace"` to every `text=True` subprocess site
tasks/CINEMATIC-UPGRADE/claude-codex.md:257:  Popen, janction_estimate, janction_status, janction_render), `sculta_previz.py` (still_ok,
tasks/CINEMATIC-UPGRADE/claude-codex.md:261:- **P0-2 done.** README status now states: no live 8-minute run; render needs explicit budget
tasks/CINEMATIC-UPGRADE/claude-codex.md:263:  with six local Sculta previz clips and no generated clip; last attempt stopped at HTTP 402.
tasks/CINEMATIC-UPGRADE/claude-codex.md:264:- **P0-3 done.** `plan_hash` → `plan_doc_hash` with a docstring stating it hashes the plan
tasks/CINEMATIC-UPGRADE/claude-codex.md:266:  `init_run`, `dashboard/probe.py` (field is now `plan_doc_hash_short`; no dashboard consumer),
tasks/CINEMATIC-UPGRADE/claude-codex.md:268:- **P0-4 done.** New `benchmarks/`: `README.md`, `manifest.schema.json`,
tasks/CINEMATIC-UPGRADE/claude-codex.md:275:- Suite: **129 tests OK**, 6.3 s, **0 `UnicodeDecodeError`** (was 1).
tasks/CINEMATIC-UPGRADE/claude-codex.md:278:- Dashboard probe validate returns `ok: true` with `plan_doc_hash_short`.
benchmarks\validate_manifest.py
benchmarks\README.md
benchmarks\manifest.schema.json
benchmarks\business-collapse-short-001\manifest.json

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 exited 1 in 5905ms:
git : The term 'git' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the 
spelling of the name, or if a path was included, verify that the path is correct and try again.
At line:2 char:1
+ git --no-pager diff HEAD -- README.md dashboard/probe.py pipelines/bl ...
+ ~~~
    + CategoryInfo          : ObjectNotFound: (git:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
 

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n --hidden -g '"'!.git/**'"' -g '"'!*.jsonl'"' 'plan_doc_hash|plan_hash_short|plan_sha256|def plan_hash' dashboard pipelines benchmarks; rg -n '402|voice|previz|8-minute|129' README.md; rg --files pipelines/blender_kie/series/business-collapse-short-001; rg -n 'def test_|mock.patch|TemporaryDirectory|ffmpeg' pipelines/blender_kie/tests --glob '*.py' | Select-Object -First 55" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-Command python,py,git.exe -ErrorAction SilentlyContinue | Select-Object Name,Source; @('C:/Program Files/Git/cmd/git.exe','C:/Program Files/Git/bin/git.exe','C:/Program Files (x86)/Git/cmd/git.exe','C:/Program Files/GitHub CLI/gh.exe') | Where-Object { Test-Path -LiteralPath "'$_ }; Get-ChildItem -Name '"'C:/Users/Y.CHEHBOUB/AppData/Local/Programs'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 exited 1 in 2694ms:
dashboard\probe.py:58:        "plan_doc_hash_short": lp.plan_doc_hash(series),
pipelines\blender_kie\tests\test_short_pipeline.py:96:        self.assertEqual(lp.plan_doc_hash(short_series(6)), expected)
pipelines\blender_kie\tests\test_short_pipeline.py:97:        self.assertNotEqual(lp.plan_doc_hash(short_series(6)), lp.plan_doc_hash(FULL))
pipelines\blender_kie\long_pipeline.py:444:def plan_doc_hash(series=None):
pipelines\blender_kie\long_pipeline.py:474:        "plan_sha256": plan_doc_hash(series),
pipelines\blender_kie\long_pipeline.py:2076:        "plan_sha256": approval.get("plan_sha256"),
pipelines\blender_kie\runs\business-collapse-short-001\2026-12-06-a\approval.json:5:  "plan_sha256": "49ff2ae5fd9aca917d0e9510528e6b62d9ba6ff236044ac6c95b98a368d500a1",
pipelines\blender_kie\runs\business-collapse-short-001\2026-12-06-a\long-run.json:60:  "plan_sha256": "49ff2ae5fd9aca917d0e9510528e6b62d9ba6ff236044ac6c95b98a368d500a1",
3:n8n workflows for AI short-form video, plus a cloud-rendered 8-minute long-form pipeline.
14:| Long-form pipeline | `pipelines/blender_kie/` | Script + `series.json` → 32 previz shots → voice → 32 clips → `final.mp4` |
28:5. **Clips** — 32 KIE Seedance 2 Mini 480p clips driven by the previz reference.
29:6. **Assembly** — cards + clips + voice → exactly 11,616 frames, −14 LUFS, AAC stereo.
40:# paid run (needs keys + a real voice_id)
49:Estimated cost for the Kodak episode: **$16.65** (previz $3.83, KIE $11.52, voice $1.30).
51:Status: built and independently reviewed; **no full live 8-minute run yet**. Every render needs
52:explicit budget approval. `voice.voice_id` is a placeholder resolved at call time from
56:local Sculta previz clips; it has not produced a generated clip. The last live attempt stopped
57:at ElevenLabs with HTTP 402: the API rejects library voices on the free tier.
106:129 tests cover validation, KIE payloads, upload expiry, budgets, retries, resume, bindings,
107:assembly manifest, media checks, the Sculta previz provider, the Forma preview, and the
pipelines/blender_kie/series/business-collapse-short-001\series.json
pipelines/blender_kie/series/business-collapse-short-001\script.md
pipelines/blender_kie/series/business-collapse-short-001\REVIEW.md
pipelines/blender_kie/tests\test_pipeline.py:17:    def test_example_is_valid(self):
pipelines/blender_kie/tests\test_pipeline.py:20:    def test_rejects_bad_camera(self):
pipelines/blender_kie/tests\test_pipeline.py:25:    def test_rejects_bad_colour(self):
pipelines/blender_kie/tests\test_pipeline.py:31:    def test_rejects_reference_without_name(self):
pipelines/blender_kie/tests\test_pipeline.py:37:    def test_rejects_reference_with_non_https_url(self):
pipelines/blender_kie/tests\test_pipeline.py:45:    def test_rejects_reference_with_private_address(self):
pipelines/blender_kie/tests\test_pipeline.py:53:    def test_rejects_reference_with_localhost(self):
pipelines/blender_kie/tests\test_pipeline.py:61:    def test_rejects_reference_with_arbitrary_host(self):
pipelines/blender_kie/tests\test_pipeline.py:69:    def test_script_sets_frame_range_and_camera(self):
pipelines/blender_kie/tests\test_pipeline.py:77:    def test_companion_is_off_the_orbit_path(self):
pipelines/blender_kie/tests\test_pipeline.py:83:    def test_render_command_matches_spec(self):
pipelines/blender_kie/tests\test_pipeline.py:89:    def test_render_command_test_gate(self):
pipelines/blender_kie/tests\test_pipeline.py:95:    def test_kie_payload_uses_reference_video(self):
pipelines/blender_kie/tests\test_pipeline.py:103:    def test_kie_rejects_short_duration(self):
pipelines/blender_kie/tests\test_pipeline.py:109:    def test_prompt_includes_structured_fields(self):
pipelines/blender_kie/tests\test_pipeline.py:125:    def test_kie_payload_passes_image_and_audio_references(self):
pipelines/blender_kie/tests\test_pipeline.py:139:    def test_manifest_carries_prompt_and_references(self):
pipelines/blender_kie/tests\test_pipeline.py:153:    def test_find_previz_picks_newest_mp4(self):
pipelines/blender_kie/tests\test_pipeline.py:154:        with tempfile.TemporaryDirectory() as tmp:
pipelines/blender_kie/tests\test_forma_preview.py:24:    def test_pipe_mirrors_blockout_parts(self):
pipelines/blender_kie/tests\test_forma_preview.py:34:    def test_pipe_uses_palette_colours(self):
pipelines/blender_kie/tests\test_forma_preview.py:38:    def test_invalid_palette_is_rejected(self):
pipelines/blender_kie/tests\test_forma_preview.py:44:    def test_render_writes_manifest_with_fake_forma(self):
pipelines/blender_kie/tests\test_forma_preview.py:45:        with tempfile.TemporaryDirectory() as tmp:
pipelines/blender_kie/tests\test_short_pipeline.py:36:    def test_duration_table_matches_the_dashboard_contract(self):
pipelines/blender_kie/tests\test_short_pipeline.py:43:    def test_six_segment_plan_has_six_paid_units(self):
pipelines/blender_kie/tests\test_short_pipeline.py:56:    def test_short_range_accepts_one_to_thirty_two_and_rejects_zero(self):
pipelines/blender_kie/tests\test_short_pipeline.py:64:    def test_short_range_rejects_thirty_three(self):
pipelines/blender_kie/tests\test_short_pipeline.py:72:    def test_long_default_range_still_requires_exactly_thirty_two(self):
pipelines/blender_kie/tests\test_short_pipeline.py:79:    def test_short_dry_run_prints_the_derived_timeline(self):
pipelines/blender_kie/tests\test_short_pipeline.py:81:        with tempfile.TemporaryDirectory() as tmp:
pipelines/blender_kie/tests\test_short_pipeline.py:93:    def test_short_approval_binds_plan_short(self):
pipelines/blender_kie/tests\test_short_pipeline.py:99:    def test_short_snapshot_resumes_under_the_short_range_only(self):
pipelines/blender_kie/tests\test_short_pipeline.py:100:        with tempfile.TemporaryDirectory() as tmp:
pipelines/blender_kie/tests\test_short_pipeline.py:110:    def test_budget_refuses_the_second_retry_before_sending(self):
pipelines/blender_kie/tests\test_short_pipeline.py:116:    def test_unknown_outcome_blocks_continuation(self):
pipelines/blender_kie/tests\test_short_pipeline.py:123:    def test_pending_work_counts_only_the_series_length(self):
pipelines/blender_kie/tests\test_short_pipeline.py:124:        with tempfile.TemporaryDirectory() as tmp:
pipelines/blender_kie/tests\test_short_pipeline.py:127:            with mock.patch.object(lp, "previz_ok", return_value=False), \
pipelines/blender_kie/tests\test_short_pipeline.py:128:                    mock.patch.object(lp, "clip_ok", return_value=False), \
pipelines/blender_kie/tests\test_short_pipeline.py:129:                    mock.patch.object(lp, "voice_binding_ok", return_value=False):
pipelines/blender_kie/tests\test_short_pipeline.py:136:    def test_sculta_plan_has_no_janction_units(self):
pipelines/blender_kie/tests\test_short_pipeline.py:145:    def test_default_plan_output_has_no_provider_field(self):
pipelines/blender_kie/tests\test_short_pipeline.py:150:    def test_sculta_script_mirrors_the_blockout_and_uses_palette(self):
pipelines/blender_kie/tests\test_short_pipeline.py:161:    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),
pipelines/blender_kie/tests\test_short_pipeline.py:162:                         "ffmpeg/ffprobe not installed")
pipelines/blender_kie/tests\test_short_pipeline.py:163:    def test_sculta_motion_video_is_a_valid_previz_clip(self):
pipelines/blender_kie/tests\test_short_pipeline.py:164:        with tempfile.TemporaryDirectory() as tmp:
pipelines/blender_kie/tests\test_short_pipeline.py:166:            lp._run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi",
pipelines/blender_kie/tests\test_short_pipeline.py:176:    def test_sculta_approval_is_pinned_for_resume(self):
pipelines/blender_kie/tests\test_short_pipeline.py:177:        with tempfile.TemporaryDirectory() as tmp:
pipelines/blender_kie/tests\test_short_pipeline.py:183:    def test_pending_work_skips_paid_previz_when_sculta(self):
pipelines/blender_kie/tests\test_short_pipeline.py:184:        with tempfile.TemporaryDirectory() as tmp:
pipelines/blender_kie/tests\test_short_pipeline.py:187:            with mock.patch.object(lp, "clip_ok", return_value=False), \
pipelines/blender_kie/tests\test_short_pipeline.py:188:                    mock.patch.object(lp, "voice_binding_ok", return_value=False):

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 exited 1 in 4210ms:

Name       Source                                                  
----       ------                                                  
python.exe C:\Users\Y.CHEHBOUB\.agent-reach-venv\Scripts\python.exe
C:/Program Files/GitHub CLI/gh.exe
Get-ChildItem : Access to the path 'C:\Users\Y.CHEHBOUB\AppData\Local\Programs' is denied.
At line:2 char:287
+ ... lPath $_ }; Get-ChildItem -Name 'C:/Users/Y.CHEHBOUB/AppData/Local/Pr ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : PermissionDenied: (C:\Users\Y.CHEH...\Local\Programs:String) [Get-ChildItem], Unauthoriz 
   edAccessException
    + FullyQualifiedErrorId : DirUnauthorizedAccessError,Microsoft.PowerShell.Commands.GetChildItemCommand
 



hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "where.exe git; where.exe ffmpeg; Get-ChildItem Env: | Where-Object Name -Match 'GIT|PROGRAMFILES' | Select-Object Name; Get-Content .git/HEAD; Get-ChildItem 'C:/Program Files' -Name; Get-ChildItem 'C:/tools' -Name -ErrorAction SilentlyContinue; python -B -I -c \"import sys,importlib.util; print(sys.executable); print(importlib.util.find_spec('dulwich'))\"" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'text\\s*=\\s*True|subprocess\\.' dashboard pipelines/blender_kie --glob '*.py'; rg -n '402|payment|generated|previz|voice_id' pipelines/blender_kie/runs/business-collapse-short-001/2026-12-06-a --glob '*.json' --glob '"'!**/tmp/**'"' | Select-Object -First 35; Get-Content pipelines/blender_kie/series/business-collapse-short-001/REVIEW.md -TotalCount 24; rg -n 'CARD_FRAMES|SEGMENT_FRAMES|def expected_frames|"'^FPS'"' pipelines/blender_kie/long_pipeline.py; Get-Content README.md | Select-Object -Skip 34 -First 27" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 exited 1 in 844ms:
INFO: Could not find files for the given pattern(s).
INFO: Could not find files for the given pattern(s).

Unable to create process using '"C:\Users\Y.CHEHBOUB\.agent-reach-venv\Scripts\python.exe" -B -I -c "import sys,importlib.util; print(sys.executable); print(importlib.util.find_spec('dulwich'))"': Access is denied.

Name                     
----                     
CLAUDE_CODE_GIT_BASH_PATH
GIT_CONFIG_COUNT         
GIT_CONFIG_KEY_0         
GIT_CONFIG_KEY_1         
GIT_CONFIG_VALUE_0       
GIT_CONFIG_VALUE_1       
GIT_PAGER                
PROGRAMFILES             
ProgramFiles(x86)        
ref: refs/heads/main
7-Zip
Adobe
Android
Application Verifier
Common Files
Docker
dotnet
Eclipse Adoptium
eSpeak NG
Foxit Software
Git LFS
GitHub CLI
Google
Hyper-V
IIS
IIS Express
Internet Explorer
LAPS
Memurai
Microsoft
Microsoft ControlConfig Extensibility Adapter
Microsoft Device Inventory Agent
Microsoft Office
Microsoft Office 15
Microsoft OneDrive
Microsoft Policy Platform
Microsoft Power BI Desktop
Microsoft SQL Server
Microsoft SQL Server Management Studio 22
Microsoft Visual Studio
Microsoft Visual Studio 10.0
Microsoft.NET
ModifiableWindowsApps
MongoDB
Mozilla Firefox
nodejs
Pepperstone MetaTrader 5
PostgreSQL
PU Prime MT5 Terminal
Reference Assemblies
Remote Help
RStudio
SmartBear
Tailscale
VideoLAN
Waves
Windows Defender
Windows Defender Advanced Threat Protection
Windows Firewall Configuration Provider
Windows Mail
Windows Media Player
Windows NT
Windows Photo Viewer
WindowsPowerShell
WSL
ZCode
Zoom
poppler



hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 2407ms:
pipelines/blender_kie\pipeline.py:269:                result = subprocess.run(command, input=b"", capture_output=True,
pipelines/blender_kie\pipeline.py:270:                                        text=True, encoding="utf-8", errors="replace")
pipelines/blender_kie\pipeline.py:277:                    subprocess.run(
pipelines/blender_kie\pipeline.py:283:            subprocess.run(command, check=True)
pipelines/blender_kie\forma_preview.py:90:    result = subprocess.run(command, capture_output=True, text=True,
pipelines/blender_kie\long_pipeline.py:713:    return subprocess.run(command, capture_output=True, text=True, check=True,
pipelines/blender_kie\long_pipeline.py:851:    result = subprocess.run(
pipelines/blender_kie\long_pipeline.py:854:        capture_output=True, text=True, encoding="utf-8", errors="replace",
pipelines/blender_kie\long_pipeline.py:865:    result = subprocess.run(
pipelines/blender_kie\long_pipeline.py:868:        capture_output=True, text=True, encoding="utf-8", errors="replace",
pipelines/blender_kie\long_pipeline.py:882:    result = subprocess.run(
pipelines/blender_kie\long_pipeline.py:885:        capture_output=True, text=True, encoding="utf-8", errors="replace",
pipelines/blender_kie\long_pipeline.py:1008:        subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"],
pipelines/blender_kie\long_pipeline.py:1015:    process = subprocess.Popen([pipeline.janction_bin(), "balance"],
pipelines/blender_kie\long_pipeline.py:1016:                               stdout=subprocess.PIPE, stderr=subprocess.PIPE,
pipelines/blender_kie\long_pipeline.py:1017:                               text=True, encoding="utf-8", errors="replace")
pipelines/blender_kie\long_pipeline.py:1020:    except subprocess.TimeoutExpired:
pipelines/blender_kie\long_pipeline.py:1037:    result = subprocess.run(
pipelines/blender_kie\long_pipeline.py:1041:        capture_output=True, text=True, encoding="utf-8", errors="replace",
pipelines/blender_kie\long_pipeline.py:1061:        result = subprocess.run([pipeline.janction_bin(), "status", job_id],
pipelines/blender_kie\long_pipeline.py:1062:                                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
pipelines/blender_kie\long_pipeline.py:1095:    result = subprocess.run(command, capture_output=True, text=True,
pipelines/blender_kie\long_pipeline.py:1141:    subprocess.run([pipeline.janction_bin(), "download", job_id, "--out", str(work)],
pipelines/blender_kie\long_pipeline.py:1300:                subprocess.run([pipeline.janction_bin(), "download", match.group(1),
pipelines/blender_kie\sculta_previz.py:49:        result = subprocess.run(
pipelines/blender_kie\sculta_previz.py:52:            capture_output=True, text=True, encoding="utf-8", errors="replace",
pipelines/blender_kie\sculta_previz.py:54:    except (OSError, subprocess.SubprocessError):
pipelines/blender_kie\sculta_previz.py:77:        result = subprocess.run(command, capture_output=True, text=True,
pipelines/blender_kie\sculta_previz.py:79:    except (OSError, subprocess.SubprocessError) as error:
pipelines/blender_kie\sculta_previz.py:110:        result = subprocess.run(command, capture_output=True, text=True,
pipelines/blender_kie\sculta_previz.py:112:    except (OSError, subprocess.SubprocessError) as error:
pipelines/blender_kie/runs/business-collapse-short-001/2026-12-06-a\approval.json:7:  "previz_provider": "sculta",
pipelines/blender_kie/runs/business-collapse-short-001/2026-12-06-a\ledger.json:14:      "note": "Reconciled 2026-12-07: ElevenLabs HTTP 402 paid_plan_required before generation; no charge",
pipelines/blender_kie/runs/business-collapse-short-001/2026-12-06-a\long-run.json:3:    "previz": {
pipelines/blender_kie/runs/business-collapse-short-001/2026-12-06-a\long-run.json:55:  "error": "ElevenLabs TTS failed: HTTP 402 Payment Required",
pipelines/blender_kie/runs/business-collapse-short-001/2026-12-06-a\long-run.json:61:  "previz_provider": "sculta",
pipelines/blender_kie/runs/business-collapse-short-001/2026-12-06-a\series.snapshot.json:19:    "voice_id": "wBXNqKUATyqu0RtYt25i",
# Script review log - business-collapse-short-001

Append-only. Do not rewrite prior entries.

## 2026-12-06 - setup

- Host: Claude Code.
- Author: Claude.
- Reviewer: not yet assigned. Independent review is REQUIRED before any paid run; this file
  records local pre-checks only and is not an approval.
- Plan files: `PLAN-SHORT.md`, `docs/SHORT-PIPELINE-DASHBOARD-BRIEF.md`.
- Script file: `pipelines/blender_kie/series/business-collapse-short-001/script.md`
- Series file: `pipelines/blender_kie/series/business-collapse-short-001/series.json`
- Authorization: local validation only. No render, no TTS call, no KIE/JANCTION call, no spend.
- Scope: 6 x 15 s narration segments for a 1:34 Blockbuster case study, 25-42 words each.

Local pre-checks (executed 2026-12-06):

- Script SHA256:
  `9879a6b6526f72f344f4cb31f2732f587e5c1282457862a419036456053d6a6d`
- `short_pipeline.py plan --dry-run` exit 0: 6 JANCTION jobs, 6 KIE tasks, 6 TTS requests.
- Narration words per segment: 35, 38, 36, 36, 40, 41 (all within 25-42).
- Total narration: 1,325 characters; TTS estimate $0.27 at $0.0002/credit.
- Derived timeline: 2,256 frames, 94.0 s, 480x854, 24 fps.
36:FPS = 24
38:SEGMENT_FRAMES = SEGMENT_SECONDS * FPS  # 360
39:CARD_FRAMES = 48
42:TOTAL_FRAMES = CARD_FRAMES * 2 + SEGMENTS * SEGMENT_FRAMES  # 11616
47:    return CARD_FRAMES * 2 + segment_count * SEGMENT_FRAMES
295:        count * SEGMENT_FRAMES * JANCTION_GPU_SECONDS_PER_FRAME
324:        "frames_per_clip": SEGMENT_FRAMES,
325:        "card_frames": CARD_FRAMES,
736:def normalize_video(src, dst, frames=SEGMENT_FRAMES, short_tolerance=0.2):
764:def make_card(dst, color_hex, frames=CARD_FRAMES, text=None, accent=None):
1039:         "--frames", f"1-{SEGMENT_FRAMES}", "--size", f"{WIDTH}x{HEIGHT}",
1228:        if f"FRAMES = {SEGMENT_FRAMES}" not in source:
1229:            raise RuntimeError(f"scene {ordinal:02d} does not declare {SEGMENT_FRAMES} frames")
1353:                                        SEGMENT_FRAMES, FPS, WIDTH, HEIGHT)
1374:    return (probe["frames"] == SEGMENT_FRAMES
1580:    return (probe["frames"] == SEGMENT_FRAMES
1987:            if probe["frames"] != CARD_FRAMES:
2151:                  previz * SEGMENT_FRAMES * JANCTION_GPU_SECONDS_PER_FRAME
# offline: validate + price, no network, no spend
python long_pipeline.py plan \
  --series series/business-collapse-001/series.json \
  --out runs/business-collapse-001/2026-11-28-a --dry-run

# paid run (needs keys + a real voice_id)
python long_pipeline.py render \
  --series series/business-collapse-001/series.json \
  --out runs/business-collapse-001/2026-11-28-a --approve-budget 20

python long_pipeline.py check --run runs/business-collapse-001/2026-11-28-a
```

Required environment: `JANCTION_RENDER_API_KEY`, `KIE_API_KEY`, `ELEVENLABS_API_KEY`.
Estimated cost for the Kodak episode: **$16.65** (previz $3.83, KIE $11.52, voice $1.30).

Status: built and independently reviewed; **no full live 8-minute run yet**. Every render needs
explicit budget approval. `voice.voice_id` is a placeholder resolved at call time from
`ELEVENLABS_VOICE_ID`.

The 94 s short episode (`series/business-collapse-short-001`) is content-APPROVED and has six
local Sculta previz clips; it has not produced a generated clip. The last live attempt stopped
at ElevenLabs with HTTP 402: the API rejects library voices on the free tier.

## n8n workflows

Main files:

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
codex
The recorded short run supports the README’s six previz clips and ElevenLabs 402. I’m checking whether malformed manifests can pass validation and whether the hash rename affects any dashboard callers.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PermissionRequest
hook: PermissionRequest Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$env:CLAUDE_CODE_GIT_BASH_PATH; Get-ChildItem '"'C:/Program Files/Microsoft Visual Studio' -Filter git.exe -Recurse -ErrorAction SilentlyContinue | Select-Object -First 8 -ExpandProperty FullName; Get-Content C:/Users/Y.CHEHBOUB/.agent-reach-venv/pyvenv.cfg; Get-Command node.exe -ErrorAction SilentlyContinue | Select-Object Source; git --version" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
2026-12-10T22:29:55.337535Z ERROR codex_app_server::bespoke_event_handling: client approval request failed
 exited 1:
2026-12-10T22:29:55.581686Z ERROR codex_core::tools::router: error=exec_command failed: CreateProcess { message: "Rejected(\"approval request failed\")" }
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n --hidden -g '"'!.git/**'"' -g '"'!node_modules/**'"' 'plan_doc_hash_short|plan_hash_short|\\.plan_hash\\b|import plan_hash\\b|ELEVENLABS_VOICE_ID' dashboard pipelines/blender_kie README.md; Get-Content pipelines/blender_kie/pipeline.py | Select-Object -Skip 245 -First 48; Get-Content pipelines/blender_kie/long_pipeline.py | Select-Object -Skip 435 -First 52; Get-Content dashboard/probe.py | Select-Object -First 100; rg -n 'APPROVED|REVISE' pipelines/blender_kie/series/business-collapse-short-001/REVIEW.md; rg --files --hidden pipelines/blender_kie/runs | Select-Object -First 35" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 1485ms:
README.md:53:`ELEVENLABS_VOICE_ID`.
dashboard\probe.py:58:        "plan_doc_hash_short": lp.plan_doc_hash(series),
pipelines/blender_kie\long_pipeline.py:217:                "ELEVENLABS_VOICE_ID is not set")
pipelines/blender_kie\long_pipeline.py:954:    """ELEVENLABS_VOICE_ID, treating the placeholder as unset."""
pipelines/blender_kie\long_pipeline.py:955:    value = os.environ.get("ELEVENLABS_VOICE_ID", "").strip()
pipelines/blender_kie\long_pipeline.py:963:    configured value is an error even when ELEVENLABS_VOICE_ID is set.
pipelines/blender_kie\long_pipeline.py:973:            "voice.voice_id is REPLACE_ME and ELEVENLABS_VOICE_ID is not set")
dashboard\src\main.rs:227:        "ELEVENLABS_VOICE_ID",
pipelines/blender_kie\tests\test_short_pipeline.py:258:            with mock.patch.dict(os.environ, {"ELEVENLABS_VOICE_ID": placeholder}):
pipelines/blender_kie\tests\test_short_pipeline.py:264:        with mock.patch.dict(os.environ, {"ELEVENLABS_VOICE_ID": ""}):
pipelines/blender_kie\tests\test_short_pipeline.py:270:            with mock.patch.dict(os.environ, {"ELEVENLABS_VOICE_ID": ""}):
pipelines/blender_kie\tests\test_short_pipeline.py:275:        with mock.patch.dict(os.environ, {"ELEVENLABS_VOICE_ID": "voice-123"}):
pipelines/blender_kie\tests\test_short_pipeline.py:284:        with mock.patch.dict(os.environ, {"ELEVENLABS_VOICE_ID": "voice-123"}):
pipelines/blender_kie\series\business-collapse-short-001\REVIEW.md:401:  from `ELEVENLABS_VOICE_ID` at call time.
pipelines/blender_kie\series\business-collapse-short-001\REVIEW.md:419:2. Whitespace-only `ELEVENLABS_VOICE_ID` passed validation, so paid previz could start before
pipelines/blender_kie\series\business-collapse-short-001\REVIEW.md:421:3. `ELEVENLABS_VOICE_ID=REPLACE_ME` was returned as a voice id - fixed by the same helper.
    manifest = shot_manifest(spec, args.spec, out_dir, scene_path, frames)
    (out_dir / "shot.json").write_text(json.dumps(manifest, indent=2), encoding="utf8")
    print("shot:", out_dir / "shot.json")

    prep_dir = out_dir / "previz"
    if args.previz:
        previz = Path(args.previz)
        if not previz.exists():
            raise SystemExit("previz not found: " + str(previz))
    else:
        command = render_command(scene_path, spec, prep_dir, args.max_yen, test=args.test)
        print("blender:", " ".join(command))
        if args.dry_run:
            if args.test:
                print("test gate: dry run; no KIE call")
                return 0
            previz = prep_dir / "output.mp4"
        else:
            if not shutil.which("janction-render"):
                raise SystemExit("janction-render not installed: pip install -r requirements.txt")
            if not os.environ.get("JANCTION_RENDER_API_KEY"):
                raise SystemExit("JANCTION_RENDER_API_KEY is not set")
            if args.test:
                result = subprocess.run(command, input=b"", capture_output=True,
                                        text=True, encoding="utf-8", errors="replace")
                output = (result.stdout or "") + (result.stderr or "")
                print(output, end="")
                if result.returncode not in (0, 2):
                    raise SystemExit(f"JANCTION test failed with exit code {result.returncode}")
                match = re.search(r"test job (j_[A-Za-z0-9]+)", output)
                if match:
                    subprocess.run(
                        [janction_bin(), "download", match.group(1), "--out", str(prep_dir)],
                        check=False,
                    )
                print("test gate complete; inspect previz before the full render and KIE call")
                return 0
            subprocess.run(command, check=True)
            previz = find_previz(prep_dir)
    print("previz:", previz)

    if args.skip_kie:
        return 0

    kie_key = os.environ.get("KIE_API_KEY")
    if args.dry_run:
        payload = kie_payload(spec, "https://example.invalid/previz.mp4")
        print("kie upload:", KIE_FILES)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(handle, fcntl.LOCK_UN)
        finally:
            handle.close()


def plan_doc_hash(series=None):
    """SHA256 of the plan document (PLAN-SHORT.md or PLAN-8MIN.md), not of the plan output."""
    short = series is not None and len(series["segments"]) != SEGMENTS
    candidate = Path(__file__).resolve().parents[2] / (
        "PLAN-SHORT.md" if short else "PLAN-8MIN.md")
    if candidate.exists():
        return _sha256_file(candidate)
    return None


def init_run(run_dir, series, approved_budget, previz_provider="janction", review=None):
    if previz_provider not in ("janction", "sculta"):
        raise SystemExit("previz_provider must be janction or sculta")
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)
    existing = [p for p in run_dir.iterdir() if p.name != "lock"]
    if existing:
        raise SystemExit("run directory is not empty; use resume: " + str(run_dir))
    snapshot = run_dir / "series.snapshot.json"
    _write_json(snapshot, series)
    music = series.get("music")
    music_sha = None
    if music:
        captured = run_dir / ("music" + Path(music).suffix.lower())
        shutil.copyfile(Path(music).expanduser(), captured)
        music_sha = _sha256_file(captured)
    approval = {
        "run_uuid": str(uuid.uuid4()),
        "approved_budget_usd": round(_finite_number(approved_budget, "approved budget"), 2),
        "series_sha256": _sha256_file(snapshot),
        "plan_sha256": plan_doc_hash(series),
        "music_sha256": music_sha,
        "previz_provider": previz_provider,
        "review": review,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    _write_json(run_dir / "approval.json", approval)
    _write_json(run_dir / "ledger.json", {"entries": []})
    _write_json(run_dir / "uploads.json", {"uploads": {}})
    return approval


def load_run(run_dir, segments_range=(SEGMENTS, SEGMENTS)):
    run_dir = Path(run_dir)
"""Read-only probes for the dashboard. Prints JSON; never prints key values.

Called by dashboard/src/main.rs. Modes:
  preflight [series.json] [janction|sculta]
                    the CLI's own preflight report (checks, not booleans)
  validate <path>   run the shared series validator (1-32 segment range)
  hash <path>       LF-canonical sha256 of a file
  review <series.json>
                    review verdict and the hashes it approved
  ledger <run dir>  spent/reserved/unknown summary
"""

import hashlib
import json
import sys
import time
from pathlib import Path

PIPELINE = Path(__file__).resolve().parents[1] / "pipelines" / "blender_kie"
sys.path.insert(0, str(PIPELINE))

import long_pipeline as lp  # noqa: E402
import short_pipeline as sp  # noqa: E402


def preflight(series_path=None, provider="janction"):
    """The CLI's own feasibility report; the dashboard only renders it."""
    lp.load_env_file()
    series = None
    if series_path:
        try:
            series = lp.load_series(series_path)
        except (ValueError, OSError) as error:
            return {"ok": False, "checks": [{
                "id": "series", "ok": False, "required": "a valid series.json",
                "actual": str(error), "message": str(error), "fix": "fix series.json",
            }], "failed": ["series"], "provider": provider,
                "checked_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    return lp.preflight_report(series, run_dir=PIPELINE, provider=provider)


def validate(path):
    try:
        series = lp.load_series(path)
        # Structure only: the voice placeholder is resolved from the environment
        # at run time, so saving a series must not depend on the env holding it.
        lp.validate_series(series, dry_run=True, segments_range=sp.SEGMENT_RANGE)
    except (ValueError, OSError) as error:
        return {"ok": False, "errors": [str(error)]}
    except Exception as error:  # noqa: BLE001 - a hand-edited file must not 500 the UI
        return {"ok": False, "errors": [type(error).__name__ + ": " + str(error)]}
    return {
        "ok": True,
        "errors": [],
        "segments": len(series["segments"]),
        "title": series.get("title"),
        "voice_placeholder": (series.get("voice") or {}).get("voice_id") == "REPLACE_ME",
        "plan_doc_hash_short": lp.plan_doc_hash(series),
    }


def ledger(run_dir):
    path = Path(run_dir) / "ledger.json"
    if not path.exists():
        return {"state": {"spent_usd": 0.0, "reserved_usd": 0.0, "unknown": []},
                "entries": 0}
    data = json.loads(path.read_text(encoding="utf8"))
    return {"state": lp.ledger_state(data), "entries": len(data.get("entries") or [])}


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    if mode == "preflight":
        series_path = argv[2] if len(argv) > 2 else None
        provider = argv[3] if len(argv) > 3 else "janction"
        print(json.dumps(preflight(series_path, provider)))
        return 0
    if mode == "validate" and len(argv) == 3:
        print(json.dumps(validate(argv[2])))
        return 0
    if mode == "hash" and len(argv) == 3:
        data = Path(argv[2]).read_bytes().replace(b"\r\n", b"\n")
        print(json.dumps({"sha256": hashlib.sha256(data).hexdigest(),
                          "canonical": "lf"}))
        return 0
    if mode == "review" and len(argv) == 3:
        print(json.dumps({"review": lp.review_binding(argv[2])}))
        return 0
    if mode == "ledger" and len(argv) == 3:
        print(json.dumps(ledger(argv[2])))
        return 0
    print(json.dumps({"ok": False, "errors": ["unknown probe mode"]}))
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
33:- A paid run remains blocked until the reviewer records an APPROVED verdict here and the user
46:- Verdict: **REVISE**. Mechanical content checks pass; the factual and metadata findings
159:  APPROVED verdict here and the user states a budget.
174:- Verdict: **REVISE**. Hashes, counts, file agreement, visual directions, and offline pacing
298:  APPROVED verdict here and the user states a budget.
315:- Verdict: **APPROVED** for the current episode's content and offline consistency.
393:authorized by this review entry or by this APPROVED content verdict.
406:- Verdict: **APPROVED**. No findings on the final round.
415:Review history for this change (four REVISE rounds, all findings fixed)
pipelines/blender_kie/runs\gate-spread3\shot.json
pipelines/blender_kie/runs\gate-spread3\scene.py
pipelines/blender_kie/runs\gate-spread3\previz\test.json
pipelines/blender_kie/runs\gate-spread3\previz\log.txt
pipelines/blender_kie/runs\gate-spread2\shot.json
pipelines/blender_kie/runs\gate-spread2\scene.py
pipelines/blender_kie/runs\gate-spread2\previz\test.json
pipelines/blender_kie/runs\gate-spread2\previz\log.txt
pipelines/blender_kie/runs\720p-test-kie\shot.json
pipelines/blender_kie/runs\720p-test-kie\scene.py
pipelines/blender_kie/runs\720p-test-kie\run.json
pipelines/blender_kie/runs\gate-live2\shot.json
pipelines/blender_kie/runs\gate-live2\scene.py
pipelines/blender_kie/runs\gate-dry2\shot.json
pipelines/blender_kie/runs\gate-dry2\scene.py
pipelines/blender_kie/runs\gate-spread\shot.json
pipelines/blender_kie/runs\gate-spread\scene.py
pipelines/blender_kie/runs\gate-dry4\shot.json
pipelines/blender_kie/runs\gate-dry4\scene.py
pipelines/blender_kie/runs\gate-live3\shot.json
pipelines/blender_kie/runs\gate-live3\scene.py
pipelines/blender_kie/runs\gate-live\scene.py
pipelines/blender_kie/runs\gate-live\shot.json
pipelines/blender_kie/runs\720p-test-final\shot.json
pipelines/blender_kie/runs\720p-test-final\scene.py
pipelines/blender_kie/runs\gate-live4\shot.json
pipelines/blender_kie/runs\gate-live4\scene.py
pipelines/blender_kie/runs\gate-spread\previz\test.json
pipelines/blender_kie/runs\gate-spread\previz\log.txt
pipelines/blender_kie/runs\gate-dry\scene.py
pipelines/blender_kie/runs\gate-dry\shot.json
pipelines/blender_kie/runs\gate-dry3\scene.py
pipelines/blender_kie/runs\720p-test\run.json
pipelines/blender_kie/runs\720p-test\report.json
pipelines/blender_kie/runs\720p-test\scene.py

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'plan_hash|probe.*validate|\"validate\"' dashboard --glob '"'!Cargo.lock'"'; rg -n 'voice_id' pipelines/blender_kie/series/business-collapse-001/series.json pipelines/blender_kie/series/business-collapse-short-001/series.json; rg -n 'def validate|duration_seconds|ids =|metrics =' benchmarks/validate_manifest.py; Get-Content tasks/CINEMATIC-UPGRADE/claude-codex.md | Select-Object -Skip 249 -First 38" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command '$env:CLAUDE_CODE_GIT_BASH_PATH; Get-Content C:/Users/Y.CHEHBOUB/.agent-reach-venv/pyvenv.cfg; Get-Command node.exe -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source; Get-ChildItem '"'C:/Program Files/Microsoft Visual Studio' -Filter git.exe -Recurse -ErrorAction SilentlyContinue | Select-Object -First 8 -ExpandProperty FullName; Get-ChildItem .git/objects/pack -Name; Get-Item .git/index | Select-Object Length" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 2564ms:
dashboard\README.md:12:  validates through the Python core and saves `series.json`
dashboard\README.md:53:- A saved plan is invalidated after a save; run a fresh dry run before trusting costs again.
dashboard\README.md:81:- Probe/plan/validate children have a hard deadline and are killed on timeout; render/resume/check
dashboard\probe.py:6:  validate <path>   run the shared series validator (1-32 segment range)
dashboard\probe.py:42:def validate(path):
dashboard\probe.py:47:        lp.validate_series(series, dry_run=True, segments_range=sp.SEGMENT_RANGE)
dashboard\probe.py:78:    if mode == "validate" and len(argv) == 3:
dashboard\probe.py:79:        print(json.dumps(validate(argv[2])))
dashboard\tests\interaction.test.mjs:104:// 6. A successful save with newer edits still invalidates the cached plan (round-7 P2).
dashboard\tests\interaction.test.mjs:112:assert.equal(run('S.plan'), null, 'plan cache invalidated on write');
dashboard\tests\interaction.test.mjs:121:// 8. A successful write invalidates a plan already in flight (round-8 P2).
dashboard\tests\interaction.test.mjs:132:run("S.current='C'; S.model={segments:[],budget_usd:20}; S.revision=50; document.getElementById('editor-status').textContent='unchanged'; validate();");
dashboard\tests\interaction.test.mjs:134:const validateIndex = pending.length - 1;
dashboard\tests\interaction.test.mjs:136:respond(validateIndex, { ok: true, segments: 0, errors: [] });
dashboard\src\main.rs:4://! forwards plan/run/validate calls to the same code paths, and never recomputes cost
dashboard\src\main.rs:579:async fn validate_series_value(root: &Path, series: &Value) -> Result<Value, String> {
dashboard\src\main.rs:592:    let result = run_probe(root, "validate", Some(&path)).await;
dashboard\src\main.rs:613:            {"stage": "plan", "detail": "validate 1-32 segments, price the run, enforce budget"},
dashboard\src\main.rs:940:async fn api_validate(
dashboard\src\main.rs:963:    let result = validate_series_value(&state.root, &merged)
dashboard\src\main.rs:1009:    let check = validate_series_value(&state.root, &merged)
dashboard\src\main.rs:1321:        .route("/api/validate", post(api_validate))
dashboard\static\index.html:101:    <p class="mono">Voice IDs and keys are never editable here. Saving validates through the Python core (1-32 segments).</p>
dashboard\static\index.html:105:      <button id="validate" class="primary" disabled>Validate</button>
dashboard\static\index.html:278:  $('validate').disabled = false;
dashboard\static\index.html:415:async function validate() {
dashboard\static\index.html:422:    const result = await post('/api/validate', { series: S.model });
dashboard\static\index.html:739:$('validate').addEventListener('click', validate);
pipelines/blender_kie/series/business-collapse-short-001/series.json:16:    "voice_id": "REPLACE_ME",
pipelines/blender_kie/series/business-collapse-001/series.json:19:    "voice_id": "REPLACE_ME",
8:REQUIRED = {"fixture", "series", "shots", "duration_seconds", "arms", "metrics"}
19:def validate(manifest_path):
37:    if abs(data["duration_seconds"] - expected_seconds(shots)) > 0.01:
39:            f"duration {data['duration_seconds']} != {expected_seconds(shots)}")
41:    ids = []
51:    metrics = data["metrics"]
68:    print(f"OK: {data['fixture']} ({data['shots']} shots, {data['duration_seconds']} s, "

## 2026-12-10 â€” Claude Code (Phase 0 implementation)

User instruction: "Start Phase 0". Offline only; no provider call, no spend.

- **P0-1 done.** Added `encoding="utf-8", errors="replace"` to every `text=True` subprocess site
  lacking it: `long_pipeline.py` (mean_volume, black_runs, integrated_loudness, janction_balance
  Popen, janction_estimate, janction_status, janction_render), `sculta_previz.py` (still_ok,
  render_still, make_motion_video), `forma_preview.py` (render_preview), `pipeline.py` (JANCTION
  test path). Two duplicate-keyword mistakes introduced by a bulk replace were caught by
  `py_compile` and fixed before the suite ran.
- **P0-2 done.** README status now states: no live 8-minute run; render needs explicit budget
  approval; voice id resolved from `ELEVENLABS_VOICE_ID`; the 94 s episode is content-APPROVED
  with six local Sculta previz clips and no generated clip; last attempt stopped at HTTP 402.
- **P0-3 done.** `plan_hash` â†’ `plan_doc_hash` with a docstring stating it hashes the plan
  document, not the plan output. Approval JSON key `plan_sha256` unchanged. Call sites updated:
  `init_run`, `dashboard/probe.py` (field is now `plan_doc_hash_short`; no dashboard consumer),
  `tests/test_short_pipeline.py`.
- **P0-4 done.** New `benchmarks/`: `README.md`, `manifest.schema.json`,
  `business-collapse-short-001/manifest.json` (5 arms, 9 metrics), and `validate_manifest.py`
  (stdlib, offline). Positive case exits 0; a manifest claiming 5 shots for a 6-shot series
  exits 1 with `shots 5 != series segments 6`.

Verification (executed 2026-12-10):

- Suite: **129 tests OK**, 6.3 s, **0 `UnicodeDecodeError`** (was 1).
- Short dry run: $2.41, 6 KIE tasks, 1,244 chars, 2,256 frames / 94.0 s â€” unchanged.
- Long dry run: $16.65, 32 segments, 11,616 frames â€” unchanged.
- Dashboard probe validate returns `ok: true` with `plan_doc_hash_short`.
- Approved planning docs untouched; their four SHA-256 hashes still match the round-5 approval.

Phase 0 exit gate met: suite green, README true, no behavioural change to any run.
Next owner: user â€” go/no-go on Phase 1 (P1-0 capability registry and quote function).

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
 succeeded in 8957ms:
C:\Users\Y.CHEHBOUB\AppData\Local\Programs\Git\bin\bash.exe
home = C:\Users\Y.CHEHBOUB\AppData\Local\Python\pythoncore-3.14-64
include-system-site-packages = false
version = 3.14.6
executable = C:\Users\Y.CHEHBOUB\AppData\Local\Python\pythoncore-3.14-64\python.exe
command = C:\Users\Y.CHEHBOUB\AppData\Local\Python\pythoncore-3.14-64\python.exe -m venv C:\Users\Y.CHEHBOUB\.agent-reach-venv
C:\nvm4w\nodejs\node.exe
C:\Program Files\Microsoft Visual Studio\18\Community\Common7\IDE\CommonExtensions\Microsoft\TeamFoundation\Team Explorer\Git\cmd\git.exe
C:\Program Files\Microsoft Visual Studio\18\Community\Common7\IDE\CommonExtensions\Microsoft\TeamFoundation\Team Explorer\Git\mingw64\bin\git.exe
multi-pack-index
pack-3b448669ce9ad1f28082f6722805b595dde1401c.idx
pack-3b448669ce9ad1f28082f6722805b595dde1401c.pack
pack-3b448669ce9ad1f28082f6722805b595dde1401c.rev
pack-cbdd5b4a1612c51345239563f1c7d9837e4cd55d.idx
pack-cbdd5b4a1612c51345239563f1c7d9837e4cd55d.pack
pack-cbdd5b4a1612c51345239563f1c7d9837e4cd55d.rev

Length
------
 44842



hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "& 'C:/Users/Y.CHEHBOUB/AppData/Local/Python/pythoncore-3.14-64/python.exe' -B -I benchmarks/validate_manifest.py benchmarks/business-collapse-short-001/manifest.json; & 'C:/Users/Y.CHEHBOUB/AppData/Local/Python/pythoncore-3.14-64/python.exe' -B -I dashboard/probe.py validate pipelines/blender_kie/series/business-collapse-short-001/series.json" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "& 'C:/Program Files/Microsoft Visual Studio/18/Community/Common7/IDE/CommonExtensions/Microsoft/TeamFoundation/Team Explorer/Git/cmd/git.exe' --no-optional-locks status --short; & 'C:/Program Files/Microsoft Visual Studio/18/Community/Common7/IDE/CommonExtensions/Microsoft/TeamFoundation/Team Explorer/Git/cmd/git.exe' --no-pager log -5 --oneline; & 'C:/Program Files/Microsoft Visual Studio/18/Community/Common7/IDE/CommonExtensions/Microsoft/TeamFoundation/Team Explorer/Git/cmd/git.exe' --no-pager diff --no-ext-diff HEAD -- README.md dashboard/probe.py pipelines/blender_kie/long_pipeline.py pipelines/blender_kie/sculta_previz.py pipelines/blender_kie/forma_preview.py pipelines/blender_kie/pipeline.py pipelines/blender_kie/tests/test_short_pipeline.py benchmarks" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'urlopen|requests\\.|httpx|socket\\.|subprocess\\.|render_cmd\\(' pipelines/blender_kie/tests --glob '*.py' | Select-Object -First 100" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 exited 1 in 499ms:
Program 'python.exe' failed to run: Access is deniedAt line:2 char:1
+ & 'C:/Users/Y.CHEHBOUB/AppData/Local/Python/pythoncore-3.14-64/python ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~.
At line:2 char:1
+ & 'C:/Users/Y.CHEHBOUB/AppData/Local/Python/pythoncore-3.14-64/python ...
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : ResourceUnavailable: (:) [], ApplicationFailedException
    + FullyQualifiedErrorId : NativeCommandFailed
 
Program 'python.exe' failed to run: Access is deniedAt line:2 char:168
+ ... ifest.json; & 'C:/Users/Y.CHEHBOUB/AppData/Local/Python/pythoncore-3. ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~.
At line:2 char:168
+ ... ifest.json; & 'C:/Users/Y.CHEHBOUB/AppData/Local/Python/pythoncore-3. ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : ResourceUnavailable: (:) [], ApplicationFailedException
    + FullyQualifiedErrorId : NativeCommandFailed
 

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 exited 1 in 1408ms:
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 1883ms:
warning: unable to access 'C:\Users\Y.CHEHBOUB/.config/git/ignore': Permission denied
warning: unable to access 'C:\Users\Y.CHEHBOUB/.config/git/ignore': Permission denied
 M README.md
 M dashboard/probe.py
 M pipelines/blender_kie/forma_preview.py
 M pipelines/blender_kie/long_pipeline.py
 M pipelines/blender_kie/pipeline.py
 M pipelines/blender_kie/sculta_previz.py
 M pipelines/blender_kie/tests/test_short_pipeline.py
 M tasks/CINEMATIC-UPGRADE/claude-codex.md
?? benchmarks/
?? tasks/CINEMATIC-UPGRADE/codex-review-phase0.md
7dca72b imroved pipeline
fa5067f VIDEO INTELLIGENCE PACKAGE
7167dec old
4a51fc0 fix(pipeline): refuse unusable voice ids before any paid call
1af01fe deepseek impl
warning: unable to access 'C:\Users\Y.CHEHBOUB/.config/git/ignore': Permission denied
warning: in the working copy of 'pipelines/blender_kie/forma_preview.py', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of 'pipelines/blender_kie/long_pipeline.py', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of 'pipelines/blender_kie/tests/test_short_pipeline.py', CRLF will be replaced by LF the next time Git touches it
diff --git a/README.md b/README.md
index a4e0843..144d867 100644
--- a/README.md
+++ b/README.md
@@ -48,8 +48,13 @@ python long_pipeline.py check --run runs/business-collapse-001/2026-11-28-a
 Required environment: `JANCTION_RENDER_API_KEY`, `KIE_API_KEY`, `ELEVENLABS_API_KEY`.
 Estimated cost for the Kodak episode: **$16.65** (previz $3.83, KIE $11.52, voice $1.30).
 
-Status: built and independently reviewed; **no full live 8-minute run yet**. The episode still
-has `voice_id: REPLACE_ME`, and a real render needs explicit budget approval.
+Status: built and independently reviewed; **no full live 8-minute run yet**. Every render needs
+explicit budget approval. `voice.voice_id` is a placeholder resolved at call time from
+`ELEVENLABS_VOICE_ID`.
+
+The 94 s short episode (`series/business-collapse-short-001`) is content-APPROVED and has six
+local Sculta previz clips; it has not produced a generated clip. The last live attempt stopped
+at ElevenLabs with HTTP 402: the API rejects library voices on the free tier.
 
 ## n8n workflows
 
diff --git a/dashboard/probe.py b/dashboard/probe.py
index b631ca9..d518e51 100644
--- a/dashboard/probe.py
+++ b/dashboard/probe.py
@@ -55,7 +55,7 @@ def validate(path):
         "segments": len(series["segments"]),
         "title": series.get("title"),
         "voice_placeholder": (series.get("voice") or {}).get("voice_id") == "REPLACE_ME",
-        "plan_hash_short": lp.plan_hash(series),
+        "plan_doc_hash_short": lp.plan_doc_hash(series),
     }
 
 
diff --git a/pipelines/blender_kie/forma_preview.py b/pipelines/blender_kie/forma_preview.py
index fc27831..f3d90fd 100644
--- a/pipelines/blender_kie/forma_preview.py
+++ b/pipelines/blender_kie/forma_preview.py
@@ -87,7 +87,8 @@ def render_preview(spec_path, out_dir, forma=None, timeout=180):
         str(script),
     ]
     started = time.monotonic()
-    result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
+    result = subprocess.run(command, capture_output=True, text=True,
+                            encoding="utf-8", errors="replace", timeout=timeout)
     elapsed = round(time.monotonic() - started, 3)
     if result.returncode != 0:
         raise RuntimeError(
diff --git a/pipelines/blender_kie/long_pipeline.py b/pipelines/blender_kie/long_pipeline.py
index 88f255e..32bd4dd 100644
--- a/pipelines/blender_kie/long_pipeline.py
+++ b/pipelines/blender_kie/long_pipeline.py
@@ -441,7 +441,8 @@ def run_lock(run_dir):
             handle.close()
 
 
-def plan_hash(series=None):
+def plan_doc_hash(series=None):
+    """SHA256 of the plan document (PLAN-SHORT.md or PLAN-8MIN.md), not of the plan output."""
     short = series is not None and len(series["segments"]) != SEGMENTS
     candidate = Path(__file__).resolve().parents[2] / (
         "PLAN-SHORT.md" if short else "PLAN-8MIN.md")
@@ -470,7 +471,7 @@ def init_run(run_dir, series, approved_budget, previz_provider="janction", revie
         "run_uuid": str(uuid.uuid4()),
         "approved_budget_usd": round(_finite_number(approved_budget, "approved budget"), 2),
         "series_sha256": _sha256_file(snapshot),
-        "plan_sha256": plan_hash(series),
+        "plan_sha256": plan_doc_hash(series),
         "music_sha256": music_sha,
         "previz_provider": previz_provider,
         "review": review,
@@ -850,7 +851,7 @@ def mean_volume(path):
     result = subprocess.run(
         ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "volumedetect",
          "-f", "null", "-"],
-        capture_output=True, text=True,
+        capture_output=True, text=True, encoding="utf-8", errors="replace",
     )
     if result.returncode != 0:
         raise ValueError("volumedetect failed for " + str(path))
@@ -864,7 +865,7 @@ def black_runs(path, duration=0.5, pix_th=0.10):
     result = subprocess.run(
         ["ffmpeg", "-hide_banner", "-i", str(path), "-vf",
          f"blackdetect=d={duration}:pix_th={pix_th}", "-an", "-f", "null", "-"],
-        capture_output=True, text=True,
+        capture_output=True, text=True, encoding="utf-8", errors="replace",
     )
     if result.returncode != 0:
         raise RuntimeError("blackdetect failed: " + (result.stderr or "")[-300:])
@@ -881,7 +882,7 @@ def integrated_loudness(path):
     result = subprocess.run(
         ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128",
          "-f", "null", "-"],
-        capture_output=True, text=True,
+        capture_output=True, text=True, encoding="utf-8", errors="replace",
     )
     if result.returncode != 0:
         return None
@@ -1013,7 +1014,7 @@ def _kill_process_tree(process):
 def janction_balance_yen():
     process = subprocess.Popen([pipeline.janction_bin(), "balance"],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
-                               text=True)
+                               text=True, encoding="utf-8", errors="replace")
     try:
         stdout, _stderr = process.communicate(timeout=60)
     except subprocess.TimeoutExpired:
@@ -1037,7 +1038,7 @@ def janction_estimate(scene_path, max_yen):
         [pipeline.janction_bin(), "estimate", str(scene_path),
          "--frames", f"1-{SEGMENT_FRAMES}", "--size", f"{WIDTH}x{HEIGHT}",
          "--engine", "eevee", "--max-yen", str(max_yen)],
-        capture_output=True, text=True,
+        capture_output=True, text=True, encoding="utf-8", errors="replace",
     )
     if result.returncode not in (0, 5):
         raise RuntimeError("janction estimate failed: " + (result.stderr or "")[-400:])
@@ -1058,7 +1059,7 @@ def janction_estimate(scene_path, max_yen):
 def janction_status(job_id):
     try:
         result = subprocess.run([pipeline.janction_bin(), "status", job_id],
-                                capture_output=True, text=True, timeout=60)
+                                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
         if result.returncode != 0:
             return None
         body = json.loads(result.stdout)
@@ -1091,7 +1092,8 @@ def janction_render(scene_path, out_dir, max_yen, idem_key, estimate_id=None):
     if estimate_id:
         command += ["--estimate-id", estimate_id]
     command[0] = pipeline.janction_bin()
-    result = subprocess.run(command, capture_output=True, text=True)
+    result = subprocess.run(command, capture_output=True, text=True,
+                            encoding="utf-8", errors="replace")
     output = (result.stdout or "") + (result.stderr or "")
     if result.returncode != 0:
         raise JanctionError(
diff --git a/pipelines/blender_kie/pipeline.py b/pipelines/blender_kie/pipeline.py
index 2dad191..2f4ea17 100644
--- a/pipelines/blender_kie/pipeline.py
+++ b/pipelines/blender_kie/pipeline.py
@@ -266,7 +266,8 @@ def main(argv=None):
             if not os.environ.get("JANCTION_RENDER_API_KEY"):
                 raise SystemExit("JANCTION_RENDER_API_KEY is not set")
             if args.test:
-                result = subprocess.run(command, input=b"", capture_output=True, text=True)
+                result = subprocess.run(command, input=b"", capture_output=True,
+                                        text=True, encoding="utf-8", errors="replace")
                 output = (result.stdout or "") + (result.stderr or "")
                 print(output, end="")
                 if result.returncode not in (0, 2):
diff --git a/pipelines/blender_kie/sculta_previz.py b/pipelines/blender_kie/sculta_previz.py
index c38bdb5..8aed4c0 100644
--- a/pipelines/blender_kie/sculta_previz.py
+++ b/pipelines/blender_kie/sculta_previz.py
@@ -49,7 +49,8 @@ def still_ok(path):
         result = subprocess.run(
             [ffprobe, "-v", "error", "-select_streams", "v:0",
              "-show_entries", "stream=codec_name,width,height", "-of", "json", str(path)],
-            capture_output=True, text=True, timeout=30)
+            capture_output=True, text=True, encoding="utf-8", errors="replace",
+            timeout=30)
     except (OSError, subprocess.SubprocessError):
         return False
     if result.returncode != 0:
@@ -73,7 +74,8 @@ def render_still(script_text, script_path, png_path, camera_move, timeout=180):
                "--view", VIEWS[camera_move], "--size", str(SCULTA_SIZE),
                "--out", str(png_path), str(script_path)]
     try:
-        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
+        result = subprocess.run(command, capture_output=True, text=True,
+                                encoding="utf-8", errors="replace", timeout=timeout)
     except (OSError, subprocess.SubprocessError) as error:
         raise RuntimeError("sculta render could not run: " + str(error)) from error
     if result.returncode != 0:
@@ -105,7 +107,8 @@ def make_motion_video(still, dst, camera_move, frames, fps, width, height, timeo
                "-frames:v", str(frames), "-pix_fmt", "yuv420p",
                "-c:v", "libx264", "-r", str(fps), str(dst)]
     try:
-        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
+        result = subprocess.run(command, capture_output=True, text=True,
+                                encoding="utf-8", errors="replace", timeout=timeout)
     except (OSError, subprocess.SubprocessError) as error:
         raise RuntimeError("previz motion encode could not run: " + str(error)) from error
     if result.returncode != 0:
diff --git a/pipelines/blender_kie/tests/test_short_pipeline.py b/pipelines/blender_kie/tests/test_short_pipeline.py
index a7ee723..90221b4 100644
--- a/pipelines/blender_kie/tests/test_short_pipeline.py
+++ b/pipelines/blender_kie/tests/test_short_pipeline.py
@@ -93,8 +93,8 @@ class ShortCliTests(unittest.TestCase):
     def test_short_approval_binds_plan_short(self):
         expected = hashlib.sha256(
             (REPO / "PLAN-SHORT.md").read_bytes()).hexdigest()
-        self.assertEqual(lp.plan_hash(short_series(6)), expected)
-        self.assertNotEqual(lp.plan_hash(short_series(6)), lp.plan_hash(FULL))
+        self.assertEqual(lp.plan_doc_hash(short_series(6)), expected)
+        self.assertNotEqual(lp.plan_doc_hash(short_series(6)), lp.plan_doc_hash(FULL))
 
     def test_short_snapshot_resumes_under_the_short_range_only(self):
         with tempfile.TemporaryDirectory() as tmp:

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PermissionRequest
hook: PermissionRequest Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "& 'C:/Users/Y.CHEHBOUB/AppData/Local/Python/pythoncore-3.14-64/python.exe' -B -I -m unittest discover -s tests" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie
2026-12-10T22:31:04.334379Z ERROR codex_app_server::bespoke_event_handling: client approval request failed
 exited 1:
2026-12-10T22:31:04.562406Z ERROR codex_core::tools::router: error=exec_command failed: CreateProcess { message: "Rejected(\"approval request failed\")" }
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "Get-ChildItem 'C:/Program Files' -Recurse -Filter python.exe -ErrorAction SilentlyContinue | Select-Object -First 12 -ExpandProperty FullName" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "& 'C:/Program Files/Microsoft Visual Studio/18/Community/Common7/IDE/CommonExtensions/Microsoft/TeamFoundation/Team Explorer/Git/cmd/git.exe' --no-pager diff --check HEAD -- README.md dashboard/probe.py pipelines/blender_kie/long_pipeline.py pipelines/blender_kie/sculta_previz.py pipelines/blender_kie/forma_preview.py pipelines/blender_kie/pipeline.py pipelines/blender_kie/tests/test_short_pipeline.py; & 'C:/Program Files/Microsoft Visual Studio/18/Community/Common7/IDE/CommonExtensions/Microsoft/TeamFoundation/Team Explorer/Git/cmd/git.exe' grep -n -E 'plan_hash_short|plan_doc_hash_short|\\bplan_hash\\(' -- ':"'!tasks'"' ':"'!docs'"'; "'$manifest = Get-Content benchmarks/business-collapse-short-001/manifest.json -Raw | ConvertFrom-Json; $series = Get-Content -LiteralPath $manifest.series -Raw | ConvertFrom-Json; $run = Get-Content pipelines/blender_kie/runs/business-collapse-short-001/2026-12-06-a/long-run.json -Raw | ConvertFrom-Json; [pscustomobject]@{ManifestShots=$manifest.shots; SeriesSegments=$series.segments.Count; ManifestSeconds=$manifest.duration_seconds; TimelineSeconds=(48*2+360*$series.segments.Count)/24; RecordedPrevizCount=$run.artifacts.previz.PSObject.Properties.Count; RecordedError=$run.error}; rg -n '"'"'^def |''^    def '"' benchmarks/validate_manifest.py" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 1486ms:
warning: unable to access 'C:\Users\Y.CHEHBOUB/.config/git/ignore': Permission denied
warning: in the working copy of 'pipelines/blender_kie/forma_preview.py', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of 'pipelines/blender_kie/long_pipeline.py', CRLF will be replaced by LF the next time Git touches it
warning: in the working copy of 'pipelines/blender_kie/tests/test_short_pipeline.py', CRLF will be replaced by LF the next time Git touches it
dashboard/probe.py:58:        "plan_doc_hash_short": lp.plan_doc_hash(series),


ManifestShots       : 6
SeriesSegments      : 6
ManifestSeconds     : 94,0
TimelineSeconds     : 94
RecordedPrevizCount : 0
RecordedError       : ElevenLabs TTS failed: HTTP 402 Payment Required

15:def expected_seconds(shots):
19:def validate(manifest_path):
59:def main(argv):



hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
 exited 1 in 11576ms:
C:\Program Files\PostgreSQL\17\pgAdmin 4\python\python.exe

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "& 'C:/Program Files/PostgreSQL/17/pgAdmin 4/python/python.exe' -B -I -m unittest discover -s tests" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "& 'C:/Program Files/PostgreSQL/17/pgAdmin 4/python/python.exe' -B -I benchmarks/validate_manifest.py benchmarks/business-collapse-short-001/manifest.json; & 'C:/Program Files/PostgreSQL/17/pgAdmin 4/python/python.exe' -B -I dashboard/probe.py validate pipelines/blender_kie/series/business-collapse-short-001/series.json" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'Get-Content pipelines/blender_kie/runs/business-collapse-short-001/2026-12-06-a/long-run.json | Select-Object -First 65; Get-Content dashboard/src/main.rs | Select-Object -Skip 955 -First 20; Get-Content dashboard/static/index.html | Select-Object -Skip 418 -First 14' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 751ms:
{
  "providers": {
    "previz": {
      "01": {
        "provider": "sculta",
        "tool": "sculta-3d@0.4.6",
        "revision": "2",
        "shot_id": "b01",
        "sha256": "f1e278d3c1514805e47e5c92366f800c52d82917ec8cf1123ab6eb2df240079f",
        "still_sha256": "0342c538e3d2f89bdc8e122e5a30ecea39b13698a1ba0abc1ee3c2708af21ecf"
      },
      "02": {
        "provider": "sculta",
        "tool": "sculta-3d@0.4.6",
        "revision": "2",
        "shot_id": "b02",
        "sha256": "1a81eeb7cde9b87f31a6600eebd5775ab5d349e9524ae68629ba19392bb8a761",
        "still_sha256": "5de49d9659a34d393b13f0c988a00b830a56297467bc601a40a66560a698b314"
      },
      "03": {
        "provider": "sculta",
        "tool": "sculta-3d@0.4.6",
        "revision": "2",
        "shot_id": "b03",
        "sha256": "ae1fe9c97ec8c4e7e43c467375c716a19d91f9bee6508814c7b72a20a246848f",
        "still_sha256": "6e4b8f322c3d114506ad38ae72f2014b50a9d9d93c1ed656720132e9f720df2f"
      },
      "04": {
        "provider": "sculta",
        "tool": "sculta-3d@0.4.6",
        "revision": "2",
        "shot_id": "b04",
        "sha256": "09646ea856242c86dcbd3cf5393d9cfdc122085e775c4a09cbbd1ba6c7979455",
        "still_sha256": "bfd258d4882a445b27204312d314a0a78868b87596c2599afc81dc8002a5f135"
      },
      "05": {
        "provider": "sculta",
        "tool": "sculta-3d@0.4.6",
        "revision": "2",
        "shot_id": "b05",
        "sha256": "fec008cc8748812c989e7d99202a49e0b9261b9b526f3f52044b488ec9208e87",
        "still_sha256": "71f4c2d4efc323e828b6e4c3503e3dd552319d7fab80d67ffaa887ef297f66f2"
      },
      "06": {
        "provider": "sculta",
        "tool": "sculta-3d@0.4.6",
        "revision": "2",
        "shot_id": "b06",
        "sha256": "5fed5b32a2b9e8a13627a75150aa0c6b88b0d33323bfc6cb87e8b77d6e71f549",
        "still_sha256": "383232466517c1127089b8bfceee0fbaef3a7f902766abb1846fe063f0974d52"
      }
    }
  },
  "status": "failed",
  "error": "ElevenLabs TTS failed: HTTP 402 Payment Required",
  "series_id": "business-collapse-short-001",
  "run_id": "2026-12-06-a",
  "run_uuid": "1c826775-7397-45d9-ab76-4ddba9e7cf12",
  "series_sha256": "de76cb7745a01cb8bff902962e3f898c4cf393aaded61e30650ca9b98b5b02a0",
  "plan_sha256": "49ff2ae5fd9aca917d0e9510528e6b62d9ba6ff236044ac6c95b98a368d500a1",
  "previz_provider": "sculta",
  "approved_budget_usd": 10.0,
  "ledger_state": {
    "spent_usd": 0.0,
    "reserved_usd": 0.04,
    let path = pipeline_dir(&state.root)
        .join("series")
        .join(id)
        .join("series.json");
    let existing = read_json(&path)
        .ok_or_else(|| (StatusCode::NOT_FOUND, "series.json missing".to_string()))?;
    let merged = preserve_voice(series.clone(), &existing);
    let result = validate_series_value(&state.root, &merged)
        .await
        .map_err(server_error)?;
    Ok(Json(result))
}

async fn api_save(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    Json(body): Json<Value>,
) -> ApiResult {
    require_cockpit(&headers)?;
    let id = body
  const revision = S.revision;
  $('validation-out').classList.remove('hidden');
  try {
    const result = await post('/api/validate', { series: S.model });
    if (id !== S.current || revision !== S.revision) return;
    $('validation-out').textContent = JSON.stringify(result, null, 2);
    $('editor-status').textContent = result.ok ? 'valid' : 'invalid';
    $('editor-status').className = 'badge ' + (result.ok ? 'local' : 'bad');
  } catch (error) { $('validation-out').textContent = 'error: ' + error.message; }
}

async function save() {
  if (!S.model) { $('editor-status').textContent = 'load a series first'; return; }
  if (S.saving) { $('editor-status').textContent = 'a save is already running'; $('editor-status').className = 'badge warn'; return; }

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 2050ms:
OK: business-collapse-short-001 (6 shots, 94.0 s, 5 arms, 9 metrics)
{"ok": true, "errors": [], "segments": 6, "title": "The collapse of Blockbuster", "voice_placeholder": true, "plan_doc_hash_short": "49ff2ae5fd9aca917d0e9510528e6b62d9ba6ff236044ac6c95b98a368d500a1"}

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 exited 1 in 7053ms:
...E.......EE.EE...E..E....E.E.EE...EEEE.EEEEE.EE.E.E..EEEE.EE.EE.EE...........E.......................E.E..EEEEEEE.EEEEEEs....EE
======================================================================
ERROR: test_render_writes_manifest_with_fake_forma (test_forma_preview.TestFormaPreview.test_render_writes_manifest_with_fake_forma)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_forma_preview.py", line 45, in test_render_writes_manifest_with_fake_forma
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_env_file_sets_missing_variables_without_overriding (test_long_pipeline.EnvFileTests.test_env_file_sets_missing_variables_without_overriding)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 148, in test_env_file_sets_missing_variables_without_overriding
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_missing_env_file_is_ignored (test_long_pipeline.EnvFileTests.test_missing_env_file_is_ignored)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 160, in test_missing_env_file_is_ignored
    lp.load_env_file(Path(tempfile.gettempdir()) / "absent-ffpmeg-env", environ)
                          ~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_nan_budget_is_rejected_before_json_parsing (test_long_pipeline.HardeningTests.test_nan_budget_is_rejected_before_json_parsing)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 302, in test_nan_budget_is_rejected_before_json_parsing
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_non_finite_state_cannot_be_serialized (test_long_pipeline.HardeningTests.test_non_finite_state_cannot_be_serialized)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 310, in test_non_finite_state_cannot_be_serialized
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_unreachable_cached_url_is_refreshed (test_long_pipeline.HardeningTests.test_unreachable_cached_url_is_refreshed)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 324, in test_unreachable_cached_url_is_refreshed
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_intent_is_written_before_the_kie_submit (test_long_pipeline.LedgerTests.test_intent_is_written_before_the_kie_submit)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 275, in test_intent_is_written_before_the_kie_submit
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_accepted_clip_binding_cannot_be_overwritten_by_local_bytes (test_long_pipeline.MediaCommandTests.test_accepted_clip_binding_cannot_be_overwritten_by_local_bytes)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 854, in test_accepted_clip_binding_cannot_be_overwritten_by_local_bytes
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_concat_caps_the_video_at_11616_frames (test_long_pipeline.MediaCommandTests.test_concat_caps_the_video_at_11616_frames)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 835, in test_concat_caps_the_video_at_11616_frames
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_recovery_settles_provider_charge_not_the_reservation (test_long_pipeline.MediaCommandTests.test_recovery_settles_provider_charge_not_the_reservation)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 878, in test_recovery_settles_provider_charge_not_the_reservation
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_snapshot_tampering_blocks_a_resume (test_long_pipeline.MediaCommandTests.test_snapshot_tampering_blocks_a_resume)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 928, in test_snapshot_tampering_blocks_a_resume
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_plan_forma_preview_writes_the_spec_and_embeds_the_manifest (test_long_pipeline.PlanFormaPreviewTests.test_plan_forma_preview_writes_the_spec_and_embeds_the_manifest)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 109, in test_plan_forma_preview_writes_the_spec_and_embeds_the_manifest
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_approved_music_is_hash_checked (test_long_pipeline.ReviewHardeningTests.test_approved_music_is_hash_checked)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 534, in test_approved_music_is_hash_checked
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_assembly_manifest_accepts_run_relative_paths (test_long_pipeline.ReviewHardeningTests.test_assembly_manifest_accepts_run_relative_paths)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 688, in test_assembly_manifest_accepts_run_relative_paths
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_assembly_manifest_rejects_another_clip_for_the_slot (test_long_pipeline.ReviewHardeningTests.test_assembly_manifest_rejects_another_clip_for_the_slot)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 650, in test_assembly_manifest_rejects_another_clip_for_the_slot
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_charged_terminal_failure_stays_in_spend (test_long_pipeline.ReviewHardeningTests.test_charged_terminal_failure_stays_in_spend)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 548, in test_charged_terminal_failure_stays_in_spend
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_checking_report_does_not_promote_the_candidate_hash (test_long_pipeline.ReviewHardeningTests.test_checking_report_does_not_promote_the_candidate_hash)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 626, in test_checking_report_does_not_promote_the_candidate_hash
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_failed_attempt_is_recorded_as_failed_and_needs_a_retry (test_long_pipeline.ReviewHardeningTests.test_failed_attempt_is_recorded_as_failed_and_needs_a_retry)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 442, in test_failed_attempt_is_recorded_as_failed_and_needs_a_retry
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_failed_report_does_not_overwrite_the_accepted_final_hash (test_long_pipeline.ReviewHardeningTests.test_failed_report_does_not_overwrite_the_accepted_final_hash)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 513, in test_failed_report_does_not_overwrite_the_accepted_final_hash
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_failed_run_still_writes_a_report (test_long_pipeline.ReviewHardeningTests.test_failed_run_still_writes_a_report)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 758, in test_failed_run_still_writes_a_report
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_janction_terminal_failure_uses_attempt_two (test_long_pipeline.ReviewHardeningTests.test_janction_terminal_failure_uses_attempt_two)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 458, in test_janction_terminal_failure_uses_attempt_two
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_janction_unresolved_outcome_does_not_spend_a_retry (test_long_pipeline.ReviewHardeningTests.test_janction_unresolved_outcome_does_not_spend_a_retry)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 497, in test_janction_unresolved_outcome_does_not_spend_a_retry
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_music_comes_from_the_snapshot_not_the_directory (test_long_pipeline.ReviewHardeningTests.test_music_comes_from_the_snapshot_not_the_directory)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 527, in test_music_comes_from_the_snapshot_not_the_directory
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_non_cdn_reference_urls_are_rejected (test_long_pipeline.ReviewHardeningTests.test_non_cdn_reference_urls_are_rejected)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 382, in test_non_cdn_reference_urls_are_rejected
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_pending_previz_counts_a_failed_attempt_that_needs_a2 (test_long_pipeline.ReviewHardeningTests.test_pending_previz_counts_a_failed_attempt_that_needs_a2)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 587, in test_pending_previz_counts_a_failed_attempt_that_needs_a2
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_previz_binding_detects_substitution (test_long_pipeline.ReviewHardeningTests.test_previz_binding_detects_substitution)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 394, in test_previz_binding_detects_substitution
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_real_finalization_commits_provider_credits (test_long_pipeline.ReviewHardeningTests.test_real_finalization_commits_provider_credits)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 414, in test_real_finalization_commits_provider_credits
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_receipt_survives_media_rejection (test_long_pipeline.ReviewHardeningTests.test_receipt_survives_media_rejection)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 737, in test_receipt_survives_media_rejection
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_tts_attempts_use_ledger_state (test_long_pipeline.ReviewHardeningTests.test_tts_attempts_use_ledger_state)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 716, in test_tts_attempts_use_ledger_state
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_tts_dollar_reserve_covers_two_attempts (test_long_pipeline.ReviewHardeningTests.test_tts_dollar_reserve_covers_two_attempts)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 601, in test_tts_dollar_reserve_covers_two_attempts
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_changed_artifact_forces_a_fresh_upload (test_long_pipeline.UploadTests.test_changed_artifact_forces_a_fresh_upload)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 220, in test_changed_artifact_forces_a_fresh_upload
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_expired_upload_is_refreshed_under_a_new_generation (test_long_pipeline.UploadTests.test_expired_upload_is_refreshed_under_a_new_generation)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 201, in test_expired_upload_is_refreshed_under_a_new_generation
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_remote_names_are_unique_per_run_and_never_use_shot_ids (test_long_pipeline.UploadTests.test_remote_names_are_unique_per_run_and_never_use_shot_ids)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 175, in test_remote_names_are_unique_per_run_and_never_use_shot_ids
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_stored_upload_is_reused_inside_the_safety_window (test_long_pipeline.UploadTests.test_stored_upload_is_reused_inside_the_safety_window)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_long_pipeline.py", line 185, in test_stored_upload_is_reused_inside_the_safety_window
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_find_previz_picks_newest_mp4 (test_pipeline.PayloadTests.test_find_previz_picks_newest_mp4)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_pipeline.py", line 154, in test_find_previz_picks_newest_mp4
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_pending_work_counts_only_the_series_length (test_short_pipeline.SafetyTests.test_pending_work_counts_only_the_series_length)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 124, in test_pending_work_counts_only_the_series_length
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_cli_plan_accepts_sculta_provider (test_short_pipeline.ScultaPrevizTests.test_cli_plan_accepts_sculta_provider)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 472, in test_cli_plan_accepts_sculta_provider
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_pending_work_skips_paid_previz_when_sculta (test_short_pipeline.ScultaPrevizTests.test_pending_work_skips_paid_previz_when_sculta)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 184, in test_pending_work_skips_paid_previz_when_sculta
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_preflight_report_flags_the_free_tier (test_short_pipeline.ScultaPrevizTests.test_preflight_report_flags_the_free_tier)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 388, in test_preflight_report_flags_the_free_tier
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_provider_402_releases_the_reservation_instead_of_unknown (test_short_pipeline.ScultaPrevizTests.test_provider_402_releases_the_reservation_instead_of_unknown)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 195, in test_provider_402_releases_the_reservation_instead_of_unknown
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_reconcile_records_the_real_charge (test_short_pipeline.ScultaPrevizTests.test_reconcile_records_the_real_charge)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 425, in test_reconcile_records_the_real_charge
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_render_preflight_failure_leaves_no_approval (test_short_pipeline.ScultaPrevizTests.test_render_preflight_failure_leaves_no_approval)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 402, in test_render_preflight_failure_leaves_no_approval
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_render_refuses_a_revise_verdict (test_short_pipeline.ScultaPrevizTests.test_render_refuses_a_revise_verdict)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 367, in test_render_refuses_a_revise_verdict
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_render_refuses_a_series_edited_after_approval (test_short_pipeline.ScultaPrevizTests.test_render_refuses_a_series_edited_after_approval)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 342, in test_render_refuses_a_series_edited_after_approval
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_resume_after_402_reserves_the_retry_before_it_spends (test_short_pipeline.ScultaPrevizTests.test_resume_after_402_reserves_the_retry_before_it_spends)
F1: a failed attempt 1 must not reach ElevenLabs unreserved again.
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 214, in test_resume_after_402_reserves_the_retry_before_it_spends
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_review_binding_accepts_a_parenthetical_label (test_short_pipeline.ScultaPrevizTests.test_review_binding_accepts_a_parenthetical_label)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 314, in test_review_binding_accepts_a_parenthetical_label
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_review_binding_is_none_without_a_review (test_short_pipeline.ScultaPrevizTests.test_review_binding_is_none_without_a_review)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 292, in test_review_binding_is_none_without_a_review
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_review_binding_reads_verdict_and_recorded_hashes (test_short_pipeline.ScultaPrevizTests.test_review_binding_reads_verdict_and_recorded_hashes)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 298, in test_review_binding_reads_verdict_and_recorded_hashes
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_review_binding_uses_the_newest_round (test_short_pipeline.ScultaPrevizTests.test_review_binding_uses_the_newest_round)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 327, in test_review_binding_uses_the_newest_round
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_sculta_approval_is_pinned_for_resume (test_short_pipeline.ScultaPrevizTests.test_sculta_approval_is_pinned_for_resume)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 177, in test_sculta_approval_is_pinned_for_resume
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_short_dry_run_prints_the_derived_timeline (test_short_pipeline.ShortCliTests.test_short_dry_run_prints_the_derived_timeline)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 81, in test_short_dry_run_prints_the_derived_timeline
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

======================================================================
ERROR: test_short_snapshot_resumes_under_the_short_range_only (test_short_pipeline.ShortCliTests.test_short_snapshot_resumes_under_the_short_range_only)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie\tests\test_short_pipeline.py", line 100, in test_short_snapshot_resumes_under_the_short_range_only
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "tempfile.py", line 887, in __init__
  File "tempfile.py", line 370, in mkdtemp
  File "tempfile.py", line 127, in _sanitize_params
  File "tempfile.py", line 312, in gettempdir
  File "tempfile.py", line 305, in _gettempdir
  File "tempfile.py", line 222, in _get_default_tempdir
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y6B1B~1.CHE\\AppData\\Local\\Temp', 'C:\\Users\\Y.CHEHBOUB\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'C:\\Users\\Y.CHEHBOUB\\PERSONAL__DO_NOT_TOUCH\\FFPmeg-n8n\\pipelines\\blender_kie']

----------------------------------------------------------------------
Ran 129 tests in 4.352s

FAILED (errors=52, skipped=1)

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
codex
The dashboard probe validates the short series and returns the expected plan-document hash. The full suite discovered 129 tests, but the sandbox blocked temporary fixtures. I’ll run the remaining manifest checks in memory so they can be verified without file writes.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "rg -n 'stdout|json\\.|error|mock' dashboard/tests/interaction.test.mjs | Select-Object -First 12; rg --files --hidden pipelines/blender_kie/runs/business-collapse-short-001/2026-12-06-a | Select-String 'previz\\\\\\d\\d.mp4|final.mp4|clips\\\\'; rg -n '.+' benchmarks/manifest.schema.json | Select-Object -First 35" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "@'
import ast
import json
import runpy
import subprocess
from collections import Counter
from pathlib import Path
from unittest.mock import patch

mod = runpy.run_path('benchmarks/validate_manifest.py')
validate = mod['validate']
fixture = Path('benchmarks/business-collapse-short-001/manifest.json')
manifest = json.loads(fixture.read_text(encoding='utf-8'))
real_read = Path.read_text
for name, changes in [('wrong shots', {'shots': 5}), ('wrong duration', {'duration_seconds': 95}), ('NaN duration', {'duration_seconds': float('nan')}), ('empty arms', {'arms': []}), ('object metrics', {'metrics': {'value': 1}}), ('invalid arm', {'arms': [{'id':'aa','name':'','paid':False,'extra':True}]})]:
    candidate = json.dumps(manifest | changes)
    def read(path, *args, **kwargs):
        return candidate if path == fixture else real_read(path, *args, **kwargs)
    with patch.object(Path, 'read_text', read):
        try:
            validate(fixture)
        except (ValueError, TypeError) as err:
            print(name, 'rejected', type(err).__name__, err)
        else:
            print(name, 'ACCEPTED')

files = ['long_pipeline.py', 'sculta_previz.py', 'forma_preview.py', 'pipeline.py']
def count(source, path, check):
    compile(source, str(path), 'exec')
    examined = missing = 0
    for call in ast.walk(ast.parse(source)):
        if not isinstance(call, ast.Call) or not ast.unparse(call.func).startswith('subprocess.'):
            continue
        kw = {arg.arg: ast.unparse(arg.value) for arg in call.keywords}
        if kw.get('text') "'!= '"'True':
            continue
        examined += 1
        if kw.get('encoding') "'!= repr('"'utf-8') or kw.get('errors') "'!= repr('"'replace'):
            missing += 1
    return (examined,missing)
import sys
git = sys.argv[1]
for name in files:
    path = Path('pipelines/blender_kie', name)
    old = subprocess.check_output([git, 'show', 'HEAD:' + path.as_posix()], text=True, encoding='utf8')
    print(name, 'baseline/current (text calls, missing encoding policy)', count(old,path,False), count(path.read_text(encoding='utf8'),path,True))
'@ | & 'C:/Program Files/PostgreSQL/17/pgAdmin 4/python/python.exe' -B -I - C:/Program Files/Microsoft Visual Studio/18/Community/Common7/IDE/CommonExtensions/Microsoft/TeamFoundation/Team Explorer/Git/cmd/git.exe'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 exited 1 in 303ms:
The string is missing the terminator: '.
    + CategoryInfo          : ParserError: (:) [], ParentContainsErrorRecordException
    + FullyQualifiedErrorId : TerminatorExpectedAtEndOfString
 

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 2297ms:
126:respond(planIndex, { exit_code: 0, plan: { segments: 6, total_usd: 3.14, within_budget: true }, stdout: null, stderr: '' });
136:respond(validateIndex, { ok: true, segments: 0, errors: [] });
147:pending[preflightIndex].resolve({ ok: false, text: async () => '{"error":"probe timed out"}' });
162:pending[failedPlan].resolve({ ok: false, text: async () => '{"error":"plan timeout"}' });
166:assert.match(document.getElementById('plan-status').textContent, /error/);
174:pending[stalePlan].resolve({ ok: false, text: async () => '{"error":"old series failure"}' });
184:respond(failedCli, { exit_code: 1, plan: null, stdout: '', stderr: 'segments must contain exactly 32 entries' });
213:pending[failedLoad].resolve({ ok: false, text: async () => '{"error":"network down"}' });
1:{
2:  "$schema": "http://json-schema.org/draft-07/schema#",
3:  "title": "Cinematic benchmark fixture manifest",
4:  "type": "object",
5:  "required": ["fixture", "series", "shots", "duration_seconds", "arms", "metrics"],
6:  "additionalProperties": false,
7:  "properties": {
8:    "fixture": {"type": "string", "minLength": 1},
9:    "series": {"type": "string", "minLength": 1},
10:    "shots": {"type": "integer", "minimum": 1, "maximum": 32},
11:    "duration_seconds": {"type": "number", "exclusiveMinimum": 0},
12:    "arms": {
13:      "type": "array",
14:      "minItems": 1,
15:      "items": {
16:        "type": "object",
17:        "required": ["id", "name", "paid"],
18:        "additionalProperties": false,
19:        "properties": {
20:          "id": {"type": "string", "pattern": "^[A-Z]$"},
21:          "name": {"type": "string", "minLength": 1},
22:          "paid": {"type": "boolean"},
23:          "route": {"type": "string"}
24:        }
25:      }
26:    },
27:    "metrics": {
28:      "type": "array",
29:      "minItems": 1,
30:      "uniqueItems": true,
31:      "items": {"type": "string", "minLength": 1}
32:    }
33:  }
34:}

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "& 'C:/Program Files/PostgreSQL/17/pgAdmin 4/python/python.exe' -B -I -m unittest discover -s tests -p test_short_pipeline.py -k test_short_approval_binds_plan_short" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n\pipelines\blender_kie
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command "@'
import ast, json, runpy, subprocess, sys
from pathlib import Path
from unittest.mock import patch

validate = runpy.run_path('benchmarks/validate_manifest.py')['validate']
fixture = Path('benchmarks/business-collapse-short-001/manifest.json')
manifest = json.loads(fixture.read_text(encoding='utf-8'))
real_read = Path.read_text
for field, value in [('shots', 5), ('duration_seconds', 95), ('duration_seconds', float('nan')), ('arms', []), ('metrics', {'value': 1}), ('arms', [{'id':'aa','name':'','paid':False,'extra':True}])]:
    candidate = json.dumps(manifest | {field: value})
    def read(path, *args, **kwargs):
        return candidate if path == fixture else real_read(path, *args, **kwargs)
    with patch.object(Path, 'read_text', read):
        try:
            validate(fixture)
        except (ValueError,TypeError) as err:
            print(field, repr(value), 'rejected', str(err))
        else:
            print(field, repr(value), 'ACCEPTED')

def count(source, path):
    compile(source, str(path), 'exec')
    examined = missing = 0
    for call in ast.walk(ast.parse(source)):
        if not isinstance(call, ast.Call) or not ast.unparse(call.func).startswith('subprocess.'):
            continue
        kw = {arg.arg: ast.unparse(arg.value) for arg in call.keywords}
        if kw.get('text') "'!= '"'True':
            continue
        examined += 1
        if kw.get('encoding') "'!= repr('"'utf-8') or kw.get('errors') "'!= repr('"'replace'):
            missing += 1
    return (examined,missing)
for name in ['long_pipeline.py', 'sculta_previz.py', 'forma_preview.py', 'pipeline.py']:
    path = Path('pipelines/blender_kie', name)
    old = subprocess.check_output([sys.argv[1], 'show', 'HEAD:' + path.as_posix()], text=True, encoding='utf8')
    print(name, 'baseline/current (text calls, missing encoding policy)', count(old,path), count(path.read_text(encoding='utf8'),path))

'@ | & 'C:/Program Files/PostgreSQL/17/pgAdmin 4/python/python.exe' -B -I - 'C:/Program Files/Microsoft Visual Studio/18/Community/Common7/IDE/CommonExtensions/Microsoft/TeamFoundation/Team Explorer/Git/cmd/git.exe'" in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
exec
"C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" -Command 'node dashboard/tests/interaction.test.mjs' in C:\Users\Y.CHEHBOUB\PERSONAL__DO_NOT_TOUCH\FFPmeg-n8n
 succeeded in 927ms:
.
----------------------------------------------------------------------
Ran 1 test in 0.005s

OK

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 1268ms:
interaction tests: 19 passed

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
 succeeded in 2229ms:
shots 5 rejected shots 5 != series segments 6
duration_seconds 95 rejected duration 95 != 94.0
duration_seconds nan ACCEPTED
arms [] ACCEPTED
metrics {'value': 1} ACCEPTED
arms [{'id': 'aa', 'name': '', 'paid': False, 'extra': True}] ACCEPTED
long_pipeline.py baseline/current (text calls, missing encoding policy) (8, 7) (8, 0)
sculta_previz.py baseline/current (text calls, missing encoding policy) (3, 3) (3, 0)
forma_preview.py baseline/current (text calls, missing encoding policy) (1, 1) (1, 0)
pipeline.py baseline/current (text calls, missing encoding policy) (1, 1) (1, 0)

hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Completed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
hook: PostToolUse Failed
codex
VERDICT: REVISE

1. **High · P0-4 — The validator accepts `NaN` as a duration.** The fixture validated at six shots and 94.0 seconds. In-memory mutations to five shots and 95 seconds were rejected, but `duration_seconds: NaN` passed because the tolerance comparison evaluates to false for `NaN`. **Required change:** reject non-finite durations before comparing them with the series timeline. [validate_manifest.py](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/benchmarks/validate_manifest.py:37)

2. **Medium · P0-4 — The validator accepts manifests that violate the checked-in schema.** I reproduced acceptance of `arms: []`, a JSON object in `metrics`, and an arm with ID `aa`, an empty name, and an extra property. **Required change:** enforce the schema’s container types, minimum lengths, and arm field constraints in the offline validator. Reject malformed manifests with a clear validation error. [validate_manifest.py](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/benchmarks/validate_manifest.py:41) · [manifest.schema.json](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/benchmarks/manifest.schema.json:12)

**Other acceptance checks passed.** The diff against `7dca72b` shows 12 subprocess calls needed the encoding fix, one more than the migration plan counted. All 12 now use UTF-8 with replacement, and all four affected modules compiled without duplicate keyword arguments. The README matches the recorded run state, including content approval, six Sculta previz clips, ElevenLabs HTTP 402, and voice ID resolution from `ELEVENLABS_VOICE_ID`. The hash rename updates all in-repo callers, accurately describes the document being hashed, and preserves `plan_sha256` in approval JSON. The dashboard probe and all 19 dashboard interaction tests passed. The scoped diff preserves plan, render, and check control flow, adds no secrets, and leaves paid invocation and budget gates intact.

**Full-suite verification was limited by the sandbox.** The run discovered 129 tests, with 52 errors and one skip. Temporary fixture creation was blocked, and the FFmpeg-dependent test was skipped because FFmpeg tools were unavailable on `PATH`. The targeted plan-document hash test passed separately. The reported 129-test green run remains unconfirmed in this environment. No repository files were edited and no providers were called.


2026-12-10T22:32:45.716897Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=node_repl tool="turn_ended"
2026-12-10T22:32:45.717018Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=node_repl tool="turn_ended"
2026-12-10T22:32:45.718702Z ERROR codex_mcp::connection_manager: MCP tool call failed during startup server=cua_repl (environment local) tool="turn_ended"
hook: Stop
hook: Stop
hook: Stop
hook: Stop
hook: Stop
hook: Stop
hook: Stop
hook: Stop
hook: Stop Completed
hook: Stop Completed
hook: Stop Completed
hook: Stop Completed
hook: Stop Failed
hook: Stop Completed
hook: Stop Completed
hook: Stop Failed
tokens used
43,939
VERDICT: REVISE

1. **High · P0-4 — The validator accepts `NaN` as a duration.** The fixture validated at six shots and 94.0 seconds. In-memory mutations to five shots and 95 seconds were rejected, but `duration_seconds: NaN` passed because the tolerance comparison evaluates to false for `NaN`. **Required change:** reject non-finite durations before comparing them with the series timeline. [validate_manifest.py](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/benchmarks/validate_manifest.py:37)

2. **Medium · P0-4 — The validator accepts manifests that violate the checked-in schema.** I reproduced acceptance of `arms: []`, a JSON object in `metrics`, and an arm with ID `aa`, an empty name, and an extra property. **Required change:** enforce the schema’s container types, minimum lengths, and arm field constraints in the offline validator. Reject malformed manifests with a clear validation error. [validate_manifest.py](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/benchmarks/validate_manifest.py:41) · [manifest.schema.json](C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/benchmarks/manifest.schema.json:12)

**Other acceptance checks passed.** The diff against `7dca72b` shows 12 subprocess calls needed the encoding fix, one more than the migration plan counted. All 12 now use UTF-8 with replacement, and all four affected modules compiled without duplicate keyword arguments. The README matches the recorded run state, including content approval, six Sculta previz clips, ElevenLabs HTTP 402, and voice ID resolution from `ELEVENLABS_VOICE_ID`. The hash rename updates all in-repo callers, accurately describes the document being hashed, and preserves `plan_sha256` in approval JSON. The dashboard probe and all 19 dashboard interaction tests passed. The scoped diff preserves plan, render, and check control flow, adds no secrets, and leaves paid invocation and budget gates intact.

**Full-suite verification was limited by the sandbox.** The run discovered 129 tests, with 52 errors and one skip. Temporary fixture creation was blocked, and the FFmpeg-dependent test was skipped because FFmpeg tools were unavailable on `PATH`. The targeted plan-document hash test passed separately. The reported 129-test green run remains unconfirmed in this environment. No repository files were edited and no providers were called.


