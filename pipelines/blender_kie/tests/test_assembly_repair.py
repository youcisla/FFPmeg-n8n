"""Selective repair (IMP-E6): rebuild only what is broken, invalidate only what depends on it."""

import shutil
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
import timeline  # noqa: E402
from test_shot_qa import make_video, test_ir  # noqa: E402

TOTAL_FRAMES = 192  # two 48-frame cards plus one 4 s shot at 24 fps


def timeline_doc(text):
    return {
        "schema": timeline.SCHEMA,
        "project": {"fps": 24, "fps_rational": [24, 1],
                    "total_frames": TOTAL_FRAMES},
        "beats": [{"beat_id": "b1", "start_frame": 0, "end_frame": 96, "text": text}],
    }


class AssemblyRepairTests(unittest.TestCase):
    def setUp(self):
        if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
            self.skipTest("ffmpeg/ffprobe not installed")
        self.tmp = tempfile.TemporaryDirectory()
        self.run = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def approve_all(self, ir, colors=("red", "blue")):
        for ordinal, shot in enumerate(ir["shots"]):
            clip = make_video(self.run / "shots" / shot["id"] / "candidate.mp4",
                              shot["duration_seconds"], colors[ordinal % len(colors)])
            inputs = shot_state.ir_shot_inputs(ir, shot)
            shot_state.promote(self.run, shot["id"], clip, inputs, 0.02, 1.0)
            shot_state.approve_shot(self.run, shot["id"], inputs, "reviewer", "APPROVED")

    def corrupt(self, name):
        target = self.run / "assembly" / name
        data = bytearray(target.read_bytes())
        data[len(data) // 2] ^= 0xFF
        target.write_bytes(bytes(data))

    def approval_bytes(self):
        paths = sorted(self.run.rglob("approval.json"))
        paths.append(self.run / "final_approval.json")
        return {str(path): path.read_bytes() for path in paths if path.exists()}

    def test_corrupt_segment_rebuilds_only_it_and_invalidates_derived_outputs(self):
        ir = test_ir(durations=(4, 5))
        self.approve_all(ir)
        doc = timeline_doc("Only line.")
        assembly_v2.assemble(self.run, ir, timeline=doc)
        self.corrupt("seg-02.mp4")

        plan = assembly_v2.repair(self.run, ir, timeline=doc)

        self.assertEqual(plan["rebuild"], ["s02"])
        self.assertEqual(plan["rebuilt"], ["s02"])
        self.assertEqual(plan["valid_segments"], ["s01"])
        self.assertIn("sequence.mp4", plan["invalidated"])
        self.assertIn("sequence-captioned.mp4", plan["invalidated"])
        self.assertIn("captions.srt", plan["invalidated"])
        self.assertEqual(plan["blocked"], [])
        self.assertTrue(any("bytes do not match" in error for error in plan["errors"]))
        self.assertEqual(assembly_v2.check(self.run, ir, timeline=doc), [])

    def test_changed_timeline_invalidates_captions_not_segments(self):
        ir = test_ir(durations=(4,))
        self.approve_all(ir, colors=("red",))
        assembly_v2.assemble(self.run, ir, timeline=timeline_doc("First words."))

        plan = assembly_v2.repair(self.run, ir, timeline=timeline_doc("Other words."))

        self.assertEqual(plan["rebuild"], [])
        self.assertEqual(plan["rebuilt"], [])
        self.assertEqual(plan["valid_segments"], ["s01"])
        self.assertIn("sequence.mp4", plan["valid_outputs"])
        self.assertIn("sequence-captioned.mp4", plan["invalidated"])
        self.assertIn("captions.srt", plan["invalidated"])
        self.assertIn("captions.ass", plan["invalidated"])
        self.assertNotIn("sequence.mp4", plan["invalidated"])

    def test_rebuild_failure_hits_retry_cap_and_blocks(self):
        ir = test_ir(durations=(4, 5))
        self.approve_all(ir)
        assembly_v2.assemble(self.run, ir)
        self.corrupt("seg-02.mp4")

        with mock.patch.object(assembly_v2.core, "normalize_video",
                               side_effect=ValueError("boom")) as normalize:
            plan = assembly_v2.repair(self.run, ir)

        self.assertEqual(normalize.call_count, assembly_v2.MAX_REBUILD_ATTEMPTS)
        self.assertEqual(plan["rebuilt"], [])
        self.assertEqual(len(plan["blocked"]), 1)
        self.assertEqual(plan["blocked"][0]["shot_id"], "s02")
        self.assertIn("2 attempts", plan["blocked"][0]["reason"])
        self.assertEqual(plan["valid_segments"], ["s01"])

    def test_repair_leaves_approvals_byte_identical(self):
        ir = test_ir(durations=(4, 5))
        self.approve_all(ir)
        assembly_v2.assemble(self.run, ir)
        shot_state.approve_final(self.run, self.run / "sequence.mp4", "reviewer")
        before = self.approval_bytes()
        self.assertTrue(before)
        self.corrupt("seg-02.mp4")

        assembly_v2.repair(self.run, ir)

        self.assertEqual(self.approval_bytes(), before)

    def test_manifest_missing_entry_blocks_without_partial_write(self):
        ir = test_ir(durations=(4, 5))
        self.approve_all(ir)
        assembly_v2.assemble(self.run, ir)
        manifest_path = self.run / "assembly.json"
        manifest = core._read_json(manifest_path)
        manifest["segments"].pop(1)  # s02's record is gone, as after an interrupted write
        core._write_json(manifest_path, manifest)
        before = manifest_path.read_bytes()
        self.corrupt("seg-02.mp4")

        plan = assembly_v2.repair(self.run, ir)

        self.assertEqual(plan["rebuilt"], [])
        self.assertEqual(len(plan["blocked"]), 1)
        self.assertEqual(plan["blocked"][0]["shot_id"], "s02")
        self.assertIn("manifest incomplete", plan["blocked"][0]["reason"])
        self.assertEqual(manifest_path.read_bytes(), before)

    def test_unreadable_sequence_is_invalidated_despite_valid_segments(self):
        ir = test_ir(durations=(4,))
        self.approve_all(ir, colors=("red",))
        assembly_v2.assemble(self.run, ir)
        sequence = self.run / "sequence.mp4"
        sequence.write_bytes(sequence.read_bytes()[:1024])  # truncation drops the moov atom

        plan = assembly_v2.repair(self.run, ir)

        self.assertEqual(plan["rebuild"], [])
        self.assertEqual(plan["valid_segments"], ["s01"])
        self.assertIn("sequence.mp4", plan["invalidated"])
        self.assertIn("sequence-captioned.mp4", plan["invalidated"])
        self.assertNotIn("sequence.mp4", plan["valid_outputs"])


if __name__ == "__main__":
    unittest.main()
