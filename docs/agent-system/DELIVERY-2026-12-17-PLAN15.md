# Plan 1.5 delivery record — H/V/R/Q/P/L workstreams (2026-12-17)

Local execution; $0 paid media/cloud/TTS; existing coding inference only. No social publishing,
deployment, credential changes, history rewrite or other-repository write. Existing owner working-tree
deletions (`docs/audit/*`, `docs/jev-video-models-2026-12-04.csv`) and untracked `docs/plans/` were
preserved untouched. All commits pushed only to `github.com/youcisla/FFPmeg-n8n` (main).

Note: the original five async agents failed mid-run during a transient API outage; recovered partial
P work and completed workstreams via bounded retries/local recovery. Q/R/V/L retries succeeded.

## Commits integrated (main)
- `b07a6fe` H harness/prompt/token audit + docs qualification (`docs/agent-system/H-AUDIT-2026-12-16.md`)
- `20c4a65` restore byte-exact model `.gltf` files corrupted by earlier line-ending renormalization commit (52 files; asset tests/full pipeline pass again)
- `00be93f` P latest-only deliverables publisher (`scripts/publish_run.py`), policy (`deliverables/policy.json`), 38 tests, rules/README/AGENTS pointers
- `277f6b6` R `browser_gpu` switch in render/profile + additive test (runtime JS unchanged)
- `567673c` Q independent benchmark QA evidence + receipt (`review_receipt.json`, verdict **revise**) + 4 fixture tests
- `2d5acff` V k03 composition fixes: crane moved clear of title band, walker lane separated from cart (`episode.json`, `asset_prefabs.json`)
- `9a18208` L continuous-learning CLI (`scripts/learning/evolve.py`), `SDK_GATE.md`, `.claude/skills/evolve/SKILL.md`, 21 synthetic tests
- followed by k03 re-render evidence commit on main (this document)

## Workstream results
### H — Claude Code ecosystem
- Applied focused harness/prompt/token simplifications: `AGENTS.md` targeted tests + full suite once before integration; `.claude/skills/implement-task/SKILL.md` removed blanket owner approval/full-baseline-per-task (approval remains for spend/security/destructive/ambiguous decisions); `plan-task` boundary expansion recorded instead of contract-change stop; `.claude/agents/scene-engineer.md` updated to asset-driven runtime with legacy fallback. Unmeasured `effort: high`/`maxTurns: 80` retained; no guards/hooks weakened.
- Official docs: live `llms.txt` 456 lines / 230 links; 24 prioritized pages fetched HTTP 200 cached with hashes in temp (workflows, sub-agents, worktrees, goal, headless, large-codebases, prompt-caching, feature-availability, gateways, hooks, skills, security, cli-reference, etc.). DeepSeek docs fetched: V4.1-Flash-1214 / `deepseek-v4-flash` claim recorded; actual DeepSeek routing and native workflow/goal/agent-team behavior on this gateway **unverified** (CLI observed 2.1.340 vs scheduled 2.1.349; no global update). No paid fallback.
- Earn-your-tokens classification done; 9-run blinded ablation **not run** (blocked/unverified; no manufactured scores). Installed 21 DannyMac skills audited; only 4 focused skills used; no global changes/unreviewed scripts.
### P — latest-only deliverables publisher
- `scripts/publish_run.py`: policy/manifest/receipt schemas, allowlist/excludes, caps (100MB/file decimal, 250MB/series, 500MB total tracked), independent review receipt validation (`ffpmeg.review-receipt/v1`, accepted only, hash-bound), clean-worktree check, traversal/symlink/case-collision rejection, lock, atomic manifest, index snapshot/rollback on precommit failure, index-blob hash verification, secret scan, commit/push guards, `check`/`show`.
- `scripts/tests/test_publish_run.py`: **38 tests OK, 1 skipped** (Windows symlink privilege); fixed Windows CRLF fixtures and case-collision validation order after recovery.
- Migration: **BLOCKED, no manifest fabricated.** Independent Q receipt verdict is `revise` (k03 PASS, k01/k08 character defects), and main working tree contains preserved owner deletions/untracked plans; publisher correctly refuses promotion. Policy ships ready; `show` reports no manifest; old local masters preserved and history retains old blobs.
### Q — independent QA
- Independently inspected actual current benchmark artifacts/frames; full ffmpeg decode all 3 clips: k01 206f, k03 159f, k08 162f, 1080x1920 24fps, zero decode errors.
- Verdict **REVISE** (`benchmark/review_receipt.json`, scope benchmark): k03 PASS; k01/k08 remaining major defects: rigid barrel/plate overcoat with hard clavicle edge/slab shoulders, hair two-tone cap seam, k01 f125 malformed gesture hand. Title clipping fixed k01/k08; k08 analyst/laptop legibility confirmed. Continuous playback/audio sync unverified.
- Added `tests/test_independent_qa_fixtures.py` (4 OK). Report: `benchmark/independent_qa_report.md`.
### V — 3D visual polish
- Fixed k03 crane hook crossing title band (crane pos `[-2.25,4.2,-5.5]`) and separated walker lane from rolling cart (z 0.35→0.95). JSON validated (k03 hash `bd1da681db281094`).
- 540p draft k03 preview rendered and inspected by coordinator: title clear, walker clear of cart, framing acceptable. Final k03 re-rendered 1080x1920 24fps (159 frames) in 150.5s wall; HF 63.1s (setup 8.2, capture 51.9), peak RSS 5993.2 MB / private 4975.5 MB; compare/motion/sheet updated. k01/k08 character defects remain unfixed (Q revise); independent re-review of new k03 **not run**.
### R — renderer performance
- Static inspection: per-frame cost dominated by HyperFrames capture/GPU workers, not JS helpers; no safe measured runtime optimization applied (`asset_runtime.js` unchanged); visual equivalence of candidate JS changes unverified.
- Added `browser_gpu` flag passthrough in `render_shot` + `profile_render.py` (`gpu=0|1`) and additive test; tests asset_compiler 11 OK.
- Measurements: k08 540p draft 8-frame profile wall 229.4s, HF 81.4s/capture 48.8s/setup 16.5s, workers 3, peak RSS 3850.3 MB / private 2868.9 MB — **load-contended** (82.8% host CPU, concurrent agents), not a clean baseline. Accepted k08 tracked run: wall 59.484s, HF 47.4s, RSS 5819.7 MB / private 4896.0 MB. Software (`--no-browser-gpu`) real render untested. No claim of >=20% new renderer speedup this pass.
### L — project-local continuous learning
- `scripts/learning/evolve.py` offline stdlib CLI: qualify/scan/analyze/show/transition; tolerant versioned JSONL fallback; project/worktree isolation + aliases/junction checks; incremental checkpoints/truncation/duplication; budgets (5 sessions/20k tokens/5min/<=5 proposals); pseudonymized refs; protected-scope refusal; lifecycle dedup/rollback conflict; no raw transcripts in tracked files, no network/model calls, no hooks/auto-modification.
- Official Agent SDK local reading gate **FAILED** (no `@anthropic-ai/claude-agent-sdk` global/local, no Python `claude_agent_sdk`; no credentials obtained/packages installed); fallback adapter is only path (`scripts/learning/SDK_GATE.md`).
- `.claude/skills/evolve/SKILL.md` manual workflow. `scripts/tests/test_learning.py`: **21 tests OK**.
- Local retrospective (temp state only): 1 session processed, 7,447 tokens, token cap stop, 5 records, 0 proposals, refusal counters; coverage gaps: most sessions unscanned, budget cut early; no raw content inspected/reported. No reflection/model calls.

