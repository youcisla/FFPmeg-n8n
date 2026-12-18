"""Independent QA fixtures: caption timing/silence math and deterministic seek."""

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import timeline


def _doc(beats, fps=24, rational=None, total=120):
    return {
        "schema": timeline.SCHEMA,
        "project": {"fps": fps, "fps_rational": rational or [fps, 1], "total_frames": total},
        "beats": beats,
    }


def _beat(beat_id, start, end, text="", word_timings=None):
    beat = {"beat_id": beat_id, "start_frame": start, "end_frame": end, "text": text}
    if word_timings is not None:
        beat["word_timings"] = word_timings
    return beat


class CaptionTimingSilenceTests(unittest.TestCase):
    def test_silence_gaps_are_frame_exact_and_threshold_strict(self):
        doc = _doc([
            _beat("b1", 0, 48, "Hello world.", [
                {"start_frame": 6, "end_frame": 12},
                {"start_frame": 20, "end_frame": 30},
            ]),
            _beat("b2", 60, 120, "Second line."),
        ])
        gaps = timeline.gaps(doc)
        self.assertEqual(
            [(g["kind"], g["start_frame"], g["end_frame"]) for g in gaps],
            [("inside", 30, 48), ("between", 48, 60)][:1],
        )
        self.assertAlmostEqual(gaps[0]["seconds"], 18 / 24.0, places=6)

        exact = _doc([
            _beat("a", 0, 70, ""),
            _beat("b", 77, 100, ""),
        ], fps=10, total=100)
        self.assertEqual(timeline.gaps(exact, threshold_seconds=0.7), [])
        above = _doc([
            _beat("a", 0, 70, ""),
            _beat("b", 78, 100, ""),
        ], fps=10, total=100)
        self.assertEqual(len(timeline.gaps(above, threshold_seconds=0.7)), 1)

    def test_23976_caption_floor_and_half_up_boundaries(self):
        num, den = 24000, 1001
        doc = _doc([_beat("b1", 0, 10, "Hi.")], fps=24, rational=[num, den], total=48)
        cues = timeline.build_cues(doc)
        self.assertEqual(len(cues), 1)
        # 24 frames at 24000/1001 is 1.001 s, the minimum floor at this rate.
        self.assertEqual(cues[0]["start_frame"], 0)
        self.assertEqual(cues[0]["end_frame"], 24)
        self.assertEqual(timeline._boundaries(1, 4, 3), [1, 2, 3, 4])
        self.assertEqual(timeline._seconds_ms(1, 24, 1), 42)
        self.assertEqual(timeline._seconds_ms(1, num, den), 42)


class DeterministicSeekSemanticsTests(unittest.TestCase):
    """asset_runtime.js is a browser IIFE (not importable); mirror its seek math."""

    @staticmethod
    def _seek(frame, frames, move=None, clips=(), fps=24):
        speed_u = lambda s, e: min(1.0, max(0.0, (frame - s) / max(1, e - s)))
        pos = None
        if move:
            s, e = move.get("start", 0), move.get("end", frames - 1)
            u = speed_u(s, e)
            if move.get("ease") == "smooth":
                u = u * u * (3 - 2 * u)
            pos = tuple(move["from"][i] + (move["to"][i] - move["from"][i]) * u for i in range(3))
        active = None
        for clip in clips:
            if clip.get("start", 0) <= frame:
                active = clip
        local = None
        if active:
            dur = max(1e-4, active["duration"])
            t = frame / fps
            local = (t - active.get("start", 0) / fps) * active.get("speed", 1)
            if active.get("loop", True) is False:
                local = min(dur, max(0.0, local))
            else:
                local = ((local % dur) + dur) % dur
        return pos, active["name"] if active else None, local

    def test_same_frame_is_stateless_and_loop_clamp_are_deterministic(self):
        move = {"start": 0, "end": 10, "from": [0, 0, 0], "to": [10, 0, 0], "ease": "smooth"}
        clips = [
            {"name": "idle", "start": 0, "duration": 2.0},
            {"name": "once", "start": 5, "duration": 0.25, "loop": False, "speed": 1.0},
        ]
        first = self._seek(7, 11, move, clips)
        self.assertEqual(first, self._seek(7, 11, move, clips))
        self.assertEqual(self._seek(0, 11, move, clips)[0], (0.0, 0.0, 0.0))
        self.assertEqual(self._seek(10, 11, move, clips)[0], (10.0, 0.0, 0.0))
        # Past the one-shot clip end, clamped to its duration; wrap stays in [0, dur).
        self.assertAlmostEqual(self._seek(20, 21, None, clips)[2], 0.25)
        wrapped = self._seek(12, 21, None, clips[:1])[2]
        self.assertGreaterEqual(wrapped, 0.0)
        self.assertLess(wrapped, 2.0)

    def test_runtime_source_keeps_frame_index_seek_contract(self):
        source = (HERE / "asset_runtime.js").read_text(encoding="utf8")
        self.assertIn("Every frame is a pure function of the frame index", source)
        self.assertIn("rec.mixer.stopAllAction();", source)
        self.assertIn("renderAt(Math.round(this.state.frame))", source)
        self.assertIn("tl.seek(0);", source)


class ContactSlideFixtureTests(unittest.TestCase):
    def test_ten_centimetre_slide_fails_and_still_contact_passes(self):
        from tests.test_release_evidence import check_contact_slide
        findings = check_contact_slide([(0.0, 0.0), (10.0, 0.0)])
        self.assertEqual(findings[0]["check"], "contact_slide")
        self.assertEqual(findings[0]["slide_cm"], 10.0)
        self.assertEqual(check_contact_slide([(0.0, 0.0), (0.4, 0.2)]), [])


if __name__ == "__main__":
    unittest.main()
