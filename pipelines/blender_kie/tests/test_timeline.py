"""timeline-v1: validation, cue building, gaps, SRT and ASS."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import timeline as tl  # noqa: E402

SCHEMA = "ffpmeg.timeline/v1"


def make_doc(beats, fps=25, rational=(25, 1), total=1500, schema=SCHEMA):
    return {
        "schema": schema,
        "project": {
            "fps": fps,
            "fps_rational": list(rational),
            "total_frames": total,
        },
        "beats": beats,
    }


def make_beat(beat_id, start, end, text="", **extra):
    beat = {
        "beat_id": beat_id,
        "start_frame": start,
        "end_frame": end,
        "text": text,
        "claim_id": "c01",
    }
    beat.update(extra)
    return beat


def assert_error(test, doc, fragment):
    errors = tl.validate(doc)
    test.assertTrue(
        any(fragment in error for error in errors),
        f"no error containing {fragment!r} in {errors!r}",
    )


class ValidateTests(unittest.TestCase):
    def test_valid_document_passes(self):
        doc = make_doc(
            [
                make_beat("b01", 0, 120, "Spoken words."),
                make_beat("b02", 130, 200, ""),
            ]
        )
        self.assertEqual(tl.validate(doc), [])

    def test_overlapping_beats_fail(self):
        doc = make_doc(
            [
                make_beat("b01", 0, 50, "One."),
                make_beat("b02", 40, 80, "Two."),
            ]
        )
        assert_error(self, doc, "overlaps")

    def test_out_of_range_frame_fails(self):
        doc = make_doc([make_beat("b01", 0, 2000, "Too long.")], total=1500)
        assert_error(self, doc, "exceeds total_frames 1500")

    def test_float_frame_fails(self):
        doc = make_doc([make_beat("b01", 0.0, 50, "Float start.")])
        assert_error(self, doc, "start_frame must be an integer")

    def test_wrong_rational_fails(self):
        doc = make_doc([make_beat("b01", 0, 50, "Wrong rate.")], fps=25, rational=(30, 1))
        assert_error(self, doc, "does not reduce to fps 25")

    def test_unsorted_beats_fail(self):
        doc = make_doc(
            [
                make_beat("b01", 60, 90, "Later."),
                make_beat("b02", 0, 30, "Earlier."),
            ]
        )
        assert_error(self, doc, "sorted by start_frame")

    def test_unknown_schema_fails(self):
        doc = make_doc([make_beat("b01", 0, 50, "Text.")], schema="other/v1")
        assert_error(self, doc, "schema must be")

    def test_nominal_23976_rate_is_valid(self):
        doc = make_doc(
            [make_beat("b01", 0, 50, "Text.")],
            fps=24,
            rational=(24000, 1001),
        )
        self.assertEqual(tl.validate(doc), [])

    def test_word_timing_outside_beat_fails(self):
        beat = make_beat(
            "b01",
            10,
            50,
            "Hello.",
            word_timings=[{"word": "Hello", "start_frame": 5, "end_frame": 20}],
        )
        assert_error(self, make_doc([beat]), "outside its beat bounds")

    def test_non_integer_word_timing_fails(self):
        beat = make_beat(
            "b01",
            0,
            50,
            "Hello.",
            word_timings=[{"word": "Hello", "start_frame": 1.0, "end_frame": 10}],
        )
        assert_error(self, make_doc([beat]), "frames must be integers")


class CueTests(unittest.TestCase):
    TEXT = (
        "alpha bravo charlie delta echo foxtrot golf hotel india juliet kilo lima "
        "mike november oscar papa quebec romeo sierra tango uniform victor whiskey "
        "xray yankee zulu alpha bravo charlie delta echo foxtrot golf"
    )

    def test_empty_text_is_visual_only(self):
        doc = make_doc([make_beat("b01", 0, 50, "   ")])
        self.assertEqual(tl.build_cues(doc), [])

    def test_rates_keep_cues_stable_monotonic_and_verbatim(self):
        rates = [(24, (24000, 1001)), (25, (25, 1)), (30, (30, 1))]
        results = []
        for fps, rational in rates:
            doc = make_doc(
                [make_beat("b01", 0, 125, self.TEXT)], fps=fps, rational=rational
            )
            self.assertEqual(tl.validate(doc), [], f"{fps} fps document must validate")
            cues = tl.build_cues(doc)
            self.assertEqual(
                " ".join(
                    word
                    for cue in cues
                    for word in " ".join(cue["lines"]).split()
                ),
                " ".join(self.TEXT.split()),
            )
            previous_end = 0
            for cue in cues:
                self.assertLess(cue["start_frame"], cue["end_frame"])
                self.assertGreaterEqual(cue["start_frame"], previous_end)
                previous_end = cue["end_frame"]
            results.append(cues)

        self.assertEqual(len(results[0]), len(results[1]))
        self.assertEqual(len(results[0]), len(results[2]))
        self.assertEqual(results[0], results[1])
        self.assertEqual(results[0], results[2])

    def test_lines_are_capped_and_words_survive(self):
        doc = make_doc([make_beat("b01", 0, 250, self.TEXT)])
        cues = tl.build_cues(doc)
        self.assertGreater(len(cues), 1)
        for cue in cues:
            self.assertGreaterEqual(len(cue["lines"]), 1)
            self.assertLessEqual(len(cue["lines"]), tl.MAX_LINES)
            for line in cue["lines"]:
                self.assertLessEqual(len(line), tl.LINE_MAX)
        self.assertEqual(
            " ".join(
                word for cue in cues for word in " ".join(cue["lines"]).split()
            ),
            " ".join(self.TEXT.split()),
        )

    def test_twelve_second_beat_splits(self):
        text = "This beat runs twelve seconds and must split into more than one cue."
        doc = make_doc([make_beat("b01", 0, 300, text)])
        cues = tl.build_cues(doc)
        self.assertGreaterEqual(len(cues), 2)
        for cue in cues:
            seconds = (cue["end_frame"] - cue["start_frame"]) / 25
            self.assertLessEqual(seconds, 6.0)
            self.assertGreaterEqual(seconds, 1.0)


class GapTests(unittest.TestCase):
    def gap_doc(self, second_start):
        return make_doc(
            [
                make_beat("b01", 0, 20, "One."),
                make_beat("b02", second_start, 60, "Two."),
            ],
            fps=10,
            rational=(10, 1),
            total=100,
        )

    def test_gap_of_08_seconds_is_reported(self):
        found = tl.gaps(self.gap_doc(28))
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["kind"], "between")
        self.assertEqual(found[0]["beat_ids"], ["b01", "b02"])
        self.assertEqual((found[0]["start_frame"], found[0]["end_frame"]), (20, 28))
        self.assertAlmostEqual(found[0]["seconds"], 0.8)

    def test_gap_of_05_seconds_is_not_reported(self):
        self.assertEqual(tl.gaps(self.gap_doc(25)), [])

    def test_gap_of_exactly_07_seconds_is_not_reported(self):
        self.assertEqual(tl.gaps(self.gap_doc(27)), [])

    def test_gap_inside_a_beat_is_reported(self):
        beat = make_beat(
            "b01",
            0,
            100,
            "One two.",
            word_timings=[
                {"word": "One", "start_frame": 10, "end_frame": 20},
                {"word": "Two", "start_frame": 30, "end_frame": 40},
            ],
        )
        found = tl.gaps(make_doc([beat], fps=10, rational=(10, 1), total=100))
        self.assertEqual([gap["start_frame"] for gap in found], [0, 20, 40])
        self.assertTrue(all(gap["kind"] == "inside" for gap in found))
        self.assertTrue(all(gap["beat_ids"] == ["b01"] for gap in found))


class SubtitleTests(unittest.TestCase):
    def test_srt_exact_string(self):
        doc = make_doc([make_beat("b01", 0, 50, "Hello world.")])
        cues = tl.build_cues(doc)
        self.assertEqual(
            tl.to_srt(cues, [25, 1]),
            "1\n00:00:00,000 --> 00:00:02,000\nHello world.\n",
        )

    def test_srt_rejects_non_monotonic_cues(self):
        cues = [
            {"start_frame": 0, "end_frame": 100, "lines": ["one"]},
            {"start_frame": 50, "end_frame": 150, "lines": ["two"]},
        ]
        with self.assertRaises(ValueError):
            tl.to_srt(cues, [25, 1])

    def test_ass_defaults_are_valid(self):
        cues = [{"start_frame": 0, "end_frame": 50, "lines": ["line one", "line two"]}]
        output = tl.to_ass(cues, [25, 1])
        self.assertTrue(output.startswith("[Script Info]\n"))
        self.assertIn("PlayResX: 1920", output)
        self.assertIn("PlayResY: 1080", output)
        self.assertIn("Style: Default,", output)
        self.assertIn("[Events]", output)
        self.assertIn(r"line one\Nline two", output)
        self.assertEqual(output.count("Dialogue: "), 1)

    def test_ass_vertical_margin_gate(self):
        with self.assertRaises(ValueError):
            tl.to_ass([], [25, 1], width=1080, height=1920, margin_v=100)
        output = tl.to_ass([], [25, 1], width=1080, height=1920, margin_v=120)
        self.assertIn("PlayResX: 1080", output)
        self.assertIn("PlayResY: 1920", output)
        self.assertIn("MarginV=120", output)

    def test_ass_escapes_braces(self):
        cues = [{"start_frame": 0, "end_frame": 25, "lines": ["Hello {evil} world."]}]
        output = tl.to_ass(cues, [25, 1])
        self.assertNotIn("Hello {evil} world.", output)
        self.assertNotIn("}evil{", output)
        self.assertIn(r"Hello \{evil\} world.", output)


if __name__ == "__main__":
    unittest.main()
