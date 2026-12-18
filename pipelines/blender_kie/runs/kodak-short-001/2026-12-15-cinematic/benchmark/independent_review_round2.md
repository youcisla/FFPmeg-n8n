# Independent visual review — round 2 (2026-12-15)

Reviewer: fresh-context visual reviewer subagent, read-only, did not build the artifacts.
Inspected: `compare_k0{1,3,8}_sheet.png`, `motion_k0{1,3,8}.png`, compare clips, extracted
full-resolution frames from `renders/k0{1,3,8}.mp4`, `episode.json`,
`CINEMATOGRAPHY-NOTES.md`. Continuous motion smoothness, audio sync and narration timing were
not verified by the reviewer.

## Verdicts
- k03 — PASS
- k01 — REVISE
- k08 — REVISE

### k01 — REVISE
Confirmed: title “1975 · LAB RECONSTRUCTION” inside frame from f48; suit poke-through gone;
six buttons in two columns; no lapel/chest bleed (f70, f100, f170, f200).
Remaining:
- minor: title slide-in from above clipped f~40–47.
- major: coat reads as rigid chest plate — hard horizontal top edge across clavicles and
  angular shoulder seam (f100, f170, f200).
- major: hair two-tone cap-like seam; face waxy/plastic in close-up f170–f200.
Character notes: glasses, dark hair, overcoat consistent; proportions plausible; feet
grounded in sampled frames; no limb flipping/clipping detected; near-frames show low-detail
waxy skin and low-poly hands.

### k03 — PASS
Confirmed: window-decal facade gone; continuous brick wall f0–f150; walker crosses cleanly
left to right f20–96 without collision; second walker removed; title centered and legible.
Minor: foreground walker overlaps moving rolling cart around f78–90 (reads as occlusion);
crane hook crosses title band at f60/f120/f150.

### k08 — REVISE
Confirmed: analyst visible left f0–55; laptop “2011 LOSS / $998M” fully legible from f82 to
end; title centered from f40.
Remaining:
- major: title clipped at right frame edge f0–28 (“RECONSTRUCTIO” at f0).
- minor: clipboard left of laptop beside investigator hand, not near executive.
- minor: executive two-hand gesture f140–155 stiff, splayed fingers, hands hover.

## Repairs applied after round 2 (final)
- Overcoat profile smoothed into a sloped shoulder/collar (15 rings from neck 1.495 m to
  hem 0.40 m), head roughness 0.88→0.95, investigator GLB rebuilt.
- k01 label moved/shrunk to [0.5, 2.29, -2.88], size [1.15, 0.23] — fully visible and
  unoccluded at probes f38/f42/f64/f180.
- k08 label moved/shrunk to [0.48, 2.28, -2.79], size [1.25, 0.18] — fully inside frame at
  f0 (probe crop) and f20/f100/f150; clipboard moved to [0.62, 0.792, -0.86] (visible near
  stapler/executive side); executive clip sequence changed to sit_idle → sit_think →
  sit_look_around to remove the stiff hover gesture.
- k01/k08 re-rendered at 1080x1920 24 fps; comparison clips/sheets/strips rebuilt.
- Final probe stills inspected by orchestrator; no third independent reviewer pass was run
  (bounded repair loop stopped at two attempts). Remaining reviewer findings are recorded
  here as known limitations: low-poly Rocketbox skin/hands, coat silhouette still stylized,
  crane hook crossing k03 title band, k03 walker/cart occlusion near f78–90.
