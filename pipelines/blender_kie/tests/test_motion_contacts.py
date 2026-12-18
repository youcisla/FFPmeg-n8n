"""CU05: deterministic optional character contacts, schedules and gait helpers."""

import copy
import math
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import asset_compiler  # noqa: E402
import cinematic_ir  # noqa: E402


def contact(kind="sole", bone="Bip01 L Foot", start=0, end=24,
            target=(0.0, 0.0, 0.0), offset=None):
    if offset is None:
        offset = {"pos": [0.0, 0.0, 0.0], "quat": [0.0, 0.0, 0.0, 1.0]}
    return {"kind": kind, "bone": bone, "start": start, "end": end,
            "target": list(target) if isinstance(target, (list, tuple)) else target,
            "offset": offset}


def contact_shot(contacts=None, schedule=None):
    character = {
        "id": "inv", "asset": "investigator", "pos": [0, 0, 0],
        "clips": [{"clip": "idle_breathe", "start": 0}],
    }
    if contacts is not None:
        character["contacts"] = contacts
    if schedule is not None:
        character["schedule"] = schedule
    return {
        "shot_id": "k01", "env": "chapter_11", "beat": "b01", "start": 0, "end": 48,
        "palette": {"ground": "#10151c", "subject": "#e4e8ec", "accent": "#57d08a"},
        "fov": 50, "camera_path": "keys",
        "camera": [{"f": 0, "pos": [2.9, 1.85, 4.3], "tgt": [0, 1.25, 0]},
                   {"f": 47, "pos": [1.6, 1.5, 2.5], "tgt": [0, 1.2, -0.1]}],
        "asset_scene": {
            "environment": "chapter_11", "lighting": "office_cool",
            "props": [{"id": "paper", "asset": "clipboard", "pos": [0.2, 0.79, -0.4]}],
            "characters": [character],
        },
    }


class ContactValidationTests(unittest.TestCase):
    def test_optional_contact_fields_and_schedule_validate_and_resolve(self):
        contacts = [
            contact("sole", "Bip01 L Foot", 0, 24),
            contact("grip", "Bip01 R Hand", 24, 40, target="paper",
                    offset=[0.01, 0.02, 0.0, 0.0, 0.0, 0.0, 1.0]),
            contact("reach", "Bip01 L Hand", 40, 48, target=(0.1, 1.0, -0.2),
                    offset={"pos": [0, 0, 0.02], "quat": [1.0, 0.0, 0.0, 0.0]}),
        ]
        shot = contact_shot(contacts, schedule={"blendFrames": 6})
        cinematic_ir.validate_asset_scene(shot["asset_scene"])
        resolved, _used = asset_compiler.resolve_scene(shot)
        char = resolved["characters"][0]
        self.assertEqual(char["schedule"]["blendFrames"], 6)
        self.assertEqual(len(char["contacts"]), 3)
        self.assertEqual(char["contacts"][0]["offset"]["quat"], [0.0, 0.0, 0.0, 1.0])
        self.assertEqual(char["contacts"][1]["target"], "paper")
        self.assertEqual(char["contacts"][1]["offset"]["pos"], [0.01, 0.02, 0.0])

    def test_schedule_default_and_runtime_blend_default(self):
        shot = contact_shot([contact()])
        resolved, _used = asset_compiler.resolve_scene(shot)
        self.assertNotIn("schedule", resolved["characters"][0])
        explicit = contact_shot([contact()], schedule={})
        resolved, _used = asset_compiler.resolve_scene(explicit)
        self.assertEqual(resolved["characters"][0]["schedule"]["blendFrames"], 0)
        source = (HERE / "asset_runtime.js").read_text(encoding="utf8")
        self.assertIn("blendFrames === undefined || blendFrames === null ? 6 : blendFrames", source)

    def test_invalid_contacts_fail_validation(self):
        bad_offsets = (
            contact(offset={"pos": [0, 0, 0], "quat": [0, 0, 0, 2]}),
            contact(offset={"pos": [float("nan"), 0, 0], "quat": [0, 0, 0, 1]}),
            contact(offset=[0, 0, 0, 0, 0, 1]),
        )
        for item in bad_offsets:
            shot = contact_shot([item])
            with self.assertRaises(ValueError):
                cinematic_ir.validate_asset_scene(shot["asset_scene"])
        for bad in (
            contact(kind="dance"),
            contact(start=10, end=10),
            contact(start=20, end=10),
            contact(bone="${process.exit()}"),
            contact(target="undefined_prop"),
            contact(target=[float("inf"), 0, 0]),
        ):
            shot = contact_shot([bad])
            with self.assertRaises(ValueError):
                cinematic_ir.validate_asset_scene(shot["asset_scene"])
        for bad_schedule in ({"blendFrames": 13}, {"blendFrames": -1},
                             {"blendFrames": True}, {"bogus": 1}):
            shot = contact_shot([contact()], schedule=bad_schedule)
            with self.assertRaises(ValueError):
                cinematic_ir.validate_asset_scene(shot["asset_scene"])

    def test_overlapping_contradictory_locks_are_rejected(self):
        first = contact("sole", "Bip01 L Foot", 0, 24, target=(0, 0, 0))
        second = contact("sole", "Bip01 L Foot", 12, 30, target=(0.1, 0, 0))
        shot = contact_shot([first, second])
        with self.assertRaisesRegex(ValueError, "contradictory lock"):
            cinematic_ir.validate_asset_scene(shot["asset_scene"])
        identical = contact("sole", "Bip01 L Foot", 12, 30, target=(0, 0, 0))
        shot = contact_shot([first, identical])
        cinematic_ir.validate_asset_scene(shot["asset_scene"])

    def test_missing_bone_is_rejected_by_resolver(self):
        shot = contact_shot([contact(bone="Bip01 Missing")])
        cinematic_ir.validate_asset_scene(shot["asset_scene"])
        with self.assertRaisesRegex(ValueError, "missing from character"):
            asset_compiler.resolve_scene(shot)

    def test_schema_contains_optional_contact_contract(self):
        import json
        schema = json.loads((HERE / "cinematic.schema.json").read_text(encoding="utf8"))
        asset_scene = schema["properties"]["shots"]["items"]["properties"]["asset_scene"]
        character = asset_scene["properties"]["characters"]["items"]["properties"]
        self.assertIn("contacts", character)
        self.assertIn("schedule", character)
        self.assertEqual(character["schedule"]["properties"]["blendFrames"]["maximum"], 12)
        contact_props = character["contacts"]["items"]["properties"]
        self.assertEqual(set(contact_props["kind"]["enum"]), {"sole", "grip", "reach"})


