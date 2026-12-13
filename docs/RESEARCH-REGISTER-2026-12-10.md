# Primary-Source Research Register — 2026-12-10 (rev 2)

Rev 2 after Codex round 1. Changes: every verdict now states what kind of evidence it is
(vendor claim, reproducible document, or empirical observation), what was captured, and what
remains unresolved. Firmness of language now matches evidence quality.

Method and limits: verification ran on 2026-12-10 through search-engine extracts of the primary
pages, because direct page fetches were blocked in the verification environment. **No raw page
or extract was preserved, and no paid API call was made.** Therefore every external row below is
**reported**, not confirmed, until a dated extract is saved under `docs/evidence/` and linked
here. Local code and artifacts are the only reproducible evidence in this register.

Status rule: a capability that is only "reported" is **disabled in the plan** (fail closed) for
any decision that spends money or selects a model.

## A. External claims

| # | Claim | Evidence type | Verdict | Source (captured 2026-12-10) | Qualification / open question |
|---|---|---|---|---|---|
| R-01 | HyperFrames (`heygen-com/hyperframes`, Apache-2.0) renders HTML/Three.js to MP4 with headless Chrome + FFmpeg | Reproducible document (repo metadata) | **Reported — extract not preserved** | github.com/heygen-com/hyperframes README v0.6.66; hyperframes.heygen.com/guides/skills | `engines.node` is `>=22`, not `>=22.19`; the stricter figure appears only in third-party notes |
| R-02 | HappyWan exists on Higgsfield as an Alibaba model (formerly "Black Falcon"), 2–45 s, 480p/720p/1080p, native audio, References mode with ≤50 images / ≤10 videos / ≤10 audio | **Vendor-reported capability** | **Reported, not independently tested** | higgsfield.ai/blog/happy-wan-on-higgsfield, 2026-12-07 | Capabilities are the vendor's; no API call verified limits, audio, or reference counts |
| R-03 | Credit tariffs: 720p 3.5 cr/s (5 s = 17.5); 1080p 6.75 cr/s (45 s = 303.75); ~$59 / 1,200 credits | **Vendor tariff** | **Reported** | same as R-02 | Tariff is linear *as published*; no invoice or receipt confirms it |
| R-04 | HappyWan leads Seedance 2.5 on the Higgsfield Video Arena; Seedance 2.5 leads acting, V2V, 4K | **Vendor-hosted benchmark snapshot + secondary analysis** | **Direction only; numbers volatile** | higgsfield.ai arena (2026-12); kie.ai/blog/happywan-vs-seedance-2-5 (2026-12-07) | The exact 1152 ±16 figure is not reproducible; current snapshots differ (~1193–1196 vs ~1133–1143). Acting/V2V/4K are third-party claims, not the arena's own metric. Not decision-grade |
| R-05 | Claude Opus 5.5: $4/MTok in, $20/MTok out, $0.20/MTok cache read | Reproducible document (pricing page) | **Reported — extract not preserved** | platform.claude.com/docs/en/about-claude/pricing | 5-min cache write $5/MTok, 1-hour $8/MTok, batch 50% off |
| R-06 | KIE `bytedance/seedance-2-mini` accepts `reference_video_urls` / `reference_image_urls` with `@image1`/`@video1`; documented duration 4–15 s, ≤3 reference videos, ≤15 s total | Provider doc extract, **not preserved** | **Reported; production limit unresolved** | docs.kie.ai/cn/market/bytedance/seedance-2-mini.md | Repo validates 4–30 for every model (`pipeline.py:63-64`), so the gap is real whatever the exact upstream limit. **Do not rely on the 4–15 s figure until a dated extract is saved and one approved probe confirms it.** |
| R-06b | `bytedance/seedance-2-5` accepts 4–30 s with the same reference fields | **Not established** | **Unverified — disabled** | no preserved source; earlier citation to a `seedance-2-fast` page does not establish the 2.5 contract | Treat 2.5 limits as unknown. The plan fails closed for any unverified model/configuration; 2.5 stays disabled until a dated extract exists |
| R-07 | Three.js deprecations named in the package are real (`THREE.Geometry`, `outputEncoding`, `Clock`) | Reproducible document (migration guide) | **Reported — extract not preserved** | github.com/mrdoob/three.js/wiki/Migration-Guide | Geometry/Face3 removed r125–126; outputEncoding → outputColorSpace r152; Clock deprecated r183 in favour of Timer |
| R-08 | Creator's 25 s 1080p film cost 100 credits, versus 6.75 cr/s ⇒ ~168.75 | **Conditional arithmetic on a vendor tariff** | **Discrepancy conditional, not proven** | VIP C-11; R-03 | The 168.75 figure assumes a linear 1080p tariff. If the promo/resolution differed, the comparison is void. Treat as unexplained, not as evidence of a discount scheme |
| R-10 | KIE hosts `happywan/video` and `happywan/video-prime`; standard rates 480P $0.05/s, 720P $0.10/s, 1080P $0.20/s; billing = output seconds + reference-video seconds | **Provider document (KIE)** | **Verified 2026-12-11** | docs.kie.ai/market/happywan/video; kie.ai/pricing | Duration 2–45 s and reference limits (50 images / 10 videos / 10 audio) remain vendor-reported; no API call made |
| R-11 | HyperFrames `hyperframes@0.10.36` renders a Three.js composition deterministically via a paused GSAP timeline; local spike rendered 360 frames 480x854 in 29.2 s | **Local measurement** | **Verified on this host** | pipelines/blender_kie/spikes/threejs-previz; benchmarks/results/pair-2.json | Single host, hardware GPU; SwiftShader fallback untested |

