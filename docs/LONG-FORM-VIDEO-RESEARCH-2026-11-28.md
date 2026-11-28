# Long-form video automation, realism and monetization

Date: 2026-11-28 (Europe/Paris)
Scope: research record for extending the FFPmeg pipeline from one 30 s short per day to
long-form (8-15 min) content that does not read as AI, can be monetized across platforms,
and stays feasible on a laptop.
Status: research and recommendation only. No workflow or account was changed.

## How this was researched

1. `/last30days` engine, v3.31.0, query plan with four subqueries: primary automation stack,
   faceless workflows, laptop hardware, platform monetization.
   Active sources: Reddit, YouTube, Hacker News, GitHub, Polymarket, web grounding.
   Raw output: `~/Documents/Last30Days/automated-long-form-ai-video-production-open-source-monetization-raw-v3.md`
   Result: 45 evidence items. Reddit was partial (subreddit pages returned 403; keyless
   discovery fallback used), so absence of Reddit discussion is not evidence of silence.
2. `/agent-reach` supplements: YouTube search (yt-dlp), GitHub repository search and reads,
   Reddit public-web search, Exa web search.
3. Existing repo decision record: `docs/WORKFLOW-DECISIONS-2026-11-28.md` for the short-form
   model, cost and resolution choices.

Caveats: YouTube tutorials in this niche are heavily sponsored, so "free and unlimited" claims
are marketing. Only 11 of 45 engine items are from the last 7 days; recent evidence is thin.

## Executive answer

There is no one-prompt generator that produces monetizable long-form video that looks real.
The working shape is a **hybrid production line**:

- human or LLM-assisted research and script, with a fact check
- a shot manifest that separates **real footage** from **AI inserts**
- premium TTS or a human voice, natural ambience and sound design
- AI used for a minority of shots that cannot be filmed, not for every second
- assembly in an editor or FFmpeg/Remotion/MoviePy, with captions
- one long master, then native short cuts per platform
- disclosure and originality checks before publishing

Fully local generation of 10 minutes of continuous AI video is not laptop-feasible. AI should
fill gaps, not carry the runtime.

## Candidate solutions

