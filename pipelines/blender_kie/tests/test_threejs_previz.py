"""Three.js + HyperFrames previz project generation (P2-6)."""

import json
import shutil
import subprocess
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

    def test_camera_target_reads_animated_meshes(self):
        html = threejs_previz.html_for(self.scene)
        # The target comes from the live mesh, not the IR's original position.
        self.assertIn("const ownerMesh = (name) =>", html)
        self.assertIn("mesh.position.x, mesh.position.y, mesh.position.z", html)
        self.assertNotIn("return toThree(item.position)", html)
        # Actions accumulate onto the base instead of overwriting per action.
        self.assertIn("posDelta[id][0] += d[0] * u;", html)
        self.assertIn("rotDelta[id] += action.delta[2] * u;", html)
        self.assertIn("base[id].p.x + posDelta[id][0]", html)
        self.assertNotIn("base[id].p.x + d[0] * u", html)
        # Meshes move before cameraAt reads them.
        self.assertLess(html.index("applyActions(t);"), html.index("cameraAt(t);"))

    def test_camera_target_interpolates_between_keyframe_names(self):
        html = threejs_previz.html_for(self.scene)
        self.assertIn('const targetA = ownerPoint(a.target || b.target || "");', html)
        self.assertIn('const targetB = ownerPoint(b.target || a.target || "");', html)
        self.assertIn("targetA[0] + (targetB[0] - targetA[0]) * u", html)
        self.assertNotIn('const target = ownerPoint(b.target || a.target || "");', html)

    @staticmethod
    def _orbit_source(html):
        start = html.index("const orbitPoint = (")
        end = html.index("const camera = new THREE.PerspectiveCamera", start)
        return html[start:end]

    def test_orbit_path_uses_shortest_xz_arc(self):
        html = threejs_previz.html_for(self.scene)
        self.assertIn('SHOT.camera.path === "orbit"', html)
        source = self._orbit_source(html)
        self.assertIn("Math.atan2(pa[2] - center[2], pa[0] - center[0])", source)
        self.assertIn("sweep > Math.PI", source)
        self.assertIn("Math.hypot", source)
        node = shutil.which("node")
        if node is None:
            self.skipTest("node not installed; orbit math checked structurally only")
        checks = """
const near = (a, b) => Math.abs(a - b) < 1e-9;
const pa = [2, 0.4, 0], pb = [0, 1.2, -2], center = [0, 0, 0];
const s = orbitPoint(pa, pb, center, 0);
const e = orbitPoint(pa, pb, center, 1);
const m = orbitPoint(pa, pb, center, 0.5);
if (![0, 1, 2].every((i) => near(s[i], pa[i]))) throw new Error("start moved");
if (![0, 1, 2].every((i) => near(e[i], pb[i]))) throw new Error("end moved");
if (!near(Math.hypot(m[0], m[2]), 2)) throw new Error("radius drifted");
if (!near(m[1], 0.8)) throw new Error("height not linear");
if (!(m[0] > 0 && m[2] < 0)) throw new Error("not the shortest arc");
console.log("ok");
"""
        result = subprocess.run([node, "-"], input=source + checks, capture_output=True,
                                text=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("ok", result.stdout)


if __name__ == "__main__":
    unittest.main()
