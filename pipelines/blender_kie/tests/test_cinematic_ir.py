"""Cinematic IR v2 schema and validator (P1-1)."""

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import cinematic_ir as ir  # noqa: E402
import long_pipeline as lp  # noqa: E402
import schema_check  # noqa: E402

SERIES = ROOT / "series"

EXAMPLE = ROOT / "cinematic.example.json"
SCHEMA = ROOT / "cinematic.schema.json"


class CinematicIrTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = json.loads(EXAMPLE.read_text(encoding="utf8"))
        cls.schema = json.loads(SCHEMA.read_text(encoding="utf8"))

    def mutated(self):
        return copy.deepcopy(self.base)

    def test_example_is_valid(self):
        data = ir.load(EXAMPLE)
        self.assertEqual(data["schema_version"], 2)
        self.assertEqual(len(data["shots"]), 2)

    def test_schema_and_validator_agree_on_keys_and_enums(self):
        shot = self.schema["properties"]["shots"]["items"]["properties"]
        self.assertEqual(set(shot), ir.SHOT)
        self.assertEqual(set(shot["camera"]["properties"]), ir.CAMERA)
        self.assertEqual(set(shot["actions"]["items"]["properties"]), ir.ACTION)
        self.assertEqual(set(shot["audio"]["items"]["properties"]), ir.AUDIO)
        self.assertEqual(set(shot["references"]["items"]["properties"]), ir.REFERENCE)
        self.assertEqual(set(self.schema["properties"]), ir.TOP)
        self.assertEqual(set(self.schema["properties"]["project"]["properties"]), ir.PROJECT)
        self.assertEqual(set(shot["camera"]["properties"]["path"]["enum"]), ir.CAMERA_PATHS)
        self.assertEqual(set(shot["actions"]["items"]["properties"]["action"]["enum"]),
                         ir.ACTIONS)
        self.assertEqual(set(shot["transition"]["enum"]), ir.TRANSITIONS)
        self.assertEqual(set(shot["audio"]["items"]["properties"]["kind"]["enum"]),
                         ir.AUDIO_KINDS)
        self.assertEqual(set(shot["references"]["items"]["properties"]["role"]["enum"]),
                         ir.REFERENCE_ROLES)
        self.assertEqual(set(shot["references"]["items"]["properties"]["kind"]["enum"]),
                         ir.REFERENCE_KINDS)

    def test_duplicate_shot_id_rejected(self):
        data = self.mutated()
        data["shots"][1]["id"] = data["shots"][0]["id"]
        with self.assertRaises(ValueError):
            ir.validate(data)

    def test_duplicate_entity_id_rejected(self):
        data = self.mutated()
        data["characters"][1]["id"] = data["characters"][0]["id"]
        with self.assertRaises(ValueError):
            ir.validate(data)
        data = self.mutated()
        data["props"][0]["id"] = data["characters"][0]["id"]
        with self.assertRaises(ValueError):
            ir.validate(data)

    def test_locations_and_props_reject_palette(self):
        data = self.mutated()
        data["locations"][0]["palette"] = "#ffffff"
        with self.assertRaises(ValueError):
            ir.validate(data)

    def test_unknown_location_and_character_rejected(self):
        data = self.mutated()
        data["shots"][0]["location"] = "nowhere"
        with self.assertRaises(ValueError):
            ir.validate(data)
        data = self.mutated()
        data["shots"][0]["characters"] = ["ghost"]
        with self.assertRaises(ValueError):
            ir.validate(data)

    def test_malformed_types_raise_value_error(self):
        cases = []
        data = self.mutated()
        data["project"]["id"] = 12
        cases.append(data)
        data = self.mutated()
        data["shots"][0]["location"] = ["store"]
        cases.append(data)
        data = self.mutated()
        data["shots"][0]["camera"]["path"] = {"name": "pan"}
        cases.append(data)
        data = self.mutated()
        data["shots"][0]["negative"] = "text"
        cases.append(data)
        data = self.mutated()
        data["shots"][0]["duration_seconds"] = 10 ** 400
        cases.append(data)
        data = self.mutated()
        data["shots"][0]["characters"] = "customer"
        cases.append(data)
        for case in cases:
            with self.assertRaises(ValueError):
                ir.validate(case)

    def test_invalid_camera_and_transition_rejected(self):
        data = self.mutated()
        data["shots"][0]["camera"]["path"] = "zoom"
        with self.assertRaises(ValueError):
            ir.validate(data)
        data = self.mutated()
        data["shots"][0]["transition"] = "wipe"
        with self.assertRaises(ValueError):
            ir.validate(data)

    def test_duration_and_frame_range_rejected(self):
        for bad in (3, 31, float("nan")):
            data = self.mutated()
            data["shots"][0]["duration_seconds"] = bad
            with self.assertRaises(ValueError):
                ir.validate(data)
        data = self.mutated()
        data["shots"][0]["actions"][0]["end"] = 24 * 15 + 1
        with self.assertRaises(ValueError):
            ir.validate(data)

    def test_action_character_must_be_in_the_shot(self):
        data = self.mutated()
        data["shots"][0]["actions"][0]["character"] = "clerk"
        with self.assertRaises(ValueError):
            ir.validate(data)

    def test_audio_rules(self):
        data = self.mutated()
        data["shots"][0]["audio"] = [{"kind": "narration"}]
        with self.assertRaises(ValueError):
            ir.validate(data)
        data = self.mutated()
        data["shots"][1]["audio"] = [{"kind": "sfx"}]
        with self.assertRaises(ValueError):
            ir.validate(data)
        data = self.mutated()
        data["shots"][1]["audio"][0]["asset"] = 1
        with self.assertRaises(ValueError):
            ir.validate(data)
        data = self.mutated()
        data["shots"][0]["audio"][0]["start_seconds"] = 99
        with self.assertRaises(ValueError):
            ir.validate(data)

    def test_transform_needs_a_value_and_known_entity(self):
        data = self.mutated()
        data["shots"][0]["transforms"] = [{"entity": "tape", "frame": 10}]
        with self.assertRaises(ValueError):
            ir.validate(data)
        data = self.mutated()
        data["shots"][0]["transforms"] = [
            {"entity": "clerk", "frame": 10, "position": [0, 0, 0]}]
        with self.assertRaises(ValueError):
            ir.validate(data)

    def test_reference_entity_must_match_role_pool(self):
        data = self.mutated()
        data["shots"][0]["references"][0]["entity"] = "store"
        with self.assertRaises(ValueError):
            ir.validate(data)

    def test_unknown_fields_rejected(self):
        data = self.mutated()
        data["comment"] = "x"
        with self.assertRaises(ValueError):
            ir.validate(data)
        data = self.mutated()
        data["shots"][0]["lens"] = "35mm"
        with self.assertRaises(ValueError):
            ir.validate(data)

    def test_wrong_schema_version_rejected(self):
        data = self.mutated()
        data["schema_version"] = 1
        with self.assertRaises(ValueError):
            ir.validate(data)

    def assert_same_verdict(self, data, expected):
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
        self.assertEqual(python_ok, schema_ok,
                         f"schema={schema_ok} python={python_ok}")
        self.assertEqual(python_ok, expected, "unexpected verdict")

    def test_schema_and_validator_reach_the_same_verdict(self):
        cases = [(self.mutated(), True)]

        def add(mutate, expected):
            data = self.mutated()
            mutate(data)
            cases.append((data, expected))

        add(lambda d: d["project"].__setitem__("fps", 24.0), True)
        add(lambda d: d["shots"][0]["actions"][0].__setitem__("start", 120.0), True)
        add(lambda d: d["shots"][0].__setitem__("lighting", {}), False)
        add(lambda d: d["shots"][0].__setitem__("audio", [{"kind": "narration"}]), False)
        add(lambda d: d["shots"][1]["audio"].__setitem__(0, {"kind": "sfx"}), False)
        add(lambda d: d["shots"][0].__setitem__(
            "transforms", [{"entity": "tape", "frame": 10}]), False)
        add(lambda d: d["shots"][0].__setitem__("negative", "text"), False)
        add(lambda d: d["locations"][0].__setitem__("palette", "#ffffff"), False)
        add(lambda d: d["shots"][0].__setitem__("duration_seconds", 40), False)
        add(lambda d: d["shots"][0].__setitem__("characters", ["customer", "customer"]), False)
        add(lambda d: d["shots"][0].__setitem__("characters", [[]]), False)
        add(lambda d: d["shots"][0].__setitem__("props", ["tape", "tape"]), False)
        add(lambda d: d["shots"][0].__setitem__("props", [{}]), False)
        add(lambda d: d["shots"][1].__setitem__(
            "audio", [{"kind": "music", "text": "theme"}]), False)
        add(lambda d: d["project"].__setitem__("id", "demo\n"), False)
        add(lambda d: d["shots"][0]["transforms"][0]["position"].__setitem__(0, 10 ** 400),
            False)
        add(lambda d: d["shots"][0]["transforms"][0]["position"].__setitem__(0, -100000),
            True)
        add(lambda d: d["shots"][0]["transforms"][0]["position"].__setitem__(0, 100000),
            True)
        add(lambda d: d["shots"][0]["transforms"][0]["position"].__setitem__(0, -100001),
            False)
        add(lambda d: d["shots"][0]["transforms"][0]["position"].__setitem__(0, 100001),
            False)
        for data, expected in cases:
            self.assert_same_verdict(data, expected)

    def test_action_ordering_is_a_python_check(self):
        data = self.mutated()
        data["shots"][0]["actions"][0]["start"] = 120
        data["shots"][0]["actions"][0]["end"] = 120
        schema_check.check(data, self.schema)
        with self.assertRaises(ValueError):
            ir.validate(data)

    def test_deep_nesting_is_rejected_as_value_error(self):
        deep = self.mutated()
        nested = {}
        node = nested
        for _ in range(200):
            node["n"] = {}
            node = node["n"]
        deep["legacy"] = nested
        with self.assertRaises(ValueError):
            ir.validate(deep)
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "deep.json"
            path.write_text('{"x":' + "[" * 2000 + "]" * 2000 + "}", encoding="utf8")
            with self.assertRaises(ValueError):
                ir.load(path)

    def test_legacy_reference_role_is_preserved(self):
        data = self.mutated()
        data["shots"][0]["references"][0]["legacy_role"] = "wardrobe inspiration"
        ir.validate(data)
        schema_check.check(data, self.schema)

    def test_loader_rejects_non_finite_literals(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ir.json"
            path.write_text(json.dumps(self.base).replace('"duration_seconds": 15',
                                                          '"duration_seconds": NaN'),
                            encoding="utf8")
            with self.assertRaisesRegex(ValueError, "non-finite JSON number"):
                ir.load(path)


class PlanIrTests(unittest.TestCase):
    def example(self):
        return json.loads((ROOT / "cinematic.example.json").read_text(encoding="utf8"))

    def test_ir_plan_uses_each_shot_duration(self):
        plan = ir.plan_ir(self.example(), lp.KIE_MODEL)
        self.assertEqual([shot["frames"] for shot in plan["shots"]], [360, 288])
        self.assertEqual([shot["duration_seconds"] for shot in plan["shots"]], [15.0, 12.0])
        self.assertEqual([shot["credits"] for shot in plan["shots"]], [72.0, 57.6])
        self.assertEqual([shot["base_usd"] for shot in plan["shots"]], [0.36, 0.288])
        self.assertEqual(plan["total_frames"], 96 + 360 + 288)
        self.assertAlmostEqual(plan["total_seconds"], 31.0)
        self.assertAlmostEqual(plan["kie_credits"], 72 + 57.6)
        self.assertAlmostEqual(plan["kie_usd"], 0.648)
        self.assertTrue(plan["variable_duration"])
        self.assertFalse(plan["render_supported"])

    def test_single_duration_plan_is_not_variable(self):
        data = self.example()
        data["shots"][1]["duration_seconds"] = 15
        plan = ir.plan_ir(data, lp.KIE_MODEL)
        self.assertFalse(plan["variable_duration"])

    def test_v1_series_rejects_per_shot_duration(self):
        series = lp.load_series(SERIES / "business-collapse-short-001" / "series.json")
        series["segments"][0]["duration_seconds"] = 9
        with self.assertRaisesRegex(ValueError, "duration_seconds"):
            lp.validate_series(series, dry_run=True, segments_range=(1, 32))
        with self.assertRaisesRegex(ValueError, "duration_seconds"):
            ir.series_v1_to_v2(series)


class AdapterTests(unittest.TestCase):
    def fixtures(self):
        return [
            SERIES / "business-collapse-short-001" / "series.json",
            SERIES / "business-collapse-001" / "series.json",
        ]

    def test_every_v1_fixture_round_trips_losslessly(self):
        for path in self.fixtures():
            with self.subTest(fixture=str(path)):
                series = lp.load_series(path)
                built = ir.series_v1_to_v2(series)
                ir.validate(built)
                self.assertEqual(ir.ir_v2_to_series(built), series)

    def test_mapping_preserves_prose_and_references(self):
        series = lp.load_series(self.fixtures()[0])
        built = ir.series_v1_to_v2(series)
        shot = built["shots"][0]
        source = series["segments"][0]
        self.assertEqual(shot["prompt"], source["prompt"])
        self.assertEqual(shot["palette"], source["palette"])
        for legacy_key, v2_key in (("action", "action_text"), ("sound", "sound"),
                                   ("dialogue", "dialogue")):
            if legacy_key in source:
                self.assertEqual(shot[v2_key], source[legacy_key])
        self.assertEqual(shot["legacy_id"], source["shot_id"])
        self.assertEqual(shot["camera"]["path"], source["camera_move"])
        self.assertEqual(shot["camera"]["detail"], source["camera_detail"])
        self.assertEqual(shot["audio"][0]["text"], source["narration"])
        if source.get("references"):
            self.assertEqual(len(shot["references"]), len(source["references"]))
            self.assertEqual(shot["references"][0]["legacy_role"],
                             str(source["references"][0]["role"]))

    def test_v1_reference_with_no_url_still_maps(self):
        series = lp.load_series(self.fixtures()[0])
        series["segments"][0]["references"] = [
            {"name": "mood", "role": "wardrobe inspiration", "kind": "image"}]
        shot = ir.series_v1_to_v2(series)["shots"][0]
        self.assertEqual(shot["references"][0]["asset"], "mood")
        self.assertEqual(shot["references"][0]["role"], "prop")
        self.assertEqual(shot["references"][0]["legacy_role"], "wardrobe inspiration")

    def test_normalised_shot_ids_stay_unique(self):
        series = lp.load_series(self.fixtures()[0])
        ids = ["1", "shot-1", "foo", "foo_", "2", "shot-2"]
        for segment, value in zip(series["segments"], ids):
            segment["shot_id"] = value
        built = ir.series_v1_to_v2(series)
        mapped = [shot["id"] for shot in built["shots"]]
        self.assertEqual(mapped[:2], ["shot-1", "shot-1-2"])
        self.assertEqual(len(mapped), len(set(mapped)))
        rebuilt = ir.ir_v2_to_series(built)
        self.assertEqual([s["shot_id"] for s in rebuilt["segments"]], ids)

    def test_v1_nulls_round_trip_and_are_not_mapped(self):
        series = lp.load_series(self.fixtures()[0])
        segment = series["segments"][0]
        segment["action"] = None
        segment["references"] = None
        built = ir.series_v1_to_v2(series)
        shot = built["shots"][0]
        self.assertNotIn("action_text", shot)
        self.assertEqual(shot["references"], [])
        self.assertEqual(ir.ir_v2_to_series(built), series)

    def test_non_string_top_level_key_is_value_error(self):
        series = lp.load_series(self.fixtures()[0])
        series[1] = None
        with self.assertRaises(ValueError):
            ir.series_v1_to_v2(series)

    def test_reverse_malformed_legacy_config_raises_value_error(self):
        series = lp.load_series(self.fixtures()[0])
        for key, bad in (("resolution", 1), ("budget_usd", 10 ** 400),
                         ("segment_seconds", [1])):
            built = ir.series_v1_to_v2(series)
            built["legacy"]["series_config"][key] = bad
            with self.assertRaises(ValueError):
                ir.ir_v2_to_series(built)

    def test_overdeep_title_is_value_error_not_recursion(self):
        series = lp.load_series(self.fixtures()[0])
        value = "title"
        for _ in range(2000):
            value = [value]
        series["title"] = value
        with self.assertRaises(ValueError):
            ir.series_v1_to_v2(series)

    def test_malformed_camera_value_is_value_error(self):
        series = lp.load_series(self.fixtures()[0])
        series["segments"][0]["camera_move"] = []
        with self.assertRaises(ValueError):
            ir.series_v1_to_v2(series)

    def test_v1_coercions_and_untyped_fields_round_trip(self):
        series = lp.load_series(self.fixtures()[0])
        series["title"] = 123
        series["segments"][0]["references"] = [
            {"name": 42, "role": "prop", "kind": "image"}]
        series["segments"][0]["sound"] = {"description": "room tone"}
        series["segments"][0]["dialogue"] = 7
        built = ir.series_v1_to_v2(series)
        shot = built["shots"][0]
        self.assertEqual(built["project"]["title"], "123")
        self.assertEqual(shot["references"][0]["name"], "42")
        self.assertNotIn("sound", shot)
        self.assertNotIn("dialogue", shot)
        self.assertEqual(ir.ir_v2_to_series(built), series)

    def test_reverse_rejects_non_string_music(self):
        series = lp.load_series(self.fixtures()[0])
        for bad in (42, "", "   ", ".", "..", "track\x00.wav"):
            built = ir.series_v1_to_v2(series)
            built["legacy"]["series_config"]["music"] = bad
            with self.assertRaises(ValueError):
                ir.ir_v2_to_series(built)

    def test_non_string_object_key_is_value_error(self):
        example = json.loads((ROOT / "cinematic.example.json").read_text(encoding="utf8"))
        key = ("x",)
        for _ in range(50):
            key = (key,)
        example["shots"][0]["camera"][key] = 1
        with self.assertRaises(ValueError):
            ir.ir_v2_to_series(example)

    def test_deep_nested_enum_value_is_value_error(self):
        example = json.loads((ROOT / "cinematic.example.json").read_text(encoding="utf8"))
        value = "pan"
        for _ in range(2000):
            value = [value]
        example["shots"][0]["camera"]["path"] = value
        with self.assertRaises(ValueError):
            ir.ir_v2_to_series(example)

    def test_unreadable_music_probe_is_value_error(self):
        from unittest import mock as umock
        series = lp.load_series(self.fixtures()[0])
        built = ir.series_v1_to_v2(series)
        built["legacy"]["series_config"]["music"] = "track.wav"
        with umock.patch.object(ir.Path, "is_dir",
                                side_effect=PermissionError("denied")):
            with self.assertRaises(ValueError):
                ir.ir_v2_to_series(built)

    def test_unresolvable_home_in_music_is_value_error(self):
        from unittest import mock as umock
        series = lp.load_series(self.fixtures()[0])
        built = ir.series_v1_to_v2(series)
        built["legacy"]["series_config"]["music"] = "~/track.wav"
        with umock.patch.object(ir.Path, "expanduser", side_effect=RuntimeError("no home")):
            with self.assertRaises(ValueError):
                ir.ir_v2_to_series(built)

    def test_deep_untyped_sound_still_round_trips(self):
        series = lp.load_series(self.fixtures()[0])
        value = "room tone"
        for _ in range(64):
            value = [value]
        series["segments"][0]["sound"] = value
        built = ir.series_v1_to_v2(series)
        self.assertEqual(ir.ir_v2_to_series(built), series)

    def test_reverse_enforces_the_v1_contract(self):
        series = lp.load_series(self.fixtures()[0])
        built = ir.series_v1_to_v2(series)
        built["legacy"]["series_config"]["fps"] = 25
        with self.assertRaises(ValueError):
            ir.ir_v2_to_series(built)

    def test_short_project_id_is_extended(self):
        series = lp.load_series(self.fixtures()[0])
        series["series_id"] = "a"
        built = ir.series_v1_to_v2(series)
        self.assertGreaterEqual(len(built["project"]["id"]), 2)

    def test_explicit_prose_and_url_reference_are_mapped(self):
        series = lp.load_series(self.fixtures()[0])
        segment = series["segments"][0]
        segment.update({
            "action": "the capsule turns",
            "sound": "room tone",
            "dialogue": "hello",
            "negative_prompt": "text, logos",
            "references": [{"name": "sheet", "role": "wardrobe inspiration",
                            "kind": "image",
                            "url": "https://tempfile.redpandaai.co/x.png"}],
        })
        shot = ir.series_v1_to_v2(series)["shots"][0]
        self.assertEqual(shot["action_text"], "the capsule turns")
        self.assertEqual(shot["sound"], "room tone")
        self.assertEqual(shot["dialogue"], "hello")
        self.assertEqual(shot["negative"], ["text, logos"])
        self.assertEqual(shot["references"][0]["asset"],
                         "https://tempfile.redpandaai.co/x.png")
        self.assertEqual(shot["references"][0]["role"], "prop")

    def test_forward_rejects_malformed_v1(self):
        base = lp.load_series(self.fixtures()[0])
        cases = []
        missing = copy.deepcopy(base)
        missing.pop("fps")
        cases.append(missing)
        null_segments = copy.deepcopy(base)
        null_segments["segments"] = None
        cases.append(null_segments)
        bad_references = copy.deepcopy(base)
        bad_references["segments"][0]["references"] = 0
        cases.append(bad_references)
        bad_kind = copy.deepcopy(base)
        bad_kind["segments"][0]["references"] = [
            {"name": "x", "role": "r", "kind": []}]
        cases.append(bad_kind)
        for case in cases:
            with self.assertRaises(ValueError):
                ir.series_v1_to_v2(case)

    def test_reverse_rejects_empty_legacy_data(self):
        series = lp.load_series(self.fixtures()[0])
        built = ir.series_v1_to_v2(series)
        built["legacy"] = {"series_config": {}}
        for shot in built["shots"]:
            shot["legacy_fields"] = {}
        with self.assertRaises(ValueError):
            ir.ir_v2_to_series(built)

    def test_reverse_requires_legacy_containers(self):
        example = json.loads((ROOT / "cinematic.example.json").read_text(encoding="utf8"))
        with self.assertRaises(ValueError):
            ir.ir_v2_to_series(example)


if __name__ == "__main__":
    unittest.main()
