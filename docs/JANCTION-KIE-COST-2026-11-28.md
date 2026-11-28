# JANCTION key, pipeline cost, render time, and scale

Date: 2026-11-28
Scope: the `pipelines/blender_kie` pipeline as specified today - 8 s, 24 fps, 1080x1920
Blender previz on JANCTION, then Seedance 2.5 reference-video output on KIE. All prices are
first-party list prices read on 2026-11-28. JPY converted at 155 JPY = 1 USD.

## Method

- Fetched the JANCTION Render homepage, `llms.txt`, and the HTTP API contract.
- Fetched the KIE Seedance 2.5 model page and the KIE API rate-limit section.
- Ran `/last30days` for community evidence on JANCTION queue and KIE cost. Result: 7 items,
  all off-topic. Reddit returned HTTP 403 on every subreddit and the YouTube search failed
  with `CERTIFICATE_VERIFY_FAILED`. Community coverage is therefore missing, not quiet.
  Raw output: `~/Documents/Last30Days/janction-cloud-blender-rendering-pricing-limits-queue-kie-seedance-cost-per-clip-raw-v3.md`.
- No live render or KIE task was run. The per-clip numbers below are list-price arithmetic
  over JANCTION's measured benchmark, not a bill.

## Where to get the JANCTION key

No sign-up is required. Four routes create the same key type:

1. Browser: open <https://render.janction.jp/>, choose "Try free", and run a preview. The
   page creates a key for that browser.
2. HTTP, scriptable:

   ```bash
   curl -s -X POST https://render.janction.jp/v1/keys
   # -> {"api_key": "..."}
   ```

   Send it afterwards as `X-API-Key: <key>` or `Authorization: Bearer <key>`.

3. MCP: connect to <https://render.janction.jp/mcp>. OAuth issues a key.
4. Python or CLI: `pip install janction-render`. The first call creates a key and stores it
   in `~/.janction-render.json`. The CLI reads `JANCTION_RENDER_API_KEY`.

Useful checks after creating it:

```bash
curl -s -H "X-API-Key: $JANCTION_RENDER_API_KEY" https://render.janction.jp/v1/me
curl -s https://render.janction.jp/v1/health
```

`/v1/me` returns credit (`balance_yen`), today's free preview time, and spend caps.
`/v1/health` returns workers online/gated, queue wait, and gate timing.

Set `POST /v1/me/limits` with `job_yen` and `day_yen` before any batch. A job over the cap is
refused with 403 before credit is reserved.

Key economics:

- New key: 100 JPY welcome credit = 1,000 GPU-seconds, valid 14 days, no card.
- This is not an auto-renewing trial. There is no subscription and no card on file, so
  nothing can be charged when the 14 days end. The credit simply expires.
- If a card is saved to claim the extra 400 JPY, the card is not charged at that point.
  Top-ups are separate Stripe Checkout payments. Skip the card to keep the test at zero
  payment.
- After the welcome credit expires, previews stay free up to 2 GPU-minutes per day and
  finals require prepaid credit. Unused welcome credit is lost.
- A key without a monthly plan is deleted 24 hours after last use, or 7 days after last
  use once the key has paid 500 JPY or more in total.
- One full welcome credit per network every 30 days. Extra keys on the same network share
  what is left.
- First top-up inside the 14-day welcome period is 1.5x, bonus capped at 500 JPY.
- Paid finals cost 0.1 JPY per GPU-second (6 JPY per GPU-minute).

KIE key: <https://kie.ai/api-key>. Credits cost about $0.005 each; failed tasks are not
charged. KIE top-ups and balance are on <https://kie.ai/pricing>.

## What each stage charges

### JANCTION

