import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build_scene  # noqa: E402
import pipeline  # noqa: E402

SPEC = json.loads((ROOT / "scene_spec.example.json").read_text(encoding="utf8"))


class SpecTests(unittest.TestCase):
    def test_example_is_valid(self):
        self.assertIs(build_scene.validate(SPEC), SPEC)

    def test_rejects_bad_camera(self):
        bad = dict(SPEC, camera_move="dolly")
        with self.assertRaises(ValueError):
            build_scene.validate(bad)

    def test_rejects_bad_colour(self):
        bad = json.loads(json.dumps(SPEC))
        bad["palette"]["ground"] = "sand"
        with self.assertRaises(ValueError):
            build_scene.validate(bad)

    def test_script_sets_frame_range_and_camera(self):
        source = build_scene.build_scene_script(SPEC)
        frames = SPEC["duration_seconds"] * SPEC["fps"]
        self.assertIn(f"FRAMES = {frames}", source)
        self.assertIn("keyframe_insert", source)
        self.assertIn("TRACK_TO", source)
        self.assertIn("Ground", source)


class PayloadTests(unittest.TestCase):
    def test_render_command_matches_spec(self):
        command = pipeline.render_command(Path("scene.py"), SPEC, Path("out"), 100)
        self.assertIn("1-192", command)
        self.assertIn("1080x1920", command)
        self.assertIn("--output", command)

    def test_kie_payload_uses_reference_video(self):
        payload = pipeline.kie_payload(SPEC, "https://cdn.example/v.mp4")
        self.assertEqual(payload["model"], "bytedance/seedance-2-5")
        self.assertEqual(payload["input"]["reference_video_urls"], ["https://cdn.example/v.mp4"])
        self.assertEqual(payload["input"]["duration"], SPEC["duration_seconds"])
        self.assertIn("no text", payload["input"]["prompt"])

    def test_find_previz_picks_newest_mp4(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = Path(tmp) / "old.mp4"
            new = Path(tmp) / "nested" / "new.mp4"
            new.parent.mkdir()
            old.write_bytes(b"a")
            new.write_bytes(b"b")
            import os
            os.utime(old, (1000, 1000))
            os.utime(new, (2000, 2000))
            self.assertEqual(pipeline.find_previz(tmp), new)


if __name__ == "__main__":
    unittest.main()
