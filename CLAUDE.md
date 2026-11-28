# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Research outputs

Every research session, whether `/last30days`, `/agent-reach`, or plain web search, must be
written to `docs/<TOPIC>-<YYYY-MM-DD>.md` and listed in [docs/RESEARCH-INDEX.md](docs/RESEARCH-INDEX.md).
Include the method, sources with links, findings, recommendation, costs, and limits. Raw
last30days files stay in `~/Documents/Last30Days/` and are referenced, not copied.

## What this is

An n8n instance definition plus the workflows that drive an AI short-form video pipeline. There is no application source code: no build, no tests, no linter. "Code" here is n8n workflow JSON, Docker config, and three PowerShell helpers. Verification means running a workflow with real input and confirming the output file exists and plays — an import that succeeds proves nothing.

Pipeline: Telegram or schedule input → DeepSeek script (LangChain agent + structured output parser) → Kie.ai image generation → status polling → Kie.ai image-to-video (Veo3 / Sora2 / nano-banana / Wan2.1) → download → ffmpeg assembly → publish via Blotato / YouTube. Google Sheets acts as a job ledger in some workflows.

## Commands

Local stack (compose service `n8n`, image `n8n-custom`, port 5678):

```
docker compose up -d --build
```

Manual build and recreate (used by `update_n8n.ps1`, container name `n8n-local`):

```
docker build -t n8n-custom .
docker run -d --name n8n-local -p 5678:5678 \
  -v "$pwd\n8n_data:/home/node/.n8n" -v "$pwd\n8n_files:/files" n8n-custom
```

Run one workflow by ID (`run_workflow.ps1`):

```
docker exec -u node n8n-local n8n execute --id WrnCFs3vJc8O32VM
```

Export / import workflows inside a container:

```
n8n export:workflow --separate --output=/home/node/n8n-files/workflows
n8n import:workflow --separate --input=/opt/n8n-workflows/workflows
```

Server (`opc@141.253.112.0`, key `~/.ssh/oci-n8n.key`): `/usr/local/bin/n8n-sync.sh` runs `git pull --ff-only` then import, wrapped in `flock`; `n8n-sync.timer` fires every 5 minutes and 2 minutes after boot. Manual instance → repo export procedure is in [docs/CONVENTIONS.md](docs/CONVENTIONS.md).

## Workflow authoring rules

From [docs/CONVENTIONS.md](docs/CONVENTIONS.md) — these are binding, not suggestions:

- Every workflow lives in this repository. Nothing stays only inside a running instance.
- Never edit a workflow in place. Duplicate first (`_v2`, `_fixed`, `_2026-11` suffix), edit the copy, do not delete the original in the same commit. Originals are referenced by cron schedules and Telegram triggers.
- Commit and push after every creation or change. The push is part of the task.
- Secrets belong in the n8n credential store. Scrub literal keys/tokens from exported JSON before committing.

## Sync: instance is authoritative, CLI is primary

Measured 2026-11-27: `systemctl is-active n8n-sync.timer` returns `inactive` on `opc@141.253.112.0`,
so the repo→instance auto-pull described in CONVENTIONS §7 is not running. The instance at
`https://n8n.youcisla.dev` owns the workflows; the repository mirrors it.

Use the scripts, not the UI:

```
powershell -File scripts/sync-n8n.ps1 -Mode pull   # instance → workflows/imagevideo2026.json
powershell -File scripts/sync-n8n.ps1 -Mode push   # local → import, then re-export + compare
```

`n8n export:workflow` writes a JSON array even with `--id`; `scripts/sync-workflow.mjs`
normalizes it to the single-object form stored in `workflows/`. `versionId` is import metadata
and changes on import; never assert it across a push. Push aborts if the sync timer is active.

The instance credential store is empty as of 2026-11-27, so exports carry no credential links for
Kie/DeepSeek/SerpAPI/Sheets. Re-select them in the UI after recreating the credentials, then run
`-Mode pull` **before** any local edit. Pushing a file that predates the UI selection overwrites
those selections with empty credential references.

## Workflow files

`workflows/*.json` are full n8n exports (`id`, `name`, `active` present). This matters: the older clipboard format (`nodes`/`connections`/`pinData` only, no `name`) creates a duplicate workflow on every import. Keep the export format.

| File | Nodes | Trigger |
|---|---|---|
| `FFPmeg_practice.json` | 13 | manual |
| `StorySeries_Generator.json` | 44 | Telegram |
| `TelegramBot.json` | 17 | Telegram |
| `Veo3longVideos.json` | 17 | schedule |
| `YoutubeRepost.json` | 16 | schedule + sub-workflow |
| `evolution_video.json` | 84 | manual |
| `nanobananHailu.json` | 36 | schedule (pre-Brightbean twin of `imagevideo2026`) |
| `imagevideo2026.json` | 55 | schedule — canonical, publishes via Brightbean REST |
| `sora2.json` | 35 | schedule |

`sora2.json` is the most complete example: SerpAPI trends → DeepSeek script → Kie.ai → Blotato posting, with the ContentLogs Google Sheet (tabs `ContentHistory`, `SaveContent`, `FailedPosting`) as ledger. Credential names expected by the JSON are documented in [workflows/sora2_setup.md](workflows/sora2_setup.md).

`all_workflows.json` and `all_workflows_v2.json` are **not JSON** — they are 1.1 MB UTF-16 log dumps committed by accident. Never treat them as an export source.

## Docker image

Alpine 3.21 with `n8n@latest` (unpinned), `ffmpeg`, `yt-dlp` (symlinked to `/home/node/.n8n/yt-dlp`), `python3`, `graphicsmagick`. Volumes: `n8n_data` (SQLite state) and `./n8n_files` → `/home/node/n8n-files`.

Settings that shape behaviour:

- `N8N_ALLOW_EXECUTE_COMMAND=true` and `N8N_ENABLE_NODE_DEV=true` — 12 `executeCommand` nodes depend on this.
- `NODE_TLS_REJECT_UNAUTHORIZED=0` and `strict-ssl false` in the image — TLS verification is off container-wide.
- `NODE_OPTIONS=--max-old-space-size=8192` — exceeds RAM on the small host.
- `DB_SQLITE_POOL_SIZE=20` — SQLite with a pool above 1 risks `SQLITE_BUSY`.
- Executions pruned after 72 h; timezone `Europe/Paris`.

Read [docs/AUDIT-2026-11-27.md](docs/AUDIT-2026-11-27.md) before changing infrastructure or touching callbacks. Highest-impact known issues: Kie callback URLs point at dead endpoints (`localhost:5678/api/callback`, `youlah.store`), no webhook trigger exists to receive them; no retry/error branches on the two Telegram-driven workflows; state split across three spreadsheets, `n8n_files`, and SQLite with no job identity.

## Gotchas

- `docker-compose.yml` mounts `./n8n_files`, which does not exist in a fresh clone. Create it before `up` or exports have nowhere to land.
- `run_workflow.ps1` and `update_n8n.ps1` target a container named `n8n-local`; compose creates a different name. Do not mix the two flows.
- `setup_wan.ps1` downloads 14B-parameter Wan models and then starts Docker — not part of the normal edit loop.
- `.gitignore` excludes `n8n_data/`, `n8n_backup/`, media files, and `.claude-flow/` (Ruflo runtime state).
