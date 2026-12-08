# Short pipeline + local dashboard — Claude/Codex record

Subject: `docs/SHORT-PIPELINE-DASHBOARD-BRIEF.md` (approved 2026-12-06).

## 2026-12-06 — Claude Code (implementation)

- Role: requirements, implementation, tests, verification evidence.
- Objective: apply the approved brief: parameterized 1-32 shot pipeline, a 90 s episode,
  a local Rust dashboard, an ADR, and evidence.
- Evidence inspected: `PLAN-8MIN.md`, `PLAN-8MIN-REVIEW.md`, `docs/PIPELINE-WORKFLOW.md`,
  `docs/CONVENTIONS.md`, `long_pipeline.py` (all 2,101 lines), `tests/test_long_pipeline.py`
  (911 lines), `pipeline.py`, `build_scene.py`, `series/business-collapse-001/*`.
- Change:
  - `long_pipeline.py`: segment count read from the series; module constants stay as 32-shot
    defaults; the long CLI keeps its exact-32 gate via `segments_range=(32,32)`; plan hash
    binds `PLAN-SHORT.md` when N != 32.
  - New `short_pipeline.py` (thin CLI), `tests/test_short_pipeline.py` (11 tests).
  - New episode `series/business-collapse-short-001/` (6 shots, 94 s, 1,325 chars, $3.14 dry
    run); REVIEW.md records local pre-checks and states independent review is pending.
  - New Rust crate `dashboard/` (axum, loopback only), `dashboard/probe.py`, ADR,
    brief, README, four screenshots.
- Verification executed:
  - `python -m unittest discover -s tests`: 105 tests pass.
  - 8-min dry run byte-identical to the pre-change baseline (sha256
    `0666430b152dd855ae1dd3baf6c13687b003367018babb15e14d2997a68ca741`).
  - Dashboard plan vs CLI plan: field-level equality, `FIELD_PARITY OK`.
  - `cargo test`: 5 pass; `cargo clippy --all-targets -- -D warnings`: clean.
  - POST without `X-Cockpit` -> 403; doc traversal -> 403; invalid narration and duplicate
    shot IDs rejected by the shared validator through `/api/validate`.
- Not done / blocked:
  - Live 90 s run: requires an explicit user-stated budget and clears only with that approval;
    JANCTION balance (100 JPY) is also below the 124.7 JPY preflight requirement.
  - Provider-402 screenshot: a 402 requires a real TTS POST; not triggered to avoid a paid
    call. The provider-error surface is evidenced with a 401 from an invalid test key.
- Next owner: Codex independent review (running), then Claude fixes findings.

## 2026-12-06 — Codex (independent review, round 1)

- Role: independent reviewer; read-only inspection of the uncommitted tree.
- Evidence inspected: the uncommitted diff, `dashboard/src/main.rs`, `dashboard/static/index.html`,
  `docs/SHORT-PIPELINE-DASHBOARD-BRIEF.md`, `PLAN-SHORT.md`, `docs/DASHBOARD-ADR.md`; it also
  ran the Python suite, Rust tests, clippy, and a JS state simulation.
- Verdict: REVISE (3 x P2), no security or spend-gate findings.
- Findings and dispositions:
  1. P2 run-state paths resolved against the repo root instead of `pipelines/blender_kie`.
     **Fixed** (Claude): `safe_run_path` now takes the pipeline directory; both call sites pass
     `pipeline_dir(&state.root)`.
  2. P2 title/budget edits were lost when `renderEditor()` rebuilt after add/remove/resize.
     **Fixed** (Claude): input handlers now write `S.model.title` / `S.model.budget_usd`.
  3. P2 the cached plan stayed visible after a successful save of different inputs.
     **Fixed** (Claude): save now calls `clearPlan()` and shows "saved — replan required".
- Verification after fixes: 7 Rust tests pass, clippy clean; re-review requested (round 2).

## 2026-12-06 — Codex (independent review, round 2)

- Verdict: REVISE (1 x P1, 5 x P2). All accepted and fixed.
- P1 — DNS rebinding could reach POST endpoints with the public `X-Cockpit` header. **Fixed**:
  middleware rejects any `Host` other than `127.0.0.1:<port>` / `localhost:<port>` / `[::1]:<port>`
  and any present `Origin` other than this server's http origin; unit-tested.
- P2 — no fresh-run workflow after a run directory exists. **Fixed**: the editor exposes the
  series `run_id` (new runs) and the run card has a separate resume/check run ID; the API accepts
  a validated `run` only for resume/check.
- P2 — feasibility showed green when balances were unavailable. **Fixed**: provider errors,
  missing binaries, and unavailable balances are now blockers.
- P2 — a slow plan response could overwrite a newer series selection. **Fixed**: plan responses
  carry a series + revision token and are discarded when stale.
- P2 — `--root .` left child processes resolving `dashboard/probe.py` incorrectly. **Fixed**:
  the root is canonicalised at startup; verified with a relative-root launch (script hash and
  validate both work).
- P2 — run state displayed stale `long-run.json` ledger totals. **Fixed**: a new probe mode
  calls the shared `ledger_state` on the live `ledger.json`; the UI shows that plus entry count.
