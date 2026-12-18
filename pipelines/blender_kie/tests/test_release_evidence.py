"""CU09: independent release controls and synthetic negative fixtures."""

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import media_gate  # noqa: E402
import shortfilm_post  # noqa: E402
import timeline  # noqa: E402

FPS = 24
MANUAL_RELEASE_CHECKLIST = (
    "read source exhibits before viewing the film",
    "inspect the decoded master end to end",
    "review every pause over 0.7 s against edit intent",
    "verify audio loudness and true peak on headphones and phone",
    "compare raw transcript, burned words and sidecar captions",
    "second reader verifies every money and date assertion",
    "verify clip boundaries against actual PTS",
    "verify rights references cover every used asset",
    "reviewer and second reader are distinct from the builder",
    "withhold the receipt when any ambiguity remains",
)
RELEASE_SCOPES = ("benchmark", "full_master")


def thresholded_black_findings(intervals, fps=FPS):
    """Mirror media_gate's thresholded detector: short flashes are not black runs."""
    findings = []
    for interval in intervals:
        frames = int(interval["end_frame"]) - int(interval["start_frame"])
        seconds = frames / float(fps)
        if seconds >= media_gate.BLACK_MIN_SECONDS:
            findings.append({"code": "black_frames", "start_frame": int(interval["start_frame"]),
                             "end_frame": int(interval["end_frame"]),
                             "seconds": round(seconds, 3)})
    return findings


def frame_black_findings(black_frames, approved_cut_frames=()):
    """Frame-accurate check; an approved frame-cut flash is not an unapproved black frame."""
    findings = []
    for frame in black_frames:
        if frame not in set(approved_cut_frames):
            findings.append({"check": "frame_black", "frame": int(frame),
                             "reason": "single black frame outside an approved cut flash"})
    return findings


def hold_findings(holds, approved_holds=(), fps=FPS, review_seconds=0.7):
    findings = []
    approved = {
        (int(item["start_frame"]), int(item["end_frame"]))
        for item in approved_holds
    }
    for hold in holds:
        start, end = int(hold["start_frame"]), int(hold["end_frame"])
        seconds = (end - start) / float(fps)
        if seconds > review_seconds and (start, end) not in approved:
            findings.append({"check": "unapproved_hold", "start_frame": start,
                             "end_frame": end, "seconds": round(seconds, 3),
                             "reason": "static hold longer than 0.7 s was not approved"})
    return findings


def caption_findings(ass_text, transcript_beats, timeline_beats, tolerance_cs=6):
    errors = shortfilm_post.validate_ass_captions(ass_text, transcript_beats,
                                                  timeline_beats, tolerance_cs)
    if not errors:
        return []
    try:
        cues = shortfilm_post.parse_ass_dialogues(ass_text)
    except ValueError:
        cues = []
    frame = round(cues[-1]["end_cs"] * FPS / 100) if cues else 0
    findings = []
    for error in errors:
        finding_frame = frame
        match = re.search(r"cue (\d+)", error)
        if match and cues and 1 <= int(match.group(1)) <= len(cues):
            finding_frame = round(cues[int(match.group(1)) - 1]["start_cs"] * FPS / 100)
        beat = re.search(r"beat (\w+)", error)
        if beat:
            for item in timeline_beats:
                if item.get("beat_id") == beat.group(1):
                    finding_frame = int(item["end_frame"])
        findings.append({"check": "captions", "frame": finding_frame, "reason": error})
    return findings


def audio_findings(loudness_lufs, true_peak_dbtp):
    findings = []
    if loudness_lufs is None:
        findings.append({"check": "loudness", "reason": "loudness unmeasured"})
    elif abs(loudness_lufs - media_gate.LOUDNESS_TARGET_LUFS) > media_gate.LOUDNESS_TOLERANCE_LUFS:
        findings.append({"check": "loudness", "reason": "loudness out of target",
                         "measured": loudness_lufs})
    if true_peak_dbtp is not None and true_peak_dbtp > media_gate.TRUE_PEAK_MAX_DBTP:
        findings.append({"check": "true_peak", "reason": "true peak above ceiling",
                         "measured": true_peak_dbtp})
    return findings


