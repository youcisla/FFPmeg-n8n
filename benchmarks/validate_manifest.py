"""Validate a benchmark fixture manifest offline. Never opens the network."""

import json
import math
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
REQUIRED = {"fixture", "series", "shots", "duration_seconds", "arms", "metrics"}
ARM_REQUIRED = {"id", "name", "paid"}
ARM_ALLOWED = ARM_REQUIRED | {"route"}
ARM_ID = re.compile(r"^[A-Z]$")
CARD_FRAMES = 48
SEGMENT_FRAMES = 360
FPS = 24


def expected_seconds(shots):
    return (CARD_FRAMES * 2 + SEGMENT_FRAMES * shots) / FPS


def _reject_constant(value):
    raise ValueError("non-finite JSON number is not allowed: " + value)


def _require_text(value, label):
    if not isinstance(value, str) or not value:
        raise ValueError(label + " must be a non-empty string")


def _require_count(value, label, low, high):
    if isinstance(value, bool) or not isinstance(value, int) or not low <= value <= high:
        raise ValueError(f"{label} must be an integer {low}..{high}")


def validate(manifest_path):
    data = json.loads(Path(manifest_path).read_text(encoding="utf8"),
                      parse_constant=_reject_constant)
    if not isinstance(data, dict):
        raise ValueError("manifest must be an object")
    missing = REQUIRED - set(data)
    if missing:
        raise ValueError("missing fields: " + ", ".join(sorted(missing)))
    extra = set(data) - REQUIRED
    if extra:
        raise ValueError("unknown fields: " + ", ".join(sorted(extra)))

    _require_text(data["fixture"], "fixture")
    _require_text(data["series"], "series")
    _require_count(data["shots"], "shots", 1, 32)

    duration = data["duration_seconds"]
    if isinstance(duration, bool) or not isinstance(duration, (int, float)):
        raise ValueError("duration_seconds must be a number")
    if not math.isfinite(float(duration)) or float(duration) <= 0:
        raise ValueError("duration_seconds must be finite and > 0")

    series_path = REPO / data["series"]
    if not series_path.is_file():
        raise ValueError("series not found: " + str(series_path))
    series = json.loads(series_path.read_text(encoding="utf8"),
                        parse_constant=_reject_constant)
    shots = len(series.get("segments") or [])
    if data["shots"] != shots:
        raise ValueError(f"shots {data['shots']} != series segments {shots}")
    if abs(float(duration) - expected_seconds(shots)) > 0.01:
        raise ValueError(
            f"duration {duration} != {expected_seconds(shots)}")

    arms = data["arms"]
    if not isinstance(arms, list) or not arms:
        raise ValueError("arms must be a non-empty list")
    ids = []
    for arm in arms:
        if not isinstance(arm, dict):
            raise ValueError("arm must be an object: " + json.dumps(arm))
        if not ARM_REQUIRED <= set(arm):
            raise ValueError("arm missing required fields: " + json.dumps(arm))
        extra = set(arm) - ARM_ALLOWED
        if extra:
            raise ValueError("arm has unknown fields: " + ", ".join(sorted(extra)))
        if not isinstance(arm["id"], str) or not ARM_ID.fullmatch(arm["id"]):
            raise ValueError("arm.id must be one uppercase letter: " + str(arm.get("id")))
        _require_text(arm["name"], "arm.name")
        if not isinstance(arm["paid"], bool):
            raise ValueError("arm.paid must be a boolean: " + str(arm.get("id")))
        if "route" in arm:
            _require_text(arm["route"], "arm.route")
        ids.append(arm["id"])
    if len(ids) != len(set(ids)):
        raise ValueError("arm ids must be unique")

    metrics = data["metrics"]
    if not isinstance(metrics, list) or not metrics:
        raise ValueError("metrics must be a non-empty list")
    for metric in metrics:
        _require_text(metric, "metric")
    if len(metrics) != len(set(metrics)):
        raise ValueError("metrics must be unique")
    return data


def main(argv):
    if len(argv) != 2:
        print("usage: validate_manifest.py <manifest.json>", file=sys.stderr)
        return 2
    try:
        data = validate(argv[1])
    except (OSError, ValueError) as error:
        print("INVALID: " + str(error), file=sys.stderr)
        return 1
    print(f"OK: {data['fixture']} ({data['shots']} shots, {data['duration_seconds']} s, "
          f"{len(data['arms'])} arms, {len(data['metrics'])} metrics)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
