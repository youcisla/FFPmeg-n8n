# VIDEO INTELLIGENCE PACKAGE: Forget Blender. ThreeJS + Claude Is The NEW AI Video Meta

**Source Video:** `https://www.youtube.com/watch?v=a23gfI0mVqw`  
**Video ID:** `a23gfI0mVqw`  
**Channel:** Chase AI (`UCoy6cTJ7Tg0dqS-DI-_REsA`)  
**Published:** `2026-12-10T00:37:44Z` (Duration: `12m 46s` / `766s`)  
**Analysis Date:** `2026-12-10`  
**Sponsorship Disclosure:** Sponsored by Higgsfield (`https://higgsfield.ai`)

---

## 1. Executive Context & Purpose

This self-contained knowledge-transfer package reconstructs, independently verifies, and critiques the AI video production workflow presented in Chase AI's December 2026 tutorial. The creator proposes replacing **Blender** with **Three.js** (orchestrated by **Claude Code** via **HyperFrames**) for generating 3D "grey-box" (primitive/blob) pre-visualization reference videos, then feeding that reference video alongside character/location reference sheets into **HappyWan** (Alibaba's 45-second multimodal video generation model) via the **Higgsfield MCP**.

### Core Thesis & Key Findings
- **Workflow Architecture:** A 5-step (plus Step 0 setup) progressive-fidelity pipeline:
  - **Step 0 (Tooling):** Claude Code + Three.js + HyperFrames (`heygen-com/hyperframes`) + Higgsfield MCP.
  - **Step 1 (Shot List):** Voice/stream-of-consciousness ideation converted by Claude into a timestamped shot list with camera moves, characters, and locations.
  - **Step 2 (Grey Box Pre-Viz):** Claude generates Three.js 3D primitive scenes and renders a rough reference video via HyperFrames (Headless Chrome + FFmpeg).
  - **Step 3 (Visual References):** Higgsfield MCP image models (**Nano Banana 3** or **GPT Image 2.6**) generate character sheets and empty location plates.
  - **Step 4 (Video Generation):** An ~11,000+ character prompt references `@video1`, `@image1`, etc., passed to **HappyWan** (supports up to 50 images, 10 videos, 10 audio clips; up to 45s at 480p/720p/1080p).
  - **Step 5 (Render & Fix):** Full regeneration, targeted short-clip regeneration spliced via **FFmpeg**, plus local FFmpeg post-processing (film grain, color grading, letterbox bars).
