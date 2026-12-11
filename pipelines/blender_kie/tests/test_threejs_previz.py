"""Three.js + HyperFrames previz project generation (P2-6)."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import cinematic_ir  # noqa: E402
import previz_backends  # noqa: E402
import scene_builder  # noqa: E402
import threejs_previz  # noqa: E402


def fixture_scene():
    ir = cinematic_ir.load(
        ROOT / "series" / "business-collapse-short-001" / "cinematic.ir.json")
    return scene_builder.build_shot(ir, ir["shots"][0]["id"])


class ThreeJsPrevizTests(unittest.TestCase):
    def setUp(self):
        self.scene = fixture_scene()

    def test_html_is_deterministic_and_offline(self):
        first = threejs_previz.html_for(self.scene)
        second = threejs_previz.html_for(self.scene)
        self.assertEqual(first, second)
        self.assertIn('data-duration="15"', first)
        self.assertIn('data-fps="24"', first)
        self.assertIn('data-width="480"', first)
        self.assertIn('data-height="854"', first)
        self.assertIn('"three": "./vendor/three.module.js"', first)
        self.assertNotIn("http://", first)
        self.assertNotIn("https://", first)
        embedded = json.loads(first.split("const SHOT = ", 1)[1].split(";\n", 1)[0])
        self.assertEqual(embedded["shot_id"], self.scene["shot_id"])
        self.assertEqual(embedded["frames"], 360)

    def test_write_project_vendors_pinned_dependencies(self):
        with tempfile.TemporaryDirectory() as tmp:
            index = threejs_previz.write_project(self.scene, tmp)
            self.assertTrue(index.exists())
            for name in ("three.module.js", "three.core.js", "gsap.min.js"):
                self.assertTrue((Path(tmp) / "vendor" / name).exists(), name)

    def test_backend_contract(self):
        plan = previz_backends.render_plan(self.scene, "threejs")
        self.assertEqual(plan["backend"], "threejs")
        self.assertFalse(plan["still_only"])
        self.assertIn("hfThreeRender", plan["source"])
        self.assertTrue(previz_backends.choose("threejs", self.scene)["motion"])
        self.assertFalse(previz_backends.choose("threejs", self.scene)["paid"])

    def test_render_command_is_pinned(self):
        command = threejs_previz.render_command("proj", "out.mp4")
        self.assertIn("hyperframes@0.10.36", command)
        self.assertIn("-f", command)


if __name__ == "__main__":
    unittest.main()