- Unit price: 0.1 JPY per GPU-second, measured on one RTX PRO 6000 96 GB in Tokyo.
- Billing: reserved up to the estimate, charged only for GPU-seconds actually rendered.
- Free key: finals up to 1080p. Paid key: up to 4K, up to 10 GPU-hours per job.
- Frame cap: 3,000 frames per instruction, split into parts under one job id.
- EEVEE cost: JANCTION measured 142 GPU-seconds for 120 frames at 720p, against 223 for
  Cycles. That is 1.18 GPU-seconds per frame at 720p, plus about 7 seconds of shader
  compilation per job.
- Artifacts deleted 24 hours after last use (7 days for keys that have paid 500 JPY+).

The current spec renders 192 frames at 1080x1920 with EEVEE. Scaling the measured 720p
number by pixel count (2.07 MP / 0.92 MP = 2.25):

```
1.18 GPU-s/frame x 2.25 x 192 frames = 510 GPU-s
510 + 7 s compile = 517 GPU-s
517 x 0.1 JPY = 51.7 JPY = about $0.33
```

Treat that as a planning number. The `POST /v1/estimate` reply is authoritative for the
actual scene and returns `seconds`, `wall_seconds`, and the yen price before anything runs.

### KIE Seedance 2.5

Reference-video billing counts the reference duration plus the output duration. Audio is
included; reference images and audio add no billable seconds.

| Output resolution | With reference video | Without reference |
|---|---|---|
| 480p | 17 credits/s ($0.085/s) | 28 credits/s ($0.14/s) |
| 720p | 38 credits/s ($0.19/s) | 63 credits/s ($0.315/s) |
| 1080p | 95 credits/s ($0.475/s) | 158 credits/s ($0.79/s) |
| 4K | 155 credits/s ($0.775/s) | 251 credits/s ($1.255/s) |

Duration range is 4 to 30 seconds per task. Reference videos may total at most 30 seconds.
A 30-second output with a 30-second reference is therefore 60 billed seconds.

## Cost of the current pipeline

Per clip at the specified 8 s, 24 fps, 1080x1920 previz:

| KIE output | KIE (8 s ref + 8 s out) | JANCTION | Total per clip | 1/day, 30 days |
|---|---|---|---|---|
| 480p | 16 x 17 = 272 credits = $1.36 | $0.33 | $1.69 | $51 |
| 720p | 16 x 38 = 608 credits = $3.04 | $0.33 | $3.37 | $101 |
| 1080p | 16 x 95 = 1,520 credits = $7.60 | $0.33 | $7.93 | $238 |
| 4K | 16 x 155 = 2,480 credits = $12.40 | $0.33 | $12.73 | $382 |

JANCTION is roughly 4-20% of the bill, depending on the KIE resolution. KIE decides the
cost. Raising output resolution from 720p to 1080p multiplies KIE cost by 2.5.

At the 30-second maximum per task:

| KIE output | KIE (30 s ref + 30 s out) | JANCTION | Total per clip | 1/day, 30 days |
|---|---|---|---|---|
| 480p | 60 x 17 = 1,020 credits = $5.10 | $1.24 | $6.34 | $190 |
| 720p | 60 x 38 = 2,280 credits = $11.40 | $1.24 | $12.64 | $379 |
| 1080p | 60 x 95 = 5,700 credits = $28.50 | $1.24 | $29.74 | $892 |
| 4K | 60 x 155 = 9,300 credits = $46.50 | $1.24 | $47.74 | $1,432 |

Longer cuts multiply linearly because both the reference and the output are billed:

- 60 s episode (two 30 s clips), 720p: about $25.28; 1080p: about $59.48.
- 10 min episode (twenty 30 s clips), 720p: about $253; 1080p: about $595.

A 10-minute 24 fps previz is 14,400 frames. That exceeds both the 3,000-frame instruction
cap and the paid 10 GPU-hour per-job cap, so it must be split into at least five JANCTION
jobs. Budget about 10.7 GPU-hours of Blender for the 1080x1920 previz alone.

## Render time

Measured and documented pieces:

