# PLAN-8MIN - 8-minute business case-study pipeline with voiceover

Status: revision 4 for independent review. No implementation, no live run, no spend until the
plan is approved and the user explicitly authorizes the build.

## Goal

One command plans and, after approval, produces an 8-minute vertical business case-study
video from 32 fifteen-second Seedance 2 Mini 480p clips, 32 fifteen-second 480p Blender
previz renders, and a 32-chunk ElevenLabs voiceover.

Target output: 8:04 total (48-frame title + 32 x 360 frames + 48-frame outro), 480x854
vertical, 24 fps, H.264, AAC stereo, loudness about -14 LUFS.

## Acceptance criteria

1. `plan` validates exactly 32 unique shots, each 15 s at 24 fps, with 32 non-empty narration
   chunks, and rejects duplicates, case-insensitive ID collisions, traversal IDs, or a
   duration mismatch.
2. `plan --dry-run` prints exactly 32 JANCTION jobs (one 15 s previz per shot), 32 KIE tasks,
   32 TTS requests, the actual narration character count, and a fixture-specific cost within
   the configured budget.
3. No network call and no spend in `--dry-run`.
4. A run refuses to start when a key, ffmpeg, disk space, provider quota, or budget approval
   is missing.
5. Every previz and KIE clip is normalized to exactly 360 decoded frames at 24 fps; cards are
   exactly 48 frames; the final video is exactly 11,616 frames (484 s).
6. Final checks reject black frames, silent narration, duplicated or reordered segment
   mappings, wrong dimensions/fps, and wrong duration.
7. A resume after a crash skips completed artifacts, does not submit a new paid request
   whose predecessor has an unknown outcome, and refreshes an expired reference upload from
   the validated local artifact instead of reusing its dead URL.
8. `long-run.json` records the series snapshot hash, approved budget, every submission intent,
   JANCTION job ID, KIE task ID, TTS request ID, reference upload URL with generation and
   expiry, actual cost, retry, and final hash.
9. Offline tests pass without keys or network, including negative tests for black video,
   silent voice, traversal IDs, duplicate mappings, and over-budget retries.

## Assumptions

- Business case-study niche, English narration, one host voice.
- 32 separate 15 s previz jobs, not one 480 s scene. This preserves the existing 1-30 s
  scene validator and lets each shot use its own palette and camera move.
- 32 KIE clips + local 2 s title + 2 s outro. No 33rd paid clip.
- KIE model `bytedance/seedance-2-mini`, 480p, 15 s, `generate_audio: false`.
- ElevenLabs TTS, 32 chunks, one chunk per shot, target 10.0-14.5 s each.
- 3 videos/month under the EUR 50 budget; 4 is over.
- Existing `pipelines/blender_kie` remains the single-shot renderer; this plan adds a long-form
  orchestrator and reuses only its validated helpers.
- No MAGI, no 1080p/4K, no automatic publishing, no automatic fact-check, no music generation.

## Cost model

The dry-run estimate is calculated from the fixture, not hard-coded.

| Item | Formula | Fixture value |
|---|---|---|
| JANCTION previz | 32 jobs x 360 frames x 0.525 GPU-s x 0.1 JPY | 605 JPY = $3.83 |
| KIE Mini 480p | 32 tasks x 30 billed s x 2.4 credits x $0.005 | 2,304 credits = $11.52 |
| ElevenLabs | narration characters x 1 credit, at the selected plan rate | 7,200 chars = $1.44 |
| **Total** | | **$16.79 per video** |
| **3 videos/month** | | **$50.37**, plus retries |

The fixture assumes 7,200 narration characters (about 1,150 English words). A 12,000-character
episode costs about 12,000 credits; three episodes exceed the 30,000-credit Starter allowance,
so the estimate must choose a larger plan or fail preflight. Retries are budgeted separately.

JANCTION `estimate` and KIE `creditsConsumed` are authoritative; actuals are reconciled into
the ledger.

## Input contract

`series.json`:

