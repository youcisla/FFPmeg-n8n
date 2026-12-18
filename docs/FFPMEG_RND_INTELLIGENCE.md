# FFPMEG_RND_INTELLIGENCE.md

**Research package for GPT-6.3 Astra (Codex)**  
**Repository under study:** `youcisla/FFPmeg-n8n`  
**Research date:** 2026-12-18  
**Evidence rule:** “Verified” = read in primary source or repository source at the stated date. “Reported” = vendor or secondary claim not independently reproduced. “Local” = repository code or artifact. Nothing below was implemented or paid for.

---

## A. Executive decision brief

### The single most important finding

**The repository’s final cinematic frames are not 3D renders. They are KIE Seedance 2 Mini AI-video clips conditioned on 3D previsualization.** The README states the long pipeline is “32 Blender blockouts on JANCTION → 32 KIE Seedance 2 Mini 480p clips driven by the previz reference → assembly,” and the short path is “Three.js + HyperFrames previz → Seedance 2 mini clips on KIE → ElevenLabs → ffmpeg.”

This changes the entire quality strategy. The question “how do we make Three.js look photoreal?” is mostly the wrong question. The quality leverage is:

1. **How expressive the previz motion/camera guide is** (currently four primitives and four fixed camera moves — audit F-01–F-04).
2. **How well the reference plates and prompt condition the video model** (currently a fixed concatenation with no reference tagging — audit F-07).
3. **Which video model is used and at what resolution** (currently Seedance 2 Mini at 480p, 15 s segments).
4. **Whether the narration/script and edit are strong enough to make AI footage feel like documentary** rather than “AI slop.”

Any plan that spends the next cycle building a better offline 3D renderer will improve the *guide*, not the *finished frame*, unless the architecture is deliberately changed to render final frames in 3D. That is a legitimate strategic option, but it is a different project with different economics.

### Highest-impact recommendations

| # | Recommendation | Class | Why it matters |
|---|---|---|---|
| 1 | Treat the audit’s P0 findings (F-01–F-04, F-06, F-08, F-24) as the real backlog; do not re-litigate them | **ADOPT** | They are source-confirmed and already match the owner’s stated pain. |
| 2 | Replace ElevenLabs free-tier narration with **Kokoro-82M** as the zero-cost default, keep ElevenLabs as paid premium | **ADOPT** | ElevenLabs free API returns HTTP 402 for library voices; repo is blocked on it. Kokoro is Apache 2.0, 54 voices, 8 languages, MOS 4.024 vs Piper 2.847. |
| 3 | Build a **schema-driven previz compiler**, not per-shot LLM code generation | **ADOPT** | F-01 proves the shot prompt is not even used to build geometry; a schema with a fixed camera/lighting/character library is the 10× coding reduction. |
| 4 | Make previz **motion-and-camera-first**, not beauty-first: silhouette character, 3–5 s holds, one motivated move per shot, no full-body walking | **ADOPT** | The video model supplies the look; previz supplies timing, parallax, and blocking. Avoids foot-slide and uncanny faces. |
| 5 | Benchmark **Seedance 2 Mini 480p vs HappyWan 45 s single-pass** on *accepted cost per finished second*, not Arena Elo | **EXPERIMENT** | HappyWan is $0.05/s at 480p and $0.10/s at 720p, 2–45 s, billed on output + reference seconds; 45 s single pass may cut seams and retries. |
| 6 | Upgrade HyperFrames and pin **`--workers 1` / `PRODUCER_LOW_MEMORY_MODE`** for laptop renders | **ADOPT** | HyperFrames sizes workers at 1,536 MiB each; 1080p/DSF-2 can cost ~6.8 GiB per browser and kill a 24 GiB container. A 166 s vertical render of 13 clips only finished with `--workers 1` on 8 GB. |
| 7 | Remove MCP from the DeepSeek/Claude Code production path; use Python provider adapters and repo-local skills | **ADOPT** | DeepSeek’s Anthropic endpoint ignores `mcp_servers` and does not support `mcp_tool_use`/`mcp_tool_result`; Claude Code disables tool search on non-first-party base URLs, and deferred MCP tools can 400. |
| 8 | Run Anthropic’s `/doctor prompt-audit` and delete stale CLAUDE.md/skills/hooks | **ADOPT** | Anthropic’s Dec 2026 guidance explicitly says over-instruction and “IMPORTANT/NEVER” language can make newer models go off track. The owner reports “too many instructions, agents, skills and hooks.” |
| 9 | Add **negative-control QA fixtures** and an independent reviewer; self-review is not verification | **ADOPT** | The 305-test suite is strong but self-authored; the repo records “CI review is self-review only; Codex had no credits.” |
| 10 | Resolve the **architecture contradiction**: the brief says “zero paid cloud rendering” but the default path is paid JANCTION + paid KIE | **BLOCKED decision** | README: “Nothing renders on this laptop: Blender runs on JANCTION, video generation on KIE.” Astra must choose: cloud-render budget, local-previz-only, or local-final-render. |

### The strategic fork Astra must decide

**Option 1 — Keep AI video as the final renderer (recommended for quality per dollar).**  
Invest in previz expressiveness, reference assets, prompt compilation, model benchmark, and editorial craft. Final frames are Seedance/HappyWan. 3D is a guide. This matches the current code and the owner’s budget constraints.

**Option 2 — Move final rendering into 3D.**  
Only rational if the owner accepts Blender Cycles CPU (slow) or cloud GPU (paid), or a WebGPU Three.js renderer with baked lighting (possible but a large engineering effort). Blender EEVEE headless is **not supported on headless Windows systems** and has no CPU fallback; EEVEE is viable only on Linux/macOS with a GPU driver. On a Windows laptop, local EEVEE is effectively blocked. This option should be **rejected** for the current development phase.

---

## B. Coverage ledger

| Domain | Status | Primary sources inspected | Key gaps / limits |
|---|---|---|---|
| A. Documentary craft | Partial | Repo’s secondary analysis of Chase AI workflow (`docs/VIDEO_INTELLIGENCE_PACKAGE.md`); general craft knowledge | No direct frame-level analysis of Fern/MagnatesMedia/Bloomberg; no competitor retention data (and none should be invented). |
| B. 3D quality | Strong on diagnosis | `build_scene.py`, `sculta_previz.py`, audit F-01–F-06; MPFB/Mixamo/Poly Haven licenses; Blender EEVEE headless limitation | No local benchmark of Blender vs Three.js previz on this host; no asset-library trial. |
| C. Rendering architecture | Strong | HyperFrames PRs #8452/#5795; Three.js r171+ WebGPU docs; Blender 5.x release notes; repo spike (360 frames in 29.2 s) | SwiftShader fallback untested; WebGPU headless flags not verified on this Windows host. |
| D. AI video providers | Partial | KIE Seedance 2 Mini docs via repo register; HappyWan KIE rates; Veo/Kling price snapshots; Wan 2.2 VRAM | KIE exact credit price is opaque; Seedance 2.5 limits unverified and disabled; HappyWan vendor claims not reproduced. |
| E. Audio/TTS | Strong | Kokoro vs Piper MOS; ElevenLabs 402 evidence; DeepSeek TTS price; repo loudnorm code | No listening test; no Kokoro vs ElevenLabs blind A/B on this script. |
| F. Coding-agent workflows | Strong | DeepSeek Anthropic compatibility table; Claude Code prompt-caching docs; Anthropic Dec 2026 best-practices article; MCP compatibility issues | DeepSeek automatic cache hit rate for Claude Code sessions not measured. |
| G. Continuous learning | Good | `claude-improve` (MIT), `DannyMac180/skills`, Claude Code hooks/SessionEnd docs, repo’s new `evolve` skill + JSONL CLI | No evaluation of whether `/evolve` reduces repeat mistakes; needs before/after metric. |
| H. Automation/reliability | Strong | Repo audit, migration plan, ledger/resume/preflight; n8n 3.5.6 advisories | No live end-to-end run; no benchmark harness (F-21). |
| I. Independent QA | Partial | VBench/VBench-2.0 papers; repo mechanical checks; negative-control concept | No correlation study on this content; no human preference set. |
| J. Distribution | Good | YouTube Shorts ≤3 min; YouTube “inauthentic content” policy; TikTok AI disclosure; repo T-13 | Instagram/Facebook exact specs not verified; TikTok organic specs geo-blocked per repo. |
| K. Economics | Good | DeepSeek pricing; KIE observed receipt; HappyWan KIE rates; repo dry-run estimates | Acceptance rates unknown; retry cost unknown; no invoice-level verification. |
| L. Security/licensing | Strong | Poly Haven CC0, Mixamo royalty-free restrictions, GSAP non-OSI, HyperFrames Apache-2.0, n8n Sustainable Use, FFmpeg GPLv3 build, repo guards | AI-model commercial terms for generated characters not audited line-by-line; no legal review. |

