# MAGI 2 vs Seedance 2.5 for the Blender previz pipeline

Date: 2026-11-28

## Verdict

MAGI 2 is materially cheaper than Seedance 2.5 and it accepts a reference video, so it can
replace the KIE step in principle. KIE lists Sand AI as a provider but the live KIE API does
not expose a MAGI-2 model to this account. The working route is the Higgsfield API
(`KEY_ID:KEY_SECRET`), and none is configured on this machine. No live test was run.

## What MAGI 2 is

- Vendor: Sand AI, distributed through Higgsfield.
- Model ID: `sand/magi-2/reference-to-video`.
- Output: 1080p only, 4-30 seconds, audio included.
- References: up to 10 images, 5 video clips, 5 audio clips. Total reference video and total
  reference audio are each capped at 30 seconds.
- Reference files must be public HTTPS URLs. Video: MP4/MOV, up to 200 MB, 2-30 seconds each.
- API: `POST https://api.higgsfield.ai/sand/magi-2/reference-to-video`.
- Auth: `Authorization: Key <KEY_ID>:<KEY_SECRET>`.
- Lifecycle: submit returns `request_id`, `status_url`, `cancel_url`; poll
  `/requests/{request_id}/status`; terminal states are `completed`, `failed`, `nsfw`,
  `canceled`; completed video is in `video.url`.
- Queue: one generation at a time per account across all three MAGI-2 modes.
- Billing: USD 0.08 per requested output second. References add no billable seconds.

## Cost comparison

Current KIE Seedance 2.5 bills reference plus output. MAGI 2 bills output only.

| Output | MAGI 2 1080p | KIE Seedance 2.5 720p | KIE Seedance 2.5 1080p |
|---|---|---|---|
| 4 s | $0.32 | $1.52 (4+4 s x $0.19) | $3.80 (4+4 s x $0.475) |
| 8 s | $0.64 | $3.04 (8+8 s x $0.19) | $7.60 (8+8 s x $0.475) |
| 30 s | $2.40 | $11.40 (30+30 s x $0.19) | $28.50 (30+30 s x $0.475) |

At 8 seconds MAGI 2 is 4.75x cheaper than KIE 720p and 11.9x cheaper than KIE 1080p.
At 30 seconds the ratios are the same. Audio is included in both.

Monthly at one 8 s video per day: MAGI 2 about $19; KIE 720p about $91 KIE-only, $101 with
JANCTION; KIE 1080p about $228 KIE-only, $238 with JANCTION.

## What fits the current pipeline

- The JANCTION playblast can be passed as `video_urls`; the reference is not billed.
- `duration` maps directly to 4-30 seconds.
- `aspect_ratio: "9:16"` matches the vertical series.
- `generate_audio: true` matches the current KIE setting.
- 1080p output is better than the current 720p KIE test and cheaper than KIE 720p.
- KIE file upload returns a public HTTPS URL (`tempfile.redpandaai.co`) that MAGI can fetch,
  so the existing upload step can be reused without a new file host.

## KIE availability

KIE's market lists **Sand AI** as a provider, and search results include a cached KIE MAGI-2
page. The live API disagrees:

- `GET /api/v1/models` returns 262 models and none is MAGI/Sand.
- `GET /api/v1/models/magi-2/schema` returns `code: 404, "model name ... is not supported"`.
- `https://kie.ai/magi-2` and `/market/magi-2` return 404.

So MAGI-2 is not currently callable through KIE's public API from this account. It may be a
staged or region-limited listing. If the KIE dashboard shows it, use that model slug; no
Higgsfield key is needed then. Until the slug resolves, the live route is the Higgsfield API.

## What blocks the switch

- No `HF_API_KEY_ID` / `HF_API_KEY_SECRET` (or `HF_KEY`) is configured. Create credentials in
  the Higgsfield Console and store them server-side.
- MAGI 2 has no 4K option. If a shot needs 4K, KIE Seedance 2.5 remains the only path.
- One generation at a time per account. A batch of 20 30 s clips is serial at the provider;
  wall time is not documented, so measure the first run.
- Quality is unverified for this pipeline. The public claim is strong, but the only honest
  test is the same playblast through both models.

## Recommended test

1. Keep the current JANCTION previz as the reference.
2. Run one 8 s MAGI 2 1080p with `video_urls`, `aspect_ratio: "9:16"`, audio on.
3. Compare against the existing Seedance 2.5 720p output at
   `pipelines/blender_kie/runs/720p-test-kie/final.mp4`.
4. Judge motion fidelity, character consistency, artifacts, audio, and whether the camera
   orbit is preserved.
5. Only then change the default provider. Keep Seedance for 4K or fallback.

## Sources

- MAGI-2 API reference: <https://open.higgsfield.ai/models/sand/magi-2/reference-to-video/api-reference>
- MAGI-2 overview and price: <https://open.higgsfield.ai/models/sand/magi-2/reference-to-video/playground>
- Higgsfield API quickstart: <https://docs.higgsfield.ai/docs/quickstart>
- Request status schema: <https://docs.higgsfield.ai/docs/api-reference/requests/get-request-status>
- Higgsfield API pricing: <https://higgsfield.ai/higgsfield-api>
- Independent price summary: <https://beatapi.io/blog/magi-2-api-pricing>
- KIE Seedance 2.5 price card: <https://kie.ai/seedance-2-5>
