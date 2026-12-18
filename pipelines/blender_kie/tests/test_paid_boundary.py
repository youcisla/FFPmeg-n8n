"""CU01: local-only paid boundary and strict review binding."""

import copy
import hashlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import long_pipeline as lp  # noqa: E402
import pipeline  # noqa: E402
import probe  # noqa: E402
import short_pipeline as sp  # noqa: E402
import video_providers  # noqa: E402

SERIES = json.loads(
    (ROOT / "tests" / "fixtures" / "series_8min.json").read_text(encoding="utf8")
)


def _hash_bytes(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_valid_series(base, series=None, script_text="# script\n"):
    base = Path(base)
    base.mkdir(parents=True, exist_ok=True)
    data = copy.deepcopy(series or SERIES)
    data["voice"]["voice_id"] = "voice-test"
    series_text = json.dumps(data, indent=2) + "\n"
    (base / "series.json").write_text(series_text, encoding="utf8", newline="\n")
    (base / "script.md").write_text(script_text, encoding="utf8", newline="\n")
    return base / "series.json"


def write_review(base, *, verdict="APPROVED", reviewer="Codex (independent)",
                 author="Claude", normalization="LF (CRLF converted to LF before SHA-256)",
                 duplicate=None, omit=(), script_hash=None, series_hash=None):
    base = Path(base)
    script = base / "script.md"
    series = base / "series.json"
    sh = script_hash or _hash_bytes(script)
    jh = series_hash or _hash_bytes(series)
    lines = ["## Review round 1"]
    if author is not None:
        lines.append(f"- Author: {author}")
    if reviewer is not None:
        lines.append(f"- Reviewer: {reviewer}")
    lines.append(f"- Verdict: **{verdict}**")
    if normalization is not None:
        lines.append(f"- Normalization: {normalization}")
    if "script_sha256" not in omit:
        lines.append(f"- Current raw-byte script SHA256: `{sh}`")
    if "series_sha256" not in omit:
        lines.append(f"- Current raw-byte series JSON SHA256: `{jh}`")
    if duplicate == "verdict":
        lines.append("- Verdict: **REVISE**")
    elif duplicate == "reviewer":
        lines.append(f"- Reviewer: {reviewer}")
    elif duplicate == "script_sha256":
        lines.append(f"- Current raw-byte script SHA256: `{sh}`")
    elif duplicate == "series_sha256":
        lines.append(f"- Current raw-byte series JSON SHA256: `{jh}`")
    (base / "REVIEW.md").write_text("\n".join(lines) + "\n", encoding="utf8", newline="\n")


class StrictReviewBindingTests(unittest.TestCase):
    def test_valid_pure_fixture_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture"
            series_path = write_valid_series(base)
            write_review(base)
            binding = lp.validate_review_binding(series_path)
        self.assertEqual(binding["verdict"], "APPROVED")
        self.assertEqual(binding["reviewer"], "Codex (independent)")
        self.assertIn("LF", binding["normalization"])
        self.assertTrue(binding["recorded"])

    def test_missing_review_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture"
            series_path = write_valid_series(base)
            with self.assertRaises(lp.ReviewError):
                lp.validate_review_binding(series_path)

    def test_missing_script_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture"
            series_path = write_valid_series(base)
            write_review(base)
            (base / "script.md").unlink()
            with self.assertRaisesRegex(lp.ReviewError, "script\\.md is missing"):
                lp.validate_review_binding(series_path)

    def test_previous_approved_hashes_are_not_borrowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture"
            series_path = write_valid_series(base)
            write_review(base)
            with (base / "REVIEW.md").open("a", encoding="utf8") as handle:
                handle.write(
                    "\n## Review round 2\n"
                    "- Reviewer: Codex (independent)\n"
                    "- Verdict: **APPROVED**\n"
                    "- Normalization: LF\n"
                )
            with self.assertRaisesRegex(lp.ReviewError, "both explicit"):
                lp.validate_review_binding(series_path)

    def test_latest_incomplete_round_blocks_previous_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture"
            series_path = write_valid_series(base)
            write_review(base)
            with (base / "REVIEW.md").open("a", encoding="utf8") as handle:
                handle.write("\n## Review round 2\n- Verdict: **REVISE**\n")
            with self.assertRaisesRegex(lp.ReviewError, "not APPROVED"):
                lp.validate_review_binding(series_path)

    def test_changed_script_or_series_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture"
            series_path = write_valid_series(base)
            write_review(base)
            (base / "script.md").write_text("# changed\n", encoding="utf8")
            with self.assertRaisesRegex(lp.ReviewError, "changed since the APPROVED"):
                lp.validate_review_binding(series_path)

            (base / "script.md").write_text("# script\n", encoding="utf8")
            (base / "series.json").write_text("{}\n", encoding="utf8")
            with self.assertRaisesRegex(lp.ReviewError, "changed since the APPROVED"):
                lp.validate_review_binding(series_path)

    def test_missing_reviewer_or_normalization_refused(self):
        for kwargs, pattern in (
            ({"reviewer": None}, "independent reviewer"),
            ({"reviewer": "not yet assigned"}, "independent reviewer"),
            ({"normalization": None}, "normalization"),
            ({"reviewer": "Claude", "author": "Claude"}, "independent of the author"),
        ):
            with tempfile.TemporaryDirectory() as tmp:
                base = Path(tmp) / "series" / "fixture"
                series_path = write_valid_series(base)
                write_review(base, **kwargs)
                with self.assertRaisesRegex(lp.ReviewError, pattern):
                    lp.validate_review_binding(series_path)

    def test_duplicate_fields_refused(self):
        for duplicate in ("verdict", "reviewer", "script_sha256", "series_sha256"):
            with tempfile.TemporaryDirectory() as tmp:
                base = Path(tmp) / "series" / "fixture"
                series_path = write_valid_series(base)
                write_review(base, duplicate=duplicate)
                with self.assertRaisesRegex(lp.ReviewError, "duplicate fields"):
                    lp.validate_review_binding(series_path)

    def test_no_hashes_are_computed_from_current_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture"
            series_path = write_valid_series(base)
            write_review(base, omit=("series_sha256",))
            with self.assertRaisesRegex(lp.ReviewError, "both explicit"):
                lp.validate_review_binding(series_path)

    def test_symlink_review_input_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture"
            series_path = write_valid_series(base)
            write_review(base)
            real = base / "real_script.md"
            (base / "script.md").rename(real)
            try:
                os.symlink(real, base / "script.md")
            except OSError:
                self.skipTest("symlinks unavailable on this platform")
            with self.assertRaisesRegex(lp.ReviewError, "symlink"):
                lp.validate_review_binding(series_path)

    def test_junction_review_directory_refused_on_windows(self):
        if os.name != "nt":
            self.skipTest("Windows junction test")
        with tempfile.TemporaryDirectory() as tmp:
            real = Path(tmp) / "series" / "fixture"
            write_valid_series(real)
            write_review(real)
            link = Path(tmp) / "series" / "junction"
            try:
                import _winapi
                _winapi.CreateJunction(str(real), str(link))
            except (ImportError, AttributeError, OSError):
                self.skipTest("junctions unavailable")
            try:
                with self.assertRaisesRegex(lp.ReviewError, "symlink or junction"):
                    lp.validate_review_binding(link / "series.json")
            finally:
                try:
                    os.rmdir(link)
                except OSError:
                    pass

    def test_headingless_legacy_review_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture"
            series_path = write_valid_series(base)
            write_review(base)
            text = (base / "REVIEW.md").read_text(encoding="utf8").replace(
                "## Review round 1\n", "")
            (base / "REVIEW.md").write_text(text, encoding="utf8", newline="\n")
            with self.assertRaisesRegex(lp.ReviewError, "explicit round heading"):
                lp.validate_review_binding(series_path)

    def test_unrecognized_normalization_refused(self):
        for wording in ("whatever", "raw bytes", "CRLF", "no conversion"):
            with tempfile.TemporaryDirectory() as tmp:
                base = Path(tmp) / "series" / "fixture"
                series_path = write_valid_series(base)
                write_review(base, normalization=wording)
                with self.assertRaisesRegex(lp.ReviewError, "LF normalization"):
                    lp.validate_review_binding(series_path)

    def test_missing_or_placeholder_author_refused(self):
        for author in (None, "", "TBD", "anonymous"):
            with tempfile.TemporaryDirectory() as tmp:
                base = Path(tmp) / "series" / "fixture"
                series_path = write_valid_series(base)
                write_review(base, author=author)
                with self.assertRaisesRegex(lp.ReviewError, "verified author"):
                    lp.validate_review_binding(series_path)

    def test_reviewer_and_author_compared_without_qualifiers(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture"
            series_path = write_valid_series(base)
            write_review(base, reviewer="Claude (independent)", author="Claude")
            with self.assertRaisesRegex(lp.ReviewError, "independent of the author"):
                lp.validate_review_binding(series_path)

    def test_zero_digest_does_not_match_current_inputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture"
            series_path = write_valid_series(base)
            write_review(base, script_hash="0" * 64, series_hash="0" * 64)
            with self.assertRaisesRegex(lp.ReviewError, "changed since the APPROVED"):
                lp.validate_review_binding(series_path)


class ZeroSpendBoundaryTests(unittest.TestCase):
    def _render_args(self, series_path):
        return SimpleNamespace(
            series=str(series_path),
            out=f"runs/{SERIES['series_id']}/{SERIES['run_id']}",
            approve_budget=10.0,
            previz_provider="janction",
            max_yen=40,
        )

    def test_valid_review_still_cannot_render(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture"
            series_path = write_valid_series(base)
            write_review(base)
            old = os.getcwd()
            os.chdir(tmp)
            try:
                with mock.patch.object(lp.subprocess, "run",
                                       side_effect=AssertionError("process")), \
                        mock.patch.object(lp, "janction_estimate",
                                          side_effect=AssertionError("janction")), \
                        mock.patch.object(lp, "ensure_reference",
                                          side_effect=AssertionError("upload")), \
                        mock.patch.object(pipeline, "_request",
                                          side_effect=AssertionError("network")):
                    with self.assertRaises(SystemExit) as caught:
                        lp.command_render(self._render_args(series_path))
            finally:
                os.chdir(old)
            self.assertIn("local-only", str(caught.exception))
            self.assertFalse(
                (Path(tmp) / "runs" / SERIES["series_id"] / SERIES["run_id"]).exists()
            )

    def test_short_delegation_refuses_before_live_calls(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture"
            series_path = write_valid_series(base)
            write_review(base)
            old = os.getcwd()
            os.chdir(tmp)
            try:
                with mock.patch.object(lp.subprocess, "run",
                                       side_effect=AssertionError("process")), \
                        mock.patch.object(pipeline, "_request",
                                          side_effect=AssertionError("network")):
                    with self.assertRaises(SystemExit) as caught:
                        sp.main(["render", "--series", str(series_path),
                                 "--out", f"runs/{SERIES['series_id']}/{SERIES['run_id']}",
                                 "--approve-budget", "10", "--max-yen", "40"])
            finally:
                os.chdir(old)
            self.assertIn("local-only", str(caught.exception))

    def test_resume_refuses_before_loading_or_mutating_ledger(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp) / "run"
            run.mkdir()
            ledger = run / "ledger.json"
            original = {"entries": [{"key": "k", "state": "intent"}]}
            ledger.write_text(json.dumps(original), encoding="utf8")
            with mock.patch.object(lp, "load_run",
                                   side_effect=AssertionError("load_run")):
                with self.assertRaises(SystemExit) as caught:
                    lp.command_resume(SimpleNamespace(run=str(run)))
            self.assertIn("local-only", str(caught.exception))
            self.assertEqual(json.loads(ledger.read_text(encoding="utf8")), original)

    def test_pipeline_transport_helpers_refuse_without_network(self):
        with mock.patch.object(pipeline, "_request",
                               side_effect=AssertionError("network")):
            calls = [
                lambda: pipeline.upload_to_kie("missing.mp4", "k"),
                lambda: pipeline.create_task({"x": 1}, "k"),
                lambda: pipeline.poll_task("task-1", "k"),
                lambda: pipeline.download("https://example.invalid/x", "out.bin"),
            ]
            for call in calls:
                with self.assertRaises(pipeline.PaidExecutionDisabled):
                    call()

    def test_kie_adapter_refuses_directly(self):
        adapter = video_providers.KieAdapter("k")
        with mock.patch.object(pipeline, "_request",
                               side_effect=AssertionError("network")), \
                mock.patch.object(pipeline, "create_task") as create, \
                mock.patch.object(pipeline, "poll_task") as poll:
            with self.assertRaises(pipeline.PaidExecutionDisabled):
                adapter.submit({"x": 1}, "k")
            with self.assertRaises(pipeline.PaidExecutionDisabled):
                adapter.poll("task-1", "k")
        create.assert_not_called()
        poll.assert_not_called()

    def test_probe_main_live_refuses_before_env_or_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(probe.core, "load_env_file",
                                   side_effect=AssertionError("env")), \
                    mock.patch.object(pipeline, "_request",
                                      side_effect=AssertionError("network")):
                code = probe.main([
                    "--model", "bytedance/seedance-2-mini",
                    "--seconds", "15",
                    "--approval", str(Path(tmp) / "missing.json"),
                    "--out", tmp,
                    "--live",
                ])
        self.assertEqual(code, 3)

    def test_run_probe_live_refuses_before_reservation_or_submit(self):
        transport = video_providers.MockProvider()
        approval = {
            "verdict": "APPROVED", "run_uuid": "run-1", "plan_sha256": "c" * 64,
            "model": "bytedance/seedance-2-mini", "seconds": 15, "budget_usd": 0.2,
        }
        ledger = {"entries": []}
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(pipeline.PaidExecutionDisabled):
                probe.run_probe(
                    "bytedance/seedance-2-mini", 15, transport, approval,
                    ledger, tmp, live=True,
                )
        self.assertEqual(ledger["entries"], [])
        self.assertEqual(transport.submitted, [])

    def test_direct_paid_functions_refuse_before_any_transport_or_process(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp) / "run"
            run.mkdir()
            upload = mock.Mock()
            probe_url = mock.Mock(return_value=True)
            with mock.patch.object(pipeline, "_request",
                                   side_effect=AssertionError("network")) as request, \
                    mock.patch.object(lp.subprocess, "Popen",
                                      side_effect=AssertionError("popen")) as popen, \
                    mock.patch.object(lp.subprocess, "run",
                                      side_effect=AssertionError("run")) as run_proc:
                calls = [
                    lambda: lp.elevenlabs_tts(SERIES, "text", "key"),
                    lambda: lp.elevenlabs_account("key"),
                    lambda: lp.elevenlabs_tier("key"),
                    lambda: lp.elevenlabs_remaining("key"),
                    lambda: lp.kie_credits("key"),
                    lambda: lp.janction_balance_yen(),
                    lambda: lp.janction_estimate("scene.py", 40),
                    lambda: lp.janction_status("job-1"),
                    lambda: lp.janction_render("scene.py", tmp, 40, "idem"),
                    lambda: lp.recover_previz(run, SERIES, 1, "job-1", {"entries": []},
                                              run / "ledger.json", "k", {"note": {}}),
                    lambda: lp.ensure_reference({"uploads": {}}, "uuid", 1,
                                                Path(tmp) / "p.mp4", "key",
                                                upload=upload, now=1000, probe=probe_url),
                    lambda: lp._url_reachable("https://tempfile.redpandaai.co/x.mp4"),
                ]
                for call in calls:
                    with self.assertRaises(pipeline.PaidExecutionDisabled):
                        call()
                with mock.patch.object(pipeline, "refuse_paid_execution") as refused:
                    self.assertFalse(lp._url_reachable("https://evil.example/x.mp4"))
                refused.assert_not_called()
            request.assert_not_called()
            popen.assert_not_called()
            run_proc.assert_not_called()
            upload.assert_not_called()
            probe_url.assert_not_called()

    def test_stage_functions_refuse_before_side_effects(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp) / "run"
            run.mkdir()
            ledger = run / "ledger.json"
            approval = {"previz_provider": "janction",
                        "approved_budget_usd": 10.0, "run_uuid": "u"}
            with mock.patch.object(lp, "janction_estimate") as estimate, \
                    mock.patch.object(lp, "janction_render") as render, \
                    mock.patch.object(lp, "elevenlabs_remaining") as remaining, \
                    mock.patch.object(lp, "ensure_reference") as reference, \
                    mock.patch.object(pipeline, "create_task") as create, \
                    mock.patch.object(pipeline, "upload_to_kie") as upload, \
                    mock.patch.object(pipeline, "_request",
                                      side_effect=AssertionError("network")), \
                    mock.patch.object(lp.subprocess, "Popen",
                                      side_effect=AssertionError("popen")), \
                    mock.patch.object(lp.subprocess, "run",
                                      side_effect=AssertionError("run")):
                for call, directory in (
                        (lambda: lp.stage_previz(run, SERIES, approval, ledger, 40), "previz"),
                        (lambda: lp.stage_voice(run, SERIES, approval, ledger, "key"), "voice"),
                        (lambda: lp.stage_clips(run, SERIES, approval, ledger, "key"), "clips")):
                    with self.assertRaises(pipeline.PaidExecutionDisabled):
                        call()
                    self.assertFalse((run / directory).exists())
                for mocked in (estimate, render, remaining, reference, create, upload):
                    mocked.assert_not_called()
            self.assertFalse(ledger.exists())

    def test_cli_live_commands_refuse_without_loading_env_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "series" / "fixture"
            series_path = write_valid_series(base)
            write_review(base)
            out = Path(tmp) / "runs" / SERIES["series_id"] / SERIES["run_id"]
            out_arg = f"runs/{SERIES['series_id']}/{SERIES['run_id']}"
            old = os.getcwd()
            os.chdir(tmp)
            try:
                with mock.patch.object(lp, "load_env_file",
                                       side_effect=AssertionError("env")) as env_loader, \
                        mock.patch.object(pipeline, "_request",
                                          side_effect=AssertionError("network")), \
                        mock.patch.object(lp.subprocess, "Popen",
                                          side_effect=AssertionError("popen")), \
                        mock.patch.object(lp.subprocess, "run",
                                          side_effect=AssertionError("run")):
                    with self.assertRaises(SystemExit) as long_render:
                        lp.main(["render", "--series", str(series_path), "--out", out_arg,
                                 "--approve-budget", "10", "--max-yen", "40"])
                    with self.assertRaises(SystemExit) as long_resume:
                        lp.main(["resume", "--run", str(Path(tmp) / "missing-run")])
                    with self.assertRaises(SystemExit) as short_render:
                        sp.main(["render", "--series", str(series_path), "--out", out_arg,
                                 "--approve-budget", "10", "--max-yen", "40"])
                    with self.assertRaises(SystemExit) as short_resume:
                        sp.main(["resume", "--run", str(Path(tmp) / "missing-run")])
            finally:
                os.chdir(old)
            for caught in (long_render, long_resume, short_render, short_resume):
                self.assertIn("local-only", str(caught.exception))
            env_loader.assert_not_called()
            self.assertFalse(out.exists())

    def test_run_probe_refuses_paid_transport_before_reservation(self):
        adapter = video_providers.KieAdapter("k")
        approval = {
            "verdict": "APPROVED", "run_uuid": "run-1", "plan_sha256": "c" * 64,
            "model": "bytedance/seedance-2-mini", "seconds": 15, "budget_usd": 0.2,
        }
        ledger = {"entries": []}
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(pipeline, "_request",
                                   side_effect=AssertionError("network")):
                with self.assertRaises(pipeline.PaidExecutionDisabled):
                    probe.run_probe("bytedance/seedance-2-mini", 15, adapter, approval,
                                    ledger, tmp, live=False, api_key="k")
            self.assertEqual(ledger["entries"], [])
            self.assertEqual(list(Path(tmp).iterdir()), [])

    def test_preflight_and_dashboard_probe_do_not_touch_providers(self):
        import importlib.util
        dashboard_probe = ROOT.parents[1] / "dashboard" / "probe.py"
        spec = importlib.util.spec_from_file_location("ffpmeg_dashboard_probe", dashboard_probe)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        series_path = ROOT / "tests" / "fixtures" / "series_8min.json"
        env = {"KIE_API_KEY": "k", "ELEVENLABS_API_KEY": "e",
               "JANCTION_RENDER_API_KEY": "j"}
        with mock.patch.dict(os.environ, env), \
                mock.patch.object(pipeline, "_request",
                                  side_effect=AssertionError("network")) as request, \
                mock.patch.object(lp.subprocess, "Popen",
                                  side_effect=AssertionError("popen")) as popen, \
                mock.patch.object(lp.subprocess, "run",
                                  side_effect=AssertionError("run")) as run_proc, \
                mock.patch.object(lp, "load_env_file",
                                  side_effect=AssertionError("env")) as env_loader:
            with tempfile.TemporaryDirectory() as tmp:
                report = lp.preflight_report(lp.load_series(series_path), run_dir=tmp,
                                             provider="sculta")
            dashboard_report = module.preflight(str(series_path), provider="sculta")
        self.assertIn("checks", report)
        self.assertIn("checks", dashboard_report)
        request.assert_not_called()
        popen.assert_not_called()
        run_proc.assert_not_called()
        env_loader.assert_not_called()

    def test_timeout_after_reservation_blocks_duplicate_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            approval = lp.init_run(run, SERIES, 20.0)
            ledger_path = run / "ledger.json"
            (run / "previz").mkdir()
            for ordinal in range(1, 33):
                (run / "previz" / f"previz_{ordinal:02d}.mp4").write_bytes(b"v")
            calls = []

            def create_task(payload, key):
                calls.append(key)
                raise TimeoutError("provider timeout after send")

            with mock.patch.object(pipeline, "refuse_paid_execution"), \
                    mock.patch.object(lp, "previz_ok", return_value=True), \
                    mock.patch.object(lp, "ensure_reference",
                                      return_value="https://tempfile.redpandaai.co/x.mp4"), \
                    mock.patch.object(lp, "ffprobe", return_value={"duration": 15.0}), \
                    mock.patch.dict(lp.provider_caps.SPEND_QUALIFICATIONS,
                                    {(lp.KIE_MODEL, 15.0): "test"}), \
                    mock.patch.object(pipeline, "create_task", side_effect=create_task):
                with self.assertRaises(TimeoutError):
                    lp.stage_clips(run, SERIES, approval, ledger_path, "k")
                with self.assertRaises(SystemExit):
                    lp.stage_clips(run, SERIES, approval, ledger_path, "k")
            self.assertEqual(len(calls), 1)
            ledger = json.loads(ledger_path.read_text(encoding="utf8"))
            matching = [entry for entry in ledger["entries"] if entry["stage"] == "kie"]
            self.assertEqual(len(matching), 1)
            self.assertEqual(matching[0]["state"], "unknown")

    def test_zero_and_nan_inputs_refused_before_reservation(self):
        ledger = {"entries": []}
        with self.assertRaises(ValueError):
            lp.reserve(ledger, float("nan"), "k1", 1.0, "kie", 1)
        with self.assertRaises(ValueError):
            lp.reserve(ledger, 10.0, "k2", float("nan"), "kie", 1)
        self.assertEqual(ledger["entries"], [])
        approval = {"verdict": "APPROVED", "run_uuid": "run-1", "plan_sha256": "c" * 64,
                    "model": "bytedance/seedance-2-mini", "seconds": 15,
                    "budget_usd": float("nan")}
        transport = video_providers.MockProvider()
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(probe.ProbeError):
                probe.run_probe("bytedance/seedance-2-mini", 15, transport, approval,
                                ledger, tmp, live=False)
        self.assertEqual(ledger["entries"], [])
        self.assertEqual(transport.submitted, [])


if __name__ == "__main__":
    unittest.main()
