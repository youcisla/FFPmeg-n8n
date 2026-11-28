# Free trials and ElevenLabs as the whole video stack

Date: 2026-11-28
Scope: free trial options for the current JANCTION + KIE pipeline, and what changes if
ElevenLabs replaces the video stack. All prices are list prices read on 2026-11-28.

## Method

- Read first-party pricing and docs from JANCTION, KIE, and ElevenLabs.
- Read two independent 2026 analyses of ElevenLabs Image & Video: SiftGuide (plan table
  copied 2026-10-23, published 2026-11-10) and Stratara (measured Seedance 2.5 cost per
  second, October-November 2026).
- No paid generation was run. ElevenLabs does not publish a per-model credit table; the
  exact cost appears in the app before Generate. Treat the per-second figures below as
  planning numbers, not quotes.

## Free trials

| Provider | Free offer | Enough for the current pipeline? |
|---|---|---|
| JANCTION Render | 100 JPY welcome credit = 1,000 GPU-seconds, 14 days, no card. Previews free up to 2 GPU-minutes/day after that. | Yes for 1-4 previews and about one 8 s 1080x1920 final. No card needed. |
| KIE | 80 free credits for new accounts = about $0.40. Failed tasks are not charged. | No for Seedance 2.5. One 8 s 720p reference run is 608 credits. Enough for image or cheap-model tests only. |
| ElevenLabs | Free plan: 10,000 credits/month, images only, 3 image requests/day, personal use with attribution. No video. Starter first month $1, then $6/month. Creator first month $11, then $22/month. | No free video. The $1 Starter month is the cheapest video trial, but it is 720p and limited to Fast/Lite models. |

ElevenLabs Black Friday pricing runs until 2026-12-01: Creator annual is $99 for the first
year (then $220), Pro annual $445.50 for the first year (then $990). Monthly Starter is $6,
Creator $22, Pro $99.

## What ElevenLabs actually is for video

ElevenLabs does not have its own video model in this stack. Image & Video is an aggregator
for third-party models:

- Seedance 2.5
- Seedance 2.0, 2.0 Fast, 2.0 Mini
- Kling 3.0, Kling O3, Kling 2.6, Kling 2.5
- Google Veo 3.1, 3.1 Fast, 3.1 Lite
- Wan 2.6, Wan 2.5
- Runway Gen-4.5, Gen-4 Turbo, Aleph
- LTX 2 Pro, LTX 2 Fast
- MiniMax H3, H3 Max
- Gemini Omni Flash

It adds voiceover, music, sound effects, lip-sync, upscaling, and a Studio editor around
those models. That is the real advantage: one subscription and one credit pool for the
whole clip. It is not a Blender replacement and cannot ingest a `.blend` or lock a camera
move the way the JANCTION previz does.

## Video length and resolution limits

| Model | Duration | Resolution on ElevenLabs |
|---|---|---|
| Seedance 2.5 | 4-30 s | 480p, 720p |
| Seedance 2.0 | 4-15 s | 480p, 720p, 1080p |
| Kling 3.0 | 3-15 s | 1080p |
| Google Veo 3.1 | 4, 6, or 8 s | 720p, 1080p |
| Wan 2.6 | 5, 10, or 15 s | 720p, 1080p |
| Wan 2.5 | 5 or 10 s | 480p, 720p, 1080p |

Maximum single generation is 30 seconds, same as KIE Seedance 2.5. Longer videos are
stitched clips in Studio or Flows, with the usual continuity risk.

Important: ElevenLabs caps Seedance 2.5 at 480p/720p in its capability documentation. Its
API schema for the same model lists 1080p and 4k as allowed values, so the docs conflict.
Verify the resolution in the app before paying. KIE exposes 1080p and 4K for the same
model. If the pipeline needs 1080p Seedance 2.5 and ElevenLabs refuses it, ElevenLabs
cannot replace KIE for that step.

## How ElevenLabs bills video

All products share one credit pool. The pricing table states video costs **234 to 5,000
credits per second**, depending on model, resolution, duration, and number of variations.
The exact cost is shown before Generate. ElevenLabs does not publish a per-model list.

Effective credit value by plan:

| Plan | Price/month | Credits | $ per credit |
|---|---|---|---|
| Starter | $6 | 30,000 | $0.000200 |
| Creator | $22 | 121,000 | $0.000182 |
| Pro | $99 | 600,000 | $0.000165 |
| Scale | $299 | 1,800,000 | $0.000166 |
| Business | $990 | 6,000,000 | $0.000165 |

So the official range is roughly **$0.04 to $1.00 per second of output** on Creator, before
plan minimums. That range is too wide to plan with, so use measured model rates.

Measured rates:

- Seedance 2.5, 480p: about $0.21-0.22 per second.
- Seedance 2.5, 720p: about $0.464-0.556 per second (Stratara measured the rate move
  overnight in October-November 2026).
- Kling 2.5, 1080p: a 5-second generation shown at 3,500 credits in ElevenLabs' own help
  screenshot = 700 credits/second = about $0.13/second on Creator. This example may be
  stale.
- Veo 3.1: about $0.22 per second, third-party listing.

Per-clip arithmetic at those measured rates:

| Output | 8 seconds | 30 seconds |
|---|---|---|
| Seedance 2.5 480p | $1.68-1.76 | $6.30-6.60 |
| Seedance 2.5 720p | $3.71-4.45 | $13.92-16.68 |
| Kling 2.5 1080p (example) | $1.02 | 15 s max: $1.91 |
| Veo 3.1 | 8 s max: $1.76 | not available |