| Solution | License / stack | Length | Hardware | Realism | Verdict |
|---|---|---|---|---|---|
| [MakeMovie](https://github.com/DreamOfXM/makemovie) | Apache-2.0, Node >= 22.18, pnpm >= 9 | long-form, shot based | self-hosted server or strong laptop; model calls external | high control, human approval gates, EDL/FCP XML | best open-source backbone for long-form planning and assembly |
| [SynthReel](https://github.com/yashu-7/SynthReel) | MIT, Python 3.10+, LangGraph, SD-Turbo, Kokoro, MoviePy | 3-4 min short, 6-8 min long | CPU-friendly images, no video diffusion | Ken Burns over still images; limited scene consistency | good zero-GPU fallback, not convincing as motion video |
| [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | MIT, Python, 146k stars | short-form | CPU or small GPU | stock footage + TTS + subtitles | mature short-form factory, not long-form |
| ComfyUI + Wan 2.2 | open weights, custom workflows | 5-10 s per clip, extended by loops | 8GB for 5B GGUF, 12-24GB for A14B | strong open-model motion; seams every clip | best local AI B-roll engine |
| [FramePack](https://github.com/lllyasviel/FramePack) | Apache-2.0, 17.4k stars | 60 s at 30 fps on 6GB | RTX 30/40/50, minimum 6GB | next-frame drift control; slow on laptops | long single shots, not a full episode tool |
| LTX-2 / 2.5 | open weights; Apple MLX ports | seconds to short clips | 16GB+ for useful speed; 22B wants a 5090 | strong motion with audio in MLX ports | not laptop-first |
| [n8n](https://github.com/n8n-io/n8n) self-hosted | fair-code, already in use here | orchestration | laptop or small server | none by itself | keep as the scheduler and publisher |

Community evidence behind this table:

- [MakeMovie](https://github.com/dreamofxm/makemovie) is the only reviewed repo that models a
  long-form production pipeline end to end: source audit, script, assets, storyboards, first
  frames, clips, voice and score, composition, acceptance, delivery, plus EDL and FCP XML.
- [SynthReel](https://github.com/yashu-7/SynthReel) does full local research, script, images,
  narration and assembly, but its README admits scene consistency is limited by SD-Turbo and
  recommends larger models for factual scripts.
- [FramePack](https://github.com/lllyasviel/FramePack) is explicit: 60 s at 30 fps needs 6GB,
  but laptop 3060/3070 GPUs are 4 to 8 times slower than a 4090, where a frame takes 1.5 to 2.5 s.
  That puts a 1,800-frame clip at roughly 3 to 6 hours on a laptop.
- Wan 2.2 recursive workflows extend clips by feeding the last frame forward, per
  [CaoCao2025](https://www.youtube.com/watch?v=nh2Qa8ku45U) and
  [Antilopax](https://www.youtube.com/watch?v=9ZLBPF1JC9w).
- [comfy-ts](https://www.reddit.com/r/comfyui/comments/1y0nleg/comfyts_free_open_source_an_efficient_way_to/)
  makes ComfyUI workflows typed and scriptable, which matters if n8n is the orchestrator.

## Laptop tiers

| Hardware | What runs | Practical output |
|---|---|---|
| No usable dGPU | SynthReel, MoneyPrinterTurbo, stock footage, Kokoro/edge TTS, FFmpeg | 6-8 min episodes made of real footage, maps, text cards and stills; AI motion absent |
| 6-8GB VRAM (RTX 3060/4060 laptop) | Wan 2.2 5B GGUF, FramePack | 5-10 s AI B-roll clips, 30-60 s single shots at multi-hour cost; use 15-25% of runtime |
| 12-24GB VRAM | Wan 2.2 A14B with 4-step LoRA, LTX-2.5 | more AI coverage, still assemble scene by scene |
| 24GB+ desktop or cloud | Wan 2.2 A14B, LTX-2.5 22B | near-real-time iteration or full AI short films |

Check the actual machine before choosing. VRAM, not CPU, decides the tier.

### This machine (measured 2026-11-28)

- CPU: Intel Core Ultra 7 255U, 12 cores / 14 threads
- RAM: 31.5 GB
- GPU: Intel Graphics (integrated), about 2 GB shared; `nvidia-smi` is absent and no NVIDIA
  controller is present
- Free disk on C: 288 GB
- Result: **no CUDA GPU**. Local Wan 2.2, FramePack and LTX are not practical; video diffusion
  on this iGPU is either unsupported or far slower than the laptop benchmarks above.

**Chosen tier: 0 for generation, cloud for motion.** This laptop writes scripts, builds shot
manifests, fetches stock footage, runs Kokoro/edge TTS, FFmpeg assembly, captions and n8n.
AI motion clips come from KIE (Kling 4.0 or Wan 3.0) or an occasional rented GPU. SD-Turbo
image generation on CPU is possible but slow; use it only for stills, not motion.

Render math to plan around: a 10-minute episode at 30 fps is 18,000 frames. Even if only 20% is
AI generated, that is 3,600 frames, which is 1.5 to 6 hours on a laptop depending on the model.
The rest should be real footage, stills with camera moves, screen recordings, maps and text.

## Recommended architecture

```
topic research -> outline and fact check -> script
  -> shot manifest (JSON): type=stock|ai|still|screen|text, duration, prompt, source
  -> voiceover (Kokoro local or premium TTS)
  -> AI clips only for manifest rows type=ai (ComfyUI/Wan, Kling, or Seedance)
  -> stock fetch (Pexels/Pixabay/Archive.org) for type=stock
  -> assembly (FFmpeg/Remotion/MoviePy or editor via EDL)
  -> captions (Whisper) + loudness normalization
  -> QC: duration, loudness, black frames, disclosure, copyright
  -> publish long master + 3-5 native shorts
```

Mapping to this repository:

- Keep `imagevideo2026` as the daily short factory. Do not grow it into long-form.
- Add a separate `longform2026` workflow for planning and shot manifest generation.
- Use the existing n8n instance for scheduling, state and publishing; Brightbean already posts
  YouTube video, TikTok, Instagram and Facebook.
- Generation: this machine has no CUDA GPU, so all AI motion comes from KIE. Kling 4.0 at 30 s
  1080p is about $6.38 per clip; Wan 3.0 720p is about $2.40 per 30 s clip. Local ComfyUI is
  not part of the plan unless a desktop GPU or rented GPU is added.
- A realistic 10-minute episode with five 30 s AI inserts costs about $12 to $32 in generation,
  plus TTS and LLM calls, versus $127+ if every shot were AI at Kling 1080p.

## Monetization by platform

| Platform | Direct payment | Requirements | Reality check |
|---|---|---|---|
| YouTube | YPP ad revenue, Shorts feed | 1,000 subs + 4,000 watch hours or 10M Shorts views/90 days; from Feb 2027, 8,000 hours or 20M Shorts views | inauthentic and templated content is excluded; long-form watch time is the strongest lever |
| TikTok | Creator Rewards | 18+, 10,000 followers, 100,000 views/30 days, videos 1 minute or longer | originality required; Shorts under 1 minute do not qualify for the rewards program |
| Facebook | Content Monetization | eligibility and invite rules in Meta's program | in-stream and Reels ads; original content required |
| Instagram | gifts, subscriptions, invite-only bonuses | gifts about 500 followers; subscriptions about 10,000; bonuses invite-only with 5M Reel views over 3 months in selected countries | no per-view payout; brand deals and affiliates carry most income |
| X | Original Content Rewards | Premium subscription, 500 verified followers, 500,000 verified impressions in 90 days, original content only | replaced ad revenue sharing in September 2026; $30 minimum payout |
| Snapchat | Monetization Program | 50,000 followers, 15,000 view hours/28 days, 3,000 Spotlight hours, Spotlight clips 30 s+ | invite only; 100 Spotlight hours/28 days for maximum rewards |

Disclosure rules that affect all of them:

- YouTube requires the AI use field for realistic synthetic content; photoreal labels are
  automatic and C2PA-aware.
- TikTok requires labeling realistic AI visuals or audio and auto-labels C2PA content.
- Meta applies AI info labels from C2PA/IPTC signals.
- EU AI Act Article 50 applies from 2 August 2026: visible disclosure for deepfakes, not only
  metadata.
- No platform bans AI assistance; they ban undisclosed realistic fakes and mass-produced,
  unoriginal content.

Sources: [TechCrunch on YouTube AI slop policy](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/),
[aitube platform rules](https://aitube.app/blog/where-to-post-ai-videos),
[CreatorFlow Instagram requirements](https://creatorflow.so/blog/instagram-monetization-requirements/),
[Snap monetization](https://help.snapchat.com/hc/en-us/articles/14669003687444-About-Snapchat-s-Monetization-Program),
[X Original Content Rewards](https://thenextweb.com/news/x-original-content-rewards-program-revenue-sharing-ends),
[Facebook Content Monetization](https://creators.facebook.com/blog/new-tips-to-help-you-earn-on-facebook-content-monetization/).

## Maximum reach and views

1. Long-form is the retention asset. 8-15 minutes with a cold open, chapters and a payoff
   supports watch time, which is the YouTube metric that matters.
2. One master, many native cuts. Produce three to five vertical shorts from the long episode,
   each with a different hook and native captions. Do not upload identical watermarked files.
3. Originality beats volume. YouTube's July 2026 policy names generic, repetitive, template-based
   and AI-persona content as unmonetizable; the top reply on the automated science channel thread
   says the same: "What won't work is low effort content" -
   [r/FacelessVideos](https://www.reddit.com/r/FacelessVideos/comments/1xr0x6e/my_faceless_science_channel_is_almost_fully/).
4. Realism is production design, not a model setting: real footage majority, natural sound,
   imperfect camera, human pacing, AI only where the shot is impossible or expensive.
5. Cadence over virality. One long episode plus three shorts per week beats daily AI slop that
   gets demonetized.

## Community signal

- Two new faceless channels reached 62k combined views in a week by researching ideas first,
  per [r/FacelessVideos](https://www.reddit.com/r/FacelessVideos/comments/1y0jaa2/two_new_ai_youtube_channels_62k_combined_views_in/).
- An AI avatar channel reached 7,000 watch hours in 15 days, but the same thread notes YouTube
  tightening enforcement, per [r/FacelessVideos](https://www.reddit.com/r/FacelessVideos/comments/1xsyq67/from_0_to_7000_watch_hours_in_less_than_15_days/).
- Self-hosted n8n running 25 workflows including local AI video publishing, per
  [r/n8n](https://www.reddit.com/r/n8n/comments/1xme0ua/my_selfhosted_n8n_runs_25_workflows_for_my/).
- "Uh huh, Nvidia owns your ass already. Too late buddy. Download and store your unrestricted
  big models now, kids." - [u/Big_Wave9732](https://reddit.com/r/LocalLLaMA/comments/1xut4o7/hugging_face_ceo_vows_to_keep_fighting_for_open/19sjssweyjjts/),
  81 upvotes, on the hardware reality of local models.

## Cost model

| Item | Local laptop | Paid API |
|---|---|---|
| Script and research | DeepSeek API cents per episode | same |
| AI B-roll, 5 x 30 s | not available on this laptop (no CUDA); CPU diffusion is impractical | Kling 4.0 1080p: ~$32; Wan 3.0 720p: ~$12 |
| Stock footage | free (Pexels, Pixabay, Archive.org) | same |
| Voice | Kokoro local, free | premium TTS, a few dollars per episode |
| Assembly | FFmpeg/Remotion, free | editor subscription |
| Total per 10 min episode | near zero cash, high time | $15-40 |

## 30 / 60 / 90 day plan

1. Days 1-7: hardware is measured (no CUDA GPU). Install FFmpeg, Kokoro/edge TTS and SynthReel
   only if still images are wanted; produce one 6-minute hybrid episode from stock footage plus
   three KIE AI inserts (Kling 4.0 or Wan 3.0).
2. Days 8-30: add a shot-manifest step to n8n; automate TTS, captions, loudness and upload;
   publish one long episode and three shorts per week; record retention and watch time.
3. Days 31-60: evaluate MakeMovie for shot planning and EDL export; compare a 12-minute episode
   assembled there against the manual pipeline; keep what reduces editing time.
4. Days 61-90: only after a channel qualifies, test monetization per platform; one variable at
   a time; track cost per published minute and per 1,000 views.

## What not to do

- Do not generate 10 minutes of continuous AI video and publish it. It drifts, costs a fortune,
  and trips inauthentic-content policy.
- Do not cross-post identical files with visible watermarks; Meta and TikTok downrank recycled
  content.
- Do not skip AI disclosure on realistic synthetic footage.
- Do not buy "faceless channel" mentorships; the community evidence is that the legitimate
  practice is production work, not a sold playbook.

## Limits of this research

- Reddit coverage was partial; subreddit pages returned 403 and the engine used keyless discovery.
- YouTube evidence is sponsor-influenced and tutorial-grade, not audited case studies.
- Platform rules change monthly; verify in each platform's help center before relying on a
  threshold.
- No render was executed for this record; hardware numbers are repo and vendor claims.
- Hardware was measured on 2026-11-28: Intel Core Ultra 7 255U, 31.5 GB RAM, Intel integrated
  graphics, no CUDA. The tier decision is therefore cloud-for-motion, local-for-assembly.
  Render-time figures for discrete GPUs are vendor and repo claims, not measured here.