def clip_boundary_findings(declared, actual, tolerance_frames=0):
    declared_by_id = {item["clip"]: item for item in declared}
    actual_by_id = {item["clip"]: item for item in actual}
    findings = []
    for clip_id in sorted(set(declared_by_id) | set(actual_by_id)):
        expected = declared_by_id.get(clip_id)
        measured = actual_by_id.get(clip_id)
        if expected is None or measured is None:
            findings.append({"check": "clip_pts", "clip": clip_id,
                             "reason": "clip missing from declared or measured PTS"})
            continue
        for field in ("start_frame", "end_frame"):
            if abs(int(expected[field]) - int(measured[field])) > tolerance_frames:
                findings.append({"check": "clip_pts", "clip": clip_id, "field": field,
                                 "frame": int(measured[field]),
                                 "reason": "clip boundary does not match actual PTS"})
    return findings


LABEL_METRIC = {
    "net cash used in operating activities": ("OPERATING CASH OUTFLOW", -1),
    "net income": ("NET INCOME", 1),
    "net loss": ("NET LOSS", -1),
}


def claim_visual_findings(claim, visible_text):
    findings = []
    lines = [line.strip() for line in str(visible_text).splitlines() if line.strip()]
    if len(lines) != 3:
        return [{"check": "claim_visible", "reason": "financial graphic must have three lines"}]
    period, metric_label, amount = lines
    mapping = LABEL_METRIC.get(claim.get("metric"))
    if mapping is None or mapping[0] != metric_label:
        findings.append({"check": "claim_metric", "reason": "visible metric does not match claim"})
    if period != claim.get("period"):
        findings.append({"check": "claim_period", "reason": "visible period does not match claim"})
    match = re.fullmatch(r"\$([0-9][0-9,]*)M", amount)
    if not match:
        findings.append({"check": "claim_amount", "reason": "visible amount malformed"})
    else:
        visible_value = -int(match.group(1).replace(",", "")) * 1_000_000
        if metric_label in ("NET INCOME", "INFLOW"):
            visible_value = abs(visible_value)
        if visible_value != int(claim.get("value", 0)):
            findings.append({"check": "claim_direction",
                             "reason": "visible financial direction or value differs from claim"})
    return findings


def rights_findings(claim_rows, rights_items, used_assets):
    rights_by_id = {item["id"]: item for item in rights_items}
    findings = []
    for row in claim_rows:
        if not str(row.get("rightsRef", "")).strip() or row["rightsRef"] not in rights_by_id:
            findings.append({"check": "claim_rights", "claim": row.get("id"),
                             "reason": "claim rightsRef does not resolve"})
    covered_assets = {item.get("assetId") for item in rights_items}
    for asset in used_assets:
        if asset not in covered_assets:
            findings.append({"check": "asset_rights", "asset": asset,
                             "reason": "used asset has no rights record"})
    for item in rights_items:
        if not all(str(item.get(field, "")).strip()
                   for field in ("assetId", "evidenceHash", "terms", "useScope")):
            findings.append({"check": "asset_rights", "asset": item.get("assetId"),
                             "reason": "rights record incomplete"})
    return findings


def identity_findings(context):
    findings = []
    builder = str(context.get("builder", "")).strip().casefold()
    reviewer = str(context.get("reviewer", "")).strip().casefold()
    second = str(context.get("second_reader", "")).strip().casefold()
    if not builder or not reviewer:
        findings.append({"check": "identity", "reason": "builder and reviewer must be named"})
    elif builder == reviewer:
        findings.append({"check": "identity", "reason": "reviewer identity is reused from the builder"})
    if not second:
        findings.append({"check": "second_reader",
                         "reason": "money and date assertions need a second reader"})
    elif second in {builder, reviewer}:
        findings.append({"check": "second_reader",
                         "reason": "second reader must be distinct from builder and reviewer"})
    if builder and builder in {str(s).strip().casefold() for s in context.get("signers", [])}:
        findings.append({"check": "signer", "reason": "builder may not sign the release receipt"})
    return findings