Implications:

1. **R-06 is the only one that changes code safety now.** It enters the Phase 1 registry as
   *provisional*; unverified model/configuration combinations fail closed, and 2.5 stays
   disabled until R-06b has a dated extract.
2. **R-04 cannot select a provider.** Selection uses measured benchmark arms (P7).
3. **R-08 must not be quoted as fact.** It shows the creator's published cost is not reproducible
   from the published tariff; nothing more.
4. **Before any paid use**, save the dated extract for the exact claim under `docs/evidence/`
   and link it here. A claim without a preserved extract remains reported.

## B. Repository provider contracts (read from code, reproducible)

| Contract | Code | Verified behaviour |
|---|---|---|
| KIE upload | `pipeline.upload_to_kie` | multipart POST to `kieai.redpandaai.co`; expects `success` and `code == 200` |
| KIE create/poll | `pipeline.create_task`, `pipeline.poll_task` | `code == 200`; states `success`/`fail`; URL from `resultUrls` or `resultJson` |
| KIE SSRF guard | `build_scene.REFERENCE_HOSTS` | https, port 443, no credentials, three KIE CDN hosts only |
| KIE duration check | `pipeline.kie_payload` | 4–30 s for **every** model — the model-blind gap in F-23 |
| ElevenLabs subscription | `long_pipeline.elevenlabs_account` | `/v1/user/subscription` returns tier and remaining quota |
| ElevenLabs TTS | `long_pipeline.elevenlabs_tts` | `/v1/text-to-speech/{voice_id}`; **this endpoint returned the documented HTTP 402** ("Free users cannot use library voices via the API"), not the subscription endpoint. Evidence: `dashboard/evidence/provider-402.json` |
| JANCTION | `pipeline.render_command`, `long_pipeline.janction_*` | CLI subprocess, `--max-yen`, estimate/status/balance |
| Sculta | `sculta_previz` | `npx -p sculta-3d@0.4.6`; still image only |

## C. Unresolved questions (must be measured, not read)

1. Does Three.js + HyperFrames produce scene-specific previz at acceptable time/token cost on
   this workflow? (Phase 2 spike, arm C.)
2. Does richer previz improve the final clip enough to justify cost? (arm B vs A.)
3. Does the reference workflow measurably improve character consistency? (arm D.)
4. Is HappyWan's 45 s single pass cheaper per accepted finished second than N × 15 s
   Seedance-mini after retries? Requires arm E and current receipts.
5. What are KIE's enforced limits in production (R-06)? Resolve before any paid use.

## D. Toolchain verification — 2026-12-12