**Access limitations:** the `dev.to` article on TTS licensing failed to fetch; TikTok organic upload specs were geo-blocked in the repository’s own research; Instagram/Facebook specifications were not verified in this pass. The repository’s own `RESEARCH-REGISTER` explicitly warns that its external rows are “reported, not confirmed” because raw page extracts were not preserved and direct fetches were blocked on 2026-12-10.

---

## C. Ranked discovery register

Stable IDs are provided for Astra’s traceability. Impact is judged against the weighted ranking in the brief.

| ID | Domain | Discovery | Evidence (date) | Recommendation | Expected impact | Effort | Risk | Confidence |
|---|---|---|---|---|---|---|---|---|
| D-01 | Architecture | Final frames are AI-generated from previz, not 3D-rendered | README 2026-12-12; audit runtime reconstruction | **ADOPT** as planning premise | Very high | None | Low | High |
| D-02 | Quality | Previz has 4 primitives, 4 camera presets, no character animation, no asset system | Audit F-01–F-06, source-confirmed | **ADOPT** as P0 backlog | Very high | Medium | Low | High |
| D-03 | Cost | ElevenLabs free API rejects library voices with HTTP 402 | Repo evidence + third-party PRs | **REPLACE** default with Kokoro; keep ElevenLabs paid | High | Low | Low | High |
| D-04 | Audio | Kokoro-82M is Apache 2.0, 54 voices, 8 languages, MOS 4.024 vs Piper 2.847 | MDPI MOS table; Cartesia/Artificial Analysis | **ADOPT** as free default; **EXPERIMENT** A/B vs ElevenLabs | High | Low | Medium (emotional delivery) | Medium-high |
| D-05 | Rendering | HyperFrames memory is worker-count × 1,536 MiB; 1080p/DSF-2 can be ~6.8 GiB/browser | PR #8452 (Nov 2026); PR #5795 | **ADOPT** `--workers 1`, upgrade, avoid DSF-2 | High | Low | Low | High |
| D-06 | Agent | DeepSeek Anthropic endpoint ignores `mcp_servers` and `cache_control`; no `mcp_tool_use` | DeepSeek compatibility table | **REMOVE** MCP from production path | High | Low | Low | High |
| D-07 | Agent | Claude Code disables MCP tool search on non-first-party base URL; deferred MCP tools can 400 | PR #16720; docs PR #2029 | **ADOPT** repo-local skills + Python adapters | High | Low | Low | Medium-high |
| D-08 | Agent | DeepSeek has automatic disk prefix caching ($0.003/M hit vs $0.15/M miss off-peak) | DeepSeek docs | **EXPERIMENT** measure hit rate; don’t assume Claude Code markers work | Medium | Low | Low | High |
| D-09 | Agent | Anthropic’s Dec 2026 guidance: strip CLAUDE.md, `/doctor prompt-audit`, deny rules, sandbox, hooks, fresh context | claude.dev 2026-12-16 | **SIMPLIFY**; run audit | High | Low | Low | High |
| D-10 | QA | VBench aligns with human preference in some dimensions but motion correlation is weaker; VBench-2.0 adds Human Fidelity/Physics/Commonsense | VBench/VBench-2.0 papers | **EXPERIMENT** a lightweight local subset, not a full leaderboard | Medium | Medium | Medium | Medium |
| D-11 | Video | HappyWan 45 s single-pass is $0.05/s 480p, $0.10/s 720p, billed on output + reference seconds | KIE docs via repo register | **EXPERIMENT** vs Seedance mini on accepted cost/second | High | Medium | Medium (vendor claims) | Medium |
| D-12 | Video | Seedance 2 Mini observed 57 credits ($0.285) for 15 s against a 36-credit quote | Repo README | **ADOPT** budget headroom ≥ 1.6× | High | None | Low | High (local receipt) |
| D-13 | Distribution | YouTube monetization excludes mass-produced/repetitive “inauthentic” AI content | YouTube policy pages + press | **BLOCK** mass publication; build originality/fact-check gate | Very high | Medium | High | High |
| D-14 | Distribution | TikTok requires AI disclosure for realistic AIGC; generic TTS narration does not require disclosure | TikTok Creator Academy | **ADOPT** disclosure metadata step | Medium | Low | Low | High |
| D-15 | Licensing | Poly Haven/ambientCG CC0; Mixamo royalty-free commercial but no raw-file redistribution/ML training; GSAP free but non-OSI | Vendor license pages | **ADOPT** asset provenance register | Medium | Low | Low | High |
| D-16 | Reliability | 8-min output is 480×854 vertical; 8-min long-form is unusual and below YouTube’s recommended 1080p | README | **DECIDE** product format: 16:9 1080p long-form vs vertical 8-min | Very high | Medium | High (product) | High |
| D-17 | Performance | 360 frames in 29.2 s ≈ 12.3 fps; 8-min 11,616 frames ≈ 15.7 min single worker | Repo local measurement | **EXPERIMENT** reuse browser/page across shots; target ≤10 min previz | High | Medium | Low | Medium-high |
| D-18 | Reliability | Repo has no benchmark harness (F-21); comparisons are prose | Audit F-21 | **ADOPT** a minimal benchmark protocol before more features | High | Low | Low | High |
| D-19 | Security | Review gate is conditional and review is self-review | Audit F-25; README | **ADOPT** negative controls + independent reviewer | High | Medium | Medium | High |
| D-20 | Architecture | n8n workflows do not invoke the cinematic pipeline; they are a separate social pipeline | Audit F-14 | **SIMPLIFY**; keep CLI as source of truth | Medium | Low | Low | High |

---

## D. Professional filmmaking playbook

This is craft guidance, not claims about any competitor’s private workflow. It is written for a solo automated pipeline producing business-collapse documentaries.

### D.1 The eight-minute structure

Use 32 × 15 s shots as **eight 60-second movements**, each with a job:

