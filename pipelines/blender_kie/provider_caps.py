"""One capability registry and one quote function for video providers.

Rules (docs/MIGRATION-PLAN-2026-12-10.md §1):
  - a model with no entry is rejected, never defaulted;
  - a disabled model may be compiled for offline inspection but never quoted for spend;
  - provisional limits come from unpreserved provider-doc extracts and must be confirmed by
    the P7-0a probe before any paid arm relies on them.
"""

import json
import math
from pathlib import Path

KIE_CREDITS_PER_SECOND = 2.4
USD_PER_CREDIT = 0.005

# (model, output_seconds) -> evidence id. Filled only by a recorded qualification such as the
# P7-0a probe; empty means no provisional configuration may spend.
SPEND_QUALIFICATIONS = {}
QUALIFICATION_DIR = Path(__file__).resolve().parent / "qualifications"


def load_qualifications(directory=None):
    """Load live probe receipts so a qualification survives process restarts."""
    directory = Path(directory or QUALIFICATION_DIR)
    if not directory.exists():
        return {}
    loaded = {}
    for path in sorted(directory.glob("*.json")):
        try:
            receipt = json.loads(path.read_text(encoding="utf8"))
        except (OSError, json.JSONDecodeError):
            continue
        if receipt.get("kind") != "spend-qualification" or receipt.get("live") is not True:
            continue
        model, seconds = receipt.get("model"), receipt.get("seconds")
        if not isinstance(model, str) or model not in CAPABILITIES:
            continue
        if isinstance(seconds, bool) or not isinstance(seconds, (int, float)):
            continue
        loaded[(model, float(seconds))] = str(path)
    SPEND_QUALIFICATIONS.update(loaded)
    return loaded


CAPABILITIES = {
    "bytedance/seedance-2-mini": {
        "status": "provisional",
        "duration": (4, 15),
        "ref_videos": 3,
        "ref_video_seconds": 15,
    },
    "bytedance/seedance-2-5": {
        "status": "disabled",
        "duration": (4, 30),
        "ref_videos": None,
        "ref_video_seconds": None,
        "reason": "no preserved capability extract; blocked for spend",
    },
}


class CapabilityError(ValueError):
    pass


def capability(model):
    try:
        return CAPABILITIES[model]
    except KeyError:
        raise CapabilityError("unknown or unverified video model: " + str(model)) from None


def is_qualified(model, seconds):
    return (model, float(seconds)) in SPEND_QUALIFICATIONS


def _finite_non_negative(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise CapabilityError(label + " must be a number")
    if not math.isfinite(float(value)) or float(value) < 0:
        raise CapabilityError(label + " must be finite and >= 0")


def check_request(model, seconds, ref_videos=0, ref_video_seconds=0, for_spend=False):
    """Reject a request the model cannot serve.

    for_spend rejects a disabled model and any provisional model that has no recorded
    qualification for this exact output duration.
    """
    caps = capability(model)
    _finite_non_negative(seconds, "duration")
    _finite_non_negative(ref_video_seconds, "reference duration")
    if for_spend:
        if caps["status"] == "disabled":
            raise CapabilityError(f"{model} is disabled for spend: {caps.get('reason', '')}")
        if caps["status"] != "verified" and not is_qualified(model, seconds):
            raise CapabilityError(
                f"{model} at {seconds:g} s is provisional and not qualified for spend; "
                "run the approved capability probe first")
    low, high = caps["duration"]
    if not low <= float(seconds) <= high:
        raise CapabilityError(f"{model} supports {low}-{high} s, got {seconds}")
    limit = caps["ref_videos"]
    if limit is not None and ref_videos > limit:
        raise CapabilityError(f"{model} supports at most {limit} reference videos")
    total = caps["ref_video_seconds"]
    if total is not None and ref_video_seconds > total + 0.1:
        raise CapabilityError(
            f"{model} supports at most {total} s of reference video")
    return caps


def probe_quote(model, seconds):
    """Quote a probe-only request: output seconds, no reference video.

    The probe path exists to qualify one exact (model, seconds) configuration. It skips the
    qualification gate but still refuses a disabled model and any duration outside the
    recorded capability range.
    """
    caps = capability(model)
    if caps["status"] == "disabled":
        raise CapabilityError(f"{model} is disabled: {caps.get('reason', '')}")
    _finite_non_negative(seconds, "duration")
    low, high = caps["duration"]
    if not low <= float(seconds) <= high:
        raise CapabilityError(f"{model} supports {low}-{high} s, got {seconds}")
    credits = round(float(seconds) * KIE_CREDITS_PER_SECOND, 4)
    return {"billed_seconds": float(seconds), "credits": credits,
            "base_usd": round(credits * USD_PER_CREDIT, 4)}


def record_qualification(model, seconds, evidence):
    """Only a recorded receipt qualifies a configuration for spend."""
    capability(model)
    if not isinstance(evidence, str) or not evidence.strip():
        raise CapabilityError("qualification evidence must be a non-empty string")
    SPEND_QUALIFICATIONS[(model, float(seconds))] = evidence


def qualification(model, seconds):
    return SPEND_QUALIFICATIONS.get((model, float(seconds)))


def quote(model, seconds, ref_video_seconds=0, retry=True, for_spend=True):
    """One quote used by plan, preflight and reservation.

    KIE bills reference input plus output seconds; the repo's 15 s clip with a 15 s previz
    reference is the measured 30 s / 72 credits per task.
    """
    check_request(model, seconds, ref_video_seconds=ref_video_seconds, for_spend=for_spend)
    billed = float(seconds) + float(ref_video_seconds)
    credits = round(billed * KIE_CREDITS_PER_SECOND, 4)
    base = round(credits * USD_PER_CREDIT, 4)
    return {
        "billed_seconds": billed,
        "credits": credits,
        "base_usd": base,
        "retry_allowance_usd": base if retry else 0.0,
        "reservation_usd": base,
    }


load_qualifications()
