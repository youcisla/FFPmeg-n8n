"""CU03: verified financial graphic labels and claim rows."""

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import asset_compiler  # noqa: E402

EXPECTED = {
    "period": "FY2011",
    "metric": "net cash used in operating activities",
    "display_metric": "OPERATING CASH OUTFLOW",
    "amount_display": "$998M",
    "value_usd": -998000000,
    "sources": {
        "S-06": "FY2011 Form 10-K filed 2012-02-29, net cash used in operating activities $(998) million",
        "S-08": "2012-01-19 Chapter 11 press release Exhibit 99.1",
    },
}
CLAIM_KEYS = {
    "id", "beat", "metric", "value", "unit", "period", "basis", "sourceId",
    "locator", "sourceHash", "status", "spoken", "display", "rightsRef",
}


def parse_cashflow_label(text):
    lines = [line.strip() for line in str(text).splitlines() if line.strip()]
    if len(lines) != 3:
        raise ValueError("cash-flow label must have period, metric and amount lines")
    period, metric, amount = lines
    if period != EXPECTED["period"]:
        raise ValueError("wrong reporting period")
    if metric != EXPECTED["display_metric"]:
        raise ValueError("wrong metric label")
    match = re.fullmatch(r"\$([0-9]{3})M", amount)
    if not match:
        raise ValueError("amount must be a positive magnitude in $M")
    value = -int(match.group(1)) * 1_000_000
    if value != EXPECTED["value_usd"]:
        raise ValueError("wrong cash-flow amount")
    return {
        "period": period,
        "metric": EXPECTED["metric"],
        "value_usd": value,
        "display": text,
    }


def validate_scene_labels(labels):
    if not isinstance(labels, list) or not labels:
        raise ValueError("scene has no labels")
    texts = [lab.get("text", "") for lab in labels if isinstance(lab, dict)]
    if not any("RECONSTRUCTION" in text.upper() for text in texts):
        raise ValueError("missing reconstruction notice")
    financial = [lab for lab in labels if "998M" in str(lab.get("text", ""))]
    if len(financial) != 1:
        raise ValueError("expected exactly one financial label")
    return parse_cashflow_label(financial[0]["text"]), financial[0]