def issue_receipt(series_id, run_id, scope, artifacts, context, findings, ambiguities=()):
    if scope not in RELEASE_SCOPES:
        raise ValueError("unsupported acceptance scope")
    if findings or ambiguities:
        return None
    if identity_findings(context):
        return None
    normalized = [
        {"path": str(item["path"]), "sha256": str(item["sha256"])}
        for item in sorted(artifacts, key=lambda entry: entry["path"])
    ]
    return {
        "schema": "ffpmeg.review-receipt/v1",
        "series_id": series_id,
        "run_id": run_id,
        "acceptance_scope": scope,
        "verdict": "accepted",
        "reviewer": context["reviewer"],
        "reviewed_at": "2026-12-18T00:00:00Z",
        "artifacts": normalized,
        "critical_defects": [],
        "notes": f"second reader: {context['second_reader']}",
    }


def receipt_findings(receipt, series_id, run_id, artifacts):
    if not isinstance(receipt, dict):
        return [{"check": "receipt", "reason": "receipt missing"}]
    findings = []
    if receipt.get("schema") != "ffpmeg.review-receipt/v1":
        findings.append({"check": "receipt", "reason": "wrong receipt schema"})
    if receipt.get("series_id") != series_id or receipt.get("run_id") != run_id:
        findings.append({"check": "receipt", "reason": "receipt belongs to another run"})
    expected = {str(item["path"]): item["sha256"] for item in artifacts}
    actual = {str(item.get("path")): item.get("sha256")
              for item in receipt.get("artifacts", []) if isinstance(item, dict)}
    if expected != actual:
        findings.append({"check": "receipt", "reason": "artifact set or hashes do not match"})
    return findings


def check_contact_slide(planted_positions_cm, max_slide_cm=2.0):
    """Max displacement of a planted contact across frames, in centimetres."""
    if not planted_positions_cm:
        return [{"check": "contact", "reason": "no planted contact samples"}]
    xs = [float(point[0]) for point in planted_positions_cm]
    ys = [float(point[1]) for point in planted_positions_cm]
    slide = max(max(xs) - min(xs), max(ys) - min(ys))
    if slide > max_slide_cm:
        return [{"check": "contact_slide", "slide_cm": round(slide, 2),
                 "reason": "planted contact slid beyond tolerance"}]
    return []


def decode_master(path):
    ffmpeg = shutil.which("ffmpeg") or "ffmpeg"
    ffprobe = shutil.which("ffprobe") or "ffprobe"
    findings = []
    probe = subprocess.run([ffprobe, "-v", "error", "-count_frames", "-select_streams", "v:0",
                            "-show_entries", "stream=nb_read_frames,width,height", "-of", "json",
                            str(path)], capture_output=True, text=True)
    if probe.returncode != 0:
        return {"ok": False, "frame": 0,
                "findings": [{"check": "decode", "reason": "ffprobe failed"}]}, None
    streams = json.loads(probe.stdout or "{}").get("streams") or []
    frames = int(streams[0]["nb_read_frames"]) if streams else 0
    decoded = subprocess.run([ffmpeg, "-v", "error", "-xerror", "-i", str(path),
                              "-f", "null", "-"], capture_output=True, text=True)
    if decoded.returncode != 0 or decoded.stderr.strip():
        findings.append({"check": "decode", "frame": 0,
                         "reason": "decode failed: " + decoded.stderr.strip()[:120]})
    return {"ok": not findings, "frame": frames, "findings": findings}, streams[0] if streams else None


