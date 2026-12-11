"""IR scene builder and bpy source generation (P2-1..P2-3)."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import scene_builder  # noqa: E402

EXAMPLE = ROOT / "cinematic.example.json"


class SceneBuilderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ir = json.loads(EXAMPLE.read_text(encoding="utf8"))

    def test_two_shots_produce_different_scenes(self):
        first = scene_builder.build_shot(self.ir, "b01")
        second = scene_builder.build_shot(self.ir, "b02")
        self.assertEqual(first["environment"]["kind"], "aisle")
        self.assertEqual(second["environment"]["kind"], "counter")
        self.assertEqual(first["camera"]["path"], "pan")
        self.assertEqual(second["camera"]["path"], "push")
        self.assertNotEqual([obj["id"] for obj in first["objects"]],
                            [obj["id"] for obj in second["objects"]])
        self.assertEqual(len(second["objects"]), 2 * 2 + 1)

    def test_camera_keyframes_cover_the_shot(self):
        scene = scene_builder.build_shot(self.ir, "b02")
        frames = [keyframe["frame"] for keyframe in scene["camera"]["keyframes"]]
        self.assertEqual(frames, [0, 288])
        self.assertEqual(scene["frames"], 288)

    def test_actions_become_non_camera_keyframes(self):
        scene = scene_builder.build_shot(self.ir, "b02")
        channels = {action["channel"] for action in scene["actions"]}
        self.assertEqual(channels, {"rotation", "position"})
        source = scene_builder.bpy_source(scene)
        self.assertIn("data_path='location'", source)
        self.assertIn("data_path='rotation_euler'", source)
        self.assertIn("cam.keyframe_insert", source)

    def test_generated_source_contains_no_creative_text(self):
        source = scene_builder.bpy_source(scene_builder.build_shot(self.ir, "b01"))
        for text in ("video store shelves", "In 1985", "customer sheet"):
            self.assertNotIn(text, source)
        self.assertIn("ENVIRONMENT = 'aisle'", source)

    def test_unknown_shot_rejected(self):
        with self.assertRaises(ValueError):
            scene_builder.build_shot(self.ir, "nope")

    def test_custom_camera_keyframes_are_used(self):
        ir = json.loads(json.dumps(self.ir))
        ir["shots"][0]["camera"]["keyframes"] = [
            {"frame": 0, "position": [1.0, -5.0, 1.5], "target": "customer"}]
        scene = scene_builder.build_shot(ir, "b01")
        self.assertEqual(scene["camera"]["keyframes"], [
            {"frame": 0, "position": [1.0, -5.0, 1.5], "target": "customer"}])

    def test_environment_keywords(self):
        location = {"id": "l", "name": "Storefront street", "description": ""}
        self.assertEqual(scene_builder._environment_kind(location), "storefront")
        location = {"id": "l", "name": "Plain", "description": ""}
        self.assertEqual(scene_builder._environment_kind(location), "room")


if __name__ == "__main__":
    unittest.main()
