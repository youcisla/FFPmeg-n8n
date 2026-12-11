"""Per-shot approval and selective regeneration state (P5-3, P5-4).

Attempt records are append-only and immutable; the attempt artifact is a durable copy, so a
promotion interrupted between the copy and the candidate swap is completed by recover().
Promotion invalidates the run's final approval before it changes the candidate, which is the
safe direction if the process dies mid-promotion.
"""

import hashlib
import json
import math
import os
import shutil
import time
from pathlib import Path

import long_pipeline as core

VERDICTS = ("APPROVED", "REVISE")


class ShotStateError(ValueError):
    pass


def _sha256_file(path):
    return core._sha256_file(path)


def shot_inputs_sha256(shot, model="", reference_sha256=()):
    """Everything that decides what a shot's candidate is; any change needs a new approval."""
    body = {
        "shot": shot,
        "model": model,
        "references": sorted(str(item) for item in reference_sha256),
    }
    canonical = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf8")).hexdigest()


def ir_model(ir):
    """The model an IR run is bound to: its legacy KIE model, else the current constant."""
    legacy = (ir.get("legacy") or {}).get("kie") or {}
    return str(legacy.get("model") or core.KIE_MODEL)


def ir_shot_inputs(ir, shot):
    """One definition of a shot's inputs for the CLI, assembly and approval checks."""
    return shot_inputs_sha256(shot, ir_model(ir))


def _safe(shot_id):
    core.safe_component(shot_id, "shot_id")


def _shot_dir(run_dir, shot_id):
    _safe(shot_id)
    return Path(run_dir) / "shots" / shot_id


def _attempt_record(path):
    return core._read_json(path)


def _attempts(run_dir, shot_id):
    folder = _shot_dir(run_dir, shot_id) / "attempts"
    if not folder.exists():
        return []
    records = []
    for path in sorted(folder.glob("attempt-*.json")):
        record = _attempt_record(path)
        if record is not None:
            records.append(record)
    return records


