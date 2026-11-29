# Independent review: 8-minute voiceover pipeline and Kodak episode

Date: 2026-11-29, Europe/Paris  
Author: Codex — independent reviewer  
Verdict: **REVISE**  
Branch: `main`  
Reviewed HEAD: `6aa999ca5c1f67b8d6bbbc94705743175f96ff10`  
Base: `f62a408`  
Findings: **14 — 2 high, 10 medium, 2 low**

## Summary

HEAD matches 6aa999ca5c1f67b8d6bbbc94705743175f96ff10 on main. The requested offline unittest suite passed: 58 tests, no failures or skips. The plan and script approval hashes match the current files, and archived reviewer artifacts support the recorded review rounds, finding IDs, approval verdicts, and failed script-review attempt. The Kodak series preserves all 32 narration strings exactly. Nevertheless, material implementation defects remain in Windows locking, previz provenance, crash recovery, preflight budgeting, and reporting. The disclosed JANCTION retry and actual-cost gaps are still unresolved requirements; disclosure and passing unit tests do not establish implementation approval. No source or Markdown files were edited during the review, and no network, provider, rendering, TTS, or paid operation was performed.

This document records the complete independent review. The user's subsequent documentation request authorizes this Markdown report and a reference in the existing review log. No fixes, additional test runs, live validation, or spending are performed as part of documenting the review.

## Files and commits in scope

Commits: `ce69cf4` (plan/research, also within the requested range), `32691f8` (orchestrator), `6c4fe3d` (card-colour guard), `fed330e` (reviewed script and recovery fixes), and `6aa999c` (Kodak series input).

- `pipelines/blender_kie/long_pipeline.py`
- `pipelines/blender_kie/pipeline.py`
- `pipelines/blender_kie/tests/test_long_pipeline.py`
- `pipelines/blender_kie/tests/fixtures/series_8min.json`
- `pipelines/blender_kie/series/business-collapse-001/series.json`
- `PLAN-8MIN.md`
- `PLAN-8MIN-REVIEW.md`
- `pipelines/blender_kie/README.md`
- `pipelines/blender_kie/series/business-collapse-001/script.md`
- `pipelines/blender_kie/series/business-collapse-001/REVIEW.md`
- `web-articles/404_This_page_could_not_be_found/404_This_page_could_not_be_found.md`
- `web-articles/docs.kie.ai/docs.kie.ai.md`
- `web-articles/MAGI-2_—_API_reference/MAGI-2_—_API_reference.md`

