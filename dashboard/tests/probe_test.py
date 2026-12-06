"""Credential-redaction regression for dashboard/probe.py.

Run: python dashboard/tests/probe_test.py
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import probe  # noqa: E402


class ErrorSanitizationTests(unittest.TestCase):
    def test_credential_is_redacted(self):
        secret = "  sk-abc123secretvalue"
        text = probe._error_text(RuntimeError("InvalidHeader: " + secret), secret)
        self.assertNotIn("sk-abc123secretvalue", text)
        self.assertIn("REDACTED", text)

    def test_error_without_secret_is_kept(self):
        text = probe._error_text(RuntimeError("boom"), "")
        self.assertIn("boom", text)
        self.assertNotIn("REDACTED", text)

    def test_error_is_truncated(self):
        text = probe._error_text(RuntimeError("x" * 500), "")
        self.assertLessEqual(len(text), 200)


if __name__ == "__main__":
    unittest.main()
