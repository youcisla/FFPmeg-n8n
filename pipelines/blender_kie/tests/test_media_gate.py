"""Offline media gate (IMP-E5): measurements and findings on synthetic clips."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import media_gate  # noqa: E402

FPS = 24
SECONDS = 2
STATIC_SECONDS = 3  # long enough to cross the 2 s freezedetect threshold
SIZE = "160x90"


def _ffmpeg(*args):
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args],
                   check=True, capture_output=True)


def make_av(path):
    _ffmpeg("-f", "lavfi", "-i", f"testsrc2=size={SIZE}:rate={FPS}:duration={SECONDS}",
            "-f", "lavfi", "-i",
            f"sine=frequency=440:sample_rate=48000:duration={SECONDS}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
            str(path))


def make_black(path):
    _ffmpeg("-f", "lavfi", "-i", f"color=c=black:s={SIZE}:r={FPS}:d={SECONDS}",
            "-f", "lavfi", "-i",
            f"sine=frequency=440:sample_rate=48000:duration={SECONDS}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
            str(path))


def make_silent(path):
    _ffmpeg("-f", "lavfi", "-i",
            f"color=c=gray:s={SIZE}:r={FPS}:d={STATIC_SECONDS}",
            "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
            "-t", str(STATIC_SECONDS), str(path))


class MediaGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
            raise unittest.SkipTest("ffmpeg/ffprobe not installed")
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = Path(cls.tmp.name)
        cls.av = cls.dir / "av.mp4"
        cls.black = cls.dir / "black.mp4"
        cls.silent = cls.dir / "silent.mp4"
        make_av(cls.av)
        make_black(cls.black)
        make_silent(cls.silent)
        cls.av_report = media_gate.inspect(cls.av)
        cls.silent_report = media_gate.inspect(cls.silent)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_clean_clip_has_no_decode_errors_and_measures_loudness_and_drift(self):
        report = self.av_report
        self.assertEqual(report["decode_errors"]["count"], 0)
        self.assertIsNotNone(report["loudness"]["integrated_lufs"])
        self.assertIsNotNone(report["av_drift_ms"])
        video = report["streams"]["video"]
        self.assertEqual((video["width"], video["height"]), (160, 90))
        self.assertEqual(video["frames"], SECONDS * FPS)
        self.assertAlmostEqual(video["fps"], FPS, places=2)
        self.assertEqual(report["streams"]["audio"]["sample_rate"], 48000)
        self.assertIsNone(report["caption_coverage"])

    def test_black_clip_reports_black_interval(self):
        report = media_gate.inspect(self.black)
        self.assertTrue(report["black"], "blackdetect found no interval")
        interval = report["black"][0]
        self.assertLessEqual(interval["start"], 0.1)
        self.assertGreaterEqual(interval["end"], 1.5)
        self.assertIn("black_frames", {f["code"] for f in report["findings"]})

    def test_silent_audio_reports_silence_and_unmeasured_loudness(self):
        report = self.silent_report
        self.assertTrue(report["silence"], "silencedetect found no interval")
        codes = {f["code"] for f in report["findings"]}
        self.assertIn("silence_gap", codes)
        self.assertIn("loudness_unmeasured", codes)
        self.assertIsNone(report["loudness"]["integrated_lufs"])

    def test_static_clip_reports_freeze_interval(self):
        report = self.silent_report
        self.assertTrue(report["freeze"], "freezedetect found no interval")
        self.assertGreater(report["freeze"][0]["duration"], 0)

    def test_caption_gap_reduces_coverage_and_names_the_range(self):
        report = media_gate.inspect(self.av, caption_cues=[
            {"start_frame": 0, "end_frame": 12},
            {"start_frame": 24, "end_frame": 36},
        ])
        coverage = report["caption_coverage"]
        self.assertEqual(coverage["coverage_scope"], "cue_span")
        self.assertLess(coverage["fraction"], 1.0)
        self.assertEqual(coverage["video_coverage"], 0.5)
        self.assertEqual(coverage["uncovered_ranges"],
                         [{"start_frame": 12, "end_frame": 24}])
        self.assertIn("caption_gap", {f["code"] for f in report["findings"]})

    def test_short_cue_is_full_cue_span_but_partial_video(self):
        report = media_gate.inspect(self.av, caption_cues=[
            {"start_frame": 0, "end_frame": 12},
        ])
        coverage = report["caption_coverage"]
        self.assertEqual(coverage["fraction"], 1.0)
        self.assertEqual(coverage["video_coverage"], 0.25)

    def test_invalid_caption_cues_raise_media_error(self):
        invalid = (
            [{"start_frame": 36, "end_frame": 49}],        # past the 48-frame video
            [{"start_frame": -1, "end_frame": 12}],        # negative start
            [{"start_frame": 24, "end_frame": 12}],        # reversed
            [{"start_frame": 0, "end_frame": 0}],          # empty
            [{"start_frame": 0.0, "end_frame": 12}],       # not an integer
            [{"start_frame": 0, "end_frame": 1000}],       # far past the end
        )
        for cues in invalid:
            with self.assertRaises(media_gate.MediaError, msg=repr(cues)):
                media_gate.inspect(self.av, caption_cues=cues)

    def test_nonzero_decode_exit_with_empty_stderr_emits_finding(self):
        failed = subprocess.CompletedProcess(args=[], returncode=1, stdout="", stderr="")
        with mock.patch.object(media_gate, "_run", return_value=failed):
            decoded = media_gate._decode_errors(self.av)
        findings = media_gate._findings(decoded, [], [], [], None, None, None, False)
        decode = [f for f in findings if f["code"] == "decode_error"]
        self.assertEqual(len(decode), 1)
        self.assertIn("code 1", decode[0]["detail"])
        self.assertIn("no stderr", decode[0]["detail"])

    def test_missing_file_raises_media_error(self):
        with self.assertRaises(media_gate.MediaError):
            media_gate.inspect(self.dir / "does-not-exist.mp4")

    def test_detector_failure_raises_media_error(self):
        # A failed detector run must not read as "nothing found".
        with self.assertRaisesRegex(media_gate.MediaError, "blackdetect"):
            media_gate._detect_intervals(
                self.dir / "does-not-exist.mp4", ("-vf", "null", "-an"),
                "black_start", "black_end", SECONDS, "blackdetect")

    def test_findings_use_only_fixed_codes(self):
        reports = (self.av_report, media_gate.inspect(self.black), self.silent_report)
        codes = {finding["code"] for report in reports for finding in report["findings"]}
        self.assertTrue(codes)
        self.assertLessEqual(codes, set(media_gate.FINDING_CODES))
        for report in reports:
            for finding in report["findings"]:
                self.assertEqual(set(finding), {"code", "severity", "detail"})


if __name__ == "__main__":
    unittest.main()