Related existing validation, scene-builder, and test code was read. Relevant installed JANCTION CLI source was inspected without executing it. Archived local reviewer artifacts referenced by the logs were read under `C:\Users\Y.CHEHBOUB\AppData\Local\Temp\`.

## Findings
### BCR-001 — Windows lock acquisition and release use different byte regions

**Severity:** high  
**Location:** `pipelines/blender_kie/long_pipeline.py:293`

**Evidence:** run_lock opens the persistent lock file with a+, then calls msvcrt.locking without seeking to a fixed position. An existing file opens at EOF, so later resumptions lock a byte after the previous PID rather than the same byte used by the first owner. Unlocking nevertheless seeks to byte zero at lines 314-315. Acquisition and release therefore use different regions on subsequent runs, and the intended mutual-exclusion protocol is not reliable. Concurrent execution would also invalidate the assumptions behind the shared ledger and fixed .tmp filenames. PLAN-8MIN-REVIEW.md:173 describes this change as exclusive OS-held locking, but the Windows implementation does not consistently lock and unlock the same region. This finding is from static inspection; no concurrent-process reproducer was run.

**Fix:** Use a fixed byte and seek to it before both acquisition and release. Keep diagnostic PID writes separate from the locked region, or use a tested cross-platform locking implementation. Add Windows concurrent-process tests covering an existing nonempty lock file, competing resumptions, process termination, and successful release.

### BCR-002 — Previz reuse trusts local media properties without verifying provenance

**Severity:** high  
**Location:** `pipelines/blender_kie/long_pipeline.py:886`

**Evidence:** stage_previz accepts any file passing previz_ok and immediately continues. It does not compare that file with the SHA256 recorded under providers.previz, require a matching provider entry, or verify its shot provenance. An open intent is even committed from the local file's existence at lines 887-889. A missing or substituted previz binding is therefore treated differently from the carefully verified KIE clip binding. _kie_payload at line 1105 subsequently uploads those bytes, and check_run at line 1402 checks only previz media properties. Replacing a previz with another valid 360-frame file can silently change the reference used for a later paid KIE task.

**Fix:** Apply accepted-artifact provenance verification to previz files before skipping or uploading them. Require the recorded ordinal, provider job, scene/spec identity, and artifact hash to agree. If a binding is missing, recover from the recorded JANCTION job or stop for reconciliation; do not adopt local bytes as proof of provider completion. Add replacement and missing-binding regressions.

### BCR-003 — A crash after recording KIE attempt-1 failure strands the remaining retry

**Severity:** medium  
**Location:** `pipelines/blender_kie/long_pipeline.py:1267`

**Evidence:** A crash between release(ledger, key1) and recording attempt 2 strands KIE recovery. The terminal-failure path persists a1 as committed with zero cost at lines 1287-1288 or 1312-1313, before submitting a2. On resume, an existing committed a1 with no a2 enters lines 1267-1272 and polls the already failed task. That exception is not handled as eligibility for the remaining retry. This contradicts the broad reconstruction claim for 8MIN-033 in PLAN-8MIN-REVIEW.md:167.

**Fix:** Persist an explicit terminal-failed outcome distinct from successful commitment. Reconstruct the next action from that outcome and both attempts: reserve and submit a2 only when a1 is confirmed failed and a2 does not exist. Test a crash immediately after persisting a1 failure and immediately before reserving a2.

### BCR-004 — Resume preflight does not calculate remaining authorization or every retry

**Severity:** medium  
**Location:** `pipelines/blender_kie/long_pipeline.py:1568`

**Evidence:** _preflight compares pending cost plus retry reserve with the original approved budget, without subtracting already committed spending or outstanding reservations. A resumed run can pass this check despite lacking enough remaining authorization to finish; per-request reserve then stops it only after additional partial work has been purchased. In addition, pending_work at lines 1523-1526 treats any provider ID or committed KIE entry as requiring no new submission, including a terminally failed a1 that still needs an a2 request. Provider-balance preflight can consequently omit that retry.

**Fix:** Calculate remaining authorization from ledger_state and classify pending work by outcome and next action, separating recovery from a new retry. Check committed spend, outstanding reservations, additional work, and the intended retry allowance together without double-counting existing holds. Add resumed-budget and failed-a1/pending-a2 quota tests.

### BCR-005 — JANCTION attempt 2 remains unimplemented

**Severity:** medium  
**Location:** `pipelines/blender_kie/long_pipeline.py:884`

**Evidence:** The JANCTION attempt-2 path remains absent. stage_previz always constructs the default a1 key, and render failures at lines 917-923 propagate while preserving that same intent. Resuming a confirmed terminal failure reuses a1 instead of creating the approved second attempt. This is accurately disclosed as 8MIN-037 at PLAN-8MIN-REVIEW.md:175 and :202, but it still does not implement PLAN-8MIN.md:175 or :235.

**Fix:** Implement outcome-aware JANCTION recovery and a separately reserved a2 operation after confirmed terminal failure, retaining both jobs and enforcing the two-attempt limit. Continue using the same key for an unresolved submission. Alternatively, obtain a separately reviewed plan revision explicitly removing the retry requirement.

### BCR-006 — JANCTION estimates can be recorded as settled actuals

**Severity:** medium  
**Location:** `pipelines/blender_kie/long_pipeline.py:934`

**Evidence:** JANCTION accounting uses parsed gpu_seconds only when present; otherwise it commits ceiling_usd as if it were settled spending. The ledger does not distinguish that fallback estimate from an authoritative actual. The resume shortcut at lines 887-889 can also commit the reservation without attempting usage reconciliation. PLAN-8MIN-REVIEW.md:203 discloses the conditional reconciliation, but acceptance criterion 8 and the reservation/actuals descriptions still require a reliable distinction. min(actual_usd, ceiling_usd) also conceals any disagreement rather than recording it.

**Fix:** Store reservation, provisional estimate, and settled actual as distinct fields with an explicit cost status/source. Reconcile completed jobs from authoritative provider billing information when available; otherwise retain an explicitly unresolved or estimated amount. Record and flag a provider amount exceeding the reservation instead of silently clipping it.

### BCR-007 — Failed runs do not receive the promised consolidated report

**Severity:** medium  
**Location:** `pipelines/blender_kie/long_pipeline.py:1598`

**Evidence:** The consolidated write_report call occurs only after all stages and assembly succeed. Earlier record_provider calls create fragments of long-run.json, but an unknown submission, failed TTS operation, or interrupted render exits before the report receives the snapshot hash, approval, ledger, upload generations/expiry, and consolidated segment information. Those details may exist in separate control files, but acceptance criterion 8 specifically promises them in long-run.json. The unknown-submission regression at tests/test_long_pipeline.py:205 checks ledger.json only and does not detect this reporting gap.

**Fix:** Checkpoint the audit report throughout execution and on failure, preserving the original exception. Report generation must tolerate missing or invalid partial media and record stage/outcome status without requiring successful ffprobe calls. Test unknown submissions and failures at each stage against the resulting report.

### BCR-008 — UNC music paths escape the local-only, offline validation contract

**Severity:** medium  
**Location:** `pipelines/blender_kie/long_pipeline.py:162`

**Evidence:** The local-only music check rejects strings containing :// but accepts Windows UNC paths such as \\server\share\track.mp3. Path.is_file at line 165 then attempts filesystem access. command_plan invokes this validation even for --dry-run at line 1544, so an untrusted series can cause network-share access before any paid-run approval, contrary to the no-network dry-run contract. On Windows, such access can also involve outbound authentication. No UNC access was performed during this review.

**Fix:** Reject UNC and other network filesystem paths before any stat/open operation, and constrain music to an explicitly permitted local asset location. Add a negative dry-run test with filesystem access mocked to fail if an unapproved network path reaches it.

### BCR-009 — Colour validation can fail only after the paid stages

**Severity:** medium  
**Location:** `pipelines/blender_kie/long_pipeline.py:623`

**Evidence:** The new make_card fullmatch guard is stricter than the validation performed before spending. build_scene.py:8 and :80 use a regex ending in $ with match(), which accepts six hexadecimal digits followed by a final newline. A palette ground value such as '#112233\n' therefore passes validate_series and scene generation, but fails make_card when assembly begins after the paid stages. The new test at tests/test_long_pipeline.py:420 uses '#00000\n', which contains only five digits and does not cover this discrepancy.

**Fix:** Apply the same strict full-string colour validation during series validation, before any provider call. Add a six-digit-plus-newline regression through validate_series, as well as the existing sink-level injection tests.

### BCR-010 — Audio verification can accept metrics from a failed ffmpeg analysis

**Severity:** medium  
**Location:** `pipelines/blender_kie/long_pipeline.py:699`

**Evidence:** mean_volume ignores the ffmpeg return code and accepts any parsable mean_volume value. integrated_loudness at line 728 likewise accepts a parsable LUFS value without checking whether analysis succeeded. A failed or partially decoded analysis can therefore supply an acceptable metric. black_runs correctly checks returncode at line 717, so failure handling is inconsistent across the final validators. The volume/loudness unit coverage does not exercise nonzero analysis exits.

**Fix:** Require successful ffmpeg completion before accepting volume or loudness measurements, and reject missing or non-finite metrics. Add mocked nonzero-exit cases containing otherwise acceptable metric text and verify that voice validation and final checking fail closed.

### BCR-011 — Automatic reference URLs bypass the documented CDN boundary

**Severity:** medium  
**Location:** `pipelines/blender_kie/long_pipeline.py:525`

**Evidence:** _url_reachable performs a HEAD request on the cached upload URL with allow_redirects=True. ensure_reference stores and later trusts the upload helper's returned URL without applying the existing CDN validator. _kie_payload at line 1105 then forwards that URL as the video reference. The explicit series references are allowlisted by build_scene, but the automatic upload/cache path is not. An unexpected returned URL, restored cache entry, or redirect can therefore escape the documented reference-host boundary.

**Fix:** Validate returned and cached reference URLs against the permitted HTTPS CDN policy before probing, storing, or forwarding them. Disable automatic redirects or validate each redirect destination. Add mocked tests for private hosts, credentials in URLs, unexpected ports, and redirects leaving the allowlist.

### BCR-012 — Blanket closure statements overstate the verified implementation

**Severity:** medium  
**Location:** `PLAN-8MIN-REVIEW.md:164`

**Evidence:** The statement that all 15 findings were accepted and addressed is broader than the implementation supports: 8MIN-037 is expressly unimplemented at line 175, the Windows implementation of 8MIN-036 still has the locking defect above, and 8MIN-038 retains provisional accounting. The earlier claim at lines 149-150 that check verifies card frames is also unsupported: check_run checks previz, clips, and final media but never inspects title.mp4 or outro.mp4. The disclosure of unreviewed fixes at line 200 is accurate and should not be interpreted as implementation approval.

**Fix:** Append a current disposition matrix separating implemented, partially implemented, open, and runtime-unverified requirements, with evidence for each. Correct the card-check claim or implement and test it. Preserve the append-only history and the valid, narrowly scoped plan/script approval records.

### BCR-013 — The accounting regression does not independently test production finalization

**Severity:** low  
**Location:** `pipelines/blender_kie/tests/test_long_pipeline.py:405`

**Evidence:** test_recovery_settles_provider_charge_not_the_reservation replaces _finish_kie_clip with a fake that itself commits the desired provider-derived amount. It correctly detects premature commitment by the caller through the intent-state assertion, but it would still pass if the production _finish_kie_clip always committed the reservation. The final $0.30 assertion therefore does not independently verify production finalization/accounting. The test suite also contains no process-lock regression covering BCR-001.

**Fix:** Keep the caller-state regression, but exercise the real finalization helper with poll_task, download, normalization, and probing mocked below it. Assert the resulting persisted ledger and binding. Add the missing locking and crash-boundary coverage rather than treating the aggregate test count as evidence for those behaviors.

### BCR-014 — The first-photograph claim is stronger than its supporting fact note

**Severity:** low  
**Location:** `pipelines/blender_kie/series/business-collapse-001/script.md:28`

**Evidence:** The opening narration says Sasson recorded 'the first digital photograph', while the supporting fact note at script.md:161 establishes a first digital camera. Those are different first-occurrence claims, and the provided notes do not substantiate the stronger photograph claim. The matching approval hash establishes which text was reviewed, not factual support for that stronger assertion. Historical priority was not researched because network access was prohibited.

**Fix:** Qualify the narration to describe the camera recording an image on cassette, or provide primary evidence for the stronger first-photograph claim. Any text change must update the series narration identically and receive the new review required by the script's approval pin.

## Acceptance criteria 1–9

Statuses describe code and offline evidence. They do not certify unobserved live provider or media behavior.

### Acceptance criterion 1

AC1 — met for the specified input contract: long_pipeline.py:128 validates 32 entries, 15-second timing, 24 fps, dimensions, IDs, case-insensitive uniqueness, narration bounds, and derived scene validation. derive_scene_spec at line 196 injects timing without changing the source series. Relevant validation and derivation tests pass.

### Acceptance criterion 2

AC2 — met at the offline planning level: long_pipeline.py:217 and :241 produce 32 JANCTION jobs, 32 KIE tasks, 32 TTS requests, narration counts, and timeline values. Independent arithmetic from the fixture gives 7,160 characters and $16.78; Kodak gives 6,505 characters and $16.65. Both fit the configured $20 baseline budget. These are estimates, not observed bills.

### Acceptance criterion 3

AC3 — partly met: command_plan at long_pipeline.py:1543 performs no provider request, and test_long_pipeline.py:92 exercises it with both network helpers blocked. The UNC music-path issue in BCR-008 prevents an unconditional no-network guarantee for arbitrary dry-run input.

### Acceptance criterion 4

AC4 — partly met: long_pipeline.py:1556 checks binaries, keys, disk space and balances, and command_render at :1606 persists bounded approval. Resume preflight does not correctly account for remaining authorization or every pending retry; see BCR-004.

### Acceptance criterion 5

AC5 — partly met: constants at long_pipeline.py:31 define 360 frames per segment, 48 per card and 11,616 total. normalize_video at :594 and make_card at :622 probe their outputs, and assembly checks final frame count at :1383. Tests assert timeline arithmetic and encoding-command structure, but mock the media tools. No actual frame-normalized output was verified, and standalone check omits individual card verification.

### Acceptance criterion 6

AC6 — partly met: long_pipeline.py:1392 checks dimensions, fps, duration, codecs, stereo, voice bindings, black runs, loudness, final hash and segment metadata. Black detection rejects story overlaps of at least 0.5 seconds. Volume/loudness analysis does not reject every failed analysis process. Mapping tests verify supplied metadata lists; they do not independently establish the contents/order of an encoded final timeline.

### Acceptance criterion 7

AC7 — partly met: snapshot SHA verification at long_pipeline.py:358, run_uuid operation keys at :376, submission intents, unknown-outcome stops, and KIE upload generation/expiry refresh are implemented. Existing upload tests cover reuse, expiry, changed bytes and unreachable URLs. Windows locking, previz provenance and the failed-a1 crash window remain defective. Upload timing uses the local clock rather than returned uploadedAt metadata.

### Acceptance criterion 8

AC8 — partly met: approval.json, ledger.json and uploads.json preserve important control data; provider IDs and voice/clip bindings are recorded. write_report at long_pipeline.py:1465 consolidates ledger, uploads, hashes, attempts and paths only after assembly. Failure-time long-run.json completeness and authoritative JANCTION actuals remain incomplete.

### Acceptance criterion 9

AC9 — met for the supplied offline suite: 58 tests passed in 0.281 seconds with no failures or skips, comprising 40 long-pipeline tests and 18 existing tests. The isolated unittest invocation was captured directly from an explicit Python interpreter after the shell reader suppressed stderr. Existing tests provide useful validation and helper checks, but do not establish concurrency safety, all recovery transitions, provider behavior or real media correctness.

## Verified coverage and review history

- Scope: inspected f62a408..6aa999c, including the additional ce69cf4 plan/research commit in that range, all four named implementation/content commits, the specified code/tests/data, all five descriptive Markdown files, and the three added research Markdown captures. The two 404 captures do not establish provider capabilities; MAGI-2 is outside the implemented pipeline.

- History and approvals: archived runner results confirm plan rounds 1-4 with 8, 4, 1, and 0 findings; round 4 APPROVED. They confirm two fresh inspection sessions returning REVISE with 18 findings, 8MIN-014 through 8MIN-031, and 15 findings, 8MIN-032 through 8MIN-046. Recorded CLI version, model, effort, and earlier revision hashes match the runner metadata.

- Current SHA256 pins: PLAN-8MIN.md equals 2b43b5a6c2de89f238386e1091253bc4676c77e6c02f0b6c274f5105393b21e1. The Kodak script equals eab53947af258f7c04796da55ff508c7a7400f188baaf6a32f0e6b8d2b72dfd4. These are supported plan/script approvals, not a passing inspection of the completed orchestrator.

- Script review history: archived records confirm round 1 REVISE with BC-001 through BC-010; round 2's runner failed with websocket diagnostics while its captured reply contains REVISE with BC-003 and BC-011; round 3 resumed the successful round-1 session and returned APPROVED with no findings. Embedded historical narration counts match REVIEW.md: 1,015 words/6,441 characters initially and 1,018 words/6,505 characters after revision.

- Test-count history: commit 32691f8 contains 37 new tests plus 18 existing tests, matching 55. Commit 6c4fe3d adds the colour test, making 56. Commit fed330e adds the two clip-recovery regressions, making 58. The documented 57-test count describes an intermediate script-review state; it is not the current suite count.

- Kodak data: series.json contains 32 sequential shot IDs, narration identical to all 32 script lines, 1,018 words, 6,505 characters, and 26-38 words per segment. Camera moves are limited to orbit, pan, push and static. All colours are valid hex values, the four palettes cycle correctly, voice_id remains REPLACE_ME, and music is absent. Replacement of the placeholder is correctly required before a real run.

- Security and interpolation: generated bpy source interpolates validated timing/dimensions, numeric colour tuples and fixed camera-position tuples; free-form narration and visual prompts are not inserted as executable Python. Subprocesses use argument lists, and upload names derive from run UUID, ordinal, generation and artifact hash. No direct shell/Python injection was identified in that intended interpolation surface. Local-file and URL-boundary gaps are identified separately above.

- Shared-helper compatibility: pipeline.py's only change adds optional remote_name to upload_to_kie; its default basename behavior and single-shot defaults are retained. The current approved script's padding description agrees with assembly padding each voice slot to 15 seconds. Detailed sets/props remain KIE prompt requests; the actual Blender generator remains a ground/capsule/cube blockout.

## Test execution

Requested working directory: `pipelines/blender_kie`.

```text
python -I -m unittest discover -s tests -v
```

Confirmed captured result:

```text
Ran 58 tests in 0.281s

