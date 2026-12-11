"""Versioned approval manifest (v2).

One review record supplies the verdict and both digests; the record's canonical text is hashed
into the manifest. No current-file fallback: a missing or mixed record refuses. The manifest
freezes the IR, provider/model/config, compiler version and resolved voice so resume cannot
silently re-resolve them. Writes are atomic; a v2 run is never read as v1.
"""

import hashlib
import json
import os
import re
import time
from pathlib import Path

SCHEMA_VERSION = 2
MANIFEST = "approval_v2.json"
IR_FILE = "ir.json"
REVIEW = "REVIEW.md"
DIGEST_LABELS = (("script SHA256", "script_sha256"), ("series JSON SHA256", "series_sha256"))


class ApprovalError(ValueError):
    pass


def _canonical(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":"), allow_nan=False)


def _hash_text(text):
    return hashlib.sha256(text.replace("\r\n", "\n").encode("utf8")).hexdigest()


def _hash_file(path):
    return _hash_text(Path(path).read_text(encoding="utf8"))


def review_records(review_path):
    """Split REVIEW.md into heading-delimited blocks; each block is one review round."""
    path = Path(review_path)
    if not path.is_file():
        raise ApprovalError("no REVIEW.md beside the series")
    text = path.read_text(encoding="utf8")
    blocks = []
    current = []
    for line in text.splitlines(keepends=True):
        if re.match(r"^#{1,6}\s", line) and current:
            blocks.append("".join(current))
            current = [line]
        else:
            current.append(line)
    if current:
        blocks.append("".join(current))
    records = []
    for block in blocks:
        tokens = []
        for match in re.finditer(
                r"(?m)^[ \t]*(?:[-*][ \t]*)?(?:Verdict|Result):[ \t]*(.*)$", block):
            raw = match.group(1).replace("*", "").strip()
            if re.search(r"(?:Verdict|Result):", raw):
                tokens.append("__CONFLICT__")  # two labels on one line
            token = raw.split()[0] if raw else ""
            tokens.append(token.rstrip(".:;,"))
        digests = {}
        # Any repeated field, even an identical value, makes the record ambiguous; a
        # malformed verdict is ambiguous whether or not a valid one is also present.
        ambiguous = len(tokens) > 1
        if any(token not in {"APPROVED", "REVISE"} for token in tokens):
            ambiguous = True
        for label, key in DIGEST_LABELS:
            matches = list(re.finditer(
                r"Current raw-byte[^\n]{0,40}?" + label + r":\s*`?([0-9a-f]{64})`?", block))
            if len(matches) > 1:
                ambiguous = True
            if matches:
                digests[key] = matches[-1].group(1)
        verdicts = set(tokens)
        if tokens or digests:
            records.append({
                "verdict": (verdicts.pop() if len(verdicts) == 1 and not ambiguous
                            else None),
                "digests": digests,
                "ambiguous": ambiguous,
                "record_sha256": _hash_text(block.rstrip() + "\n"),
            })
    return records


def approved_record(review_path, record_sha256=None):
    """Select one APPROVED record; an explicit hash disambiguates a review history."""
    candidates = [record for record in review_records(review_path)
                  if record["verdict"] == "APPROVED"
                  and not record["ambiguous"]
                  and set(record["digests"]) == {"script_sha256", "series_sha256"}]
    if record_sha256 is not None:
        candidates = [record for record in candidates
                      if record["record_sha256"] == record_sha256]
        if not candidates:
            raise ApprovalError("no APPROVED record matches the requested hash")
    if not candidates:
        raise ApprovalError("no APPROVED review record with both digests")
    if len(candidates) != 1:
        raise ApprovalError(
            "more than one complete APPROVED review record; pass record_sha256 to select one")
    return candidates[0]