def validate_claim_rows(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("claims must be a non-empty list")
    seen = set()
    for index, row in enumerate(rows):
        if not isinstance(row, dict) or not CLAIM_KEYS.issubset(row):
            raise ValueError(f"claim[{index}] missing required fields")
        if row["id"] in seen:
            raise ValueError(f"duplicate claim id: {row['id']}")
        seen.add(row["id"])
        if row["sourceId"] not in EXPECTED["sources"]:
            raise ValueError(f"claim[{index}] stale or unsupported source")
        if row["status"] != "verified":
            raise ValueError(f"claim[{index}] is not verified")
        if not str(row.get("rightsRef", "")).strip():
            raise ValueError(f"claim[{index}] missing rights notice/reference")
        if row["metric"] == EXPECTED["metric"]:
            if row["period"] != EXPECTED["period"] or row["value"] != EXPECTED["value_usd"]:
                raise ValueError(f"claim[{index}] metric/period/value mismatch")
            if parse_cashflow_label(row["display"])["value_usd"] != row["value"]:
                raise ValueError(f"claim[{index}] display does not match claim value")
    return rows


def _estimated_width(line, font_px):
    wide = set("MWOQ")
    narrow = set("I1.,:;'!|/ ")
    units = 0.0
    for ch in line.upper():
        units += 0.95 if ch in wide else 0.34 if ch in narrow else 0.64
    return units * font_px


class ClaimLabelTests(unittest.TestCase):
    def test_prefab_boardroom_label_states_operating_cash_outflow(self):
        prefabs = asset_compiler.load_prefabs()
        labels = prefabs["environments"]["chapter_11"]["labels"]
        parsed, label = validate_scene_labels(labels)
        self.assertEqual(parsed["period"], "FY2011")
        self.assertEqual(parsed["metric"], "net cash used in operating activities")
        self.assertEqual(parsed["value_usd"], -998000000)
        self.assertNotIn("LOSS", label["text"].upper())

    def test_label_layout_fits_without_clipping(self):
        labels = asset_compiler.load_prefabs()["environments"]["chapter_11"]["labels"]
        _, label = validate_scene_labels(labels)
        lines = [line for line in label["text"].splitlines() if line.strip()]
        self.assertEqual(len(lines), 3)
        width, height = label["res"]
        self.assertGreaterEqual(width, 640)
        self.assertGreaterEqual(height, 480)
        self.assertGreaterEqual(label["font_px"], 48)
        self.assertLessEqual(
            max(_estimated_width(line, label["font_px"]) for line in lines),
            0.9 * width,
        )
        self.assertLessEqual(label["font_px"] * len(lines), height)

    def test_wrong_metric_with_same_amount_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_cashflow_label("FY2011\nLOSS\n$998M")

    def test_wrong_sign_or_period_is_rejected(self):
        for text in ("FY2011\nOPERATING CASH OUTFLOW\n-$998M",
                     "FY2011\nOPERATING CASH INFLOW\n$998M",
                     "FY2012\nOPERATING CASH OUTFLOW\n$998M"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_cashflow_label(text)

    def test_missing_reconstruction_notice_is_rejected(self):
        labels = [{"text": "FY2011\nOPERATING CASH OUTFLOW\n$998M"}]
        with self.assertRaisesRegex(ValueError, "reconstruction notice"):
            validate_scene_labels(labels)

    def test_stale_source_and_missing_rights_notice_are_rejected(self):
        row = {
            "id": "C08-CASHFLOW", "beat": "c08",
            "metric": EXPECTED["metric"], "value": EXPECTED["value_usd"],
            "unit": "USD", "period": EXPECTED["period"], "basis": "reported",
            "sourceId": "S-06", "locator": "FY2011 Form 10-K cash-flow statement",
            "sourceHash": "a" * 64, "status": "verified",
            "spoken": "In 2011, operations burned nine hundred ninety-eight million dollars.",
            "display": "FY2011\nOPERATING CASH OUTFLOW\n$998M",
            "rightsRef": "original-graphic:CU03-CASHFLOW",
        }
        self.assertEqual(len(validate_claim_rows([row])), 1)
        stale = dict(row, sourceId="S-17")
        with self.assertRaisesRegex(ValueError, "stale or unsupported source"):
            validate_claim_rows([stale])
        missing = dict(row, rightsRef="")
        with self.assertRaisesRegex(ValueError, "rights notice"):
            validate_claim_rows([missing])
        wrong = dict(row, value=998000000)
        with self.assertRaisesRegex(ValueError, "mismatch"):
            validate_claim_rows([wrong])

    def test_supported_financial_claim_rows_are_consistent(self):
        rows = [
            {
                "id": "C08-CASHFLOW", "beat": "c08",
                "metric": EXPECTED["metric"], "value": EXPECTED["value_usd"],
                "unit": "USD", "period": EXPECTED["period"], "basis": "reported",
                "sourceId": "S-06", "locator": "FY2011 10-K cash-flow statement",
                "sourceHash": "a" * 64, "status": "verified",
                "spoken": "In 2011, operations burned nine hundred ninety-eight million dollars.",
                "display": "FY2011\nOPERATING CASH OUTFLOW\n$998M",
                "rightsRef": "original-graphic:CU03-CASHFLOW",
            },
            {
                "id": "C07-LICENSING", "beat": "c07",
                "metric": "licensing revenue from digital-capture patents",
                "value": 3000000000, "unit": "USD", "period": "2003-2012",
                "basis": "company-reported approximate", "sourceId": "S-08",
                "locator": "2012-01-19 Exhibit 99.1",
                "sourceHash": "a" * 64, "status": "verified",
                "spoken": "Licensing brought roughly three billion dollars.",
                "display": None, "rightsRef": "original-script:CU03",
            },
        ]
        validated = validate_claim_rows(rows)
        self.assertEqual({r["id"] for r in validated}, {"C08-CASHFLOW", "C07-LICENSING"})
        self.assertTrue(all(r["sourceId"] in EXPECTED["sources"] for r in validated))


if __name__ == "__main__":
    unittest.main()
