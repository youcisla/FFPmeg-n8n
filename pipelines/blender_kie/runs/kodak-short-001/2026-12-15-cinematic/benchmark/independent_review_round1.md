# Independent visual review — round 1 (2026-12-15)

Reviewer: fresh-context visual reviewer subagent, read-only, did not build the artifacts.
Inspected: `compare_k0{1,3,8}_sheet.png`, `motion_k0{1,3,8}.png`, compare clips, 19 extracted
full-resolution frames from `renders/k0{1,3,8}.mp4`, `episode.json`,
`CINEMATOGRAPHY-NOTES.md`. Continuous playback and audio sync were not watched (declared
unverified by reviewer).

## Verdict: REVISE

### k01 — REVISE
- Improved: 3D camera prop insert at f0, PBR lab, warm practical glow, push-in medium.
- BLOCKING: overcoat chest flat black patch / displaced duplicate buttons / lapel
  poke-through (original suit geometry protruding through the coat shell), f60–f195.
- BLOCKING: “1975 · LAB RECONSTRUCTION” title absent in every after frame (present before).
- MAJOR: raised gesture hand collapses into claw/fist (f125); hair two-tone crown seam.
- MINOR: boxy shoulders, flat collar-to-head cutoff.

### k03 — REVISE
- Improved: low-angle crane composition, textured wall, PBR barrels/cart/crates, clearer
  drill-press action and foreground depth.
- MAJOR: foreground walkers overlap/interpenetrate (f25, f55, f90).
- MAJOR: background windows are a grid of flat brick decal squares (factory facade asset).
- MINOR: f0 top black band; title partially occluded/clipped; possible worker/cart overlap.

### k08 — REVISE
- Improved: dark boardroom lighting, wood paneling depth, crisp “2011 LOSS $998M”,
  executive reads well, investigator gesture natural at f140–f160.
- BLOCKING: same overcoat chest artifact on foreground investigator, f0–f160.
- BLOCKING: hair two-tone crown patch f0, f40, f110.
- MAJOR: laptop text clipped at right edge f80/f110; analyst not identifiable in any frame.
- MINOR: executive “check_documents” reads as air-gesturing; investigator head cropped f140–f160.

## Character assessment
Identity cues present (dark hair, thin round wire glasses, dark closed high-collar overcoat,
red tie, pale skin). Realism undermined by coat mesh poke-through, hair seam, boxy torso and
malformed k01 f125 hand; walk cycles look stiff with body intersections.

## Prioritized repairs requested
1. Fix overcoat mesh/UV/z-fighting/buttons (blocks k01 and k08).
2. Fix hair two-tone crown.
3. Restore k01 title visibility.
4. Fix k03 walker paths/collisions and replace tiled wall-window decals.
5. Fix k08 framing for laptop text and analyst visibility; k01 f125 hand pose.

## Repairs applied after round 1
- `build_characters.py`: coat shell profile enlarged to fully enclose the base suit
  (front/back clearance), color matched to suit, buttons placed on the new coat surface;
  head material roughness 0.62→0.88 to reduce crown sheen. Investigator GLB rebuilt.
- `asset_prefabs.json`: k01 label moved into the medium framing; film_factory
  `modular_factory_facade` removed (decal grid) and title shifted lower/left; chapter_11
  title moved/shrunk and clipboard moved near the executive.
- `episode.json`: k03 walker moved to a clear mid-ground lane and second walker converted
  to a background worker (`worker_c`) at the drill press; k08 fov 40→46 with wider/pulled
  back early camera and analyst moved inward with early `sit_look_around`.
- Re-rendered 540p motion previews (inspected), then 1080x1920 delivery clips, sheets,
  strips and comparison clips rebuilt in `benchmark/`.
