# Business Collapse Short 001 - Blockbuster

Status: draft for independent review. No render, no voice call, no spend.

## Format

- Series: business case studies, faceless, English narration.
- Runtime: 1:34. Title card 2 s, 6 x 15 s segments, outro card 2 s, 2,256 frames at 24 fps.
- Output: 480x854 vertical, 24 fps.
- Voice: one documentary voice, ElevenLabs `eleven_multilingual_v2`, stability 0.5,
  similarity 0.75. The selected voice ID is stored in `series.json`.
- Music: none for the pilot.
- Pipeline: `pipelines/blender_kie/short_pipeline.py` (1-32 shot mode) with Seedance 2 Mini
  480p clips from 480p Blender previz.

## Narrative rules

- One idea per segment. Each narration is 25-42 words so it fits 10.0-14.5 s of speech.
- Claims stay at the level documented in the fact notes below. Reported figures are phrased
  as reported; no invented quotes and no invented dates.
- Visuals are direction for the blockout and KIE prompt, not a shot list for real footage.

## Segments

### 01 - 0:02-0:17
Narration: In 1985, David Cook opened the first Blockbuster video rental store in Dallas. It was a new kind of video shop: larger, brighter, and family friendly, a contrast to the small video stores of the time.
Visual: video store shelves, one capsule figure placing a tape on a wall of cases, slow pan.

### 02 - 0:17-0:32
Narration: The chain grew to thousands of stores and, by the early 2000s, was collecting large sums in late fees. Customers who returned tapes late paid extra, and that income added up.
Visual: long row of store shelves with a small counter figure counting coins, slow push in.

### 03 - 0:32-0:47
Narration: In 2000, Netflix, then a small mail-order company, reportedly offered to sell itself to Blockbuster for fifty million dollars. Blockbuster declined. With thousands of stores and a trusted brand, the offer reportedly looked unnecessary at the time.
Visual: two capsule figures across a plain table, a small envelope between them, static camera.

### 04 - 0:47-1:02
Narration: Then broadband arrived. Watching moved from a drive to the store to a click at home. Blockbuster still paid rent on thousands of storefronts, while Netflix carried no stores at all.
Visual: living room block, one capsule figure on a sofa holding a glowing rectangle, storefront blocks receding behind, slow orbit.

### 05 - 1:02-1:17
Narration: Subscriptions and streaming reset what a rental was worth. Blockbuster launched its own online service, but late, and stores stayed expensive. By 2010 the company could no longer carry its debts and filed for bankruptcy.
Visual: tilted store blocks, empty shelves, one figure carrying a box out, slow pan.

### 06 - 1:17-1:32
Narration: Dish Network bought the remains in 2011 for about three hundred and twenty million dollars. The network kept shrinking. Blockbuster saw the shift coming and tried to respond, but thousands of stores were too heavy to turn.
Visual: rows of blank shelves fading into dark, one capsule figure at the far end, slow push in.

## Fact notes

- Founding: David Cook opened the first Blockbuster store in Dallas in 1985; the bright,
  family-friendly store format is widely reported. Confidence: high.
- Scale: the chain operated thousands of stores at its peak in the early 2000s. Confidence: high.
- Late fees: widely reported as a large, profitable revenue stream; the script keeps the claim
  qualitative, without an exact figure or a specific charging rule. Confidence: medium.
- Netflix offer: the 2000 offer of roughly $50 million, declined by Blockbuster, is widely
  reported in retrospectives; the narration says "reportedly" and treats the motive as reported.
  Confidence: medium.
- Adaptation: Blockbuster launched its own online rental service in the mid-2000s; the script
  credits the attempt and attributes the failure to the cost of its stores. Widely reported.
  Confidence: medium.
- Bankruptcy: Blockbuster filed for Chapter 11 in 2010. Confidence: high.
- Sale: Dish Network acquired Blockbuster in 2011 for about $320 million. Confidence: high.
- No quote is attributed to any person; no real footage is claimed.

## Production constraints

- 6 segments, 25-42 words each, 10.0-14.5 s narration target per segment.
- Camera moves limited to the blockout vocabulary: orbit, push, pan, static.
- No text, numbers, logos, or real people in visuals.

## Approval hash

Script SHA256: recorded in `REVIEW.md` after the local pre-checks. Independent review is the
gate for any paid run.
