"""Reference asset store, ledgered generation and shot binding (P4-1..P4-3)."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import asset_store  # noqa: E402
import long_pipeline  # noqa: E402
import prompt_compiler  # noqa: E402
import reference_adapter  # noqa: E402
import video_providers  # noqa: E402

APPROVAL = {"run_uuid": "run-1", "verdict": "APPROVED"}


def record_for(name, data, **overrides):
    fields = {
        "asset_id": name,
        "sha256": asset_store.sha256_bytes(data),
        "role": "character",
        "entity": "mayor",
        "provider": "fake",
        "licence": "test-fixture",
        "provenance": "tests/test_reference_engine.py",
        "path": "blobs/" + asset_store.sha256_bytes(data),
    }
    fields.update(overrides)
    return fields


class AssetStoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = self.tmp.name
        self.data = b"png-bytes"

    def tearDown(self):
        self.tmp.cleanup()

    def test_roundtrip_and_reuse(self):
        name = asset_store.asset_id("character", "mayor")
        saved = asset_store.save(self.store, record_for(name, self.data), self.data)
        first, first_data = asset_store.load(self.store, name)
        second, second_data = asset_store.load(self.store, name)
        self.assertEqual(saved["sha256"], first["sha256"])
        self.assertEqual(first_data, second_data)
        self.assertEqual(second["licence"], "test-fixture")

    def test_licence_is_required(self):
        name = asset_store.asset_id("character", "mayor")
        with self.assertRaisesRegex(asset_store.AssetError, "licence"):
            asset_store.save(self.store, record_for(name, self.data, licence=""), self.data)

    def test_declared_hash_mismatch_refuses(self):
        name = asset_store.asset_id("character", "mayor")
        record = record_for(name, self.data, sha256="0" * 64)
        with self.assertRaisesRegex(asset_store.AssetError, "does not match data"):
            asset_store.save(self.store, record, self.data)

    def test_tampered_blob_refuses(self):
        name = asset_store.asset_id("character", "mayor")
        record = asset_store.save(self.store, record_for(name, self.data), self.data)
        blob = Path(self.store) / record["path"]
        blob.write_bytes(b"tampered")
        with self.assertRaisesRegex(asset_store.AssetError, "does not match manifest"):
            asset_store.load(self.store, name)

    def test_expiry_only_enforced_when_fresh_required(self):
        name = asset_store.asset_id("character", "mayor")
        asset_store.save(self.store, record_for(name, self.data, expires_at=100.0), self.data)
        asset_store.load(self.store, name, now=200.0)
        with self.assertRaisesRegex(asset_store.AssetError, "expired"):
            asset_store.load(self.store, name, require_fresh=True, now=200.0)

    def test_unknown_role_and_entity_rejected(self):
        with self.assertRaises(asset_store.AssetError):
            asset_store.asset_id("camera", "mayor")
        with self.assertRaises(asset_store.AssetError):
            asset_store.asset_id("character", "Not An Id")


class FakeGenerator:
    name = "fake"

    def __init__(self, quote=0.02, fail=False):
        self._quote = quote
        self.fail = fail
        self.calls = 0

    def quote(self, request):
        return self._quote

    def generate(self, request):
        self.calls += 1
        if self.fail:
            raise RuntimeError("provider exploded")
        return ("png:" + request["prompt"]).encode()


def request(**overrides):
    body = {"role": "character", "entity": "mayor", "provider": "fake",
            "licence": "test-fixture", "provenance": "tests", "prompt": "a mayor"}
    body.update(overrides)
    return body


class ReferenceAdapterTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = self.tmp.name
        self.ledger = {"entries": []}
        self.generator = FakeGenerator()

    def tearDown(self):
        self.tmp.cleanup()

    def ensure(self, generator=None, approved_usd=1.0, approval=APPROVAL, **overrides):
        return reference_adapter.ensure_asset(
            self.store, request(**overrides), generator or self.generator, self.ledger,
            approved_usd, approval, 1)

    def test_generation_is_ledgered(self):
        result = self.ensure()
        self.assertTrue(result["generated"])
        entries = self.ledger["entries"]
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["state"], "committed")
        self.assertEqual(entries[0]["stage"], "reference")
        self.assertEqual(entries[0]["usd"], 0.02)
        self.assertIn("run-1-reference", entries[0]["key"])

    def test_unchanged_asset_is_a_noop(self):
        self.ensure()
        again = self.ensure()
        self.assertFalse(again["generated"])
        self.assertEqual(again["usd"], 0.0)
        self.assertEqual(len(self.ledger["entries"]), 1)
        self.assertEqual(self.generator.calls, 1)
        # A later run with a fresh ledger reuses the store and records nothing.
        runs_later = reference_adapter.ensure_asset(
            self.store, request(), self.generator, {"entries": []}, 1.0, APPROVAL, 1)
        self.assertFalse(runs_later["generated"])

    def test_changed_request_regenerates(self):
        first = self.ensure()
        second = self.ensure(prompt="a mayor waving")
        self.assertTrue(second["generated"])
        self.assertNotEqual(first["record"]["sha256"], second["record"]["sha256"])
        self.assertEqual(self.generator.calls, 2)
        self.assertEqual(len(self.ledger["entries"]), 2)

    def test_unapproved_request_refuses(self):
        with self.assertRaises(reference_adapter.ApprovalError):
            self.ensure(approval={"run_uuid": "run-1", "verdict": "REVISE"})
        with self.assertRaises(reference_adapter.ApprovalError):
            self.ensure(approval={})
        self.assertEqual(self.generator.calls, 0)
        self.assertEqual(self.ledger["entries"], [])

    def test_generation_failure_marks_ledger_failed(self):
        generator = FakeGenerator(fail=True)
        with self.assertRaisesRegex(RuntimeError, "provider exploded"):
            self.ensure(generator=generator)
        self.assertEqual(self.ledger["entries"][0]["state"], "failed")
        self.assertIsNone(asset_store.find(self.store, "character-mayor"))

    def test_budget_refusal_never_generates(self):
        with self.assertRaises(long_pipeline.BudgetError):
            self.ensure(approved_usd=0.01)
        self.assertEqual(self.generator.calls, 0)
        self.assertEqual(self.ledger["entries"], [])


class BindingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = self.tmp.name
        asset_store.save(self.store,
                         record_for("character-mayor", b"char"), b"char")
        asset_store.save(self.store,
                         record_for("location-aisle", b"loc",
                                    role="location", entity="aisle"), b"loc")

    def tearDown(self):
        self.tmp.cleanup()

    def shot(self, shot_id):
        return {"id": shot_id, "prompt": "shelves", "references": [
            {"asset": "character-mayor", "role": "character", "entity": "mayor",
             "kind": "image"},
            {"asset": "location-aisle", "role": "location", "entity": "aisle",
             "kind": "image"},
        ]}

    def url_for(self, record, data):
        return "https://assets.example/" + record["sha256"]

    def test_payload_and_prompt_agree_on_identity(self):
        binding = reference_adapter.bind_shot(self.store, self.shot("s01"), self.url_for)
        prompt = prompt_compiler.compile_shot(self.shot("s01"), "kie",
                                              references=binding["references"])
        payload = video_providers.KieAdapter().payload(
            prompt, "bytedance/seedance-2-mini", 15,
            "https://tempfile.redpandaai.co/x.mp4", images=binding["images"])
        self.assertEqual(binding["images"], payload["input"]["reference_image_urls"])
        self.assertIn("@image1 @image2", prompt)
        self.assertIn("Reference @image1: character mayor.", prompt)
        self.assertIn("Reference @image2: location aisle.", prompt)

    def test_same_asset_reused_across_shots(self):
        first = reference_adapter.bind_shot(self.store, self.shot("s01"), self.url_for)
        second = reference_adapter.bind_shot(self.store, self.shot("s02"), self.url_for)
        self.assertEqual(first["evidence"], second["evidence"])
        self.assertEqual(first["images"], second["images"])

    def test_store_role_mismatch_refuses(self):
        shot = {"id": "s03", "references": [
            {"asset": "location-aisle", "role": "character", "entity": "aisle",
             "kind": "image"}]}
        with self.assertRaisesRegex(asset_store.AssetError, "stored role"):
            reference_adapter.bind_shot(self.store, shot, self.url_for)


if __name__ == "__main__":
    unittest.main()
