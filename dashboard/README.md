# Pipeline Cockpit

Local, localhost-only dashboard for the Blender -> JANCTION -> KIE video pipeline.
Architecture and threat model: `docs/DASHBOARD-ADR.md`. Contract with the pipeline:
`docs/SHORT-PIPELINE-DASHBOARD-BRIEF.md`.

## What it shows

- Pipeline map, duration table (1-32 shots -> 0:19-8:04), stage definitions
- Series list, scripts, review logs, and script SHA256
- Series editor: shots, narration (word-count checked), prompts, camera moves, palettes;
  validates through the Python core and saves `series.json`
- Prices with formulas, source URLs, verification date, and fallback constants
- Live preflight: key presence (booleans), KIE credits, ElevenLabs characters, JANCTION yen,
  binaries, disk
- Feasibility comparison: CLI plan vs live balances (the CLI preflight stays authoritative)
- Dry-run plan, field-for-field from `short_pipeline.py plan --dry-run`
- Typed-budget approval, render/resume/check via subprocess, streamed log, ledger state,
  artifact path
- Cinematic v2 shots: timeline from `cinematic.ir.json`, per-shot approve/promote, sequence
  assembly and check; playback only through `/api/v2/media`, which calls
  `v2_cli.py media-gate` and refuses unapproved artifacts and path traversal
- Plan documents and proposals rendered in-app

## v2 endpoints

Every v2 action is a CLI verb first, then a thin HTTP wrapper:

| Route | Forwards to |
|---|---|
| `GET /api/v2/timeline` | `v2_cli.py timeline --run <run> --ir <series>/cinematic.ir.json` |
| `POST /api/v2/action` | allowlisted verbs: `approve-shot`, `promote`, `assemble`, `check`, `approve-final`, `media-gate` |
| `GET /api/v2/media` | `v2_cli.py media-gate`, then serves the bytes only on success |

## Run

```powershell
cd dashboard
cargo run --release
# http://127.0.0.1:8787  (change with COCKPIT_PORT, e.g. 8791)
```

The server binds `127.0.0.1` only. It reads the repository one level up; pass `--root <repo>`
to override. Python is discovered as `python` unless `COCKPIT_PYTHON` is set.

Windows TLS note: if cargo fails with `CRYPT_E_NO_REVOCATION_CHECK`, set
`CARGO_HTTP_CHECK_REVOKE=false` for the build only.

## Security rules

- No key, token, password, or voice ID value is ever editable or returned by an endpoint.
- POSTs require the `X-Cockpit: 1` header; no CORS headers are set.
- Requests with a foreign `Host` are rejected (DNS-rebinding defence); a present `Origin` must
  be this server's http origin.
- Run paths must be `runs/<series>/<run>` with safe components; v2 media paths must be
  relative and stay inside that run.
- v2 media is served only when `v2_cli.py media-gate` confirms the artifact is approved
  (final approval for the sequence, per-shot approval for a candidate).
- The UI has no provider code; it shells out to the same CLI that owns the ledger, the
  budget gate, idempotency keys, and the unknown-outcome stop.

## Run lifecycle

- Edit the series (including the **Run ID**), Validate, Save. A render always uses the saved
  `series.json`; the dashboard refuses to render while the editor has unsaved changes.
- **Render** creates `runs/<series>/<run_id>` and refuses a non-empty directory by design.
- **Resume/Check** target the run named in the separate resume/check field, so an older run can
  be inspected without changing the series.
- A saved plan is invalidated after a save; run a fresh dry run before trusting costs again.

## Tests and evidence

```powershell
cargo test
cargo clippy --all-targets -- -D warnings
node tests/interaction.test.mjs
python tests/probe_test.py
```

Evidence in `evidence/`:

| File | Shows |
|---|---|
| `plan-normal.png` | 6-shot plan, live balances, duration math, JANCTION-short warning |
| `plan-over-budget.png` | CLI dry-run exit 3, OVER BUDGET badge |
| `missing-key.png` | `ELEVENLABS_API_KEY` missing in the pipeline environment |
| `provider-error.png` | provider rejection surfaced verbatim (401 from an invalid test key) |
| `parity.txt` | 8-min byte parity hashes and dashboard-vs-CLI field equality |

The 402 library-voice blocker is the same errors panel but requires a real TTS POST, which is
a paid provider call; it is not triggered without an approved budget.

## Limitations

- Local operator tool, not a packaged app; it needs the repository and Python.
- Balances are fetched on demand; the plan and costs always come from the CLI.
- Probe/plan/validate children have a hard deadline and are killed on timeout; render/resume/check
  jobs are intentionally unbounded because assembly can take many minutes.
- A live render and its ledger reconciliation require the user's explicit budget approval.
