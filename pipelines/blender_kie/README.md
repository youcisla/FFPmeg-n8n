# Cloud Blender previz + KIE final render

A laptop-free pipeline for stylized 3D shorts:

```
scene spec JSON
  -> bpy blockout script (generated locally, text only)
  -> JANCTION cloud Blender render (playblast MP4)
  -> KIE file upload
  -> Seedance 2.5 reference-video render
  -> final.mp4 + run.json
```

Nothing renders on the laptop. The local step only writes a Python script and sends HTTP
requests; Blender and the GPU are remote.

## Prerequisites

- Python 3.10+ (tested on 3.14)
- A JANCTION Render key. Create one with `POST https://render.janction.jp/v1/keys` or through
  the MCP/OAuth page. Store it as `JANCTION_RENDER_API_KEY`.
- A KIE API key from <https://kie.ai/api-key>. Store it as `KIE_API_KEY`.
- No Blender installation.

## Setup

```
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
```

Environment:

```
set JANCTION_RENDER_API_KEY=jr_...
set KIE_API_KEY=...
```

## Run

Validate the spec and print every command and payload without spending anything:

```
python pipeline.py --spec scene_spec.example.json --out runs/demo --dry-run
```

Render only the Blender playblast:

```
python pipeline.py --spec scene_spec.example.json --out runs/demo --skip-kie
```

Full run, including the KIE final:

```
python pipeline.py --spec scene_spec.example.json --out runs/demo
```

Render a first/middle/last JANCTION test and stop before KIE:

```
python pipeline.py --spec scene_spec.example.json --out runs/demo --test
```

Inspect `runs/demo/previz/` before spending KIE credits. The test is billed as a final, so
the estimate still applies; `--max-yen` refuses a test above the cap.

Reuse an existing playblast, skipping cloud Blender:

```
python pipeline.py --spec scene_spec.example.json --out runs/demo --previz path/to/previz.mp4
```

Tests (offline, no keys):

```
python -m unittest discover -s tests -v
```

## Long-form 8-minute pipeline

`long_pipeline.py` builds one 484 s vertical video from 32 shots. Plan and review:
`PLAN-8MIN.md` and `PLAN-8MIN-REVIEW.md` at the repository root.

```
python long_pipeline.py plan --series tests/fixtures/series_8min.json \
  --out runs/business-collapse-001/2026-11-28-a --dry-run
python long_pipeline.py render --series series.json \
  --out runs/business-collapse-001/2026-11-28-a --approve-budget 20
python long_pipeline.py resume --run runs/business-collapse-001/2026-11-28-a
python long_pipeline.py check --run runs/business-collapse-001/2026-11-28-a
```

`plan` is offline and prints 32 JANCTION jobs, 32 KIE tasks, 32 TTS requests, the narration
character count, and a fixture-derived cost. `render` spends money and needs
`JANCTION_RENDER_API_KEY`, `KIE_API_KEY`, `ELEVENLABS_API_KEY`, and `--approve-budget`.
`resume` rebuilds work from `series.snapshot.json` and never re-reads a changed series file.
`check` verifies 32 x 360-frame clips, the 11,616-frame final, voice presence, black runs, and
segment order without spending.

Run artifacts: `series.snapshot.json`, `approval.json` (run UUID, approved budget, snapshot
hash), `ledger.json` (reservations and actuals), `uploads.json` (KIE reference URLs with
expiry), `long-run.json` (provider IDs, mapping, final hash), plus `previz/`, `voice/`,
`clips/`, and `final.mp4`. The orchestrator writes `long-run.json`, never `run.json`.

Cost model: 32 x 360 frames at 0.525 GPU-s/frame and 0.1 JPY/GPU-s, 32 KIE Mini 480p tasks at
72 credits each, and ElevenLabs at one credit per character. The fixture (~7,200 characters)
estimates $16.78 per video.

## Title cards

`cards/title.mp4` and `cards/outro.mp4` are solid ffmpeg colour cards by default. An opt-in
fframes card can draw the series title: set `FFRAMES_CARD_BIN` to the built `title_card`
binary before `assemble`/`resume` (title card only; the outro stays solid). Build, Windows
toolchain notes and the 48-frame 480x854 contract: `docs/FFRAMES-TITLE-CARDS-2026-12-03.md`.

## Spec

`scene_spec.example.json` is the whole input:

