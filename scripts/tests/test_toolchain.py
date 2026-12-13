"""Smoke tests for local capabilities the repo scripts and pipeline depend on.

Offline only: every check runs a locally installed tool or reads a local path.
A missing tool skips with a reason; it never passes silently.
"""

import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
VENDOR = REPO / "pipelines" / "blender_kie" / "spikes" / "threejs-previz" / "vendor"
FFMPEG_FILTERS = ("silencedetect", "blackdetect", "freezedetect", "loudnorm", "concat", "trim")


def run(*args):
    return subprocess.run(args, capture_output=True, text=True, timeout=60)


def require(tool):
    path = shutil.which(tool)
    if path is None:
        raise unittest.SkipTest(f"{tool} not on PATH")
    return path


class PythonVersionTests(unittest.TestCase):
    def test_repo_python_is_at_least_3_12(self):
        self.assertGreaterEqual(
            sys.version_info[:2], (3, 12), f"running {sys.version.split()[0]}"
        )


class FFmpegTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        require("ffmpeg")

    def test_ffmpeg_and_ffprobe_present(self):
        require("ffprobe")
        result = run("ffmpeg", "-version")
        self.assertEqual(result.returncode, 0, result.stderr)
        first = result.stdout.splitlines()[0]
        self.assertIn("ffmpeg version", first)
        print(f"\nffmpeg: {first}")

    def test_required_filters_are_listed(self):
        result = run("ffmpeg", "-hide_banner", "-filters")
        self.assertEqual(result.returncode, 0, result.stderr)
        listing = result.stdout + result.stderr
        # Filter rows are "<flags> <name> <in->out> <description>". Anchor on the
        # name column so a description mentioning a filter cannot pass.
        missing = [
            f
            for f in FFMPEG_FILTERS
            if not re.search(rf"^\s*\S+\s+{re.escape(f)}\s+[A-Z]+->[A-Z]", listing, re.MULTILINE)
        ]
        self.assertEqual(missing, [], f"ffmpeg -filters lacks: {missing}")


class NodeTests(unittest.TestCase):
    def test_node_is_at_least_22(self):
        require("node")
        result = run("node", "--version")
        self.assertEqual(result.returncode, 0, result.stderr)
        major = int(result.stdout.strip().lstrip("v").split(".")[0])
        self.assertGreaterEqual(major, 22, f"node {result.stdout.strip()}")

    def test_node_check_accepts_trivial_file(self):
        require("node")
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "ok.js"
            script.write_text("const answer = 42;\n", encoding="utf-8")
            result = run("node", "--check", str(script))
        self.assertEqual(result.returncode, 0, result.stderr)


class CargoTests(unittest.TestCase):
    def test_cargo_present(self):
        require("cargo")
        result = run("cargo", "--version")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("cargo ", result.stdout)


class VendoredAssetTests(unittest.TestCase):
    def test_three_and_gsap_files_exist(self):
        self.assertTrue(VENDOR.is_dir(), f"vendor dir missing: {VENDOR}")
        for name in ("three.module.js", "three.core.js", "gsap.min.js"):
            path = VENDOR / name
            self.assertTrue(path.is_file(), f"missing vendored file: {path}")
            self.assertGreater(path.stat().st_size, 0, f"empty vendored file: {path}")


class FasterWhisperTests(unittest.TestCase):
    def test_faster_whisper_importable(self):
        if importlib.util.find_spec("faster_whisper") is None:
            self.skipTest("faster_whisper not installed")
        import faster_whisper

        self.assertTrue(faster_whisper.__version__, "faster_whisper has no version")

    def test_cached_model_directory_exists(self):
        env = os.environ
        caches = [Path(env[k]) for k in ("HF_HUB_CACHE", "HUGGINGFACE_HUB_CACHE") if env.get(k)]
        caches.append(Path(env.get("HF_HOME", Path.home() / ".cache" / "huggingface")) / "hub")
        if not any(c.glob("models--Systran--faster-whisper-*") for c in caches):
            self.skipTest(
                "no cached faster-whisper model in: " + ", ".join(map(str, caches))
            )


if __name__ == "__main__":
    unittest.main()