1. **Cold open (0:00–0:30).** A concrete number, a date, an ironic contrast. No logo, no “in this video.” Example: “On paper, the company was worth $47 billion. Eighteen months later, its trucks were parked.”
2. **The promise (0:30–1:00).** What the viewer will understand by the end. One sentence.
3. **The setup (1:00–2:30).** Who, what, when, with primary-source visual evidence.
4. **The first crack (2:30–4:00).** The decision that looked rational at the time.
5. **The escalation (4:00–5:30).** The numbers that stopped working.
6. **The collapse (5:30–7:00).** The moment of no return.
7. **The consequence (7:00–7:45).** Who paid, what changed.
8. **The close (7:45–8:00).** The transferable lesson, stated plainly. No cliffhanger.

Each movement should have a **visual change** — archival, chart, map, character beat, or title card — so the film never looks like 32 variations of the same shot.

### D.2 Visual mix (recommended ratio)

| Layer | Share | Notes |
|---|---|---|
| Archival stills / documents / receipts | 30–35% | Ken Burns with 2.5D parallax; real artifacts beat generic 3D. |
| Animated charts / maps / typography | 20–25% | One variable at a time; direct labels; no 3D pie charts. |
| AI B-roll / environments | 25–30% | Empty rooms, objects, weather, city scale; avoid faces. |
| Recurring investigator | 10–15% | Silhouette, back, hands, over-the-shoulder; face only in medium shot, never a long close-up. |
| Title cards / transitions | 5% | Serif or grotesk, restrained; not “corporate template.” |

### D.3 The recurring character

The goal is **recognizability without uncanny-valley risk**.

- Build **one** original investigator from MPFB2 core assets (CC0), rig with a Mixamo/Rigify skeleton, export GLB. Do not use a celebrity likeness or a Mixamo character as the “hero” identity without checking redistribution terms.
- In previz, use a **capsule-with-shoulders** proxy, not a detailed human. The model needs blocking and scale, not skin pores.
- In final video, prefer **three-quarter back, profile, hands, and shadow**. If a face is required, use a **reference image** (character sheet) and a model with strong reference alignment; Seedance 2.0 has reported reference-alignment advantages over Kling in multi-reference tasks, but treat that as direction, not gospel.
- **Never** show a full-body walk across frame unless the model can plant feet. Cut at the waist or use a static stance with gesture. This single rule removes the most common “sliding feet” failure.
- Give the character a **prop** (folder, laptop, coffee, key) so hands have a job. Object interaction is easier to generate than empty gesturing.
- Keep the character’s wardrobe and hair **identical** across every reference image. Consistency is a reference-asset problem, not a prompt problem.

### D.4 Camera language

Replace the current four hard-coded moves with a **named move library** that the schema can select:

| Move | Use | Avoid |
|---|---|---|
| Slow push-in (dolly) | Reveal, realization | Doing it on every shot |
| Slow pull-out | Isolation, consequence | Pull-out on a face without a reason |
| Lateral track | Scale, movement through space | Fast tracks that blur |
| Crane up/down | Power, fall | Crane on a chart |
| Static with subject motion | Dialogue, observation | Static for 15 s with no motion |
| Handheld micro-drift | Documentary realism | Constant shake |
| Rack focus | Attention shift | Rack focus on text |

Rules: **one move per shot**; **3–5 s minimum hold**; **motivated by the content**; **no whip pans**; **no 360° orbit** unless the model can preserve the background.

### D.5 Lighting and environment

- If previz uses lighting at all: **one motivated key**, a practical source in frame, and a darker background. Flat ambient is the “corporate training avatar” look.
- For final AI video, describe **time of day, weather, and light direction** in the shot spec. “Late-afternoon window light from camera left, dust in the air” produces better frames than “cinematic lighting.”
- Use **Poly Haven HDRIs** for previz reflections and for reference stills; they are CC0.
- Avoid **generic glass office** unless the story is about generic glass offices. Prefer specific: a loading dock, a regional airport, a 1990s trading floor, a bankrupt storefront.

### D.6 Charts and financial communication

- One number per shot. If you need three numbers, use three shots.
- **Direct labels** on the line/bar, not a legend.
- Use **comparison anchors**: “$4.2 billion — roughly the GDP of [small country]” or “enough to fund [X] for [Y] years.”
- Animate **one variable at a time**; hold the final frame for at least 2 s.
- Cite the source **on screen** in small type: “Source: 10-K, FY2019.” This is both credibility and YouTube originality evidence.

### D.7 Sound

- Narration: **short sentences**, concrete nouns, active voice. Read the script aloud; cut anything you stumble over.
- Music: **sparse** — low drone, single piano note, restrained pulse. Avoid “corporate inspirational” stock.
- Sound design: room tone under every scene; a single transition whoosh per movement, not per cut; silence before the key number.
- Mix: voice at −16 to −14 LUFS integrated, true peak ≤ −1 dBTP; music ducked 10–14 dB under voice; no clipping.
- **Licensing:** keep a per-track license record. CC0 is safest; “royalty-free” libraries often restrict broadcast or Content ID. Do not use a track you cannot prove you licensed.

### D.8 Editing

- Cut on **action** or **shape**, not on a beat grid.
- Use **J-cuts** (audio leads picture) for narration transitions and **L-cuts** for reactions.
- **Hold the last frame** of a key shot for 12–24 frames before cutting; it lets the viewer read.
- Avoid **constant motion**. A static shot with a moving subject is more cinematic than a moving camera on a static subject.
- **Match the grade** across AI clips; the model will drift in color. Apply one LUT/grade at assembly, not per clip.

### D.9 Originality and factual accuracy

- Every factual claim gets a **source line** in the script file (SEC filing, court document, reputable reporting). The pipeline should refuse to approve a script with unsourced numbers.
- Use **primary-source visuals** wherever possible: filings, letters, advertisements, news clippings, product photos. This is the strongest defense against YouTube’s “inauthentic content” policy.
- Add an **original argument**: a pattern, a lesson, a comparison the viewer has not heard. AI can assemble; it cannot provide a point of view.

---

## E. Rendering architecture comparison

### E.1 What is actually being compared

| Path | What it produces | Frames | Cost | Windows laptop | Determinism |
|---|---|---|---|---|---|
| Blender on JANCTION | Previz blockout | 360 per shot | Paid cloud ($3.83 for 32 shots in dry run) | No local render | High (Blender) |
| Blender EEVEE local | Previz or final | — | Free | **Blocked**: EEVEE headless not supported on headless Windows; no CPU fallback | High if GPU available |
| Blender Cycles local | Final hero shots | — | Electricity | Possible on CPU, slow; GPU depends on hardware | High |
| Three.js + HyperFrames (headless Chrome) | Previz | 360 in 29.2 s measured | Free | Works (Node + Chrome) | High (paused GSAP timeline, frame-stepped) |
| Sculta | One still + ffmpeg `zoompan` | 2D move | Free/local | Works | High but not 3D |
| Forma | Offline 4-view proxy | Stills | Free/local | Works | High |
| KIE Seedance 2 Mini | **Final clip** | 15 s | Paid ($0.019–$0.041/s) | Cloud | Model-dependent |
| HappyWan via KIE | **Final clip** | 2–45 s | Paid ($0.05–$0.20/s) | Cloud | Model-dependent |
| Local Wan 2.2 Animate | Final clip | Short | Electricity | 14B: 24 GB comfortable; GGUF 8–12 GB slow at 480p; 8 GB GPU only ≤49 frames at 720p with FP8 | Model-dependent |

### E.2 The key distinction the owner must not blur

**Gray-box previsualization is not finished rendering.** The `cpp-motion-guide` project (MIT, created 2026-12-13) renders a silent 1080p MP4 on Mac Metal or Windows Direct3D 11 with no API key and is explicitly a **motion guide** for a video model — “test a camera move before you spend video credits,” not a finished cinematic render. Faster gray-box generation is not proof of faster *finished* cinematic production.

