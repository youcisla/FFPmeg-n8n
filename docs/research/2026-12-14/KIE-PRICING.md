# KIE pricing snapshot and provider comparison — 2026-12-14

Machine-readable: `kie_pricing_snapshot.json`. Public pages only, accessed 2026-12-14;
1 credit = $0.005. No account, no paid call. Prices change often.

## Cheapest documented 720p-class options (per generated second, no reference video)

| Model id | USD/s 720p | Notes |
|---|---|---|
| grok-imagine/text-to-video | 0.0225 | 480p 0.012; 1080p 0.04 |
| minimax-h3 (768P) | 0.04 | 2K 0.065; +$0.02 per reference image after 5 |
| wan/3-0-video | 0.08 | 480p 0.04; 1080p 0.16 |
| happywan/video | 0.10 | 480p 0.05; 1080p 0.20; prime ~1.36x |
| seedance-2-fast | 0.075 | fast 480p 0.034 |
| seedance-2-5 (720p, with-video 0.315) | 0.19 | 4K 0.775–1.255 |
| kling-3.0/video | 0.0755 silent / 0.1135 audio | 1080p 0.101/0.151 |
| hailuo/2-3 standard 768P | $0.25 / 10 s | per-video billing |
| veo-3-1 Lite | $0.15 / 8 s video | per-video; 4K $0.75 |

"From" prices are add-ons, not the base: Veo's $0.025 is Get1080P on top of generation;
Kling's $0.0425/s is HDR. Hailuo's page rounds $0.25/$0.225/$0.40 differently from its
credit rows; the JSON keeps the credit-derived values.

## Estimated cost of one 60 s vertical short

Baseline assumption stated by the task: 6 clips x 10 s with a 1.5x retry factor = 90 billed
seconds. 720p/768p, no reference video. Hailuo and Veo bill per video: Hailuo 6 x 1.5 = 9
generations; Veo max 8 s so 8 clips x 1.5 = 12.

| Path | One short | 10/month |
|---|---|---|
| Local Three.js + HyperFrames + Kokoro (measured) | **$0.00** | **$0.00** + local compute (~23 min/run on this laptop) |
| grok-imagine 480p | ~$1.08 | ~$10.80 |
| grok-imagine 720p | ~$2.03 | ~$20.25 |
| wan 3.0 720p | ~$7.20 | ~$72 |
| happywan 720p | ~$9.00 | ~$90 |
| seedance-2-fast 720p | ~$11.16 | ~$111.60 |
| hailuo 2.3 standard 768P | ~$2.25 | ~$22.50 |
| veo 3.1 Lite 720p | ~$1.80 | ~$18 |
| kling 4.0 flash 720p | ~$7.65 | ~$76.50 |
| Hybrid (local animatic + 2 generative hero shots) | ~$0.50–$3 | ~$5–$30 |

All the generative figures are arithmetic on published prices only — untested, no retries
beyond 1.5x modelled, no reference assets, no narration (ElevenLabs from $0.028/1k chars on
KIE). For comparison our whole short cost 0 USD and local compute. "Cost per accepted
second" for generative paths would need a measured accept rate, which this run did not
buy.

## Terms (published)

- Failed tasks are not charged (`creditsConsumed: 0`, https://kie.ai/pricing).
- Credits do not expire; refunds via support@kie.ai (https://kie.ai/refund-policy).
- No minimum charge was found. Rate limit 20 new requests / 10 s / account, excess 429.
- Higgsfield: Free 0 cr, Starter $19/mo 270 cr, Plus $59/mo 1200 cr, Ultra $129/mo 3000 cr
  (per-video credit costs not checked).
- KIE's claim of 10–84% below official/Fal prices was **not** verified (direct provider
  pages not fetched).

## What would change the recommendation

Our deliverable is a stylised 3D documentary at $0. Any generative path adds money and
loses reproducibility. Revisit only if a measured accept rate at a chosen model beats a
hybrid budget you set in advance.