- Verification after fixes: 8 Rust tests, clippy clean; live checks: evil Host 403, good Host 200,
  evil Origin POST 403, good Origin POST 200, ledger state `{spent 0.5, reserved 1.0}` from the
  fixture, relative-root hash `9879a6b6...` matches the episode.
- Next: Codex round 3 on the fixed tree.

## 2026-12-06 — Codex (independent review, round 3)

- Verdict: REVISE (1 x P1, 3 x P2). All accepted and fixed.
- P1 — Render could spend on saved content while the editor showed unsaved content. **Fixed**:
  render is refused while the editor is dirty, with an explicit message to save first.
- P2 — the run-id input did not write `S.model.run_id`, so a resize restored the old ID.
  **Fixed**: the handler updates the model on input.
- P2 — a save that raced an edit cleared the dirty flag for changes not on disk. **Fixed**:
  save captures id + revision and only acknowledges when both still match; otherwise it says
  "saved earlier version — save again".
- P2 — polling chains from two jobs mixed logs and duplicated offsets. **Fixed**: each chain
  captures job token + job id, discards stale responses, and the previous timer is cancelled.
- Verification: 8 Rust tests, clippy clean, Python 105, 32-shot dry run byte-identical to HEAD.
- Next: Codex round 4.

## Pending

- Codex round 4 review of the fixed tree.
- Live 90 s run remains blocked on the user's budget approval and the JANCTION balance.

## 2026-12-06 — Codex (independent review, round 4)

- Role: independent reviewer of staged, unstaged, and untracked changes; no implementation changes.
- Verdict: REVISE (1 x P1, 2 x P2).
- P1: overlapping saves can complete out of order. An older request overwrites a newer
  successful save while `S.dirty` remains false, so Render can use different content from
  the editor. Reproduced through the actual API in an isolated temporary repository using
  the real validator with controlled validation latency, and through the frontend save flow.
- P2: overlapping series loads accept stale responses. A late response can replace a newer
  selection and discard edits without another discard confirmation. Reproduced with the
  actual frontend functions and controlled response ordering.
- P2: the camera dropdown updates `camera_move` but leaves `camera_detail` unchanged.
  Confirmed that changing the first short-episode shot to static still sends its old slow-pan
  camera clause to KIE, while Blender uses the new static move.
- Verification: 105 Python tests pass; 8 Rust tests pass; clippy with all targets and denied
  warnings passes; `git diff --check` passes. The 32-shot plan stdout is byte-identical to
  HEAD in the current environment; actual dashboard short-plan JSON equals CLI JSON.
- Boundaries: no paid calls, live provider probes, or render jobs; temporary local servers
  were stopped. No pipeline or dashboard source was changed during review.
- Next owner: Claude Code to address these findings and add focused interaction regressions.

## 2026-12-06 — Claude Code (dispositions for round 4)

- P1 overlapping saves: **fixed** by serialising saves in the UI (a second save is refused while
  one is in flight; the Save button is disabled). The client is the only writer; the local
  threat model does not include a second trusted writer racing the API.
- P2 stale series loads: **fixed** with a load token; a late response for a previous selection is
  discarded before it can replace the model or clear dirty state.
- P2 camera dropdown: **fixed** by exposing `camera_detail` in the editor and updating it to the
  new move's default when it was empty or still held the previous move's default.
- Next: `cargo fmt`, rebuild, focused re-verification, then Codex round 5.





## 2026-12-06 - Codex (independent review, round 5)

- Role: independent reviewer of staged, unstaged, and untracked changes; no implementation changes.
- Objective: independently verify the current tree and prior fixes, including editor/run consistency.
- Evidence: current diff and untracked sources, project instructions, existing handoff, Python/Rust tests,
  HEAD-versus-current dry-run comparison, and controlled Node VM execution of the actual frontend functions.
- Verdict: REVISE (1 x P1, 1 x P2).
- P1: while a save is pending, switch from A to B and back to A before that save commits. A reloads
  its old disk content; the save then commits the submitted version but its revision-mismatch branch
  leaves the reloaded editor clean. Reproduced editor='old A', disk='new A', dirty=false: Render can
  therefore dispatch different inputs from those displayed. Block navigation or reconcile this state.
- P2: while a series load is pending, the previous editor remains editable. An edit made after the
  initial discard check is overwritten when the response arrives; the load token does not change on
  edits. Reproduced edit loss with dirty reset to false. Disable editing or recheck revision on arrival.
- Verification: 105 Python tests pass; 8 Rust tests pass; offline locked clippy with all targets and
  denied warnings passes; git diff --check passes; 32-shot dry-run stdout byte-identical to HEAD;
  short dry-run returns 6 shots, 2256 frames, 94.0 seconds, and $3.14.
- Boundaries: no paid calls, live balance probes, remote jobs, or render jobs. Only this handoff entry
  was appended; pipeline and dashboard source were not modified.
- Next owner: Claude Code to resolve the two interaction races and add focused regression coverage.

## 2026-12-06 — Claude Code (dispositions for round 5)

- P1 save-vs-switch race: **fixed** by refusing a series switch while a save is in flight and
  disabling the series selector for the duration.
- P2 edits during a pending load: **fixed** by capturing the editor revision when the load starts;
  if it changed when the response arrives, the response is discarded, the selector reverts, and
  the editor reports "selection changed during load — edits kept".
