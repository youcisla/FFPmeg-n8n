"""Reusable scene templates and the asset registry (IMP-D3)."""

import json
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import scene_templates  # noqa: E402

REGISTRY = ROOT / "scene_templates.json"
SCENE_KEYS = {"shot_id", "fps", "frames", "environment", "objects", "camera", "actions"}


class SceneTemplateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = scene_templates.load_registry()

    def test_every_template_builds_a_unique_finite_scene(self):
        for name in sorted(self.registry["templates"]):
            with self.subTest(template=name):
                scene = scene_templates.build_from_template(name)
                self.assertEqual(set(scene), SCENE_KEYS)
                self.assertTrue(scene["objects"])
                object_ids = [obj["id"] for obj in scene["objects"]]
                self.assertEqual(len(object_ids), len(set(object_ids)))
                for obj in scene["objects"]:
                    for value in obj["position"] + obj["scale"]:
                        self.assertTrue(math.isfinite(value))
                for keyframe in scene["camera"]["keyframes"]:
                    for value in keyframe["position"]:
                        self.assertTrue(math.isfinite(value))

    def test_retail_places_shelves_counter_and_tape(self):
        scene = scene_templates.build_from_template("retail")
        self.assertEqual(scene["environment"]["kind"], "aisle")
        self.assertEqual(scene["environment"]["location"], "loc.retail_aisle")
        props = {obj["id"]: obj for obj in scene["objects"] if obj["kind"] == "prop"}
        shelves = [props[ident] for ident in props if ident.startswith("prop.shelf_row")]
        self.assertEqual(len(shelves), 2)
        placed = shelves + [props["prop.counter"], props["prop.vhs_tape"]]
        positions = [tuple(obj["position"]) for obj in placed]
        self.assertEqual(len(positions), len(set(positions)))

    def test_explicit_template_beats_keyword_inference(self):
        retail = scene_templates.build_from_template(
            "retail_aisle",
            {"shot_id": "factory_floor_shot", "prompt": "factory floor with machines"})
        self.assertEqual(retail["environment"]["location"], "loc.retail_aisle")
        self.assertEqual(retail["environment"]["kind"], "aisle")
        factory = scene_templates.build_from_template("factory_floor")
        self.assertEqual(factory["environment"]["location"], "loc.factory_floor")
        self.assertNotEqual(retail["environment"]["location"],
                            factory["environment"]["location"])

    def test_staging_positions_override_defaults(self):
        default = scene_templates.build_from_template("retail_aisle")
        default_tape = next(obj for obj in default["objects"] if obj["id"] == "prop.vhs_tape")
        moved = scene_templates.build_from_template("retail_aisle", {"staging": {
            "characters": [{"id": "employee", "position": [1.5, -2.0, 0.0]}],
            "props": [{"id": "tape", "position": [1.5, -2.0, 1.2]}],
        }})
        tape = next(obj for obj in moved["objects"] if obj["id"] == "prop.vhs_tape")
        head = next(obj for obj in moved["objects"] if obj["id"] == "char.employee:head")
        self.assertEqual(tape["position"], [1.5, -2.0, 1.2])
        self.assertNotEqual(tape["position"], default_tape["position"])
        self.assertEqual(head["position"], [1.5, -2.0, 0.9])

    def test_attach_derives_position_from_target(self):
        scene = scene_templates.build_from_template("retail_aisle", {"staging": {
            "characters": [{"id": "employee", "position": [1.0, 0.0, 0.0]}],
            "props": [{"id": "tape", "attach_to": "employee"}],
        }})
        tape = next(obj for obj in scene["objects"] if obj["id"] == "prop.vhs_tape")
        expected = [1.0 + scene_templates.CARRY_OFFSET[0],
                    0.0 + scene_templates.CARRY_OFFSET[1],
                    0.0 + scene_templates.CARRY_OFFSET[2]]
        self.assertEqual(tape["position"], expected)

    def test_dangling_attach_fails(self):
        with self.assertRaises(ValueError) as caught:
            scene_templates.build_from_template("retail_aisle", {"staging": {
                "props": [{"id": "tape", "attach_to": "ghost"}],
            }})
        self.assertIn("ghost", str(caught.exception))

    def test_unknown_inputs_are_named(self):
        with self.assertRaises(ValueError) as caught:
            scene_templates.build_from_template("nope")
        self.assertIn("nope", str(caught.exception))
        with self.assertRaises(ValueError) as caught:
            scene_templates.build_from_template("retail_aisle", {"staging": {
                "props": [{"id": "wizard"}],
            }})
        self.assertIn("wizard", str(caught.exception))
        with self.assertRaises(ValueError) as caught:
            scene_templates.build_from_template("retail_aisle", {"staging": {
                "characters": [{"id": "wizard", "position": [0.0, 0.0, 0.0]}],
            }})
        self.assertIn("wizard", str(caught.exception))

    def test_registry_ids_are_stable_and_unique(self):
        first = scene_templates.registry_ids()
        second = scene_templates.registry_ids()
        self.assertEqual(first, second)
        for ids in first.values():
            self.assertTrue(ids)
            self.assertEqual(len(ids), len(set(ids)))
        for kind in ("characters", "props"):
            aliases = [alias for entry in self.registry[kind].values()
                       for alias in entry["aliases"]]
            self.assertEqual(len(aliases), len(set(aliases)))

    def test_registry_json_round_trip_is_byte_stable(self):
        raw = REGISTRY.read_bytes()
        first = json.dumps(json.loads(raw), sort_keys=True, separators=(",", ":")).encode()
        second = json.dumps(json.loads(first), sort_keys=True, separators=(",", ":")).encode()
        self.assertEqual(first, second)
        self.assertEqual(json.loads(raw), self.registry)
        first_load = json.dumps(scene_templates.load_registry(), sort_keys=True,
                                separators=(",", ":")).encode()
        second_load = json.dumps(scene_templates.load_registry(), sort_keys=True,
                                 separators=(",", ":")).encode()
        self.assertEqual(first_load, second_load)


if __name__ == "__main__":
    unittest.main()
