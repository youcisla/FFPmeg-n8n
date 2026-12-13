import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import platform_variants  # noqa: E402

BASE_SERIES = {
    "title": "The collapse of Example Corp",
    "description": "A short synthetic explainer.",
    "fps": 24,
    "format": "mp4",
    "resolution": {"landscape": [1920, 1080], "portrait": [1080, 1920]},
    "duration_seconds": 45,
}


def write_series(series, root):
    series_dir = Path(root) / "series"
    series_dir.mkdir()
    (series_dir / "series.json").write_text(
        json.dumps(series), encoding="utf-8"
    )
    return series_dir


class VariantTests(unittest.TestCase):
    def build(self, **overrides):
        series = dict(BASE_SERIES)
        for key, value in overrides.items():
            if value is _MISSING:
                series.pop(key, None)
            else:
                series[key] = value
        with tempfile.TemporaryDirectory() as tmp:
            return platform_variants.variants(write_series(series, tmp))

    def test_short_series_produces_both_variants(self):
        result = self.build()
        youtube = result["youtube_long"]
        tiktok = result["tiktok_short"]
        self.assertEqual(youtube["platform"], "youtube_long")
        self.assertEqual(youtube["aspect"], "16:9")
        self.assertEqual(youtube["resolution"], [1920, 1080])
        self.assertIsNone(youtube["max_duration_seconds"])
        self.assertEqual(tiktok["platform"], "tiktok_short")
        self.assertEqual(tiktok["aspect"], "9:16")
        self.assertEqual(tiktok["resolution"], [1080, 1920])
        self.assertEqual(tiktok["max_duration_seconds"], 600)
        for variant in result.values():
            self.assertEqual(variant["caption_sidecar"], ["captions.srt", "captions.ass"])

    def test_long_series_is_not_shorts_capped(self):
        result = self.build(duration_seconds=540)
        self.assertIsNone(result["youtube_long"]["max_duration_seconds"])
        self.assertEqual(result["tiktok_short"]["max_duration_seconds"], 600)

    def test_duration_over_tiktok_cap_fails(self):
        with self.assertRaisesRegex(ValueError, "duration_seconds.*tiktok_short"):
            self.build(duration_seconds=601)

    def test_portrait_landscape_mismatch_fails(self):
        with self.assertRaisesRegex(ValueError, "resolution.landscape.*not landscape"):
            self.build(
                resolution={
                    "landscape": [1080, 1920],
                    "portrait": [1080, 1920],
                }
            )

    def test_too_long_title_fails(self):
        with self.assertRaisesRegex(ValueError, "title.*100"):
            self.build(title="x" * 101)

    def test_too_long_description_fails(self):
        with self.assertRaisesRegex(ValueError, "description.*2200"):
            self.build(description="x" * 2201)

    def test_disclosure_always_true(self):
        for variant in self.build().values():
            self.assertIs(variant["disclosure_required"], True)

    def test_missing_field_names_itself(self):
        with self.assertRaisesRegex(ValueError, "missing field 'fps'"):
            self.build(fps=_MISSING)

    def test_json_round_trip_stable(self):
        result = self.build()
        self.assertEqual(json.loads(json.dumps(result)), result)

    def test_duration_from_cinematic_ir(self):
        series = dict(BASE_SERIES)
        del series["duration_seconds"]
        ir = {
            "shots": [
                {"id": "s01", "duration_seconds": 10},
                {"id": "s02", "duration_seconds": 5.5},
            ]
        }
        with tempfile.TemporaryDirectory() as tmp:
            series_dir = write_series(series, tmp)
            (series_dir / "cinematic.ir.json").write_text(
                json.dumps(ir), encoding="utf-8"
            )
            result = platform_variants.variants(series_dir)
        self.assertEqual(result["tiktok_short"]["resolution"], [1080, 1920])

    def test_list_resolution_is_transposed(self):
        result = self.build(resolution=[480, 854])
        self.assertEqual(result["tiktok_short"]["resolution"], [480, 854])
        self.assertEqual(result["youtube_long"]["resolution"], [854, 480])

    def test_tiktok_fps_range_enforced(self):
        with self.assertRaisesRegex(ValueError, "fps.*TikTok 23-60"):
            self.build(fps=60.5)


class _Missing:
    pass


_MISSING = _Missing()

if __name__ == "__main__":
    unittest.main()