- Regression coverage: new `dashboard/tests/interaction.test.mjs` (Node VM over the real inline
  script) proves the save-switch refusal, the stale-load discard, and a clean load applying.
  `node dashboard/tests/interaction.test.mjs` -> "interaction tests: 3 passed".
- Next: rebuild, restart, Codex round 6.


## 2026-12-06 - Codex (independent review, round 6)

- Role: independent reviewer of staged, unstaged, and untracked changes; no implementation changes.
- Evidence: current diff and untracked sources, applicable instructions and existing handoff,
  offline Python/Rust/Node checks, and controlled Node VM execution of the actual inline script.
- Verdict: REVISE (1 x P1, 2 x P2).
- P1: a series load begun before Save can still apply during that save. Reproduced by starting
  loads B then A from dirty A, starting Save, returning the old A load, then completing Save.
  Result: disk='new A', editor='old A', dirty=false; Render is therefore allowed to use inputs
  different from those displayed. Invalidate pending loads when saving or prevent their application.
- P2: a delayed run-state response for A survives a switch to B and repopulates B's cleared
  run panel with A's approval, completed status, ledger, and artifact. Reproduced with the real
  loadRun function and controlled response ordering. Bind responses to the current series/run.
- P2: an ElevenLabs HTTP error includes the voice ID in its request URL. Verified offline with
  a synthetic requests.Response (402) and a mocked client. The pipeline persists that error in
  long-run.json and prints the traceback; run-state and job-log endpoints return these without
  the redaction applied to series reads. Sanitize both outbound error surfaces.
- Verification: 105 Python tests, 8 Rust tests, offline locked clippy with all targets and denied
  warnings, 3 interaction tests, and git diff --check pass. HEAD/current 32-shot plan stdout is
  byte-identical (sha256 0666430b152dd855ae1dd3baf6c13687b003367018babb15e14d2997a68ca741).
  Short dry-run: 6 shots, 2256 frames, 94.0 seconds, $3.14.
- Boundaries: no live balance probes, paid calls, remote jobs, or render jobs. Only this handoff
  entry was appended; pipeline, dashboard, and test source files were not changed during review.
- Next owner: Claude Code to resolve these findings and add focused regression coverage.

## 2026-12-06 — Claude Code (dispositions for round 6)

- P1 load-before-save race: **fixed**: starting a save invalidates in-flight series loads
  (`S.loadToken += 1`), so an old load can no longer apply during the save. Regression added to
  `dashboard/tests/interaction.test.mjs` (test 4).
- P2 stale run-state response: **fixed** with a run token plus a selected-series check; a late
  response for another series is discarded.
- P2 voice ID in ElevenLabs error URLs: **fixed at the root** in `elevenlabs_tts` (raises
  `ElevenLabs TTS failed: HTTP <status> <reason>` without the URL) and defence-in-depth in the
  dashboard (`redact_voice_urls` over job logs and run-state JSON, unit-tested). New Python test
  `test_tts_error_does_not_echo_the_voice_id_url`.
- Verification: 106 Python, 9 Rust, 4 Node interaction tests; clippy and fmt clean; 32-shot
  dry-run still byte-identical.
- Next: rebuild, restart, Codex round 7.



## 2026-12-06 - Codex (independent review, round 7)

- Role: independent reviewer of staged, unstaged, and untracked changes; no implementation changes.
- Evidence: current diff and untracked sources, applicable instructions and existing handoff,
  Python/Rust/Node checks, HEAD/current plan comparison, and controlled Node VM execution of
  the actual inline frontend script.
- Verdict: REVISE (2 x P2).
- P2: Save is enabled before the initial series load. Clicking it with a null model sets
  saving=true, invalidates the pending load, then throws in syncModel before the try/finally.
  Reproduced saving=true and selector disabled afterward; subsequent loads are refused.
- P2: editing during a successful save takes the revision-mismatch return before clearPlan
  and revision invalidation. The disk changes but the previous plan and successful plan
  label remain visible. Invalidate cached and pending plans for every successful write.
- Verification: 106 Python tests, 9 Rust tests, 4 Node interaction tests, offline locked
  clippy with all targets and denied warnings, and git diff --check pass. Current and HEAD
  32-shot plan output match; short dry-run is 6 shots, 2256 frames, 94.0 seconds, and USD 3.14.
- Boundaries: no live balance probes, paid calls, remote jobs, or render jobs. Only this handoff
  entry was appended; pipeline, dashboard, and test source files were not changed during review.
- Next owner: Claude Code to address these two editor lifecycle defects and add focused tests.

## 2026-12-06 — Claude Code (dispositions for round 7)

- P2 save before first load: **fixed**: Validate/Save start disabled; `save()`, `validate()`, and
  `addShot()` refuse without a model before touching any flag; `syncModel()` runs inside the
  try/finally. Interaction test 5 covers the null-model save.
- P2 successful save with newer edits left the old plan visible: **fixed**: every successful
  write now calls `clearPlan()` and shows "saved — replan required", including the
  revision-mismatch branch. Interaction test 6 covers it.
- Verification: interaction tests 6 pass; full sweep re-run next; then round 8.