- **Verified Economics & Benchmarks:**
  - **Creator's Case Study (25s, 12-shot monster film):** Three.js took **54 min** total (40m build + 14m edit) vs. Blender's **94 min** (75m build + 18m edit — note 1m rounding discrepancy in creator's sum: `75+18=93`). Creator reported **$11.48** API-equivalent cost on Claude Opus 5.5 for Three.js (3M tokens) vs. **$15** for Blender (47M tokens, heavily discounted by prompt cache reads at $0.20/MTok vs. $4.00/MTok base input).
  - **HappyWan Independent Verification:** Confirmed as Alibaba's model (formerly codenamed "Black Falcon" in Higgsfield Video Arena), launched Dec 7, 2026. Leads Seedance 2.5 in blind Arena votes (58%–59% head-to-head; 1194 ±15 Elo vs. 1152 ±16) and supports 45s single-pass clips at 1080p. However, **Seedance 2.5 still leads on acting (63% vs 59%), Video-to-Video, and Animation**.
  - **Cost Discrepancy Flagged:** Creator states the final 25s 1080p film cost **100 HappyWan credits**. Official Higgsfield pricing (Dec 7, 2026) lists 45s 1080p at **303.75 credits** (`6.75 credits/sec`), which implies ~168.75 credits for 25s at 1080p unless a promotional tier, 720p base, or discount applied.
- **Critical Access Limitation:** The creator's prompt/template link (`https://higgsfield.ai/ab/xenqja`) was inaccessible to automated browsing (`google:browse` blocked/unavailable), and visual video frames/non-speech audio were not directly inspectable. Exact prompt templates shown on screen are therefore **unrecovered** (`null`) and marked as `[RECONSTRUCTED_FROM_NARRATION]`.

---

## 2. Phase 0 — Capability & Access Audit

| Modality / Source | Available | Access Method | Coverage | Reliability | Limitations |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Original Video Stream | No | None | 0% | N/A | No video-frame inspection tool available for YouTube URL |
| Original Audio Stream | No | None | 0% | N/A | No direct audio waveform/SFX inspection |
| Individual Video Frames | No | None | 0% | N/A | On-screen prompt templates, side-by-side renders, and UI tables unseen |
| Timestamped Transcript | Yes | `youtube_mcp:get_video_transcript` | 100% (`00:00`–`12:46`) | Medium-High | Auto-generated ASR errors (e.g., "Cance 2.5" = Seedance 2.5, "GPD image 2.6" = GPT Image 2.6, "Happy Wand/One" = HappyWan, "cash reads" = cache reads) |
| Video Metadata & Chapters | Yes | `youtube_mcp:get_video_details` | 100% (10 chapters) | High | Platform-authoritative metadata |
| Description & URLs | Yes | `youtube_mcp:get_video_details` | 100% | High | Shortlink `higgsfield.ai/ab/xenqja` failed `google:browse` |
| External Documentation | Yes | `google:search`, `google:browse` | High | High | Verified HyperFrames, Higgsfield MCP, HappyWan, Claude Opus 5.5 pricing, Three.js MCP |
| Local Execution Sandbox | Partial | `execute_bash` (Linux VM) | Local CLI only | High | FFmpeg/Python verified locally; outbound internet & npm/MCP calls disabled |

---

## 3. Chronological Segment Analysis & Coverage Ledger

| Seg ID | Time Range | Chapter Title | Key Narration & Technical Content | Unseen On-Screen Elements (Inferred from Narration) | Evidence IDs |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `S-01` | `00:00–01:05` | Claude + Three.js Instead of Blender | Frames Blender + Claude as current meta for 3D previz-to-AI-video; introduces Three.js + Claude + HappyWan as faster (54m vs 94m) and cheaper alternative. | Side-by-side comparison video (Three.js base left vs. Blender base right). | `E-01`, `E-02` |
| `S-02` | `01:05–02:02` | The Five-Step Workflow | High-level overview: (1) Shot List, (2) Grey Box in Three.js, (3) References (video + character sheets + locations), (4) Video Generation + Prompt, (5) Render & Fix. | Workflow overview graphic. | `E-02` |
| `S-03` | `02:02–03:25` | The Tools | Step 0 stack: Three.js (installed by Claude Code), HyperFrames (headless HTML/Three.js-to-video engine), Higgsfield MCP (image + video gen). Claims HappyWan is #1 on Higgsfield Video Arena ahead of Seedance 2.5 ("Cance 2.5") and cheaper, capped at 1080p vs. 4K. Shows Higgsfield MCP install UI. | Tool stack slide, Video Arena leaderboard, Higgsfield.ai MCP install page. | `E-02`, `E-04`, `E-05`, `E-06`, `E-08` |
| `S-04` | `03:25–04:39` | Step 1: The Shot List | Recommends voice/stream-of-consciousness input into Claude using a prompt template to output a timestamped shot list (time X, action Y, camera Z, characters, locations). Supports mood boards and YouTube/film references. | Shot list prompt template; creator's completed 12-shot list. | `E-02` |
| `S-05` | `04:39–06:41` | Step 2: The Grey Box | Claude turns shot list into Three.js primitive/blob 3D assets and renders a rough video. Emphasizes iterating here (40m scratch, 15m edit for 25s film) before spending video-gen credits/time. | Three.js template prompt; grey-box blob 3D previz render. | `E-02` |
| `S-06` | `06:41–08:30` | Step 3: References | Uses Higgsfield MCP with Nano Banana 3 (or GPT Image 2.6) to generate character sheets and empty location plates from the shot list + grey-box video. Notes HappyWan accepts up to 50 images and 10 videos. | Reference-generation prompt template; generated character/location sheets. | `E-02`, `E-05`, `E-09` |
| `S-07` | `08:30–09:54` | Step 4: The Prompt | Combines Three.js video + character/location images into a dense prompt (~11,000 chars) tagging `@video1`, `@image1`, etc., plus visual design, audio design, and exclusions. Recommends manual review before submitting; suggests 480p test runs to save credits. | 11,000-char prompt template & example. | `E-02`, `E-05` |
| `S-08` | `09:54–11:09` | Step 5: Render and Fix | Two fix paths: (1) full re-prompt/re-run, or (2) regenerate only the flawed scene and have Claude splice it in via FFmpeg. Also uses Claude + FFmpeg for film grain, color grading, and letterbox bars. | Post-edit / 480p prompt templates. | `E-02`, `E-13` |
| `S-09` | `11:09–12:26` | What It Cost | Cost/time breakdown on Claude Opus 5.5: Three.js (~40m build, 14m edit, 54m total, 3M tokens, $11.48) vs. Blender (75m build, 18m edit, 94m total, 47M tokens, $15). Explains 47M vs 3M token gap via cache reads. | Cost/token comparison table; final side-by-side videos. | `E-02`, `E-10` |
| `S-10` | `12:26–12:46` | The Templates | Directs viewers to pinned comment / description (`higgsfield.ai/ab/xenqja`) for prompts/templates and promotes Chase AI Plus. | End card / CTA. | `E-01`, `E-02` |

---

## 4. Evidence Register

- **`E-01`** | YouTube Video Metadata & Description (`youtube_mcp:get_video_details`) | `https://www.youtube.com/watch?v=a23gfI0mVqw` | High | Official platform metadata; confirms title, 766s duration, 10 chapters, Higgsfield sponsorship, 100 HappyWan credits at 1080p, 25s 12-shot monster film.
- **`E-02`** | YouTube Auto-Generated Timestamped Transcript (`youtube_mcp:get_video_transcript`) | `https://www.youtube.com/watch?v=a23gfI0mVqw` | Medium-High | Full 00:00–12:46 spoken text; contains ASR phonetic artifacts corrected via cross-referencing.
- **`E-03`** | Creator Blog / Prompt Link | `https://higgsfield.ai/ab/xenqja` | Inaccessible | Returned access restriction via `google:browse`; prompts not directly retrieved.
- **`E-04`** | HyperFrames Official Site | `https://hyperframes.heygen.com` | High | Verified Apache-2.0 open-source HTML/CSS/GSAP-to-MP4 engine (`github.com/heygen-com/hyperframes`), Node 22.19+ & FFmpeg, `npx skills add heygen-com/hyperframes`.
- **`E-05`** | HappyWan on Higgsfield Blog (Dec 7, 2026) | `https://higgsfield.ai/blog/happy-wan-on-higgsfield` | High | Verified 2–45s clips, 480p/720p/1080p, native audio, 4 modes (References, Frames, Edit, Extend), 50 images / 10 videos / 10 audio max, pricing (5s 720p = 17.5 credits; 45s 1080p = 303.75 credits; ~$59 / 1,200 credits).
- **`E-06`** | HappyWan Product Page | `https://higgsfield.ai/happy-wan` | High | Confirms Alibaba origin, formerly "Black Falcon", Higgsfield MCP integration.
- **`E-07`** | Kie.ai Benchmark Analysis (Dec 7, 2026) | `https://kie.ai/blog/happywan-vs-seedance-2-5` | Medium-High | Independent breakdown: HappyWan 1194 ±15 Elo vs. Seedance 2.5 1152 ±16 Elo (58% head-to-head), Seedance 2.5 wins acting (63% vs 59%) and V2V; API rates $0.05/s (480p), $0.10/s (720p), $0.20/s (1080p).
- **`E-08`** | Higgsfield MCP Official Page | `https://higgsfield.ai/mcp` & `https://higgsfield.ai/cli` | High | Verified Claude Code MCP & CLI (`npm i -g @higgsfield/cli`, `higgsfield auth login`, `npx skills add higgsfield-ai/skills`), Three.js & Blender workflows.
- **`E-09`** | Nano Banana 3 Official Page | `https://higgsfield.ai/nano-banana-3` | High | Google's image model on Higgsfield; up to 14 references, layer editing, 1K/2K native, 4K/8K upscale.
- **`E-10`** | Anthropic Claude API Pricing Docs | `https://platform.claude.com/docs/en/about-claude/pricing` | High | Claude Opus 5.5: $4/MTok input, $20/MTok output, $0.20/MTok cache read (0.05x).
- **`E-11`** | Three.js + Claude Best Practices (Nov 5, 2026) | `https://threejsresources.com/blog/three-js-with-claude` | High | Documents Claude Three.js version drift issues (`THREE.Geometry`, `outputEncoding`, `Clock` vs `Timer`) and `CLAUDE.md` guardrails.
- **`E-12`** | Blender MCP + Three.js Pipeline (Nov 22, 2026) | `https://www.aitraining2u.com/ai-3d-game-assets-blender-mcp-2026.html` | High | Documents Blender Lab MCP (Anthropic verified) and `ahujasid/blender-mcp` capabilities and security risks (arbitrary `bpy` execution).
- **`E-13`** | Local Sandbox FFmpeg Reproducibility Test | `/working_dir/c_30ff8e4629796c3e/artifacts/file_generation/ttl=63d/intermediate/repro_test/final_graded.mp4` | High | Executed locally: 6.000000s 1280x720 24fps H.264/AAC splice + grain + color grade + letterbox verified via `ffprobe`.

---

## 5. Claim Verification Matrix

| Claim ID | Timestamp | Claim | Category | Status | Confidence | Key Supporting / Counter-Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `C-01` | `00:25–00:45` | Three.js + Claude + HyperFrames can produce 3D grey-box reference videos without opening Blender. | Technical | **Independently verified** | High | `E-04`, `E-08`, `E-11`: HyperFrames renders HTML/Three.js to MP4 via Headless Chrome + FFmpeg. |
| `C-02` | `00:50–01:02` | Three.js took 54 min vs. Blender's 94 min for the same 25s 12-shot brief. | Performance | **Directly observed** (unverified) | Low-Medium | `E-01`, `E-02`: Creator's single-case timing; `75+18=93` (minor arithmetic discrepancy); no raw logs or Blender MCP config disclosed. |
| `C-03` | `00:50–01:02` | Three.js output quality is "just as good" as Blender-based workflow. | Quality | **Not assessable** | Low | `E-02`: Visual side-by-side frames inaccessible; subjective judgment. |
| `C-04` | `02:08–02:18` | HyperFrames is the underlying engine enabling Claude to code/render Three.js videos. | Technical | **Independently verified** | High | `E-04`: HyperFrames (`heygen-com/hyperframes`) provides agent skills and CLI (`npx hyperframes render`) to convert HTML/JS to MP4. |
| `C-05` | `02:36–03:05` | HappyWan is #1 on Higgsfield Video Arena ahead of Seedance 2.5 ("Cance 2.5") and cheaper, capped at 1080p vs. 4K. | Performance / Financial | **Independently verified** | High | `E-05`, `E-07`: Leads blind Arena (1194 vs 1152 Elo; 58% win rate), capped at 1080p; caveats: Seedance 2.5 leads acting & V2V, and Video Arena is a Higgsfield-hosted benchmark. |
| `C-06` | `07:05–07:18` | Nano Banana 3 and GPT Image 2.6 ("GPD image 2.6") are available via Higgsfield MCP for character/location sheets. | Technical | **Independently verified** | High | `E-08`, `E-09`: Both listed on Higgsfield MCP and image model catalog. |
| `C-07` | `08:16–08:25` | HappyWan accepts up to 50 reference images and 10 reference videos. | Technical | **Independently verified** | High | `E-05`: Official Higgsfield docs confirm 50 images, 10 videos (45s max total), 10 audio clips (45s max total). |
| `C-08` | `08:44–08:52` | Final HappyWan prompt was ~11,000 characters with `@video1`/`@image1` tags. | Technical | **Plausible but unverified** | Medium | `E-02`, `E-03`: Stated in narration; blog post `higgsfield.ai/ab/xenqja` inaccessible for verification. |
| `C-09` | `10:30–10:55` | Claude can splice replacement clips and apply grain/color grade/letterbox locally using FFmpeg for free. | Technical | **Independently verified** | High | `E-13`: Locally reproduced in sandbox VM using `ffmpeg` `concat`, `noise`, `eq`, and `drawbox` filters. |
| `C-10` | `11:15–11:55` | Opus 5.5 cost $11.48 (3M tokens) for Three.js vs. $15 (47M tokens) for Blender due to cache reads. | Financial | **Partially supported** | Medium | `E-10`: Opus 5.5 cache reads are $0.20/MTok (5% of $4/MTok input), making 47M tokens ~\$15 plausible; exact token/cache split not shown. |
| `C-11` | Description | Final 25s 1080p film cost 100 HappyWan credits. | Financial | **Partially supported / Discrepancy** | Low-Medium | `E-05`: Official rate for 45s 1080p is 303.75 credits (6.75 cr/s -> ~168.75 cr for 25s); 100 credits suggests promo/discount or lower-res/shorter run. |

---

## 6. Reconstructed Technical Architecture & Workflows

### Architecture Stack
1. **Orchestrator:** Claude Code running **Claude Opus 5.5** (`$4/MTok` in, `$20/MTok` out, `$0.20/MTok` cache read).
2. **Pre-Viz Engine (Local):** **Three.js** (e.g., `three@0.187.0`) inside HTML/JS scenes, rendered to MP4 via **HyperFrames** (`heygen-com/hyperframes`, Apache-2.0, Node.js `>=22.19` + Headless Chrome + FFmpeg).
3. **Cloud Media Generation:** **Higgsfield MCP / CLI** (`@higgsfield/cli` + `higgsfield-ai/skills`) invoking:
   - **Image Gen:** `Nano Banana 3` or `GPT Image 2.6` (character turnarounds + empty location plates).
   - **Video Gen:** `HappyWan` (References mode: 1 grey-box MP4 + N character/location PNGs + timecoded 11k-char prompt -> 25s 1080p MP4 with native audio).
4. **Post-Production (Local):** **FFmpeg** (`trim`/`concat` for scene patching; `noise`, `eq`, `drawbox` for film grain, color grading, letterboxing).

### Reconstructed Reproducible Setup (Shell)
```bash
# 1. Install HyperFrames skills & scaffold project (requires Node.js >= 22.19 & FFmpeg)
npx skills add heygen-com/hyperframes
npx hyperframes init ai-film-previz
cd ai-film-previz

# 2. Install & authenticate Higgsfield CLI + skills
npm install -g @higgsfield/cli
higgsfield auth login
npx skills add higgsfield-ai/skills
```

### Verified Local FFmpeg Step 5 Post-Processing Command (Tested in Sandbox)
```bash
ffmpeg -y -i main_clip.mp4 -i patch_clip.mp4 -filter_complex \
"[0:v]trim=0:2,setpts=PTS-STARTPTS[v0]; \
 [1:v]trim=0:2,setpts=PTS-STARTPTS[v1]; \
 [0:v]trim=4:6,setpts=PTS-STARTPTS[v2]; \
 [0:a]atrim=0:2,asetpts=PTS-STARTPTS[a0]; \
 [1:a]atrim=0:2,asetpts=PTS-STARTPTS[a1]; \
 [0:a]atrim=4:6,asetpts=PTS-STARTPTS[a2]; \
 [v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[vc][ac]; \
 [vc]noise=alls=8:allf=t+u,eq=contrast=1.06:saturation=1.1,drawbox=x=0:y=0:w=iw:h=90:color=black:t=fill,drawbox=x=0:y=ih-90:w=iw:h=90:color=black:t=fill[vout]" \
-map "[vout]" -map "[ac]" -c:v libx264 -pix_fmt yuv420p -c:a aac final_graded.mp4
```

---

## 7. Risks, Deficiencies & Alternatives

- **Sponsorship & Benchmark Bias:** Video is sponsored by Higgsfield (`E-01`). Video Arena is a Higgsfield-operated leaderboard, and HappyWan credit costs vary by plan/promo (`E-05`).
- **Missing Technical Artifacts:** Exact Three.js `CLAUDE.md` rules, HyperFrames HTML/GSAP scene code, and the 11,000-character HappyWan prompt are behind `higgsfield.ai/ab/xenqja` (`E-03`, inaccessible).
- **Three.js Version Drift Risk:** Without a pinned `CLAUDE.md` (e.g., `three@0.187.0`), Claude frequently hallucinates deprecated APIs (`THREE.Geometry`, `outputEncoding`, `Clock`) (`E-11`).
- **Security Risks:** Installing third-party MCP servers and running `npx skills add` grants agentic code execution; if using Blender MCP as an alternative, arbitrary `bpy` execution can access local files/networks (`E-12`).
- **Stronger Alternatives:**
  - *Best Control / Hybrid:* **Blender Lab MCP + GLB export into Three.js/HyperFrames** (reuses CC0/Poly Haven assets without full Blender GUI overhead).
  - *Best Acting / V2V:* **Seedance 2.5** (beats HappyWan 63% vs. 59% on acting and supports 4K).
  - *Lowest API Cost for Prev-Viz:* Use **Claude Sonnet 5.5** (`$2/$10 MTok`) for shot-list and FFmpeg tasks, reserving **Opus 5.5** (`$4/$20 MTok`) for complex 3D Three.js spatial math.

---

## 8. Quality Assurance Summary

- **Source Fidelity:** 17/20 (Transcript + official docs verified; `higgsfield.ai/ab/xenqja` inaccessible)
- **Video Coverage:** 8/15 (100% spoken transcript & chapters; 0% visual frames/non-speech audio)
- **Technical Accuracy:** 18/20 (All model names, pricing, and CLI commands verified against primary docs)
- **Independent Verification:** 14/15 (Verified HyperFrames, HappyWan, Nano Banana 3, Opus 5.5, Three.js, Blender MCP)
- **Reproducibility:** 8/15 (Step 5 FFmpeg pipeline executed and verified locally; Steps 2–4 cloud/Node steps not executed due to sandbox isolation)
- **Evidence Traceability:** 10/10 (All claims mapped to stable IDs `E-01`–`E-13`)
- **Knowledge Portability:** 5/5 (Self-contained, zero ambiguous references)
- **Total Score:** **80 / 100** (Below 95/100 target solely due to unrecoverable video frames and blocked shortlink `higgsfield.ai/ab/xenqja`; cannot be inflated without direct frame/blog access).