- JANCTION EEVEE: 142 GPU-seconds per 120 frames at 720p, about 1.18 s/frame.
- The current 192-frame 1080x1920 previz is about 517 GPU-seconds of work. Three GPUs are
  online; a job is split into parts internally. Best case wall time is about
  `517 / 3 = 172 s`, plus upload, compile and queue. Plan 3 to 9 minutes.
- JANCTION exposes `wall_seconds` in the estimate and `eta` on the job. Use them rather than
  guessing.
- KIE does not publish Seedance 2.5 generation time. The Seedance 2.0 entry on the same page
  states about 5 minutes per generation (about 4 minutes for 2.0 Fast). Budget 5 to 10
  minutes for 2.5 and measure `costTime` in `recordInfo`. The pipeline timeout is 900 s.

End-to-end per clip:

| Clip | JANCTION | KIE | Total, serial |
|---|---|---|---|
| 8 s | 3-9 min | 5-10 min | 8-19 min |
| 30 s | 7-30 min | 5-15 min | 12-45 min |

The 30 s JANCTION wall time follows from about 1,920 GPU-seconds of work; actual splitting
decides whether that is 10 minutes or 30.

## First live 720p test

Run on 2026-11-28 with a new no-card key. The test scene is the generated blockout at
720x1280, 24 fps, 8 seconds, 192 frames, EEVEE, MP4.

- Key: created with `POST /v1/keys`; stored at `~/.janction-render.json`. No card, no
  payment method, 100 JPY welcome credit.
- Preview: 4 frames, 9.41 GPU-seconds, free under the 2 GPU-minute/day preview allowance.
- Final: 248.85 GPU-seconds, about 25 JPY of the welcome credit, 0 yen charged. The
  estimate was 349 GPU-seconds / 35 JPY, so the actual came in lower.
- Wall time: the estimate was 70 seconds; the job finished inside a 3-minute poll window.
- Output: 720x1280, 8.000 s, 24 fps, H.264, 728,937 bytes, 192 frames, no audio track.
- Delivery report: 192/192 frames present, contiguous, no black frames, no flicker.
- Remaining welcome credit after the test: 741.7 GPU-seconds / 74 JPY.
- Framing defect: the generated orbit lets the cube companion pass in front of the
  capsule character around the midpoint. The render is valid, but the scene generator
  needs a wider orbit or a different cube position before this shot is usable.

This confirms the JANCTION half of the pipeline end to end.

KIE follow-up on the same day, using the cheapest Seedance-family model that fit the
remaining balance:

- Model: `bytedance/seedance-2-mini`.
- Input: the last 2 seconds of the JANCTION playblast as the reference video.
- Output: 4 seconds, 720p, 9:16, audio on.
- Cost: 30 credits ($0.15), 97 seconds wall time.
- Result: 720x1280, 4.096 s, 24 fps, H.264 plus AAC stereo audio.
- Balance after: 10.5 credits.
- The output still reads as low-poly 3D because the prompt and reference say "stylized
  clay render". The model preserved composition and added motion/lighting; it did not
  turn the blockout into live action.

Full 8 s Seedance 2.5 at 720p was run later on 2026-11-28 after topping up KIE:

- Model: `bytedance/seedance-2-5`, 720p, 8 s output + 8 s reference.
- Cost: 608 credits ($3.04).
- Task time: 265 seconds.
- Result: 720x1280, 8.064 s, 24 fps, H.264 plus AAC stereo audio.
- Visual: stylized clay characters, faces added, camera orbit preserved, no black frames.
- KIE balance after: 402.5 credits.

The earlier Mini test cost 30 credits. KIE was not run before the Mini test because the key
was not visible to the tool process at that time.

## More than one video per day

Cost scales linearly. Time does not, until the JANCTION queue saturates.

| Volume | 8 s 720p | 8 s 1080p | 30 s 720p | 30 s 1080p |
|---|---|---|---|---|
| 1/day | $101/mo | $238/mo | $379/mo | $892/mo |
| 5/day | $506/mo | $1,190/mo | $1,896/mo | $4,461/mo |
| 20/day | $2,022/mo | $4,758/mo | $7,584/mo | $17,844/mo |