class GaitAndContactMathTests(unittest.TestCase):
    def test_reverse_and_random_seeks_agree_to_one_millimetre(self):
        anchor = (0.0, 0.0, 0.0)
        frames = [0, 1, 6, 12, 23, 24, 31, 47]
        forward = {f: asset_compiler.bounded_pelvis_correction(
            anchor, (0.002 * math.sin(f), 0.001 * math.cos(f), 0.0)) for f in frames}
        backward = {f: asset_compiler.bounded_pelvis_correction(
            anchor, (0.002 * math.sin(f), 0.001 * math.cos(f), 0.0))
            for f in reversed(frames)}
        random_order = {f: asset_compiler.bounded_pelvis_correction(
            anchor, (0.002 * math.sin(f), 0.001 * math.cos(f), 0.0))
            for f in [24, 0, 47, 6, 31, 1, 23, 12]}
        for f in frames:
            a, b, c = forward[f]["position"], backward[f]["position"], random_order[f]["position"]
            self.assertLess(math.dist(a, b), 0.001)
            self.assertLess(math.dist(a, c), 0.001)
            self.assertTrue(forward[f]["reachable"])

    def test_runtime_restores_base_state_and_uses_explicit_blended_actions(self):
        source = (HERE / "asset_runtime.js").read_text(encoding="utf8")
        for snippet in (
            "rec.group.position.copy(rec.basePos)",
            "for (const [bone, transform] of rec.baseBoneTransforms)",
            "rec.wrapper.position.copy(rec.basePos);\n      rec.wrapper.quaternion.copy(rec.baseQuat);\n      rec.wrapper.rotation.set(rec.baseRot.x, rec.baseRot.y, rec.baseRot.z);\n      const m = rec.motion;\n      if (!m) return;",
            "baseQuat: wrapper.quaternion.clone()",
            "cg.animations[0].clone()",
            "const entry = { action, clip, sched };",
            "act.setEffectiveWeight(sample.weight)",
            "rec.mixer.update(0)",
            "rec.obj.updateMatrixWorld(true)",
            "motionSample(schedulePayload, blendSetting, frame, FPS)",
            "smooth01((frame - newest.start)",
            "twoLinkAngles",
            "solveLimb(upper, lower, bone, desired",
            "contact.kind === \"grip\"",
            "unreachable contact beyond link sum",
            "stats.errors.push(message)",
            "25 * Math.PI / 180",
            "15 * Math.PI / 180",
            "boundedCorrection(",
        ):
            self.assertIn(snippet, source)

    def test_runtime_pure_helpers_match_seeks_and_negative_contacts(self):
        import json
        import shutil
        import subprocess
        node = shutil.which("node")
        if not node:
            self.skipTest("node unavailable")
        source = (HERE / "asset_runtime.js").read_text(encoding="utf8")
        prefix = source.split("(async function assetMain()")[0]
        script = prefix + """
const schedules = [{start:0, loop:true, speed:1, duration:1.0},
                   {start:12, loop:false, speed:1, duration:0.5}];
const frames = [0, 1, 6, 12, 15, 18, 23, 24, 30, 47, 48];
const byFrame = (order) => Object.fromEntries(order.map((f) =>
  [String(f), motionSample(schedules, undefined, f, 24)]));
const forward = byFrame(frames);
const backward = byFrame(frames.slice().reverse());
const random = byFrame([24, 0, 48, 6, 30, 1, 47, 12, 23, 18, 15]);
const compare = (a, b) => Math.max(...Object.keys(a).flatMap((f) =>
  a[f].map((item, index) => Math.abs(item.local - b[f][index].local)
    + Math.abs(item.weight - b[f][index].weight))));
const slide = boundedCorrection([0.10, 0, 0], [0, 0, 0]);
const still = boundedCorrection([0.004, 0, 0], [0, 0, 0]);
const link = twoLinkAngles(1.5, 0.3, 0.3);
console.log(JSON.stringify({
  forwardBackward: compare(forward, backward),
  forwardRandom: compare(forward, random),
  loopSeam: Math.abs(forward["0"][0].local - forward["24"][0].local),
  repeat: compare(byFrame([12]), byFrame([12])),
  sumMid: motionSample(schedules, undefined, 15, 24).reduce((a, x) => a + x.weight, 0),
  blendMid: motionSample(schedules, undefined, 15, 24).map((x) => x.weight),
  slide, still, link,
}));
"""
        result = subprocess.run([node, "-e", script], capture_output=True, text=True, check=True)
        data = json.loads(result.stdout.strip().splitlines()[-1])
        self.assertLess(data["forwardBackward"], 1e-12)
        self.assertLess(data["forwardRandom"], 1e-12)
        self.assertLess(data["loopSeam"], 1e-12)
        self.assertLess(data["repeat"], 1e-12)
        self.assertAlmostEqual(data["sumMid"], 1.0, places=9)
        self.assertAlmostEqual(data["blendMid"][0], 0.5, places=9)
        self.assertAlmostEqual(data["blendMid"][1], 0.5, places=9)
        self.assertFalse(data["slide"]["reachable"])
        self.assertAlmostEqual(data["slide"]["residual"], 0.07, places=9)
        self.assertTrue(data["still"]["reachable"])
        self.assertLessEqual(data["link"]["distance"], 0.6)

    def test_ten_centimetre_slide_and_unreachable_contacts_fail(self):
        slid = asset_compiler.bounded_pelvis_correction((0.0, 0.0, 0.0), (0.10, 0.0, 0.0))
        self.assertFalse(slid["reachable"])
        self.assertAlmostEqual(math.dist(slid["correction"], (0, 0, 0)), 0.03, places=6)
        self.assertAlmostEqual(slid["residual_m"], 0.07, places=6)
        still = asset_compiler.bounded_pelvis_correction((0.0, 0.0, 0.0), (0.004, 0.0, 0.0))
        self.assertTrue(still["reachable"])
        self.assertLess(still["residual_m"], 0.001)
        with self.assertRaisesRegex(ValueError, "unreachable contact"):
            asset_compiler.solve_two_link((0.0, 1.0, 0.0), (0.0, 1.0, 1.5),
                                          0.30, 0.30, pole=(0.0, 0.0, 1.0))
        clamped = asset_compiler.solve_two_link(
            (0.0, 1.0, 0.0), (0.0, 1.0, 1.5), 0.30, 0.30,
            pole=(0.0, 0.0, 1.0), strict=False)
        self.assertFalse(clamped["reachable"])
        self.assertLessEqual(math.dist(clamped["end"], (0.0, 1.0, 0.0)), 0.60)
        reachable = asset_compiler.solve_two_link(
            (0.0, 1.0, 0.0), (0.0, 1.0, 0.4), 0.30, 0.30, pole=(0.0, 0.0, 1.0))
        self.assertTrue(reachable["reachable"])
        self.assertAlmostEqual(math.dist(reachable["joint"], (0, 1, 0)), 0.30, places=6)
        self.assertAlmostEqual(math.dist(reachable["end"], reachable["joint"]), 0.30, places=6)

    def test_zero_stride_and_out_of_range_clip_speed_fail(self):
        self.assertAlmostEqual(asset_compiler.gait_clip_speed(1.4, 1.4, 1.0), 1.0)
        for args in ((1.4, 0.0, 1.0), (1.4, 1.4, 0.0), (3.0, 1.0, 1.0),
                     (0.1, 1.0, 1.0), (float("nan"), 1.0, 1.0)):
            with self.assertRaises(ValueError):
                asset_compiler.gait_clip_speed(*args)


if __name__ == "__main__":
    unittest.main()
