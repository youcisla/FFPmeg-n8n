# Audit: pipeline cockpit (dashboard/) and Blender/KIE pipeline (pipelines/blender_kie/)

HEAD a36f351, 2026-12-09. Read-only: no repo edits, no paid calls, git status clean.

## 0. Scope and what could not be verified

Two limits on the evidence:
- **Rust not verified.** `cargo` is not installed, so `cargo test`, `clippy`, `fmt` and `build` were not run. All Rust findings come from reading code.
- **Real run not inspected.** `pipelines/blender_kie/runs/` is gitignored and absent from this checkout. The real run `2026-12-06-a` and its ledger could not be inspected.

Credential exposure: a scan of `.env.example` printed its line 14 (a 20-character, ID-shaped value) to tool output unredacted. The value is not repeated anywhere in this report.

| Check | Result |
|---|---|
| Python `unittest` | 116 tests, 1 error: `tests/test_short_pipeline.py:158` raises `FileNotFoundError`; ffmpeg is missing and there is no skip guard |
| Node interaction tests / probe tests | 16 passed / 3 OK |
| 8-minute dry-run parity | sha256 `0666430b…a741` matches. The baseline hashes CRLF stdout; an LF platform gives `c9afed25…` |
| Short dry-run | 6 shots, 2256 frames, 94 s, $3.13. Equals `dashboard/evidence/parity.txt` |
| UI | Real `dashboard/static/index.html` served by a loopback stub that calls the real offline CLI. Preflight data was synthetic; run and save were disabled. 0 console errors |