```json
{
  "series_id": "business-collapse-001",
  "run_id": "2026-11-28-a",
  "title": "The collapse of Example Corp",
  "fps": 24,
  "resolution": [480, 854],
  "segment_seconds": 15,
  "kie": {
    "model": "bytedance/seedance-2-mini",
    "resolution": "480p",
    "aspect_ratio": "9:16",
    "generate_audio": false
  },
  "voice": {
    "provider": "elevenlabs",
    "voice_id": "REPLACE_ME",
    "model_id": "eleven_multilingual_v2",
    "stability": 0.5,
    "similarity_boost": 0.75
  },
  "budget_usd": 20,
  "segments": [
    {
      "shot_id": "s01",
      "prompt": "A 1990s consumer-electronics boardroom, executives around a table",
      "action": "the founder points at a falling sales chart",
      "camera_move": "push",
      "camera_detail": "slow push toward the chart",
      "palette": {"ground": "#20242c", "subject": "#d8b48a", "accent": "#4a90a4"},
      "narration": "In 1998, Example Corp controlled a third of the market."
    }
  ]
}
```

Validation:
- exactly 32 segments; total = 480 s; each segment 15 s at 24 fps, 480x854.
- `shot_id` matches `^[A-Za-z0-9_-]{1,32}$`; case-insensitive uniqueness; no path separators.
- narration: 25-42 words, no SSML, no line breaks, English; non-empty.
- each segment passes the existing `build_scene.validate` 1-30 s rules.
- references, if any, remain KIE CDN HTTPS URLs only.
- `voice_id` must not be `REPLACE_ME` for a real run; dry-run may accept it.

## Architecture

New file: `pipelines/blender_kie/long_pipeline.py`.

Reuse from `pipeline.py`: `build_scene_script`, `validate`, `compose_prompt`, `upload_to_kie`,
`create_task`, `poll_task`, `download`, and the request helper. Do not modify the single-shot
defaults.

Commands:

```text
long_pipeline.py plan   --series series.json --out runs/<series_id>/<run_id> [--dry-run]
long_pipeline.py render --series series.json --out runs/<series_id>/<run_id> --approve-budget USD
long_pipeline.py resume --run runs/<series_id>/<run_id>
long_pipeline.py check  --run runs/<series_id>/<run_id>
```

### Run directory and snapshot

- `render` creates exactly one new run directory; it refuses a non-empty directory unless
  `resume` is used.
- Before any paid call, generate and persist a globally unique `run_uuid` (UUID4). Write
  `series.snapshot.json` (verbatim series plus SHA256), `approval.json` (approved limit,
  timestamp, plan hash, run_uuid), and `ledger.json` using atomic temp-file replace.
- A lock file gives one process exclusive ownership.
- `resume` reads only the snapshot, verifies its hash, and reconstructs all pending work from
  it. It never reads a changed external `series.json`.
- The single-shot `pipeline.py` writer of `run.json` is not used by this orchestrator; the
  long-form run uses `long-run.json` to avoid schema collision.

### Stage 1 - Preflight

- Validate series and all keys (`JANCTION_RENDER_API_KEY`, `KIE_API_KEY`,
  `ELEVENLABS_API_KEY`), `ffmpeg`, `ffprobe`, `janction-render`, disk, and free space.
- Query KIE credit balance, JANCTION `/v1/me`, and ElevenLabs `/v1/user/subscription`
  (character_count / character_limit) before previz.
- Compute TTS credits from actual narration characters and selected model, including one
  permitted regeneration.
- Approved budget is `min(series.budget_usd, --approve-budget)` and is persisted.
- Refuse if estimated cost + retry reserve exceeds the approved budget or quota.
- `--dry-run` skips keys, balances, and network.

### Stage 2 - Previz

