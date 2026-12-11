"""Read-only probes for the dashboard. Prints JSON; never prints key values.

Called by dashboard/src/main.rs. Modes:
  preflight [series.json] [janction|sculta]
                    the CLI's own preflight report (checks, not booleans)
  validate <path>   run the shared series validator (1-32 segment range)
  hash <path>       LF-canonical sha256 of a file
  review <series.json>
                    review verdict and the hashes it approved
  ledger <run dir>  spent/reserved/unknown summary
"""

import hashlib
import json
import sys
import time
from pathlib import Path

PIPELINE = Path(__file__).resolve().parents[1] / "pipelines" / "blender_kie"
sys.path.insert(0, str(PIPELINE))

import long_pipeline as lp  # noqa: E402
import short_pipeline as sp  # noqa: E402


def preflight(series_path=None, provider="janction"):
    """The CLI's own feasibility report; the dashboard only renders it."""
    lp.load_env_file()
    series = None
    if series_path:
        try:
            series = lp.load_series(series_path)
        except (ValueError, OSError) as error:
            return {"ok": False, "checks": [{
                "id": "series", "ok": False, "required": "a valid series.json",
                "actual": str(error), "message": str(error), "fix": "fix series.json",
            }], "failed": ["series"], "provider": provider,
                "checked_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    return lp.preflight_report(series, run_dir=PIPELINE, provider=provider)


def validate(path):
    try:
        series = lp.load_series(path)
        # Structure only: the voice placeholder is resolved from the environment
        # at run time, so saving a series must not depend on the env holding it.
        lp.validate_series(series, dry_run=True, segments_range=sp.SEGMENT_RANGE)
    except (ValueError, OSError) as error:
        return {"ok": False, "errors": [str(error)]}
    except Exception as error:  # noqa: BLE001 - a hand-edited file must not 500 the UI
        return {"ok": False, "errors": [type(error).__name__ + ": " + str(error)]}
    return {
        "ok": True,
        "errors": [],
        "segments": len(series["segments"]),
        "title": series.get("title"),
        "voice_placeholder": (series.get("voice") or {}).get("voice_id") == "REPLACE_ME",
        "plan_doc_hash_short": lp.plan_doc_hash(series),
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
        series_path = argv[2] if len(argv) > 2 else None
        provider = argv[3] if len(argv) > 3 else "janction"
        print(json.dumps(preflight(series_path, provider)))
        return 0
    if mode == "validate" and len(argv) == 3:
        print(json.dumps(validate(argv[2])))
        return 0
    if mode == "hash" and len(argv) == 3:
        data = Path(argv[2]).read_bytes().replace(b"\r\n", b"\n")
        print(json.dumps({"sha256": hashlib.sha256(data).hexdigest(),
                          "canonical": "lf"}))
        return 0
    if mode == "review" and len(argv) == 3:
        print(json.dumps({"review": lp.review_binding(argv[2])}))
        return 0
    if mode == "ledger" and len(argv) == 3:
        print(json.dumps(ledger(argv[2])))
        return 0
    print(json.dumps({"ok": False, "errors": ["unknown probe mode"]}))
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
