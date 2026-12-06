# ADR - local pipeline dashboard

Status: accepted 2026-12-06. Applies to `dashboard/`.

## Context

The video pipeline is a Python CLI with durable file state (`approval.json`, `ledger.json`,
`long-run.json`, `uploads.json`, `assembly.json`, `series.snapshot.json`). The user wants a
local dashboard that shows and controls everything from series creation to generation, with
live costs, a length selector (1-32 shots), preflight status, dry-run plans, and run logs.

Two failure modes must be avoided:

1. Duplicated business logic: Rust re-implementing cost math, validation, or the budget gate
   would drift from Python within weeks.
2. A control plane that can spend without the ledger, the approval artifact, or the stated
   budget gate.

## Decision

Use **axum + tokio + serde**, serving a single static page from `include_str!`, bound to
`127.0.0.1`. Reject Tauri.

Rationale:

- axum runs with only the Rust toolchain; no WebView packaging, no desktop shell, and the
  browser gives us screenshots, devtools, and Playwright evidence for free.
- The dashboard is a thin adapter. Every number comes from the Python CLI's JSON; the only
  Rust-side computation is the display duration `4 s + 15 s * N`, pinned by a unit test to the
  same table the Python tests assert.
- Tauri would add a second packaging surface (WebView2, installer, updater) with no capability
  the browser server does not already have.

## Contract (dashboard <-> pipeline)

All endpoints are JSON. Read endpoints are GET; the only POSTs spawn the CLI.

| Endpoint | Method | Source |
|---|---|---|
| `/api/state` | GET | series list, run list, plan docs, pipeline map |
| `/api/series?id=<slug>` | GET | `series.json`, `script.md`, `REVIEW.md` (hash + status) |
| `/api/plan?id=<slug>&dry_run=1` | GET | `short_pipeline.py plan --dry-run` stdout, verbatim |
| `/api/preflight?id=<slug>` | GET | keys present (booleans), KIE credits, ElevenLabs chars, JANCTION JPY, disk, binaries |
| `/api/validate` | POST | body = series JSON; runs `long_pipeline.validate_series(..., segments_range=(1,32))` |
| `/api/save` | POST | writes `series.json` for an existing slug after validation |
| `/api/run` | POST | body `{id, out, budget, mode}`; spawns `short_pipeline.py render|resume|check` |
| `/api/job?id=<uuid>&offset=<n>` | GET | streamed subprocess log |
| `/api/run-state?id=<slug>&run=<run_id>` | GET | approval, ledger state, long-run, artifact paths |
| `/api/prices` | GET | constants with source URLs, verification date, fallback values |
| `/api/plan-doc?name=<file>` | GET | `PLAN-8MIN.md`, `PLAN-SHORT.md`, brief, ADR (read-only) |

Rules:

- The dashboard never recomputes cost. It displays the CLI plan object field by field.
- A run requires `budget > 0` and an explicit POST; the CLI's `--approve-budget` remains the
  authority, and the ledger/budget gate is unchanged.
- Series saving validates through Python with the same 1-32 range as `short_pipeline.py`.

## Threat model

| Threat | Mitigation |
|---|---|
| Remote access to the control plane | Bind `127.0.0.1` only; no external interface, no telemetry. |
| DNS rebinding to loopback | Every request must carry a loopback `Host` (`127.0.0.1:<port>`, `localhost:<port>`, `[::1]:<port>`); a present `Origin` must be this server's http origin. Foreign values get 403. |
| Website CSRF against localhost | No CORS headers; POSTs require `X-Cockpit: 1` and `application/json`, which triggers a preflight for cross-origin callers and fails. |
| Secret exfiltration via the UI | No endpoint returns a key, token, or voice ID value; `voice_id` is redacted on read and restored from disk on save; preflight returns booleans only. |
| Path traversal | Series IDs are matched against the directory listing; run paths must resolve under `pipelines/blender_kie/runs/`; docs are an allowlist of names. |
| Spend bypass | The UI only forwards to the CLI; it has no provider code, no HTTP client to providers, and no way to skip `--approve-budget`. |
| Command injection | No shell; `std::process::Command` with fixed argv and validated paths. |
| Log leakage of env | The child inherits the dashboard process environment; logs come from the CLI, which never prints key values. |

## Consequences

- The dashboard depends on the Python interpreter and repo layout; it is not a standalone
  distributable. Accepted: it is a local operator tool.
- Every new pipeline capability needs an API field, not a Rust re-implementation. Accepted.
- If the CLI output schema changes, the parity test and the UI field list must change together;
  the test is the contract.

## Verification

- `cargo test` covers the duration table, path allowlist, and CSRF header check.
- `cargo clippy -- -D warnings` is clean.
- Evidence run: dashboard plan endpoint output diffed field-by-field against the CLI dry-run.
- Playwright screenshots: normal plan, over-budget refusal, missing-key refusal, provider-402
  blocker.
