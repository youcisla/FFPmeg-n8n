# Short-form pipeline + local dashboard — approved brief

Status: approved 2026-12-06. Source: the user's rewritten prompt, reproduced verbatim below.
Applies to `pipelines/blender_kie/` and a new Rust `dashboard/`.

Acceptance checklist (from the brief, one box per evidence item):

- [x] `PLAN-SHORT.md` written, same acceptance-criteria style as `PLAN-8MIN.md`
- [x] `pipelines/blender_kie/short_pipeline.py` — thin orchestrator over a shared, parameterized core
- [x] `pipelines/blender_kie/tests/test_short_pipeline.py` — frame math, budget refusal, unknown-outcome stop, N validation (11 tests)
- [x] New 90 s episode (6 segments) under `series/<slug>/` with `script.md`, `series.json`, `REVIEW.md` — content review rounds 1–3; Codex recorded APPROVED on 2026-12-07 (script sha256 `7d049766…`). A paid run still needs the user's stated budget. Note (2026-12-09): the tracked `voice_id` was replaced with `REPLACE_ME` (resolved from `ELEVENLABS_VOICE_ID`), so `series.json` no longer matches the hash recorded in `REVIEW.md`; the render gate refuses until a review round re-records the new series hash.
- [x] `docs/DASHBOARD-ADR.md` — Tauri vs axum decision, threat model, JSON contract
- [x] `dashboard/` — Rust app, localhost only (`dashboard/README.md`)
- [x] Dashboard shows pipeline map, stage status, scripts/proposals, series editor, live cost model with provenance, length selector, preflight, dry-run, approval, run/resume/check, streamed log, ledger, artifact path, plan docs
- [x] Parity test: dashboard plan == CLI dry-run, field-level diff 0 (`FIELD_PARITY OK`, 2026-12-06); `test_dashboard_constants_match_the_core` now fails if the Rust duration formula or prices drift from the Python core
- [x] Python tests green (125); 8-min dry-run byte-identical (sha256 `0666430b...a741`); 6-shot dry run $3.13 plain, $2.41 with sculta previz
- [x] `cargo test` (14) + `cargo clippy -- -D warnings` clean; 19 Node interaction tests + 3 probe tests; screenshots for normal plan, over-budget (exit 3), missing key, provider-error (401); a real provider 402 was captured on the live run, body in `dashboard/evidence/provider-402.json`
- [x] Opus audit (2026-12-09, `docs/AUDIT-REPORT.md`) fixed: TTS retry reserves before spending (F1); `render` refuses a series edited after its APPROVED review, LF-canonical hashes plus `.gitattributes` (F2/F3); one `preflight_report` feeds CLI and UI (F4); the confirmation shows `min(typed, series budget)` and needs a current plan (F5/F6/F7); `reconcile` subcommand (F8); sculta selectable in the dashboard (F9); job timeout, cancel endpoint, redacted on-disk logs (F10/F19); validator type checks (F12); labelled controls, live regions, 3:1 borders (a11y)
- [ ] Live 90 s run executed only after explicit budget approval; `check` passes; ledger matches provider dashboards — APPROVED 2026-12-07: user stated a $10 budget cap for the 6-shot run. BLOCKED at preflight: JANCTION balance 100.0 JPY < 124.74 JPY required (top-up ≥ 24.74 JPY); the render gate exits before any spend. KIE 1402.5 credits and ElevenLabs 10,000 chars are sufficient.
- [x] Independent Codex review APPROVED under the `tasks/` workflow — record: `tasks/DASHBOARD-SHORT/claude-codex.md`. APPROVED at round 20 (2026-12-06) after rounds 1–19 findings were fixed; round 12 was killed by host memory pressure before a verdict and was re-run as round 13.

Live-run gate: the repository rules (`CLAUDE.md` pipeline boundary) forbid any paid provider
call without explicit user approval for that run and a stated budget. The brief repeats that
gate. Until the user states a budget in-session, no live call is made.

## Verbatim brief

```text
Build a local Rust control dashboard and a parameterized short-form mode for the existing
Blender -> JANCTION -> KIE video system. Do not change the behaviour of the approved
8-minute pipeline.

Read first: PLAN-8MIN.md, PLAN-8MIN-REVIEW.md, docs/PIPELINE-WORKFLOW.md,
docs/CONVENTIONS.md, pipelines/blender_kie/long_pipeline.py, its 94 tests,
series/business-collapse-001/*.

Deliverables
1. PLAN-SHORT.md - short-form plan, same acceptance-criteria style as PLAN-8MIN.
2. pipelines/blender_kie/short_pipeline.py - thin orchestrator over a shared,
   parameterized core. Duration is segment count N: total = 4s + 15*N, N in 1..32.
   No copy-paste fork of long_pipeline. Any shared-code change must keep the 8-min
   dry-run output identical and all existing tests green.
3. pipelines/blender_kie/tests/test_short_pipeline.py - frame math, budget refusal,
   unknown-outcome stop, validation of N.
4. New episode: a 90 s script (6 segments) under series/<slug>/ (script.md,
   series.json, REVIEW.md), following the existing approval-hash flow.
5. docs/DASHBOARD-ADR.md - Tauri vs axum+static decision, threat model, JSON contract.
6. dashboard/ - Rust app, localhost only.

Dashboard must show and control, from creation to generation:
- Pipeline map and per-stage status read from run files
- Scripts and proposals (viewable, hash, approval state) - not editable into a DB
- Series editor: N segments, narration, prompts, palette, camera; validated by the
  same pipeline validator, never a parallel one
- Live cost model with formulas and provenance: KIE 72 credits per 15 s task at
  $0.005/credit, JANCTION estimate endpoint (JPY, measured rate), ElevenLabs
  characters x plan rate and remaining quota; source URL + fetch time + fallback shown
- Length selector: N -> mm:ss, derived frame totals, feasibility warning when the
  provider balance or quota cannot fund the run
- Preflight status: keys present (never values), balances, disk, ffmpeg
- Dry-run plan, typed-budget approval, run/resume/check via subprocess, streamed log,
  ledger with reserved/committed/actual, final artifact path and checks output
- The plan documents and my proposals rendered in-app

Hard constraints
- Every displayed number must equal the CLI dry-run; add a parity test.
- No keys, tokens, voice IDs, or passwords editable in the UI.
- The UI must not bypass the ledger, budget gate, idempotency keys, or the
  "unknown outcome stops the run" rule.
- Bind 127.0.0.1 only; no telemetry; no external exposure.
- No paid call without explicit approval for that run and a stated budget.

Evidence required before calling it done
- Python: all tests green; 8-min dry-run byte-identical to pre-change.
- Rust: cargo test + clippy clean; Playwright screenshots for normal plan,
  over-budget refusal, missing-key refusal, provider-402 blocker.
- Dashboard plan vs CLI plan field-level diff = 0.
- One live 90 s run, only after I approve the budget; check passes; ledger matches
  provider dashboards.
- Independent Codex review APPROVED under the tasks/ workflow.

Process: plan + ADR + open questions first; no implementation before review; no spend
before my approval.
```
