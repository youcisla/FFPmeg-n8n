"""Versioned approval manifest (P1-4)."""

import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import approval_v2  # noqa: E402
import cinematic_ir  # noqa: E402
import long_pipeline as lp  # noqa: E402

SOURCE = ROOT / "series" / "business-collapse-short-001"


def lf_hash(path):
    return hashlib.sha256(Path(path).read_bytes().replace(b"\r\n", b"\n")).hexdigest()


class ApprovalV2Tests(unittest.TestCase):
    def make_case(self, tmp, verdict="APPROVED", with_digests=True, extra=""):
        root = Path(tmp) / "episode"
        root.mkdir()
        shutil.copyfile(SOURCE / "series.json", root / "series.json")
        shutil.copyfile(SOURCE / "script.md", root / "script.md")
        digests = ""
        if with_digests:
            digests = (
                "\n- Current raw-byte script SHA256:\n  `" + lf_hash(root / "script.md") + "`."
                "\n- Current raw-byte series JSON SHA256:\n  `" + lf_hash(root / "series.json") + "`.\n")
        (root / "REVIEW.md").write_text(
            f"# review\n\n## round\n\n- Verdict: **{verdict}**.\n{digests}{extra}", encoding="utf8")
        series = json.loads((root / "series.json").read_text(encoding="utf8"))
        run = Path(tmp) / "run"
        return root, run, series

    def build(self, tmp, **kwargs):
        root, run, series = self.make_case(tmp, **kwargs)
        ir = cinematic_ir.series_v1_to_v2(series)
        manifest = approval_v2.build(
            run, root / "series.json", series, ir, "run-1", 10.0,
            series["kie"]["model"], series["kie"], "compiler-1", "voice-1")
        return root, run, series, manifest

    def test_build_and_verify(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series, manifest = self.build(tmp)
            loaded = approval_v2.load_and_verify(run, root / "series.json")
            self.assertEqual(loaded["schema_version"], 2)
            self.assertEqual(loaded["ir_sha256"], manifest["ir_sha256"])
            self.assertEqual(loaded["review"]["verdict"], "APPROVED")

    def test_missing_review_refuses(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series = self.make_case(tmp)
            (root / "REVIEW.md").unlink()
            with self.assertRaises(approval_v2.ApprovalError):
                approval_v2.build(run, root / "series.json", series,
                                  cinematic_ir.series_v1_to_v2(series), "r", 10.0,
                                  series["kie"]["model"], series["kie"], "c", "voice")

    def test_approved_record_without_digests_refuses(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series = self.make_case(tmp, with_digests=False)
            with self.assertRaises(approval_v2.ApprovalError):
                approval_v2.build(run, root / "series.json", series,
                                  cinematic_ir.series_v1_to_v2(series), "r", 10.0,
                                  series["kie"]["model"], series["kie"], "c", "voice")

    def test_two_complete_approved_records_are_ambiguous(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series = self.make_case(tmp)
            text = (root / "REVIEW.md").read_text(encoding="utf8")
            (root / "REVIEW.md").write_text(text + "\n" + text, encoding="utf8")
            with self.assertRaisesRegex(approval_v2.ApprovalError, "record_sha256"):
                approval_v2.build(run, root / "series.json", series,
                                  cinematic_ir.series_v1_to_v2(series), "r", 10.0,
                                  series["kie"]["model"], series["kie"], "c", "voice")

    def test_duplicate_verdicts_in_one_block_are_ambiguous(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series = self.make_case(tmp)
            text = (root / "REVIEW.md").read_text(encoding="utf8")
            (root / "REVIEW.md").write_text(
                text.replace("Verdict: **APPROVED**",
                             "Verdict: **REVISE**\n- Verdict: **APPROVED**"),
                encoding="utf8")
            with self.assertRaises(approval_v2.ApprovalError):
                approval_v2.build(run, root / "series.json", series,
                                  cinematic_ir.series_v1_to_v2(series), "r", 10.0,
                                  series["kie"]["model"], series["kie"], "c", "voice")

    def test_identical_duplicate_fields_are_ambiguous(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series = self.make_case(tmp)
            text = (root / "REVIEW.md").read_text(encoding="utf8")
            (root / "REVIEW.md").write_text(
                text + "\n- Verdict: **APPROVED**.\n", encoding="utf8")
            with self.assertRaises(approval_v2.ApprovalError):
                approval_v2.build(run, root / "series.json", series,
                                  cinematic_ir.series_v1_to_v2(series), "r", 10.0,
                                  series["kie"]["model"], series["kie"], "c", "voice")

    def test_verdict_prefixes_are_not_approved(self):
        for bad in ("APPROVED_PENDING", "APPROVED2", "APPROVED-PENDING"):
            with tempfile.TemporaryDirectory() as tmp:
                root, run, series = self.make_case(tmp, verdict=bad)
                with self.assertRaises(approval_v2.ApprovalError):
                    approval_v2.build(run, root / "series.json", series,
                                      cinematic_ir.series_v1_to_v2(series), "r", 10.0,
                                      series["kie"]["model"], series["kie"], "c", "voice")

    def test_malformed_verdict_beside_valid_one_is_ambiguous(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series = self.make_case(tmp)
            text = (root / "REVIEW.md").read_text(encoding="utf8")
            (root / "REVIEW.md").write_text(
                text + "\n- Verdict: **APPROVED_PENDING**.\n", encoding="utf8")
            with self.assertRaises(approval_v2.ApprovalError):
                approval_v2.build(run, root / "series.json", series,
                                  cinematic_ir.series_v1_to_v2(series), "r", 10.0,
                                  series["kie"]["model"], series["kie"], "c", "voice")

    def test_verdict_fields_are_line_scoped(self):
        cases = [
            "- Verdict: **APPROVED**. Result: **REVISE**.\n",
            "- Verdict:\nAPPROVED is the previous round's outcome.\n",
        ]
        for extra in cases:
            with tempfile.TemporaryDirectory() as tmp:
                root, run, series = self.make_case(tmp)
                text = (root / "REVIEW.md").read_text(encoding="utf8")
                (root / "REVIEW.md").write_text(
                    text.replace("- Verdict: **APPROVED**.", extra), encoding="utf8")
                with self.assertRaises(approval_v2.ApprovalError):
                    approval_v2.build(run, root / "series.json", series,
                                      cinematic_ir.series_v1_to_v2(series), "r", 10.0,
                                      series["kie"]["model"], series["kie"], "c", "voice")

    def test_tampered_verdict_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series, _ = self.build(tmp)
            path = run / "approval_v2.json"
            manifest = json.loads(path.read_text(encoding="utf8"))
            manifest["review"]["verdict"] = "REVISE"
            path.write_text(json.dumps(manifest), encoding="utf8")
            with self.assertRaisesRegex(approval_v2.ApprovalError, "not APPROVED"):
                approval_v2.load_and_verify(run, root / "series.json")

    def test_explicit_record_hash_selects_from_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series = self.make_case(tmp)
            first = approval_v2.review_records(root / "REVIEW.md")[0]["record_sha256"]
            text = (root / "REVIEW.md").read_text(encoding="utf8")
            second = text.split("# review", 1)[-1]
            marker = second.index("`") + 1
            flipped = "0" if second[marker] != "0" else "1"
            second = second[:marker] + flipped + second[marker + 1:]
            (root / "REVIEW.md").write_text(text + "\n# second\n\n" + second, encoding="utf8")
            with self.assertRaisesRegex(approval_v2.ApprovalError, "record_sha256"):
                approval_v2.approved_record(root / "REVIEW.md")
            record = approval_v2.approved_record(root / "REVIEW.md", record_sha256=first)
            self.assertEqual(record["record_sha256"], first)

    def test_references_sort_and_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series = self.make_case(tmp)
            manifest = approval_v2.build(
                run, root / "series.json", series,
                cinematic_ir.series_v1_to_v2(series), "r", 10.0,
                series["kie"]["model"], series["kie"], "c", "voice",
                references=[{"id": "b", "sha256": "2"}, {"id": "a", "sha256": "1"}])
            self.assertEqual([ref["id"] for ref in manifest["references"]], ["a", "b"])

    def test_build_requires_script(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series = self.make_case(tmp)
            (root / "script.md").unlink()
            with self.assertRaisesRegex(approval_v2.ApprovalError, "script.md"):
                approval_v2.build(run, root / "series.json", series,
                                  cinematic_ir.series_v1_to_v2(series), "r", 10.0,
                                  series["kie"]["model"], series["kie"], "c", "voice")

    def test_revise_verdict_refuses(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series = self.make_case(tmp, verdict="REVISE")
            with self.assertRaises(approval_v2.ApprovalError):
                approval_v2.build(run, root / "series.json", series,
                                  cinematic_ir.series_v1_to_v2(series), "r", 10.0,
                                  series["kie"]["model"], series["kie"], "c", "voice")

    def test_tampering_blocks_verification(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series, _ = self.build(tmp)
            ir_path = run / "ir.json"
            data = json.loads(ir_path.read_text(encoding="utf8"))
            data["project"]["title"] = "changed"
            ir_path.write_text(json.dumps(data, sort_keys=True, separators=(",", ":")),
                               encoding="utf8")
            with self.assertRaisesRegex(approval_v2.ApprovalError, "IR changed"):
                approval_v2.load_and_verify(run, root / "series.json")
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series, _ = self.build(tmp)
            (root / "series.json").write_text("{}", encoding="utf8")
            with self.assertRaisesRegex(approval_v2.ApprovalError, "series changed"):
                approval_v2.load_and_verify(run, root / "series.json")
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series, _ = self.build(tmp)
            (root / "script.md").write_text("changed", encoding="utf8")
            with self.assertRaisesRegex(approval_v2.ApprovalError, "script changed"):
                approval_v2.load_and_verify(run, root / "series.json")
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series, _ = self.build(tmp)
            (root / "script.md").unlink()
            with self.assertRaisesRegex(approval_v2.ApprovalError, "missing"):
                approval_v2.load_and_verify(run, root / "series.json")

    def test_placeholder_voice_refuses(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series = self.make_case(tmp)
            with self.assertRaises(approval_v2.ApprovalError):
                approval_v2.build(run, root / "series.json", series,
                                  cinematic_ir.series_v1_to_v2(series), "r", 10.0,
                                  series["kie"]["model"], series["kie"], "c", "REPLACE_ME")

    def test_unknown_schema_version_refuses(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series, _ = self.build(tmp)
            manifest_path = run / "approval_v2.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf8"))
            manifest["schema_version"] = 1
            manifest_path.write_text(json.dumps(manifest), encoding="utf8")
            with self.assertRaisesRegex(approval_v2.ApprovalError, "schema_version"):
                approval_v2.load_and_verify(run, root / "series.json")

    def test_run_with_v2_manifest_is_not_executable(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp) / "run"
            series = lp.load_series(SOURCE / "series.json")
            lp.init_run(run, series, 10.0)
            (run / "approval_v2.json").write_text("{}", encoding="utf8")
            with self.assertRaisesRegex(SystemExit, "approval_v2"):
                lp.load_run(run, segments_range=(1, 32))

    def test_existing_manifest_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, run, series, _ = self.build(tmp)
            with self.assertRaisesRegex(approval_v2.ApprovalError, "must be empty"):
                approval_v2.build(run, root / "series.json", series,
                                  cinematic_ir.series_v1_to_v2(series), "r", 10.0,
                                  series["kie"]["model"], series["kie"], "c", "voice")


if __name__ == "__main__":
    unittest.main()
