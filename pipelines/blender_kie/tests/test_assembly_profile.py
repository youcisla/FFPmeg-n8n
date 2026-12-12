"""Profile-driven output size and fps (IMP-E2): the IR profile, not globals, decides format."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import assembly_v2  # noqa: E402
import long_pipeline as core  # noqa: E402
import shot_state  # noqa: E402
from test_shot_qa import test_ir  # noqa: E402


def make_video(path, seconds, color="red", size=(320, 180), fps=24):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    width, height = size
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
        f"color=c={color}:s={width}x{height}:r={fps}:d={seconds}",
        "-frames:v", str(int(round(seconds * fps))), "-c:v", "libx264",
        "-pix_fmt", "yuv420p", "-r", str(fps), str(path),
    ], check=True, capture_output=True)
    return path


class ProfileResolutionValidationTests(unittest.TestCase):
    def ir_with(self, resolution):
        ir = test_ir(durations=(4,))
        ir["legacy"] = {"series_config": {"resolution": resolution}}
        return ir

    def test_malformed_resolutions_are_rejected(self):
        for resolution in ([320, None], [None, 180], [320, "x"], [-1, 180],
                           [320, 0], [True, 180]):
            with self.subTest(resolution=resolution):
                with self.assertRaises(assembly_v2.AssemblyError):
                    assembly_v2._profile_dimensions(self.ir_with(resolution))
                with self.assertRaises(assembly_v2.AssemblyError):
                    assembly_v2.plan_frames(self.ir_with(resolution))

    def test_absent_profile_falls_back_to_core_dimensions(self):
        self.assertEqual(assembly_v2._profile_dimensions(test_ir(durations=(4,))),
                         (core.WIDTH, core.HEIGHT))

    def test_valid_profile_resolution_is_used(self):
        self.assertEqual(assembly_v2._profile_dimensions(self.ir_with([320, 180])),
                         (320, 180))


class NormalizeProfileTests(unittest.TestCase):
    def setUp(self):
        if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
            self.skipTest("ffmpeg/ffprobe not installed")
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_explicit_16x9_size_and_fps_drive_output(self):
        src = make_video(self.dir / "src.mp4", 1, size=(480, 854), fps=24)
        dst = core.normalize_video(src, self.dir / "out.mp4", frames=15,
                                   width=320, height=180, fps=30)
        probe = core.ffprobe(dst)
        self.assertEqual((probe["width"], probe["height"]), (320, 180))
        self.assertEqual(probe["fps"], 30.0)
        self.assertEqual(probe["frames"], 15)

    def test_profile_9x16_size_is_honored(self):
        src = make_video(self.dir / "src.mp4", 1, size=(320, 180), fps=24)
        dst = core.normalize_video(src, self.dir / "out.mp4", frames=12,
                                   width=480, height=854, fps=24)
        probe = core.ffprobe(dst)
        self.assertEqual((probe["width"], probe["height"]), (480, 854))
        self.assertEqual(probe["fps"], 24.0)
        self.assertEqual(probe["frames"], 12)


class AssemblyProfileTests(unittest.TestCase):
    def setUp(self):
        if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
            self.skipTest("ffmpeg/ffprobe not installed")
        self.tmp = tempfile.TemporaryDirectory()
        self.run = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def profile_ir(self):
        ir = test_ir(durations=(4,))
        ir["legacy"] = {"series_config": {"resolution": [320, 180], "fps": 24}}
        return ir

    def approve(self, ir):
        shot = ir["shots"][0]
        clip = make_video(self.run / "shots" / shot["id"] / "candidate.mp4",
                          4, size=(320, 180), fps=24)
        inputs = shot_state.ir_shot_inputs(ir, shot)
        shot_state.promote(self.run, shot["id"], clip, inputs, 0.02, 1.0)
        shot_state.approve_shot(self.run, shot["id"], inputs, "reviewer", "APPROVED")

    def test_profile_dimensions_drive_assembly_and_check(self):
        ir = self.profile_ir()
        self.approve(ir)
        sequence = assembly_v2.assemble(self.run, ir)
        probe = core.ffprobe(sequence)
        self.assertEqual((probe["width"], probe["height"]), (320, 180))
        self.assertEqual(assembly_v2.check(self.run, ir), [])

        wrong = make_video(self.run / "wrong.mp4", 8, size=(480, 854), fps=24)
        shutil.copyfile(wrong, sequence)
        errors = assembly_v2.check(self.run, ir)
        self.assertTrue(any("480x854" in error and "320x180" in error for error in errors),
                        errors)


class IdentityDimensionTests(unittest.TestCase):
    def setUp(self):
        if not shutil.which("ffmpeg"):
            self.skipTest("ffmpeg not installed")
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_identity_changes_with_dimensions(self):
        source = self.dir / "source.mp4"
        source.write_bytes(b"not really a video")
        first = assembly_v2.segment_identity("s01", source, 96, 24,
                                             width=320, height=180)
        second = assembly_v2.segment_identity("s01", source, 96, 24,
                                              width=480, height=854)
        self.assertNotEqual(first, second)
        self.assertEqual((first["width"], first["height"]), (320, 180))
        self.assertEqual((second["width"], second["height"]), (480, 854))
        default = assembly_v2.segment_identity("s01", source, 96, 24)
        self.assertEqual((default["width"], default["height"]),
                         (core.WIDTH, core.HEIGHT))


if __name__ == "__main__":
    unittest.main()
