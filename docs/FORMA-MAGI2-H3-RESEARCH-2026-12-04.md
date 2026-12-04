# Forma, MAGI-2 free access, MiniMax-H3 laptop check (2026-12-04)

## Question

Can `wrong-nebula/forma` be used in this pipeline or improve it? Is there a free
way to run MAGI-2 for video generation? Does this laptop support MiniMax-H3?

## Method and coverage

- `agent-reach` GitHub and web searches, plus repository reads.
- Two `last30days` runs (last30days v3.31.0): "forma rust headless blender for AI
  agents" and "MAGI-2 video generation open weights", 2026-11-04..2026-12-04,
  sources Reddit, Hacker News, GitHub, web grounding.
- Coverage gap: YouTube failed with an SSL error in both runs; X was not
  enabled. No video/transcript evidence is included.
- Raw outputs: `~/Documents/Last30Days/forma-rust-headless-blender-for-ai-agents-raw-v3.md`
  and `~/Documents/Last30Days/magi-2-video-generation-open-weights-raw-v3.md`
  (each has a `## WebSearch Supplemental Results` appendix).

## Forma (https://github.com/wrong-nebula/forma)

What it is: a ~1.7 MB pure-Rust headless B-rep/polyhedral modeling engine for AI
agents. CLI, WASM/npm (`forma-3d`), and MCP server. Primitives, booleans,
bevel/shell/subsurf, GLB/OBJ/STL/STEP/3MF export, 4-view studio PNG, SVG
blueprints. GPL-3.0.

What it is not, per its own README and ROADMAP:

- No keyframes, timeline, camera animation, armatures, or video encoding.
- Animation, rigging and a headless PBR/EEVEE-style renderer are explicitly
  out-of-core companion apps that consume Forma GLB output.
- No NURBS/analytic CAD surfaces; `.blend` export needs an optional Blender
  bridge.