Captured by a read-only research pass against raw source at the pinned versions. Each row
names its evidence type. Nothing here was exercised against a paid provider.

| # | Claim | Evidence type | Verdict | Source |
|---|---|---|---|---|
| T-01 | three r187 exposes `Group`, `AnimationMixer.setTime`, `Quaternion.slerp`, `CatmullRomCurve3`, `PerspectiveCamera.setFocalLength`, `GLTFLoader`, `InstancedMesh`, `WebGLRenderer.setPixelRatio` with the expected signatures | Reproducible source at tag r187 | **Verified** | raw.githubusercontent.com/mrdoob/three.js/r187/src/{objects/Group,animation/AnimationMixer,math/Quaternion,extras/curves/CatmullRomCurve3,cameras/PerspectiveCamera,objects/InstancedMesh,renderers/WebGLRenderer}.js |
| T-02 | `GLTFLoader` import path is `three/addons/loaders/GLTFLoader.js`; this repo's import map maps only `three` | Reproducible source + `threejs_previz.py:31` | **Verified gap** | same r187 tree; local code |
| T-03 | WebGL 1 removed in r163; r187 is WebGL 2 only | Migration guide | **Verified** | github.com/mrdoob/three.js/wiki/Migration-Guide |
| T-04 | HyperFrames 0.10.36 CLI accepts `render -f <fps> -o <out> <dir>` | Reproducible source at tag v0.10.36 | **Verified** | raw.githubusercontent.com/heygen-com/hyperframes/v0.10.36/packages/cli/src/commands/render.ts |
| T-05 | Timeline contract: initialize `window.__timelines`, key must equal `data-composition-id`, `gsap.timeline({paused:true})`, renderer seeks the playhead; root needs `data-start`, `data-width`, `data-height`, explicit `data-duration` | Vendor docs at v0.10.36 | **Verified (vendor doc)** | raw.githubusercontent.com/heygen-com/hyperframes/v0.10.36/docs/guides/gsap-animation.mdx; .../docs/reference/html-schema.mdx |
| T-06 | `tl.seek` is not a documented HyperFrames contract item; it is a GSAP timeline method | Negative finding from the same docs | **Verified negative** | same as T-05 |
| T-07 | FFmpeg manual contains `freezedetect`, `silencedetect`, `blackdetect`, `loudnorm` sections | Current manual TOC | **Verified existence only** — option syntax NOT verified | ffmpeg.org/ffmpeg-filters.html |
| T-08 | Repo uses `loudnorm=I=-14:TP=-1.5:LRA=11` single-pass; the parallel plan says `-1 dBTP` | Local code vs plan text | **Discrepancy, open** | `long_pipeline.py:858,865`; plan C3 |

| T-09 | ElevenLabs `POST /v1/text-to-speech/{voice_id}/with-timestamps` exists; auth `xi-api-key`; returns `alignment` and `normalized_alignment` with character-level start/end times; free tier cannot use library voices via the API | Vendor docs | **Verified (vendor doc)** | elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps; .../authentication; .../eleven-creative/quickstart |
| T-10 | KIE `bytedance/seedance-2-mini`: duration 4-15 s or -1, 480p/720p, seven aspects, `generate_audio` default true, ≤9 image refs, ≤3 video refs (combined ≤15 s), uploads deleted after 24 h, optional callback; price is "from $0.012/s", not a flat quote | Provider docs | **Verified (docs); price not a quote** | docs.kie.ai/market/bytedance/seedance-2-mini; kie.ai/pricing; docs.kie.ai/file-upload-api/quickstart |
| T-11 | n8n pinning: tag the Docker image; per-workflow node version is `typeVersion`; HTTP Request credentials use `authentication: headerAuth` with `credentials.httpHeaderAuth` = credential name | Vendor docs | **Verified (vendor doc)** | docs.n8n.io/deploy/host-n8n/install-options/install-with-docker; .../build-your-node/reference/versioning; .../manage-workflows |
| T-12 | FFmpeg 8.1.1 options confirmed for `silencedetect` (noise/duration), `blackdetect` (d/pic_th/pix_th), `freezedetect` (n/d), `loudnorm` (I/TP/LRA/measured_*/print_format), `trim`/`atrim` + `setpts`/`asetpts`, `concat` (n/v/a); changelog shows no removal for these | Pinned source `doc/filters.texi` at n8.1.1 | **Verified (source); two-pass command inferred** | raw.githubusercontent.com/FFmpeg/FFmpeg/n8.1.1/doc/filters.texi; .../Changelog |
| T-13 | YouTube Shorts ≤3 min and AI disclosure required for realistic synthetic content; TikTok Content Posting API up to 10 min, 360-4096 px, 23-60 fps, AI disclosure required | Platform help pages | **Verified (vendor docs); TikTok organic specs blocked** | support.google.com/youtube/answer/10059070; .../14328491; developers.tiktok.com/doc/content-posting-api-media-transfer-guide; seller-us.tiktok.com/university/essay?knowledge_id=491489038501663 |

