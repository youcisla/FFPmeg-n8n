# Blender Cloud Rendering API & MCP for AI Agents
> 发布时间: 2026-11-28T14:05:54.000Z
> 原文链接: https://render.janction.jp/

---

# JANCTION Render — Blender GPU Rendering for AI Agents

No high-end GPU? Turn your 3D into images and video.

A Blender file or a scene an AI wrote: preview, fix and finish it on cloud GPUs. No sign-up, free to start.

JANCTION Render is a cloud GPU render farm for Blender that AI agents call as an MCP server or HTTP API. Send a .blend file, a bpy script or a 3D file (glTF / FBX / USD), preview in seconds, and get frames or an MP4 back from JANCTION's NVIDIA GPUs. Every preview also returns a verdict on what is wrong, such as too dark, blown out, no light or an object out of frame, and the bpy code to fix it, so the agent can correct the scene before the final render. No local Blender or GPU is needed. AI agents connect at https://render.janction.jp/mcp.

Blender

3.6 · 4.2 · 4.5 · 5.0 · 5.2 · 5.3
Cycles · EEVEE

GPU

NVIDIA RTX PRO 6000
Blackwell Max-Q, 96 GB

Free credit

100 JPY, no card
up to 500 JPY per key

Japan

Datacenter in Tokyo
JasmyLab Inc. · JPY

● Upload & render · Tokyo · RTX PRO 6000No sign-up · first preview free

## Drop your Blender file, 3D model or bpy script

Your 3D model or Blender file, rendered on a cloud GPU. The first preview needs no payment.

