"""Read-only probes for the dashboard. Prints JSON; never prints key values.

Called by dashboard/src/main.rs. Modes:
  preflight         key presence (booleans), provider balances, disk, binaries
  validate <path>   run the shared series validator (1-32 segment range)
  hash <path>       sha256 of a file
"""

import hashlib
import json
import os
import shutil
import sys
import time
from pathlib import Path

PIPELINE = Path(__file__).resolve().parents[1] / "pipelines" / "blender_kie"
sys.path.insert(0, str(PIPELINE))

import long_pipeline as lp  # noqa: E402
import short_pipeline as sp  # noqa: E402


def _error_text(error, *secrets):
    """Provider errors must never echo a credential (Requests includes bad headers)."""
    text = type(error).__name__ + ": " + str(error)
    for secret in secrets:
        if not secret:
            continue
        for variant in (secret, secret.strip(),
                        secret.replace("\n", "\\n").replace("\r", "\\r")):
            if variant:
                text = text.replace(variant, "REDACTED")
    return text[:200]


def preflight():
    lp.load_env_file()
    names = ("JANCTION_RENDER_API_KEY", "KIE_API_KEY", "ELEVENLABS_API_KEY")
    keys = {name: bool(os.environ.get(name)) for name in names}
    result = {
        "keys": keys,
        "balances": {},
        "errors": {},
        "binaries": {b: bool(shutil.which(b)) for b in ("ffmpeg", "ffprobe", "janction-render")},
        "disk_free_bytes": shutil.disk_usage(PIPELINE).free,
        "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    if keys["KIE_API_KEY"]:
        try:
            result["balances"]["kie_credits"] = lp.kie_credits(os.environ["KIE_API_KEY"])
        except Exception as error:  # noqa: BLE001 - surfaced to the operator as text
            result["errors"]["kie"] = _error_text(error, os.environ["KIE_API_KEY"])
    if keys["ELEVENLABS_API_KEY"]:
        try:
            result["balances"]["elevenlabs_remaining"] = lp.elevenlabs_remaining(
                os.environ["ELEVENLABS_API_KEY"])
        except Exception as error:  # noqa: BLE001
            result["errors"]["elevenlabs"] = _error_text(
                error, os.environ["ELEVENLABS_API_KEY"])
    if keys["JANCTION_RENDER_API_KEY"]:
        try:
            result["balances"]["janction_yen"] = lp.janction_balance_yen()
        except Exception as error:  # noqa: BLE001
            result["errors"]["janction"] = _error_text(
                error, os.environ["JANCTION_RENDER_API_KEY"])
    return result


def validate(path):
    try:
        series = lp.load_series(path)
        lp.validate_series(series, segments_range=sp.SEGMENT_RANGE)
    except (ValueError, OSError) as error:
        return {"ok": False, "errors": [str(error)]}
    return {
        "ok": True,
        "errors": [],
        "segments": len(series["segments"]),
        "title": series.get("title"),
        "voice_placeholder": (series.get("voice") or {}).get("voice_id") == "REPLACE_ME",
        "plan_hash_short": lp.plan_hash(series),
    }


def ledger(run_dir):
    path = Path(run_dir) / "ledger.json"
    if not path.exists():
        return {"state": {"spent_usd": 0.0, "reserved_usd": 0.0, "unknown": []},
                "entries": 0}
    data = json.loads(path.read_text(encoding="utf8"))
    return {"state": lp.ledger_state(data), "entries": len(data.get("entries") or [])}


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    if mode == "preflight":
        print(json.dumps(preflight()))
        return 0
    if mode == "validate" and len(argv) == 3:
        print(json.dumps(validate(argv[2])))
        return 0
    if mode == "hash" and len(argv) == 3:
        print(json.dumps({"sha256": hashlib.sha256(Path(argv[2]).read_bytes()).hexdigest()}))
        return 0
    if mode == "ledger" and len(argv) == 3:
        print(json.dumps(ledger(argv[2])))
        return 0
    print(json.dumps({"ok": False, "errors": ["unknown probe mode"]}))
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