### E.3 Recommended architecture (for Astra to evaluate against the repo)

```text
series.json (schema-validated)
  ↓ deterministic compiler
scene_spec (camera move id, duration, character id, prop ids, location plate,
            lighting preset, chart spec, text overlays)
  ↓ one of:
  ├─ Three.js + HyperFrames previz  (local, free, 360 frames, browser reuse)
  ├─ Blender on JANCTION           (optional, paid, only if a benchmark wins)
  └─ Sculta / Forma stills         (cheap fallback)
  ↓ upload previz + reference plates
  ↓ provider adapter (KIE Seedance / HappyWan / future)
  ↓ per-shot approval + selective regeneration
  ↓ ffmpeg assembly + grade + loudnorm + mux
  ↓ mechanical QA + semantic QA + human spot-check
  ↓ latest-only publisher
```

**Do not** add WebGPU, Bevy, Godot, Filament, bgfx, or a C++/Rust renderer in this phase. The final frames do not come from them. If the owner wants a 3D final renderer, that is a separate decision that requires a GPU budget and a different benchmark.

### E.4 Discriminating experiments (not endless benchmarking)

| Experiment | Arms | Measure | Minimum acceptance |
|---|---|---|---|
| E1 — Previz expressiveness | A: current 4-primitive previz; B: schema-driven previz with camera library and character proxy | Blind human preference on final clips; share of shots with visible blocking; previz render time | B wins ≥60% of paired comparisons; previz ≤10 min for 8-min episode; peak RSS ≤4 GB |
| E2 — Reference conditioning | A: no reference; B: character sheet + location plate | Character identity consistency (face embedding cosine across shots); human “same person” rating | ≥0.75 cosine or ≥80% human “same person” |
| E3 — Model economics | Seedance 2 Mini 480p 15 s vs HappyWan 480p 45 s vs HappyWan 720p 45 s | Accepted cost per finished second after retries; seam count; motion quality | Winner must beat Seedance by ≥20% on accepted cost/second at equal-or-better blind preference |
| E4 — QA negative controls | Inject black frame, duplicate frame, wrong order, clipped text, silent audio, wrong aspect | Gate rejection rate | 100% rejection of injected defects; 0 false rejects on clean masters |

Run E1–E2 offline with local previz first. Only E3 needs money, and only after a dated capability extract and a capped budget approval.

---

## F. Agent engineering playbook

### F.1 What works with DeepSeek Flash through Claude Code

**Verified compatibility (DeepSeek Anthropic API docs, 2026-12-18):**

- `base_url`: `https://api.deepseek.com/anthropic`.
- Model names: `deepseek-flash` (served by DeepSeek-V4.1-Flash-1214); `claude-opus*` maps to `deepseek-v4-pro`; `claude-sonnet*`/`claude-haiku*` map to `deepseek-flash`. Unsupported non-`claude*` names return 400.
- `thinking`: supported; `budget_tokens` ignored; `output_config.effort` supported.
- `temperature`: valid 0–2, but **fixed at 1.0 in thinking mode**; `top_p` behavior differs by model.
- Images: `deepseek-flash` supports images in user messages and tool results; `deepseek-v4-pro` does not process images.
- `cache_control`: **ignored**. DeepSeek runs its own automatic disk prefix cache; `cache_creation_input_tokens` is 0, `cache_read_input_tokens` reports hits.
- `mcp_servers`: **ignored**. `mcp_tool_use` / `mcp_tool_result`: **not supported**. `container`: ignored. `code_execution_tool_result`: not supported.
- `tool_choice: "any"` returns 400 in thinking mode when only client tools are declared.
- Web tools are DeepSeek extensions (`deepseek_web_search`, `deepseek_read_url`), not Anthropic server tools.

**Practical consequences:**

1. **Do not build production around MCP.** Use Python CLI/provider adapters and repo-local skills. The Higgsfield MCP path described in the Chase AI workflow is not compatible with this endpoint.
2. **Do not assume Anthropic prompt-caching economics.** Claude Code docs warn that a gateway which removes `cache_control` markers can cause full-history uncached billing on every turn. DeepSeek’s automatic cache may still hit, but the hit rate is **unmeasured** in this workflow. Measure it via `usage.cache_read_input_tokens` before making cost claims.
3. **Cost is not the main problem.** DeepSeek Flash off-peak: $0.15/M input cache-miss, $0.003/M cache-hit, $0.60/M output; peak double. A 3M-token session costs roughly $0.45–$1.80 even without cache hits. That is 10–25× cheaper than the Opus 5.5 figure ($11.48 for 3M tokens) reported in the repo’s Chase AI analysis. The real costs are **latency**, **retries**, and **video generation**, not coding tokens.
4. **Known compatibility edge cases.** Some Claude Code flows send `tool_use` assistant messages without a thinking block and DeepSeek returns 400; a compatibility proxy (`dsv4-cc-proxy`) injects an empty thinking block. Deferred MCP tools sent as `tool_addition` blocks are rejected by third-party gateways including DeepSeek. Verify these on the pinned Claude Code version before a long run.

### F.2 Anthropic’s December 2026 guidance — and why it applies

The Claude Code team’s current position is that best practices “moved from the prompt to your setup.” Concrete shifts:

- **Remove unnecessary instructions.** Descriptions of folder structure, “think hard,” “IMPORTANT/MUST,” step-by-step instructions, and fixes for old model mistakes should be removed. Run `/doctor prompt-audit`; it checks CLAUDE.md and skills against the model you are running.
- **Let auto mode approve commands**, but know its limits: in an Anthropic study, only ~14% of humans caught a planted dangerous command, while auto mode blocked 89%. Auto mode lowers risk but does not remove it.
- **Use deny rules for what you cannot undo** (`.env`, `git reset --hard`, `git clean`, `gh pr merge`). Rules only see command text; `sh -c` can bypass them.
- **Use the sandbox** to limit what a command can reach; deny rules do not see what `npm test` opens inside `node_modules`.
- **Verify with hooks and checks**, not with more prompt text.
- **Fresh context for review**; the main session should not write code; review with a “5-nit cap.”

This is unusually well aligned with the owner’s complaint about “too many instructions, agents, skills and hooks.” The correct response is **subtraction**, not another layer.

### F.3 Recommended division of labor

| Role | Model | Why |
|---|---|---|
| Architecture, hard decisions, plan_2.md | GPT-6.3 Astra (Codex) | Strongest reasoning; independent from implementation. |
| Implementation in Claude Code | DeepSeek Flash | Cheap, long context (1M), tool calls, thinking mode. |
| Independent review | Different model or human spot-check | Avoid same-model self-review; Codex review was blocked by credits. |
| Video generation | KIE Seedance / HappyWan | Not an agent task. |
| Narration | Kokoro (default) / ElevenLabs (premium) | Not an agent task. |

### F.4 Concrete configuration

```powershell
# Windows PowerShell — Claude Code with DeepSeek
$env:ANTHROPIC_BASE_URL = "https://api.deepseek.com/anthropic"
$env:ANTHROPIC_API_KEY  = "<deepseek key>"
$env:ANTHROPIC_MODEL    = "deepseek-flash[1m]"
```