## 2026-12-06 - Codex (independent review, round 8)

- Role: independent reviewer of staged, unstaged, and untracked changes; no implementation changes.
- Evidence: current diff and untracked sources, applicable instructions and existing handoff,
  Python/Rust/Node checks, HEAD/current plan comparison, and controlled Node VM execution of
  the actual inline frontend script using the existing interaction-test harness.
- Verdict: REVISE (3 x P2).
- P2: after starting Save, editing again, and starting Plan before Save finishes, the successful
  save takes the revision-mismatch branch without invalidating the pending plan token. A delayed
  pre-write plan then restores stale costs and a successful plan badge after clearPlan. Reproduced.
- P2: renderEditor resets the independent resume/check target to model.run_id. Changing a camera
  or adding/removing a shot therefore discards a manually selected older run; Resume can then
  target a different existing approved run without a dirty-state guard. Reproduced target reset.
- P2: validate does not bind responses to the submitted series/revision. A delayed successful
  response overwrites the unsaved status and marks a subsequently invalid draft valid. Reproduced
  with current budget -1 and editor status valid.
- Verification: 106 Python tests, 9 Rust tests, 6 Node interaction tests, offline locked
  clippy with all targets and denied warnings, and git diff --check pass. HEAD/current
  32-shot dry-run stdout is byte-identical; both return exit 0.
- Boundaries: no live balance probes, paid calls, remote jobs, or render jobs. Only this handoff
  entry was appended; pipeline, dashboard, and test source files were not changed during review.
- Next owner: Claude Code to resolve the three state-consistency defects and add focused tests.

## 2026-12-06 — Claude Code (dispositions for round 8)

- P2 resume/check target reset: **fixed**: the target input is initialised when a series loads,
  not on every editor redraw; interaction test 7 proves a chosen old run survives a redraw.
- P2 pending plan after a successful write: **fixed**: a dedicated `planToken` is bumped by
  `clearPlan()` on every successful write and by every plan request; responses with a stale token
  are discarded and labelled "plan superseded — replan". Interaction test 8 covers it.
- P2 validation bound to a stale draft: **fixed**: Validate captures the series id and revision;
  results for another draft or series are discarded. Interaction test 9 covers it.
- Verification: 9 interaction tests pass; full sweep next; then round 9.



## 2026-12-06 - Codex (independent review, round 9)

- Role: independent reviewer of staged, unstaged, and untracked changes; no implementation changes.
- Evidence: current diff and untracked sources, root instructions and existing handoff, shared
  validator execution, Python/Rust/Node checks, and HEAD/current 32-shot plan comparison.
- Verdict: REVISE (1 x P2).
- P2: /api/validate validates the redacted voice sentinel rather than the on-disk binding.
  For an on-disk REPLACE_ME or empty voice ID, series reads substitute REDACTED, which passes
  voice validation; Save restores the original voice and rejects the same draft. Reproduced
  offline with the real validator: placeholder rejected, redacted copy accepted. Validate
  should use the preserved binding and expose only a non-secret configuration status.
- Verification: 106 Python tests pass (the completed background run took 22.135 seconds);
  9 Rust tests and 9 Node interaction tests pass; offline locked clippy with all targets
  and denied warnings and git diff --check pass. Earlier foreground Python attempts timed
  out and are not the passing evidence. HEAD/current long-plan stdout matches byte-for-byte;
  short dry-run is 6 shots, 2256 frames, 94.0 seconds, and USD 3.14.
- Boundaries: no live balance probes, paid calls, remote jobs, or render jobs. Only this handoff
  entry was appended; pipeline, dashboard, and test source files were not changed during review.
- Next owner: Claude Code to align validation with the preserved voice binding and add a
  regression for redacted placeholder/missing voice configuration.

## 2026-12-06 — Claude Code (disposition for round 9)

- P2 validate used the redacted sentinel: **fixed**: `/api/validate` now reads the selected
  series' on-disk `voice` block, merges it into the submitted draft (same rule as save), and
  validates that. A placeholder or empty on-disk voice therefore fails Validate exactly as it
  fails Save and render, while the value is never returned. The redaction unit test now also
  covers the placeholder case.
- Next: rebuild, restart, Codex round 10.



## 2026-12-06 - Codex (independent review, round 10)

- Role: independent reviewer of staged, unstaged, and untracked changes; no implementation changes.
- Evidence: current diff and untracked sources, applicable instructions and existing handoff,
  offline Python/Rust/Node checks, HEAD/current plan comparison, dashboard/CLI plan parity,
  and an isolated runtime timeout reproduction using a fake sleeping probe.
- Verdict: REVISE (1 x P2).
- P2: run_cli's timeout drops a spawn_blocking JoinHandle without terminating its subprocess.
  The actual /api/preflight endpoint returned HTTP 500, "command timed out after 90s", after
  90.01 seconds while its Python probe remained running. JANCTION balance has no subprocess
  timeout, so a stalled command and repeated fetches can accumulate Python/JANCTION processes
  and blocking threads. Own and terminate/reap timed-out subprocesses (including descendants),
  or enforce bounded execution inside the probes.
