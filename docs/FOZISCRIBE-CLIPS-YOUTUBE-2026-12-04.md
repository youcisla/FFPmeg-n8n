# FoziScribe Clips: Claude Code 3D animation tutorial (2026-12-04)

## Source

- Video: "Claude Code + 3D Animation: Unlimited & Free (No Blender)"
- Channel: zapiwala ai (https://www.youtube.com/@zapiwala)
- URL: https://www.youtube.com/watch?v=Az8drrcyrSw
- Length: 382 s (6 min 22 s). English auto-captions, 49 segments.
- Published: 2026-12-02 19:01 UTC-8 (2026-12-03 UTC).
- Snapshot at 2026-12-04: 20,281 views, 516 likes, category Science & Technology.

## How it was read

First attempt: `agent-reach youtube read` failed with a local SSL
`CERTIFICATE_VERIFY_FAILED`, then a YouTube bot check. Direct timedtext
requests returned HTTP 200 with an empty body (PO token required). The
transcript was read from the YouTube page through the Playwright browser's
transcript panel. Page description and captions were both used.

Recheck 2026-12-04 after the local TLS-inspecting proxy was disabled:
`agent-reach youtube read` succeeded (backend `yt-dlp`) and returned the same
title, description and publish date, confirming the earlier capture. A
follow-up `youtube subtitle` call returned HTTP 429 (rate limited); no retry.

## What the video claims

- A free 15 MB Claude Code plugin, "FoziScribe Clips", turns one topic into a
  finished 3D "how it works" vertical short: script, voice timing, storyboard,
  3D scenes, camera moves, captions, final render.
- No Blender, no AI-video credits, no subscription. Rendering happens on the
  user's own computer, so the claim is $0 per clip.
- The plugin auto-installs missing tools: Node.js, a "video engine", and a
  "render browser".
- Workflow shown: install Claude Code, upload the plugin, run its slash command,
  pick style (cartoon or semi-realistic) and language, pick one of three topic
  ideas, approve the script, let it build missing 3D assets, supply a voiceover
  (ElevenLabs or their Voice Studio), then it times every word, builds scenes,
  and renders.
- Pitch: AI video models "guess every frame", so turbines melt and water flows
  uphill; code-built 3D keeps mechanics correct.
- Audience case: a faceless channel in this niche reportedly reached 180K
  subscribers and 215M views in under a year. Unverified.

## Assessment for this repository

Relevant idea, not a drop-in replacement:

- It is a Claude Code plugin, not an API. There is no documented programmatic
  interface to call from `long_pipeline.py`.
- Output is deterministic explanatory 3D, not stylized character animation.
  It does not fit the series look built on bpy blockout plus Seedance.
- It runs locally in a browser renderer, which conflicts with the
  no-laptop-render constraint. The machine has no CUDA GPU but WebGL works; a
  6 min short would be slow and unmeasured.
- Third-party plugin that auto-installs Node.js and a browser: review the
  package and pin versions before running it. Do not install it on this
  workstation without that review.
- The architecture is worth borrowing: script, word-timed voiceover,
  storyboard, scenes built from code, local render. That is a zero-marginal-cost
  explainer lane if the paid Seedance lane is ever paused.

Verdict: watch, do not integrate. No pipeline change is justified by this
video alone.

## Evidence limits

- Claims come from the video description and narrator; the plugin itself was
  not downloaded or tested.
- Subscriber and view numbers are narrator claims.
- No date was visible in the page data; treat as current as of 2026-12-04.