OK
```

No failures or skips were reported. The explicit interpreter used to capture output was `C:\Users\Y.CHEHBOUB\.agent-reach-venv\Scripts\python.exe`, with the same isolated unittest arguments and the requested working directory. The shell reader initially suppressed stderr; direct subprocess capture confirmed the real suite output.

## Limitations and work not performed

1. No network access, provider calls, account queries, render jobs, TTS synthesis, uploads, downloads or paid operations were performed. No JANCTION CLI or ffmpeg/ffprobe executable was run.

2. No source or Markdown files were edited during the review and no commits were created. The final tracked working-tree and staged diffs were empty at the end of the review. The authorized unittest suite used its normal temporary test artifacts. This later documentation step adds this report and an attributed reference in the existing review log only.

3. Only the supplied unittest suite was executed. No additional concurrent-process, crash-injection, UNC, SSRF or real-media reproducer was run. Findings about those cases are based on the cited control flow and input boundaries.

4. The standalone plan CLI was not separately executed. Dry-run figures were checked through the supplied tests, source inspection and arithmetic over the actual JSON files. Historical 55/57-test executions were not rerun at old revisions.

5. Current approval hashes were checked against actual file bytes. Older pins and review verdicts were checked against the archived runner results; original user authorization for the historical build was not independently established from those reviewer artifacts.

6. No long-form run directory or assembled Kodak video was present at the inspected expected run paths: runs/business-collapse-001 and pipelines/blender_kie/runs/business-collapse-001. Actual frame counts, audio timing, loudness, visual quality and production recovery remain unverified. Repository evidence cannot prove that no historical provider call occurred anywhere.

7. Provider pricing, refunds, idempotency retention, quotas, upload lifetime, account permissions, voice availability and current API contracts were not verified live. Cost figures remain estimates based on the implementation's assumptions.

8. Kodak historical facts were checked for correspondence with the supplied notes and review records, not independently researched. No external factual-accuracy certification is given.

## Handoff

The verdict remains **REVISE**. This document records findings and suggested fixes. It does not authorize implementation, live testing, or spending. Under the repository's fixed roles, Claude can implement if requested, and Codex can review the resulting changes. Future verification should identify the reviewed commit and distinguish offline proof from provider/media behavior that remains unverified.
