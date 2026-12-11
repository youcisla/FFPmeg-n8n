"""Previz backend capability checks and the six-shot fixture (P2-4, P2-5)."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import cinematic_ir  # noqa: E402
import previz_backends  # noqa: E402
import scene_builder  # noqa: E402

SIX = ROOT / "series" / "business-collapse-short-001" / "cinematic.ir.json"


class BackendTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ir = cinematic_ir.load(SIX)

    def test_motion_detection(self):
        moving = scene_builder.build_shot(self.ir, "b01")
        still_ir = json.loads(json.dumps(self.ir))
        for shot in still_ir["shots"]:
            shot["camera"]["path"] = "static"
            shot.pop("actions", None)
            shot.pop("transforms", None)
        still = scene_builder.build_shot(still_ir, "b01")
        self.assertTrue(previz_backends.motion_required(moving))
        self.assertFalse(previz_backends.motion_required(still))

    def test_sculta_and_forma_refuse_motion(self):
        moving = scene_builder.build_shot(self.ir, "b01")
        for name in ("sculta", "forma"):
            with self.assertRaises(previz_backends.BackendError):
                previz_backends.choose(name, moving)
        self.assertTrue(previz_backends.choose("blender", moving)["motion"])
        with self.assertRaises(previz_backends.BackendError):
            previz_backends.choose("unknown", moving)

    def test_render_plan(self):
        moving = scene_builder.build_shot(self.ir, "b01")
        plan = previz_backends.render_plan(moving, "blender")
        self.assertFalse(plan["still_only"])
        self.assertIn("cam.keyframe_insert", plan["source"])
        still_ir = json.loads(json.dumps(self.ir))
        still_ir["shots"][0]["camera"]["path"] = "static"
        still_ir["shots"][0].pop("actions", None)
        still_ir["shots"][0].pop("transforms", None)
        still = scene_builder.build_shot(still_ir, "b01")
        plan = previz_backends.render_plan(still, "sculta")
        self.assertTrue(plan["still_only"])
        self.assertIsNone(plan["source"])
        with self.assertRaises(previz_backends.BackendError):
            previz_backends.render_plan(moving, "sculta")

    def test_all_six_shots_build_distinct_scenes(self):
        signatures = set()
        for shot in self.ir["shots"]:
            scene = scene_builder.build_shot(self.ir, shot["id"])
            source = scene_builder.bpy_source(scene)
            for text in (shot.get("prompt", ""), shot.get("action_text", "")):
                if text:
                    self.assertNotIn(text, source)
            signatures.add((
                scene["environment"]["kind"],
                scene["camera"]["path"],
                tuple((obj["id"], tuple(obj["position"])) for obj in scene["objects"]),
                tuple(keyframe["position"][0]
                      for keyframe in scene["camera"]["keyframes"]
                      if keyframe["position"]),
            ))
        self.assertEqual(len(signatures), len(self.ir["shots"]))


if __name__ == "__main__":
    unittest.main()
