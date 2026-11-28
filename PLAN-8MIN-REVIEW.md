# PLAN-8MIN review log

Append-only. Do not rewrite prior entries.

## 2026-11-28 - setup

- Host: Claude Code (this session).
- Planner: Claude.
- Reviewer: Codex (independent CLI, read-only).
- Builder: Claude (not started).
- Inspector: Codex (fresh session, after build; not started).
- Plan file: `PLAN-8MIN.md`
- Log file: `PLAN-8MIN-REVIEW.md`
- Max review rounds: 5.
- Max build-fix rounds: 2. Max inspection rounds: 2.
- Requested reviewer model/effort: none; Codex CLI configuration applies. Observed model/effort
  to be recorded from the runner result if available.
- Research depth: none. Recon from repository code and prior measured costs.
- Authorization: plan only. No implementation, no live JANCTION/KIE/ElevenLabs call, no spend
  until the user explicitly approves the build.
- Review scope: 8-minute pipeline with 32 x 15 s Seedance 2 Mini 480p clips, 480p Blender
  previz, ElevenLabs voiceover, stitching, manifests, cost gates, failure handling.

## Round 1

- Result: REVISE. Codex CLI 0.172.0, effective model `gpt-6.1-sol`, effort `xhigh`.
- Plan SHA256: `941790ecd81d3b74756674f315c7095a4d31e2e06b75a7c4879bb368b6bc4fee`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-8min-r1\claudex-0_sd2_ra\result.json`.
- Coverage: full plan; pipeline.py, build_scene.py, tests, README, JANCTION CLI source,
  existing run manifests, first-party JANCTION/KIE/ElevenLabs docs. No live calls.
- Limitations: no code/tests/renders executed; long_pipeline.py does not exist yet.

Findings and dispositions:

- `8MIN-001` high - 480 s single scene would fail `validate` (max 30 s). **Accepted.**
  Plan now renders 32 separate 15 s previz jobs with the existing validator; no long-scene
  builder needed.
- `8MIN-002` high - crash after provider accepts before ID is persisted could duplicate a paid
  call. **Accepted.** Plan adds submission intents before every paid call, JANCTION
  idempotency keys, and a hard stop on unknown KIE/TTS outcomes.
- `8MIN-003` high - `resume --run` needs recoverable inputs, not only a hash. **Accepted.**
  Plan adds immutable `series.snapshot.json`, `approval.json`, atomic ledger, exclusive lock,
  and a `long-run.json` schema to avoid colliding with pipeline.py's `run.json`.
- `8MIN-004` high - budget checked only at start; retries can exceed it. **Accepted.** Plan
  adds a persisted spend/reservation ledger checked before every call and one retry maximum.
- `8MIN-005` medium - TTS is billed per character, not per minute; quota not checked.
  **Accepted.** Plan estimates from actual characters, checks ElevenLabs subscription quota,
  and makes the 3-video claim conditional on the fixture's character count.
- `8MIN-006` medium - 15.0 s +/- 0.2 s permits timeline drift. **Accepted.** Plan normalizes
  every clip to exactly 360 frames, cards to 48, final to 11,616, and voice to exact samples.
- `8MIN-007` medium - shot IDs could enter filenames or collide on Windows. **Accepted.**
  Plan uses fixed ordinal filenames, keeps shot_id as metadata, and rejects traversal and
  case-insensitive collisions.
- `8MIN-008` medium - acceptance requires black/voice/order checks not implemented in plan.
  **Accepted.** Plan adds black-frame detection, non-silent voice checks, ordered mapping
  verification, and negative tests.

## Round 2

- Result: REVISE. Codex CLI 0.172.0, effective model `gpt-6.1-sol`, effort `xhigh`.
- Plan SHA256: `b6c77713579f867359fce23db5276a378fcecba48573e48a6d4b83991e4e01ad`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-8min-r2\claudex-40bp6949\result.json`.
- Coverage: revision 2, prior dispositions, build_scene/pipeline, JANCTION idempotency CLI,
  KIE upload docs. No live calls.
- Limitations: static review only.

Findings and dispositions:

- `8MIN-009` high - `build_scene_script(segment)` lacks duration/fps/resolution fields.
  **Accepted.** Plan adds `derive_scene_spec(series, segment)` injecting 15 s/24 fps/480x854,
  tests `FRAMES = 360`, and leaves the snapshot unchanged.
- `8MIN-010` high - shared KIE upload basename can overwrite another run's remote object.
  **Accepted.** Plan adds `remote_name`/scoped wrapper, remote names
  `<run_uuid>_<ordinal>_<hash>.mp4`, persisted URL+hash, and a two-run offline test.
- `8MIN-011` medium - idempotency key from run_id/shot can collide across series.
  **Accepted.** Plan persists a UUID4 `run_uuid` and derives every operation key from it.
- `8MIN-012` low - proof command uses old `runs/plan-test` path. **Accepted.** Updated to
  `runs/business-collapse-001/2026-11-28-a`.

## Round 3

- Result: REVISE. Codex CLI 0.172.0, effective model `gpt-6.1-sol`, effort `xhigh`.
- Plan SHA256: `686cb68b2b840620f880a64eccabde2b8f82bb06e8a45a192a168b3427df6a89`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-8min-r3\claudex-t_l4eltk\result.json`.
- Coverage: revision 3, prior dispositions, build_scene/pipeline, KIE upload docs. No live calls.
- Limitations: static review only; upload expiry not reproduced against the API.

Findings and dispositions:

- `8MIN-013` medium - stored KIE reference upload URLs expire after 24 h; resume would reuse a
  dead URL and both task attempts would fail. **Accepted.** Plan revision 4 persists upload
  time and expiry, reuses a URL only inside a safety window, refreshes an expired upload from
  the validated local artifact under a new generation name with atomic mapping replacement,
  keeps known task IDs polled and unknown paid submissions blocked, and adds a mocked-clock
  recovery test.

## Round 4

- Result: APPROVED, zero findings. Codex CLI 0.172.0, effective model `gpt-6.1-sol`, effort
  `xhigh`.
- Plan SHA256: `2b43b5a6c2de89f238386e1091253bc4676c77e6c02f0b6c274f5105393b21e1`.
- Runner: `C:\Users\Y6B1B~1.CHE\AppData\Local\Temp\claudex-8min-r4\claudex-w2lrzhda\result.json`.
- Coverage: revision 4, all prior dispositions, build_scene/pipeline, KIE upload docs.
- Limitations: static review only; no code, tests, renders, or live provider calls. Approval
  covers the design, not implementation correctness, and does not authorize a build or spend.
- Approval is bound to `PLAN-8MIN.md` at the SHA256 above. Any further edit needs re-review.
- Build: not started, awaiting explicit user authorization.



