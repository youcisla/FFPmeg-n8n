# Review record — kodak-short-001 asset-driven master (2026-12-15)

## Editorial / narration status

Narration, script beats, claims (c01-c10), timing and captions are unchanged from
the accepted 2026-12-14-local Kodak run (`narration.wav` SHA-256 identical:
`576f76be...916d`). The earlier editorial review of those words carried over
unchanged; no new spoken claims were introduced. This re-render replaces the
picture with realistic assets, adds honest on-screen "RECONSTRUCTION" labels to
all illustrative scenes (k01-k10), and uses a period CC0 antique bellows camera
for 1888 (k02).

## Independent visual review (fresh-context reviewer, read-only)

### Round 1 — REVISE

Benchmark k01/k03/k08 show clear gains over the primitive baseline; recognisable
props, lighting/exposure, consistent investigator identity (dark hair, thin
glasses, dark suit, red tie), legible captions. Defects found:

1. **k09, 0.9-2.2 s — major**: left man bent stiffly ~90 degrees at the waist;
   read as an awkward bow, not a hand-out/hand-in; desk empty.
2. **k07, all timestamps — major**: label read only "PATENTS · LICENSING"; no
   "RECONSTRUCTION" qualifier, unlike every other scene.
3. **k02, 0.4-0.6 s — major**: "1888 · STORE COUNTER RECONSTRUCTION" clipped at
   left edge during the pan; counter cameras looked 1930s-50s, anachronistic for
   1888.
4. **k07, 1.5 s — minor**: mid-pan mostly cabinet/wall; investigator clipped at
   right; "PATENT OPTICS" permanently occluded by cabinet, "COLOR CHEMISTRY"
   clipped by shelf.
5. **k03/k04 workers — minor**: faces rendered as solid black under hard hats.
6. **k05, 1.5-3.5 s — minor**: sub-label clipped at right frame edge.
7. **k08, 3.5 s — minor**: pointing arm held rigid and horizontal; seated woman
   half-cropped at 5.5 s; investigator tight against chair back.
8. **k09, 0.9-1.2 s — minor**: "525M" board ran off left frame edge.

### Repairs applied and re-rendered

- k09: removed `hand_out`/`hand_in`; upright `talk_neutral`/`talk_neutral_2`
  negotiation gestures; actors moved inward (±0.95 m); 525M/2013 boards moved
  inward and reduced to fit the opening frame; chairs moved outward.
- k07: added "RECONSTRUCTION" sub-label; repositioned cabinet/shelves/drawer and
  reflowed the six patent placards so none are occluded; investigator moved
  slightly inward.
- k02: replaced modern-looking cameras with CC0 Khronos `AntiqueCamera` (UX3D
  bellows camera on tripod, provenance recorded); three-line label
  "1888 / STORE COUNTER / RECONSTRUCTION" sized to stay whole through the pan;
  removed modern binder/extra camera props.
- k03/k04: worker character rebuilt from Rocketbox `Construction_Male_02`
  (visible human face, blue coveralls, white hard hat); `worker` provenance
  updated in `assets/library.json` / `PROVENANCE.md`.
- k05: wall labels shifted left to stay inside the orbit framing.
- k08: gesture switches from `present_right` to `talk_neutral` at frame 62;
  seated analyst/executive moved slightly inward.
- All seven affected shots re-rendered at 1080x1920 delivery, master reassembled,
  `media_quality_report.json` regenerated, comparison clips/sheets and all
  contact sheets regenerated.

### Round 2 — PASS

Re-review confirmed all seven previously flagged defects fixed in fresh frames
from `final_captioned.mp4` and updated comparison sheets. Remaining minor
defects noted:

1. k05, 1.5-3.5 s — sub-label partly occluded by white shelf (only
   "RECONSTRUCTION" reads clearly).
2. k07, 1.5-3.0 s — pan clips title text at right edge; at 5.0 s right-most
   posters cropped by shelf.
3. k02, ~0.5 s — label box touches left frame edge; text intact.

Reviewer skipped live motion playback, full-resolution caption audit on all
1466 frames and a separate k04 worker frame check (same rebuilt worker shown in
k03); residual risk is gesture interpolation and foot contact in motion.

## Independent technical audit (fresh-context release-reviewer, read-only)

### Round 1 — REVISE (data artifacts only; delivery checks passed)

Audit passed masters/decode/timeline/narration identity, library provenance and
checksums, prefab/scene validation, no-network render path, unchanged prior run,
and targeted tests. Two defects raised:

1. `benchmark/asset_render_timings.json` had `hyperframes_rendered_seconds: null`
   for minute-prefixed renders because `asset_compiler.py` parsed only `Ns`, while
   `benchmark_report.json` used log values.
2. `episode.json` `run_id` still read `2026-12-14-local`.

### Round 2 — PASS

Minute-prefixed rendered/capture/setup times are now parsed in
`asset_compiler.py`; state/timings were backfilled from `render_logs/` and
`benchmark_report.json` regenerated from the final repaired renders (k01 74.3 s,
k03 119.6 s / capture 67.1 s, k08 52.2 s; ratios 2.38x, 2.90x, 1.10x recomputed).
`run_id` corrected to `2026-12-15-assets`. Library verified: 99 assets
(54 models incl. `antique_camera`, 4 characters, 38 animations, 3 HDRIs), all
licences/sources/authors/files/sizes/SHA-256 valid, worker derived from
`Construction_Male_02`. Masters: `final.mp4` 43,394,436 bytes SHA-256
`ffa34018...a777`; `final_captioned.mp4` 32,773,326 bytes SHA-256
`73da6a0a...c86a`; 1080x1920, 24 fps, 1466 frames, 61.083 s, clean decode,
manifest hashes match, narration unchanged. Targeted tests OK. Auditor did not
re-run loudness measurement, per-shot frame re-probe of re-rendered k02-k09, or
`resolve_scene` prefab rerun (previously passed; scene count unchanged).

## Final gate and tests

- Media gate: 1080x1920 h264 yuv420p, 1466 frames, 61.083 s, -15.29 LUFS,
  LRA 2.2, true peak -1.44 dBTP, 0 decode errors, 0 black frames, 0 freeze holds,
  12 silence warnings, 15 SRT / 18 burned caption cues.
- Pipeline tests: 457 tests OK (skipped=1); tooling: 93 tests OK (skipped=1).