def register_attempt(run_dir, shot_id, clip_path, inputs_sha256, usd, shot_cap_usd):
    """Append one attempt; refuse when the per-shot cap would be exceeded."""
    clip_path = Path(clip_path)
    if not clip_path.exists() or clip_path.stat().st_size == 0:
        raise ShotStateError("attempt clip is missing or empty: " + str(clip_path))
    for value, label in ((usd, "usd"), (shot_cap_usd, "shot cap")):
        if isinstance(value, bool) or not isinstance(value, (int, float)) \
                or not math.isfinite(float(value)) or float(value) < 0:
            raise ShotStateError(label + " must be finite and >= 0")
    if shot_cap_usd <= 0:
        raise ShotStateError("shot cap must be positive")
    records = _attempts(run_dir, shot_id)
    spent = sum(float(record.get("usd", 0.0)) for record in records)
    if spent + float(usd) > float(shot_cap_usd) + 1e-9:
        raise core.BudgetError(
            f"shot {shot_id}: attempt would spend {spent + float(usd):.4f} "
            f"USD above its {float(shot_cap_usd):.4f} USD cap")
    digest = _sha256_file(clip_path)
    if not isinstance(inputs_sha256, str) or not inputs_sha256.strip():
        raise ShotStateError("inputs_sha256 must be a non-empty string")
    number = len(records) + 1
    folder = _shot_dir(run_dir, shot_id) / "attempts"
    folder.mkdir(parents=True, exist_ok=True)
    artifact = folder / f"attempt-{number:04d}.mp4"
    if artifact.exists() and _sha256_file(artifact) != digest:
        raise ShotStateError(f"attempt artifact {artifact.name} already holds other bytes")
    if not artifact.exists():
        shutil.copyfile(clip_path, artifact)
    record = {
        "shot_id": shot_id,
        "attempt": number,
        "sha256": digest,
        "inputs_sha256": inputs_sha256,
        "usd": round(float(usd), 4),
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    record_path = folder / f"attempt-{number:04d}.json"
    try:
        with open(record_path, "xb") as handle:
            handle.write(json.dumps(record, indent=2, sort_keys=True).encode("utf8"))
    except FileExistsError:
        raise ShotStateError("attempt record already exists: " + record_path.name) from None
    return record


def recover(run_dir, shot_id):
    """Complete an interrupted promotion: candidate must equal the latest attempt."""
    records = _attempts(run_dir, shot_id)
    if not records:
        return None
    latest = records[-1]
    folder = _shot_dir(run_dir, shot_id)
    candidate = folder / "candidate.mp4"
    artifact = folder / "attempts" / f"attempt-{latest['attempt']:04d}.mp4"
    if not artifact.exists():
        raise ShotStateError("attempt artifact is missing: " + artifact.name)
    if candidate.exists() and _sha256_file(candidate) == latest["sha256"]:
        return latest
    tmp = folder / "candidate.mp4.tmp"
    shutil.copyfile(artifact, tmp)
    os.replace(tmp, candidate)
    return latest


def _invalidate_final(run_dir, shot_id, attempt):
    core._write_json(Path(run_dir) / "final_invalidated.json",
                     {"shot_id": shot_id, "attempt": attempt,
                      "at": time.strftime("%Y-%m-%dT%H:%M:%S%z")})


def promote(run_dir, shot_id, clip_path, inputs_sha256, usd, shot_cap_usd):
    """Register an attempt, invalidate the final approval, then promote it."""
    record = register_attempt(run_dir, shot_id, clip_path, inputs_sha256, usd, shot_cap_usd)
    _invalidate_final(run_dir, shot_id, record["attempt"])
    approval = _shot_dir(run_dir, shot_id) / "approval.json"
    if approval.exists():
        os.remove(approval)
    recover(run_dir, shot_id)
    return record


def approve_shot(run_dir, shot_id, expected_inputs_sha256, reviewer, verdict, note=""):
    """Bind a human verdict to the exact candidate bytes and the inputs that produced them."""
    if verdict not in VERDICTS:
        raise ShotStateError("verdict must be one of: " + ", ".join(VERDICTS))
    if not str(reviewer).strip():
        raise ShotStateError("reviewer must be a non-empty string")
    candidate = _shot_dir(run_dir, shot_id) / "candidate.mp4"
    if not candidate.exists():
        raise ShotStateError("no candidate to approve for shot " + shot_id)
    record = {
        "shot_id": shot_id,
        "candidate_sha256": _sha256_file(candidate),
        "inputs_sha256": expected_inputs_sha256,
        "reviewer": str(reviewer),
        "verdict": verdict,
        "note": str(note),
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    core._write_json(_shot_dir(run_dir, shot_id) / "approval.json", record)
    return record


def verify_shot(run_dir, shot_id, expected_inputs_sha256):
    """Empty list means this shot is approved for exactly these bytes and inputs."""
    errors = []
    candidate = _shot_dir(run_dir, shot_id) / "candidate.mp4"
    if not candidate.exists():
        return ["no candidate"]
    approval = core._read_json(_shot_dir(run_dir, shot_id) / "approval.json")
    if not approval:
        return ["not approved"]
    if approval.get("verdict") != "APPROVED":
        errors.append("verdict is " + str(approval.get("verdict")))
    if approval.get("candidate_sha256") != _sha256_file(candidate):
        errors.append("candidate changed after approval")
    if approval.get("inputs_sha256") != expected_inputs_sha256:
        errors.append("shot inputs changed after approval")
    return errors


def unapproved(run_dir, shots):
    """shots: iterable of (shot_id, inputs_sha256). Returns [(shot_id, errors)]."""
    problems = []
    for shot_id, inputs_sha256 in shots:
        errors = verify_shot(run_dir, shot_id, inputs_sha256)
        if errors:
            problems.append((shot_id, errors))
    return problems


def assert_all_approved(run_dir, shots):
    problems = unapproved(run_dir, shots)
    if problems:
        raise SystemExit("unapproved shots block completion: " + "; ".join(
            f"{shot_id} ({', '.join(errors)})" for shot_id, errors in problems))


def approve_final(run_dir, final_path, reviewer):
    if not str(reviewer).strip():
        raise ShotStateError("reviewer must be a non-empty string")
    record = {"final_sha256": _sha256_file(final_path), "reviewer": str(reviewer),
              "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    core._write_json(Path(run_dir) / "final_approval.json", record)
    marker = Path(run_dir) / "final_invalidated.json"
    if marker.exists():
        os.remove(marker)
    return record


def final_approved(run_dir, final_path):
    errors = []
    if not final_path.exists():
        return ["final video missing"]
    if (Path(run_dir) / "final_invalidated.json").exists():
        errors.append("final approval was invalidated by a shot promotion")
    approval = core._read_json(Path(run_dir) / "final_approval.json")
    if not approval:
        errors.append("final video has no approval")
    elif approval.get("final_sha256") != _sha256_file(final_path):
        errors.append("final video changed after approval")
    return errors
