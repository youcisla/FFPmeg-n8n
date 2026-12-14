# External tool and version assessment — 2026-12-14

Read-only research run by four independent workers on 2026-12-14 (UTC). Nothing here was
installed, compiled or executed; verdicts are paper assessments with the next step named.
Sources are GitHub API metadata, raw READMEs, npm registry and the HyperFrames changelog.

## Render engine versions (workstream E)

| Component | Pinned here | Latest on 2026-12-14 | Verdict |
|---|---|---|---|
| HyperFrames (npm) | 0.10.36 | 0.10.44 (published 2026-12-14T15:41Z; 8 stable releases since, 0.10.37–0.10.44) | **Stay on 0.10.36** for this sprint; test 0.10.44 in an isolated non-paid render before changing the pin |
| Three.js (vendored) | r187 | r187 (released 2026-10-30) | Already latest; no change |

Changelog lines relevant to us (verbatim from release notes): 0.10.42 `Engine: Collapse
per-frame CDP evaluate round-trips in frame prep` and `Batch video visibility, frame
injection, and GPU reseek`; 0.10.43 `Core: Stop clip manifest times from inheriting the
GSAP global clock offset`; 0.10.44 `CLI: A capture retries once when Windows refuses the
local page's socket`; 0.10.41 `Producer: Launch parallel capture workers concurrently
after calibration`; 0.10.40 `Engine: Encode standard quality x264 with the faster preset`.
No entries for WebGL/Three.js, captions/burn or memory were found. Eight releases in three
days touch capture paths with no determinism or caption-burn fix; upgrading mid-sprint
would invalidate our frame hashes without a measured benefit.

Observation from this session (not a benchmark): the 0.10.36 Windows capture logged
`Timed out closing browser; forcing browser process shutdown` on several workers and the
same 1336-1372-frame build took ~25 s/shot under light load and ~2-4 min/shot while the
user's own Chrome ran 38 processes. Upgrading for the 0.10.44 Windows socket retry is the
obvious first experiment next sprint.

## cpp-motion-guide (workstream F)

Repo `https://github.com/cth9191/cpp-motion-guide`, default branch `main` at
`59217c675c8528a8ebcd5c2c71b4d9f5f5cad00d` (created 2026-12-13, 8 commits, 97 stars).
MIT ("Copyright 2026 Chase AI"). C++17 + D3D11 (`engine/renderer.cpp` builds `Guide.dll`,
each `films/*/film.cpp` builds an exe); MSVC + Windows SDK + ffmpeg CLI; no CMake, no
third-party C++ deps, no configure-time downloads, no telemetry. Output is grey-box motion
reference only (passes guide/wire/clean/depth/ids, flat triangles, one sun, primitive
box/tube/ball/quad/tri), hardcoded 1920x1080, raw RGB24 piped to FFmpeg. No rigged
characters, textures, portrait mode or Windows CI (`tests/starter.py` is end-to-end).

**Verdict: EXPERIMENT (bounded).** Not adopted. Next step if a preview speedup is wanted:
pin the SHA, patch the hardcoded 1920x1080 to 1080x1920, run `tests/starter.py` and a
9-shot portrait comparison against Three.js on the same spec. Risk: one-day-old single-
author repo, no Windows CI, grey-box quality only — it cannot replace HyperFrames for
delivery.

## Video-production repos (workstream G)

| Repo | Commit (main) | License | What to take | Verdict |
|---|---|---|---|---|
| random00000000/makevideo | `a3a21b3af01cd14b2578d780892c6cf6f00ac23e` | MIT | `src/render.js` `planFrames()` marks only event-window frames live, emits holds once and repeats them in FFmpeg via `loop`; `src/sync.js` character-weighted word times + script-token matching; `src/tts.js` hashes TTS cache | **ADAPT** the frame-hold planner idea for static holds in future episodes |
| vincentsch/explainroo | `5dbd3af80c278d3646afd0da0a4e524032cf52d8` | MIT | `src/video-check.js`/`src/qa.js` verify any MP4 (black/frozen, silence, LUFS/true peak, small text, Whisper-heard words); `src/align.js` | **ADAPT** QA ideas; overlaps our `media_gate.py` + `shortfilm_post align` so no code imported |
| akachandan1/video-studio | `6d5cb6bf69669d1af05d9792ba978c2456104a0f` | MIT | `.claude/skills/caption-video/kit/caption.py` word-timed caption style catalog for HyperFrames | **ADAPT** (later): same HyperFrames stack, caption kit directly reusable |
| Saggyishere/video-pipeline | `a923cc1bfdd7187bd53dc61ce17bd7758ce91683` | MIT | `caption_layout.py` predicts libass glyph layout to split cues and reserve a safe area; `orchestrator.py` fail-closed QC + `exports/failed_qc/`; `redaction.py` strips key patterns from logs | **ADAPT**: our 30-char refit is an approximation of the same idea; redaction idea noted for log handling |
| chaitanya07422/local-ai-video-studio | `29184991a39a05f9990afebf53d992cc81c00e37` | **none** (README: private/personal) | Reconcile ghost queued jobs idea only | **REJECT** (no license, OpenAI dependency, Remotion) |
| 0xAkashic/zack-d-films-skill | `78d68a05a3159f4d1bbb8daeb3313c5a7e24d496` | MIT | `05_gate_stills.py` renders key-frame gate stills + `gate_report.json` before full render; `magenta_scan.py` flags unpacked-texture frames | **ADAPT**: gate stills before full render is the practice this run used (per-shot contact sheets) |

Not adopted from any of these: no new dependency was installed for the pipeline itself
(Kokoro and the venv were added the day before for narration). Risk noted for all: none of
the five repos was cloned or executed, so licence text and code behaviour were read via
API/raw files only.

## Security and supply chain

- No `curl | bash`, vendored binary or telemetry was found in cpp-motion-guide's build or
  runtime scripts from the files read.
- `local-ai-video-studio` is unlicensed and pulls a paid OpenAI API; keep out.
- makevideo downloads Wikimedia images and HuggingFace Piper voices at run time; nothing
  copied from it would be executed unchanged.