Throughput limits:

- JANCTION: 3 GPUs, one GPU per job. At 517 GPU-seconds per 8 s clip, one GPU finishes
  about 7 jobs per hour, or roughly 21 per hour across three GPUs, before queue overhead. At
  1,920 GPU-seconds per 30 s clip, about 1.9 jobs per GPU-hour, or 5.6 per hour across
  three GPUs. Twenty 30 s clips per day need 10.7 GPU-hours, about 3.6 hours of wall time on
  three GPUs, which fits. Fifty per day need 26.7 GPU-hours, about 8.9 hours of wall time,
  and will wait on the shared queue.
- KIE: 20 new tasks per 10 seconds per account, typically 100+ concurrent tasks. At 100
  concurrent and 5-10 minutes each, that is roughly 10-20 completions per minute. KIE is
  not the bottleneck at any volume discussed here.
- JANCTION queue is shared. `/v1/health` reports `online`, `gated`, queue wait, and gate
  timing. `429` responses carry `Retry-After`. A gated GPU is lent to another workload, so
  wall time can move without warning.
- Download immediately. JANCTION deletes artifacts after 24 hours (7 days after 500 JPY
  paid). KIE result URLs expire after 14 days.

Scaling rule: one worker can run the pipeline serially; three to five parallel workers match
JANCTION's three GPUs. Above roughly 50 30-second clips per day, JANCTION's three GPUs become
the constraint, not KIE cost.

## Recommendation

1. Start at 720p, 8 seconds, one per day. About $3.37 per clip and $101 per month. That is
   the cheapest configuration that still exercises the full previz-to-final path.
2. Use 1080p only for hero posts. It costs 2.5x the KIE bill for the same duration.
3. Do not use KIE for drafts. JANCTION previews are free up to 2 GPU-minutes per day and
   already return a lighting/framing verdict. Burn KIE credits only on the final.
4. Set `POST /v1/me/limits` and pass `--max-yen` on every run. Reserve the KIE balance check
   before a batch; failed KIE tasks are not charged, but accepted tasks are.
5. Before a 30 s or longer series, run one paid 30 s clip end to end and record the actual
   JANCTION `wall_seconds`, KIE `costTime`, and `creditsConsumed`. Replace the planning
   numbers with those measurements.
6. For 10-minute episodes, split into 30 s tasks at both stages. Do not try to render 14,400
   frames in one JANCTION job.

## Limits and unknowns

- KIE Seedance 2.5 generation time is unpublished. The 5-minute figure is from Seedance 2.0.
- JANCTION's benchmark is one simple scene on one GPU model. Complex geometry, textures,
  and Cycles raise the cost. The estimate endpoint is the only reliable quote.
- JANCTION lists 1080p as a free-key output ceiling but does not explicitly document vertical
  1080x1920. Confirm with a 4-frame preview before a paid final.
- The USD figures assume 155 JPY/USD. JANCTION bills in yen; card conversion may differ.
- Reddit and YouTube evidence for real queue times was unavailable in this run. The queue
  guidance comes from JANCTION's own status fields, not from users.
- No live run has been executed. The pipeline's dry run and unit tests pass, but the first
  paid run is still the first proof of the end-to-end path.

## Sources

- JANCTION Render home and pricing: <https://render.janction.jp/>
- JANCTION machine-readable contract and current terms: <https://render.janction.jp/llms.txt>
- JANCTION benchmarks: <https://render.janction.jp/benchmarks>
- JANCTION API guide: <https://render.janction.jp/blender-render-api>
- JANCTION status: <https://render.janction.jp/status>
- KIE Seedance 2.5 model page and price card: <https://kie.ai/seedance-2-5>
- KIE pricing: <https://kie.ai/pricing>
- KIE API key: <https://kie.ai/api-key>
- KIE API docs, rate limits and concurrency: <https://docs.kie.ai/>