- Verification: 106 Python tests, 9 Rust tests, 9 Node interaction tests, offline locked clippy
  with all targets and denied warnings, cargo build, and git diff --check pass. HEAD/current
  32-shot dry-run stdout matches; actual dashboard short-plan JSON equals CLI JSON (6 shots,
  2256 frames, 94.0 seconds, USD 3.14).
- Boundaries: no live balance probes, paid calls, remote jobs, or render jobs. Temporary local
  servers and the fake probe were stopped. Only this handoff entry was appended; pipeline,
  dashboard, and test source files were not changed during review.
- Next owner: Claude Code to bound subprocess lifetimes and add a timeout-cleanup regression.

## 2026-12-06 — Claude Code (disposition for round 10)

- P2 timed-out probe leaked its child: **fixed**: `run_cli` now runs the child through
  `run_with_timeout`, which polls `try_wait`, kills and reaps the child at the deadline, joins
  both pipe readers, and returns a clear error. Job subprocesses (render/resume/check) remain
  unbounded by design. The Python balance probe also gained a 60 s subprocess timeout so a
  stalled JANCTION CLI cannot outlive the 90 s dashboard deadline. New Rust test
  `timed_out_command_is_killed_and_returns` proves the call returns in ~1 s and kills the child.
- Verification: 10 Rust tests, 9 interaction tests, 106 Python tests, clippy, fmt, 8-min
  byte parity. Next: rebuild, restart, Codex round 11.

## 2026-12-06 — Claude Code (disposition for round 11)

- P2 timeout left descendants alive: **fixed**: on timeout the child's whole tree is killed with
  `taskkill /T /F` (Windows) and both pipe readers are joined through a 2 s bounded channel, so a
  surviving descendant cannot hold the caller past the deadline. The Python balance probe now
  uses `Popen` + `communicate(timeout=60)` and the same tree kill on expiry. The Rust regression
  test now spawns a grandchild that inherits stdout and asserts the helper returns under 5 s.
- Next: rebuild, restart, Codex round 12.

## 2026-12-06 — Round 12 interrupted (system memory pressure)

- The round-12 Codex review and the dashboard test server were both killed by the Claude Code
  host because the machine was critically low on memory while the session was idle. This is not
  a review result and not a code failure; no verdict exists for round 12.
- The tree at the interruption point passes all local gates: 106 Python, 10 Rust, 9 Node
  interaction tests, clippy, fmt, 8-minute dry-run byte parity.
- The round-11 P2 (timeout left descendants alive) is fixed and the new grandchild regression
  test passes; it has not yet been independently re-reviewed.
- Next owner: restart the local dashboard and the Codex review when memory allows, then record
  the round-12 verdict here.

## 2026-12-06 — Codex (independent review, round 12, restarted)

- Source: Codex output was captured by the harness, not appended to this file by Codex; this
  entry is a faithful transcription of its stated verdict and findings.
- Verdict: REVISE (2 x P2). Local gates passed: 106 Python, 10 Rust, 9 Node interaction tests,
  clippy, and HEAD-versus-current long-form dry-run equality.
- P2 — parent-exit pipe drain bypassed the deadline: if the parent exits while a descendant holds
  its stdout/stderr pipe, the unbounded reader joins exceeded the timeout (reported 6.74 s for a
  1 s deadline). **Fixed**: reader joins are now bounded on the parent-exit path, and a Windows
  Job Object with KILL_ON_JOB_CLOSE owns the child; on timeout the job is terminated and on return
  it kills any surviving descendants. New test `parent_exit_with_lingering_descendant_is_bounded`.
- P2 — stale green feasibility after a failed refresh: **Fixed**: a failed preflight clears the
  cached balances, key badges, and error list, then recomputes the neutral state. Interaction
  test 10 covers it.
- Verification after fixes: 11 Rust tests, 10 Node interaction tests, clippy, fmt clean.
- Next: rebuild, restart, Codex round 13.

## 2026-12-06 — Codex (independent review, round 13) + Claude disposition

- Source: verdict transcribed from the captured Codex review output (Codex did not append its
  entry this round).
- Verdict: REVISE (1 x P2). 106 Python, 11 Rust, 10 Node interaction tests passed; clippy and
  8-minute byte parity passed.
- P2 — a failed re-plan left the previous cost table, budget badge, and green feasibility
  visible: **fixed**: `plan()` clears the cached plan on entry and on both failure paths
  (HTTP error and no-plan output) before showing the failure message. Interaction test 11
  reproduces a funded green state followed by a failed plan and asserts the cache/badge/feasibility
  are cleared.
- Verification after fix: 11 interaction tests pass; full sweep and Codex round 14 next.






## 2026-12-06 - Codex (independent review, round 14)

- Role: independent reviewer of staged, unstaged, and untracked changes; no implementation changes.
- Evidence: current diff and untracked sources, applicable instructions and existing handoff,
  Python/Rust/Node checks, HEAD/current long-plan comparison, and controlled Node VM execution
  of the actual inline frontend script.
- Verdict: REVISE (2 x P2).
- P2: when the CLI plan exits without JSON, plan() writes stdout/stderr to plan-raw and then
  clearPlan() immediately erases it. Reproduced an exit-1 validation failure displaying only
  "plan failed (exit 1)" and raw output "-". Preserve failure diagnostics while clearing caches.
