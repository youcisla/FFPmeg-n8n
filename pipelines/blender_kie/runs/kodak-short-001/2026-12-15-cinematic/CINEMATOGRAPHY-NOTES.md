# Cinematography notes — kodak-short-001 / 2026-12-15-cinematic

Source assets run: `../2026-12-15-assets` (metadata copied unchanged). Only `episode.json`
shots k01, k03, k08 and `fov`/`camera`/`asset_scene` were changed; the other 7 shots are
byte-for-byte from the source episode. Validated against current prefabs; no render run.

## k01 — cam_lab_1975 (f0–206, 8.58 s, fov 36)
- Camera keys: f0 product insert on `camera_prop` from front-left (dist ~1.2 m, warm desk
  lamp behind rim-lights the body, notepad/binder foreground separation); f64 dolly pull-back
  reveals investigator at desk right-third; f112 settle two-shot; f160–206 push to waist-up
  on investigator for "In 2012, Kodak filed for bankruptcy."
- Action (word sync): idle_breathe f0; present_right f52 ("Kodak engineer" f46–54, gesture
  aimed at camera_prop); talk_neutral f100 ("In 2012" f113–137); talk_relaxed f149 ("Kodak
  filed..." f149–188). Head tracks `camera_prop` weight 0.5. Investigator moved to
  [0.72, 0, -0.28] rot -35° to face desk/prop and sit inside two-shot frame.

## k03 — film_factory (f323–482, 159 f, fov 48)
- Camera keys: f0 low-angle wide (y 0.78, z 7.6, tilted up to y 2.05) holding crane (y 4.2)
  and facade/label depth; f46–100 push-in and slight left track toward left drill press &
  workers ("factories" f20–33, "pensions" f42–50, "research" f61–71); f159 settle medium on
  workers with foreground walker crossing.
- Action: worker_a at left drill press (work_table f0 → work_mid f60); worker_b at right
  drill press (work_mid f0 → work_table f64); foreground walker crosses left→right on
  in_place walk + linear move at z≈0.55; walker_b crosses right→left at z≈0.15 with
  walk_slow; added scene prop `rolling_cart` (asset tool_cart) sliding right→left across
  midground z -0.30 f15–150 smooth.

## k08 — chapter_11 (f995–1157, 162 f, fov 40)
- Camera keys: f0 medium/three-quarter on standing investigator at [0.36, 0, -1.02] rot 20°
  looking toward laptop; f42 slight push; f84 push/pan right toward executive & laptop as
  "operations burned" lands (f75–99); f162 settle on executive with investigator shoulder
  as foreground frame-left and laptop/desk in lower foreground.
- Action (word sync): investigator idle_breathe f0 → talk_neutral f5 ("It was not enough")
  → present_left f40 ("In 2011") → talk_assured f75 ("operations burned"); executive
  sit_idle f0 → sit_think f44 → check_documents f99 ("nine hundred ninety-eight million
  dollars" f99–139); analyst sit_think f0 → sit_idle f42 → sit_look_around f99, head
  toward investigator. Look_at: investigator→laptop 0.55, executive→laptop 0.4,
  analyst→investigator 0.35.

## Assumed anchor/pose risks
- Camera prop lens orientation inferred from prefab rot [0,-18,0]; insert assumes lens faces
  roughly +z. If it faces -z, move f0 camera behind desk.
- Clip root motion/poses assumed consistent with prior source episode usage; `present_left`
  assumed to gesture toward screen-right/laptop, and `check_documents` while seated assumed
  not to stand the executive up (existing seated clips: sit_idle/sit_think).
- Investigator staged at [0.36,0,-1.02] may stand near center-right chair; check overlap in
  a preview render. `rolling_cart` path z -0.30 assumed clear of prefab barrels/crates.
- No rendered frames were produced; framing checks are geometric estimates only.
