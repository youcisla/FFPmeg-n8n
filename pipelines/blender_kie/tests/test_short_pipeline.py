import copy
import hashlib
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
sys.path.insert(0, str(ROOT))

import long_pipeline as lp  # noqa: E402
import sculta_previz  # noqa: E402
import short_pipeline as sp  # noqa: E402

FULL = json.loads((ROOT / "tests" / "fixtures" / "series_8min.json").read_text(encoding="utf8"))


def short_series(count):
    series = copy.deepcopy(FULL)
    series["segments"] = series["segments"][:count]
    series["series_id"] = "fixture-short"
    series["run_id"] = "2026-12-06-a"
    series["voice"]["voice_id"] = "fixture_voice"
    return series


class FrameMathTests(unittest.TestCase):
    def test_duration_table_matches_the_dashboard_contract(self):
        # Keep in sync with dashboard/src/main.rs::duration_seconds.
        table = {1: 456, 6: 2256, 12: 4416, 32: 11616}
        for count, frames in table.items():
            self.assertEqual(lp.total_frames(count), frames)
            self.assertEqual(lp.total_seconds(count), frames / lp.FPS)

    def test_six_segment_plan_has_six_paid_units(self):
        summary = lp.plan_summary(short_series(6))
        self.assertEqual(summary["janction_jobs"], 6)
        self.assertEqual(summary["kie_tasks"], 6)
        self.assertEqual(summary["tts_requests"], 6)
        self.assertEqual(summary["kie_credits"], 432.0)
        self.assertEqual(summary["janction_yen"], 113.4)
        self.assertEqual(summary["janction_usd"], 0.72)
        self.assertEqual(summary["total_frames"], 2256)
        self.assertEqual(summary["total_seconds"], 94.0)


class RangeValidationTests(unittest.TestCase):
    def test_short_range_accepts_one_to_thirty_two_and_rejects_zero(self):
        for count in (1, 6, 12, 32):
            lp.validate_series(short_series(count), dry_run=True,
                               segments_range=sp.SEGMENT_RANGE)
        with self.assertRaises(ValueError):
            lp.validate_series(short_series(0), dry_run=True,
                               segments_range=sp.SEGMENT_RANGE)

    def test_short_range_rejects_thirty_three(self):
        series = short_series(32)
        extra = copy.deepcopy(series["segments"][0])
        extra["shot_id"] = "s33"
        series["segments"].append(extra)
        with self.assertRaises(ValueError):
            lp.validate_series(series, dry_run=True, segments_range=sp.SEGMENT_RANGE)

    def test_long_default_range_still_requires_exactly_thirty_two(self):
        for count in (6, 31):
            with self.assertRaises(ValueError):
                lp.validate_series(short_series(count), dry_run=True)


class ShortCliTests(unittest.TestCase):
    def test_short_dry_run_prints_the_derived_timeline(self):
        series = short_series(6)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "series.json"
            path.write_text(json.dumps(series), encoding="utf8")
            with redirect_stdout(io.StringIO()) as out:
                self.assertEqual(sp.main(["plan", "--series", str(path), "--dry-run"]), 0)
        body = json.loads(out.getvalue())
        self.assertEqual(body["segments"], 6)
        self.assertEqual(body["total_frames"], 2256)
        self.assertEqual(body["total_seconds"], 94.0)
        self.assertTrue(body["dry_run"])
        self.assertTrue(body["within_budget"])

    def test_short_approval_binds_plan_short(self):
        expected = hashlib.sha256(
            (REPO / "PLAN-SHORT.md").read_bytes()).hexdigest()
        self.assertEqual(lp.plan_hash(short_series(6)), expected)
        self.assertNotEqual(lp.plan_hash(short_series(6)), lp.plan_hash(FULL))

    def test_short_snapshot_resumes_under_the_short_range_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            lp.init_run(run, short_series(6), 10.0)
            series, _approval = lp.load_run(run, segments_range=sp.SEGMENT_RANGE)
            self.assertEqual(len(series["segments"]), 6)
            with self.assertRaises(ValueError):
                lp.load_run(run)