Compare the current pipeline's 8 s 720p clip:

- KIE: $3.04 for 16 billed seconds (8 s reference + 8 s output).
- ElevenLabs Seedance 2.5 720p: $3.71-4.45 for 8 s output (it bills output, not reference).
- ElevenLabs is about 22-46% more expensive for the same 8 s 720p result.
- At 480p, KIE is $1.36; ElevenLabs is $1.68-1.76, about 24-29% more.

The gap can reverse when the reference video is long relative to the output, because KIE
bills reference plus output while ElevenLabs bills output only. For a 30 s reference and an
8 s output, KIE bills 38 s ($7.22 at 720p), while ElevenLabs bills 8 s ($3.71-4.45). Neither
pattern matches the current 8 s previz workflow, where the lengths are equal.

## What a plan actually covers

Monthly video seconds are shared with voice, music, and sound effects. Using measured
Seedance 2.5 720p rates:

| Plan | Credits | Seedance 2.5 720p seconds | 8 s clips |
|---|---|---|---|
| Starter | 30,000 | 11-13 s | 1 |
| Creator | 121,000 | 43-52 s | 5-6 |
| Pro | 600,000 | 214-261 s | 27-32 |
| Scale | 1,800,000 | 643-783 s | 80-98 |
| Business | 6,000,000 | 2,143-2,609 s | 268-326 |

At the cheapest official rate (234 credits/s), the same credits buy much more: 128 s on
Starter, 517 s on Creator, 2,564 s on Pro. But the cheapest rate is for the cheapest model,
not Seedance 2.5.

Kling 2.5 at 700 credits/s would give Starter about 43 s, Creator about 173 s, Pro about
857 s. Model choice moves capacity by 4-10x.

## Whole-video workflow

A full ElevenLabs-only episode would be:

1. Generate the script in DeepSeek or another LLM.
2. Generate each shot in Image & Video (Seedance 2.5, Kling, Veo, or Wan).
3. Generate voiceover in ElevenLabs TTS. One minute is about 1,000 credits on standard
   models; Flash/Turbo cost 0.5 credits per character.
4. Generate music and sound effects. Music is 200 credits per generation or 40 credits per
   second with manual duration; sound effects 40 credits per second (max 22 s).
5. Assemble and trim in Studio. Add captions, upscale, and lip-sync if needed.
6. Export MP4 and publish through Brightbean or YouTube.

This replaces the Blender previz with prompt/reference generation. It does not give the
same camera control, and character consistency depends on image/video references. Seedance
2.5 accepts up to 10 reference videos (30 s combined) and 30 images, so the JANCTION
playblast could still be fed in as a motion reference. That would use ElevenLabs as a KIE
substitute, not as a whole new pipeline.

## Recommendation

- For the current 1080x1920 Blender previz pipeline, keep KIE. It is cheaper at 720p,
  supports 1080p and 4K, and accepts the playblast directly. ElevenLabs adds no video
  quality advantage for this workflow.
- Use ElevenLabs for audio only if needed: voiceover, music, SFX, dubbing. Pair it with
  KIE for video. That keeps the good part of ElevenLabs without paying its video margin.
- If testing ElevenLabs video, pay $1 for the first Starter month, not $22. Test the exact
  model and resolution, read the credit chip before Generate, and cancel before renewal.
  Starter is 720p and Fast/Lite models only, so it will not test Seedance 2.5 at 1080p.
- Creator at $11 for the first month is the cheapest way to test all models and 1080p.
  Do not buy annual until a measured clip beats the KIE cost and quality.
- Do not assume ElevenLabs is cheaper because credits look cheap. At measured Seedance 2.5
  720p rates it is 22-46% more expensive than KIE for the current 8 s workflow.

## Limits and unknowns

- ElevenLabs does not publish a per-model credit table. Exact costs change and are shown
  only in the app before generation.
- The measured Seedance 2.5 rates come from a third-party agent log, not from ElevenLabs.
  The Kling 2.5 700 credits/s example comes from an ElevenLabs help screenshot that may be
  older than current pricing.
- SiftGuide's October reading says Starter is commercial but not watermark-free. Recheck
  the current table before publishing anything paid.
- Some models, including all Seedance, Kling, MiniMax, and Wan video models, are restricted
  in the United States. Availability depends on account region.
- API access requires Pro ($99/month); the app works from Starter.
- No live ElevenLabs generation was run. The first paid test is still the first proof.

## Sources

- ElevenLabs pricing: <https://elevenlabs.io/pricing>
- ElevenLabs video product page: <https://elevenlabs.io/video>
- ElevenLabs Image & Video docs: <https://elevenlabs.io/docs/overview/capabilities/image-video>
- ElevenLabs Image & Video cost help: <https://elevenlabs.io/docs/help-center/product/flows-image-video/image-video/how-much-does-image-video-cost>
- ElevenLabs video API schema: <https://elevenlabs.io/docs/api-reference/flows/video/create>
- SiftGuide plan and credit analysis (2026-11-10): <https://siftguide.com/elevenlabs-image-video-pricing-credits-plans-2026/>
- Stratara measured Seedance 2.5 cost (2026-11): <https://stratara.ai/agent-notes/what-a-seedance-2-5-take-cost-in-elevenlabs-image-video-oct-nov-2026-720p-moved-in-an-evening-480p-held-at-0-21-a-second/>
- JANCTION pricing and key: <https://render.janction.jp/>
- KIE pricing: <https://kie.ai/pricing>
- KIE free credits: <https://kie.ai/>
