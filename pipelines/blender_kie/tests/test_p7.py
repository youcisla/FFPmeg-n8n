"""Capability probe qualification and offline paired benchmarks (P7-0a, P7-1)."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT.parents[1] / "benchmarks"))

import probe  # noqa: E402
import provider_caps  # noqa: E402
import run_pair  # noqa: E402

MINI = "bytedance/seedance-2-mini"
APPROVAL = {"verdict": "APPROVED", "run_uuid": "run-1", "plan_sha256": "c" * 64,
            "model": MINI, "seconds": 15, "budget_usd": 0.2}


class FakeTransport:
    name = "fake"

    def __init__(self, credits=36, fail=False):
        self.credits = credits
        self.fail = fail
        self.keys = []

    def submit(self, payload, key):
        self.keys.append(key)
        return "task-1"

    def poll(self, task_id, key):
        if self.fail:
            raise RuntimeError("probe provider died")
        return "https://example/probe.mp4", {"creditsConsumed": self.credits}


class ProbeTests(unittest.TestCase):
    def setUp(self):
        provider_caps.SPEND_QUALIFICATIONS.clear()
        self.tmp = tempfile.TemporaryDirectory()
        self.out = Path(self.tmp.name)
        self.ledger = {"entries": []}
        self.previous = provider_caps.qualification(MINI, 15)

    def tearDown(self):
        provider_caps.SPEND_QUALIFICATIONS.pop((MINI, 15.0), None)
        if self.previous is not None:
            provider_caps.SPEND_QUALIFICATIONS[(MINI, 15.0)] = self.previous
        self.tmp.cleanup()

    def run_probe(self, transport=None, approval=None, live=False):
        return probe.run_probe(MINI, 15, transport or FakeTransport(),
                               approval or dict(APPROVAL), self.ledger,
                               self.out, live=live)

    def test_selftest_never_qualifies(self):
        receipt = self.run_probe()
        self.assertFalse(receipt["qualified"])
        self.assertEqual(receipt["kind"], "probe-selftest")
        self.assertFalse(provider_caps.is_qualified(MINI, 15))
        self.assertEqual(self.ledger["entries"][0]["state"], "committed")
        self.assertEqual(len(list(self.out.glob("*-selftest-*.json"))), 1)

    def test_live_success_records_qualification(self):
        receipt = self.run_probe(live=True)
        self.assertTrue(receipt["qualified"])
        self.assertTrue(provider_caps.is_qualified(MINI, 15))
        path = next(self.out.glob("*-qualification-*.json"))
        self.assertEqual(provider_caps.qualification(MINI, 15), str(path))
        self.assertEqual(receipt["usd"], 0.18)
        self.assertEqual(self.ledger["entries"][0]["provider_id"], "task-1")

    def test_approval_must_name_the_exact_configuration(self):
        for approval in (
            {**APPROVAL, "verdict": "REVISE"},
            {**APPROVAL, "model": "bytedance/seedance-2-5"},
            {**APPROVAL, "seconds": 10},
            {**APPROVAL, "budget_usd": 0.01},
            {**APPROVAL, "plan_sha256": "x"},
        ):
            with self.assertRaises(probe.ProbeError):
                self.run_probe(approval=approval)
        self.assertEqual(self.ledger["entries"], [])
        self.assertFalse(provider_caps.is_qualified(MINI, 15))

    def test_failure_leaves_configuration_provisional(self):
        with self.assertRaisesRegex(RuntimeError, "probe provider died"):
            self.run_probe(transport=FakeTransport(fail=True), live=True)
        self.assertFalse(provider_caps.is_qualified(MINI, 15))
        self.assertEqual(self.ledger["entries"][0]["state"], "failed")

    def test_overage_is_charged_and_blocks_qualification(self):
        with self.assertRaisesRegex(probe.ProbeError, "exceeds approved budget"):
            self.run_probe(transport=FakeTransport(credits=1000), live=True)
        self.assertFalse(provider_caps.is_qualified(MINI, 15))
        entry = self.ledger["entries"][0]
        self.assertEqual(entry["state"], "committed")
        self.assertEqual(entry["usd"], 5.0)

    def test_payload_sends_an_integer_duration(self):
        payload = probe._payload(MINI, 15.0)
        self.assertIsInstance(payload["input"]["duration"], int)
        self.assertEqual(payload["input"]["duration"], 15)

    def test_retry_uses_a_new_attempt_key(self):
        with self.assertRaises(RuntimeError):
            self.run_probe(transport=FakeTransport(fail=True))
        self.run_probe()
        keys = [entry["key"] for entry in self.ledger["entries"]]
        self.assertEqual(keys[-1], keys[0].replace("-a1", "-a2"))

    def test_probe_passes_the_provider_key_not_the_ledger_key(self):
        transport = FakeTransport()
        probe.run_probe(MINI, 15, transport, dict(APPROVAL), self.ledger,
                        self.out, live=False, api_key="provider-key")
        self.assertEqual(transport.keys, ["provider-key"])

    def test_probe_quote_refuses_disabled_and_out_of_range(self):
        with self.assertRaises(provider_caps.CapabilityError):
            provider_caps.probe_quote("bytedance/seedance-2-5", 15)
        with self.assertRaises(provider_caps.CapabilityError):
            provider_caps.probe_quote(MINI, 30)
        self.assertEqual(provider_caps.probe_quote(MINI, 8)["credits"], 19.2)


class PairTests(unittest.TestCase):
    def test_self_test_covers_pairs(self):
        self.assertEqual(run_pair.self_test(), [1, 2, 6])

    def test_pair1_is_deterministic_and_distinct(self):
        first = run_pair.pair1()
        second = run_pair.pair1()
        self.assertEqual(first["control"]["source_sha256"],
                         second["control"]["source_sha256"])
        self.assertTrue(first["distinct_sources"])
        self.assertFalse(first["paid"])

    def test_pair6_differs_only_in_camera(self):
        result = run_pair.pair6()
        self.assertEqual(result["held_constant"]["shot_fields_diff"], ["camera"])
        self.assertNotEqual(result["control"]["source_sha256"],
                            result["treatment"]["source_sha256"])

    def test_pair2_reports_blocked_or_uncompared(self):
        result = run_pair.pair2()
        self.assertIn(result["status"], ("blocked", "offline-rendered-uncompared"))
        if result["status"] == "blocked":
            self.assertTrue(result["treatment"]["blocked"])
            self.assertEqual(result["repetitions"], 0)
        else:
            self.assertFalse(result["treatment"]["blocked"])
            self.assertEqual(result["treatment"]["frames"], 360)


if __name__ == "__main__":
    unittest.main()