class SafetyTests(unittest.TestCase):
    def test_budget_refuses_the_second_retry_before_sending(self):
        ledger = {"entries": []}
        lp.reserve(ledger, 1.0, "k1", 0.6, "kie", 1)
        with self.assertRaises(lp.BudgetError):
            lp.reserve(ledger, 1.0, "k2", 0.6, "kie", 1, 2)

    def test_unknown_outcome_blocks_continuation(self):
        ledger = {"entries": []}
        lp.reserve(ledger, 10.0, "k1", 1.0, "kie", 1)
        lp.mark_unknown(ledger, "k1")
        with self.assertRaises(SystemExit):
            lp.assert_no_unknown(ledger, "kie")

    def test_pending_work_counts_only_the_series_length(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            lp.init_run(run, short_series(6), 10.0)
            with mock.patch.object(lp, "previz_ok", return_value=False), \
                    mock.patch.object(lp, "clip_ok", return_value=False), \
                    mock.patch.object(lp, "voice_binding_ok", return_value=False):
                pending = lp.pending_work(short_series(6), run)
            self.assertEqual(pending["previz_jobs"], 6)
            self.assertEqual(pending["kie_tasks"], 6)


class ScultaPrevizTests(unittest.TestCase):
    def test_sculta_plan_has_no_janction_units(self):
        summary = lp.plan_summary(short_series(6), "sculta")
        self.assertEqual(summary["janction_jobs"], 0)
        self.assertEqual(summary["janction_yen"], 0.0)
        self.assertEqual(summary["janction_usd"], 0.0)
        self.assertEqual(summary["total_usd"],
                         round(summary["kie_usd"] + summary["tts_usd"], 2))
        self.assertEqual(summary["previz_provider"], "sculta")

    def test_default_plan_output_has_no_provider_field(self):
        summary = lp.plan_summary(short_series(6))
        self.assertNotIn("previz_provider", summary)
        self.assertEqual(summary["janction_jobs"], 6)

    def test_sculta_script_mirrors_the_blockout_and_uses_palette(self):
        series = short_series(6)
        segment = series["segments"][0]
        text = sculta_previz.build_script(series, segment)
        self.assertIn("sphere(0.45)", text)
        self.assertIn("cyl(0.22, 1.1)", text)
        self.assertIn("box(1.2, 1.2, 1.2)", text)
        hex_subject = segment["palette"]["subject"]
        rgb = tuple(round(int(hex_subject[i:i + 2], 16) / 255, 4) for i in (1, 3, 5))
        self.assertIn(str(rgb), text)

    def test_sculta_motion_video_is_a_valid_previz_clip(self):
        with tempfile.TemporaryDirectory() as tmp:
            still = Path(tmp) / "still.png"
            lp._run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi",
                     "-i", "color=c=0xd8b48a:s=512x512:d=1",
                     "-frames:v", "1", str(still)])
            dst = Path(tmp) / "previz.mp4"
            sculta_previz.make_motion_video(still, dst, "push", 360, 24, 480, 854)
            probe = lp.ffprobe(dst)
            self.assertEqual(probe["frames"], 360)
            self.assertEqual((probe["width"], probe["height"]), (480, 854))
            self.assertAlmostEqual(probe["fps"], 24.0, places=2)

    def test_sculta_approval_is_pinned_for_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            lp.init_run(run, short_series(6), 10.0, "sculta")
            _series, approval = lp.load_run(run, segments_range=sp.SEGMENT_RANGE)
            self.assertEqual(approval["previz_provider"], "sculta")

    def test_pending_work_skips_paid_previz_when_sculta(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            lp.init_run(run, short_series(6), 10.0, "sculta")
            with mock.patch.object(lp, "clip_ok", return_value=False), \
                    mock.patch.object(lp, "voice_binding_ok", return_value=False):
                pending = lp.pending_work(short_series(6), run)
            self.assertEqual(pending["previz_jobs"], 0)
            self.assertEqual(pending["previz_yen"], 0.0)
            self.assertEqual(pending["kie_tasks"], 6)

    def test_provider_402_releases_the_reservation_instead_of_unknown(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            series = short_series(6)
            lp.init_run(run, series, 10.0)
            _series, approval = lp.load_run(run, segments_range=sp.SEGMENT_RANGE)
            rejected = lp.TtsRejected(
                "ElevenLabs TTS failed: HTTP 402 Payment Required", 402)
            with mock.patch.object(lp, "elevenlabs_remaining", return_value=10000), \
                    mock.patch.object(lp, "elevenlabs_tts", side_effect=rejected):
                with self.assertRaises(lp.TtsRejected):
                    lp.stage_voice(run, series, approval, run / "ledger.json", "key")
            ledger = json.loads((run / "ledger.json").read_text(encoding="utf8"))
            entry = ledger["entries"][0]
            self.assertEqual(entry["state"], "failed")
            self.assertEqual(entry["actual_usd"], 0.0)
            self.assertIn("HTTP 402", entry["note"])

    def test_cli_plan_accepts_sculta_provider(self):
        series = short_series(6)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "series.json"
            path.write_text(json.dumps(series), encoding="utf8")
            with redirect_stdout(io.StringIO()) as out:
                code = sp.main(["plan", "--series", str(path), "--dry-run",
                                "--previz-provider", "sculta"])
        body = json.loads(out.getvalue())
        self.assertEqual(code, 0)
        self.assertEqual(body["previz_provider"], "sculta")
        self.assertEqual(body["janction_jobs"], 0)


if __name__ == "__main__":
    unittest.main()
