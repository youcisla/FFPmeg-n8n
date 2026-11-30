# FFPmeg-n8n

n8n workflows for an AI short-form video pipeline.

- Telegram or schedule input
- DeepSeek writes the script (LangChain agent + structured parser)
- Kie.ai renders the image, then the video (Veo3 / Sora2 / nano-banana / Wan2.1)
- ffmpeg assembles the clips and audio
- Blotato and YouTube publish the result

**Pipeline diagram:** [vercel-pipeline-workflow.vercel.app](https://vercel-pipeline-workflow.vercel.app) (Vercel login required) · [PNG](docs/pipeline-workflow.png) · [stage table](docs/PIPELINE-WORKFLOW.md)

## Start here

- [docs/PIPELINE-WORKFLOW.md](docs/PIPELINE-WORKFLOW.md) — full 8-minute pipeline map: script → previz → voice → clips → final.mp4
- [docs/AGENT-CONFIG-AUDIT-2026-11-30.md](docs/AGENT-CONFIG-AUDIT-2026-11-30.md) — `.claude` contract audit, target layout, migration plan, agent-tooling diagram
- [docs/AUDIT-2026-11-27.md](docs/AUDIT-2026-11-27.md) — what is risky today, ranked, with evidence
- [docs/CONVENTIONS.md](docs/CONVENTIONS.md) — how workflows are created, changed and stored

## Run

```
docker compose up -d --build
```
