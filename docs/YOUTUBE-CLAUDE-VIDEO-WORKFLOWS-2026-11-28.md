# YouTube search "create youtube videos with claude" - every result, findings

Date: 2026-11-28
Search: <https://www.youtube.com/results?search_query=create+youtube+videos+with+claude>
Results captured: 20 videos (first page)
Total runtime: 5 h 2 m 9 s

## Method and coverage

- The YouTube `yt-dlp` backend is still TLS-broken in this environment
  (`CERTIFICATE_VERIFY_FAILED`), so `/agent-reach` could not be used for the search itself.
- Opened the search page and all 20 watch pages in the existing OpenCLI browser session.
  Pulled video IDs from `ytInitialData`, opened each transcript panel, and extracted the
  auto-caption segments from `transcript-segment-view-model`.
- 20/20 transcripts captured. One video (kDcxEIDC5NA) needed a second click on the
  transcript button; the first extraction returned zero segments.
- Captions are automatic speech recognition and mix French and English. Names are
  normalised only where the context is unambiguous ("Clawed" = Claude, "Higsfield" =
  Higgsfield, "Cedance/Seance" = Seedance).
- Scope is the first results page only. YouTube ordering is personalised and changes.
- No comments, likes, or frame-by-frame visual review. Findings are claims made in the
  videos, not independent tests. Costs are quoted only when stated.

## Result set

