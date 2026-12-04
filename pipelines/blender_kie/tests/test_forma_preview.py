import json
import struct
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import forma_preview as fp  # noqa: E402

SPEC = {
    "prompt": "a capsule meets a cube",
    "duration_seconds": 8,
    "fps": 24,
    "resolution": [480, 854],
    "camera_move": "orbit",
    "palette": {"ground": "#d9c7a3", "subject": "#e05a3f", "accent": "#1f2a44"},
}


class TestFormaPreview(unittest.TestCase):
    def test_pipe_mirrors_blockout_parts(self):
        pipe = fp.spec_to_pipe(SPEC)
        self.assertIn("sphere(0.45)", pipe)
        self.assertIn("cyl(0.22, 1.1)", pipe)
        self.assertIn("box(1.2, 1.2, 1.2)", pipe)
        self.assertIn("move(-1.8, 0, 0.6)", pipe)
        self.assertIn('mat("ground"', pipe)
        self.assertIn('mat("subject"', pipe)
        self.assertIn('mat("accent"', pipe)

    def test_pipe_uses_palette_colours(self):
        pipe = fp.spec_to_pipe(SPEC)
        self.assertIn("(0.851, 0.7804, 0.6392)", pipe)

    def test_invalid_palette_is_rejected(self):
        bad = json.loads(json.dumps(SPEC))
        bad["palette"]["ground"] = "red"
        with self.assertRaises(ValueError):
            fp.spec_to_pipe(bad)

    def test_render_writes_manifest_with_fake_forma(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            stub = tmp / "fake_forma.py"
            stub.write_text(
                "import struct, sys\n"
                "args = sys.argv[1:]\n"
                "render = args[args.index('--render') + 1]\n"
                "glb = args[args.index('--out') + 1]\n"
                "open(glb, 'wb').write(b'glTF')\n"
                "open(render, 'wb').write(\n"
                "    b'\\x89PNG\\r\\n\\x1a\\n' + struct.pack('>I', 13) + b'IHDR'\n"
                "    + struct.pack('>II', 512, 512))\n",
                encoding="utf8",
            )
            spec_path = tmp / "spec.json"
            spec_path.write_text(json.dumps(SPEC), encoding="utf8")
            manifest = fp.render_preview(
                spec_path, tmp / "out", forma=f"{sys.executable} {stub}")
            self.assertEqual((manifest["width"], manifest["height"]), (512, 512))
            self.assertEqual(manifest["camera_move"], "orbit")
            self.assertEqual(manifest["resolution"], [480, 854])
            saved = json.loads((tmp / "out" / "preview.json").read_text(encoding="utf8"))
            self.assertEqual(saved["spec_sha256"], manifest["spec_sha256"])


if __name__ == "__main__":
    unittest.main()