- Keep `CLAUDE.md` to **what the model cannot see**: the exact test command, the one service that is still legacy, the location of the acceptance rubric. Delete stack descriptions, folder trees, and motivational language.
- Put hard rules in `.claude/settings.json` `permissions.deny`; put “never publish” in a hook, not in prose.
- Use `Stop` hook to capture `transcript_path`; `SessionEnd` default timeout is 1.5 s, configurable up to 60 s — if `/evolve` needs to flush, set an explicit per-hook timeout.
- Prefer repo-local skills (`plan-task`, `implement-task`, `review-task`, `verify-release`, `evolve`) over MCP servers.

### F.5 What to measure

| Metric | How | Target |
|---|---|---|
| Cache hit rate | Parse `usage.cache_read_input_tokens` per request | Establish baseline; do not assume |
| Tokens per accepted task | Session JSONL + task ledger | Reduce 30% over 4 weeks |
| Time to first useful diff | Timestamp of first successful test run | Reduce 20% |
| Repeat-mistake rate | Count recurrences of same failure class in `/evolve` log | Reduce 50% |
| Cost per accepted task | DeepSeek usage × price + retries | Track, not a hard target |

---

## G. Provider economics

### G.1 Verified prices (2026-12-18)

| Item | Price | Source | Notes |
|---|---|---|---|
| DeepSeek Flash input (cache miss) | $0.15/M off-peak; $0.30/M peak | DeepSeek pricing | Peak 01:00–04:00 and 06:00–10:00 UTC weekdays. |
| DeepSeek Flash input (cache hit) | $0.003/M off-peak; $0.006/M peak | Same | Automatic disk cache. |
| DeepSeek Flash output | $0.60/M off-peak; $1.20/M peak | Same | 1M context, 384K max output. |
| KIE Seedance 2 Mini 480p | ~$0.019/s (3.8 credits/s at $0.005/credit) | Third-party analysis; repo observed 57 credits/$0.285 for 15 s | 720p reported ~$0.041/s; KIE pricing is credit-based and opaque. |
| HappyWan 480p / 720p / 1080p | $0.05 / $0.10 / $0.20 per second | KIE docs via repo register | Billed on output seconds + reference-video seconds. |
| Veo 3 | $6 per 8 s (~$0.75/s) | Replicate snapshot, 2025-07-07 | Not competitive for this budget. |
| Kling 2.5 Turbo Standard 720p | $0.04/s | CMBI snapshot | ELO 1,232; no reference-consistency guarantee. |
| ElevenLabs TTS (paid) | Repo observed $0.221 for 94 s | Repo README | Free tier 402 for library voices. |
| Kokoro-82M | $0 (Apache 2.0) + electricity | License/model card | CPU-fast, 82M params. |
| DeepSeek TTS | $0.45/10k chars list; $0.225 limited-time | DeepSeek pricing | Quality not evaluated. |

### G.2 Illustrative cost per production

Assumptions: 8-min = 480 s; 32 × 15 s Seedance Mini 480p; retry allowance 1.6×; Kokoro narration $0; Three.js previz $0; no cloud render.

| Scenario | Video (base) | Video (with 1.6× retry) | Voice | Previz | Total | Per accepted second |
|---|---|---|---|---|---|---|
| Current repo estimate (JANCTION + ElevenLabs) | $11.52 | — | $1.30 | $3.83 | **$16.65** | $0.035 |
| Zero-cloud-render, Kokoro, 480p | $9.12 | $14.59 | $0 | $0 | **$9.12–$14.59** | $0.019–$0.030 |
| Zero-cloud-render, Kokoro, 720p | ~$19.68 | $31.49 | $0 | $0 | **$19.68–$31.49** | $0.041–$0.066 |
| HappyWan 480p 45 s | $24.00 | $38.40 | $0 | $0 | **$24.00–$38.40** | $0.050–$0.080 |
| HappyWan 720p 45 s | $48.00 | $76.80 | $0 | $0 | **$48.00–$76.80** | $0.100–$0.160 |
| Ten 8-min/month, 480p Seedance | $91.20 | $145.90 | $0 | $0 | **$91–$146/month** | — |
| Thirty 8-min/month, 480p Seedance | $273.60 | $437.70 | $0 | $0 | **$274–$438/month** | — |

**Key economic conclusions:**

1. **Video generation dominates cost by 10–50× over coding inference.** A full 8-min episode in DeepSeek tokens is a few dollars at most; the video is $9–$15 minimum.
2. **The cheapest meaningful quality upgrade is not 720p — it is fewer retries and better previz.** If better previz reduces regeneration from 1.6× to 1.2×, it saves more than switching models.
3. **HappyWan is not cheaper at 480p than Seedance Mini.** It may be cheaper *per accepted second* if its 45 s single pass reduces seams and retries, but that is an empirical question (E3).
4. **Local Wan 2.2 is not economically rational on a laptop for 8-min production** at the current quality/VRAM profile. It may be rational for a few hero shots if the owner already has a 24 GB GPU; the brief says Windows laptop, not workstation.
5. **ElevenLabs free is not free for API library voices.** Kokoro removes a $0.22–$1.30 per-episode cost and a hard blocker.

### G.3 Acceptance-rate economics

Report **cost per accepted second**, not cost per generated second:

```
cost_per_accepted_second =
  (sum of all paid attempts including failed probes and retries)
  / (seconds of footage that passed independent review)
```

The repo’s observed 57-credit vs 36-credit discrepancy for a 15 s probe is exactly why budgets need headroom and why the quote function must be corrected before scaling.

---

## H. Security and licensing register

| Risk | Evidence | Mitigation | Status |
|---|---|---|---|
| Prompt injection via shot text into generated `bpy` or ffmpeg filter strings | Audit §6; `.claude/rules/blender-kie.md` already forbids free-text interpolation | Keep whitelists; generate code from schema enums, never string-interpolate creative text. | **Partially implemented** |
| Untrusted 3D assets / malicious GLB | No asset registry with provenance | Add asset registry with source URL, license, hash, and importer allowlist. | **Gap** |
| Secrets in transcripts or `.env` | Repo denies Read `.env`; `.claude/settings.local.json` gitignored | Keep deny rules; add `Read(~/.ssh/**)`, `Read(~/.aws/**)`; secret-scan commits; redact provider errors. | **Implemented, verify** |
| MCP/skill supply chain | MCP unsupported with DeepSeek; third-party skills can execute code | Do not install untrusted skills; pin skill commits; review skill code like code. | **Recommend** |
| Self-review as “independent” | README says CI review is self-review; Codex had no credits | Separate reviewer model or human spot-check; record reviewer identity and evidence. | **Gap** |
| GSAP non-OSI license | Repo T-15; GSAP Standard License is free for commercial use but not OSI/GPL-compatible | Allowed for this project; document in license register; do not redistribute as a library. | **Accepted** |
| n8n Sustainable Use license | Repo T-19; non-OSI | Self-hosted internal use is fine; do not resell n8n. | **Accepted** |
| FFmpeg GPL build | Repo T-17; gyan full build is GPLv3; 8.1.1 predates CVE fixes | Use 8.1.2+; if distributing binaries, comply with GPL or use LGPL build. | **Action: upgrade** |
| Poly Haven / ambientCG | CC0 | Safe for commercial use; keep source record. | **Safe** |
| Mixamo | Royalty-free commercial, but raw FBX/BVH cannot be redistributed or used to train ML models | Use animations in rendered output only; do not ship raw animation files. | **Accepted with restriction** |
| MPFB2 | Addon GPLv3; core assets CC0; third-party assets own licenses | Use core assets only; track third-party asset licenses. | **Accepted with restriction** |
| AI video model terms | Generated characters may have commercial-use restrictions depending on provider and plan | Record provider, plan, and terms at generation time; prefer providers with explicit commercial API terms. | **Gap** |
| YouTube “inauthentic content” | Mass-produced/repetitive AI content ineligible | Original research, primary-source visuals, human fact-check, distinct argument; do not mass-publish. | **Critical** |
| TikTok AI disclosure | Required for realistic AIGC; generic TTS exempt | Add disclosure flag in publisher metadata. | **Recommend** |
| Git artifacts / repo size | Repo tracks textures byte-exactly; masters may be large | Keep masters out of Git or use Git LFS; track manifests/hashes in Git; latest-only publisher already exists. | **Partially implemented** |
| n8n 3.5.6 | Patched Dec 2026 advisories (GHSA-crff, GHSA-892g, GHSA-3jgj, prototype pollution) | Pin 3.5.6 or later; subscribe to n8n security updates. | **Implemented** |