## Verification
- Baseline full pipeline after asset byte restore: **458 tests OK (1 skipped)** (393.8s). After R/V/Q/L integration: `test_asset_compiler.py` 11 OK, `test_independent_qa_fixtures.py` 4 OK, `test_learning.py` 21 OK, `test_publish_run.py` 38 OK (1 skipped), `test_git_github_guard.py` 19 OK. Full pipeline suite was not re-run after the final V/L/data-only merges; targeted suites cover the changed code.
- Latest k03 clip matches updated episode/prefabs and validated scene hash `bd1da681db281094`; k01/k08 clips unchanged from prior reviewed run.
- Current working tree owner deletions/`docs/plans/` preserved; no secrets staged; no hooks/settings/history rewritten.

## Character repair and independent round 3 (2026-12-17)
- `build_characters.py`: overcoat profile narrowed/sloped and V/scoop neckline curved into chest (exposes shirt/tie; removes hard horizontal clavicle edge/slab shoulders), buttons on new surface; head material roughness 0.95 + Specular IOR Level 0.05 (removes crown sheen/seam while preserving original dark-brown hair texture; no texture darkening); investigator GLB rebuilt and library manifest updated. k01 gesture sequence now `idle_breathe → present_right → talk_relaxed` (removes f125 claw/fused hand).
- Re-rendered final 1080x1920 24fps: k01 wall 102.707s / HF 54.4s / RSS 6358.7 MB, 206f; k08 wall 54.628s / HF 42.4s / RSS 5677.4 MB, 162f; k03 unchanged 159f. Decode clean; compare clips/sheets/motion strips refreshed.
- Independent fresh reviewer round3: **ACCEPTED** (benchmark scope k01/k03/k08; `benchmark/independent_review_round3.md`; `review_receipt.json` verdict accepted, reviewer independent-review-round3, 30 artifact hashes, `critical_defects: []`). Confirmed: hair seam gone, k01 f125 hand fixed, V neckline/sloped shoulders remove hard clavicle edge/slab shoulders. Minor residuals only: scoop neckline biblike over cylindrical torso, diagonal lapel/shoulder panel seam, jagged lapel notches k08, clipboard placement, k03 crane/title and walker/cart minor overlap, k01 paper slip past fingers. Continuous playback/audio sync/other 7 shots unverified.
- Full pipeline suite after character repair: **463 tests OK (1 skipped)**; `test_asset_compiler.py` 11 OK. Receipt accepted, but publisher promotion still requires clean owner working tree (preserved deletions/untracked plans) and manifest creation; no manifest fabricated.

## Open / blocked
1. Q acceptance for k01/k08 character realism now **ACCEPTED** in independent round3 benchmark scope; no Git promotion manifest created yet (publisher blocked by preserved owner working-tree changes).
2. H 9-replicate blinded ablation and DeepSeek-specific native workflow qualification not run; R clean idle benchmark/software comparison not run; V k03 new clip covered by round3 visual check only, continuous motion unverified; L paid/model reflection and full-history retrospective not run.
3. Minor residual visual polish from round3 remains optional; previous locally preserved masters remain on disk and in git history; source ZIP remains lean.
