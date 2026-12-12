"""Segment cache identity binding (IMP-E1): reuse only when the source and tool match."""

import json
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
from test_shot_qa import make_video, test_ir  # noqa: E402


class AssemblyCacheTests(unittest.TestCase):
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

    def test_equal_length_replacement_changes_segment_and_sequence(self):
        ir = test_ir(durations=(4,))
        self.approve_all(ir, colors=("red",))
        sequence = assembly_v2.assemble(self.run, ir)
        old_segment = core._sha256_file(self.run / "assembly" / "seg-01.mp4")
        old_sequence = core._sha256_file(sequence)
        self.assertEqual(assembly_v2.check(self.run, ir), [])

        # Same duration, different picture: frame-count-only reuse used to accept this.
        blue = make_video(self.run / "replacement.mp4", 4, "blue")
        shot = ir["shots"][0]
        inputs = shot_state.ir_shot_inputs(ir, shot)
        shot_state.promote(self.run, "s01", blue, inputs, 0.02, 1.0)
        shot_state.approve_shot(self.run, "s01", inputs, "reviewer", "APPROVED")
        errors = assembly_v2.check(self.run, ir)
        self.assertTrue(any("source bytes changed" in error for error in errors))
        self.assertTrue(any("cache identity" in error for error in errors))

        assembly_v2.assemble(self.run, ir)
        self.assertNotEqual(core._sha256_file(self.run / "assembly" / "seg-01.mp4"),
                            old_segment)
        self.assertNotEqual(core._sha256_file(sequence), old_sequence)
        self.assertEqual(assembly_v2.check(self.run, ir), [])

    def test_reorder_uses_per_shot_identity_not_ordinal(self):
        ir = test_ir(durations=(4, 5))
        self.approve_all(ir)
        assembly_v2.assemble(self.run, ir)
        before = {name: core._sha256_file(self.run / "assembly" / name)
                  for name in ("seg-01.mp4", "seg-02.mp4")}

        swapped = test_ir(durations=(4, 5))
        swapped["shots"] = [dict(swapped["shots"][1]), dict(swapped["shots"][0])]
        assembly_v2.assemble(self.run, swapped)

        self.assertNotEqual(core._sha256_file(self.run / "assembly" / "seg-01.mp4"),
                            before["seg-01.mp4"])
        self.assertNotEqual(core._sha256_file(self.run / "assembly" / "seg-02.mp4"),
                            before["seg-02.mp4"])
        manifest = json.loads((self.run / "assembly.json").read_text(encoding="utf8"))
        self.assertEqual([entry["shot_id"] for entry in manifest["segments"]],
                         ["s02", "s01"])
        self.assertEqual(assembly_v2.check(self.run, swapped), [])

    def test_corrupt_cached_segment_is_reported_and_rebuilt(self):
        ir = test_ir(durations=(4, 5))
        self.approve_all(ir)
        assembly_v2.assemble(self.run, ir)
        target = self.run / "assembly" / "seg-02.mp4"
        data = bytearray(target.read_bytes())
        data[len(data) // 2] ^= 0xFF
        target.write_bytes(bytes(data))
        corrupt = core._sha256_file(target)

        errors = assembly_v2.check(self.run, ir)
        self.assertTrue(any("bytes do not match" in error for error in errors))

        assembly_v2.assemble(self.run, ir)
        self.assertNotEqual(core._sha256_file(target), corrupt)
        self.assertEqual(core.ffprobe(target)["frames"], 120)
        self.assertEqual(assembly_v2.check(self.run, ir), [])

    def test_crash_mid_write_leaves_no_reusable_segment(self):
        ir = test_ir(durations=(4,))
        self.approve_all(ir, colors=("red",))
        target = self.run / "assembly" / "seg-01.mp4"
        tmp = target.with_name(target.stem + ".tmp" + target.suffix)
        real = core.normalize_video

        def crash(src, dst, frames=core.SEGMENT_FRAMES, **kwargs):
            real(src, dst, frames=frames, **kwargs)
            raise RuntimeError("killed mid-write")

        with mock.patch.object(assembly_v2.core, "normalize_video", crash):
            with self.assertRaisesRegex(RuntimeError, "killed mid-write"):
                assembly_v2.assemble(self.run, ir)
        self.assertFalse(target.exists())
        self.assertTrue(tmp.exists())
        self.assertFalse((self.run / "assembly.json").exists())

        assembly_v2.assemble(self.run, ir)
        self.assertTrue(target.exists())
        self.assertFalse(tmp.exists())
        self.assertEqual(assembly_v2.check(self.run, ir), [])

    def test_manifest_hash_tamper_fails_check(self):
        ir = test_ir(durations=(4,))
        self.approve_all(ir, colors=("red",))
        assembly_v2.assemble(self.run, ir)
        manifest_path = self.run / "assembly.json"
        manifest = core._read_json(manifest_path)
        manifest["segments"][0]["segment_sha256"] = "0" * 64
        core._write_json(manifest_path, manifest)

        errors = assembly_v2.check(self.run, ir)
        self.assertTrue(any("bytes do not match" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