---

## I. Proposed technical decisions (for Astra to evaluate against the repository)

These are candidate decisions, not instructions. Each requires local source inspection before adoption.

| ID | Decision | Rationale | Requires local verification |
|---|---|---|---|
| TD-01 | **Keep AI video as final renderer for Phase 2.** 3D is previz only. | Matches current architecture; best quality per dollar. | Confirm no hidden 3D-final path or owner intent to change. |
| TD-02 | **Replace per-shot LLM code generation with a schema-driven previz compiler.** | F-01/F-02/F-04; 10× coding reduction; prompt-injection reduction. | Inspect `build_scene.py`, `threejs_previz.py`, Cinematic IR adapter. |
| TD-03 | **Add a camera-move library and character/prop/location asset IDs to the series schema.** | F-02, F-06, F-17. | Inspect schema and validator; migration impact on 305 tests. |
| TD-04 | **Default narration to Kokoro; ElevenLabs is opt-in premium.** | Free, Apache 2.0, removes 402 blocker. | Check TTS provider abstraction and voice receipt binding. |
| TD-05 | **Remove MCP from the DeepSeek/Claude Code path; use Python adapters.** | DeepSeek ignores MCP; Claude Code disables tool search on non-first-party URLs. | Check `.claude/settings.json` for MCP servers; check workflows for MCP nodes. |
| TD-06 | **Run `/doctor prompt-audit`; delete stale CLAUDE.md/skills/hooks.** | Anthropic Dec 2026 guidance; owner reports overload. | Inventory `.claude/` and root CLAUDE.md; measure context usage with `/context`. |
| TD-07 | **Pin HyperFrames workers=1 and low-memory mode; upgrade past 0.10.36.** | Memory blowup evidence. | Check pinned version in `spikes/threejs-previz/package.json`; check render flags in `threejs_previz.py`. |
| TD-08 | **Add negative-control QA fixtures and an independent reviewer.** | Self-review is not verification; gates can pass on visually wrong video. | Check existing “offline benchmark pairs” and calibration gate; see if negative fixtures already exist. |
| TD-09 | **Resolve output format: 16:9 1080p long-form vs 480×854 vertical 8-min.** | Current long-form is vertical and 480p; YouTube long-form expects horizontal 1080p. | Confirm product intent; check `series.json` dimensions and publisher metadata. |
| TD-10 | **Fix loudnorm to two-pass and reconcile -1.5 vs -1 dBTP.** | T-08 discrepancy; single-pass is less accurate. | Inspect `long_pipeline.py` assembly filters. |
| TD-11 | **Add fact/source registry and on-screen citation in the script schema.** | YouTube authenticity; legal/reputational risk. | Inspect `script.md` and `series.json` review gate. |
| TD-12 | **Make the standalone `pipeline.py` path fail-closed for paid submission.** | F-24: it bypasses ledger/preflight. | Inspect `pipeline.py` CLI and tests. |
| TD-13 | **Add a minimal benchmark harness before more features.** | F-21; prevents prose-only comparisons. | Inspect `benchmarks/` and existing pair results. |
| TD-14 | **Keep Python for orchestration; do not rewrite in Rust.** | Bottleneck is provider latency and retries, not Python CPU. | Profile a real run; check dashboard/title-card Rust boundary. |
| TD-15 | **Add asset provenance and license fields to the reference asset store.** | Licensing/security; MPFB/Mixamo/Poly Haven restrictions differ. | Inspect `ensure_reference` and `series.json` references. |

---

## J. Implementation-ready technical references

### J.1 DeepSeek + Claude Code environment

```powershell
$env:ANTHROPIC_BASE_URL = "https://api.deepseek.com/anthropic"
$env:ANTHROPIC_API_KEY  = "<key>"
$env:ANTHROPIC_MODEL    = "deepseek-flash[1m]"
# Optional: force a known model mapping
# $env:ANTHROPIC_MODEL = "claude-sonnet-4-5"  # maps to deepseek-flash
```

**Do not** rely on:
- `mcp_servers` in the request;
- `cache_control` markers;
- `container` or code-execution server tools;
- `tool_choice: "any"` in thinking mode with only client tools.

**Do** rely on:
- `thinking: {"type": "enabled"}` and `output_config.effort`;
- `deepseek_web_search` / `deepseek_read_url` if web tools are needed;
- image input on `deepseek-flash`.

**Verification:** parse `usage.cache_read_input_tokens` and `usage.cache_creation_input_tokens` from a 20-turn session. If cache reads are 0 across repeated prefixes, Claude Code’s markers are not being honored and DeepSeek’s automatic cache is not hitting; measure cost impact before optimizing.

### J.2 HyperFrames render contract

From the repo’s verified notes (T-04–T-06):

- CLI: `hyperframes render -f <file> -o <out>`.
- Timeline: initialize `window.__timelines`; key must equal `data-composition-id`; use `gsap.timeline({paused: true})`; the renderer seeks the playhead.
- Root element needs `data-start`, `data-width`, `data-height`, and explicit `data-duration`.
- `tl.seek` is a GSAP method, not a documented HyperFrames contract item.

**Memory-safe flags (proposed, verify against current CLI):**

```bash
hyperframes render -f scene.html -o scene.mp4 --workers 1
# In container or when host-RAM detection is wrong:
PRODUCER_LOW_MEMORY_MODE=1 hyperframes render ...
```

Avoid `deviceScaleFactor: 2` for previz; 480×854 at DSF 1 is sufficient for a motion guide.

### J.3 Schema-driven previz spec (pseudocode)

```json
{
  "shot_id": "s07",
  "duration_s": 15,
  "camera": {"move": "slow_push_in", "easing": "ease_in_out", "start_fov": 35, "end_fov": 28},
  "subject": {"character_id": "investigator_01", "pose": "standing_three_quarter", "prop_id": "folder_01"},
  "location": {"plate_id": "loading_dock_dusk", "hdri": "polyhaven_kloofendal_48d_partly_cloudy"},
  "lighting": {"preset": "window_left_warm", "contrast": "high"},
  "chart": null,
  "text_overlay": {"text": "Source: 10-K FY2019", "position": "lower_left", "size": "small"},
  "negative": ["no full-body walk", "no close-up face", "no camera shake"]
}
```

The compiler maps `camera.move` to a fixed Three.js function; it does **not** ask the LLM to write JavaScript per shot. Unknown enum values fail validation.

### J.4 Frame-level QA commands

