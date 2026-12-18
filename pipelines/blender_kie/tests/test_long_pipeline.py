import copy
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build_scene  # noqa: E402
import long_pipeline as lp  # noqa: E402
import pipeline  # noqa: E402

SERIES = json.loads((ROOT / "tests" / "fixtures" / "series_8min.json").read_text(encoding="utf8"))


class ValidationTests(unittest.TestCase):
    def test_fixture_is_valid_for_a_dry_run(self):
        original = copy.deepcopy(SERIES)
        self.assertIs(lp.validate_series(original, dry_run=True), original)
        self.assertEqual(original, SERIES)

    def test_fixture_matches_the_planned_character_budget(self):
        chars = lp.narration_characters(SERIES)
        self.assertGreaterEqual(chars, 6900)
        self.assertLessEqual(chars, 7500)
        cost = lp.estimate(SERIES)
        self.assertAlmostEqual(cost["kie_credits"], 2304.0)
        self.assertAlmostEqual(cost["janction_usd"], 3.83, places=2)
        self.assertAlmostEqual(cost["total_usd"], 16.79, places=1)

    def test_rejects_wrong_segment_count(self):
        bad = copy.deepcopy(SERIES)
        bad["segments"] = bad["segments"][:31]
        with self.assertRaises(ValueError):
            lp.validate_series(bad, dry_run=True)

    def test_rejects_case_insensitive_duplicate_shot_id(self):
        bad = copy.deepcopy(SERIES)
        bad["segments"][1]["shot_id"] = "S01"
        with self.assertRaises(ValueError):
            lp.validate_series(bad, dry_run=True)

    def test_rejects_traversal_shot_id(self):
        bad = copy.deepcopy(SERIES)
        bad["segments"][0]["shot_id"] = "../evil"
        with self.assertRaises(ValueError):
            lp.validate_series(bad, dry_run=True)

    def test_rejects_short_and_long_narration(self):
        for words in (10, 24, 43, 60):
            bad = copy.deepcopy(SERIES)
            bad["segments"][0]["narration"] = " ".join(["word"] * words)
            with self.assertRaises(ValueError):
                lp.validate_series(bad, dry_run=True)

    def test_rejects_narration_with_line_break_or_ssml(self):
        for text in ("one line\nsecond line", "<speak>hello</speak>"):
            bad = copy.deepcopy(SERIES)
            bad["segments"][0]["narration"] = text + " " + " ".join(["word"] * 30)
            with self.assertRaises(ValueError):
                lp.validate_series(bad, dry_run=True)

    def test_rejects_placeholder_voice_on_a_real_run(self):
        with self.assertRaises(ValueError):
            lp.validate_series(copy.deepcopy(SERIES), dry_run=False)

    def test_derive_scene_spec_injects_timing_without_touching_the_series(self):
        before = copy.deepcopy(SERIES)
        spec = lp.derive_scene_spec(SERIES, SERIES["segments"][0])
        source = build_scene.build_scene_script(spec)
        self.assertIn(f"FRAMES = {lp.SEGMENT_FRAMES}", source)
        self.assertIn(f"WIDTH = {lp.WIDTH}", source)
        self.assertIn(f"HEIGHT = {lp.HEIGHT}", source)
        self.assertEqual(SERIES, before)
        self.assertNotIn("duration_seconds", SERIES["segments"][0])

    def test_plan_summary_has_32_jobs_and_the_exact_timeline(self):
        summary = lp.plan_summary(SERIES)
        self.assertEqual(summary["janction_jobs"], 32)
        self.assertEqual(summary["kie_tasks"], 32)
        self.assertEqual(summary["tts_requests"], 32)
        self.assertEqual(summary["frames_per_clip"], 360)
        self.assertEqual(summary["total_frames"], 11616)
        self.assertEqual(summary["total_seconds"], 484.0)

    def test_plan_command_needs_no_network(self):
        args = SimpleNamespace(series=str(ROOT / "tests" / "fixtures" / "series_8min.json"),
                               out=None, dry_run=True, forma_preview=False)
        with mock.patch.object(lp, "_requests", side_effect=AssertionError("network")), \
                mock.patch.object(pipeline, "_request", side_effect=AssertionError("network")), \
                mock.patch.object(lp.forma_preview, "render_preview",
                                  side_effect=AssertionError("forma")), \
                redirect_stdout(io.StringIO()) as out:
            self.assertEqual(lp.command_plan(args), 0)
        body = json.loads(out.getvalue())
        self.assertEqual(body["segments"], 32)
        self.assertTrue(body["dry_run"])


class PlanFormaPreviewTests(unittest.TestCase):
    def test_plan_forma_preview_writes_the_spec_and_embeds_the_manifest(self):
        manifest = {"render": "proxy.png", "width": 512, "height": 512}
        with tempfile.TemporaryDirectory() as tmp:
            out = str(Path(tmp) / "runs" / SERIES["series_id"] / SERIES["run_id"])
            args = SimpleNamespace(series=str(ROOT / "tests" / "fixtures" / "series_8min.json"),
                                   out=out, dry_run=True, forma_preview=True)
            with mock.patch.object(lp, "validate_run_path"), \
                    mock.patch.object(lp.forma_preview, "render_preview",
                                      return_value=manifest) as render, \
                    redirect_stdout(io.StringIO()) as printed:
                self.assertEqual(lp.command_plan(args), 0)
            spec = json.loads((Path(out) / "forma-preview" / "scene_spec.json")
                              .read_text(encoding="utf8"))
            self.assertEqual(spec["shot_id"], SERIES["segments"][0]["shot_id"])
            self.assertEqual(spec["duration_seconds"], SERIES["segment_seconds"])
            render.assert_called_once()
            self.assertEqual(json.loads(printed.getvalue())["forma_preview"], manifest)

    def test_plan_forma_preview_requires_out(self):
        args = SimpleNamespace(series=str(ROOT / "tests" / "fixtures" / "series_8min.json"),
                               out=None, dry_run=True, forma_preview=True)
        with self.assertRaises(SystemExit):
            lp.command_plan(args)


