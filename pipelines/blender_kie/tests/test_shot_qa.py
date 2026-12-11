"""Deterministic metrics, rubric, per-shot approval/regen and variable-duration assembly."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import assembly_v2  # noqa: E402
import long_pipeline as core  # noqa: E402
import shot_metrics  # noqa: E402
import shot_review  # noqa: E402
import shot_state  # noqa: E402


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


def evaluation(score=4, confidence=0.9):
    entry = {"score": score, "confidence": confidence, "rationale": "looks fine"}
    return {"evaluator": "fake", "model": "fake-1", "prompt_sha256": "a" * 64,
            "scores": {criterion: dict(entry) for criterion in shot_review.CRITERIA}}


def test_ir(durations=(4, 5), transition="cut"):
    shots = []
    for index, duration in enumerate(durations, start=1):
        shots.append({
            "id": f"s{index:02d}",
            "duration_seconds": duration,
            "location": "room",
            "prompt": "a room",
            "camera": {"path": "static"},
            "palette": {"ground": "#112233", "subject": "#445566", "accent": "#778899"},
            "transition": transition,
        })
    return {"schema_version": 2,
            "project": {"id": "p5-test", "title": "P5 Test", "fps": 24},
            "characters": [], "props": [],
            "locations": [{"id": "room", "name": "Room", "description": ""}],
            "shots": shots}


class MetricsTests(unittest.TestCase):
    def probe(self, path):
        return {"frames": 96, "duration": 4.0, "fps": 24.0, "width": 480, "height": 854}

    def test_collect_is_repeatable(self):
        kwargs = {"probe": self.probe, "black_runs": lambda path: [(0.0, 0.5)],
                  "loudness": lambda path: -14.2, "volume": lambda path: -18.0}
        first = shot_metrics.collect("clip.mp4", **kwargs)
        second = shot_metrics.collect("clip.mp4", **kwargs)
        self.assertEqual(first, second)
        self.assertEqual(first["black_seconds"], 0.5)
        self.assertEqual(first["frames"], 96)

    def test_compare_reports_contract_mismatch(self):
        actual = {"frames": 96, "duration": 4.0, "fps": 24.0, "width": 480, "height": 854}
        self.assertEqual(shot_metrics.compare({"frames": 96}, actual), [])
        errors = shot_metrics.compare({"frames": 120, "width": 720}, actual)
        self.assertTrue(any("frames" in error for error in errors))
        self.assertTrue(any("width" in error for error in errors))


class RubricTests(unittest.TestCase):
    def test_validation_rejects_bad_shapes(self):
        with self.assertRaisesRegex(shot_review.EvaluationError, "missing"):
            shot_review.validate({"scores": {}})
        bad = evaluation()
        bad["scores"]["composition"]["score"] = 6
        with self.assertRaisesRegex(shot_review.EvaluationError, "1..5"):
            shot_review.validate(bad)
        bad = evaluation()
        bad["scores"]["composition"]["confidence"] = 1.5
        with self.assertRaisesRegex(shot_review.EvaluationError, "0..1"):
            shot_review.validate(bad)
        bad = evaluation()
        del bad["scores"]["artifacts"]
        with self.assertRaisesRegex(shot_review.EvaluationError, "cover exactly"):
            shot_review.validate(bad)

    def test_suggestion_flags_and_always_needs_human(self):
        self.assertEqual(shot_review.suggestion(evaluation())["recommendation"],
                         "pass_to_human")
        flagged = shot_review.suggestion(evaluation(score=1, confidence=0.2))
        self.assertEqual(flagged["recommendation"], "flag")
        self.assertTrue(flagged["requires_human"])
        self.assertTrue(flagged["reasons"])
        self.assertFalse(hasattr(shot_review, "approve"))

    def test_calibration_gates_on_agreement(self):
        good = [{"evaluation": evaluation(), "human": {
            criterion: "pass" for criterion in shot_review.CRITERIA}} for _ in range(8)]
        report = shot_review.calibrate(good)
        self.assertTrue(report["passed"])
        self.assertEqual(report["agreement"], 1.0)
        bad = [{"evaluation": evaluation(score=1), "human": {
            criterion: "pass" for criterion in shot_review.CRITERIA}} for _ in range(8)]
        self.assertFalse(shot_review.calibrate(bad)["passed"])
        with self.assertRaisesRegex(shot_review.EvaluationError, "at least"):
            shot_review.calibrate(good[:2])


class ShotStateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.run = Path(self.tmp.name)
        self.clip = make_video(self.run / "candidate-src.mp4", 4)
        self.inputs = shot_state.shot_inputs_sha256({"id": "s01"}, "model-x")

    def tearDown(self):
        self.tmp.cleanup()

    def test_approval_bound_to_bytes_and_inputs(self):
        record = shot_state.promote(self.run, "s01", self.clip, self.inputs, 0.02, 1.0)
        shot_state.approve_shot(self.run, "s01", self.inputs, "reviewer", "APPROVED")
        self.assertEqual(shot_state.verify_shot(self.run, "s01", self.inputs), [])
        candidate = self.run / "shots" / "s01" / "candidate.mp4"
        candidate.write_bytes(candidate.read_bytes().replace(b"\x00", b"\x01", 1))
        self.assertTrue(shot_state.verify_shot(self.run, "s01", self.inputs))
        self.assertEqual(record["attempt"], 1)

    def test_changed_inputs_invalidate_approval(self):
        shot_state.promote(self.run, "s01", self.clip, self.inputs, 0.02, 1.0)
        shot_state.approve_shot(self.run, "s01", self.inputs, "reviewer", "APPROVED")
        other = shot_state.shot_inputs_sha256({"id": "s01", "prompt": "changed"}, "model-x")
        self.assertIn("shot inputs changed after approval",
                      shot_state.verify_shot(self.run, "s01", other))

    def test_unapproved_blocks(self):
        shot_state.promote(self.run, "s01", self.clip, self.inputs, 0.02, 1.0)
        with self.assertRaisesRegex(SystemExit, "unapproved shots block completion"):
            shot_state.assert_all_approved(self.run, [("s01", self.inputs)])

    def test_attempts_append_only_and_capped(self):
        shot_state.promote(self.run, "s01", self.clip, self.inputs, 0.02, 0.04)
        folder = self.run / "shots" / "s01" / "attempts"
        first = (folder / "attempt-0001.json").read_bytes()
        shot_state.promote(self.run, "s01", self.clip, self.inputs, 0.02, 0.04)
        self.assertEqual((folder / "attempt-0001.json").read_bytes(), first)
        self.assertEqual(len(list(folder.glob("attempt-*.json"))), 2)
        with self.assertRaises(core.BudgetError):
            shot_state.promote(self.run, "s01", self.clip, self.inputs, 0.02, 0.04)

    def test_promotion_leaves_neighbours_identical(self):
        other_clip = make_video(self.run / "candidate-other.mp4", 4, "blue")
        other_inputs = shot_state.shot_inputs_sha256({"id": "s02"}, "model-x")
        shot_state.promote(self.run, "s02", other_clip, other_inputs, 0.02, 1.0)
        before = core._sha256_file(self.run / "shots" / "s02" / "candidate.mp4")
        shot_state.promote(self.run, "s01", self.clip, self.inputs, 0.02, 1.0)
        after = core._sha256_file(self.run / "shots" / "s02" / "candidate.mp4")
        self.assertEqual(before, after)

    def test_interrupted_promotion_recovers(self):
        shot_state.register_attempt(self.run, "s01", self.clip, self.inputs, 0.02, 1.0)
        candidate = self.run / "shots" / "s01" / "candidate.mp4"
        self.assertFalse(candidate.exists())
        shot_state.recover(self.run, "s01")
        self.assertEqual(core._sha256_file(candidate), core._sha256_file(self.clip))

    def test_promotion_invalidates_final_approval(self):
        final = self.run / "sequence.mp4"
        make_video(final, 4)
        shot_state.approve_final(self.run, final, "reviewer")
        self.assertEqual(shot_state.final_approved(self.run, final), [])
        shot_state.promote(self.run, "s01", self.clip, self.inputs, 0.02, 1.0)
        self.assertTrue(any("invalidated" in error
                            for error in shot_state.final_approved(self.run, final)))


class AssemblyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.run = Path(self.tmp.name)
        self.ir = test_ir()

    def tearDown(self):
        self.tmp.cleanup()

    def approve_all(self):
        for ordinal, shot in enumerate(self.ir["shots"], start=1):
            clip = make_video(self.run / "shots" / shot["id"] / "candidate.mp4",
                              shot["duration_seconds"],
                              "red" if ordinal == 1 else "blue")
            inputs = shot_state.ir_shot_inputs(self.ir, shot)
            shot_state.promote(self.run, shot["id"], clip, inputs, 0.02, 1.0)
            shot_state.approve_shot(self.run, shot["id"], inputs, "reviewer", "APPROVED")

    def test_mixed_duration_is_frame_exact_and_resumes(self):
        self.approve_all()
        entries, total, fps = assembly_v2.plan_frames(self.ir)
        self.assertEqual([entry["frames"] for entry in entries], [96, 120])
        self.assertEqual(total, 96 + 120 + 96)
        sequence = assembly_v2.assemble(self.run, self.ir)
        self.assertEqual(core.ffprobe(sequence)["frames"], total)
        self.assertEqual(assembly_v2.check(self.run, self.ir), [])

        keep = core._sha256_file(self.run / "assembly" / "seg-01.mp4")
        (self.run / "assembly" / "seg-02.mp4").unlink()
        assembly_v2.assemble(self.run, self.ir)
        self.assertEqual(core._sha256_file(self.run / "assembly" / "seg-01.mp4"), keep)
        self.assertEqual(assembly_v2.check(self.run, self.ir), [])

    def test_unapproved_or_unsupported_transition_refuses(self):
        with self.assertRaisesRegex(SystemExit, "unapproved"):
            assembly_v2.assemble(self.run, self.ir)
        self.approve_all()
        dissolving = test_ir(transition="dissolve")
        with self.assertRaisesRegex(assembly_v2.AssemblyError, "only 'cut'"):
            assembly_v2.assemble(self.run, dissolving)


if __name__ == "__main__":
    unittest.main()
