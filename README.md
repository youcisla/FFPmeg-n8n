# FFPmeg-n8n

n8n workflows for AI short-form video, plus a cloud-rendered 8-minute long-form pipeline.
Nothing renders on this laptop: Blender runs on JANCTION, video generation on KIE.

**Pipeline diagram:** [vercel-pipeline-workflow.vercel.app](https://vercel-pipeline-workflow.vercel.app)
(Vercel login required) · [PNG](docs/pipeline-workflow.png) · [stage table](docs/PIPELINE-WORKFLOW.md)

## What is in this repository

| Area | Path | What it does |
|---|---|---|
| n8n workflows | `workflows/*.json` | Telegram/schedule → script → image/video → assemble → publish |
| Long-form pipeline | `pipelines/blender_kie/` | Script + `series.json` → 32 previz shots → voice → 32 clips → `final.mp4` |
| Helpers | `scripts/*.ps1`, `scripts/*.mjs` | Instance↔repo sync, one workflow run, image build |
| Agent configuration | `.claude/`, `AGENTS.md` | Project rules, permissions, ticket skill; audit in `docs/` |
| Research | `docs/` | Cost, niche, provider, and workflow studies with sources |

## Long-form pipeline (8 minutes)

`pipelines/blender_kie/long_pipeline.py` produces a 480×854, 24 fps, 484-second video from
32 × 15-second shots:

1. **Input** — approved `script.md` becomes `series.json` (prompts, palettes, camera moves).
2. **Plan** — validates 32 segments, 25–42 narration words each, and estimates cost offline.
3. **Previz** — 32 Blender blockouts on JANCTION, normalized to exactly 360 frames.
4. **Voice** — 32 ElevenLabs chunks, 10–14.5 s target.
5. **Clips** — 32 KIE Seedance 2 Mini 480p clips driven by the previz reference.
6. **Assembly** — cards + clips + voice → exactly 11,616 frames, −14 LUFS, AAC stereo.
7. **Checks** — frame counts, black runs, silence, loudness, order, SHA256 bindings.

```bash
cd pipelines/blender_kie

# offline: validate + price, no network, no spend
python long_pipeline.py plan \
  --series series/business-collapse-001/series.json \
  --out runs/business-collapse-001/2026-11-28-a --dry-run

# paid run (needs keys + a real voice_id)
python long_pipeline.py render \
  --series series/business-collapse-001/series.json \
  --out runs/business-collapse-001/2026-11-28-a --approve-budget 20

python long_pipeline.py check --run runs/business-collapse-001/2026-11-28-a
```

Required environment: `JANCTION_RENDER_API_KEY`, `KIE_API_KEY`, `ELEVENLABS_API_KEY`.
Estimated cost for the Kodak episode: **$16.65** (previz $3.83, KIE $11.52, voice $1.30).

Status: built and independently reviewed; **no full live 8-minute run yet**. Every render needs
explicit budget approval. `voice.voice_id` is a placeholder resolved at call time from
`ELEVENLABS_VOICE_ID`.

The 94 s short episode (`series/business-collapse-short-001`) is content-APPROVED and has six
local Sculta previz clips; it has not produced a generated clip. The last live attempt stopped
at ElevenLabs with HTTP 402: the API rejects library voices on the free tier.

## n8n workflows

Main files:

| File | Nodes | Trigger |
|---|---|---|
| `workflows/imagevideo2026.json` | 55 | schedule — canonical, publishes via Brightbean |
| `workflows/sora2.json` | 35 | schedule — SerpAPI → DeepSeek → KIE → Blotato |
| `workflows/StorySeries_Generator.json` | 44 | Telegram |
| `workflows/TelegramBot.json` | 17 | Telegram |
| `workflows/Veo3longVideos.json` | 17 | schedule |
| `workflows/YoutubeRepost.json` | 16 | schedule + sub-workflow |
| `workflows/evolution_video.json` | 84 | manual |
| `workflows/nanobananHailu.json` | 36 | schedule (pre-Brightbean twin) |
| `workflows/FFPmeg_practice.json` | 13 | manual |

### Run the local stack

```bash
docker compose up -d --build
```

The compose service is `n8n` (`n8n-custom`, port 5678). `docker-compose.yml` mounts
`./n8n_files`; create it before the first `up` or exports have nowhere to land.

### Sync instance ↔ repo

The instance at <https://n8n.youcisla.dev> owns the live workflows; this repo mirrors them.
Use the scripts, not manual UI edits:

```powershell
powershell -File scripts/sync-n8n.ps1 -Mode pull   # instance → workflows/imagevideo2026.json
powershell -File scripts/sync-n8n.ps1 -Mode push   # import, re-export, compare
```

Workflow rules are binding: duplicate before editing (`_v2`, `_fixed`), keep full export format
(`id`, `name`, `active`), commit and push every change. Details: [docs/CONVENTIONS.md](docs/CONVENTIONS.md).

## Tests

Offline, no keys, no network:

```bash
cd pipelines/blender_kie
python -I -m unittest discover -s tests
```

302 tests cover validation, KIE payloads, upload expiry, budgets, retries, resume, bindings,
assembly manifest, media checks, the Sculta previz provider, the Forma preview, the
short-pipeline CLI, the Cinematic IR adapter, approval v2, scene generation, provider
capabilities, video provider adapters, the reference asset engine, deterministic shot
metrics, the review rubric and calibration gate, per-shot approval and regeneration,
variable-duration assembly, the v2 CLI verbs, the idempotent worker boundary, the capped capability probe, the offline benchmark pairs, and the Three.js + HyperFrames previz generator wired into the short pipeline.

## Documentation

- [docs/AUDIT-2026-12-10.md](docs/AUDIT-2026-12-10.md) — cinematic engine audit, findings register, gap analysis
- [docs/MIGRATION-PLAN-2026-12-10.md](docs/MIGRATION-PLAN-2026-12-10.md) — phased migration plan and benchmark protocol
- [docs/SCORECARD-2026-12-10.md](docs/SCORECARD-2026-12-10.md) — quality scorecard with release gates
- [docs/RESEARCH-REGISTER-2026-12-10.md](docs/RESEARCH-REGISTER-2026-12-10.md) — provider claim verification
- [docs/CLAUDE-CODE-KNOWLEDGE.md](docs/CLAUDE-CODE-KNOWLEDGE.md) — Claude Code contracts, applied config, 221-page docs mirror
- [docs/AGENT-CONFIG-MIGRATION-2026-11-30.md](docs/AGENT-CONFIG-MIGRATION-2026-11-30.md) — configuration migration report and review record
- [docs/PIPELINE-WORKFLOW.md](docs/PIPELINE-WORKFLOW.md) — long-form diagram and stage table
- [docs/AGENT-CONFIG-AUDIT-2026-11-30.md](docs/AGENT-CONFIG-AUDIT-2026-11-30.md) — `.claude` audit, target layout, migration plan
- [docs/AUDIT-2026-11-27.md](docs/AUDIT-2026-11-27.md) — ranked infrastructure risks
- [docs/CONVENTIONS.md](docs/CONVENTIONS.md) — workflow lifecycle and sync
- [docs/RESEARCH-INDEX.md](docs/RESEARCH-INDEX.md) — research index

## Security

- Keys come from environment variables or the n8n credential store; never from tracked files.
- `.claude/settings.local.json` is gitignored; `.env`, `*.pem`, and credential files are denied
  to the Read tool.
- Do not commit literal keys in exported workflow JSON. Scrub before pushing.
