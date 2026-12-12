"""Capability registry and quote contract (P1-0)."""

import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import provider_caps as caps  # noqa: E402

MINI = "bytedance/seedance-2-mini"
TWO_FIVE = "bytedance/seedance-2-5"


class CapabilityTests(unittest.TestCase):
    def setUp(self):
        caps.SPEND_QUALIFICATIONS.clear()

    def test_mini_accepts_4_and_15_rejects_16(self):
        caps.check_request(MINI, 4)
        caps.check_request(MINI, 15)
        with self.assertRaises(caps.CapabilityError):
            caps.check_request(MINI, 16)

    def test_rejects_31_seconds_and_unknown_model(self):
        with self.assertRaises(caps.CapabilityError):
            caps.check_request(MINI, 31)
        with self.assertRaises(caps.CapabilityError):
            caps.check_request("bytedance/unknown", 15)

    def test_disabled_model_compiles_but_cannot_be_quoted(self):
        caps.check_request(TWO_FIVE, 8, for_spend=False)
        with self.assertRaises(caps.CapabilityError):
            caps.quote(TWO_FIVE, 8)

    def test_provisional_model_is_not_spendable_until_qualified(self):
        with self.assertRaises(caps.CapabilityError):
            caps.quote(MINI, 15, 15)
        with mock.patch.dict(caps.SPEND_QUALIFICATIONS, {(MINI, 15.0): "probe-1"}):
            self.assertEqual(caps.quote(MINI, 15, 15)["credits"], 72)
            with self.assertRaisesRegex(caps.CapabilityError, "not qualified"):
                caps.quote(MINI, 14, 14)

    def test_negative_and_non_finite_inputs_rejected(self):
        for bad in (-1, float("nan"), float("inf")):
            with self.assertRaises(caps.CapabilityError):
                caps.check_request(MINI, bad)
            with self.assertRaises(caps.CapabilityError):
                caps.check_request(MINI, 15, ref_video_seconds=bad)

    def test_reference_limits(self):
        caps.check_request(MINI, 15, ref_videos=3, ref_video_seconds=15)
        with self.assertRaises(caps.CapabilityError):
            caps.check_request(MINI, 15, ref_videos=4)
        with self.assertRaises(caps.CapabilityError):
            caps.check_request(MINI, 15, ref_video_seconds=16)

    def test_quote_matches_the_measured_task(self):
        q = caps.quote(MINI, 15, 15, for_spend=False)
        self.assertEqual(q["billed_seconds"], 30.0)
        self.assertEqual(q["credits"], 72)
        self.assertEqual(q["base_usd"], 0.36)
        self.assertEqual(q["reservation_usd"], 0.36)
        self.assertEqual(q["retry_allowance_usd"], 0.36)

    def test_quote_scales_with_duration(self):
        q = caps.quote(MINI, 10, 10, for_spend=False)
        self.assertEqual(q["credits"], 48)


if __name__ == "__main__":
    unittest.main()
