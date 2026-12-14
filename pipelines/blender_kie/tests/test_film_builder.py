import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import film_builder


def synthetic_shot(**extra):
    shot = {
        "shot_id": "k01", "env": "cam_lab_1975", "beat": "b01", "start": 0, "end": 48,
        "palette": {"ground": "#10151c", "subject": "#e4e8ec", "accent": "#57d08a"},
        "fov": 46, "camera_path": "keys",
        "camera": [{"f": 0, "pos": [2.4, 1.75, 3.6], "tgt": [0.05, 1.25, 0]},
                   {"f": 47, "pos": [1.1, 1.5, 2.1], "tgt": [0.05, 1.2, -0.1]}],
    }
    shot.update(extra)
    return shot


class FilmBuilderTests(unittest.TestCase):
    def test_html_has_no_unresolved_placeholders(self):
        html = film_builder.html_for(synthetic_shot(), 540, 960, 24)
        self.assertEqual(re.findall(r"__[A-Z]{3,}__", html), [])
        self.assertIn('data-composition-id="main"', html)
        self.assertIn('"frames": 48', html)

    def test_scene_registry_covers_kodak_environments(self):
        html = film_builder.html_for(synthetic_shot(), 540, 960, 24)
        for env in ("cam_lab_1975", "eastman_1888", "film_factory", "film_decline", "easy_share",
                    "pocket_cameras", "patents", "chapter_11", "patent_sale", "still_alive"):
            self.assertIn(f"ENVS.{env} = function", html, env)

    def test_shot_doc_uses_local_frame_range(self):
        doc = film_builder.shot_doc(synthetic_shot(), 1080, 1920, 24)
        self.assertEqual(doc["frames"], 48)
        self.assertEqual(doc["duration"], 2.0)
        self.assertNotIn("start", doc)
        self.assertNotIn("end", doc)

    def test_template_rebases_global_camera_keys(self):
        html = film_builder.html_for(synthetic_shot(), 540, 960, 24)
        self.assertIn("const offset = (k.length && k[0].f > framesInShot - 1) ? k[0].f : 0;", html)
        self.assertIn("const f = frame + offset;", html)


if __name__ == "__main__":
    unittest.main()