| # | Video | Channel | Length |
|---|---|---|---|
| 1 | [How To Build a Faceless YouTube Channel with Claude](https://youtu.be/zXE_PpJ5WUc) | Zinho Automates | 14:10 |
| 2 | [How to Make VIRAL YouTube Shorts with Claude](https://youtu.be/thvBhKFX1YU) | Zinho Automates | 12:57 |
| 3 | [Claude Just Made Video Editing Stupidly Easy](https://youtu.be/tYBXBUG0g0g) | Jack Roberts | 12:48 |
| 4 | [How My Faceless Channel Made $300/day in 2 Weeks](https://youtu.be/v_poyKo4prk) | George Clicks | 8:50 |
| 5 | [I Made a Full Documentary Using ONLY Claude AI](https://youtu.be/l2_pKB1EbMQ) | Grow With Kaz | 10:39 |
| 6 | [How To Make VIRAL Animated Shorts Using Claude Code](https://youtu.be/GrFez9F0TF4) | Higgsfield AI | 10:50 |
| 7 | [I Made VIRAL Netflix Style Documentary Using Claude](https://youtu.be/1t-k-lTf8hs) | Jacksons AI | 20:42 |
| 8 | [I Made VIRAL 3D Animation Videos Using ONLY Claude AI](https://youtu.be/Gu9lO8oqGYU) | Jacksons AI | 25:20 |
| 9 | [How To Make Your FIRST YouTube Video With Claude AI](https://youtu.be/4DNun9d9QHo) | Shane Hummus | 18:14 |
| 10 | [This AI YouTube Niche Is EXPLODING!](https://youtu.be/Ock60o-Glh4) | Grow With Kaz | 9:55 |
| 11 | [Create Incredible Videos with Claude (Full Guide)](https://youtu.be/zkXA-q7qW6E) | Henri · ExplorIA | 11:46 |
| 12 | [How to Create INSANE Explainer Videos for $0 with Claude](https://youtu.be/6NNp1tgKLgE) | The AI Garage | 9:53 |
| 13 | [How to Make Viral Animated Shorts Using Claude](https://youtu.be/OtbLL6OBNE4) | Mr omi | 11:53 |
| 14 | [Claude Just Changed Making YouTube Videos Forever](https://youtu.be/1ywvAeaFojo) | Wes McDowell | 15:13 |
| 15 | [The NEW Way to Do YouTube Automation With Claude](https://youtu.be/LjXrgkGd6TA) | Thinkverse AI | 58:13 |
| 16 | [I Tried Making a Viral Video Using ONLY Claude AI](https://youtu.be/kDcxEIDC5NA) | ReachMora | 7:20 |
| 17 | [This Viral YouTube Niche Is INSANE!](https://youtu.be/t637HIssZis) | Grow With Kaz | 12:18 |
| 18 | [How to Create High Quality AI Videos With Claude](https://youtu.be/v0qHM4Wr8Bo) | Parker Prompts | 9:16 |
| 19 | [Build ANY Faceless YouTube Channel with Claude](https://youtu.be/EChXCPolIDQ) | Zinho Automates | 15:58 |
| 20 | [Claude Just Changed Making YouTube Videos Forever](https://youtu.be/KNI3LnzAC_c) | Ed Lawrence | 5:54 |

## Per-video findings

### 1. [How To Build a Faceless YouTube Channel with Claude](https://youtu.be/zXE_PpJ5WUc)
- Tools: Claude + Higgsfield MCP custom connector; vidIQ connector; Faceless Studio, Shorts Studio, virality predictor, dubbing; "faceless content factory" preset.
- Workflow: find niche outliers with vidIQ; generate channel name, profile image, banner; drop a reference image to lock the look; preview narrator voices and save the character as a reusable element; script and build a 10-minute animated episode; regenerate a bad scene from a screenshot; generate thumbnail text and score it against titles in vidIQ; virality score covers hook, retention risk, engagement, attention; rewrite weak hook; batch topics; cut shorts as 2-minute vertical restyles; dub Spanish.
- Costs: not stated; discounts mentioned, no figures.
- Findings: content factory up to 10 minutes; three episodes with the same character/voice; Spanish dub doubles the channel; Faceless Studio asks four categories and a one-line channel description, returns four episode ideas; style and narrator are saved; score rose after hook rewrite.
- Limits: score is a prediction, not a guarantee; subscribers called the real monetization bottleneck; scene regeneration still needs manual QA.
- Relevance: reference-image style lock + reusable character maps to a Blender character bible feeding Seedance; per-scene regen preserves approved shots; vertical restyle is a JANCTION cutdown path.

### 2. [How to Make VIRAL YouTube Shorts with Claude](https://youtu.be/thvBhKFX1YU)
- Tools: Claude + Higgsfield MCP; Content Factory, Short Drama, Faceless Studio, Shorts Studio; build-your-own style.
- Workflow: five-rung ladder: Content Factory (one prompt, optional TikTok/Instagram link to copy pacing); Short Drama (upload script, pick format/style, builds cast/locations/props, episodes); Faceless Studio (one-line channel description, style, narrator, full episode with script/narration/animation/music/subtitles); Shorts Studio (character from product/outfit/upload/AI influencer, script, voice, reference video for motion/style); DIY (script, four character variations, storyboard, animate, captions).
- Costs: up to 70% Black Friday discount; no per-video figures.
- Findings: five styles; episode 10 matches episode 1 via saved channel memory; one post to YouTube/TikTok/Instagram; reference link copies pacing, not content; batch a week of shorts per sitting.
- Limits: presets start every series from scratch; preset styles limit control; YouTube can demonetize channels mass-producing the same template; verify science claims.
- Relevance: reference-video motion transfer parallels driving Seedance from Blender camera moves; storyboard-before-animation matches the previz gate; fixed character+voice is the exact consistency problem.

### 3. [Claude Just Made Video Editing Stupidly Easy](https://youtu.be/tYBXBUG0g0g)
- Tools: Claude Code subscription; Higgsfield connector for images/video; sound libraries (Oculus Sound unclear, Epidemic Sound); auphonic-like audio cleanup (ASR "oronic.com").
- Workflow: feed five creator references and extract typography, spacing, pacing, graphics, B-roll, sound; drop footage and request a 60-second edit; iterate with "command" instructions; save motion graphics for reuse; generate B-roll/clips inside Claude with pre-approval to save credits; signature style with paper texture, dark edges, blur, still-to-video; background/object replacement; codify into rules + library.
- Costs: first build ~2 hours; photo ~4 cents; 5-second video ~70 cents; 69% off Black Friday.
- Findings: 60-second preview before locking style; 2-3x playback review; rule files beat re-prompting; reuse B-roll; backgrounds swap without green screen.
- Limits: object/background replacement works only a few seconds, not a 50-minute video; audio flaws forgiven less than visuals.
- Relevance: rule-file codification is the template for a repeatable Blender-to-Seedance prompt system; ~$0.70 per 5 s sets a Seedance budget anchor.

### 4. [How My Faceless Channel Made $300/day in 2 Weeks](https://youtu.be/v_poyKo4prk)
- Tools: Claude Pro ($20/mo); Claude Code desktop; Remotion (free, Claude-installed); CLAUDE.md rules file.
- Workflow: create a "films" folder, select in Claude Code, switch permissions manual to auto; prompt installs Remotion and opens Remotion Studio; screenshot competitor thumbnails, prompt writes CLAUDE.md style rules; 10 s test video with SFX (~10 min); same 10 s in five styles including pixel art (~15 min); screenshot niche channel, generate 10 ideas (~10 min); new chat in "my film" folder, idea prompt generates scene-by-scene script and renders (~50 min), export MP4; prompt generates three thumbnails and five titles.
- Costs: Claude Pro $20/mo. Claims $300/day, $2,000 in two weeks from one 1M-view video, $2,700 total.
- Findings: monetized on second upload, two weeks after first; videos 2-3 min; five styles: pixel art, paper cutout, ink wash, 1930s, 3D clay; fixes by plain-English note; Pro limit hit, wait for reset, type "continue"; member claims $1,000/day, $15k/mo, $10k/mo.
- Limits: 1:1 channel copies fail; extending a 10 s test to 3 min yields nothing; Pro usage caps; 50-minute render.
- Relevance: Remotion suits inserts/text, not Seedance photoreal; CLAUDE.md style-rule pattern maps to a JANCTION prompt contract; 10 s test gate before scaling.

### 5. [I Made a Full Documentary Using ONLY Claude AI (No Editing!)](https://youtu.be/l2_pKB1EbMQ)
- Tools: ChatGPT for script; ElevenLabs voiceover; Claude + free "CAS Documentary" plugin/skill; Claude low-effort mode.
- Workflow: script from ChatGPT; ask for real image links, download historical photos/documents/headlines into one folder, check rights, rename files to match script scenes; optional real clips; ElevenLabs documentary voice, download audio; install skill, upload script + audio + all images; Claude matches images to scenes and animates; spot-fix scenes via chat; add 2D vintage animation scenes.
- Costs: ~15 minutes for the first 1.5-minute section; 5+ hours spent training the style previously; no dollar figures.
- Findings: no CapCut, After Effects, or Higgsfield; pure stills plus pans; descriptive filenames improve image placement; vintage 2D animations blend with archival photos; works for history, science, mysteries, true crime.
- Limits: image usage rights; quality depends on source resolution; low-effort mode still needs review; animations only where requested.
- Relevance: stills-plus-motion pattern is portable; Blender previz can replace the 2D animation layer; filename/scene mapping is the metadata JANCTION needs; proves a full assembly path without a video generator.

### 6. [How To Make VIRAL Animated Shorts Using Claude Code](https://youtu.be/GrFez9F0TF4)
- Tools: Claude; vidIQ connector; Higgsfield MCP + skill; GPT Image for costumes/wigs/hats; 8-bit style pure code.
- Workflow: vidIQ via Claude finds channels >10M views; three styles: 3D, 8-bit, 2D characters in a 3D world; three topics: science, how things work, history; script skill -> five ideas, 61 s scripts (50 pre-made); style rules: flat characters face camera, 3D light/shadows/focus, camera never stops, hook about every 10 s; one request covers voice, sound, subtitles; 2D heads/hands/14 expressions coded, assets via Higgsfield; adapt script to another style by prompt.
- Costs: three Shorts = 1,200 Higgsfield credits + Claude subscription; 75% promo; Shorts ~$0.12/1k views; educational long-form ~$10/1k.
- Findings: gate 1,000 subs + 10M Shorts views/90 days; virals 61 s, flops 30 s; posting 4x/week; one channel passed 10M in ~1.5 days.
- Limits: not all videos pop; judge 10 videos; AI label doesn't cut views/revenue; copied content penalized.
- Relevance: 9:16, 61 s, 10 s hook pacing for Seedance; MCP+skill orchestration mirrors JANCTION; 1,200-credit benchmark.

### 7. [I Made VIRAL Netflix Style Documentary Using Claude - FULL TUTORIAL](https://youtu.be/1t-k-lTf8hs)
- Tools: ChatGPT or Claude master prompt; Google Docs; ElevenLabs; Claude Code; "Archive Reel" plugin; faster-whisper; Python/FFmpeg/Pillow/OpenCV/Numpy.
- Workflow: master prompt returns eight niches scored 0-10 for virality and image availability; pick >=8 on both (aviation/maritime 9/9); 10 ideas, pick 10/10; 90 s = ~230 words; save script.txt; fact-check block, image sources with exact filenames + license + backup URLs, shot plan; download full-res, rename, save to assets/, shots.md; ElevenLabs auto-select voice, 20-30 s, voice.mp3; install plugin, upload folder, prompt target 1:43, 16:9 1080p, banner first 4 s.
- Costs: not stated. Render 10-15 min; setup gate 5 s; timing 30 s; board 6-10 min; splice 30 s; soundbed 15 s.
- Findings: linter caps image at 6 s, no repeats; contact sheet in two versions; mix -14 LUFS; surgical single-shot rerender in seconds.
- Limits: weak image availability sinks topics; paid stock banned; dead URLs; voiceover overran 1:41 vs 1:30.
- Relevance: asset manifest + shot plan maps to JANCTION/KIE Seedance; word-level timing for sync; lint gate before paid render.

### 8. [I Made VIRAL 3D Animation Videos Using ONLY Claude AI (FREE Plugin)](https://youtu.be/Gu9lO8oqGYU)
- Tools: OpenCode (free, open-source Claude Code alternative); "GLM 5.3 Flash Free" (ASR-uncertain); three.js/browser rendering; Claude Code; free TTS site; method 3: ChatGPT + Google Flow + CapCut.
- Workflow: paste master prompt, dependencies auto-install; pick 9:16, 1 min; 10 story ideas, edit script; free TTS, upload voice.mp3; 30 fps timeline; plan.md, max 90 frames (~3 s) per shot; approve build, render. Claude Code run: 9:16, 1:30, emu war.
- Costs: not stated (free model/TTS).
- Findings: Rick's Clips 33M and 27M views, code-built stickmen; 2D wobbly white heads, marker outlines; Claude richer backgrounds/smoother camera; Claude also outputs thumbnails, titles, description, hashtags; comparison uncontrolled (different stories/durations).
- Limits: no Blender/video generators; free-vs-premium test uncontrolled; method 3 unverified.
- Relevance: 90-frame shot cap maps to Seedance clip planning; plan.md pattern fits JANCTION; code-render is a stylized alternative, not a Blender previz replacement.

### 9. [How To Make Your FIRST YouTube Video With Claude AI](https://youtu.be/4DNun9d9QHo)
- Tools: Claude AI skills (video idea finder, niche finder, holy trifecta, YouTube script writer, launch loop); VidIQ Chrome extension; Descript; Elgato teleprompter; Whisper Flow.
- Workflow: write a niche hypothesis "I help X overcome Y by Z" and run the idea-finder skill; criteria: 100K+ views, channel under 100K subs, 5:1 view/sub ratio, bad thumbnail/editing; holy-trifecta skill returns title options, thumbnail description (five text options, expressions, mockup), five intro variants; pick a congruent set; `/youtubescriptwriter` takes a recorded YAP session plus title/intro and returns outline, word-for-word script, CTAs, editor instructions; record with phone/laptop webcam (~90% recommended), teleprompter, or screen share; edit minimally in Descript (one-click dead-air/filler cut); launch-loop skill takes AVD/CTR screenshots plus transcript and returns fixes.
- Costs: not stated.
- Findings: Nurse Jen 19K subs, 2M views, $12K/mo AdSense, 500K-view video in four weeks; example idea 150K views / 6.5K subs = 23:1; ugly 300K-view video from a 15K-sub channel = 20:1 "gold"; beginner video may get 47 views; 18% call acceptance.
- Limits: no full AI editing; slop looks awkward and gets demonetized; low AVD = broken intro; low CTR = broken thumbnail.
- Relevance: demand-ratio validation works for previz hooks; packaging congruence maps to JANCTION shot briefs; metric loop maps to clip iteration.

### 10. [This AI YouTube Niche Is EXPLODING!](https://youtu.be/Ock60o-Glh4)
- Tools: Claude Code; free master prompt; custom Claude Code skill "CAS short films" built from reference screenshots/videos; no AI video generators, no paid plugins.
- Workflow: master prompt returns a niche list (loneliness, anxiety, business, fitness, addiction); pick a niche; select a story idea with plot, conflict, message; Claude expands into a scene-by-scene storyboard with timestamps, character actions, visual details; edit storyboard in chat; install skill and apply it; render a ~3.5-minute silent cinematic movie.
- Costs: free; no dollar or credit figures.
- Findings: channels cited at 5.9M views in one month (90k subs, one-month-old channel); 2.5M views on a first video from a three-week-old channel; format has zero narration/dialogue; story carried by movement, emotion, music, sound effects; timestamps in storyboard; subniches largely untapped.
- Limits: no dialogue means every scene must read visually; results depend on story/creativity; skill quality tied to reference material.
- Relevance: silent visual storytelling is Blender previz's strength; timestamped storyboard is a direct JANCTION shot-list schema; zero-generator fallback exists.

### 11. [Create Incredible Videos with Claude (Full Guide)](https://youtu.be/zkXA-q7qW6E)
- Tools: Claude Code desktop; HyperFrames (free code-to-video renderer); "Xfield" MCP (ASR unclear, likely Higgsfield); Nano Banana Pro; a video model ("Cens/Chens", unclear); Artlist music MCP; Riverside.
- Workflow: plain prompt for a 15 s launch video; copy a viral X/Twitter prompt and retest; detailed guideline prompt for a 20 s motion-design launch with Artlist music; add a 6 s realistic founder shot via MCP, one-click "Add Higgsfield to Claude"; short prompt for a 15 s video pulling brand colors from the website; 7 s logo animation, request three variants, iterate; podcast: Riverside recording, Claude picks best moments, vertical cut in HyperFrames, frame-by-frame control, save as skill/recipe.
- Costs: Claude $20/mo testing, $100/mo minimum serious, $200/mo almost indispensable for variants; launch video ~40 min; interface animation ~38 min; logo ~25 min; shorts a few minutes after skill.
- Findings: Claude writes code, does not generate video natively; better prompts beat copied prompts; simplified prompt + context gave good result; three variants per request; skills cut later work to near one-shot.
- Limits: many iterations; heavy credit burn; realistic shots impossible without external model.
- Relevance: MCP pattern for injecting image/video models into a code-rendered pipeline; save approved recipe as a skill; variant-first iteration before locking shots.

### 12. [How to Create INSANE Explainer Videos for $0 with Claude](https://youtu.be/6NNp1tgKLgE)
- Tools: regular Claude chat (free tier); free 10-style prompt library; Google AI Studio speech generation; NotebookLM; WAV voiceover.
- Workflow: pick style (isometric line art), 16:9, word-by-word captions, music+SFX, storyboard off; paste narration into library, copy prompt; new Claude chat, paste prompt, attach WAV; preview captions/scene order; save. Example 2: AI Studio voice, cinematic stickman. Example 3: NotebookLM, reference video, 75-word Titanic script, vertical 9:16. Example 4: case-file noir, storyboard first, approve, ~90 s video.
- Costs: $0; free Claude tier; no paid video generator. Times not stated.
- Findings: 10 styles; 75-word short narration; ~90 s output; word-by-word captions; auto thumbnail per render; library supports up to 8 minutes; longer videos chapter-by-chapter then combined; Titanic hook cites 2,000+ souls, 2h40.
- Limits: fact-check request does not mean research happened; storyboard approval gate required; free-tier limits unstated.
- Relevance: storyboard approval maps to Blender previz sign-off; audio-first timing; chaptering for >8 min; prompt-library template.

### 13. [How to Make Viral Animated Shorts Using Claude (Full Workflow)](https://youtu.be/OtbLL6OBNE4)
- Tools: Claude Code; Blender for first tests; three.js + Remotion; self-written measurement tool (contact sheets, phase correlation); 12 parallel agents; free GitHub skill; 5,000 reference images.
- Workflow: download the last 20 shorts; analyze every frame at 30 fps; one contact sheet per 2 s (60 frames), 549 sheets; measure cuts, brightness, contrast, saturation; extract script formula (paradox hook, escalation, "You see?" pivot, payoff); fact-check before writing; 5 s Blender test with a "little courier"; Blender bridge build, then switch to three.js + Remotion; 37 free 3D models, code-painted textures, 14 faces; bridge 5 m wide, 74 soldiers four abreast; 15 shots, 2,250 frames; still-frame QA; 7 study agents + 1 sound + 4 rebuild agents, separate project copies, file-level merge; 10 hours total.
- Costs: free; competitors $67/mo or $97; 15 shots working ~1 hour after switch; 10-hour budget.
- Findings: channel's last 80 shorts >200M views; one short 29M; 18 min/32,000 frames analyzed; 14/20 use "You see?"; ~4 words/sec; 12/20 have <=1 hard cut; camera moving 65%, not 80% (tool missed slow moves); ink on ~3/4 edges; original characters 3.5 heads tall; ours arms 5x too thick; render 7.5 h -> 1 h.
- Limits: camera clipped through character; camera stuck in houses, teal trees, chain blocking faces; own metrics wrong; agents collide without file ownership.
- Relevance: replicate frame-accurate analysis for Blender previz; still-frame gates before Seedance spend; split files per agent; Blender for previz, three.js/Remotion for iteration speed.

### 14. [Claude Just Changed Making YouTube Videos Forever](https://youtu.be/1ywvAeaFojo)
- Tools: Claude + VidIQ MCP custom connector; two uploaded skills; Claude voice mode; Claude Design; markdown deck plan; phone tripod; Fiverr/Upwork editor; Descript optional.
- Workflow: VidIQ profile > Account settings > MCP > copy URL; Claude > Customize > Connectors > add custom connector, authorize (~7 min research); upload two skills; brain-dump niche knowledge, invoke outline skill; answer interview in voice mode; automatic research pass, outline + two hooks; skill 2 outputs MD slide-deck plan; Claude Design with one screenshot style reference (~5 min, once); animated deck + presenter notes/teleprompter (~10 min); record screen + phone (~20 min); editor syncs, $40-50.
- Costs: Claude $20/mo + VidIQ $20/mo + ~$40/video editing = ~$200/mo; 70 minutes total; research 7 min; deck 10 min; recording 20 min.
- Findings: titles scored on search volume, competition, opportunity score; two skills chained automatically; deck doubles as teleprompter; 70 min end-to-end; batching allows four weekly videos in one day/month.
- Limits: not for entertainment/faceless channels; first recording slower; visuals require external editor; no quality benchmark.
- Relevance: limited; skill-chaining and MD handoff pattern transferable to previz briefs; screenshot-driven design system reusable.

### 15. [The NEW Way to Do YouTube Automation With Claude (Full Course)](https://youtu.be/LjXrgkGd6TA)
- Tools: Claude Projects (instructions + uploaded files); YouTube incognito outlier research; Canva; Fiverr editors. Partial read: ~33k/59.5k chars; later chapters (voice, editing, thumbnails, publishing, monetization) not covered.
- Workflow: create a project named for the channel, paste head-writer standing instructions; upload niche research, scripts, voice notes; niche gates: demand (incognito, filter this month, small-channel outliers), money (RPM + affiliate products, score 1-10), sustainability (50 videos); idea bank: 15 min/week, five outliers, 10 formats stolen cross-niche, curiosity/specificity/stakes scoring, title variants; channel setup: fresh Google account, brand account, 2FA, banner 2560x440 (safe 1546x423); tick "altered content" disclosure; script: research brief -> personal angle -> outline with 90 s payoffs -> spoken-voice draft (1,500 words per 10 min) -> read-aloud -> humor pass; ~90 min per video.
- Costs: not stated.
- Findings: 16 channels deleted Jan 2026, 35M subs, 4.7B views, ~$10M/yr; July 2025 "repetitious" renamed "inauthentic content"; YPP tier 1: 500 subs, 3 uploads/90 days, 3,000 watch hours or 3M Shorts views; tier 2: 1,000 subs, 4,000 hours or 10M Shorts views; Kevin anecdote 23 views then 400,000 after format steal.
- Limits: manual rank cannot predict trends; disclosure label mandatory-ish; no guaranteed income.
- Relevance: AI-disclosure checkbox and per-project memory apply to a Seedance pipeline; low Blender relevance.

### 16. [I Tried Making a Viral Video Using ONLY Claude AI](https://youtu.be/kDcxEIDC5NA)
- Tools: Claude with custom skill "cartoon audio short"; ElevenLabs voiceover; explicitly no video generator, no Blender, no CapCut.
- Workflow: Customize > Skills > Add skill > upload; chat plus > select skill; answer start point "I need ideas and script", length 20-30 s; choose from 10 ideas (picked "man who sold the Eiffel Tower twice"); Claude writes voiceover script; paste into ElevenLabs, pick voice, download; upload audio to Claude; skill builds frames, syncs, outputs MP4.
- Costs: ~30 min render; ~1,000 frames; skill free; dollars/credits not stated.
- Findings: reference channel "Ricky Clips" (ASR unclear) top video 31M, next 16M, one posted "yesterday" 14M; a 10+ min method judged too complex; 10 story ideas; finished 20-30 s MP4; author claims a 10-year-old could follow.
- Limits: free-plan reliability untested; may exhaust credits or wait ~5 hours; no shot, camera, or style control.
- Relevance: audio-first order (script -> TTS -> upload) matches JANCTION voiceover handoff; ~1,000-frame raster render has no camera/scene data, so nothing reusable as Seedance conditioning.

### 17. [This Viral YouTube Niche Is INSANE!](https://youtu.be/t637HIssZis)
- Tools: Claude basic plan at low effort; free master prompt + animation plugin/skill; ElevenLabs; no MCPs, After Effects, or video generator.
- Workflow: download master prompt + plugin; run master prompt for recent and evergreen business-story ideas; pick topic (Tesla Cybertruck); Claude researches online and writes a ~7-minute script with sources; ElevenLabs voiceover; install plugin by dragging into chat or Settings > Customize > Skills > Add; upload script part + audio, invoke skill by name; Claude codes characters, scenes, motion, voice sync; ~10 min per part; upload music, ask for matching SFX.
- Costs: ~10 min per part; ~7-min script; no dollars/credits.
- Findings: "Crayon Capital" (ASR unclear) 35 videos, 300K+ subs, most videos >1M views; demo script: ~150,000 Cybertruck reservations in two days, Musk target ~250,000/year, ~20,000 US sales 2025; sources listed; skill installed once and reused by mention.
- Limits: drag-drop install may fail; demo includes an unverifiable Nov 12, 2026 Nvidia CEO-resignation story (sample script, not fact).
- Relevance: sources-in-script suits factual previz briefs; 10-min per-segment turnaround enables same-day iteration before Seedance spend; skill as reusable prompt contract.

### 18. [How to Create High Quality AI Videos With Claude](https://youtu.be/v0qHM4Wr8Bo)
- Tools: Claude + Higgsfield MCP; Seedance 2.0; Topaz Video AI Starlight Precise 2.5; CapCut.
- Workflow: Settings > Connectors > add custom connector, paste Higgsfield MCP URL; enable only generate image + generate video; test image with one sentence (winged golden retriever, cinematic blue tint, 4K, 4:3); one plan with three stages: reference frame, sequence breakdown, generation, approval stop after each; anchor: diver hands/charcoal gloves/torch in open water; v1 90% right but had an unwanted dive watch; v2 torch in left hand; Claude writes three prompts; each 12 s video = five numbered shots with per-shot times (2-3 s), shared consistency block, each ends on a frame cutting into the next; grade "deep teal blue cinematic"; generate 1, review, 2, 3; CapCut trims 1-2 s edges, adds music, exports 720p; upload and upscale via Topaz to 4K.
- Costs: setup ~2 min; 36 s generated, ~30 s final; no dollar figures; 720p chosen to save credits.
- Findings: 3x12 s segments; one sentence carried six instructions (subject, grade, shot style, model, quality, ratio); anchor v1 90%; five shots per clip; 36 s trims to ~30 s.
- Limits: final stitch manual; AI cuts have rough 1-2 s; 720p soft pre-upscale; ambient/foley only, no music.
- Relevance: closest search match: Seedance 2.0 at 720p, reference-frame consistency, gates before credit spend; shot timings map to a Blender previz shot list; upscale once at the end.

### 19. [Build ANY Faceless YouTube Channel with Claude](https://youtu.be/EChXCPolIDQ)
- Tools: Claude Code + Higgsfield MCP; Higgsfield Faceless Studio; no model named, Higgsfield routes.
- Workflow: Claude desktop > Customize > Add custom connector > paste MCP URL > sign in; research: give Claude Code a channel link, it fetches pages, rewrites on scrape failure; returned 14 videos, 64,000 subs, 467,000 avg views, a title pattern shared by eight videos, untouched subjects; naive prompt "make a faceless video about history of coffee" produced script, scene split, image per beat, clip per image, narration unprompted; fix by naming visual style, generating one frame to lock the look, setting tone via a brand file; full prompt = topic + proven title + locked style + brand file + "show direction before generating"; scene fix: screenshot, "regenerate this scene, keep everything else exactly as it is"; Faceless Studio: category, one-line channel description, optional script/reference, five auto episode titles, 16:9 or 9:16, length, style preset, narrator preview.
- Costs: not stated.
- Findings: 14 videos / 64K subs / 467K avg views / eight-video title pattern; four distinct styles in one session, model never picked; 10 topics -> 10 finished videos unattended; one frame locks style before any video spend.
- Limits: vague prompt -> generic slop; Faceless Studio presets are shared looks, web only; unique identity needs Claude Code + own brand file.
- Relevance: research gate plus one-frame style check are cheap before Seedance generation; scene-level regen preserving narration sync suits shot-level fixes; brand file is the previz style contract.

### 20. [Claude Just Changed Making YouTube Videos Forever](https://youtu.be/KNI3LnzAC_c)
- Tools: Claude Design (claude.com/design); export offers code options and Canva, no video download; creator's "Story OS" used as brand reference.
- Workflow: build a design system first; upload fonts/style guide or screenshot video setup, website, product UI + thumbnail font into a normal AI chat: "Help me build a brand guide for my YouTube videos"; copy to Google Doc, download PDF, upload; ~5 min to style guide, ~10 min total; paste script section, "turn this into an animation"; answer focus questions; pick suggested ideas; 15 min render; tweak by clicking a region and commenting (remove, reuse earlier scene, enlarge); fixes apply live and retroactively; export by fullscreen screen record, ~5 min for three animations; drop into editor.
- Costs: 30 min total; Pro $20/mo weekly limit exhausted by setup + brand guide + one video; Max ~$200/mo; ~$50 per video in tokens, ~10x cheaper than prior workflow.
- Findings: 15 min per animation; 90-second video iterated by comments; three exports in 5 min; hook must land in first 15 seconds.
- Limits: no direct download; weekly caps; screen-record workaround only.
- Relevance: design-system lock gives cross-shot style consistency for previz frames; region comments are close to shot notes, but no programmatic export blocks JANCTION/KIE handoff.

## Cross-cutting findings

**Claude is the orchestrator, not the renderer.** No video here is generated by Claude itself.
Two families dominate:

1. **Code-render:** Claude Code writes Remotion, HyperFrames, three.js, or custom canvas code,
   then renders frames locally. Examples: v_poyKo4prk (Remotion), l2_pKB1EbMQ (stills +
   animation skill), Ock60o-Glh4 (silent cinematic skill), kDcxEIDC5NA (cartoon audio short),
   t637HIssZis (business-story skill), Gu9lO8oqGYU (three.js/OpenCode), 1t-k-lTf8hs
   (Archive Reel plugin). These avoid paid video generators but have no camera/scene data
   that transfers to Seedance.
2. **MCP generation:** Claude drives Higgsfield or another model provider through MCP and
   gets images/video back. Examples: zXE_PpJ5WUc, thvBhKFX1YU, GrFez9F0TF4, EChXCPolIDQ,
   v0qHM4Wr8Bo, zkXA-q7qW6E. This is the closest to the current JANCTION + KIE pipeline.

**The repeatable channel loop is research -> style lock -> batch -> package -> measure.**
vidIQ or manual outlier research finds a proven format. One reference image or one generated
frame locks the look before any video spend. Character, voice, and style are saved as
reusable elements. Ten topics can become ten videos unattended. Titles, thumbnails, and
hooks are scored before publishing. After publishing, AVD and CTR are fed back into the next
script (4DNun9d9QHo, zXE_PpJ5WUc, EChXCPolIDQ, 1ywvAeaFojo).

**The most transferable production patterns:**

- **Shot list with timestamps** before generation. v0qHM4Wr8Bo writes three 12 s clips as
  five numbered 2-3 s shots; Ock60o-Glh4 writes a timestamped storyboard; 1t-k-lTf8hs writes
  a full shot plan and asset manifest.
- **One frame or one 10 s test** before the full render. v_poyKo4prk, v0qHM4Wr8Bo,
  EChXCPolIDQ, and 1t-k-lTf8hs all gate spend this way.
- **Shot-level regeneration**, not full rerender. zXE_PpJ5WUc, EChXCPolIDQ, 1t-k-lTf8hs,
  and KNI3LnzAC_c all fix one scene/shot and keep the rest.
- **Asset manifests with filenames, rights, and backup URLs.** 1t-k-lTf8hs is the strongest
  example: exact filename, license, backup link, shot mapping, and a linter before render.
- **Skill/rule files as the prompt contract.** CLAUDE.md (v_poyKo4prk), custom skills
  (l2_pKB1EbMQ, Ock60o-Glh4, t637HIssZis, kDcxEIDC5NA), and reusable recipes
  (zkXA-q7qW6E, 1ywvAeaFojo) beat re-prompting from scratch.

**Cost and time data is thin and inconsistent.** Concrete points:

- Claude Pro $20/mo, Max ~$200/mo; Claude Design Pro weekly cap can be exhausted by setup,
  a brand guide, and one video (KNI3LnzAC_c).
- 5 s generated video ~$0.70 and a still ~$0.04 in tYBXBUG0g0g.
- Three Higgsfield Shorts = 1,200 credits (GrFez9F0TF4).
- ~$50 per video in Claude tokens (KNI3LnzAC_c).
- 30-70 minutes end-to-end for a talking-head or documentary-style video; 50 minutes for a
  Remotion render; 10-15 minutes for an Archive Reel documentary.
- Revenue claims ($300/day, $1,000/day, $12K/mo AdSense) are self-reported and unverified.

**YouTube policy is a real constraint.** 1t-k-lTf8hs cites 16 channels deleted in January
2026 (35M subs, 4.7B views). LjXrgkGd6TA notes YouTube renamed "repetitious" to "inauthentic
content" in July 2025 and requires the altered-content disclosure. Several videos warn that
mass-producing the same template gets demonetized. The safe pattern is original story,
visible transformation, fact-checking, and a disclosure.

**Only a minority are actually 3D.** 1t-k-lTf8hs and l2_pKB1EbMQ are archival/stills
documentaries. OtbLL6OBNE4 uses Blender for previz then switches to three.js + Remotion for
speed. Gu9lO8oqGYU uses code-drawn 3D. 4DNun9d9QHo is talking-head. Most others are 2D
animation, motion graphics, or AI clips. There is no complete Blender-to-Seedance pipeline
in this search; the closest is v0qHM4Wr8Bo's Seedance 2.0 shot-list workflow.

**What this means for this repo:** use Claude for the parts it is good at (research, script,
shot list, asset manifest, prompt writing, editing rules, review loops) and keep JANCTION +
KIE for the 3D render. Do not replace Blender with Remotion or HyperFrames if the goal is a
consistent 3D series; those produce code-drawn motion graphics, not controllable 3D scenes.

## Recommendation

1. Add a Claude-written shot manifest before every JANCTION job: scene, camera, action,
   duration, reference files, rights, and output name.
2. Use one generated frame or one 10 s JANCTION test to lock style before any KIE spend.
3. Keep a `CLAUDE.md`/skill contract for the series: palette, character rules, camera rules,
   forbidden styles, and output specs.
4. Regenerate only the failed shot; do not rerender the whole episode.
5. Add a post-publish AVD/CTR review loop, but do not use revenue claims from these videos as
   planning numbers.
6. Keep YouTube's altered-content disclosure and avoid template spam; the policy risk is
   documented in the search results, not hypothetical.

## Limits

- First search page only, 20 videos. YouTube ordering is personalised and changes.
- Auto-captions mix French and English; model names are frequently garbled. Names are
  normalised only where context is unambiguous.
- One long course (LjXrgkGd6TA, 58 min) was only partially summarised; later chapters on
  voice, editing, thumbnails, publishing, and monetization are not covered.
- No visual frame-by-frame review, no comments, no independent verification of revenue,
  view counts, or model quality.
- Several videos are promotional and omit failures, credit totals, or render times.



