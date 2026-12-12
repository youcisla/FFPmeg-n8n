"""Stream-safe, frame-exact concatenation (IMP-E3)."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import assembly_v2  # noqa: E402
import long_pipeline as core  # noqa: E402
import shot_state  # noqa: E402
from test_shot_qa import make_video, test_ir  # noqa: E402

FFMPEG = shutil.which("ffmpeg") and shutil.which("ffprobe")


def make_clip(path, frames, pix_fmt="yuv420p", size=(320, 180), fps=24, audio=False):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    command = [
        "ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
        f"color=c=red:s={size[0]}x{size[1]}:r={fps}:d={frames / fps}",
    ]
    if audio:
        command += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
    command += ["-frames:v", str(frames), "-c:v", "libx264", "-pix_fmt", pix_fmt,
                "-r", str(fps)]
    if audio:
        command += ["-t", str(frames / fps), "-c:a", "aac"]
    command += [str(path)]
    subprocess.run(command, check=True, capture_output=True)
    return path


@unittest.skipUnless(FFMPEG, "ffmpeg/ffprobe not installed")
class ConcatStreamSafetyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_different_pixel_formats_concat_to_exact_frame_count(self):
        first = make_clip(self.dir / "a.mp4", 12, "yuv420p")
        second = make_clip(self.dir / "b.mp4", 18, "yuv444p")
        dst = core.concat_files([first, second], self.dir / "out.mp4", frame_exact=True)
        self.assertEqual(core.ffprobe(dst)["frames"], 30)

    def test_audio_in_only_one_input_is_a_clear_error(self):
        first = make_clip(self.dir / "a.mp4", 12, audio=True)
        second = make_clip(self.dir / "b.mp4", 12)
        with self.assertRaisesRegex(ValueError, "audio"):
            core.concat_files([first, second], self.dir / "out.mp4", frame_exact=True)
        self.assertFalse((self.dir / "out.mp4").exists())

    def test_short_input_raises_instead_of_producing_fewer_frames(self):
        first = make_clip(self.dir / "a.mp4", 12)
        second = make_clip(self.dir / "b.mp4", 12)
        with self.assertRaisesRegex(ValueError, "total 24"):
            core.concat_files([first, second], self.dir / "out.mp4",
                              reencode_video=True, frames=48, frame_exact=True)
        self.assertFalse((self.dir / "out.mp4").exists())

    def test_matching_inputs_keep_the_stream_copy_fast_path(self):
        first = make_clip(self.dir / "a.mp4", 12)
        second = make_clip(self.dir / "b.mp4", 18)
        calls = []
        real_run = core._run

        def spy(command, **kwargs):
            calls.append(command)
            return real_run(command, **kwargs)

        with mock.patch.object(core, "_run", side_effect=spy):
            dst = core.concat_files([first, second], self.dir / "out.mp4",
                                    frame_exact=True)
        concat = [command for command in calls if command[0] == "ffmpeg"][0]
        self.assertEqual(concat[concat.index("-c") + 1], "copy")
        self.assertEqual(core.ffprobe(dst)["frames"], 30)


@unittest.skipUnless(FFMPEG, "ffmpeg/ffprobe not installed")
class AssemblyConcatTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.run = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_two_profile_segments_assemble_frame_exact(self):
        ir = test_ir(durations=(4, 4))
        for shot in ir["shots"]:
            clip = make_video(self.run / "shots" / shot["id"] / "candidate.mp4",
                              shot["duration_seconds"])
            inputs = shot_state.ir_shot_inputs(ir, shot)
            shot_state.promote(self.run, shot["id"], clip, inputs, 0.02, 1.0)
            shot_state.approve_shot(self.run, shot["id"], inputs, "reviewer", "APPROVED")
        entries, total, _fps = assembly_v2.plan_frames(ir)
        self.assertEqual([entry["frames"] for entry in entries], [96, 96])
        sequence = assembly_v2.assemble(self.run, ir)
        self.assertEqual(core.ffprobe(sequence)["frames"], total)
        self.assertEqual(assembly_v2.check(self.run, ir), [])


if __name__ == "__main__":
    unittest.main()