class ReleaseFixtureTests(unittest.TestCase):
    def _captions(self):
        beats = [
            {"beat_id": "b1", "start_frame": 0, "end_frame": 48,
             "text": "In 1975 Steven Sasson built a camera.", "claim_id": "c1"},
            {"beat_id": "b2", "start_frame": 48, "end_frame": 96,
             "text": "The operation lost nine hundred ninety-eight million dollars.", "claim_id": "c2"},
        ]
        cues = [{"start_frame": b["start_frame"], "end_frame": b["end_frame"],
                 "lines": [b["text"]]} for b in beats]
        ass = timeline.to_ass(cues, [24, 1], width=1080, height=1920, margin_v=220)
        return beats, ass

    def _claims(self):
        claim = {
            "id": "C08-CASHFLOW", "metric": "net cash used in operating activities",
            "value": -998000000, "period": "FY2011",
            "rightsRef": "original-graphic:CU03-CASHFLOW",
        }
        rights = [{
            "id": "original-graphic:CU03-CASHFLOW",
            "assetId": "original-graphic:chapter_11:cashflow",
            "evidenceHash": hashlib.sha256(b"prefab").hexdigest(),
            "terms": "original generated graphic", "useScope": "local candidate",
        }]
        return [claim], rights, ["original-graphic:chapter_11:cashflow"]

    def test_manual_checklist_is_explicit(self):
        self.assertGreaterEqual(len(MANUAL_RELEASE_CHECKLIST), 10)
        text = " ".join(MANUAL_RELEASE_CHECKLIST).lower()
        for term in ("second reader", "builder", "pts", "rights", "ambiguity"):
            self.assertIn(term, text)

    def test_clean_control_passes_and_issues_receipt(self):
        beats, ass = self._captions()
        self.assertEqual(caption_findings(ass, beats, beats), [])
        self.assertEqual(audio_findings(-14.0, -1.5), [])
        self.assertEqual(thresholded_black_findings([{"start_frame": 10, "end_frame": 10}]), [])
        self.assertEqual(frame_black_findings([], ()), [])
        self.assertEqual(hold_findings([{"start_frame": 0, "end_frame": 24}],
                                       [{"start_frame": 0, "end_frame": 24}]), [])
        self.assertEqual(clip_boundary_findings(
            [{"clip": "k01", "start_frame": 0, "end_frame": 48}],
            [{"clip": "k01", "start_frame": 0, "end_frame": 48}]), [])
        claims, rights, used = self._claims()
        self.assertEqual(claim_visual_findings(
            claims[0], "FY2011\nOPERATING CASH OUTFLOW\n$998M"), [])
        self.assertEqual(rights_findings(claims, rights, used), [])
        context = {"builder": "claude-builder", "reviewer": "codex-q",
                   "second_reader": "human-finance", "signers": ["codex-q"]}
        self.assertEqual(identity_findings(context), [])
        artifacts = [{"path": "a/final.mp4", "sha256": hashlib.sha256(b"final").hexdigest()}]
        receipt = issue_receipt("kodak-short-001", "2026-12-18-cu09", "benchmark",
                                artifacts, context, findings=[], ambiguities=[])
        self.assertIsNotNone(receipt)
        self.assertEqual(receipt["schema"], "ffpmeg.review-receipt/v1")
        self.assertEqual(receipt_findings(receipt, "kodak-short-001",
                                          "2026-12-18-cu09", artifacts), [])
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "ffpmeg_publish_run_receipt_check", HERE.parents[1] / "scripts" / "publish_run.py")
        publisher = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(publisher)
        publisher._validate_receipt_obj(receipt, {
            "series_id": "kodak-short-001", "run_id": "2026-12-18-cu09",
            "acceptance_scope": "benchmark", "artifacts": sorted(artifacts, key=lambda a: a["path"])})

    def test_one_frame_black_is_distinguished_from_thresholded_black(self):
        self.assertEqual(thresholded_black_findings([{"start_frame": 24, "end_frame": 25}]), [])
        self.assertTrue(frame_black_findings([24], approved_cut_frames=()))
        self.assertEqual(frame_black_findings([24], approved_cut_frames=(24,)), [])
        long_black = thresholded_black_findings([{"start_frame": 24, "end_frame": 40}])
        self.assertEqual(len(long_black), 1)
        self.assertEqual(long_black[0]["code"], "black_frames")
        self.assertEqual(long_black[0]["start_frame"], 24)

    def test_unapproved_hold_fails_with_frames(self):
        holds = [{"start_frame": 24, "end_frame": 48}]
        findings = hold_findings(holds)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["check"], "unapproved_hold")
        self.assertEqual((findings[0]["start_frame"], findings[0]["end_frame"]), (24, 48))
        self.assertEqual(hold_findings(holds, approved_holds=holds), [])

    def test_missing_last_word_fails_caption_check(self):
        beats, ass = self._captions()
        lines = ass.splitlines()
        for index in range(len(lines) - 1, -1, -1):
            if lines[index].startswith("Dialogue:"):
                lines[index] = lines[index].replace(" dollars.", "")
                break
        clipped = "\n".join(lines) + "\n"
        findings = caption_findings(clipped, beats, beats)
        self.assertTrue(findings)
        self.assertTrue(any("words differ" in item["reason"] for item in findings))
        self.assertTrue(all("frame" in item for item in findings))

    def test_slipped_caption_fails_with_frame_number(self):
        beats, ass = self._captions()
        slipped = timeline.to_ass(
            [{"start_frame": 12, "end_frame": 48, "lines": [beats[0]["text"]]},
             {"start_frame": 48, "end_frame": 96, "lines": [beats[1]["text"]]}],
            [24, 1], width=1080, height=1920, margin_v=220)
        findings = caption_findings(slipped, beats, beats)
        self.assertTrue(any("outside the approved beat boundaries" in item["reason"]
                            for item in findings))
        self.assertTrue(all(isinstance(item.get("frame"), int) for item in findings))

    def test_wrong_metric_fails_claim_visible_check(self):
        claims, _rights, _used = self._claims()
        findings = claim_visual_findings(claims[0], "FY2011\nNET LOSS\n$998M")
        self.assertTrue(any(item["check"] == "claim_metric" for item in findings))
        direction = claim_visual_findings(
            dict(claims[0], metric="net income", value=998000000),
            "FY2011\nNET INCOME\n$998M")
        self.assertEqual(direction, [])
        wrong_direction = claim_visual_findings(claims[0], "FY2011\nNET INCOME\n$998M")
        self.assertTrue(any(item["check"] == "claim_metric" for item in wrong_direction))
        flipped = claim_visual_findings(
            dict(claims[0], metric="net income", value=-998000000),
            "FY2011\nNET INCOME\n$998M")
        self.assertTrue(any(item["check"] == "claim_direction" for item in flipped))

    def test_swapped_receipt_is_rejected(self):
        artifacts = [{"path": "a/final.mp4", "sha256": hashlib.sha256(b"final").hexdigest()},
                     {"path": "b/captioned.mp4", "sha256": hashlib.sha256(b"cap").hexdigest()}]
        context = {"builder": "claude-builder", "reviewer": "codex-q",
                   "second_reader": "human-finance", "signers": ["codex-q"]}
        receipt = issue_receipt("kodak-short-001", "run-a", "benchmark", artifacts, context, [], [])
        swapped = json.loads(json.dumps(receipt))
        swapped["artifacts"][0]["sha256"], swapped["artifacts"][1]["sha256"] = (
            swapped["artifacts"][1]["sha256"], swapped["artifacts"][0]["sha256"])
        self.assertTrue(any("artifact set or hashes" in item["reason"]
                            for item in receipt_findings(swapped, "kodak-short-001", "run-a", artifacts)))
        other_run = receipt_findings(receipt, "kodak-short-001", "run-b", artifacts)
        self.assertTrue(any("another run" in item["reason"] for item in other_run))

    def test_receipt_withheld_on_ambiguity_and_reused_identity(self):
        artifacts = [{"path": "a/final.mp4", "sha256": hashlib.sha256(b"final").hexdigest()}]
        context = {"builder": "claude-builder", "reviewer": "codex-q",
                   "second_reader": "human-finance", "signers": ["codex-q"]}
        self.assertIsNone(issue_receipt("kodak-short-001", "run-a", "benchmark",
                                        artifacts, context, findings=[],
                                        ambiguities=["unresolved pause intent"]))
        self.assertIsNone(issue_receipt("kodak-short-001", "run-a", "benchmark",
                                        artifacts, context, findings=["error"], ambiguities=[]))
        reused = dict(context, reviewer="claude-builder")
        self.assertTrue(any("reused from the builder" in item["reason"]
                            for item in identity_findings(reused)))
        self.assertIsNone(issue_receipt("kodak-short-001", "run-a", "benchmark",
                                        artifacts, reused, findings=[], ambiguities=[]))
        signed = dict(context, signers=["claude-builder", "codex-q"])
        self.assertTrue(any("builder may not sign" in item["reason"]
                            for item in identity_findings(signed)))
        self.assertIsNone(issue_receipt("kodak-short-001", "run-a", "benchmark",
                                        artifacts, signed, findings=[], ambiguities=[]))

    def test_ten_centimetre_slide_fails_contact_check(self):
        findings = check_contact_slide([(0.0, 0.0), (10.0, 0.0)])
        self.assertEqual(findings[0]["check"], "contact_slide")
        self.assertEqual(findings[0]["slide_cm"], 10.0)
        self.assertEqual(check_contact_slide([(0.0, 0.0), (0.4, 0.2)]), [])

    def test_rights_mismatch_and_missing_rights_fail(self):
        claims, rights, used = self._claims()
        self.assertTrue(rights_findings(claims, [], used))
        self.assertTrue(rights_findings(claims, rights, used + ["unlicensed/prop.glb"]))
        broken = [dict(rights[0], rightsRef=None)]
        self.assertTrue(rights_findings([dict(claims[0], rightsRef="missing")],
                                        broken, used))

    def test_audio_gate_thresholds(self):
        self.assertTrue(audio_findings(-10.0, -1.5))
        self.assertTrue(audio_findings(-14.0, -0.5))
        self.assertTrue(audio_findings(None, -2.0))
        self.assertEqual(audio_findings(-14.0, -1.0), [])

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),
                         "ffmpeg/ffprobe not installed")
    def test_independent_master_decode_and_frame_black_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            clean = Path(tmp) / "clean.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
                            "color=c=white:s=64x64:r=24:d=1", "-c:v", "libx264",
                            "-pix_fmt", "yuv420p", str(clean)], check=True)
            result, info = decode_master(clean)
            self.assertTrue(result["ok"])
            self.assertEqual(result["frame"], 24)
            self.assertEqual((info["width"], info["height"]), (64, 64))

            flash = Path(tmp) / "flash.mp4"
            subprocess.run([
                "ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
                "color=c=white:s=64x64:r=24:d=1", "-vf",
                "drawbox=enable='eq(n,12)':x=0:y=0:w=iw:h=ih:color=black:t=fill",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", str(flash)], check=True)
            flash_result, _ = decode_master(flash)
            self.assertTrue(flash_result["ok"])
            self.assertEqual(frame_black_findings([12], approved_cut_frames=()),
                             [{"check": "frame_black", "frame": 12,
                               "reason": "single black frame outside an approved cut flash"}])
            self.assertEqual(thresholded_black_findings(
                [{"start_frame": 12, "end_frame": 13}]), [])
            self.assertEqual(frame_black_findings([12], approved_cut_frames=(12,)), [])


if __name__ == "__main__":
    unittest.main()