class CredentialRedactionTests(unittest.TestCase):
    def test_key_is_removed_from_error_text(self):
        with mock.patch.dict(lp.os.environ, {"ELEVENLABS_API_KEY": "bad-secret"}):
            text = lp._redact_credentials("InvalidHeader: bad-secret")
        self.assertNotIn("bad-secret", text)
        self.assertIn("REDACTED", text)

    def test_escaped_newline_variant_is_removed(self):
        with mock.patch.dict(lp.os.environ, {"KIE_API_KEY": "line\nbreak"}):
            text = lp._redact_credentials(r"InvalidHeader: line\nbreak")
        self.assertNotIn(r"line\nbreak", text)
        self.assertIn("REDACTED", text)


class EnvFileTests(unittest.TestCase):
    def test_env_file_sets_missing_variables_without_overriding(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / ".env"
            path.write_text("# comment\nA_KEY='quoted'\nB_KEY=plain\nSET_KEY=file\n",
                            encoding="utf8")
            environ = {"SET_KEY": "process"}
            lp.load_env_file(path, environ)
            self.assertEqual(environ["A_KEY"], "quoted")
            self.assertEqual(environ["B_KEY"], "plain")
            self.assertEqual(environ["SET_KEY"], "process")

    def test_missing_env_file_is_ignored(self):
        environ = {}
        lp.load_env_file(Path(tempfile.gettempdir()) / "absent-ffpmeg-env", environ)
        self.assertEqual(environ, {})


class JanctionBinTests(unittest.TestCase):
    def test_render_command_uses_the_resolved_binary(self):
        spec = {"duration_seconds": 15, "fps": 24, "resolution": [480, 854]}
        with mock.patch.object(pipeline.shutil, "which",
                               return_value=r"C:\bin\janction-render.CMD"):
            command = pipeline.render_command("scene.py", spec, "out", 40)
        self.assertEqual(command[0], r"C:\bin\janction-render.CMD")


class UploadTests(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.object(pipeline, "refuse_paid_execution")
        self.addCleanup(patcher.stop)
        patcher.start()

    def test_remote_names_are_unique_per_run_and_never_use_shot_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "previz_01.mp4"
            path.write_bytes(b"video")
            first = lp._upload_name("uuid-a", 1, 1, path)
            second = lp._upload_name("uuid-b", 1, 1, path)
            self.assertNotEqual(first, second)
            self.assertTrue(first.startswith("uuid-a_01_g1_"))
            self.assertIn(lp._sha256_file(path)[:12], first)

    def test_stored_upload_is_reused_inside_the_safety_window(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "previz_01.mp4"
            path.write_bytes(b"video")
            calls = []

            def upload(p, key, name):
                calls.append(name)
                return "https://tempfile.redpandaai.co/" + name

            uploads = {"uploads": {}}
            first = lp.ensure_reference(uploads, "uuid", 1, path, "k", upload=upload, now=1000, probe=lambda u: True)
            again = lp.ensure_reference(uploads, "uuid", 1, path, "k", upload=upload, now=2000, probe=lambda u: True)
            self.assertEqual(first, again)
            self.assertEqual(len(calls), 1)

    def test_expired_upload_is_refreshed_under_a_new_generation(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "previz_01.mp4"
            path.write_bytes(b"video")
            calls = []

            def upload(p, key, name):
                calls.append(name)
                return "https://tempfile.redpandaai.co/" + name

            uploads = {"uploads": {}}
            first = lp.ensure_reference(uploads, "uuid", 1, path, "k", upload=upload, now=1000, probe=lambda u: True)
            later = 1000 + lp.UPLOAD_TTL_SECONDS + 60
            second = lp.ensure_reference(uploads, "uuid", 1, path, "k", upload=upload, now=later, probe=lambda u: True)
            self.assertNotEqual(first, second)
            self.assertEqual(len(calls), 2)
            self.assertIn("_g2_", calls[1])
            self.assertEqual(uploads["uploads"]["1"]["generation"], 2)

    def test_changed_artifact_forces_a_fresh_upload(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "previz_01.mp4"
            path.write_bytes(b"video")
            calls = []

            def upload(p, key, name):
                calls.append(name)
                return "https://tempfile.redpandaai.co/" + name

            uploads = {"uploads": {}}
            lp.ensure_reference(uploads, "uuid", 1, path, "k", upload=upload, now=1000, probe=lambda u: True)
            path.write_bytes(b"different")
            lp.ensure_reference(uploads, "uuid", 1, path, "k", upload=upload, now=1100, probe=lambda u: True)
            self.assertEqual(len(calls), 2)

    def test_operation_keys_do_not_collide_across_run_uuids(self):
        one = {"run_uuid": "aaaaaaaa-0000-0000-0000-000000000000"}
        two = {"run_uuid": "bbbbbbbb-0000-0000-0000-000000000000"}
        self.assertNotEqual(lp.op_key(one, "kie", 1), lp.op_key(two, "kie", 1))
        self.assertNotEqual(lp.op_key(one, "kie", 1), lp.op_key(one, "kie", 1, attempt=2))


class LedgerTests(unittest.TestCase):
    def setUp(self):
        lp.provider_caps.SPEND_QUALIFICATIONS.clear()
        patcher = mock.patch.object(pipeline, "refuse_paid_execution")
        self.addCleanup(patcher.stop)
        patcher.start()

    def test_reserve_commit_and_spend(self):
        ledger = {"entries": []}
        lp.reserve(ledger, 10.0, "k1", 2.0, "kie", 1)
        lp.commit(ledger, "k1", 1.5)
        state = lp.ledger_state(ledger)
        self.assertEqual(state["spent_usd"], 1.5)
        self.assertEqual(state["reserved_usd"], 0.0)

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

    def test_open_intent_from_a_crash_also_blocks(self):
        ledger = {"entries": []}
        lp.reserve(ledger, 10.0, "k1", 1.0, "kie", 1)
        with self.assertRaises(SystemExit):
            lp.assert_no_unknown(ledger, "kie")

    def test_kie_actual_cost_uses_reported_credits(self):
        self.assertAlmostEqual(lp._kie_actual({"creditsConsumed": 60}, 9.0), 0.30)
        self.assertEqual(lp._kie_actual({}, 9.0), 9.0)

    def test_intent_is_written_before_the_kie_submit(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            ledger_path = run / "ledger.json"
            (run / "previz").mkdir()
            for ordinal in range(1, 33):
                (run / "previz" / f"previz_{ordinal:02d}.mp4").write_bytes(b"v")
            seen = {}

            def create_task(payload, key):
                ledger = json.loads(ledger_path.read_text(encoding="utf8"))
                seen["intent"] = any(e["state"] == "intent" for e in ledger["entries"])
                raise RuntimeError("lost response")

            with mock.patch.object(lp, "previz_ok", return_value=True), \
                    mock.patch.object(lp, "ensure_reference",
                                      return_value="https://tempfile.redpandaai.co/x.mp4"), \
                    mock.patch.object(lp, "ffprobe", return_value={"duration": 15.0}), \
                    mock.patch.dict(lp.provider_caps.SPEND_QUALIFICATIONS,
                                    {(lp.KIE_MODEL, 15.0): "test"}), \
                    mock.patch.object(pipeline, "create_task", side_effect=create_task):
                with self.assertRaises(RuntimeError):
                    lp.stage_clips(run, SERIES, approval, ledger_path, "k")
            self.assertTrue(seen["intent"])
            ledger = json.loads(ledger_path.read_text(encoding="utf8"))
            self.assertIn("unknown", {e["state"] for e in ledger["entries"]})

    def test_overlong_reference_blocks_upload_and_submit(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            ledger_path = run / "ledger.json"
            (run / "previz").mkdir()
            for ordinal in range(1, 33):
                (run / "previz" / f"previz_{ordinal:02d}.mp4").write_bytes(b"v")
            with mock.patch.object(lp, "previz_ok", return_value=True), \
                    mock.patch.object(lp, "ffprobe", return_value={"duration": 15.2}), \
                    mock.patch.dict(lp.provider_caps.SPEND_QUALIFICATIONS,
                                    {(lp.KIE_MODEL, 15.0): "test"}), \
                    mock.patch.object(lp, "ensure_reference") as reference, \
                    mock.patch.object(pipeline, "upload_to_kie") as upload, \
                    mock.patch.object(pipeline, "create_task") as create:
                with self.assertRaisesRegex(lp.provider_caps.CapabilityError,
                                            "reference video"):
                    lp.stage_clips(run, SERIES, approval, ledger_path, "k")
                reference.assert_not_called()
                upload.assert_not_called()
                create.assert_not_called()

    def test_exhausted_retry_is_flagged_by_preflight(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            ledger = lp._read_json(run / "ledger.json")
            for key in (lp.op_key(approval, "kie", 1), lp.op_key(approval, "kie", 1, attempt=2)):
                lp.reserve(ledger, 20.0, key, 0.36, "kie", 1)
                lp.release(ledger, key)
            lp._write_json(run / "ledger.json", ledger)
            with mock.patch.object(lp, "previz_ok", return_value=False), \
                    mock.patch.object(lp, "clip_ok", return_value=False), \
                    mock.patch.object(lp, "voice_binding_ok", return_value=False):
                pending = lp.pending_work(SERIES, run)
                report = lp.preflight_report(SERIES, approval, run_dir=run)
        self.assertEqual(pending["kie_exhausted"], 1)
        # Only shot 1 is exhausted; the other 31 fresh shots still cost two attempts each.
        self.assertEqual(pending["kie_credits"], 31 * 144.0)
        self.assertIn("kie:exhausted", report["failed"])

    def test_terminal_retry_poll_persists_the_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            ledger_path = run / "ledger.json"
            (run / "previz").mkdir()
            for ordinal in range(1, 33):
                (run / "previz" / f"previz_{ordinal:02d}.mp4").write_bytes(b"v")
            ledger = lp._read_json(ledger_path)
            key1, key2 = lp.op_key(approval, "kie", 1), lp.op_key(approval, "kie", 1, attempt=2)
            lp.reserve(ledger, 20.0, key1, 0.36, "kie", 1, 1)
            lp.release(ledger, key1)
            lp.reserve(ledger, 20.0, key2, 0.36, "kie", 1, 2)
            lp.set_provider(ledger, key2, "task-2")
            lp._write_json(ledger_path, ledger)
            with mock.patch.object(lp, "previz_ok", return_value=True), \
                    mock.patch.object(pipeline, "poll_task",
                                      side_effect=RuntimeError("KIE task failed: x")):
                with self.assertRaises(SystemExit):
                    lp.stage_clips(run, SERIES, approval, ledger_path, "k")
            ledger = lp._read_json(ledger_path)
            self.assertEqual(lp.find_entry(ledger, key2)["state"], "failed")

    def test_immediate_terminal_retry_also_persists_failed(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            ledger_path = run / "ledger.json"
            (run / "previz").mkdir()
            for ordinal in range(1, 33):
                (run / "previz" / f"previz_{ordinal:02d}.mp4").write_bytes(b"v")
            ledger = lp._read_json(ledger_path)
            key1 = lp.op_key(approval, "kie", 1)
            lp.reserve(ledger, 20.0, key1, 0.36, "kie", 1, 1)
            lp.release(ledger, key1)
            lp._write_json(ledger_path, ledger)
            key2 = lp.op_key(approval, "kie", 1, attempt=2)
            with mock.patch.object(lp, "previz_ok", return_value=True), \
                    mock.patch.object(lp, "ffprobe", return_value={"duration": 15.0}), \
                    mock.patch.object(lp, "ensure_reference",
                                      return_value="https://tempfile.redpandaai.co/x.mp4"), \
                    mock.patch.dict(lp.provider_caps.SPEND_QUALIFICATIONS,
                                    {(lp.KIE_MODEL, 15.0): "test"}), \
                    mock.patch.object(pipeline, "create_task", return_value="task-2"), \
                    mock.patch.object(pipeline, "poll_task",
                                      side_effect=RuntimeError("KIE task failed: x")):
                with self.assertRaises(SystemExit):
                    lp.stage_clips(run, SERIES, approval, ledger_path, "k")
            ledger = lp._read_json(ledger_path)
            self.assertEqual(lp.find_entry(ledger, key2)["state"], "failed")

    def test_terminal_poll_retry_cannot_reach_upload_unqualified(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            ledger_path = run / "ledger.json"
            (run / "previz").mkdir()
            for ordinal in range(1, 33):
                (run / "previz" / f"previz_{ordinal:02d}.mp4").write_bytes(b"v")
            ledger = json.loads(ledger_path.read_text(encoding="utf8"))
            key1 = lp.op_key(approval, "kie", 1)
            lp.reserve(ledger, 20.0, key1, 0.36, "kie", 1, 1)
            lp.set_provider(ledger, key1, "task-1")
            lp._write_json(ledger_path, ledger)
            with mock.patch.object(lp, "previz_ok", return_value=True), \
                    mock.patch.object(lp, "ffprobe", return_value={"duration": 15.0}), \
                    mock.patch.object(pipeline, "poll_task",
                                      side_effect=RuntimeError("KIE task failed: x")), \
                    mock.patch.object(lp, "ensure_reference") as reference, \
                    mock.patch.object(pipeline, "upload_to_kie") as upload, \
                    mock.patch.object(pipeline, "create_task") as create:
                with self.assertRaises(lp.provider_caps.CapabilityError):
                    lp.stage_clips(run, SERIES, approval, ledger_path, "k")
                reference.assert_not_called()
                upload.assert_not_called()
                create.assert_not_called()


class HardeningTests(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.object(pipeline, "refuse_paid_execution")
        self.addCleanup(patcher.stop)
        patcher.start()

    def test_nan_budget_is_rejected_before_json_parsing(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "series.json"
            text = json.dumps(SERIES).replace('"budget_usd": 20', '"budget_usd": NaN')
            path.write_text(text, encoding="utf8")
            with self.assertRaises(ValueError):
                lp.load_series(path)

    def test_non_finite_state_cannot_be_serialized(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                lp._write_json(Path(tmp) / "state.json", {"usd": float("inf")})

    def test_run_path_must_end_with_series_and_run(self):
        good = lp.validate_run_path("runs/business-collapse-001/2026-11-28-a", SERIES)
        self.assertTrue(str(good).endswith("2026-11-28-a"))
        for bad in ("runs/business-collapse-001/other",
                    "runs/business-collapse-001/2026-11-28-a/../escape",
                    "C:/tmp/outside"):
            with self.assertRaises(ValueError):
                lp.validate_run_path(bad, SERIES)

    def test_unreachable_cached_url_is_refreshed(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "previz_01.mp4"
            path.write_bytes(b"video")
            calls = []

            def upload(p, key, name):
                calls.append(name)
                return "https://tempfile.redpandaai.co/" + name

            uploads = {"uploads": {}}
            lp.ensure_reference(uploads, "uuid", 1, path, "k", upload=upload,
                                now=1000, probe=lambda url: True)
            lp.ensure_reference(uploads, "uuid", 1, path, "k", upload=upload,
                                now=1100, probe=lambda url: False)
            self.assertEqual(len(calls), 2)
            self.assertIn("_g2_", calls[1])

    def test_entirely_black_video_is_flagged(self):
        errors = lp.black_errors([(0.0, 484.0, 484.0)])
        self.assertEqual(len(errors), 1)

    def test_short_video_is_rejected_before_encoding(self):
        probe = {"frames": 288, "fps": 24.0, "width": 480, "height": 854, "duration": 12.0}
        with mock.patch.object(lp, "ffprobe", return_value=probe):
            with self.assertRaises(ValueError):
                lp.normalize_video("short.mp4", "out.mp4")

    def test_normalization_pads_an_acceptable_shortfall_and_verifies(self):
        source = {"frames": 356, "fps": 24.0, "width": 480, "height": 854, "duration": 14.83}
        result = {"frames": 360, "fps": 24.0, "width": 480, "height": 854, "duration": 15.0}
        calls = []

        def fake_run(command, **kwargs):
            calls.append(command)
            return SimpleNamespace(stdout="", stderr="")

        with mock.patch.object(lp, "ffprobe", side_effect=[source, result]), \
                mock.patch.object(lp.subprocess, "run", side_effect=fake_run):
            lp.normalize_video("in.mp4", "out.mp4")
        self.assertTrue(any("tpad=" in str(part) for part in calls[0]))


class ReviewHardeningTests(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.object(pipeline, "refuse_paid_execution")
        self.addCleanup(patcher.stop)
        patcher.start()

    def test_palette_with_trailing_newline_is_rejected_before_spending(self):
        bad = copy.deepcopy(SERIES)
        bad["segments"][0]["palette"]["ground"] = "#112233\n"
        with self.assertRaises(ValueError):
            lp.validate_series(bad, dry_run=True)

    def test_volume_analysis_must_succeed(self):
        fake = SimpleNamespace(stdout="", stderr="mean_volume: -20.0 dB", returncode=1)
        with mock.patch.object(lp.subprocess, "run", return_value=fake):
            with self.assertRaises(ValueError):
                lp.mean_volume("final.mp4")
            self.assertIsNone(lp.integrated_loudness("final.mp4"))

    def test_non_cdn_reference_urls_are_rejected(self):
        self.assertFalse(lp._url_reachable("https://evil.example/x.mp4"))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "previz_01.mp4"
            path.write_bytes(b"video")
            uploads = {"uploads": {}}
            with self.assertRaises(ValueError):
                lp.ensure_reference(
                    uploads, "uuid", 1, path, "k",
                    upload=lambda p, key, name: "https://evil.example/x.mp4",
                    probe=lambda url: True, now=1000,
                )

    def test_previz_binding_detects_substitution(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            (run / "previz").mkdir()
            previz = run / "previz" / "previz_01.mp4"
            previz.write_bytes(b"substituted")
            lp._write_json(run / "long-run.json", {"providers": {"previz": {"01": {
                "job_id": "j_1", "shot_id": "s01",
                "sha256": lp._sha256_bytes(b"original"),
            }}}})
            state, _ = lp.previz_binding(run, SERIES, 1)
            self.assertEqual(state, "mismatch")
            first = SERIES["segments"][0]["shot_id"]
            lp._write_json(run / "long-run.json", {"providers": {"previz": {"01": {
                "job_id": "j_1", "shot_id": first,
                "sha256": lp._sha256_file(previz),
            }}}})
            self.assertEqual(lp.previz_binding(run, SERIES, 1)[0], "ok")

    def test_real_finalization_commits_provider_credits(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            (run / "clips").mkdir()
            key = lp.op_key(approval, "kie", 1)
            ledger = {"entries": [{
                "key": key, "stage": "kie", "ordinal": 1, "attempt": 1,
                "state": "intent", "usd": 0.36, "reserved_usd": 0.36,
                "actual_usd": None, "cost_status": "estimated",
                "provider_id": "task-60",
            }]}
            lp._write_json(run / "ledger.json", ledger)
            with mock.patch.object(pipeline, "poll_task",
                                   return_value=("https://cdn/x.mp4",
                                                 {"creditsConsumed": 60})), \
                    mock.patch.object(pipeline, "download",
                                      side_effect=lambda url, dest: Path(dest).write_bytes(b"clip")), \
                    mock.patch.object(lp, "normalize_video",
                                      side_effect=lambda src, dst: Path(dst).write_bytes(b"clip") or dst), \
                    mock.patch.object(lp, "clip_ok", return_value=True):
                lp._finish_kie_clip(run, SERIES, 1, "task-60", "k", ledger,
                                    run / "ledger.json", key, 0.36)
            self.assertAlmostEqual(ledger["entries"][0]["usd"], 0.30)
            self.assertEqual(ledger["entries"][0]["cost_status"], "provider")
            report = json.loads((run / "long-run.json").read_text(encoding="utf8"))
            self.assertEqual(report["providers"]["kie"]["01"]["task_id"], "task-60")

    def test_failed_attempt_is_recorded_as_failed_and_needs_a_retry(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            key = lp.op_key(approval, "kie", 1)
            ledger = {"entries": [{
                "key": key, "stage": "kie", "ordinal": 1, "attempt": 1,
                "state": "intent", "usd": 0.36, "provider_id": "task-1",
            }]}
            lp._write_json(run / "ledger.json", ledger)
            lp.release(ledger, key)
            lp._write_json(run / "ledger.json", ledger)
            self.assertEqual(ledger["entries"][0]["state"], "failed")
            pending = lp.pending_work(SERIES, run)
            self.assertEqual(pending["kie_tasks"], 32)

    def test_janction_terminal_failure_uses_attempt_two(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            ledger_path = run / "ledger.json"
            calls = []

            def fake_render(scene, work, max_yen, key, estimate_id=None):
                calls.append(key)
                Path(work).mkdir(parents=True, exist_ok=True)
                Path(work, "out.mp4").write_bytes(b"previz")
                if len(calls) == 1:
                    raise lp.JanctionError("failed", "job j_FAIL1 failed")
                return "job j_OK2 done gpu_seconds: 1.5"

            with mock.patch.object(lp, "janction_estimate",
                                   return_value={"yen": 10.0, "estimate_id": "e1"}), \
                    mock.patch.object(lp, "janction_render", side_effect=fake_render), \
                    mock.patch.object(lp, "janction_status",
                                      return_value={"status": "failed",
                                                    "failure": {"charged_yen": 0}}), \
                    mock.patch.object(lp.pipeline, "find_previz",
                                      side_effect=lambda d: Path(d, "out.mp4")), \
                    mock.patch.object(lp, "normalize_video",
                                      side_effect=lambda src, dst: Path(dst).write_bytes(b"p") or dst), \
                    mock.patch.object(lp, "previz_ok",
                                      side_effect=lambda path: Path(path).exists()), \
                    mock.patch.object(lp.subprocess, "run",
                                      return_value=SimpleNamespace(stdout="", stderr="",
                                                                   returncode=0)):
                lp.stage_previz(run, SERIES, approval, ledger_path, 40)

            ledger = json.loads(ledger_path.read_text(encoding="utf8"))
            states = {e["attempt"]: e["state"] for e in ledger["entries"]
                      if e["stage"] == "previz" and e["ordinal"] == 1}
            self.assertEqual(states, {1: "failed", 2: "committed"})
            self.assertEqual(calls[0], lp.op_key(approval, "previz", 1))
            self.assertEqual(calls[1], lp.op_key(approval, "previz", 1, attempt=2))

    def test_janction_unresolved_outcome_does_not_spend_a_retry(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            ledger_path = run / "ledger.json"
            with mock.patch.object(lp, "janction_estimate",
                                   return_value={"yen": 10.0, "estimate_id": "e1"}), \
                    mock.patch.object(lp, "janction_render",
                                      side_effect=lp.JanctionError("timeout", "job j_X1")), \
                    mock.patch.object(lp, "janction_status", return_value=None):
                with self.assertRaises(SystemExit):
                    lp.stage_previz(run, SERIES, approval, ledger_path, 40)
            ledger = json.loads(ledger_path.read_text(encoding="utf8"))
            self.assertEqual(ledger["entries"][0]["state"], "intent")
            self.assertEqual(len(ledger["entries"]), 1)

    def test_failed_report_does_not_overwrite_the_accepted_final_hash(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            final = run / "final.mp4"
            final.write_bytes(b"accepted final")
            good = lp.write_report(run, SERIES, approval)
            accepted = good["final_sha256"]
            final.write_bytes(b"stale replacement")
            failed = lp.write_report(run, SERIES, approval,
                                     status="failed", error="preflight failed")
            self.assertEqual(failed["final_sha256"], accepted)
            self.assertNotEqual(failed["observed_final_sha256"], accepted)

    def test_music_comes_from_the_snapshot_not_the_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            (run / "music.wav").write_bytes(b"stray")
            self.assertIsNone(lp.captured_music(run, SERIES, approval))

    def test_approved_music_is_hash_checked(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp) / "run"
            source = Path(tmp) / "track.wav"
            source.write_bytes(b"music")
            series = copy.deepcopy(SERIES)
            series["music"] = str(source)
            approval = lp.init_run(run, series, 20.0)
            captured = lp.captured_music(run, series, approval)
            self.assertIsNotNone(captured)
            (run / captured.name).write_bytes(b"tampered")
            with self.assertRaises(SystemExit):
                lp.captured_music(run, series, approval)

    def test_charged_terminal_failure_stays_in_spend(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            ledger_path = run / "ledger.json"
            calls = []

            def fake_render(scene, work, max_yen, key, estimate_id=None):
                calls.append(key)
                Path(work).mkdir(parents=True, exist_ok=True)
                Path(work, "out.mp4").write_bytes(b"previz")
                if len(calls) == 1:
                    raise lp.JanctionError("failed", "job j_FAIL1 failed")
                return "job j_OK2 done gpu_seconds: 1.5"

            with mock.patch.object(lp, "janction_estimate",
                                   return_value={"yen": 10.0, "estimate_id": "e1"}), \
                    mock.patch.object(lp, "janction_render", side_effect=fake_render), \
                    mock.patch.object(lp, "janction_status",
                                      return_value={"status": "failed",
                                                    "failure": {"charged_yen": 10}}), \
                    mock.patch.object(lp.pipeline, "find_previz",
                                      side_effect=lambda d: Path(d, "out.mp4")), \
                    mock.patch.object(lp, "normalize_video",
                                      side_effect=lambda src, dst: Path(dst).write_bytes(b"p") or dst), \
                    mock.patch.object(lp, "previz_ok",
                                      side_effect=lambda path: Path(path).exists()), \
                    mock.patch.object(lp.subprocess, "run",
                                      return_value=SimpleNamespace(stdout="", stderr="",
                                                                   returncode=0)):
                lp.stage_previz(run, SERIES, approval, ledger_path, 40)
            ledger = json.loads(ledger_path.read_text(encoding="utf8"))
            failed = [e for e in ledger["entries"]
                      if e["stage"] == "previz" and e["ordinal"] == 1
                      and e["attempt"] == 1][0]
            self.assertEqual(failed["state"], "failed")
            self.assertGreater(failed["usd"], 0)
            self.assertEqual(failed["cost_status"], "provider")

    def test_pending_previz_counts_a_failed_attempt_that_needs_a2(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            key = lp.op_key(approval, "previz", 1)
            lp._write_json(run / "ledger.json", {"entries": [{
                "key": key, "stage": "previz", "ordinal": 1, "attempt": 1,
                "state": "failed", "usd": 0.0, "provider_id": "j_1",
            }]})
            with mock.patch.object(lp, "previz_ok",
                                   side_effect=lambda path: "previz_01" not in str(path)):
                pending = lp.pending_work(SERIES, run)
            self.assertEqual(pending["previz_jobs"], 1)

    def test_tts_dollar_reserve_covers_two_attempts(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            lp.init_run(run, SERIES, 20.0)
            with mock.patch.object(lp, "previz_ok", return_value=True), \
                    mock.patch.object(lp, "clip_ok", return_value=True), \
                    mock.patch.object(lp, "voice_binding_ok", return_value=False):
                pending = lp.pending_work(SERIES, run)
            chars = lp.narration_characters(SERIES)
            self.assertAlmostEqual(pending["voice_characters"], chars * 2)
            self.assertGreaterEqual(pending["usd"],
                                    chars * 2 * lp.TTS_USD_PER_CREDIT - 0.01)

    def test_mixed_separator_network_music_is_rejected(self):
        bad = copy.deepcopy(SERIES)
        bad["music"] = "\\/server/share/track.mp3"
        with self.assertRaises(ValueError):
            lp.validate_series(bad, dry_run=True)

    def test_shot_id_with_trailing_newline_is_rejected(self):
        bad = copy.deepcopy(SERIES)
        bad["segments"][0]["shot_id"] = "s01\n"
        with self.assertRaises(ValueError):
            lp.validate_series(bad, dry_run=True)

    def test_checking_report_does_not_promote_the_candidate_hash(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            final = run / "final.mp4"
            final.write_bytes(b"accepted")
            accepted = lp.write_report(run, SERIES, approval)["final_sha256"]
            final.write_bytes(b"candidate")
            checking = lp.write_report(run, SERIES, approval, status="checking")
            self.assertEqual(checking["final_sha256"], accepted)
            self.assertNotEqual(checking["observed_final_sha256"], accepted)
            promoted = lp.write_report(run, SERIES, approval)
            self.assertEqual(promoted["final_sha256"], lp._sha256_file(final))

    def test_music_must_have_a_decodable_audio_stream(self):
        with mock.patch.object(lp, "_streams", return_value=[{"codec_type": "video"}]):
            self.assertIn("no audio stream", lp.music_problem("m.mp3"))
        with mock.patch.object(lp, "_streams", return_value=[{"codec_type": "audio"}]), \
                mock.patch.object(lp, "ffprobe", return_value={"duration": 0.0}):
            self.assertIn("no duration", lp.music_problem("m.mp3"))
        with mock.patch.object(lp, "_streams", return_value=[{"codec_type": "audio"}]), \
                mock.patch.object(lp, "ffprobe", return_value={"duration": 30.0}):
            self.assertIsNone(lp.music_problem("m.mp3"))

    def test_assembly_manifest_rejects_another_clip_for_the_slot(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            (run / "clips").mkdir()
            (run / "voice").mkdir()
            entries = []
            for i in range(1, 33):
                clip = run / "clips" / f"clip_{i:02d}.mp4"
                clip.write_bytes(b"c%d" % i)
                voice = run / "voice" / f"voice_{i:02d}.mp3"
                voice.write_bytes(b"v%d" % i)
                entries.append({
                    "ordinal": i, "shot_id": SERIES["segments"][i - 1]["shot_id"],
                    "clip": str(clip), "clip_sha256": lp._sha256_file(clip),
                    "voice": str(voice), "voice_sha256": lp._sha256_file(voice),
                })
            lp._write_json(run / "assembly.json", {"segments": entries})
            self.assertEqual(lp.assembly_errors(run, SERIES), [])
            entries[1]["clip"] = str(run / "clips" / "clip_01.mp4")
            lp._write_json(run / "assembly.json", {"segments": entries})
            self.assertTrue(lp.assembly_errors(run, SERIES))

    def test_charged_failure_counts_against_the_budget(self):
        ledger = {"entries": [{
            "key": "k1", "stage": "previz", "ordinal": 1, "attempt": 1,
            "state": "failed", "usd": 0.2, "actual_usd": 0.2,
            "cost_status": "provider",
        }]}
        self.assertAlmostEqual(lp.ledger_state(ledger)["spent_usd"], 0.2)
        with self.assertRaises(lp.BudgetError):
            lp.reserve(ledger, 0.3, "k2", 0.2, "kie", 1)

    def test_palette_with_extra_keys_is_rejected(self):
        bad = copy.deepcopy(SERIES)
        bad["segments"][-1]["palette"]["unused"] = "not-a-colour"
        with self.assertRaises(ValueError):
            lp.validate_series(bad, dry_run=True)

    def test_assembly_manifest_accepts_run_relative_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            (run / "clips").mkdir()
            (run / "voice").mkdir()
            entries = []
            for i in range(1, 33):
                clip = run / "clips" / f"clip_{i:02d}.mp4"
                clip.write_bytes(b"c%d" % i)
                voice = run / "voice" / f"voice_{i:02d}.mp3"
                voice.write_bytes(b"v%d" % i)
                entries.append({
                    "ordinal": i, "shot_id": SERIES["segments"][i - 1]["shot_id"],
                    "clip": f"clips/clip_{i:02d}.mp4",
                    "clip_sha256": lp._sha256_file(clip),
                    "voice": f"voice/voice_{i:02d}.mp3",
                    "voice_sha256": lp._sha256_file(voice),
                })
            lp._write_json(run / "assembly.json", {"segments": entries})
            self.assertEqual(lp.assembly_errors(run, SERIES), [])

    def test_gpu_usage_is_read_from_job_variants(self):
        self.assertEqual(lp._gpu_seconds_from_job({"gpu_seconds": 12.5}), 12.5)
        self.assertEqual(lp._gpu_seconds_from_job({"usage": {"gpu_seconds": 3}}), 3.0)
        self.assertEqual(lp._gpu_seconds_from_job({"result": {"gpuSeconds": 7}}), 7.0)
        self.assertIsNone(lp._gpu_seconds_from_job({}))
        self.assertIsNone(lp._gpu_seconds_from_job(None))

    def test_tts_attempts_use_ledger_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            run_uuid = approval["run_uuid"]
            with mock.patch.object(lp, "voice_binding_ok", return_value=False):
                self.assertEqual(
                    lp.tts_attempts_needed(run, SERIES, {"entries": []}, run_uuid, 1), 2)
                committed = {"entries": [{
                    "key": f"{run_uuid}-tts-01-a1", "stage": "tts", "ordinal": 1,
                    "attempt": 1, "state": "committed", "usd": 0.1,
                }]}
                self.assertEqual(lp.tts_attempts_needed(
                    run, SERIES, committed, run_uuid, 1), 1)
                retried = {"entries": committed["entries"] + [{
                    "key": f"{run_uuid}-tts-01-a2", "stage": "tts", "ordinal": 1,
                    "attempt": 2, "state": "committed", "usd": 0.1,
                }]}
                self.assertEqual(lp.tts_attempts_needed(
                    run, SERIES, retried, run_uuid, 1), 0)

    def test_receipt_survives_media_rejection(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            voice = run / "voice" / "voice_01.mp3"
            voice.parent.mkdir()
            voice.write_bytes(b"audio")
            record = {
                "voices": {"01": {
                    "shot_id": "s01",
                    "narration_sha256": lp._sha256_bytes(
                        SERIES["segments"][0]["narration"].encode("utf8")),
                    "sha256": lp._sha256_file(voice),
                    "duration": 15.2, "attempt": 1, "request_id": "r1",
                }}
            }
            lp._write_json(run / "long-run.json", record)
            with mock.patch.object(lp, "voice_ok", return_value=False):
                self.assertIsNotNone(lp.voice_receipt(run, SERIES, 1))
                self.assertFalse(lp.voice_binding_ok(run, SERIES, 1))

    def test_failed_run_still_writes_a_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            record = lp.write_report(run, SERIES, approval,
                                     status="failed", error="provider exploded")
            self.assertEqual(record["status"], "failed")
            self.assertEqual(record["error"], "provider exploded")
            stored = json.loads((run / "long-run.json").read_text(encoding="utf8"))
            self.assertEqual(stored["status"], "failed")


class CheckHelperTests(unittest.TestCase):
    def test_black_run_in_the_body_is_an_error_but_the_cards_are_not(self):
        self.assertEqual(lp.black_errors([]), [])
        self.assertEqual(lp.black_errors([(0.0, 2.0, 2.0)]), [])
        self.assertEqual(lp.black_errors([(482.0, 484.0, 2.0)]), [])
        self.assertEqual(len(lp.black_errors([(100.0, 105.0, 5.0)])), 1)
        self.assertEqual(len(lp.black_errors([(100.0, 101.5, 1.5)])), 1)
        self.assertEqual(len(lp.black_errors([(1.8, 3.0, 1.2)])), 1)
        self.assertEqual(lp.black_errors([(100.0, 100.4, 0.4)]), [])

    def test_mapping_rejects_duplicated_or_reordered_segments(self):
        expected = ["s01", "s02", "s03"]
        self.assertEqual(lp.mapping_errors(expected, expected), [])
        self.assertEqual(len(lp.mapping_errors(["s02", "s01", "s03"], expected)), 1)
        self.assertEqual(len(lp.mapping_errors(["s01", "s01", "s03"], expected)), 1)
        self.assertEqual(len(lp.mapping_errors([], expected)), 1)

    def test_mean_volume_is_parsed_from_ffmpeg_output(self):
        fake = SimpleNamespace(stdout="", stderr="[Parsed_volumedetect] mean_volume: -23.4 dB", returncode=0)
        with mock.patch.object(lp.subprocess, "run", return_value=fake):
            self.assertEqual(lp.mean_volume("final.mp4"), -23.4)

    def test_silent_audio_is_below_the_floor(self):
        fake = SimpleNamespace(stdout="", stderr="mean_volume: -91.0 dB", returncode=0)
        with mock.patch.object(lp.subprocess, "run", return_value=fake):
            self.assertLessEqual(lp.mean_volume("voice.mp3"), -50.0)

    def test_black_runs_are_parsed(self):
        fake = SimpleNamespace(
            stdout="",
            stderr="[blackdetect @ 0x1] black_start:10 black_end:13 black_duration:3", returncode=0,
        )
        with mock.patch.object(lp.subprocess, "run", return_value=fake):
            self.assertEqual(lp.black_runs("final.mp4"), [(10.0, 13.0, 3.0)])


class MediaCommandTests(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.object(pipeline, "refuse_paid_execution")
        self.addCleanup(patcher.stop)
        patcher.start()

    def test_tts_error_does_not_echo_the_voice_id_url(self):
        response = mock.Mock(status_code=402, reason="Payment Required")
        response.raise_for_status.side_effect = RuntimeError(
            "402 Client Error for url: https://api.elevenlabs.io/v1/text-to-speech/secret-voice-id")
        client = mock.Mock()
        client.post.return_value = response
        series = copy.deepcopy(SERIES)
        series["voice"]["voice_id"] = "secret-voice-id"
        with mock.patch.object(lp, "_requests", return_value=client):
            with self.assertRaises(RuntimeError) as caught:
                lp.elevenlabs_tts(series, "narration", "key")
        message = str(caught.exception)
        self.assertIn("402", message)
        self.assertNotIn("secret-voice-id", message)

    def test_voice_padding_uses_apad_atrim_and_48k(self):
        calls = []

        def fake_run(command, **kwargs):
            calls.append(command)
            return SimpleNamespace(stdout="", stderr="")

        with mock.patch.object(lp.subprocess, "run", side_effect=fake_run):
            lp.normalize_voice("voice.mp3", "voice.wav")
        command = calls[0]
        self.assertIn("apad,atrim=0:15,asetpts=N/SR/TB", command)
        self.assertIn("48000", command)

    def test_concat_caps_the_video_at_11616_frames(self):
        with tempfile.TemporaryDirectory() as tmp:
            parts = []
            for index in range(3):
                part = Path(tmp) / f"p{index}.mp4"
                part.write_bytes(b"x")
                parts.append(part)
            calls = []

            def fake_run(command, **kwargs):
                calls.append(command)
                if command[0] == "ffprobe":
                    return SimpleNamespace(stdout=json.dumps({"streams": [{
                        "codec_type": "video", "codec_name": "h264",
                        "width": lp.WIDTH, "height": lp.HEIGHT,
                        "pix_fmt": "yuv420p", "r_frame_rate": "24/1"}]}), stderr="")
                return SimpleNamespace(stdout="", stderr="")

            with mock.patch.object(lp.subprocess, "run", side_effect=fake_run):
                lp.concat_files(parts, Path(tmp) / "video.mp4",
                                reencode_video=True, frames=lp.TOTAL_FRAMES)
            concat = next(command for command in calls if command[0] == "ffmpeg")
            self.assertIn("-frames:v", concat)
            self.assertEqual(concat[concat.index("-frames:v") + 1], "11616")

    def test_accepted_clip_binding_cannot_be_overwritten_by_local_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            (run / "clips").mkdir()
            clip = run / "clips" / "clip_01.mp4"
            clip.write_bytes(b"replacement footage")
            key = lp.op_key(approval, "kie", 1)
            ledger = {"entries": [{
                "key": key, "stage": "kie", "ordinal": 1, "attempt": 1,
                "state": "committed", "usd": 0.36, "provider_id": "task-1",
            }]}
            lp._write_json(run / "ledger.json", ledger)
            lp._write_json(run / "long-run.json", {"providers": {"kie": {"01": {
                "task_id": "task-1", "shot_id": "s01",
                "sha256": lp._sha256_bytes(b"original accepted clip"),
            }}}})
            with self.assertRaises(SystemExit):
                lp.reconcile_accepted_clip(run, SERIES, 1, approval, ledger,
                                           run / "ledger.json", "k")
            stored = json.loads((run / "long-run.json").read_text(encoding="utf8"))
            self.assertNotEqual(stored["providers"]["kie"]["01"]["sha256"],
                                lp._sha256_file(clip))

    def test_recovery_settles_provider_charge_not_the_reservation(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            (run / "clips").mkdir()
            clip = run / "clips" / "clip_01.mp4"
            clip.write_bytes(b"valid clip")
            key = lp.op_key(approval, "kie", 1)
            ledger = {"entries": [{
                "key": key, "stage": "kie", "ordinal": 1, "attempt": 1,
                "state": "intent", "usd": 0.36, "provider_id": "task-60",
            }]}
            lp._write_json(run / "ledger.json", ledger)
            seen = {}

            def fake_finish(run_dir, series, ordinal, task_id, kie_key, ledger,
                            ledger_path, entry_key, fallback_usd):
                seen["state"] = [e["state"] for e in ledger["entries"]]
                lp.commit(ledger, entry_key, lp._kie_actual({"creditsConsumed": 60},
                                                            fallback_usd))
                lp._write_json(ledger_path, ledger)

            with mock.patch.object(lp, "_finish_kie_clip", side_effect=fake_finish):
                lp.reconcile_accepted_clip(run, SERIES, 1, approval, ledger,
                                           run / "ledger.json", "k")
            self.assertEqual(seen["state"], ["intent"])
            settled = json.loads((run / "ledger.json").read_text(encoding="utf8"))
            self.assertAlmostEqual(settled["entries"][0]["usd"], 0.30)

    def test_card_colour_rejects_lavf_injection(self):
        for bad in ("#000000:x=1", "0x000000", "#GGGGGG", "#00000\n"):
            with self.assertRaises(ValueError):
                lp.make_card("out.mp4", bad)

    def test_fframes_card_binary_is_used_when_configured(self):
        calls = []

        def fake_run(command, **kwargs):
            calls.append(command)
            return mock.Mock()

        with mock.patch.dict(lp.os.environ, {"FFRAMES_CARD_BIN": "title-card.exe"}), \
                mock.patch.object(lp, "_run", side_effect=fake_run), \
                mock.patch.object(lp, "ffprobe", return_value={"frames": lp.CARD_FRAMES}):
            lp.make_card("out.mp4", "#d9c7a3", text="Series", accent="#e05a3f")
        self.assertEqual(calls, [[
            "title-card.exe", "render", "--output", "out.mp4", "--title", "Series",
            "--ground", "#d9c7a3", "--accent", "#e05a3f",
        ]])

    def test_snapshot_tampering_blocks_a_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            lp.init_run(run, SERIES, 20.0)
            snapshot = run / "series.snapshot.json"
            data = json.loads(snapshot.read_text(encoding="utf8"))
            data["title"] = "changed after approval"
            snapshot.write_text(json.dumps(data), encoding="utf8")
            with self.assertRaises(SystemExit):
                lp.load_run(run)


if __name__ == "__main__":
    unittest.main()