| T-14 | three 0.187.0 is MIT, current on npm, no published security advisories | Vendor registry/repo | **Verified** | registry.npmjs.org/three/latest; github.com/mrdoob/three.js/security/advisories |
| T-15 | gsap 3.15 uses the standard no-charge license, not an OSI license; 3.15.1 is current | Vendor license page | **Verified** | gsap.com/standard-license |
| T-16 | hyperframes 0.10.36 is Apache-2.0 (HeyGen); 0.10.40 current; headless render has open issues (#9774, #9508) | Repo license + issue tracker | **Verified** | github.com/heygen-com/hyperframes/blob/main/LICENSE; .../issues |
| T-17 | FFmpeg core is LGPL-2.1-or-later, but the gyan full build is GPLv3; 8.1.1 predates fixes for CVE-2026-8461 and CVE-2026-30999 (8.1.2+); 8.1.4 is current in branch | Vendor legal/security pages | **Verified** | ffmpeg.org/legal.html; gyan.dev/ffmpeg/builds; ffmpeg.org/security.html |
| T-18 | axum 0.8.9 and tokio 1.54.1 are MIT; 1.54.1 is the first patched release for RUSTSEC-2026-0384 | crates.io + RustSec | **Verified** | crates.io/crates/axum; crates.io/crates/tokio; rustsec.org/advisories/RUSTSEC-2026-0384.html |
| T-19 | n8n stable is 3.5.6; 3.5.6 patches GHSA-crff-57pm-j5ph (High) and GHSA-892g-7hjg-m9qv; license is Sustainable Use (non-OSI) | Vendor release/security pages | **Verified** | github.com/n8n-io/n8n/releases; .../security/advisories/GHSA-crff-57pm-j5ph; .../blob/master/LICENSE.md |
| T-20 | Brightbean publishes API docs, Bearer auth, 120 writes/300 reads per minute, and public pricing; Higgsfield uses key/secret auth, concurrency limits are account-gated, and model rates are approximate | Vendor docs/OpenAPI | **Verified (docs); rate numbers partly account-gated** | api-platform.brightbean.xyz/api/v1/openapi.json; brightbean.xyz/pricing; docs.higgsfield.ai/docs/authentication; .../docs/concepts/rate-limits |

Blocked on 2026-12-12 (must not be treated as facts): KIE's exact seedance-2-mini credit
price and flat rate (only "from" pricing published); TikTok organic upload duration/aspect
and landscape long-form rules (official pages geo-blocked); FFmpeg official two-pass
loudnorm command (fields documented, command inferred); an n8n instance-wide node-version
pin (none documented). The repo's 57-credit/$0.285 figure remains an observed receipt, not
a current quote.

Additional blocked items (2026-12-13): Playwright's exact installed version (not in any
manifest); Higgsfield numeric concurrency/queue limits (Console-only); Brightbean and
Higgsfield security advisory lists (none public).

## E. Rules for future entries

- Every decision-relevant claim records: exact source, capture date, evidence type, model id,
  mode, plan tier, and whether it was observed or vendor-reported.
- Provider specifications and empirical results are separate columns, never merged.
- A number nobody reproduced is labelled "reported", never "verified".
- Blocked claims stay blocked; they are not filled with estimates.
