"""Timeline-v1 captions integrated into assembly (IMP-E4): cues, SRT/ASS and soft mux."""

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import assembly_v2  # noqa: E402
import long_pipeline as core  # noqa: E402
import shot_state  # noqa: E402
import timeline  # noqa: E402
from test_shot_qa import make_video, test_ir  # noqa: E402

TOTAL_FRAMES = 192  # two 48-frame cards plus one 4 s shot at 24 fps


def timeline_doc(beats):
    return {
        "schema": timeline.SCHEMA,
        "project": {"fps": 24, "fps_rational": [24, 1],
                    "total_frames": TOTAL_FRAMES},
        "beats": beats,
    }


def beat(beat_id, start, end, text):
    return {"beat_id": beat_id, "start_frame": start, "end_frame": end, "text": text}


def streams(path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,codec_name",
         "-of", "json", str(path)],
        check=True, capture_output=True, text=True)
    return json.loads(result.stdout)["streams"]


class AssemblyTimelineTests(unittest.TestCase):
    def setUp(self):
        if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
            self.skipTest("ffmpeg/ffprobe not installed")
        self.tmp = tempfile.TemporaryDirectory()
        self.run = Path(self.tmp.name)
        self.ir = test_ir(durations=(4,))
        shot = self.ir["shots"][0]
        clip = make_video(self.run / "shots" / shot["id"] / "candidate.mp4", 4)
        inputs = shot_state.ir_shot_inputs(self.ir, shot)
        shot_state.promote(self.run, shot["id"], clip, inputs, 0.02, 1.0)
        shot_state.approve_shot(self.run, shot["id"], inputs, "reviewer", "APPROVED")

    def tearDown(self):
        self.tmp.cleanup()

    def test_cues_match_captions_and_use_beat_text_only(self):
        doc = timeline_doc([
            beat("b1", 0, 48, "First spoken line."),
            beat("b2", 48, 96, "Second spoken line."),
        ])
        assembly_v2.assemble(self.run, self.ir, timeline=doc)

        cues = timeline.build_cues(doc)
        srt = (self.run / "captions.srt").read_text(encoding="utf8")
        ass = (self.run / "captions.ass").read_text(encoding="utf8")
        self.assertEqual(len(cues), 2)
        self.assertEqual(srt.count("-->"), len(cues))
        self.assertEqual(ass.count("Dialogue:"), len(cues))

        spoken = set(re.findall(r"[A-Za-z]+", " ".join(b["text"] for b in doc["beats"])))
        self.assertEqual(set(re.findall(r"[A-Za-z]+", srt)), spoken)
        self.assertEqual(assembly_v2.check(self.run, self.ir, timeline=doc), [])

    def test_all_visual_timeline_creates_no_caption_files(self):
        doc = timeline_doc([
            beat("b1", 0, 48, ""),
            beat("b2", 48, 96, ""),
        ])
        self.assertEqual(timeline.build_cues(doc), [])
        assembly_v2.assemble(self.run, self.ir, timeline=doc)
        self.assertFalse((self.run / "captions.srt").exists())
        self.assertFalse((self.run / "captions.ass").exists())
        self.assertFalse((self.run / "sequence-captioned.mp4").exists())

    def test_captioned_copy_has_subtitle_stream_and_leaves_source_unchanged(self):
        doc = timeline_doc([beat("b1", 0, 96, "Only line.")])
        assembly_v2.assemble(self.run, self.ir)
        original = core._sha256_file(self.run / "sequence.mp4")

        assembly_v2.assemble(self.run, self.ir, timeline=doc)

        captioned = self.run / "sequence-captioned.mp4"
        self.assertTrue(captioned.exists())
        self.assertIn("subtitle", [s["codec_type"] for s in streams(captioned)])
        self.assertEqual(core._sha256_file(self.run / "sequence.mp4"), original)

    def test_invalid_timeline_raises_and_creates_no_captioned_output(self):
        doc = timeline_doc([
            beat("b1", 0, 48, "First."),
            beat("b2", 24, 72, "Second."),
        ])
        with self.assertRaisesRegex(assembly_v2.AssemblyError, "overlaps"):
            assembly_v2.assemble(self.run, self.ir, timeline=doc)
        self.assertFalse((self.run / "sequence-captioned.mp4").exists())
        self.assertFalse((self.run / "captions.srt").exists())
        self.assertFalse((self.run / "captions.ass").exists())

    def test_timeline_none_is_unchanged(self):
        assembly_v2.assemble(self.run, self.ir)
        self.assertFalse((self.run / "captions.srt").exists())
        self.assertFalse((self.run / "captions.ass").exists())
        self.assertFalse((self.run / "sequence-captioned.mp4").exists())
        self.assertEqual(assembly_v2.check(self.run, self.ir), [])


if __name__ == "__main__":
    unittest.main()
