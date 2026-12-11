"""Worker boundary idempotency/auth and the v2 CLI verbs behind the dashboard (P6)."""

import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import long_pipeline as core  # noqa: E402
import shot_state  # noqa: E402
import v2_cli  # noqa: E402
import worker_gateway  # noqa: E402

SECRET = "worker-secret"
PLAN = "b" * 64
APPROVAL = {"run_uuid": "run-1", "verdict": "APPROVED",
            "plan_sha256": PLAN, "budget_usd": 1.0}


def request(**overrides):
    body = {"request_id": "req-1", "series_id": "series-1", "run_id": "run-1",
            "prompt": "shelves", "model": "mock", "seconds": 15,
            "reference_url": "https://tempfile.redpandaai.co/x.mp4",
            "reference_seconds": 15, "budget_usd": 1.0, "approval": dict(APPROVAL),
            "token": SECRET}
    body.update(overrides)
    return body


class FakeProvider:
    name = "fake"

    def __init__(self, fail_submit=False, poll_results=("success",)):
        self.fail_submit = fail_submit
        self.poll_results = list(poll_results)
        self.submits = 0
        self.polls = 0

    def quote(self, model, seconds, ref_seconds):
        return {"reservation_usd": 0.02}

    def payload(self, prompt, model, seconds, video_url):
        return {"model": model, "input": {"prompt": prompt, "duration": seconds}}

    def submit(self, payload, key):
        self.submits += 1
        if self.fail_submit:
            raise RuntimeError("submit exploded")
        return "task-" + str(self.submits)

    def poll(self, task_id, key):
        self.polls += 1
        outcome = self.poll_results[min(self.polls - 1, len(self.poll_results) - 1)]
        if outcome == "success":
            return "https://example/clip.mp4", {"creditsConsumed": 72}
        raise RuntimeError("provider died")


class WorkerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = Path(self.tmp.name)
        self.ledger = {"entries": []}
        self.provider = FakeProvider()

    def tearDown(self):
        self.tmp.cleanup()

    def handle(self, provider=None, **overrides):
        return worker_gateway.handle(request(**overrides), SECRET, self.store,
                                     provider or self.provider, self.ledger, 1.0)

    def test_auth_and_binding(self):
        with self.assertRaises(worker_gateway.AuthError):
            self.handle(token="wrong")
        with self.assertRaises(worker_gateway.BindingError):
            self.handle(approval={**APPROVAL, "run_uuid": "other"})
        with self.assertRaises(worker_gateway.BindingError):
            self.handle(approval={**APPROVAL, "budget_usd": 5.0})
        self.assertEqual(self.provider.submits, 0)
        self.assertEqual(self.ledger["entries"], [])

    def test_duplicate_delivery_never_double_submits(self):
        first = self.handle()
        self.assertEqual(first["state"], "completed")
        second = self.handle()
        self.assertTrue(second["replayed"])
        self.assertEqual(self.provider.submits, 1)
        self.assertEqual(len(self.ledger["entries"]), 1)
        self.assertEqual(self.ledger["entries"][0]["state"], "committed")

    def test_death_before_task_id_refuses_resubmit(self):
        crashed = FakeProvider(fail_submit=True)
        with self.assertRaisesRegex(RuntimeError, "submit exploded"):
            self.handle(provider=crashed)
        replay = self.handle()
        self.assertTrue(replay["ambiguous"])
        self.assertEqual(replay["state"], "in_flight")
        self.assertEqual(self.provider.submits, 0)

    def test_restart_recovers_recorded_task_without_submitting(self):
        self.handle()  # writes completed; rewrite to simulate a restart after submit
        path = worker_gateway._path(self.store, "req-1")
        record = json.loads(path.read_text(encoding="utf8"))
        record.update({"state": "submitted", "task_id": "task-9"})
        core._write_json(path, record)
        self.ledger = {"entries": []}
        core.reserve(self.ledger, 1.0, record["key"], 0.02, "kie", 0)
        self.provider.submits = 0
        recovered = self.handle()
        self.assertEqual(recovered["state"], "completed")
        self.assertEqual(self.provider.submits, 0)
        self.assertEqual(self.ledger["entries"][0]["state"], "committed")

    def test_cancel_after_submit_reconciles_without_second_submit(self):
        self.handle()
        path = worker_gateway._path(self.store, "req-1")
        record = json.loads(path.read_text(encoding="utf8"))
        record.update({"state": "submitted", "task_id": "task-9"})
        core._write_json(path, record)
        self.ledger = {"entries": []}
        core.reserve(self.ledger, 1.0, record["key"], 0.02, "kie", 0)
        self.provider.submits = 0
        cancelled = worker_gateway.cancel("req-1", self.store, self.provider, self.ledger)
        self.assertEqual(cancelled["state"], "completed")
        self.assertEqual(self.provider.submits, 0)
        self.assertEqual(self.ledger["entries"][0]["state"], "committed")

    def test_cancel_in_flight_marks_unknown_and_reconcile_closes_it(self):
        crashed = FakeProvider(fail_submit=True)
        with self.assertRaises(RuntimeError):
            self.handle(provider=crashed)
        record = worker_gateway.cancel("req-1", self.store, self.provider, self.ledger)
        self.assertEqual(record["state"], "needs_reconcile")
        self.assertEqual(self.ledger["entries"][0]["state"], "unknown")
        closed = worker_gateway.reconcile("req-1", self.store, self.ledger,
                                          "failed", 0.02, "statement line 4")
        self.assertEqual(closed["state"], "reconciled")
        self.assertEqual(self.ledger["entries"][0]["state"], "failed")
        self.assertEqual(self.ledger["entries"][0]["usd"], 0.02)


