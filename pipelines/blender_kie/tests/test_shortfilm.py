import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import shortfilm
import shortfilm_post


class ShotSpecTests(unittest.TestCase):
    def test_shots_are_contiguous_and_cover_the_film(self):
        expected_start = 0
        for shot in shortfilm.SHOTS:
            self.assertEqual(shot["start"], expected_start, shot["shot_id"])
            self.assertLess(shot["start"], shot["end"], shot["shot_id"])
            expected_start = shot["end"]
        self.assertEqual(expected_start, shortfilm.TOTAL_FRAMES)

    def test_every_shot_targets_a_known_environment(self):
        html = shortfilm.html_for(shortfilm.SHOTS[0], 540, 960)
        for shot in shortfilm.SHOTS:
            self.assertIn(f"ENVS.{shot['env']} = function", html, shot["env"])

    def test_rendered_html_has_no_unresolved_placeholders(self):
        for shot in shortfilm.SHOTS:
            html = shortfilm.html_for(shot, 1080, 1920)
            self.assertEqual(re.findall(r"__[A-Z]{3,}__", html), [], shot["shot_id"])
            self.assertIn('data-composition-id="main"', html)
            self.assertIn("__timelines", html)
            self.assertIn(f'"frames": {shot["end"] - shot["start"]}', html)

    def test_camera_keys_span_the_shot(self):
        for shot in shortfilm.SHOTS:
            if shot["camera_path"] == "orbit":
                self.assertIn("orbit", shot, shot["shot_id"])
                continue
            keys = shot["camera"]
            self.assertEqual(keys[0]["f"], shot["start"], shot["shot_id"])
            self.assertEqual(keys[-1]["f"], shot["end"], shot["shot_id"])

    def test_draft_and_delivery_widths_both_emit(self):
        for width, height in ((540, 960), (1080, 1920)):
            html = shortfilm.html_for(shortfilm.SHOTS[1], width, height)
            self.assertIn(f"width: {width}px", html)
            self.assertIn(f'data-height="{height}"', html)


class CaptionRefitTests(unittest.TestCase):
    def test_long_beat_is_split_into_two_line_cues(self):
        text = ("Dish Network bought what remained for about three hundred twenty "
                "million dollars in the spring of that year")
        cues = [{"start_frame": 0, "end_frame": 120, "lines": [text]}]
        out = shortfilm_post.refit_for_burn(cues, limit=30)
        self.assertGreater(len(out), 1)
        for cue in out:
            self.assertLessEqual(len(cue["lines"]), 2)
            for line in cue["lines"]:
                self.assertLessEqual(len(line), 30)

    def test_refit_is_monotonic_and_preserves_words(self):
        text = "In 2000, Netflix reportedly offered to sell itself to Blockbuster for fifty million dollars."
        cues = [{"start_frame": 10, "end_frame": 130, "lines": [text]}]
        out = shortfilm_post.refit_for_burn(cues)
        for previous, current in zip(out, out[1:]):
            self.assertLessEqual(previous["end_frame"], current["start_frame"])
        joined = " ".join(" ".join(cue["lines"]) for cue in out)
        self.assertEqual(joined.split(), text.split())

    def test_short_beat_stays_one_cue(self):
        cues = [{"start_frame": 0, "end_frame": 24, "lines": ["It filed for bankruptcy."]}]
        out = shortfilm_post.refit_for_burn(cues)
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0]["lines"], ["It filed for bankruptcy."])


if __name__ == "__main__":
    unittest.main()