- Before generation, build a derived scene spec for each shot with `derive_scene_spec(series,
  segment)`: copy the shot's visual fields, then inject `duration_seconds =
  series.segment_seconds` (15), `fps = series.fps` (24), and `resolution =
  series.resolution` (480x854). The immutable snapshot is never modified.
- For each of 32 derived specs, call `build_scene_script(scene_spec)`; write
  `previz/scene_XX.py`. Assert `FRAMES = 360` and the 480x854 dimensions before submitting.
- Submit one JANCTION render per segment: 1-360 frames, 480x854, 24 fps, EEVEE, MP4.
- Persist a submission intent before each submit with a stable operation key derived from the
  persisted run UUID, stage, shot ordinal, and attempt: `<run_uuid>-previz-01-a1`. The run
  UUID is generated before any submission and is never reused across series or run_ids.
  Retries use `-a2`.
- Poll/download; normalize to exactly 360 decoded frames; record job IDs and actual yen.
- Retry a failed job at most once (two attempts total). A lost/unknown submission is not
  auto-resubmitted; it stops for reconciliation.

### Stage 3 - Voice

- For each segment, submit ElevenLabs TTS with the narration and voice settings.
- Persist a submission intent before the POST, keyed by `<run_uuid>-tts-<ordinal>-a1`.
  If the response is lost, mark the request `unknown` and stop; do not resubmit automatically.
- Save `voice/voice_XX.mp3`; validate decodability, non-silence (mean volume above -50 dB),
  and 10.0-14.5 s.
- Over 14.5 s: one retry at 1.05 speed. Still over: stop before KIE.
- Under 10 s: pad with silence; no retry.
- Charge actual characters against the ledger; a retry is a new reserved request.

### Stage 4 - KIE

- Upload each 15 s previz segment to KIE with a remote name that cannot collide:
  `<run_uuid>_<ordinal>_g<generation>_<sha256[:12]>.mp4`. Add an optional `remote_name`
  parameter to the shared upload helper, or use a scoped long-form wrapper; keep single-shot
  defaults.
- Persist the returned CDN URL with the source artifact hash, upload time (`uploadedAt` when
  returned, else local clock), and computed expiry. KIE deletes uploads 24 h after upload, so
  before any new submission or permitted retry, reuse a stored URL only while it is inside a
  safety window (expiry minus 1 h). An expired or unreachable URL is refreshed by re-uploading
  the validated local artifact under the next `generation`
  (`<run_uuid>_<ordinal>_g2_<sha256[:12]>.mp4`) and atomically replacing the stored mapping,
  so stale CDN state cannot serve the old object.
- A live task ID is always polled rather than replaced, and a paid submission with unknown
  outcome still blocks. Only the reference upload, which is free, is ever refreshed.
- Payload: Mini, prompt from segment + style suffix, `duration: 15`, `resolution: 480p`,
  `aspect_ratio: 9:16`, `generate_audio: false`, `reference_video_urls: [segment_url]`.
- Persist a submission intent before `createTask`, keyed by
  `<run_uuid>-kie-<ordinal>-a1`. KIE has no documented idempotency token: a lost response is
  `unknown`; stop for manual reconciliation, never auto-resubmit.
- Submit with 2 s spacing; poll each task; download `clips/clip_XX.mp4`.
- Normalize each accepted clip to exactly 360 decoded frames at 24 fps; trim excess frames,
  reject more than 0.2 s short.
- Retry a failed task at most once. Never retry a downloaded clip.

### Stage 5 - Assemble

- Normalize every clip to 480x854, 24 fps, yuv420p, no audio, 360 frames.
- Generate 48-frame title and 48-frame outro cards locally.
- Concat 32 clips between the cards: 11,616 frames = 484 s.
- Concat 32 voice chunks, each padded to exactly 360/24 s at 48 kHz; start at frame 48.
- Mix optional user-supplied music at -18 dB under voice with sidechain ducking; -14 LUFS.
- Encode H.264 + AAC 192k; final 11,616 frames.

### Stage 6 - Report

- Write `long-run.json` atomically: snapshot hash, approval, stage states, submission intents,
  provider IDs, actual costs, retries, voice durations, output paths, final SHA256.
- `check` runs structural, frame-count, black-frame, voice-presence, ordering, and loudness
  checks without spending.

## Failure, idempotency, and resume

- Write intent before each paid call; write result after. Atomic replacement only. Every
  key derives from the persisted `run_uuid`, so two series with the same run_id cannot share
  an idempotency namespace.
- JANCTION: use `--idempotency-key <run_uuid>-previz-<ordinal>-a1`; one retry with `-a2`.
- KIE/TTS: no documented idempotency; an unknown outcome is a hard stop. Reconcile manually
  from the provider dashboard, then resume with the recovered ID.
- Completed stages and validated artifacts are skipped on resume.
- Stop the batch on: key/quota/budget failure, TTS over 14.5 s after retry, two KIE failures
  for one segment, malformed clip, unknown submission, or final check failure.
- Never stitch or publish a partial video.

## Budget enforcement

- Ledger entries: `reserved`, `committed`, `released`, `unknown`.
- Before every initial request and retry: `spent + reserved + next_request_ceiling` must be
  at most the approved budget; otherwise stop before sending.
- JANCTION uses the server estimate as the ceiling; KIE uses 72 credits per task; TTS uses
  character count x plan rate.
- An unknown outcome remains reserved until reconciled. This deliberately blocks the run
  rather than risk double spend.
- One retry per operation, maximum two attempts total.

## Security

- Keys only from environment; never in series, snapshots, ledgers, logs, or commits.
- Reference URLs remain KIE CDN allowlisted.
- Fixed ordinal filenames: `scene_01.py`, `previz_01.mp4`, `clip_01.mp4`, `voice_01.mp3`.
  `shot_id` is metadata only; no user string enters a filename.
- Remote KIE uploads use `<run_uuid>_<ordinal>_g<generation>_<artifact hash>.mp4`; a shared
  local basename can never overwrite another run's object, and a refreshed upload never
  reuses the expired object's name.
- Reject output paths outside `runs/<series_id>/<run_id>`; reject `..`, absolute paths, and
  Windows reserved names.
- Subprocess calls use argument lists, never shell strings.
- No publishing or external upload beyond the named providers.

## Verification

Offline proof for the build:

```powershell
cd pipelines/blender_kie
python -I -m unittest discover -s tests -v
python long_pipeline.py plan --series tests/fixtures/series_8min.json --out runs/business-collapse-001/2026-11-28-a --dry-run
```

Expected:
- 18 existing tests still pass, plus new tests for: 32-segment validation; derived scene specs
  contain `FRAMES = 360` and 480x854; 32 previz jobs; exact 360/48/11,616 frame plan; TTS
  character cost; budget refusal before retry; intent written before submit; unknown outcome
  stop; case-insensitive ID collision; traversal ID; ordinal filename mapping; distinct
  remote upload names for two runs sharing a local basename; distinct operation keys for two
  runs sharing run_id; expired-upload refresh at a mocked time past 24 h with no duplicate
  paid task; black-frame rejection; silent-voice rejection; duplicate/reordered
  mapping rejection; concat and PCM duration commands.
- Dry run prints 32 JANCTION jobs, 32 KIE tasks, 32 TTS requests, character count, and a
  fixture-specific cost, with no network. The path exercises the same validator as render.

No live run is part of this plan. A one-segment live pilot is a separate approval after build
and inspection.

## Non-goals

- No script generation, fact-checking, or claims verification inside the pipeline.
- No scene/prop library expansion beyond the current blockout for this orchestrator.
- No 1080p/4K, MAGI, KIE Seedance 2.5, or alternate provider.
- No automatic publishing, thumbnails, titles, or YouTube upload.
- No music generation.

## Risks

- **Continuity:** 32 joins can drift. Mitigation: per-segment previz reference, frame checks,
  human review before stitch.
- **Voice sync:** TTS over 14.5 s breaks alignment. Hard gate and one speed retry.
- **Quality:** 480p Mini is soft. Accept for volume; use 2.5/1080p for hero videos.
- **Art relevance:** generic capsule/cube blockout will not carry a business story. Pilot
  proves orchestration; art library is a separate content project.
- **Policy:** mass-produced AI templates risk inauthentic-content demonetization. Original
  scripts, fact-check, varied visuals, human review.
- **Rights:** supplied music/visuals need rights.
- **Cost drift:** provider prices can change; actual responses are authoritative.

## Open decisions for the user

- Voice ID and accent (default: one English documentary voice, configured in `series.json`).
- Optional music track or no music for the pilot.
- Whether the pilot uses the current generic blockout or waits for a business prop library.

## Toolchain

- Python 3.14, `requests`, `ffmpeg`, `ffprobe`.
- `janction-render` in `.venv`.
- KIE API key, JANCTION key, ElevenLabs API key.
- Codex CLI only for independent review; not a build dependency.

## Review record

Roles: host Claude, reviewer Codex, builder Claude, inspector Codex. Round limit 5.
Authorization: plan only. No build, no live calls, no spend until explicit approval.
Revision 2 addresses Codex findings 8MIN-001 through 8MIN-008.
Revision 3 addresses 8MIN-009 through 8MIN-012.
Revision 4 addresses 8MIN-013 (expiring KIE reference uploads).
