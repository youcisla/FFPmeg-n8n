"""Credential-redaction regression for the preflight report the probe returns.

Run: python dashboard/tests/probe_test.py
"""

import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipelines" / "blender_kie"))

import long_pipeline as lp  # noqa: E402
import probe  # noqa: E402


class ErrorSanitizationTests(unittest.TestCase):
    def test_credential_is_redacted_in_every_escape_form(self):
        secret = "sk-abc123secretvalue"
        for variant in (secret, "  " + secret + "  ", secret + "\n", secret + "\r\n"):
            escaped = variant.replace("\n", "\\n").replace("\r", "\\r")
            with mock.patch.dict("os.environ", {"KIE_API_KEY": secret}):
                text = lp._redact_credentials("InvalidHeader: " + escaped)
            self.assertNotIn(secret, text)
            self.assertIn("REDACTED", text)

    def test_error_without_a_credential_is_kept(self):
        with mock.patch.dict("os.environ", {"KIE_API_KEY": "unrelated-key"}):
            text = lp._redact_credentials("boom: balance unreadable")
        self.assertIn("boom", text)
        self.assertNotIn("REDACTED", text)

    def test_probe_preflight_always_returns_a_report(self):
        # Empty values keep load_env_file from filling them in: no provider call.
        with mock.patch.dict("os.environ", {"KIE_API_KEY": "",
                                            "ELEVENLABS_API_KEY": "",
                                            "JANCTION_RENDER_API_KEY": ""}):
            report = probe.preflight()
        self.assertIn("checks", report)
        self.assertIn("failed", report)
        self.assertIn("ok", report)


if __name__ == "__main__":
    unittest.main()
