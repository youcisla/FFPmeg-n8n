"""Explicit staging contract (IMP-D1), additive to Cinematic IR v2."""

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import cinematic_ir as ir  # noqa: E402
import long_pipeline as lp  # noqa: E402
import scene_builder  # noqa: E402
import schema_check  # noqa: E402

EXAMPLE = ROOT / "cinematic.example.json"
SCHEMA = ROOT / "cinematic.schema.json"
SERIES = ROOT / "series"
IR_FIXTURE = SERIES / "business-collapse-short-001" / "cinematic.ir.json"
V1_FIXTURES = (
    SERIES / "business-collapse-short-001" / "series.json",
    SERIES / "business-collapse-001" / "series.json",
)


def staged(data):
    """Fresh copy with a complete staging block on shot 0 (b01, 360 frames at 24 fps)."""
    data = copy.deepcopy(data)
    shot = data["shots"][0]
    shot["camera"]["lens_mm"] = 35
    shot["actions"][0]["beat_id"] = "beat-open"
    shot["staging"] = {
        "characters": [
            {"id": "customer", "position": [-1.0, 0.0, 0.0],
             "rotation": [0.0, 0.0, 1.57], "beat_id": "beat-open"},
        ],
        "props": [
            {"id": "tape", "position": [0.2, -0.4, 1.1], "attach_to": "customer"},
        ],
        "actions": [
            {"character": "customer", "action": "place", "start": 120, "end": 240,
             "beat_id": "beat-place"},
        ],
        "safe_areas": {"top": 10, "bottom": 12, "left": 5, "right": 5},
        "reference_assets": ["customer-sheet-v1"],
    }
    return data


class StagingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = json.loads(EXAMPLE.read_text(encoding="utf8"))
        cls.schema = json.loads(SCHEMA.read_text(encoding="utf8"))

    def mutated(self):
        return copy.deepcopy(self.base)

    def assert_valid(self, data):
        ir.validate(copy.deepcopy(data))
        schema_check.check(copy.deepcopy(data), self.schema)

    def test_existing_example_and_fixtures_still_validate(self):
        self.assert_valid(self.base)
        self.assert_valid(json.loads(IR_FIXTURE.read_text(encoding="utf8")))
        for path in V1_FIXTURES:
            with self.subTest(fixture=str(path)):
                built = ir.series_v1_to_v2(lp.load_series(path))
                self.assert_valid(built)

    def test_valid_staged_document_passes(self):
        data = staged(self.base)
        self.assert_valid(data)

    def test_staging_is_optional_and_absent_behaves_as_v1(self):
        data = self.mutated()
        self.assertNotIn("staging", data["shots"][0])
        self.assert_valid(data)
        # scene_builder ignores the new data-only fields, so the scene is byte-identical.
        plain_scene = scene_builder.build_shot(data, "b01")
        staged_scene = scene_builder.build_shot(staged(data), "b01")
        self.assertEqual(plain_scene, staged_scene)

    def test_schema_and_validator_agree_on_staging_keys(self):
        shot = self.schema["properties"]["shots"]["items"]["properties"]
        self.assertIn("staging", shot)
        self.assertEqual(set(shot["camera"]["properties"]), ir.CAMERA)
        self.assertEqual(set(shot["actions"]["items"]["properties"]), ir.ACTION)
        staging = shot["staging"]["properties"]
        self.assertEqual(set(staging), ir.STAGING)
        self.assertEqual(set(staging["characters"]["items"]["properties"]),
                         ir.STAGING_CHARACTER)
        self.assertEqual(set(staging["props"]["items"]["properties"]), ir.STAGING_PROP)
        self.assertEqual(set(staging["actions"]["items"]["properties"]), ir.ACTION)
        self.assertEqual(set(staging["safe_areas"]["properties"]), ir.SAFE_AREAS)

    def test_dangling_ids_fail_with_specific_messages(self):
        cases = [
            (lambda d: d["shots"][0]["staging"]["characters"][0].__setitem__(
                "id", "ghost"), "unknown character: ghost"),
            (lambda d: d["shots"][0]["staging"]["props"][0].__setitem__(
                "id", "ghost"), "unknown prop: ghost"),
            (lambda d: d["shots"][0]["staging"]["props"][0].__setitem__(
                "attach_to", "ghost"), "attach_to references unknown character or prop"),
            (lambda d: d["shots"][0]["camera"].__setitem__(
                "target", "ghost"), "unknown entity in this shot: ghost"),
            (lambda d: d["shots"][0]["staging"].__setitem__(
                "reference_assets", ["ghost-sheet"]),
             "unknown reference asset: ghost-sheet"),
        ]
        for mutate, message in cases:
            data = staged(self.base)
            mutate(data)
            with self.assertRaisesRegex(ValueError, message):
                ir.validate(data)

    def test_non_finite_numbers_fail(self):
        cases = [
            lambda d: d["shots"][0]["staging"]["characters"][0]["position"].__setitem__(
                0, float("nan")),
            lambda d: d["shots"][0]["staging"]["safe_areas"].__setitem__("top",
                                                                         float("inf")),
            lambda d: d["shots"][0]["camera"].__setitem__("lens_mm", float("nan")),
        ]
        for mutate in cases:
            data = staged(self.base)
            mutate(data)
            with self.assertRaisesRegex(ValueError, "must be finite"):
                ir.validate(data)

    def test_wrong_vector_lengths_fail(self):
        data = staged(self.base)
        data["shots"][0]["staging"]["characters"][0]["position"] = [0.0, 0.0]
        with self.assertRaisesRegex(ValueError, "must contain 3 numbers"):
            ir.validate(data)
        data = staged(self.base)
        data["shots"][0]["staging"]["characters"][0]["rotation"] = [0.0, 0.0, 0.0, 0.0]
        with self.assertRaisesRegex(ValueError, "must contain 3 numbers"):
            ir.validate(data)

    def test_out_of_range_frames_fail(self):
        for mutate in (
                lambda d: d["shots"][0]["staging"]["actions"][0].__setitem__("start", -1),
                lambda d: d["shots"][0]["staging"]["actions"][0].__setitem__("end", 361),
                lambda d: d["shots"][0]["staging"]["actions"][0].__setitem__("start", 1.5)):
            data = staged(self.base)
            mutate(data)
            with self.assertRaises(ValueError):
                ir.validate(data)

    def test_bad_safe_areas_fail(self):
        for key, value in (("top", 50), ("left", -1)):
            data = staged(self.base)
            data["shots"][0]["staging"]["safe_areas"][key] = value
            with self.assertRaisesRegex(ValueError, "between 0 and 49"):
                ir.validate(data)
        data = staged(self.base)
        del data["shots"][0]["staging"]["safe_areas"]["bottom"]
        with self.assertRaisesRegex(ValueError, "is missing: bottom"):
            ir.validate(data)

    def test_lens_must_be_positive_and_in_range(self):
        for value in (0, -10, 301):
            data = staged(self.base)
            data["shots"][0]["camera"]["lens_mm"] = value
            with self.assertRaisesRegex(ValueError, "camera.lens_mm"):
                ir.validate(data)
        for value in (8, 300):
            data = staged(self.base)
            data["shots"][0]["camera"]["lens_mm"] = value
            self.assert_valid(data)

    def test_self_attach_fails(self):
        data = staged(self.base)
        data["shots"][0]["staging"]["props"][0]["attach_to"] = "tape"
        with self.assertRaisesRegex(ValueError, "attach_to"):
            ir.validate(data)

    def test_duplicate_staged_ids_fail(self):
        data = staged(self.base)
        staging = data["shots"][0]["staging"]
        staging["characters"].append(copy.deepcopy(staging["characters"][0]))
        with self.assertRaisesRegex(ValueError, "is staged twice"):
            ir.validate(data)
        data = staged(self.base)
        staging = data["shots"][0]["staging"]
        staging["props"].append(copy.deepcopy(staging["props"][0]))
        with self.assertRaisesRegex(ValueError, "is staged twice"):
            ir.validate(data)

    def test_duplicate_reference_assets_fail(self):
        data = staged(self.base)
        data["shots"][0]["staging"]["reference_assets"].append("customer-sheet-v1")
        with self.assertRaisesRegex(ValueError, "is listed twice"):
            ir.validate(data)

    def test_staged_prop_position_vector_length_fails(self):
        data = staged(self.base)
        data["shots"][0]["staging"]["props"][0]["position"] = [0.0, 0.0]
        with self.assertRaisesRegex(ValueError, "must contain 3 numbers"):
            ir.validate(data)

    def test_attach_to_prop_not_in_cast_fails(self):
        data = staged(self.base)
        data["shots"][0]["staging"]["props"][0]["attach_to"] = "register"
        with self.assertRaisesRegex(ValueError, "unknown character or prop: register"):
            ir.validate(data)

    def test_top_level_beat_id_must_be_a_non_empty_string(self):
        for bad in (42, "", None, ["x"]):
            data = staged(self.base)
            data["shots"][0]["actions"][0]["beat_id"] = bad
            with self.assertRaises(ValueError):
                ir.validate(data)
        data = staged(self.base)
        data["shots"][1]["actions"][0]["beat_id"] = "beat-close"
        self.assert_valid(data)

    def test_attach_cycle_fails_with_path(self):
        data = staged(self.base)
        shot = data["shots"][0]
        shot["props"] = ["tape", "register"]
        shot["staging"]["props"] = [
            {"id": "tape", "attach_to": "register"},
            {"id": "register", "attach_to": "tape"},
        ]
        with self.assertRaises(ValueError) as caught:
            ir.validate(data)
        message = str(caught.exception)
        self.assertIn("attach_to cycle", message)
        self.assertIn("register -> tape -> register", message)

    def test_schema_and_validator_reach_the_same_verdict(self):
        cases = [(staged(self.base), True)]

        def add(mutate, expected):
            data = staged(self.base)
            mutate(data)
            cases.append((data, expected))

        add(lambda d: d["shots"][0]["staging"]["safe_areas"].__setitem__("top", 50), False)
        add(lambda d: d["shots"][0]["camera"].__setitem__("lens_mm", 0), False)
        add(lambda d: d["shots"][0]["staging"]["characters"][0].__setitem__(
            "position", [0.0, 0.0]), False)
        add(lambda d: d["shots"][0]["staging"].pop("safe_areas"), True)
        add(lambda d: d["shots"][0]["staging"]["props"][0].__setitem__("bogus", 1), False)
        add(lambda d: d["shots"][0]["actions"][0].__setitem__("beat_id", 42), False)
        for data, expected in cases:
            python_ok = True
            try:
                ir.validate(copy.deepcopy(data))
            except ValueError:
                python_ok = False
            schema_ok = True
            try:
                schema_check.check(copy.deepcopy(data), self.schema)
            except schema_check.SchemaError:
                schema_ok = False
            self.assertEqual(python_ok, expected, "unexpected python verdict")
            self.assertEqual(schema_ok, expected, "unexpected schema verdict")


if __name__ == "__main__":
    unittest.main()