| Field | Meaning |
|---|---|
| `prompt` | What the shot should show; style suffix is appended automatically |
| `shot_id` | Optional stable id; written to `shot.json` and `run.json` |
| `action` | Optional character action; appended to the KIE prompt |
| `camera_detail` | Optional camera instruction; appended to the KIE prompt |
| `dialogue` | Optional spoken line; appended to the KIE prompt |
| `sound` | Optional sound instruction; appended to the KIE prompt |
| `negative_prompt` | Optional avoid-list; appended as `Avoid: ...` |
| `references` | Optional list of `{name, role, kind, url, rights}` reference assets |
| `duration_seconds` | 1 to 30, used for both Blender frames and KIE duration |
| `fps` | 12 to 60 |
| `resolution` | Blender output `[width, height]`; use vertical `[1080, 1920]` |
| `camera_move` | `orbit`, `push`, `pan`, `static` |
| `palette` | `ground`, `subject`, `accent` as `#rrggbb`; fixes the series look |
| `kie.model` | Defaults to `bytedance/seedance-2-5` |
| `kie.resolution` | `480p`, `720p`, `1080p` or `4k` |
| `kie.aspect_ratio` | Defaults to `9:16` |
| `kie.generate_audio` | Native audio on or off |

Reference entries are validated before any upload: `name` and `role` are required, `kind` is
`image`, `video` or `audio`, and `url` must be a KIE file CDN URL
(`tempfile.redpandaai.co`, `kieai.redpandaai.co`, or `tempfile.aiquickdraw.com`). Upload
external assets to KIE first, then use the returned URL. Arbitrary hosts are rejected so a
spec cannot turn KIE into an SSRF proxy. Image references are passed as
`reference_image_urls`; audio references as `reference_audio_urls`. Keep the list small:
three views per character plus the location and prop sheet is the discipline used in the
playlist research. The playblast itself stays the single video reference.

The generated blockout is intentionally simple: ground plane, capsule character, cube
companion, two area lights, animated camera with a track-to constraint. It is previz, not the
final art. KIE turns it into the finished look while following the camera motion.

## Output

- `runs/<name>/scene.py` - generated Blender script
- `runs/<name>/shot.json` - prompt, structured fields, camera, duration, fps, resolution,
  frames, references, and output paths
- `runs/<name>/previz/` - cloud Blender artifacts, including the playblast MP4
- `runs/<name>/final.mp4` - KIE render
- `runs/<name>/run.json` - shot manifest, spec path, reference video URL, KIE task ID, credits
  consumed, timestamp

## Shot-level rules

- Use `kie.resolution: "480p"` or `"720p"` for drafts; move to `"1080p"` only after the shot
  is approved.
- Regenerate one shot without rebuilding the series: keep its `shot.json`, rerun with
  `--previz runs/<shot>/previz/output.mp4`, and use the same `--out` or a new one.
- Keep references to the approved character sheet, location, and prop. The playblast is the
  only video reference; do not add a second video reference unless the shot needs it.
- The `--test` gate renders first/middle/last and stops before KIE. A passing test is not a
  passing final; check framing,
  character visibility, and background before spending KIE credits.

## Cost and limits

- JANCTION: 0.1 JPY per GPU-second for finals; previews free up to 2 GPU-minutes a day.
  `--max-yen` refuses a job above the estimate.
- KIE Seedance 2.5 reference-video pricing is the "with video input" rate and bills input plus
  output duration. At 720p that is 38 credits per second ($0.19/s), so an 8 s playblast plus an
  8 s output is about $3.04. At 1080p it is 95 credits per second ($0.475/s), about $7.60 for the
  same 16 billed seconds. Verify on the live price card before a batch.
- JANCTION results are deleted after 24 hours (7 days for paid keys); the pipeline downloads in
  the same run.
- KIE reference videos must total 30 seconds or less.
- Blender scripts run with no network. Assets must be passed as URLs or embedded.
- JANCTION 720p and KIE Seedance 2 Mini 4 s were run on 2026-11-28. A full 8 s Seedance
  2.5 720p final also ran: 608 credits, 265 seconds, 720x1280 with AAC audio. The dry run
  and unit tests cover the offline paths.

## Next step after a successful run

The final MP4 can be published through the existing Brightbean pipeline, or added as a step in
n8n. Keep this CLI as the renderer; do not move Blender or video rendering onto the laptop or
the Oracle n8n host.
