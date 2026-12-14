# Approved script — business-collapse-short-002 (2026-12-13 local cut)

Title: The Blockbuster collapse
Runtime: 57.17 s · 1080x1920 · 24 fps · 1372 frames · 138 spoken words
Voice: Kokoro `am_adam` via kokoro-onnx, local, speed 0.92, cost 0 USD (was Piper `en_US-ryan-high` until 2026-12-14).

## Hook selection

Three candidates were written and weighed. The choice is recorded here because the
opening line is the one editorial decision the rest of the film serves.

| # | Hook | Type | Decision |
|---|---|---|---|
| H1 | "In 2000, Netflix reportedly offered to sell itself to Blockbuster for fifty million dollars. Blockbuster said no." | Surprising contradiction | **Rejected.** `docs/audit/source-dossier-2026-12-12.md` blocks this claim as a verified fact and says it "cannot be used in a hook". It rests on the sellers' recollection; Blockbuster's CEO confirms a meeting and denies serious talks; no 2000 document survives. |
| H2 | "Blockbuster made money every time you were late. That business is why it died." | Cause and effect | **Rejected.** Late fees are widely reported as profitable, but no source supports them as the cause of collapse. It is causal overreach, and the dossier warns against implying one decision caused bankruptcy. |
| H3 | "In 1985, Blockbuster entered the video-rental business. Twenty-five years later, that idea was bankrupt." | Time-contrast curiosity | **Chosen.** Both halves are high-confidence facts (founding in 1985; Chapter 11 in 2010). The Dallas detail was dropped after independent review: the dossier rates it Reported, not verified. It states a puzzle without asserting a cause. |

H3 also keeps the promise the film can pay off: the last line returns to the two
numbers, with the offer hedged as reported.

## Beats

| Beat | Time | Words | Spoken text | Claim |
|---|---|---|---|---|
| b01 | 0.20–7.55 | 15 | In 1985, Blockbuster entered the video-rental business. Twenty-five years later, that idea was bankrupt. | c10 |
| b02 | 8.37–13.42 | 16 | It had grown to thousands of stores on one promise: the new release, in your hand, tonight. | c02 |
| b03 | 14.54–20.53 | 15 | It also had late fees. Small charges, collected at every counter, that quietly added up. | c03 |
| b04 | 21.14–26.12 | 16 | For a while, that was enough. The stores were the moat, and the moat looked unbreakable. | c04 |
| b05 | 26.78–31.66 | 17 | Then mail-order and broadband began turning a trip to the store into a click at home. | c05 |
| b06 | 31.86–38.63 | 18 | Blockbuster did launch its own online service. But it arrived late, and thousands of storefronts kept billing rent. | c06 |
| b07 | 39.09–44.35 | 14 | By 2010 the company could no longer carry its debts. It filed for bankruptcy. | c07 |
| b08 | 44.77–48.96 | 12 | Dish Network bought what remained for about three hundred twenty million dollars. | c08 |
| b09 | 49.74–56.11 | 17 | In 2000, Netflix reportedly offered itself for fifty million. That is the gap, in two numbers. | c01, c09 |

Word-level timing: `word_timestamps.json`. Claim register: `research_dossier.md`,
machine-readable copy in `script.json`.

## Narration rules applied

- Narration was generated before any picture and is the timing source; the timeline
  is derived from measured audio, never from assumed shot lengths.
- No fixed 15 s segments, no `apad,atrim` normalisation, no word truncation.
- Pauses are deliberate: 0.57–1.5 s at beat turns, 1.05 s closing tail, plus 7 short
  sentence pauses of 0.41–0.55 s inside beats. Total silence 11.25 s in 57.17 s.
- Pace: 138 words in 49.6 s of speech ≈ 167 wpm, slowed to 0.92x by Kokoro `speed`
  for documentary delivery.

## What was not done

- No paid TTS, no cloud render, no generative video. Cost 0 USD.
- No quote is attributed to a person; no real footage or logo is shown. The store
  signage reads "VIDEO" / "CLOSED" and is not a trademark reproduction.
