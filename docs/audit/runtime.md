# Runtime trace (A02) — 2026-12-12

Method: two independent read-only tracers (pipeline internals; dashboard/n8n/publishing),
cross-checked by the coordinator on the claims that matter. Classification:
**implemented** = code path exists; **wired** = reachable from a CLI/route/run path;
**live-verified** = a recorded real run or receipt exercises it; **absent** = no code path.

All paths relative to repository root.

## Entry points

| Surface | Entry | Classification |
|---|---|---|
| v1 pipeline | `pipelines/blender_kie/pipeline.py:227` (flags only) | implemented; paid submission refused at `pipeline.py:240-246` |
| short pipeline | `short_pipeline.py:27-73` — plan/render/resume/check/previz/reconcile | wired; live-verified (run `business-collapse-short-002/2026-12-12-b`) |
| long pipeline | `long_pipeline.py:2659-2692` — plan/render/resume/check/reconcile | wired; live-verified (TTS 402 → unknown → reconcile, `runs/business-collapse-short-001`) |
| v2 verbs | `v2_cli.py:179-233` — timeline/approve-shot/promote/assemble/check/metrics/review/approve-final/media-gate | wired; offline-only evidence |
| Dashboard | `dashboard/src/main.rs:1479-1520` — Axum on 127.0.0.1:8787, 16 routes, spawns `python` via `run_cli` (`main.rs:474`), which builds the command in `python_command` (`main.rs:193-200`) | implemented; smoke-tested (timeline 200, unapproved media 403, traversal 400) |
| n8n | 9 exports, all `active: false`; no node references the Python pipeline | wired but inactive; no live delivery |

## Paid flows

| Provider | Build / send / poll | Guard |
|---|---|---|
| KIE clips | submit `long_pipeline.py:1821`; upload `:694` → `pipeline.py:154`; poll `pipeline.py:187` via `:1708` | reserve before send; one retry `:1894-1969` |
| JANCTION previz | estimate `:1058`, render `:1109`, idempotency key `:1113` | two attempts `:1260`; `--forma-preview` may fetch npm even with `--dry-run` (`:2344`, docstring admits it) |
| ElevenLabs TTS | `:943`; retry `:1645-1676` | voice acceptance gate; live 402 recorded as `unknown` |

## Approval, spend, ledger

| Control | Evidence | Classification |
|---|---|---|
| Budget ceiling | `min(series budget, --approve-budget)` `long_pipeline.py:2526` | wired; live-verified |
| Preflight | before approval file write `:2547` | wired; live-verified |
| Review hash gate | `:2531`; `approval_v2.py:109`; tests `test_approval_v2.py` | wired; no live v2 approval yet |
| Reserve before spend | `:550`, `:1817` | wired; tests `LedgerTests` |
| Settle actuals | `:593`, `:1334`, `:1719` | wired; live-verified (short-002 ledger) |
| Unknown outcome | stops run `:620`, `:1823`; reconcile CLI `:2601` | wired; live-verified on a 402 |

## Cache and timeline

- Upload keys: `run_uuid/ordinal/generation/sha` (`:681`), safety-window refresh `:708-726`.
- Clip/previz/voice bindings are sha-bound (`:1146`, `:1515`) — substitution refused.
- **Defect (reproduced by reading `assembly_v2.py:61`)**: `assemble` reuses
  `assembly/seg-NN.mp4` when its **frame count** matches, then records the *new* source hash
  (`:70`) without comparing it to the segment's provenance. `check` validates the segment
  against that freshly written record (`:132`), so a re-promoted candidate of equal duration is
  silently replaced by the old footage. No test covers changed-candidate reuse.
- Timeline: legacy fixed total `48 + 32×360 + 48 = 11,616` frames (`long_pipeline.py:44`);
  v2 variable plan `assembly_v2.py:22`, per-shot `int(duration*fps)`, frame-exact test
  `test_shot_qa.py:AssemblyTests.test_mixed_duration_is_frame_exact_and_resumes`.

## Dashboard, n8n, publishing

- Dashboard reads `ledger.json`, `approval.json`, `long-run.json`, `uploads.json`,
  `assembly.json` (`main.rs:997-1056`); request guards: Host/DNS-rebind, Origin,
  `sec-fetch-site`, `X-Cockpit: 1` on POSTs (`main.rs:202, 236-277, 1104`); redaction of four
  secret names (`:298-344`).
- n8n: 75 credential blocks, **all `{id,name}` references, zero literal credential fields**.
  39 disabled nodes, all in `evolution_video`. One dangling connection in `Veo3longVideos`.
- Duplicate-publish risk: `nanobananHailu` is a pre-Brightbean twin of `imagevideo2026`
  (`README:72`); enabling both double-posts. `sora2` fans out to 9 channels with no visible
  idempotency key; `imagevideo2026` has one (execution id + platform + mode, `:950-1024`).
- `YoutubeRepost.json:210` runs `yt-dlp --no-check-certificate` — TLS verification disabled.
- Publishing: Brightbean posts wired inside inactive workflows; Blotato posts disabled;
  native YouTube upload present but inactive. Dashboard has no publish route: none of the 16
  routes listed at `main.rs:1501-1517` publishes, and the media route (`main.rs:958-980`) only
  serves approved files.

## Unverified / blocked

- Dashboard browser screenshots (not run; see `test-baseline.md`).
- n8n runtime behavior (inactive; live instance is the source of truth per `README:86`).
- `--forma-preview` dry-run purity.