```bash
# Black runs
ffmpeg -i final.mp4 -vf "blackdetect=d=0.5:pix_th=0.10" -an -f null -

# Freeze runs
ffmpeg -i final.mp4 -vf "freezedetect=n=-60dB:d=1.0" -an -f null -

# Silence
ffmpeg -i final.mp4 -af "silencedetect=noise=-50dB:d=1.0" -f null -

# Loudness (two-pass)
ffmpeg -i final.mp4 -af loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json -f null -
ffmpeg -i final.mp4 -af loudnorm=I=-14:TP=-1.0:LRA=11:measured_I=...:measured_TP=...:measured_LRA=...:measured_thresh=...:offset=...:linear=true -ar 48000 final_audio.wav
```

**Acceptance thresholds (proposed, calibrate on first clean master):**
- Frame count exact; no missing frames; no duplicate run > 5 consecutive frames.
- Black runs ≤ 0.5 s; freeze runs ≤ 1.0 s; silence gaps ≤ 0.8 s except intentional pauses.
- Integrated loudness −14 ± 1 LUFS; true peak ≤ −1 dBTP; stereo.
- Audio-video offset ≤ 80 ms at 3 points (start, middle, end).
- Text bounding boxes inside title-safe area; no clipped descenders.

### J.5 Negative-control fixtures

Inject each defect into a clean 10 s master and assert the gate fails:

| Fixture | Injection | Expected gate |
|---|---|---|
| NEG-01 | 1 s pure black at 3 s | blackdetect fails |
| NEG-02 | Duplicate 24 frames | duplicate-frame check fails |
| NEG-03 | Swap two shots | order/hash check fails |
| NEG-04 | Remove audio | silence/stream check fails |
| NEG-05 | Clip subtitle text at edge | OCR/bounding-box check fails |
| NEG-06 | Wrong aspect ratio | dimension check fails |
| NEG-07 | −30 LUFS | loudness check fails |
| NEG-08 | 100 ms A/V offset | sync check fails |

A clean master must pass all; the negative suite must reject 100%.

### J.6 ElevenLabs timestamps (if retained)

`POST /v1/text-to-speech/{voice_id}/with-timestamps` returns `alignment` and `normalized_alignment` with character-level start/end times. Free tier cannot use library voices via the API; use a premade/default account voice or Kokoro.

### J.7 Kokoro integration (proposed)

```bash
pip install kokoro-onnx  # or the current recommended package
# Use an Apache-2.0 voice from the 54-voice set; generate 24 kHz WAV per chunk
# Then run Whisper forced alignment for word-level captions
```

Keep the existing TTS provider interface; add `kokoro` as a provider with the same receipt/binding contract. A/B against ElevenLabs on 10 script chunks; do not switch blindly.

### J.8 Cost quote contract

```python
def quote(shot, model, refs, retry_policy):
    base = model.price_per_second * shot.duration_s + refs.billed_seconds * model.ref_price
    return {
        "base_usd": base,
        "retry_allowance_usd": base * retry_policy.allowance,
        "reservation_usd": base,  # per-attempt ceiling
    }
```

One function for `estimate`, `preflight`, `pending_work`, and `reserve`. Do not duplicate price literals in the dashboard.

---

## K. Prioritized implementation opportunities

### P0 — Critical production or security blockers

1. **Resolve the architecture contradiction** (zero paid cloud vs paid JANCTION/KIE default). Write an ADR.
2. **Replace ElevenLabs free-tier library voice** with Kokoro or a premade ElevenLabs voice; remove the 402 blocker.
3. **Fix F-24**: standalone `pipeline.py` bypasses ledger/preflight. Fail closed.
4. **Fix F-01–F-04**: previz geometry and camera must come from the shot spec; add character/prop motion or explicitly declare previz as camera-only.
5. **Fix F-06**: persistent asset identity, provenance, and license for character/location/prop references.
6. **Fix F-25**: review gate must not skip when `REVIEW.md` is absent; missing digests must fail, not bind current files.
7. **Add negative-control QA fixtures** and prove gates reject defects.

### P1 — High-value improvements

8. **Schema-driven previz compiler** (camera library, lighting presets, character proxy, chart spec).
9. **Reference plates**: character sheet + location plate, `@image1`/`@video1` tagging, per-shot reference manifest.
10. **Benchmark harness** (E1–E3) and accepted-cost ledger.
11. **Selective regeneration** workflow with per-shot approval and a capped creative retry budget.
12. **HyperFrames memory hardening**: `--workers 1`, low-memory mode, browser reuse across shots.
13. **Two-pass loudnorm** and reconcile −1.5 vs −1 dBTP.
14. **Independent reviewer** with recorded identity and evidence.
15. **Fact/source registry** and on-screen citations.
16. **Remove MCP from production path**; keep repo-local skills.
17. **Run `/doctor prompt-audit`**; delete stale instructions.
18. **Output format decision** (16:9 1080p vs 480×854 vertical).

### P2 — Important but non-blocking

19. Dashboard shot timeline, previz preview, selective regeneration controls (audit F-15).
20. n8n invocation of the cinematic pipeline behind a single command node (audit F-14).
21. Variable shot duration schema (audit F-05/F-20).
22. Asset registry UI and provenance report.
23. Fix subprocess `encoding="utf-8"` across all calls (F-12).
24. Fix `plan_hash()` semantics (F-22).
25. Upgrade FFmpeg to 8.1.2+; update HyperFrames past 0.10.36; pin n8n 3.5.6+.

### P3 — Optional experiments

26. WebGPU Three.js previz (only if WebGL2 is a measured bottleneck).
27. `cpp-motion-guide` as an alternative local motion-guide renderer on Windows D3D11.
28. Local Wan 2.2 for hero shots (only with a 24 GB GPU).
29. VBench-2.0 subset for semantic QA.
30. DeepSeek TTS as a narration option.
31. Git LFS migration for masters, or move masters out of Git entirely.

**Parallelizable workstreams:** (A) previz/schema, (B) QA/negative controls, (C) provider/economics benchmark, (D) agent/harness simplification, (E) distribution/compliance. Shared dependency: the schema and the quote contract. Do those first.

---

## L. Rejected alternatives

| Alternative | Why rejected for this phase |
|---|---|
| **Rebuild the pipeline around photoreal 3D final rendering** | Final frames are AI-generated today; Blender EEVEE headless is blocked on Windows; Cycles CPU is slow; cloud GPU violates the current budget. Revisit only after a deliberate architecture decision. |
| **Switch to Bevy / Godot / Filament / bgfx / custom C++ renderer** | No evidence they improve the finished frame, which comes from a video model. Adds maintenance and GPU requirements. |
| **WebGPU-first rewrite** | WebGL2 already renders 360 frames in 29.2 s; WebGPU adds headless-Chrome flags and driver risk. Monitor, do not adopt now. |
| **MCP-based orchestration with DeepSeek** | DeepSeek ignores MCP; Claude Code disables tool search on non-first-party endpoints; deferred MCP tools can 400. Use Python adapters. |
| **Paid Veo 3 / Runway as default** | $0.75/s vs $0.019–$0.041/s; 20–40× cost for unproven preference gain on this style. |
| **HappyWan as default because it leads an Arena** | Arena Elo is a vendor-hosted snapshot and volatile; Seedance leads acting. Must win on accepted cost/second, not leaderboard. |
| **ElevenLabs free tier for API narration** | 402 for library voices; not reliable. |
| **Local Wan 2.2 as the 8-min workhorse** | 14B needs 24 GB comfortable; GGUF 8–12 GB is slow at 480p and needs 32 GB RAM. Not a laptop pipeline. |
| **A new database/daemon/MCP server for `/evolve`** | The repo already has JSONL + CLI + skill + tests; official session utilities and a Stop hook suffice. Subtraction-first. |
| **Mass-publishing 30 videos/month to “validate”** | YouTube’s inauthentic-content policy can demonetize repetitive AI content; validate quality and originality before scaling. |
| **Rewriting Python in Rust** | The bottleneck is provider latency and retries, not Python CPU. Keep Rust for the dashboard/title cards where it already pays. |
| **Adding more agents/hooks/skills to fix repeated mistakes** | Anthropic’s own guidance says the opposite: strip instructions, use deny rules/hooks/sandbox, and audit the prompt. |

