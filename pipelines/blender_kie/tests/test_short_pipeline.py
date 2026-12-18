import copy
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from types import SimpleNamespace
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
        path = ROOT / "series" / "business-collapse-short-001" / "series.json"
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(sp.main(["plan", "--series", str(path), "--dry-run",
                                      "--previz-provider", "sculta"]), 0)
        body = json.loads(out.getvalue())
        self.assertEqual(body["segments"], 6)
        self.assertEqual(body["total_frames"], 2256)
        self.assertEqual(body["total_seconds"], 94.0)
        self.assertTrue(body["dry_run"])
        self.assertTrue(body["within_budget"])
        # Reviewed baseline: any change to the complete six-shot plan must be deliberate.
        canon = json.dumps(body, sort_keys=True, separators=(",", ":"))
        self.assertEqual(hashlib.sha256(canon.encode()).hexdigest(),
                         "d103e1f5998db1e915d41d1d02783eaa8f23e44401ab47d71c0aa90297708f4e")

    def test_plan_rejects_both_sources(self):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()) as err:
            with self.assertRaises(SystemExit) as caught:
                sp.main(["plan", "--series", "", "--ir", str(ROOT / "cinematic.example.json")])
        self.assertEqual(caught.exception.code, 2)
        self.assertIn("not allowed with", err.getvalue())

    def test_ir_plan_prints_per_shot_durations(self):
        ir_path = ROOT / "cinematic.example.json"
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(sp.main(["plan", "--ir", str(ir_path)]), 0)
        body = json.loads(out.getvalue())
        self.assertEqual([shot["duration_seconds"] for shot in body["shots"]], [15.0, 12.0])
        self.assertEqual(body["total_frames"], 744)
        self.assertTrue(body["variable_duration"])
        self.assertFalse(body["render_supported"])

    def test_plan_requires_a_source(self):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):
                sp.main(["plan"])

    def test_short_approval_binds_plan_short(self):
        expected = hashlib.sha256(
            (REPO / "PLAN-SHORT.md").read_bytes()).hexdigest()
        self.assertEqual(lp.plan_doc_hash(short_series(6)), expected)
        self.assertNotEqual(lp.plan_doc_hash(short_series(6)), lp.plan_doc_hash(FULL))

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

    def test_pending_counts_only_the_remaining_retry(self):
        series = short_series(1)
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, series, 20.0)
            ledger = lp._read_json(run / "ledger.json")
            key = lp.op_key(approval, "kie", 1)
            lp.reserve(ledger, 20.0, key, 0.36, "kie", 1, 1)
            lp.release(ledger, key)
            lp._write_json(run / "ledger.json", ledger)
            with mock.patch.object(lp, "previz_ok", return_value=False), \
                    mock.patch.object(lp, "clip_ok", return_value=False), \
                    mock.patch.object(lp, "voice_binding_ok", return_value=False):
                pending = lp.pending_work(series, run, provider="sculta")
        self.assertEqual(pending["kie_tasks"], 1)
        self.assertAlmostEqual(pending["kie_credits"], 72.0)
        self.assertEqual(pending["retry_reserve_usd"], 0.0)

    def test_pending_prices_the_measured_reference(self):
        series = short_series(1)
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            lp.init_run(run, series, 20.0)
            (run / "previz").mkdir()
            (run / "previz" / "previz_01.mp4").write_bytes(b"v")
            with mock.patch.object(lp, "previz_ok", return_value=True), \
                    mock.patch.object(lp, "ffprobe", return_value={"duration": 15.1}), \
                    mock.patch.object(lp, "clip_ok", return_value=False), \
                    mock.patch.object(lp, "voice_binding_ok", return_value=True):
                pending = lp.pending_work(series, run, provider="sculta")
        self.assertAlmostEqual(pending["kie_credits"], 144.48)
        self.assertAlmostEqual(pending["retry_reserve_usd"], 0.3612)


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

class ThreeJsPrevizTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.run = Path(self.tmp.name) / "run"

    def tearDown(self):
        self.tmp.cleanup()

    def test_threejs_plan_has_no_janction_units(self):
        summary = lp.plan_summary(short_series(6), "threejs")
        self.assertEqual(summary["janction_jobs"], 0)
        self.assertEqual(summary["janction_yen"], 0.0)
        self.assertEqual(summary["previz_provider"], "threejs")

    def test_preflight_checks_node_instead_of_janction(self):
        report = lp.preflight_report(
            short_series(1),
            {"approved_budget_usd": 5.0, "previz_provider": "threejs"},
            self.run, provider="threejs")
        ids = {check["id"] for check in report["checks"]}
        self.assertIn("binary:node", ids)
        self.assertIn("binary:npx", ids)
        self.assertNotIn("binary:janction-render", ids)
        self.assertNotIn("env:JANCTION_RENDER_API_KEY", ids)

    def test_segment_ir_is_valid_for_the_scene_builder(self):
        series = short_series(1)
        ir = lp._segment_ir(series, series["segments"][0])
        scene = lp.scene_builder.build_shot(ir, ir["shots"][0]["id"])
        self.assertEqual(scene["frames"], lp.SEGMENT_FRAMES)
        self.assertEqual(scene["camera"]["path"], series["segments"][0]["camera_move"])

    def test_stage_renders_once_and_records_provider(self):
        series = short_series(1)
        approval = lp.init_run(self.run, series, 5.0, "threejs")
        calls = []

        def runner(project, final):
            calls.append(project)
            self.assertTrue((project / "index.html").exists())
            subprocess.run([
                "ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                f"color=c=#223344:s={lp.WIDTH}x{lp.HEIGHT}:r={lp.FPS}:d=15",
                "-frames:v", str(lp.SEGMENT_FRAMES), "-c:v", "libx264",
                "-pix_fmt", "yuv420p", "-r", str(lp.FPS), str(final),
            ], check=True, capture_output=True)
            return 0.5

        with mock.patch.object(lp, "stage_previz_threejs") as dispatched:
            lp.stage_previz(self.run, series, approval, self.run / "ledger.json", 0)
            dispatched.assert_called_once()
        lp.stage_previz_threejs(self.run, series, approval, runner=runner)
        self.assertEqual(len(calls), 1)
        self.assertTrue(lp.previz_ok(lp._previz_path(self.run, 1)))
        record = json.loads((self.run / "long-run.json").read_text(encoding="utf8"))
        entry = record["providers"]["previz"]["01"]
        self.assertEqual(entry["provider"], "threejs")
        self.assertEqual(entry["tool"], "hyperframes@0.10.36")
        self.assertEqual(entry["wall_seconds"], 0.5)
        lp.stage_previz_threejs(self.run, series, approval, runner=runner)
        self.assertEqual(len(calls), 1)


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

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),
                         "ffmpeg/ffprobe not installed")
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
                    mock.patch.object(lp, "elevenlabs_tts", side_effect=rejected), \
                    mock.patch.object(lp.pipeline, "refuse_paid_execution"):
                with self.assertRaises(lp.TtsRejected):
                    lp.stage_voice(run, series, approval, run / "ledger.json", "key")
            ledger = json.loads((run / "ledger.json").read_text(encoding="utf8"))
            entry = ledger["entries"][0]
            self.assertEqual(entry["state"], "failed")
            self.assertEqual(entry["actual_usd"], 0.0)
            self.assertIn("HTTP 402", entry["note"])

    def test_resume_after_402_reserves_the_retry_before_it_spends(self):
        """F1: a failed attempt 1 must not reach ElevenLabs unreserved again."""
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            series = short_series(1)
            lp.init_run(run, series, 10.0)
            _series, approval = lp.load_run(run, segments_range=sp.SEGMENT_RANGE)
            run_uuid = approval["run_uuid"]
            rejected = lp.TtsRejected(
                "ElevenLabs TTS failed: HTTP 402 Payment Required", 402)
            ledger_path = run / "ledger.json"
            with mock.patch.object(lp, "elevenlabs_remaining", return_value=100000), \
                    mock.patch.object(lp, "elevenlabs_tts", side_effect=rejected), \
                    mock.patch.object(lp.pipeline, "refuse_paid_execution"):
                with self.assertRaises(lp.TtsRejected):
                    lp.stage_voice(run, series, approval, ledger_path, "key")
            first = json.loads(ledger_path.read_text(encoding="utf8"))
            self.assertEqual([e["state"] for e in first["entries"]], ["failed"])

            open_at_call = []

            def fake_tts(series, text, key, speed=None):
                on_disk = json.loads(ledger_path.read_text(encoding="utf8"))
                open_at_call.append(
                    [e["key"] for e in on_disk["entries"] if e["state"] == "intent"])
                return b"audio", "req-retry"

            with mock.patch.object(lp, "elevenlabs_remaining", return_value=100000), \
                    mock.patch.object(lp, "elevenlabs_tts", side_effect=fake_tts), \
                    mock.patch.object(lp, "ffprobe", return_value={"duration": 10.0}), \
                    mock.patch.object(lp, "mean_volume", return_value=-20.0), \
                    mock.patch.object(lp.pipeline, "refuse_paid_execution"):
                lp.stage_voice(run, series, approval, ledger_path, "key")

            retry_key = f"{run_uuid}-tts-01-a2"
            self.assertEqual(open_at_call, [[retry_key]])
            ledger = json.loads(ledger_path.read_text(encoding="utf8"))
            states = {e["key"]: e["state"] for e in ledger["entries"]}
            self.assertEqual(states[f"{run_uuid}-tts-01-a1"], "failed")
            self.assertEqual(states[retry_key], "committed")
            usd = len(series["segments"][0]["narration"]) * lp.TTS_USD_PER_CREDIT
            self.assertAlmostEqual(lp.ledger_state(ledger)["spent_usd"], round(usd, 4))
            self.assertEqual(lp.ledger_state(ledger)["reserved_usd"], 0.0)

    def test_whitespace_voice_id_env_is_rejected_before_spend(self):
        series = short_series(1)
        series["voice"]["voice_id"] = "REPLACE_ME"
        for placeholder in ("   ", "REPLACE_ME", " REPLACE_ME "):
            with mock.patch.dict(os.environ, {"ELEVENLABS_VOICE_ID": placeholder}):
                with self.assertRaises(ValueError):
                    lp.validate_series(series, dry_run=False,
                                       segments_range=sp.SEGMENT_RANGE)
        # A padded placeholder in series.json counts too.
        series["voice"]["voice_id"] = "  REPLACE_ME  "
        with mock.patch.dict(os.environ, {"ELEVENLABS_VOICE_ID": ""}):
            with self.assertRaises(ValueError):
                lp.validate_series(series, dry_run=False, segments_range=sp.SEGMENT_RANGE)
        # Non-string values must not stringify into a non-empty id.
        for bogus in (None, 123, ["id"], {"id": 1}):
            series["voice"]["voice_id"] = bogus
            with mock.patch.dict(os.environ, {"ELEVENLABS_VOICE_ID": ""}):
                with self.assertRaises(ValueError):
                    lp.validate_series(series, dry_run=False,
                                       segments_range=sp.SEGMENT_RANGE)
        series["voice"]["voice_id"] = "REPLACE_ME"
        with mock.patch.dict(os.environ, {"ELEVENLABS_VOICE_ID": "voice-123"}):
            self.assertIs(
                lp.validate_series(series, dry_run=False, segments_range=sp.SEGMENT_RANGE),
                series)
            self.assertEqual(lp.resolved_voice_id(series), "voice-123")

    def test_resolved_voice_id_never_falls_back_for_a_blank_id(self):
        series = short_series(1)
        series["voice"]["voice_id"] = "  "
        with mock.patch.dict(os.environ, {"ELEVENLABS_VOICE_ID": "voice-123"}):
            with self.assertRaises(SystemExit):
                lp.resolved_voice_id(series)
        series["voice"]["voice_id"] = " voice-456 "
        with mock.patch.dict(os.environ, {}):
            self.assertEqual(lp.resolved_voice_id(series), "voice-456")

    def test_review_binding_is_none_without_a_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "series.json"
            path.write_text("{}", encoding="utf8")
            self.assertIsNone(lp.review_binding(path))

    def test_review_binding_reads_verdict_and_recorded_hashes(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "series.json").write_text("{}\n", encoding="utf8")
            (base / "script.md").write_text("# s\r\n", encoding="utf8")
            lf_script = hashlib.sha256(b"# s\n").hexdigest()
            (base / "REVIEW.md").write_text(
                "- Verdict: **APPROVED**\n"
                f"- Current raw-byte script SHA256:\n  `{lf_script}`.\n"
                f"- Current raw-byte series JSON SHA256:\n  `{'a' * 64}`.\n",
                encoding="utf8")
            binding = lp.review_binding(base / "series.json")
            self.assertEqual(binding["verdict"], "APPROVED")
            self.assertTrue(binding["recorded"])
            self.assertEqual(binding["script_sha256"], lf_script)

    def test_review_binding_accepts_a_parenthetical_label(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "series.json").write_text("{}\n", encoding="utf8")
            digest = hashlib.sha256(b"{}\n").hexdigest()
            (base / "REVIEW.md").write_text(
                "- Verdict: **APPROVED**\n"
                "- Current raw-byte (LF-canonical) series JSON SHA256:\n"
                f"  `{digest}`.\n", encoding="utf8")
            binding = lp.review_binding(base / "series.json")
            self.assertEqual(binding["series_sha256"], digest)
            self.assertEqual(binding["verdict"], "APPROVED")

    def test_review_binding_uses_the_newest_round(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "series.json").write_text("{}\n", encoding="utf8")
            blocks = []
            for round_number, digest in ((1, "a" * 64), (2, "b" * 64)):
                blocks.append(
                    f"## Round {round_number}\n"
                    f"- Verdict: {'REVISE' if round_number == 1 else 'APPROVED'}\n"
                    f"- Current raw-byte script SHA256:\n  `{digest}`.\n")
            (base / "REVIEW.md").write_text("\n".join(blocks), encoding="utf8")
            binding = lp.review_binding(base / "series.json")
            self.assertEqual(binding["verdict"], "APPROVED")
            self.assertEqual(binding["script_sha256"], "b" * 64)

    def test_render_refuses_a_series_edited_after_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture-short"
            base.mkdir(parents=True)
            (base / "series.json").write_text(
                json.dumps(short_series(1), indent=2) + "\n", encoding="utf8")
            (base / "script.md").write_text("# script\n", encoding="utf8")
            (base / "REVIEW.md").write_text(
                "- Verdict: **APPROVED**\n"
                f"- Current raw-byte script SHA256:\n  `{'0' * 64}`.\n"
                f"- Current raw-byte series JSON SHA256:\n  `{'0' * 64}`.\n",
                encoding="utf8")
            args = SimpleNamespace(
                series=str(base / "series.json"), out="runs/fixture-short/2026-12-06-a",
                approve_budget=10.0, previz_provider="janction", max_yen=40)
            old = os.getcwd()
            os.chdir(tmp)
            try:
                with self.assertRaises(SystemExit) as caught:
                    lp.command_render(args, segments_range=sp.SEGMENT_RANGE)
            finally:
                os.chdir(old)
            self.assertIn("changed since the APPROVED review", str(caught.exception))
            self.assertFalse((Path(tmp) / "runs" / "fixture-short" / "2026-12-06-a").exists())

    def test_render_refuses_a_revise_verdict(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture-short"
            base.mkdir(parents=True)
            (base / "series.json").write_text(
                json.dumps(short_series(1), indent=2) + "\n", encoding="utf8")
            (base / "REVIEW.md").write_text(
                "- Verdict: **REVISE**\n", encoding="utf8")
            args = SimpleNamespace(
                series=str(base / "series.json"), out="runs/fixture-short/2026-12-06-a",
                approve_budget=10.0, previz_provider="janction", max_yen=40)
            old = os.getcwd()
            os.chdir(tmp)
            try:
                with self.assertRaises(SystemExit) as caught:
                    lp.command_render(args, segments_range=sp.SEGMENT_RANGE)
            finally:
                os.chdir(old)
            self.assertIn("not APPROVED", str(caught.exception))

    def test_preflight_report_flags_the_free_tier(self):
        series = short_series(1)
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.dict(os.environ, {"KIE_API_KEY": "k",
                                              "ELEVENLABS_API_KEY": "e"}), \
                    mock.patch.object(lp, "kie_credits", return_value=10000), \
                    mock.patch.object(lp, "elevenlabs_account",
                                      return_value=(50000, "free")):
                report = lp.preflight_report(series, run_dir=tmp, provider="sculta")
        failed = set(report["failed"])
        self.assertFalse(report["ok"])
        self.assertIn("elevenlabs:tier", failed)
        self.assertNotIn("elevenlabs:quota", failed)
        self.assertNotIn("env:JANCTION_RENDER_API_KEY", failed)

    def test_preflight_requires_retry_allowance_in_credits(self):
        series = short_series(1)
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.dict(os.environ, {"KIE_API_KEY": "k",
                                             "ELEVENLABS_API_KEY": "e"}), \
                mock.patch.object(lp, "elevenlabs_account",
                                  return_value=(50000, "starter")), \
                mock.patch.dict(lp.provider_caps.SPEND_QUALIFICATIONS,
                                {(lp.KIE_MODEL, 15.0): "test"}):
            with mock.patch.object(lp, "kie_credits", return_value=100):
                low = lp.preflight_report(series, run_dir=tmp, provider="sculta")
            with mock.patch.object(lp, "kie_credits", return_value=150):
                high = lp.preflight_report(series, run_dir=tmp, provider="sculta")
        self.assertIn("kie", low["failed"])
        self.assertNotIn("kie", high["failed"])

    def test_render_preflight_failure_leaves_no_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture-short"
            base.mkdir(parents=True)
            (base / "series.json").write_text(
                json.dumps(short_series(1), indent=2) + "\n", encoding="utf8")
            args = SimpleNamespace(
                series=str(base / "series.json"),
                out="runs/fixture-short/2026-12-06-a",
                approve_budget=10.0, previz_provider="janction", max_yen=40)
            old = os.getcwd()
            os.chdir(tmp)
            try:
                with mock.patch.dict(os.environ, {"KIE_API_KEY": "",
                                                  "ELEVENLABS_API_KEY": "",
                                                  "JANCTION_RENDER_API_KEY": ""}):
                    with self.assertRaises(SystemExit):
                        lp.command_render(args, segments_range=sp.SEGMENT_RANGE)
            finally:
                os.chdir(old)
            run = Path(tmp) / "runs" / "fixture-short" / "2026-12-06-a"
            self.assertFalse((run / "approval.json").exists())

    def test_reconcile_records_the_real_charge(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            series = short_series(1)
            approval = lp.init_run(run, series, 10.0)
            key = f"{approval['run_uuid']}-kie-01-a1"
            ledger = json.loads((run / "ledger.json").read_text(encoding="utf8"))
            lp.reserve(ledger, 10.0, key, 0.36, "kie", 1)
            lp.mark_unknown(ledger, key)
            lp._write_json(run / "ledger.json", ledger)
            args = SimpleNamespace(run=str(run), key=key, outcome="committed",
                                   usd=0.36, evidence="kie task 123")
            with redirect_stdout(io.StringIO()):
                self.assertEqual(lp.command_reconcile(args), 0)
            ledger = json.loads((run / "ledger.json").read_text(encoding="utf8"))
            entry = lp.find_entry(ledger, key)
            self.assertEqual(entry["state"], "committed")
            self.assertEqual(entry["reconciled"]["evidence"], "kie task 123")
            self.assertAlmostEqual(lp.ledger_state(ledger)["spent_usd"], 0.36)
            with self.assertRaises(SystemExit):
                lp.command_reconcile(args)

    def test_dashboard_constants_match_the_core(self):
        """Parity: the cockpit must not re-derive prices or duration its own way."""
        import re as _re
        main = (REPO / "dashboard" / "src" / "main.rs").read_text(encoding="utf8")
        formula = _re.search(
            r"fn duration_seconds\(segments: u64\) -> f64 \{\s*\((\d+) \+ (\d+) \* segments\) as f64 / (\d+)\.0",
            main)
        self.assertIsNotNone(formula, "duration_seconds formula not found")
        base, per, fps = (int(value) for value in formula.groups())
        self.assertEqual(fps, lp.FPS)
        for count in (1, 6, 12, 32):
            self.assertAlmostEqual((base + per * count) / fps, lp.total_seconds(count))
        self.assertEqual(base + per, lp.total_frames(1))
        self.assertEqual(per, lp.SEGMENT_FRAMES)

        kie = _re.search(r'"usd_per_task": ([0-9.]+),\s*\n\s*"source": "https://kie\.ai', main)
        self.assertIsNotNone(kie, "KIE price not found")
        self.assertAlmostEqual(float(kie.group(1)),
                               lp.KIE_TASK_CREDITS * lp.USD_PER_CREDIT, places=4)
        tts = _re.search(r'"usd_per_task": ([0-9.]+),\s*\n\s*"source": "https://elevenlabs\.io', main)
        self.assertIsNotNone(tts, "ElevenLabs price not found")
        self.assertAlmostEqual(float(tts.group(1)), lp.TTS_USD_PER_CREDIT, places=4)
        self.assertIn('"verified_at"', main)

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
