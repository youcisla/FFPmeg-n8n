"""Offline checks for benchmarks/validate_manifest.py."""

import copy
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
VALIDATOR = REPO / "benchmarks" / "validate_manifest.py"
FIXTURE = REPO / "benchmarks" / "business-collapse-short-001" / "manifest.json"


def load_validator():
    spec = importlib.util.spec_from_file_location("validate_manifest", VALIDATOR)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ManifestTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.validator = load_validator()
        cls.base = json.loads(FIXTURE.read_text(encoding="utf8"))

    def write(self, text, tmp):
        path = Path(tmp) / "manifest.json"
        path.write_text(text, encoding="utf8")
        return path

    def assert_invalid(self, data):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.write(json.dumps(data), tmp)
            with self.assertRaises(ValueError):
                self.validator.validate(path)

    def test_fixture_is_valid(self):
        data = self.validator.validate(FIXTURE)
        self.assertEqual(data["shots"], 6)

    def test_shot_count_mismatch_rejected(self):
        data = copy.deepcopy(self.base)
        data["shots"] = 5
        self.assert_invalid(data)

    def test_nan_duration_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            text = json.dumps(self.base).replace("94.0", "NaN")
            with self.assertRaises(ValueError):
                self.validator.validate(self.write(text, tmp))

    def test_infinite_duration_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            text = json.dumps(self.base).replace("94.0", "1e999")
            with self.assertRaises(ValueError):
                self.validator.validate(self.write(text, tmp))

    def test_empty_arms_rejected(self):
        data = copy.deepcopy(self.base)
        data["arms"] = []
        self.assert_invalid(data)

    def test_object_metrics_rejected(self):
        data = copy.deepcopy(self.base)
        data["metrics"] = {"a": "b"}
        self.assert_invalid(data)

    def test_bad_arm_id_rejected(self):
        data = copy.deepcopy(self.base)
        data["arms"][0]["id"] = "aa"
        self.assert_invalid(data)

    def test_empty_arm_name_rejected(self):
        data = copy.deepcopy(self.base)
        data["arms"][0]["name"] = ""
        self.assert_invalid(data)

    def test_extra_arm_field_rejected(self):
        data = copy.deepcopy(self.base)
        data["arms"][0]["unexpected"] = True
        self.assert_invalid(data)

    def test_unknown_top_level_field_rejected(self):
        data = copy.deepcopy(self.base)
        data["comment"] = "x"
        self.assert_invalid(data)


if __name__ == "__main__":
    unittest.main()
