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

    def test_rejects_reference_without_name(self):
        bad = json.loads(json.dumps(SPEC))
        bad["references"] = [{"role": "character", "kind": "image"}]
        with self.assertRaises(ValueError):
            build_scene.validate(bad)

    def test_rejects_reference_with_non_https_url(self):
        bad = json.loads(json.dumps(SPEC))
        bad["references"] = [
            {"name": "sheet", "role": "character", "kind": "image", "url": "http://x"}
        ]
        with self.assertRaises(ValueError):
            build_scene.validate(bad)

    def test_rejects_reference_with_private_address(self):
        bad = json.loads(json.dumps(SPEC))
        bad["references"] = [
            {"name": "sheet", "role": "character", "kind": "image", "url": "https://127.0.0.1/x.png"}
        ]
        with self.assertRaises(ValueError):
            build_scene.validate(bad)

    def test_rejects_reference_with_localhost(self):
        bad = json.loads(json.dumps(SPEC))
        bad["references"] = [
            {"name": "sheet", "role": "character", "kind": "image", "url": "https://localhost/x.png"}
        ]
        with self.assertRaises(ValueError):
            build_scene.validate(bad)

    def test_rejects_reference_with_arbitrary_host(self):
        bad = json.loads(json.dumps(SPEC))
        bad["references"] = [
            {"name": "sheet", "role": "character", "kind": "image", "url": "https://example.com/x.png"}
        ]
        with self.assertRaises(ValueError):
            build_scene.validate(bad)

    def test_script_sets_frame_range_and_camera(self):
        source = build_scene.build_scene_script(SPEC)
        frames = SPEC["duration_seconds"] * SPEC["fps"]
        self.assertIn(f"FRAMES = {frames}", source)
        self.assertIn("keyframe_insert", source)
        self.assertIn("TRACK_TO", source)
        self.assertIn("Ground", source)

    def test_companion_is_off_the_orbit_path(self):
        source = build_scene.build_scene_script(SPEC)
        self.assertIn("location=(-1.8, 0, 0.6)", source)


class PayloadTests(unittest.TestCase):
    def test_render_command_matches_spec(self):
        command = pipeline.render_command(Path("scene.py"), SPEC, Path("out"), 100)
        self.assertIn("1-192", command)
        self.assertIn("1080x1920", command)
        self.assertIn("--output", command)

    def test_render_command_test_gate(self):
        command = pipeline.render_command(Path("scene.py"), SPEC, Path("out"), 100, test=True)
        self.assertIn("--test", command)
        self.assertIn("--test-spread", command)
        self.assertNotIn("--test-frames", command)

    def test_kie_payload_uses_reference_video(self):
        payload = pipeline.kie_payload(SPEC, "https://cdn.example/v.mp4")
        self.assertEqual(payload["model"], "bytedance/seedance-2-5")
        self.assertEqual(payload["input"]["reference_video_urls"], ["https://cdn.example/v.mp4"])
        self.assertEqual(payload["input"]["duration"], SPEC["duration_seconds"])
        self.assertEqual(payload["input"]["aspect_ratio"], "9:16")
        self.assertIn("no text", payload["input"]["prompt"])

    def test_kie_rejects_short_duration(self):
        spec = json.loads(json.dumps(SPEC))
        spec["duration_seconds"] = 3
        with self.assertRaises(ValueError):
            pipeline.kie_payload(spec, "https://cdn.example/v.mp4")

    def test_prompt_includes_structured_fields(self):
        spec = json.loads(json.dumps(SPEC))
        spec.update(
            action="the capsule steps back",
            camera_detail="slow orbit",
            dialogue="hello",
            sound="room tone, no music",
            negative_prompt="text, logos",
        )
        prompt = pipeline.compose_prompt(spec)
        self.assertIn("Action: the capsule steps back", prompt)
        self.assertIn("Camera: slow orbit", prompt)
        self.assertIn("Dialogue: hello", prompt)
        self.assertIn("Sound: room tone, no music", prompt)
        self.assertIn("Avoid: text, logos", prompt)

    def test_kie_payload_passes_image_and_audio_references(self):
        spec = json.loads(json.dumps(SPEC))
        spec["references"] = [
            {"name": "hero", "role": "character", "kind": "image", "url": "https://tempfile.redpandaai.co/hero.png"},
            {"name": "room", "role": "location", "kind": "image", "url": "https://tempfile.redpandaai.co/room.png"},
            {"name": "vo", "role": "voice", "kind": "audio", "url": "https://tempfile.redpandaai.co/vo.mp3"},
        ]
        payload = pipeline.kie_payload(spec, "https://cdn.example/v.mp4")
        self.assertEqual(
            payload["input"]["reference_image_urls"],
            ["https://tempfile.redpandaai.co/hero.png", "https://tempfile.redpandaai.co/room.png"],
        )
        self.assertEqual(payload["input"]["reference_audio_urls"], ["https://tempfile.redpandaai.co/vo.mp3"])

    def test_manifest_carries_prompt_and_references(self):
        spec = json.loads(json.dumps(SPEC))
        spec["shot_id"] = "shot-01"
        spec["references"] = [
            {"name": "hero", "role": "character", "kind": "image", "url": "https://tempfile.redpandaai.co/hero.png"}
        ]
        manifest = pipeline.shot_manifest(
            spec, "spec.json", Path("run"), Path("scene.py"), 192
        )
        self.assertEqual(manifest["shot_id"], "shot-01")
        self.assertEqual(manifest["frames"], 192)
        self.assertEqual(manifest["references"], spec["references"])
        self.assertIn("no text", manifest["prompt"])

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