---

## M. Astra handoff

### The 15 highest-value discoveries

1. **Final frames are AI video, not 3D.** KIE Seedance 2 Mini at 480p, 15 s, conditioned on previz. 3D is a guide. (D-01)
2. **The repo is far more advanced than the brief implies.** 305 tests, ledger, preflight, hash bindings, review gate, snapshot resume, Three.js+HyperFrames previz, Sculta/Forma, Cinematic IR, calibration gate, offline evolve. Do not rebuild. (D-02)
3. **Previz is the quality bottleneck, not the renderer.** Four primitives, four fixed camera moves, no character animation, no asset system. (F-01–F-04, F-06)
4. **ElevenLabs free tier is blocked by HTTP 402 for library voices.** Kokoro is the zero-cost default. (D-03, D-04)
5. **HyperFrames memory is worker-count × 1,536 MiB; 1080p/DSF-2 can kill a 24 GiB container.** Use `--workers 1`, low-memory mode, no DSF-2. (D-05)
6. **DeepSeek’s Anthropic endpoint ignores MCP and `cache_control`.** Claude Code disables tool search on non-first-party URLs; deferred MCP tools can 400. Remove MCP from production. (D-06, D-07)
7. **DeepSeek has automatic disk prefix caching and is extremely cheap.** Coding tokens are not the cost driver; video is. (D-08, G.1)
8. **Anthropic’s Dec 2026 guidance is “strip the prompt, harden the setup.”** Run `/doctor prompt-audit`, delete stale instructions, use deny rules/hooks/sandbox. (D-09)
9. **VBench is directionally aligned with human preference, but motion/physics need dedicated checks.** Use a local subset + negative controls, not a leaderboard. (D-10)
10. **HappyWan 45 s single-pass is $0.05/s at 480p, $0.10/s at 720p.** It may or may not beat Seedance on accepted cost/second; benchmark it. (D-11)
11. **KIE billing has headroom risk.** A 15 s probe billed 57 credits against a 36-credit quote. Budget ≥1.6×. (D-12)
12. **YouTube’s “inauthentic content” policy is an existential risk for a fully automated AI documentary channel.** Originality, primary-source visuals, and fact-checking are mandatory. (D-13)
13. **The 8-min output is 480×854 vertical.** That is not a normal YouTube long-form format. Decide 16:9 1080p vs vertical. (D-16)
14. **Review is self-review; Codex had no credits.** Add an independent reviewer and negative controls. (D-19)
15. **n8n is not the cinematic pipeline.** It is a separate social workflow; keep the CLI as source of truth. (D-20)

### Decisions strongly supported by evidence

- Keep AI video as the final renderer for Phase 2.
- Replace default narration with Kokoro; keep ElevenLabs premium.
- Schema-driven previz compiler, not per-shot LLM codegen.
- Remove MCP from the DeepSeek path.
- `--workers 1` / low-memory mode for HyperFrames on laptop.
- Two-pass loudnorm, −14 LUFS, −1 dBTP.
- Negative controls + independent reviewer.
- Do not mass-publish before originality/fact-check gates.

### Decisions requiring local repository verification

- Whether any hidden 3D-final path exists.
- Whether `threejs_previz.py` already implements a scene schema or still writes free-form Three.js.
- Whether `.claude/settings.json` currently enables MCP servers.
- Whether the 305-test suite includes negative-control fixtures.
- Whether `REVIEW.md` absence truly skips the gate in the current HEAD.
- Whether `pipeline.py` standalone is still a spend path.
- What the actual output dimensions are for the 8-min series and whether that is intentional.
- Whether `benchmarks/` has a usable protocol or only prose.
- Whether Kokoro is already partially integrated.
- Whether Git LFS or masters-in-Git is causing repo size pressure.

### Contradictory evidence

- The brief says “zero paid cloud rendering,” but the README’s default is paid JANCTION + paid KIE, and says “nothing renders on this laptop.” These cannot both be true without a policy change.
- The brief says “output remained insufficiently cinematic after repeated 3D improvements,” but the current pipeline’s final output is AI video and **no full live run has completed**. Astra must establish which pipeline produced the poor output.
- The brief implies n8n is central; the audit shows no cinematic workflow invokes the pipeline (F-14), and n8n is a separate social pipeline.
- DeepSeek’s `cache_control` is ignored, yet its automatic cache exists. Claude Code docs warn of full uncached billing; DeepSeek may still hit. Measure, do not assume.

### Critical unknowns

1. Does the owner want a **horizontal 8-minute YouTube documentary** or a **vertical 8-minute social video**? This changes resolution, cost, and composition.
2. What is the **maximum monthly video-generation budget**? $100? $500? The answer determines whether 480p Seedance or 720p/HappyWan is viable.
3. Is there a **GPU workstation** available, or only a Windows laptop? This determines whether local Wan 2.2 or Blender Cycles is even an option.
4. What **quality bar** defines “publishable”? A blind human preference test against a named reference is needed.
5. What **originality** can the channel claim? This is a YouTube monetization question, not a technical one.

### Suggested experiments (in order)

1. **E0 — Baseline audit run**: one clean 94 s short with current pipeline, captured end-to-end, with token usage, previz time, KIE receipt, and QA report.
2. **E1 — Schema previz vs current previz**, blind human preference.
3. **E2 — Reference plates on/off**, character consistency.
4. **E4 — Negative-control QA** before any paid run.
5. **E3 — Seedance vs HappyWan** only after E0–E2 and a dated capability extract.

### Technologies to avoid

- MCP with DeepSeek.
- Blender EEVEE headless on Windows.
- Veo 3 as default.
- Local Wan 2.2 for 8-min production on a laptop.
- A new renderer (Bevy/Godot/Filament/bgfx) before a measured failure.
- More agents/hooks/skills before `/doctor prompt-audit`.
- Mass publication before originality/fact-check gates.

### Questions Astra must resolve before writing `plan_2.md`

1. What is the **product format** (horizontal/vertical, 480p/1080p, 8-min/60-s)?
2. What is the **budget ceiling** per episode and per month?
3. Is **3D final rendering** in scope, or is 3D permanently previz-only?
4. Which **existing components are load-bearing** and must not be touched (ledger, preflight, hash bindings, review gate)?
5. Does the current `REVIEW.md` gate actually fail closed on the current HEAD?
6. Is **Kokoro** acceptable for the brand voice, or is ElevenLabs quality non-negotiable?
7. What **independent reviewer** is available (model or human), and what evidence must they sign?
8. Which **negative-control fixtures** already exist, and which must be added?
9. What is the **actual measured cache-hit rate** and **token cost per accepted task** with DeepSeek?
10. What **n8n security version** is deployed, and is it 3.5.6 or later?

---

*End of research package. All external claims are dated and classified. The repository’s own audit, migration plan, scorecard, and research register remain the authoritative local evidence; this package is intended to reduce Astra’s external research burden, not replace local source inspection.*