def make_video(path, seconds, color="red"):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
        f"color=c={color}:s=480x854:r=24:d={seconds}",
        "-frames:v", str(int(seconds * 24)), "-c:v", "libx264",
        "-pix_fmt", "yuv420p", "-r", "24", str(path),
    ], check=True, capture_output=True)
    return path


def test_ir():
    return {"schema_version": 2,
            "project": {"id": "p6-test", "title": "P6 Test", "fps": 24},
            "characters": [], "props": [],
            "locations": [{"id": "room", "name": "Room", "description": ""}],
            "shots": [{"id": "s01", "duration_seconds": 4, "location": "room",
                       "prompt": "a room", "camera": {"path": "static"},
                       "palette": {"ground": "#112233", "subject": "#445566",
                                   "accent": "#778899"}}]}


class CliTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.run = Path(self.tmp.name) / "run"
        self.run.mkdir()
        self.ir_path = Path(self.tmp.name) / "ir.json"
        self.ir = test_ir()
        self.ir_path.write_text(json.dumps(self.ir), encoding="utf8")
        self.shot = self.ir["shots"][0]
        self.inputs = shot_state.shot_inputs_sha256(self.shot, core.KIE_MODEL)

    def tearDown(self):
        self.tmp.cleanup()

    def cli(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = v2_cli.main(list(args))
        return code, json.loads(out.getvalue()) if out.getvalue().strip() else {}

    def promote_and_approve(self, clip_seconds=4):
        clip = make_video(self.run / "source.mp4", clip_seconds)
        code, _ = self.cli("promote", "--run", str(self.run), "--ir", str(self.ir_path),
                           "--shot", "s01", "--clip", str(clip), "--usd", "0.02",
                           "--cap", "1.0")
        self.assertEqual(code, 0)
        code, _ = self.cli("approve-shot", "--run", str(self.run),
                           "--ir", str(self.ir_path), "--shot", "s01",
                           "--reviewer", "me", "--verdict", "APPROVED")
        self.assertEqual(code, 0)

    def test_timeline_reflects_approval_state(self):
        code, before = self.cli("timeline", "--run", str(self.run),
                                "--ir", str(self.ir_path))
        self.assertEqual(code, 0)
        self.assertFalse(before["shots"][0]["approved"])
        self.assertFalse(before["all_shots_approved"])
        self.promote_and_approve()
        code, after = self.cli("timeline", "--run", str(self.run),
                               "--ir", str(self.ir_path))
        self.assertTrue(after["shots"][0]["approved"])
        self.assertEqual(after["shots"][0]["attempts"][0]["attempt"], 1)

    def test_media_gate_serves_only_approved_artifacts(self):
        candidate = self.run / "shots" / "s01" / "candidate.mp4"
        clip = make_video(self.run / "source.mp4", 4)
        code, _ = self.cli("promote", "--run", str(self.run), "--ir", str(self.ir_path),
                           "--shot", "s01", "--clip", str(clip), "--usd", "0.02",
                           "--cap", "1.0")
        code, _ = self.cli("media-gate", "--run", str(self.run), "--ir",
                           str(self.ir_path), "--file", str(candidate))
        self.assertEqual(code, 2, "unapproved candidate must be refused")
        self.cli("approve-shot", "--run", str(self.run), "--ir", str(self.ir_path),
                 "--shot", "s01", "--reviewer", "me", "--verdict", "APPROVED")
        code, payload = self.cli("media-gate", "--run", str(self.run), "--ir",
                                 str(self.ir_path), "--file", str(candidate))
        self.assertEqual(code, 0)
        self.assertTrue(payload["allow"])
        outside = Path(self.tmp.name) / "outside.mp4"
        make_video(outside, 4)
        code, _ = self.cli("media-gate", "--run", str(self.run), "--ir",
                           str(self.ir_path), "--file", str(outside))
        self.assertEqual(code, 2, "paths outside the run must be refused")

    def test_assemble_and_check_require_final_approval(self):
        self.promote_and_approve()
        code, payload = self.cli("assemble", "--run", str(self.run),
                                 "--ir", str(self.ir_path))
        self.assertEqual(code, 0)
        code, payload = self.cli("check", "--run", str(self.run),
                                 "--ir", str(self.ir_path))
        self.assertEqual(code, 1, "unapproved final video must fail the check")
        self.cli("approve-final", "--run", str(self.run), "--file",
                 str(self.run / "sequence.mp4"), "--reviewer", "me")
        code, payload = self.cli("check", "--run", str(self.run),
                                 "--ir", str(self.ir_path))
        self.assertEqual(code, 0)
        self.assertTrue(payload["ok"])


if __name__ == "__main__":
    unittest.main()