- P2: an old series' plan HTTP failure is not token-checked in catch. Reproduced planning A,
  switching to B and successfully planning B, then returning A's delayed HTTP failure: B's
  valid plan becomes null and A's error is displayed. Apply the response guards to failures too.
- Verification: 106 Python tests, 11 Rust tests, 11 Node interaction tests, offline locked
  clippy with all targets and denied warnings, and git diff --check pass. HEAD/current
  32-shot dry-run stdout is byte-identical; short dry-run is 6 shots, 2256 frames, 94.0 s, $3.14.
- Boundaries: no live balance probes, paid calls, remote jobs, or render jobs. Only this handoff
  entry was appended; pipeline, dashboard, and test source files were not changed during review.
- Next owner: Claude Code to resolve the two plan failure-path defects and add focused tests.

## 2026-12-06 — Claude Code (dispositions for round 14)

- P2 stale plan failure cleared another series' plan: **fixed**: the catch block now applies the
  same series/revision/plan-token guard as the success path before touching state. Test 12.
- P2 CLI failure diagnostics erased: **fixed**: the no-JSON branch captures `plan-raw` before
  `clearPlan()` and restores it afterwards. Test 13.
- Verification: 13 interaction tests pass; full sweep and Codex round 15 next.

## 2026-12-06 - Codex (independent review, round 15)

- Role: independent reviewer of staged, unstaged, and untracked changes; no implementation changes.
- Evidence: current diff and untracked sources, applicable instructions and existing handoff,
  offline Python/Rust/Node checks, HEAD/current long-plan comparison, and a mocked-environment
  preflight reproduction using a synthetic key (no network request).
- Verdict: REVISE (1 x P2).
- P2: provider probe errors include raw exception text. With a leading-space ElevenLabs key,
  Requests raises InvalidHeader containing the complete credential; preflight returns it in
  errors.elevenlabs, and api_preflight forwards that object to the browser. Reproduced with
  a dummy key only. Redact credential values or return credential-free errors for all providers.
- Verification: 106 Python tests, 11 Rust tests, 13 Node interaction tests, offline locked
  clippy with all targets and denied warnings, and git diff --check pass. HEAD/current
  32-shot plan stdout matches; short dry-run is 6 shots, 2256 frames, 94.0 s, $3.14.
- Boundaries: no live balance probes, paid calls, remote jobs, or render jobs. Only this handoff
  entry was appended; pipeline, dashboard, and test source files were not changed during review.
- Next owner: Claude Code to sanitize outbound provider errors and add a credential-leak regression.

## 2026-12-06 — Claude Code (dispositions for round 17)

- P2 inherited credentials missing from the scrub list / raw `SystemExit` rethrow: **fixed**:
  `load_secrets` now unions process-environment values with `.env` values (trimmed and escaped
  variants); `_execute` sanitizes `SystemExit` messages too before re-raising. New Rust test
  proves inherited env values are scrubbed.
- P2 offset bypass on job logs: **fixed**: the retained log is sanitized in full before the
  client offset is applied, and `next` is the sanitized length. Unit coverage: existing
  redaction test; offsets now consistently index sanitized text.
- P2 selector stuck on a cancelled load during Save: **fixed**: save restores the selector to
  `S.current` when it invalidates pending loads. Interaction test 14 covers it.
- Verification: 108 Python, 13 Rust, 14 interaction, 3 probe tests; clippy/fmt clean.
- Next: rebuild, restart, Codex round 18.


## 2026-12-06 — Claude Code (disposition for round 16)