Evidence files (scratchpad, outside the repo):
- `repro_tts_resume.py`: offline repro of F1, with all provider and ffmpeg calls mocked.
- `stub_server.py`: the audit stub that served the UI.
- Screenshots: `c:\ffmpeg-SM\.playwright-mcp\audit\` (`01-focus-script-pre-1280.png`, `02-cost-plan-1280.jpg`, `03-plan-375.jpg`).

## A. Findings (C = confirmed, S = suspected)

### P0

**F1. Resuming TTS after a 4xx error makes a paid call with no reservation, and the charge never reaches the ledger.** C, bug and safety.
- **Code:**
  - `long_pipeline.py:1392` reserves only when `existing is None`.
  - `:1441-1461` sends a failed attempt-1 entry back to the attempt-1 key.
  - `:886-887` turns every 4xx, including 429, into `TtsRejected`, which `:1398-1401` releases as `failed` at $0.
- **What happens:**
  1. On resume, `reserve()`, and with it the budget check, is skipped.
  2. ElevenLabs is called, and the audio file and receipt are written.
  3. `commit()` raises `KeyError`.
  4. The next resume skips that shot, so the charge stays unrecorded.
- **Mocked repro output:**
  ```
  resume raised: KeyError 'no open intent for …-tts-01-a1'
  paid TTS calls made on resume: 1
  second resume … shot 01 entries: ['failed']
  ledger_state spent_usd 0.223 vs about 0.2676 actually requested
  ```
- **Does it hit the real run?** Suspected. The real run stopped on exactly a TTS 402, and resuming after an ElevenLabs upgrade is the obvious next step. If that ledger holds `failed`, this bug fires. If it holds `unknown`, resume stops safely.
- **Scope:** TTS only. Previz (`:1151-1165`) and KIE (`:1660`) both move to the attempt-2 key correctly.
- **Fix:**
  - Route a failed attempt 1 to attempt 2, as KIE does.
  - Make `generate` refuse any key that isn't new or an open intent.
  - Align `tts_attempts_needed` (`:1357-1358`).
  - Add a regression test: 402, then resume, then assert the ledger total.

### P1

**F2. Content approval is a document, not a gate.** C, safety.
- No code reads `script.md`, `REVIEW.md` or the reviewed hash.
- `approval.json` pins `plan_sha256`, but that is the hash of the PLAN document (`long_pipeline.py:387-393`), not the plan.
- The dashboard Save (`main.rs:851-893`) can rewrite the spoken narration after the APPROVED verdict without any warning.
- Fix:
  - Bind LF-canonical hashes of `series.json` and `script.md`, plus the verdict, to the run.
  - Have `render` refuse on a mismatch.
  - Show "approval invalidated" after any save.

**F3. Hashes never match the review record on Windows.** C, bug.
- `core.autocrlf=true` and there is no `.gitattributes`.
- The UI shows the `script.md` hash as `6f22c0d6…`; REVIEW.md records `7d049766…`, which is the LF-normalized hash.
- `series.json` has the same problem: `94e17616…` on disk versus `10129543…` reviewed.
- Fix: add `.gitattributes` (`eol=lf`), hash LF-normalized bytes, and compare parity on parsed JSON instead of stdout bytes.

**F4. The dashboard's feasibility check duplicates the CLI preflight, and it missed the failure the real run actually hit.** C, measured with synthetic data.
- The CLI refuses the ElevenLabs free tier (`:2137-2141`).
- `probe.py:37-67` never checks the tier.
- The JS in `index.html:479-517` multiplies plan numbers itself.
- With the evidence-era balances, the panel showed no ElevenLabs blocker, yet `provider-402.json` records `paid_plan_required`.
- Fix: one CLI `preflight_report` function that `_preflight` raises on, and that the probe and the UI only display.

**F5. The render confirmation shows a budget the CLI does not use.** C.
- `index.html:585` confirms the typed amount, but the CLI approves `min(series.budget_usd, typed)` (`:2184-2185`).
- Render also doesn't require a current dry-run plan (`index.html:582-585`).

**F6. Resume spends money with one click and no confirmation.** C. See `index.html:576-597`.

**F7. `render` writes approval before preflight runs.** C.
- `:2190-2191` runs `init_run` before `_preflight` (`:2153`).
- A blocked render leaves an "approved" run behind (`main.rs:333`).
- Rendering again fails with "run directory is not empty; use resume" (`:401-403`).

**F8. There is no reconcile command.** C.
- At least 8 error exits say "reconcile manually", which means hand-editing `ledger.json`.
- The CLI subcommands are only plan, render, resume and check (`:2236-2266`).
- Fix: an append-only `reconcile --run --key --outcome --usd --evidence` command.

**F9. sculta, the previz mode the real run used, can't be chosen from the dashboard.** C.
- `--previz-provider` is never passed (`main.rs:654-662, 942-950`).
- So UI plans always price JANCTION: $3.13 against the measured $2.41 for sculta.
- The pipeline map hardcodes JANCTION (`main.rs:586`).

**F10. Render jobs have no lifecycle control.** S.
- **No control:** `start_job` (`main.rs:969-1041`) sets no timeout, has no cancel endpoint, and keeps logs only in memory.
- **No recovery:** a server restart loses the log, and the UI can't reattach to the job.
- **Pipe break:** the dashboard exiting breaks the child's stdout pipe, so the next `print` can crash it mid-stage.
- **UI:** Render, Resume and Check stay enabled while a job runs, and starting another job replaces the first one's log (`index.html:590-592`).

### P2

- **F11. Parity is a hand-written text file, not a test.** C. No parity test exists in any `.py`, `.rs` or `.mjs` file. Several displayed values come from parallel copies:
  - Rust `/api/prices` (`main.rs:681-718`) and the pipeline-map text with "-14 LUFS" and "14.5 s" (`main.rs:582-591`).
  - JS duration math (`index.html:282, 349`) and the word range (`:318`).
  - The JS camera list (`:157, 293`) and the feasibility multipliers.
- **F12. The validator crashes on wrongly typed fields.** C.
  - `kie: "str"` raises `AttributeError` at `long_pipeline.py:188`; a numeric `prompt` crashes at `build_scene.py:60`.
  - `probe.py:74` catches only `ValueError` and `OSError`, so the UI gets a 500 instead of a field error.
- **F13. A series with a placeholder voice can't be saved from the UI.** C.
  - The probe validates with `dry_run=False`, which rejects the placeholder.
  - Yet the UI says "PLACEHOLDER — set at run time" (`index.html:276`).
- **F14. GET endpoints with side effects can be triggered from any website.** S.
  - Only POST checks the Origin (`main.rs:170-181`).
  - `GET /api/preflight` makes authenticated provider calls, and `/api/plan` spawns Python.
- **F15. Save is a blind overwrite.** C, from code.
  - No base hash, so a concurrent edit is lost.
  - `Cargo.lock` has no `indexmap`, so every save rewrites `series.json` with sorted keys.
  - `preserve_voice` (`main.rs:291-298`) restores the whole voice object, so model, stability and similarity can't be edited.
- **F16. Run state is unreadable when it matters.** C.
  - The ledger appears as a count (`index.html:635`), with stages and `long-run.json` dumped as raw JSON (`:639`).
  - A corrupt `ledger.json` silently shows "not available" (`main.rs:270-274, 741`).
- **F17. The suite fails without ffmpeg, and the docs' test count is stale.** C. The brief still says "108 green"; 116 tests run now.
- **F18. Voice IDs are tracked in git.** C.
  - Both `series.json` files and `.env.example:14` contain them.
  - `.env.example:2` claims the pipeline doesn't parse `.env`, but `load_env_file` (`long_pipeline.py:2218`) does.
- **F19. Redaction uses a startup snapshot of 3 key names.** S. Log offsets are computed on re-redacted text (`main.rs:808-818`, `:1077`).
- **F20. KIE terminal failures are released at $0.** S. See `long_pipeline.py:1693, 1718`. If KIE bills failed tasks, spend is under-counted.

### P3

- The Rust `safe_slug` (`main.rs:61-68`) lacks the Windows reserved-name check that the Python validator has.
- `/api/state` returns the absolute repo path (`main.rs:579`).
- `npx -y sculta-3d@0.4.6` fetches from npm at render time with no lockfile, and a timeout orphans the node child (`sculta_previz.py:15, 71-76`).
- Changing the camera silently overwrites a custom camera detail (`index.html:297-300`).
- `renderPrices()` failures are not caught (`index.html:209`).
- The brief says "90 s", but 6 shots run 94 s.
- Brief line 17 records a live 402, while line 18 says the run was blocked at preflight.
- `elevenlabs_remaining` and `elevenlabs_tier` make two identical subscription calls.

### Accessibility (measured)

- **Unnamed controls:** 256 of 310 controls have no accessible name (32-shot series). Every per-shot field uses a `<label>` without `for` (`index.html:286-337`).
- **Silent status:** there are 0 live regions, so status changes are never announced.
- **Color only:** the word count turns red but its text never says it is out of range (`:318`).
- **Flat headings:** every heading is `h2`, and there is no skip link.
- **Low border contrast:** control borders are 1.34:1, below the 3:1 required for UI components. Text contrast passes: muted 5.84, warn 6.85, bad 4.67, link 4.79.
- **Focus:** keyboard focus shows only Chromium's default ring; there is no custom `:focus-visible` style.
- **375 px:** the document is 459 px wide in a 360 px viewport.
- **Navigation:** the page is 12,069 px tall with 32 shots, and Render sits at y ≈ 11,591. Feasibility appears above the plan it depends on.

## B. Parameter inventory

| Parameter | Defined | CLI | API | UI | Gap |
|---|---|---|---|---|---|
| series_id / run_id | series.json, validator :179-205 | via paths | yes | select / 2 run fields | Render ignores the typed run (`main.rs:925`) |
| budget_usd vs `--approve-budget` | :206 / :2252 | yes | yes | 2 fields | The `min()` that applies is hidden (F5) |
| fps 24, 15 s, 480×854, KIE model/480p/9:16/audio off | :182-196 | — | — | — | Fixed by design; must stay non-editable |
| voice provider / voice_id | :197-203 | — | redacted | "configured" | Never editable; tracked in git (F18) |
| voice model_id / stability / similarity | `elevenlabs_tts` :865-868 | — | overwritten | — | Range not validated; invisible in the UI |
| shot_id, narration (25-42 words), palette, prompt, camera_move/detail | :228-250, build_scene:7 | — | save | yes | Fields unlabeled; camera list duplicated in JS |
| action, negative_prompt, references, music | :209, :258 | — | pass-through | hidden | Sent to providers but never shown |
| previz provider | short_pipeline:29,40 | yes | no | no | F9 |
| `--max-yen` 40, `--forma-preview` | :2253, :2245 | yes | no | no | Should at least display |
| Prices, 10% reserve, ×2 TTS attempts, 2 GiB floor, 14.5 s, speed 1.05, -50 dB | :55-67, :1458-1474 | — | Rust copy | JS copy | F11 |
| KIE poll 900 s, create 120 s, TTS 300 s, sculta 180 s | pipeline.py:174,183; :877 | partial | — | — | OK |
| Ledger, approval, run_uuid, op keys | :396-548 | read | read | read | Never editable; needs `reconcile` (F8) |
| 3 API keys / ELEVENLABS_VOICE_ID | env, `.env` | env | booleans | badges | Voice ID variable is unused |
| COCKPIT_PORT 8787, COCKPIT_PYTHON, `--root`, DOC_ALLOWLIST (6), timeouts 60/90 s | main.rs | — | — | — | Render jobs have no timeout |

## C. Content pipeline

**How it works today:**
1. A human or agent writes `script.md` (narration, visuals, fact notes) and `series.json` (the copy the pipeline speaks).
2. Claude and Codex review rounds go into REVIEW.md. Round 3 recorded APPROVED with raw-byte hashes of both files.
3. The validator enforces structure only: shot ids, 25-42 words, palette.
4. `render` snapshots `series.json` and guards resume with the snapshot hash.

**Gaps:**
- **The hash chain is broken (F2, F3).** Nothing checks that the snapshot equals the reviewed `series.json`, and line endings change the hashes anyway.
- **Two sources of truth for narration.** `script.md` and `series.json` are matched by a reviewer, not by a test.
- **Timing is checked by word count, not speech.** 42 words at about 2.5–3 words/s runs past the 14.5 s ceiling. That is only detected after the paid call, with one retry at speed 1.05. Fix:
  - Add a character limit; real segments run 174–247 characters.
  - Calibrate words-per-second per voice from past durations.
- **Fact claims carry no sources.** REVIEW.md:320 says "without fresh external source verification". Fix:
  - Keep a claims table: claim, source, date, confidence.
  - Fail the release gate on any unsourced numeric or dated claim.
- **Missing:**
  - edit invalidation of the approval
  - a pronunciation dictionary
  - a music license record
  - an AI-disclosure flag
  - title/description review
  - a watched-final sign-off bound to the `final.mp4` sha256

## D. Required sections

**1. What a top professional would add**
- An append-only, double-entry spend journal (intent → outcome events) instead of mutable `state` fields.
- Daily reconciliation against provider billing exports.
- Fault injection at every paid call (crash before/after, 4xx/5xx/timeout, then resume). This is the test class that catches F1.
- A signed content release gate.

**2. Rawest material to start from**
- The KIE credit history, ElevenLabs usage history and JANCTION job list for run 2026-12-06-a, compared line by line with its `ledger.json`.
- The raw `long-run.json`, `approval.json` and stderr of that run.
- `git log -p series.json` after the APPROVED commit.
- The real MP3 durations, for calibration.

**3. Methods and tools**
- Hypothesis `RuleBasedStateMachine` over reserve, commit, release and resume. It enumerates crash points that hand-written tests miss.
- `mutmut` on the ledger code, to prove the tests catch a dropped `reserve`.
- An axum `oneshot` router test against the CLI on the fixture, JSON deep-equal, in CI on Linux as well.
- Playwright plus axe-core, and a keyboard-only journey script.
- `.gitattributes` plus canonical JSON hashing for every bound artifact.
- A lockfile for sculta.

**4. Independent evidence the result is right**
- Provider-side totals equal the ledger's `spent_usd` to the cent.
- A clean Linux checkout produces the same plan JSON as the dashboard.
- axe-core reports 0 serious violations, and an NVDA pass names every control.
- The `final.mp4` sha256 is recorded in the approval and matches the file that was watched.

## E. UI redesign brief

**Information architecture.** A persistent left rail that is the run state machine, plus one main panel with one primary action. Rail statuses are words first, color second:

```
[Series ▾ business-collapse-short-001] [Run ▾ 2026-12-06-a · STOPPED: voice 402]  $0.00 spent / $10.00 approved
1 Script & review   ✔ approved 12-07 · 7d04… (INVALID if series edited)
2 Series            6 shots · 1:34
3 Preflight         ✖ ElevenLabs tier free — upgrade required
4 Dry run           $3.13 · within $20 series budget
5 Approval          not approved
6 Run / resume      —      7 Check —      8 Artifacts —      9 Ledger 0 entries · 0 unknown
```

**Panels:**
- **Review:** a timeline of rounds with "hash reviewed" next to "hash now".
- **Series:** a table with one row per shot: words, characters, estimated seconds against the 14.5 s limit, camera, and palette swatches with hex text. Each row opens an inline, fully labeled editor.
- **Preflight:** a table of Check | Required | Actual | Result | Fix, filled from a single CLI preflight report.
- **Dry run:** the cost table with source and date per price, the provider select, and the totals.
- **Approval:** the operator types the effective cap, which is `min(typed, series budget)`.
- **Run:** a persistent job card with stage, shot n/N and elapsed time, plus the log tail. Resume previews the pending spend and needs confirmation.
- **Check:** each measured value next to its threshold.
- **Artifacts:** files with sha256, plus a player.
- **Ledger:** a read-only table, unknown entries first, each with its exact `reconcile` command.

**Visual system:**
- Type: 14 px body, 13 px tables, 12 px mono for ids and hashes. Headings are 18/16/14 px with proper `h1`–`h3` levels.
- Spacing and density: 4 px grid, 32 px rows, right-aligned tabular figures.
- Color: borders at least 3:1, a 2 px focus ring, and status as a word plus color (OK / BLOCKED / UNKNOWN / RUNNING).

**Avoid:**
- Decoration: decorative cards and gradients, emoji or mystery icons.
- Hidden or ambiguous controls: unlabeled toggles, hover-only actions, color-only status.
- Flow: modal mazes, one giant scrolling page.
- Raw JSON as the primary view.
- Hidden critical state: unknown entries, an invalidated approval and a held run lock must always show in the rail.

## F. Done definition and score

**Done means:**
1. Fault-injection tests prove that no paid call happens without a fresh reservation, and that ledger totals equal the mocked charges.
2. Approval binds the LF-canonical hashes of the reviewed inputs, and any edit invalidates it.
3. One CLI preflight feeds the UI, which computes nothing. An automated parity test runs in CI.
4. A `reconcile` command exists, and the ledger table shows unknown entries first.
5. Render and Resume show the effective amount and require confirmation. They are disabled while the run lock is held.
6. Jobs survive a dashboard restart.
7. axe-core reports 0 serious violations, and nothing overflows at 375 px.
8. All four checks are green, with and without ffmpeg: cargo test, clippy, fmt, Python and Node.
9. One live run in which provider billing equals the ledger.

**Score: 54/100.**

| Area | Score | Why |
|---|---|---|
| Spend safety | 13/25 | − F1, no reconcile, approval before preflight |
| Credentials | 7/10 | − voice IDs in git |
| CLI contract | 7/15 | − F4, F5, F9, F11 |
| State machines | 7/10 | − F6, F10 |
| Accessibility | 3/10 | Measured failures listed above |
| Readability | 4/10 | 12k px page, raw JSON run state |
| Security boundary | 8/10 | − F14 |
| Tests and DX | 5/10 | − F17, Rust unverified |

**Blocking findings:** F1, F2/F3, F4/F5, F6, F8, F10, and the accessibility set.

## Not covered

Skipped: the n8n workflows, `title_card/`, `forma_preview.py` internals and `pipeline.py` upload/TTL logic. They were read only where findings touched them.