- Repo is days old; benchmarks are self-published. Community discussion
  ([HN](https://hn.svelte.dev/item/50742681)) disputes the headline multipliers
  and notes missing character/animation features.

Fit with this pipeline: cannot replace the bpy blockout or JANCTION cloud
render. `build_scene.py` depends on keyframed camera/object animation and
JANCTION returns frames; Forma produces static meshes and still previews only.

Useful now, in order of effort:

1. Plan-stage preview gate (recommended): when a `scene_spec` contains
   hard-surface props, write a small Forma-Pipe proxy and run
   `npx -y forma-3d eval --strict --render proxy.png` (about 3 ms, zero GPU) to
   check proportions before spending JANCTION credits. Offline and spend-free.
2. Static prop library: author real props as Forma-Pipe, export GLB. Blocked
   for the paid path: the pipeline sends generated bpy text to JANCTION and has
   no asset-upload route for GLB. Would need either a mesh-import step in
   generated bpy (embedding OBJ/GLB data) or a JANCTION upload API.
3. MCP integration: `forma-mcp` exposes `eval`, `inspect`, `tx`, `export`
   (about 789 tokens of schema) if an agent should model props directly.

Verdict: additive, optional. Revisit only if the companion animation/render
apps ship a headless video path.

## MAGI-2 free access (Sand.ai)

Model split:

- MAGI-2 Preview: 114B total / about 6B active MoE, Apache 2.0, weights on
  [Hugging Face](https://huggingface.co/sand-ai/MAGI-2-preview), code at
  [SandAI-org/MAGI-2-preview](https://github.com/SandAI-org/MAGI-2-preview).
- MAGI-2 flagship: 480B, hosted only; weights not released as of 2026-12-04.

Self-hosting Preview is not a free path: official deployment needs 8x Hopper
GPUs and about 307 GB of checkpoints ([dev.to hardware
check](https://dev.to/leopixtv/can-you-self-host-magi-2-480b-moe-hardware-reality-check-cloud-multi-model-alternatives-3gee)).
The community NVFP4 quant needs about 96 GB single-card VRAM and has no partial
offload; Colab A100 runs go OOM ([audit](https://ridlo.id/notes/audit-self-host-magi-2-preview-colab-cli-dan-guardrail-gpu-ephemeral)).
There is no official Hugging Face Space or confirmed Sand.ai free quota
([toolnavs](https://toolnavs.com/zh/article/3721-magi-2-shi-pin-mo-xing-zen-me-yong-zai-na-ti-yan-an-miao-duo-shao-qian)).

Free-ish routes (all limited or third-party):

| Route | What you get | Caveat |
|---|---|---|
| WaveSpeedAI starter credits | A few playground runs | Unofficial reseller; credits exhaust |
| LibTV launch promo | About 0.05 CNY/sec, limited window | Region/promo dependent |
| VidMuse free plan | 100 one-time credits, watermarked 720p | Not a pipeline source |
| "Free trial" sites (magi-2.online and similar) | Unverified | Do not wire into automation |

Cheapest legitimate route: hosted API about $0.08/sec at 1080p with audio, i.e.
about $1.20 per 15 s clip ([WaveSpeedAI](https://wavespeed.ai/magi-2-api)).
That is above the current Seedance 2.5 480p per-clip cost, and quality is near
parity on Artificial Analysis (Elo 1165 vs 1161, overlapping intervals).

Community sentiment: "H3 is local, Magi is api. End of comparison lol." -
[u/Ferriken25](https://reddit.com/r/StableDiffusion/comments/1y65ra7/magi2_vs_minimax_h3_test_01/19t8hhkge2lj5/).
The free local lane people actually use is the MiniMax H3 ecosystem, not
MAGI-2.

Verdict: no free production route. Do not depend on trial sites. If a quality
comparison is ever needed, spend a few dollars through WaveSpeedAI or LibTV
rather than building a dependency.

## MiniMax-H3 laptop check (https://github.com/MiniMax-AI/MiniMax-H3)

Repo facts: H3-Base is a 33B dense Omni Transformer plus a Qwen3-VL-32B text
encoder, Visual VAE and Audio VAE, BF16 checkpoints, MiniMax H3 Community
License (not an OSI license). Reference deployment is SGLang/vLLM/diffusers/
ComfyUI, and the README's examples serve with `--num-gpus 4`.

This laptop (measured 2026-12-04):

| Part | Value |
|---|---|
| CPU | Intel Core Ultra 7 255U, 12 cores / 14 threads |
| GPU | Intel integrated graphics (about 2 GB shared), no CUDA |
| `nvidia-smi` | absent |
| RAM | 31.5 GB |
| Free disk | 293 GB on C: |

Verdict: not supported. The model needs multiple 80 GB-class CUDA GPUs; even
the frozen weights exceed this machine's RAM, and there is no CUDA, ROCm or
usable accelerator path for SGLang/vLLM/ComfyUI. 293 GB free disk could hold
one checkpoint family, but cannot run it.

Practical alternatives: hosted H3 API, or rent 4xH100 for a test at roughly
$8-12/hour. Neither belongs in the current per-clip pipeline.

## Prototype: plan-stage Forma preview gate

Added 2026-12-04, offline and spend-free.

- `pipelines/blender_kie/forma_preview.py` translates the `build_scene.py`
  blockout into Forma-Pipe: 6 m ground pad, capsule subject (sphere 0.45 plus
  cylinder 0.22 x 1.1), companion cube 1.2 at (-1.8, 0, 0.6), palette colours.
  It runs `forma-3d eval --strict --scene --out proxy.glb --render proxy.png`
  and writes `preview.json` with the spec hash, render size, camera move and
  resolution.
- `pipelines/blender_kie/tests/test_forma_preview.py` covers pipe translation,
  palette conversion, validation and the render path with a fake executable.
- Usage:

  ```bash
  cd pipelines/blender_kie
  python forma_preview.py --spec scene_spec.example.json --out runs/forma-preview/demo
  ```

  `FORMA_BIN` points at a forma executable; otherwise `npx -y forma-3d` is used.

Verified run on `scene_spec.example.json`: exit 0, 512x512 four-view PNG,
about 2.5-4.6 s wall including npx startup, ground, subject and companion
visible in all four views. Full offline suite: 89 tests OK.

Limits:

- The render is a static auto-framed four-view, not the spec's camera path.
  It checks proportions and placement before JANCTION, not motion.
- Geometry is a proxy: the 30 m bpy ground becomes a 6 m pad so the framing
  stays readable; no lights, materials or animation beyond flat colours.
- `npx` needs network on first run or a warm npm cache. Set `FORMA_BIN` for a
  fully offline run.
- It is a manual gate, not wired into `plan` or `render`; the paid path is
  unchanged.

## Recommendations for this repository

1. Do not swap Blender/JANCTION or KIE. Nothing researched changes the current
   provider choices.
2. Optional, low-risk: add a Forma plan-stage preview for hard-surface props
   (offline, spend-free) - subject to approval before any implementation.
3. If model comparison becomes a real goal, add a provider-neutral video stage
   (submit/poll/download) so KIE, MAGI-2 hosted, and H3 hosted can be tested
   behind a budget cap. Do not build on free trials.
4. Keep the local machine out of the render path; the laptop has no CUDA GPU.

## Sources

- Forma: https://github.com/wrong-nebula/forma,
  https://github.com/wrong-nebula/forma/blob/main/ROADMAP.md,
  https://hn.svelte.dev/item/50742681,
  https://explainx.ai/blog/forma-rust-headless-blender-replacement-mcp-3d-agents-github-december-2026
- MAGI-2: https://github.com/SandAI-org/MAGI-2-preview,
  https://huggingface.co/sand-ai/MAGI-2-preview,
  https://dev.to/leopixtv/can-you-self-host-magi-2-480b-moe-hardware-reality-check-cloud-multi-model-alternatives-3gee,
  https://ridlo.id/notes/audit-self-host-magi-2-preview-colab-cli-dan-guardrail-gpu-ephemeral,
  https://wavespeed.ai/magi-2-api,
  https://toolnavs.com/zh/article/3721-magi-2-shi-pin-mo-xing-zen-me-yong-zai-na-ti-yan-an-miao-duo-shao-qian,
  https://reddit.com/r/StableDiffusion/comments/1y65ra7/magi2_vs_minimax_h3_test_01/
- MiniMax-H3: https://github.com/MiniMax-AI/MiniMax-H3,
  https://huggingface.co/MiniMaxAI/MiniMax-H3