- P2 credentials could still reach job logs and `long-run.json`: **fixed at the pipeline source**:
  `_execute` now writes and raises a `_redact_credentials`-sanitized message, so tracebacks and
  the persisted report never contain a key (including Requests' escaped newline form). The
  dashboard additionally loads the three configured key values from `.env` at startup (never
  returns them) and scrubs them from job logs and every run-state JSON value; the probe sanitizer
  also strips escaped variants.
- Tests: 2 new Python credential-redaction tests (108 total), 1 new Rust `.env` redaction test
  (12 total), 13 interaction + 3 probe tests; clippy and fmt clean.
- Verification: full sweep next; Codex round 17.


## 2026-12-06 — Claude Code (disposition for round 15)

- P2 provider errors could echo a malformed credential: **fixed at source**: `probe.py` now builds
  every provider error through `_error_text`, which replaces the configured key value with
  REDACTED and truncates. New `dashboard/tests/probe_test.py` covers redaction, the no-secret
  case, and truncation (3 tests pass).
- Verification: 13 interaction + 3 probe tests; full sweep and Codex round 16 next.



## 2026-12-06 - Codex (independent review, round 17)

- Role: independent reviewer of staged, unstaged, and untracked changes; no implementation changes.
- Evidence: current diff and untracked sources, applicable instructions and existing handoff,
  offline Python/Rust/Node checks, HEAD/current long-plan comparison, the actual frontend script
  under its Node VM harness, and isolated local dashboard processes using synthetic credentials.
- Verdict: REVISE (3 x P2).
- P2: load_secrets reads only .env, although pipeline children prefer inherited environment
  values. A real stage_clips Requests InvalidHeader is wrapped in SystemExit and rethrown raw
  by _execute; an isolated /api/job response exposed the inherited dummy key. Include effective
  environment credentials in scrubbing and ensure SystemExit error text is sanitized too.
- P2: /api/job slices the raw log before redacting. An offset one byte inside a known credential
  returned its unredacted suffix, even though offset=0 returned REDACTED. Reproduced through
  the actual server with a synthetic logging child. Sanitize before exposing offset slices.
- P2: Save cancels a pending series load without restoring the selector. Reproduced selecting B
  while A was current, saving before B loaded, and completing both requests: selector B,
  S.current A, dirty=false, selector enabled. Subsequent actions still target A. Restore the
  selected value or prevent conflicting actions while a series switch is pending.
- Verification: 108 Python pipeline tests, 12 Rust tests, 13 Node interaction tests, 3 probe
  tests, offline locked clippy with all targets and denied warnings, cargo build, and
  git diff --check pass. HEAD/current long-plan stdout is byte-identical (sha256 0666430b...a741).
  Short dry-run: 6 shots, 2256 frames, 94.0 s, USD 3.14.
- Boundaries: no live balance probes, paid calls, remote jobs, or render jobs. Temporary local
  servers were stopped and temporary directories removed. Only this handoff entry was appended;
  pipeline, dashboard, configuration, and test source files were not changed during review.
- Next owner: Claude Code to resolve the three findings and add focused regressions.


## 2026-12-06 - Codex (independent review, round 18)

- Role: independent reviewer of staged, unstaged, and untracked changes; no implementation changes.
- Evidence: current diff and untracked sources, applicable instructions and existing handoff,
  offline Python/Rust/Node checks, HEAD/current long-plan comparison, and controlled Node VM
  execution of the actual inline frontend script using its existing test harness.
- Verdict: REVISE (1 x P2).
- P2: a rejected series load leaves the selector on B while S.current and the editor remain A.
  loadSeries has no failure handler to restore the selection or show a recoverable error.
  Reproduced a failed A-to-B switch, then intercepted Render: visible selector B, request id A.
  Handle load failures with the same load-token guard and restore the active selection (or
  disable series-dependent actions until the selected series has loaded successfully).
- Verification: 108 Python pipeline tests, 13 Rust tests, 14 Node interaction tests, 3 probe
  tests, offline locked clippy with all targets and denied warnings, and git diff --check pass.
  HEAD/current 32-shot plan stdout matches. Short dry-run: 6 shots, 2256 frames, 94.0 s, $3.14.
- Boundaries: no live balance probes, provider calls, paid jobs, remote jobs, or render jobs.
  The Render reproduction intercepted the POST in the VM; no server or child job was started.
  Only this required handoff entry was appended; implementation and configuration stay unchanged.
- Next owner: Claude Code to handle series-load failures and add a focused interaction regression.

## 2026-12-06 — Claude Code (disposition for round 18)

- P2 failed load left the selector on the failed series: **fixed**: `loadSeries` catches API
  failures, applies the load-token guard, restores the selector to `S.current`, and reports the
  failure while keeping the previous editor. Interaction test 15 covers a failed A-to-B switch.
- Verification: 15 interaction tests; full sweep and Codex round 19 next.

## 2026-12-06 — Codex (independent review, round 19) + Claude disposition

- Source: verdict transcribed from the captured Codex output (Codex did not append an entry).
- Verdict: REVISE (1 x P2). 108 Python, 13 Rust, 15 interaction, 3 probe tests passed; clippy,
  diff checks, and long-plan byte equality passed.
- P2 — while switching A to B, Render still targeted A though B was visibly selected and loading:
  **fixed**: `loadSeries` records `pendingSeries` until the load settles; `startRun` refuses any
  action while a load is pending or the selector disagrees with `S.current`; the render
  confirmation now names the series. Interaction test 16 proves no run request is issued.
- Verification: 16 interaction tests; full sweep and Codex round 20 next.




## 2026-12-06 - Codex (independent review, round 20)

- Role: independent reviewer of staged, unstaged, and untracked changes; no implementation changes.
- Objective: review the complete current change set independently, including the latest
  pending-series run guard and prior dispositions, rather than reopening fixed historical issues.
- Evidence: current diff and untracked sources, applicable instructions and existing handoff,
  offline Python/Rust/Node checks, HEAD/current long-plan comparison, and an isolated local
  dashboard process built from the current source.
- Verdict: APPROVED for this code review; no actionable findings identified. This does not
  approve a paid run, certify rendered media or billing, or independently approve episode facts.
- Verification: 108 pipeline tests, 13 Rust tests, 16 Node interaction tests, 3 probe tests,
  locked offline clippy with all targets and denied warnings, cargo build, and diff checks pass.
  HEAD/current 32-shot plan stdout is byte-identical (SHA256 0666430b...a741). The actual
  dashboard short-plan object exactly equals CLI JSON: 6 shots, 2256 frames, 94.0 s, USD 3.14.
  Both series read with script hashes and redacted voice IDs; foreign Host returns HTTP 403.
- Reasoning: the parameterized core retains the long CLI contract, the dashboard delegates
  validation and spending to that core, and the latest run guard is covered by the interaction
  regression. No new defect meeting the review threshold was established.
- Boundaries: no live balance probes, provider calls, paid jobs, remote jobs, or render jobs.
  The temporary local server was stopped. Only this required handoff entry was appended;
  pipeline, dashboard, tests, and configuration source were not modified during review.
- Remaining blockers / next owner: Claude Code may report the code-review approval; a live run
  still requires explicit user budget approval and the separately documented episode-review gate.

## 2026-12-06 — Claude Code (disposition for round 20)

- Codex round 20 returned APPROVED with no actionable findings; Codex appended its own handoff
  entry directly (above).
- Actions: marked the independent-review item complete in
  `docs/SHORT-PIPELINE-DASHBOARD-BRIEF.md`. Re-verified both 8-min plan files hash to
  `0666430b152dd855ae1dd3baf6c13687b003367018babb15e14d2997a68ca741` (archived in
  `dashboard/evidence/parity.txt`), then removed the five root scratch files and
  `.playwright-mcp/`. Stopped the local dashboard process.
- The live 90 s run item remains unchecked and blocked: the pipeline rule requires an explicit
  user-stated budget, none was stated, and the preflight JANCTION balance (100.0 JPY) is below
  the run requirement (124.74 JPY). The provider-402 screenshot was not forced because it
  requires a paid TTS call.
- No source change in this step; the round-20 verification is the final evidence set.

## 2026-12-07 — Claude Code (episode review gate + live-run approval state)

- Episode content review (the gate named in REVIEW.md) ran three independent Codex rounds:
  round 1 REVISE (5 findings), round 2 REVISE (2 findings), round 3 APPROVED with no findings.
  All findings were real and fixed in `script.md`, `series.json`, and the fact notes:
  unsupported store promise, unverified late-fee claim, offer/motive qualification,
  "unwillingness to change" overstatement, voice-metadata mismatch, the per-day charging rule,
  and the "stores closed" implication. `REVIEW.md` records every round append-only.
- Final episode state: script sha256 `7d049766…e77fd9`; words 36,31,37,31,35,37; 1,244 chars;
  dry run $3.13; 2,256 frames / 94.0 s. Dashboard-vs-CLI plan parity re-ran on the final
  content: `FIELD_PARITY True`, exit 0. `dashboard/evidence/parity.txt` carries the re-check;
  `dashboard/evidence/plan-normal.png` retaken from the live dashboard on the final content.
- Brief updated: episode item checked with the APPROVED verdict; the independent code-review
  item had already been checked at Codex round 20.
- Live 90 s run: the user stated a **$10 budget cap** on 2026-12-07. No paid call has been
  made. Live preflight at 2026-12-07T00:41+0100: keys present; KIE 1402.5 credits;
  ElevenLabs 10,000 chars; JANCTION 100.0 JPY. The render gate requires
  113.4 x 1.1 = 124.74 JPY and exits before spending, so the run stays blocked until the
  JANCTION balance is topped up by at least 24.74 JPY.
- No source changes in this step; no provider called.

## 2026-12-07 — Claude Code (sculta previz provider; first live run)

- Per the user's direction ("use sculpta to generate our 1st video"), added a local previz
  provider. New `pipelines/blender_kie/sculta_previz.py` renders the blockout still with
  sculta-3d (`npx -p sculta-3d@0.4.6`, external GPL-3.0 subprocess, no vendoring) and turns it
  into the 360-frame 480x854 24 fps previz clip with ffmpeg (push/pan/orbit/static proxies).
  A revision-tagged record lets local previz re-render on code changes without touching paid
  state.
- Provider plumbing: `--previz-provider janction|sculta` on plan/render; approval.json pins the
  provider; resume reads it; `estimate`/`plan_summary` zero the JANCTION units only in sculta
  mode; `_preflight` requires npx instead of janction-render and skips the JANCTION key and
  balance gate; `pending_work` ignores local previz. Default (janction) output stays
  byte-identical: long-plan sha256 `0666430b…a741` re-verified after the change.
- Tests: 116 offline Python tests pass (7 new sculta/402 tests). Dry run in sculta mode:
  6 KIE tasks, 432 credits, 1,244 chars, $2.41, zero JANCTION.
- Live run `runs/business-collapse-short-001/2026-12-06-a` with `--approve-budget 10
  --previz-provider sculta`: all six previz clips rendered locally and recorded; the run
  stopped in the ElevenLabs stage with a real HTTP 402. Diagnostic probes (1 char, configured
  and default voices) both return `paid_plan_required`: "Free users cannot use library voices
  via the API." Subscription tier is `free` with 0/10,000 characters used. Evidence:
  `dashboard/evidence/provider-402.json`. No KIE call and no paid charge occurred.
- Defect fixed from the live failure: a definite 4xx TTS rejection used to be marked
  `unknown`, wedging resume. It now releases the reservation with the HTTP status as a
  failed entry; 5xx/network errors still stop as unknown. The existing run's 402 entry was
  reconciled to failed/$0 with the provider evidence.
- Blocked: narration needs a paid ElevenLabs plan. After upgrade, `resume` re-renders stale
  previz locally, generates voice, runs the six KIE tasks, assembles, and checks. KIE 1402.5
  credits and the $10 cap are sufficient; expected spend about $2.41.
