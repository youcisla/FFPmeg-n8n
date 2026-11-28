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

Reuse an existing playblast, skipping cloud Blender:

```
python pipeline.py --spec scene_spec.example.json --out runs/demo --previz path/to/previz.mp4
```

Tests (offline, no keys):

```
python -m unittest discover -s tests -v
```

## Spec

`scene_spec.example.json` is the whole input:

| Field | Meaning |
|---|---|
| `prompt` | What the shot should show; style suffix is appended automatically |
| `duration_seconds` | 1 to 30, used for both Blender frames and KIE duration |
| `fps` | 12 to 60 |
| `resolution` | Blender output `[width, height]`; use vertical `[1080, 1920]` |
| `camera_move` | `orbit`, `push`, `pan`, `static` |
| `palette` | `ground`, `subject`, `accent` as `#rrggbb`; fixes the series look |
| `kie.model` | Defaults to `bytedance/seedance-2-5` |
| `kie.resolution` | `480p`, `720p`, `1080p` or `4k` |
| `kie.generate_audio` | Native audio on or off |

The generated blockout is intentionally simple: ground plane, capsule character, cube
companion, two area lights, animated camera with a track-to constraint. It is previz, not the
final art. KIE turns it into the finished look while following the camera motion.

## Output

- `runs/<name>/scene.py` - generated Blender script
- `runs/<name>/previz/` - cloud Blender artifacts, including the playblast MP4
- `runs/<name>/final.mp4` - KIE render
- `runs/<name>/run.json` - spec path, reference video URL, KIE task ID, credits consumed, timestamp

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
- This scaffold has not been run against live accounts yet. The dry run and unit tests are the
  only verified paths until keys are configured.

## Next step after a successful run

The final MP4 can be published through the existing Brightbean pipeline, or added as a step in
n8n. Keep this CLI as the renderer; do not move Blender or video rendering onto the laptop or
the Oracle n8n host.