def build(run_dir, series_path, series, ir, run_uuid, approved_budget, model,
          provider_config, compiler_version, resolved_voice_id, references=None,
          record_sha256=None):
    """Create ir.json + approval_v2.json atomically in an empty, exclusive run directory."""
    run_dir = Path(run_dir)
    series_path = Path(series_path)
    run_dir.mkdir(parents=True, exist_ok=True)
    record = approved_record(series_path.parent / REVIEW, record_sha256=record_sha256)
    script_path = series_path.parent / "script.md"
    if not script_path.is_file():
        raise ApprovalError("script.md is required for a v2 approval")
    if _hash_file(script_path) != record["digests"]["script_sha256"]:
        raise ApprovalError("script.md does not match the APPROVED review record")
    if _hash_file(series_path) != record["digests"]["series_sha256"]:
        raise ApprovalError("series.json does not match the APPROVED review record")
    voice = str(resolved_voice_id or "")
    if not voice.strip() or voice == "REPLACE_ME":
        raise ApprovalError("resolved voice id is empty or still a placeholder")

    ir_text = _canonical(ir)
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "run_uuid": str(run_uuid),
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "approved_budget_usd": round(float(approved_budget), 4),
        "review": {
            "file": REVIEW,
            "verdict": record["verdict"],
            "record_sha256": record["record_sha256"],
            "script_sha256": record["digests"]["script_sha256"],
            "series_sha256": record["digests"]["series_sha256"],
        },
        "ir_sha256": hashlib.sha256(ir_text.encode("utf8")).hexdigest(),
        "provider": {
            "id": "kie",
            "model": model,
            "config_sha256": hashlib.sha256(_canonical(provider_config).encode()).hexdigest(),
        },
        "compiler_version": str(compiler_version),
        "voice_sha256": hashlib.sha256(voice.encode("utf8")).hexdigest(),
        "references": sorted(references or [], key=_canonical),
    }
    lock = run_dir / ".publishing"
    try:
        handle = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        raise ApprovalError("another approval publication is in progress") from None
    os.close(handle)
    try:
        # Emptiness is checked under the lock; two publishers cannot both pass.
        if any(path.name != lock.name for path in run_dir.iterdir()):
            raise ApprovalError("run directory must be empty for a v2 approval")
        for name, text in ((IR_FILE, ir_text + "\n"),
                           (MANIFEST, json.dumps(manifest, indent=2) + "\n")):
            path = run_dir / name
            tmp = path.with_name(path.name + ".tmp")
            with open(tmp, "x", encoding="utf8") as stream:
                stream.write(text)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(tmp, path)
            try:
                dfd = os.open(run_dir, os.O_RDONLY)
            except OSError:
                continue  # Windows cannot open a directory for fsync
            try:
                os.fsync(dfd)
            finally:
                os.close(dfd)
    finally:
        lock.unlink(missing_ok=True)
    return manifest


def load_and_verify(run_dir, series_path, review_path=None):
    """Verify a v2 manifest against the frozen IR and the series/script it approved.

    series_path is required: a run cannot be verified without the sources it approved.
    """
    run_dir = Path(run_dir)
    series_path = Path(series_path)
    manifest_path = run_dir / MANIFEST
    if not manifest_path.is_file():
        raise ApprovalError("not a v2 run (approval_v2.json missing)")
    manifest = json.loads(manifest_path.read_text(encoding="utf8"))
    if manifest.get("schema_version") != SCHEMA_VERSION:
        raise ApprovalError("approval_v2.json has an unknown schema_version")
    if manifest.get("review", {}).get("verdict") != "APPROVED":
        raise ApprovalError("manifest verdict is not APPROVED")
    ir_path = run_dir / IR_FILE
    if not ir_path.is_file():
        raise ApprovalError("v2 run is missing " + IR_FILE)
    ir_canonical = _canonical(json.loads(ir_path.read_text(encoding="utf8")))
    if hashlib.sha256(ir_canonical.encode("utf8")).hexdigest() != manifest["ir_sha256"]:
        raise ApprovalError("IR changed since approval")
    if _hash_file(series_path) != manifest["review"]["series_sha256"]:
        raise ApprovalError("series changed since approval")
    script = Path(series_path).parent / "script.md"
    if not script.is_file():
        raise ApprovalError("script.md is missing; cannot verify approval")
    if _hash_file(script) != manifest["review"]["script_sha256"]:
        raise ApprovalError("script changed since approval")
    review = Path(review_path) if review_path else Path(series_path).parent / REVIEW
    record = approved_record(review, record_sha256=manifest["review"]["record_sha256"])
    if (record["record_sha256"] != manifest["review"]["record_sha256"]
            or record["digests"]["script_sha256"] != manifest["review"]["script_sha256"]
            or record["digests"]["series_sha256"] != manifest["review"]["series_sha256"]):
        raise ApprovalError("review record does not match the approval")
    return manifest