No sign-upFirst 100 JPY with no cardNo GPU or Blender needed.blend .glb .gltf .fbx .usd .usdz .obj .stl .spz …, bpyPreview in secondsThen 0.1 JPY per GPU-second, priced before it runs[Use it from your AI (Claude, ChatGPT, Codex)](https://render.janction.jp/blender-mcp)

## 1\. Your file

Try the sample first (no file, no payment) A small Blender scene from this service renders in a few seconds; then try your own file below.

Choose a file

Accepted: .blend, .py (bpy), glTF / GLB, FBX, USD, OBJ, STL, PLY, Alembic, Gaussian splats (.spz, 3DGS .ply). .blend up to 1 GB (5 GB after paying 500 JPY or more, 10 GB on a monthly plan; saving a card alone does not unlock it), other files up to 512 MB. Large files are sent in parts and resume if the connection drops.

or

 Use this link

Paste a bpy script instead

No connector in your AI? Ask it: "Write a Blender 5.0 bpy script that builds <your scene> with a camera and a light; do not call render. Reply with the code only." Then paste the code here.

Use this script

## 2\. What we found

## 3\. Before rendering

## 4\. Rendering

## 5\. Result

## Add credit

[I already have a key](#)

.blend · .glb · .gltf · .fbx · .usd · .obj · .stl · .spz · .pyBlender 3.6 / 4.2 / 4.5 / 5.0 / 5.2 / 5.3Cycles · EEVEEThen 0.1 JPY / GPU-second

A 100 JPY welcome credit for a new key (14 days, no card; one per network every 30 days, further keys on the same network share what is left), and 400 JPY more for saving a card that is not charged (once per card); after that, previews stay free up to 2 GPU-minutes a day and finals cost 0.1 JPY per GPU-second.

[Try your own file for free](#upload)[Build it with an AI and try](https://render.janction.jp/start?mode=script)[See finished examples](https://render.janction.jp/examples)

From an AI app: [connect](#connect) `https://render.janction.jp/mcp` and say: “Using JANCTION Render, build a glossy red cube rotating on a gray floor and show me a 4-frame preview. If it looks right, render 24 frames at 1280x720 as an MP4.”

Start from your problem: [what is really free](https://render.janction.jp/free-blender-cloud-rendering) · [render without a GPU](https://render.janction.jp/render-blender-without-gpu) · [cloud rendering, step by step](https://render.janction.jp/blender-cloud-rendering)

1

## Try your own file

Drop a .blend, a GLB / FBX / USD or a bpy script into the browser. No sign-up; the first preview needs no payment.

[Try your own file for free ↑](#upload)

2

## Render from your AI

Add the MCP URL to ChatGPT, Claude, Codex or Cursor. Your AI writes the scene and renders it here.

[How to connect ↓](#connect)

3

## Try the sample

No file yet? A small scene from this service renders in a few seconds; then try your own.

[Render the sample](#upload)

## New

Storage (beta) · Phone scans · draft video · the whole turn in one sheet

Storage (beta)Monthly plans

### Keep what you render

Finished renders and their scenes stay, with no expiry while you are subscribed.

Saved automatically · render again later · .blend 10 GB

[See plans →](https://render.janction.jp/pricing)

-   Basic200 GiB · 1 person
-   Standard1 TiB · 3 people
-   Pro5 TiB · 5 people

1,500 / 4,500 / 15,000 JPY a month

Scans.spz · 3DGS .ply

### Render a phone scan

![Render a phone scan](images/img_001.webp)

Send what your scan app exports: Blender 5.3 renders it, from a preview to a 360° video.

Subject only · fewer points · stood upright

[Try it in the workbench →](https://render.janction.jp/start)

PreviewLong animations

### Draft video

![Draft video](images/img_002.webp)

Before rendering every frame, up to 24 small frames played over the real length, with the estimate for all of them.

[Try it in the workbench →](https://render.janction.jp/start)

Preview360°

### The whole turn in one sheet

![The whole turn in one sheet](images/img_003.webp)

Before a 360° video, 24 frames every 15° in one sheet, back side included.

[Try it in the workbench →](https://render.janction.jp/start)

## On the wire

● Live usage of render.janction.jp · external use only

Updated Nov 28, 2026, 23:05 JST · source [/v1/stats](https://render.janction.jp/v1/stats), refreshed every 5 minutes

**6,651**renders since launch (2026-09-30)

**6,248**GPU-minutes rendered since launch

**1,484**renders sent from AI apps over MCP · 30 days

**99%**of renders succeed · 7 days

### By window

|  | Renders | From AI apps | Success | GPU-min | Median round trip |
| --- | --- | --- | --- | --- | --- |
| 24 hours | 976 | 135 | 98% | 525 | 3 s |
| 7 days | 2,794 | 583 | 99% | 1,286 | 4 s |
| 30 days | 5,397 | 1,484 | 99% | 3,951 | 6 s |

### Which AI apps · 30 days

-   Codex658
-   ChatGPT438
-   Claude154
-   Claude Code138
-   DeepSeek Harness46
-   Cursor36
-   Notion14

Completed renders grouped by the AI app that submitted them over MCP. The plain HTTP API and the CLI are counted in the totals but not here. The operator's own tests, benchmarks, monitoring and testers' keys are excluded. Success counts failures on JANCTION's side; failures caused by what was sent, such as an error in the script, are left out.

Track record (last 30 days, external use only): agents connect from Codex, ChatGPT, Claude, Claude Code and DeepSeek Harness; 99% of renders succeed; median 6 s from submit to result. 6,651 renders since launch. [Status](https://render.janction.jp/status)

## Straight from the scene

What JANCTION Render is

JANCTION Render is a cloud GPU render farm for Blender that AI agents call as an MCP server or HTTP API. Send a .blend file, a bpy script or a 3D file (glTF / FBX / USD), preview in seconds, and get frames or an MP4 back from JANCTION's NVIDIA GPUs. Every preview also returns a verdict on what is wrong, such as too dark, blown out, no light or an object out of frame, and the bpy code to fix it, so the agent can correct the scene before the final render. No local Blender or GPU is needed.

From an AI app, connect the MCP URL and say:

“Using JANCTION Render, build a glossy red cube rotating on a gray floor and show me a 4-frame preview. If it looks right, render 24 frames at 1280x720 as an MP4.”

Start from your problem: [what is really free](https://render.janction.jp/free-blender-cloud-rendering) · [render without a GPU](https://render.janction.jp/render-blender-without-gpu) · [cloud rendering, step by step](https://render.janction.jp/blender-cloud-rendering).

![Six material balls: glass to car paint](images/img_004.png)

**Fig.** — Glass, gold, skin, emission, car paint and plastic. Each one is a Principled BSDF with a few inputs changed. [Case No. 5](https://render.janction.jp/examples/ex05_material_balls)

## How it works

Send · preview · estimate · final

1

### Send

A .blend (textures alongside), a bpy script, a 3D file (glTF / GLB, FBX, USD, OBJ, STL, PLY, Alembic), or a phone scan (a Gaussian splat .spz or a 3DGS .ply). Blender 3.6 / 4.2 / 4.5 / 5.0 / 5.2 / 5.3, Cycles or EEVEE. A missing camera or light is added for you

2

### Preview

1 to 4 frames tiled in one image in a few GPU seconds (up to 1280x720), with a verdict (too dark, blown out, no light, object out of frame) and the bpy code that fixes it. Lighting presets night / overcast / studio / sunset (`environment="compare"` shows all four). Also a long animation as a draft video at its real length; a 360° as the whole turn in one sheet

![A 4-frame preview rendered by JANCTION Render](images/img_005.png)

The 4-frame preview Claude.ai got from that prompt: 4 GPU seconds. The 24-frame 720p MP4 took 58 GPU seconds. Both fit in what a new key gets for free.

3

### Estimate

GPU seconds, wall time and the price before anything runs. A paid final waits for approval. Spending caps per key and per job

4

### Final

PNG / EXR frames or MP4 / WebM / ProRes / GIF / WebP. Up to 3,000 frames per instruction (run as parts under one job id), 1080p on free time, 4K on prepaid credit. Every final comes with a delivery check (all frames, size, black frames, flicker). Before the full range, a 10-frame test with the same settings. A finished render can become a public share page (/r/<id>)

Blender 3.6, 4.2 and 4.5 are there too: pass blender='4.5' (or '4.2', '3.6'), and a script that stops on Blender 5 because it uses an older API is rendered again on 4.5, 4.2 or 3.6 automatically.

## The Render Journal

Real renders on the production GPU · 25 cases and counting

[All cases →](https://render.janction.jp/examples)

Data visualizationCase No. 28 · 0.5 JPY

### [A 3D network graph in four clusters](https://render.janction.jp/examples/ex28_network_graph)

[![A 3D network graph in four clusters](images/img_006.png)](https://render.janction.jp/examples/ex28_network_graph)

Nodes sized by degree and coloured by cluster, edges to the two nearest neighbours.

[Read the case →](https://render.janction.jp/examples/ex28_network_graph)

Motion graphicsCase No. 27 · 5.4 JPY

### [Kinetic type with an overshoot](https://render.janction.jp/examples/ex27_kinetic_type)

[
<video src="https://render.janction.jp/media/ex27_kinetic_type.mp4" controls poster="https://render.janction.jp/media/ex27_kinetic_type-poster.png"></video>
](https://render.janction.jp/examples/ex27_kinetic_type)

Each letter scales 0 → 1.25 → 1 and rises from the floor, three frames after the one before.

[Read the case →](https://render.janction.jp/examples/ex27_kinetic_type)

Product shotCase No. 26 · 0.4 JPY

### [A ceramic mug on a wooden board](https://render.janction.jp/examples/ex26_ceramic_mug)

[![A ceramic mug on a wooden board](images/img_007.png)](https://render.janction.jp/examples/ex26_ceramic_mug)

An open cylinder with Solidify, a torus handle and a dark disc of coffee. Glossy glaze at roughness 0.15.

[Read the case →](https://render.janction.jp/examples/ex26_ceramic_mug)

Report · Workflow

### [Read the preview before you pay for the final](https://render.janction.jp/#how)

A sheet of 1 to 4 frames comes back in seconds with a verdict (too dark, blown out, no light, out of frame) and the bpy code that fixes it.

[Read the report →](https://render.janction.jp/#how)

Report · Numbers

### [What a Blender render costs, measured](https://render.janction.jp/blender-render-cost)

GPU seconds and yen for real jobs on one RTX PRO 6000, from a 4-frame preview to Blender's Classroom scene.

[Read the report →](https://render.janction.jp/blender-render-cost)

[![An isometric office corner](images/img_008.png)Interior · 0.4 JPYAn isometric office corner](https://render.janction.jp/examples/ex25_isometric_office)

[
<video src="https://render.janction.jp/media/ex24_gear_train.mp4" controls poster="https://render.janction.jp/media/ex24_gear_train-poster.png"></video>
Motion graphics · 5.5 JPYThree gears turning at their real ratios](https://render.janction.jp/examples/ex24_gear_train)

[
<video src="https://render.janction.jp/media/ex23_paper_boat.mp4" controls poster="https://render.janction.jp/media/ex23_paper_boat-poster.png"></video>
Motion graphics · 13.8 JPYA paper boat at dawn, from one sentence](https://render.janction.jp/examples/ex23_paper_boat)

[
<video src="https://render.janction.jp/media/ex22_turntable_clock.mp4" controls poster="https://render.janction.jp/media/ex22_turntable_clock-poster.png"></video>
Turntable · 4.8 JPYA 360° turntable of the same clock](https://render.janction.jp/examples/ex22_turntable_clock)

[![Four studio shots of a real model](images/img_009.png)Product shot · 2 JPYFour studio shots of a real model](https://render.janction.jp/examples/ex21_product_clock)

[
<video src="https://render.janction.jp/media/ex12_logo_ring_spin.mp4" controls poster="https://render.janction.jp/media/ex12_logo_ring_spin-poster.png"></video>
Motion graphics · 5.3 JPYA brushed-metal logo ring, one turn](https://render.janction.jp/examples/ex12_logo_ring_spin)

[![Two product boxes with printed panels](images/img_010.png)Product shot · 0.7 JPYTwo product boxes with printed panels](https://render.janction.jp/examples/ex20_packaging_box)

[![A sci-fi corridor lit by its own strips](images/img_011.png)Environment · 0.7 JPYA sci-fi corridor lit by its own strips](https://render.janction.jp/examples/ex17_scifi_corridor)

## When to use it

-   an AI coding agent built a Blender scene and needs the final image or video
-   a .blend or bpy animation needs GPU rendering and an MP4
-   a model exported as glTF / FBX / USD / OBJ should be rendered with Cycles without opening Blender
-   a pipeline needs a Blender rendering API instead of a render farm web form

## Built so an agent can pay safely

-   the price of a final comes back before it runs; a paid one waits for the user's approval
-   `POST /v1/me/limits` sets a per-job and per-day cap for the key; a job over the cap is refused (403) before anything is reserved
-   `Idempotency-Key` makes a retried request render once; `Retry-After` says when to come back
-   fixed-price outcomes (`/v1/outcomes` turntable / product-shot) never charge more than the quoted price\_yen

## Connect from your AI

MCP URL: `https://render.janction.jp/mcp`

| from | how |
| --- | --- |
| Claude.ai | Plugins (older menu: Customize → Connectors) → Add custom connector → the URL above. "Connect" opens a page that creates a free key |
| ChatGPT | Plugins → search "JANCTION Render" → Install plugin (listed in the directory). A .blend attached to the chat reaches the tools |
| Claude Code | `claude mcp add --transport http janction-render https://render.janction.jp/mcp` |
| Codex | `codex mcp add janction-render --url https://render.janction.jp/mcp` |
| Cursor / VS Code | [Add to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=janction-render&config=eyJ1cmwiOiAiaHR0cHM6Ly9yZW5kZXIuamFuY3Rpb24uanAvbWNwIn0%3D) [Add to VS Code](vscode:mcp/install?%7B%22name%22%3A%20%22janction-render%22%2C%20%22type%22%3A%20%22http%22%2C%20%22url%22%3A%20%22https%3A%2F%2Frender.janction.jp%2Fmcp%22%7D) [Add to LM Studio](https://lmstudio.ai/install-mcp?name=janction-render&config=eyJ1cmwiOiAiaHR0cHM6Ly9yZW5kZXIuamFuY3Rpb24uanAvbWNwIn0%3D)
The button opens the editor; confirm and it is added. By hand: Streamable HTTP at the URL above |
| Terminal AIs | [Gemini CLI / Antigravity](https://render.janction.jp/gemini-cli-blender) · [Kimi Code](https://render.janction.jp/kimi-code-blender) · [Qwen Code](https://render.janction.jp/qwen-code-blender) · [OpenCode](https://render.janction.jp/opencode-blender) · [GitHub Copilot CLI](https://render.janction.jp/copilot-cli-blender) · [DeepSeek Harness](https://render.janction.jp/deepseek-blender) (dsh-mcp-client). One line each (a plugin or `mcp add`); OAuth issues a free key |
| Grok · Perplexity · Le Chat · Notion | Connectors (plugins) → custom MCP → the URL above. In [Grok](https://render.janction.jp/grok-blender), send a local file through an [/upload](https://render.janction.jp/upload) link |
| Windsurf · Cline · Goose · others | Streamable HTTP at the URL above. OAuth, or `Authorization: Bearer <API key>`. [llms-install.md](https://github.com/JasmyLab-JANCTION/janction-render/blob/main/llms-install.md) |
| Local files as they are | `claude mcp add janction-render -e JANCTION_RENDER_SERVER=https://render.janction.jp -- uvx --from janction-render janction-render-mcp` (stdio; sends a large .blend in parts), or `uvx janction-render preview <file>` |
| Blender · Maya · Houdini · Cinema 4D | [Blender add-on](https://render.janction.jp/blender-addon) (preview, estimate and final from the Render properties panel), [Maya / Houdini / C4D submitters](https://render.janction.jp/maya-houdini-cinema4d) |
| Plain HTTP | `curl -X POST https://render.janction.jp/v1/keys` for a key (no sign-up) → [OpenAPI](https://render.janction.jp/openapi.json) |

[Every app, step by step](https://render.janction.jp/blender-mcp) · Package: [PyPI](https://pypi.org/project/janction-render/) · Code: [GitHub](https://github.com/JasmyLab-JANCTION/janction-render)

## Tools (13)

| tool | what it does |
| --- | --- |
| `scene_info` | read without rendering: cameras, frame range, resolution, missing files |
| `render_preview` | fast 1 to 4 frame preview (up to 720p); returns the image, a verdict and fix code |
| `render_estimate` | minutes and JPY before rendering, and whether it fits the free time |
| `render_final` | final render (PNG / EXR frames, or MP4 / WebM / ProRes video), frames rendered in parts |
| `render_status / render_download / render_cancel` | status and eta, download (links valid 24 h, `only='mp4'` for the video alone), cancel |
| `billing / render_info` | balance and free time left, worker availability, accepted formats and presets |
| `render_share / render_unshare` | make a finished render a public page (/r/<id>) or take it down; `listed=true` asks for the gallery |
| `asset_search` | search Poly Haven (CC0) models, textures and HDRIs by name; put `'polyhaven:<id>'` in `asset_urls` |
| `render_import_file` | take a file attached to the chat (.blend, glTF, FBX, USD, OBJ, STL, .py) and make it a scene\_id (apps where attachments reach tools, such as ChatGPT) |

## What one key can do

|  | free key | key that has paid 500 JPY or more | monthly plan (1,500 JPY+) |
| --- | --- | --- | --- |
| Previews | within the welcome credit, then free up to 2 GPU-minutes a day | same | same |
| Finals | up to 1080p, within the welcome credit | up to 4K, 0.1 JPY per GPU-second (10 GPU-hours per job) | same |
| .blend size | up to 1 GB (other 3D files and scripts 512 MB) | up to 5 GB | up to 10 GB |
| Kept | 24 hours after last use | normally 7 days | 30 days after last use |

Never used for training. Download links last 24 hours and are renewed on request while the files are kept.

## What your yen renders

0.1 JPY per GPU-second (6 JPY per GPU-minute) · measured on the production GPU

Welcome creditWelcome + saved cardFirst top-up 100First top-up 500First top-up 3,000First top-up 10,000Basic / monthStandard / monthPro / month

You pay**free**

Credit**500 JPY**

GPU time**1.4 GPU-hours**

| Measured job | GPU s | Price | How many |
| --- | --- | --- | --- |
| [4-frame preview, 720p](https://render.janction.jp/benchmarks) | 4.0 s | 0.4 JPY | ≈ 1,250 |
| [1080p still, 128 samples (six material balls)](https://render.janction.jp/examples/ex05_material_balls) | 7.0 s | 0.7 JPY | ≈ 714 |
| [24-frame 720p turntable MP4](https://render.janction.jp/examples/ex02_turntable_headphones) | 58.3 s | 5.8 JPY | ≈ 85 |
| [5-second 720p animation, 120 frames](https://render.janction.jp/examples/ex23_paper_boat) | 138.2 s | 13.8 JPY | ≈ 36 |
| [1440² glass product still, 128 samples](https://render.janction.jp/examples/ex01_product_bottle) | 166.5 s | 16.7 JPY | ≈ 30 |

Counts are credit ÷ the measured price of each job on the production GPU. Your own scene may take more or less; render\_estimate quotes it before anything runs. After the welcome credit, previews stay free up to 2 GPU-minutes a day (about 30 four-frame previews).

[Start free →](https://render.janction.jp/start)[Add 100 JPY →](https://render.janction.jp/start)[Full pricing](https://render.janction.jp/pricing)

Credit goes to this browser's key. For the key your AI app uses, pay from the link the AI gives you.

## Three products, one key

Callable from MCP or HTTP

ProductMetered

### [Render API](https://render.janction.jp/products#render)

![](images/img_004.png)

A .blend, a bpy script or a 3D file in; frames (PNG / EXR) or a video (MP4 / WebM / ProRes) out. Preview first, estimate, then the final.

**metered: 0.1 JPY per GPU-second; a new key's welcome credit of up to 500 JPY covers the first renders. A 24-frame 720p MP4 is about 6 JPY.**

ProductFixed ceiling

### [3D Preview API](https://render.janction.jp/products#preview)

![](images/img_009.png)

A GLB / FBX / USD / OBJ (for example an AI-generated asset) in; four stills at 0 / 90 / 180 / 270 degrees out, studio lighting, optional transparent background. Thumbnails and QA.

**fixed ceiling: 6 JPY per asset at 1080p or square (0 while the free time covers it).**

ProductFixed ceiling

### [Product Turntable API](https://render.janction.jp/products#turntable)

<video src="https://render.janction.jp/media/ex22_turntable_clock.mp4" controls poster="https://render.janction.jp/media/ex22_turntable_clock-poster.png"></video>

The same 3D file in; one full rotation as an MP4 (24 fps, 24 / 48 / 96 frames, 720p or 1080p) out. Product pages and portfolios.

**fixed ceiling: 9 to 59 JPY per video depending on size and frames (0 while the free time covers it).**

## API

POST /v1/try    JSON {scene\_script | scene\_url}   first 720p preview without a key + a key to continue, in one response (1 per network per day)
POST /v1/keys                      temporary key (no sign-up)
POST /v1/files  (multipart file)    .blend / .py / .glb ...  -> scene\_id
POST /v1/files/{id}/assets         assets (textures, glTF .bin)
POST /v1/estimate {kind, frames..}  time estimate, quota check (no render)
POST /v1/jobs   {scene\_id, kind: info|preview|final, environment?, blender?, ...}   (Idempotency-Key header makes retries safe)
POST /v1/outcomes/turntable | product-shot   fixed-price outcomes: price\_yen quoted first and never exceeded (GET /v1/outcomes)
POST /v1/me/limits {job\_yen, day\_yen}   spending caps per key; over-cap jobs are refused (403) before anything is reserved
GET  /v1/jobs/{id}                 status, eta, artifacts, cost
GET  /v1/jobs/{id}/artifacts/{name}
POST /mcp                           remote MCP (Streamable HTTP)

[Benchmarks](https://render.janction.jp/benchmarks) (measured GPU seconds) · [OpenAPI](https://render.janction.jp/openapi.json) · [Status](https://render.janction.jp/status) · [llms.txt](https://render.janction.jp/llms.txt) (the guide agents read first) · [llms-full.txt](https://render.janction.jp/llms-full.txt) · [Security](https://render.janction.jp/security) · [FAQ](https://render.janction.jp/faq) · [GitHub](https://github.com/JasmyLab-JANCTION/janction-render)

## Guides

Classified by what you are trying to do

### Getting started

-   [Blender render farm for AI agents](https://render.janction.jp/blender-render-farm)
-   [Blender cloud rendering, step by step](https://render.janction.jp/blender-cloud-rendering)
-   [Blender MCP server for rendering](https://render.janction.jp/blender-mcp)
-   [How to render Blender without a GPU](https://render.janction.jp/render-blender-without-gpu)
-   [Run a bpy script on a cloud GPU](https://render.janction.jp/bpy-script-cloud-gpu)
-   [Render a .blend file online on a GPU (free tier): upload, preview, final](https://render.janction.jp/render-blend-file-online)
-   [Render a Blender animation online as an MP4 (free tier): frames, samples, time](https://render.janction.jp/render-blender-animation-online)
-   [Blender add-on: render the open file on cloud GPUs (free tier)](https://render.janction.jp/blender-addon)
-   [Render Maya, Houdini and Cinema 4D scenes on cloud GPUs with Cycles (free tier)](https://render.janction.jp/maya-houdini-cinema4d)
-   [Blender Cycles is slow on my MacBook: what to do](https://render.janction.jp/blender-slow-on-macbook)
-   [Blender render options for creators: compare looks, before/after video, social cuts, EXR passes, auto samples, delivery check](https://render.janction.jp/blender-render-options)

### By AI app

-   [Claude Code + Blender: render on a cloud GPU](https://render.janction.jp/claude-code-blender)
-   [Codex + Blender: render on a cloud GPU](https://render.janction.jp/codex-blender)
-   [ChatGPT + Blender: render without a GPU](https://render.janction.jp/chatgpt-blender)
-   [Claude + Blender: render without a GPU](https://render.janction.jp/claude-blender)
-   [Cursor + Blender: render on a cloud GPU](https://render.janction.jp/cursor-blender)
-   [VS Code + Blender: render on a cloud GPU](https://render.janction.jp/vscode-blender)
-   [Windsurf + Blender: render on a cloud GPU](https://render.janction.jp/windsurf-blender)
-   [Gemini CLI / Antigravity + Blender: render on a cloud GPU](https://render.janction.jp/gemini-cli-blender)
-   [Grok + Blender: render on a cloud GPU](https://render.janction.jp/grok-blender)
-   [Kimi Code (Kimi K3) + Blender: render on a cloud GPU](https://render.janction.jp/kimi-code-blender)
-   [OpenCode + Blender: render on a cloud GPU](https://render.janction.jp/opencode-blender)
-   [Qwen Code + Blender: render on a cloud GPU](https://render.janction.jp/qwen-code-blender)
-   [GitHub Copilot CLI + Blender: render on a cloud GPU](https://render.janction.jp/copilot-cli-blender)
-   [DeepSeek + Blender: render on a cloud GPU (Harness MCP, API tool calling)](https://render.janction.jp/deepseek-blender)

### 3D files and products

-   [Render a glTF / FBX / USD / OBJ file online (no Blender)](https://render.janction.jp/render-3d-file-online)
-   [Render 3D that an AI agent generated](https://render.janction.jp/ai-agent-generated-3d)
-   [Product turntable video from a 3D model, online](https://render.janction.jp/blender-turntable-online)
-   [7-angle product shots from ChatGPT or Claude, rendered on a cloud GPU](https://render.janction.jp/product-shots-multi-angle)
-   [Make a 360-degree product video with AI: glTF to turntable MP4 on a cloud GPU](https://render.janction.jp/product-turntable)
-   [glTF, GLB or FBX to MP4 by API: render a 3D file into a video on a cloud GPU](https://render.janction.jp/gltf-to-mp4)
-   [Render an AI-generated 3D model (Meshy, Tripo, Rodin, Hunyuan3D) into product shots and a turntable](https://render.janction.jp/ai-3d-model-render)

### Free and cost

-   [Free Blender cloud rendering: what is actually free](https://render.janction.jp/free-blender-cloud-rendering)
-   [How much does cloud rendering a Blender video cost? Measured GPU seconds and prices](https://render.janction.jp/blender-render-cost)
-   [How to render a 3D model or Blender scene for free (2026): five ways compared](https://render.janction.jp/render-3d-for-free)
-   [Render Blender on an NVIDIA RTX PRO 6000 Blackwell (96 GB) without buying one: measured times and price per frame](https://render.janction.jp/rtx-pro-6000-blender-rendering)

### API and teams

-   [Blender rendering API](https://render.janction.jp/blender-render-api)
-   [Headless Blender rendering in the cloud (CI, batch, scripts)](https://render.janction.jp/headless-blender-cloud)
-   [Headless Blender as an API: run your own GPU server or call a hosted one](https://render.janction.jp/blender-headless-api)
-   [JANCTION Render for companies and teams: terms, data handling, invoices and pricing](https://render.janction.jp/for-teams)

### Compared

-   [Blender render farm APIs compared (2026)](https://render.janction.jp/blender-render-farm-api-comparison)
-   [Blender MCP servers compared: local (Blender Lab MCP, blender-mcp, Blender Agent Bridge) vs cloud (Sceneplane, JANCTION Render)](https://render.janction.jp/blender-mcp-comparison)
-   [Google Colab vs JANCTION Render for Blender rendering](https://render.janction.jp/google-colab-vs-janction-render)
-   [JANCTION Render vs SheepIt: free Blender rendering for AI agents vs a volunteer farm](https://render.janction.jp/janction-vs-sheepit)
-   [JANCTION Render vs BlendSwap Render Farm](https://render.janction.jp/janction-vs-blendswap)
-   [JANCTION Render vs RebusFarm, GarageFarm and Fox Renderfarm: what is different](https://render.janction.jp/janction-vs-rebusfarm)
-   [Best render farms for AI agents (2026): Blender rendering from Claude, ChatGPT and Cursor](https://render.janction.jp/best-render-farms-for-ai-agents)

### Help

-   [FAQ](https://render.janction.jp/faq)
-   [Fix Blender render errors: pink textures, missing files, script exceptions, no camera, out of memory](https://render.janction.jp/fix-blender-render-errors)

### More

-   [How long do render farms keep your renders? Blender render farm file retention compared (2026)](https://render.janction.jp/render-farm-file-retention)
-   [Keep Blender renders and scenes in the cloud: JANCTION Render monthly plans with JANCTION Storage (beta)](https://render.janction.jp/blender-render-storage)
-   [Blender render farm GPUs and VRAM compared (2026): which farms give a job 96 GB?](https://render.janction.jp/blender-render-farm-gpu-memory)

## Questions

### What is JANCTION Render?

A cloud GPU rendering service for Blender whose interfaces are MCP tools, an HTTP API and a command line, so AI agents (Claude, ChatGPT, Claude Code, Codex, Cursor) and pipelines can render without a local GPU.

### Can I keep my renders?

Every monthly plan includes JANCTION Storage (beta): renders and scenes are kept for as long as you are subscribed (Basic 200 GiB, Standard 1 TiB for 3 people, Pro 5 TiB for 5 people). .blend uploads go up to 10 GB. After cancelling, saved work can still be opened and downloaded for 90 days after the paid period ends.

### Can I continue from an earlier render?

Yes, on a monthly plan. A final's reply carries a one-time link to open it in storage, where each version lists its results and source scene. Ask your AI to open the earlier render and render it again with the same settings, or open it from the browser workbench.

### Can I upload a large .blend file?

Every monthly plan uploads .blend files up to 10 GB. Scenes with packed textures can be sent as they are and rendered to the final.

### Is JANCTION Render the same as Smart Render by JANCTION?

No. Smart Render (SmartRender) is a separate service from the same operator, JasmyLab Inc.: a browser upload service that renders .blend files on distributed GPUs, in development. JANCTION Render is the MCP server and HTTP API for AI agents and is live, with a welcome credit of up to 500 JPY per new key. Numbers, partners and dates published about one do not describe the other; the fact sheet at /facts is the primary source for JANCTION Render.

### Which agents and apps can use it?

Claude.ai, ChatGPT, Claude Code, Codex, Cursor and any MCP client; curl or any HTTP library; the Python package janction-render.

[All 36 questions →](https://render.janction.jp/faq)

No high-end GPU? Turn your 3D into images and video.

A Blender file or a scene an AI wrote: preview, fix and finish it on cloud GPUs.

[Try your own file for free](https://render.janction.jp/start)[Build it with an AI and try](https://render.janction.jp/start?mode=script)[Pricing in full](https://render.janction.jp/pricing)