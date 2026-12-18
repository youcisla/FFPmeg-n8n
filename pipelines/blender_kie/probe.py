"""Capped capability probe that qualifies exactly one (model, seconds) configuration (P7-0a).

The probe is the only path allowed to run a provisional model for spend, and only when an
approval file names that exact model and duration with a budget that covers the quote. A live
success writes a dated receipt and records the qualification; a failure or a self-test leaves
the configuration provisional.
"""

import argparse
import json
import math
import re
import sys
import time
from pathlib import Path

import long_pipeline as core
import pipeline
import provider_caps


class ProbeError(RuntimeError):
    pass


def validate_approval(approval, model, seconds, quote):
    if not isinstance(approval, dict):
        raise ProbeError("approval must be an object")
    if approval.get("verdict") != "APPROVED":
        raise ProbeError("probe needs an APPROVED verdict")
    for key in ("run_uuid", "plan_sha256"):
        if not str(approval.get(key, "")).strip():
            raise ProbeError("approval needs " + key)
    if not re.fullmatch(r"[0-9a-f]{64}", str(approval["plan_sha256"])):
        raise ProbeError("approval plan_sha256 must be 64 lowercase hex characters")
    if approval.get("model") != model:
        raise ProbeError("approval names another model")
    try:
        approved_seconds = float(approval.get("seconds"))
    except (TypeError, ValueError):
        raise ProbeError("approval must state the probe duration") from None
    if abs(approved_seconds - float(seconds)) > 1e-9:
        raise ProbeError("approval names another duration")
    budget = approval.get("budget_usd")
    if isinstance(budget, bool) or not isinstance(budget, (int, float)) \
            or not math.isfinite(float(budget)) or float(budget) < quote["base_usd"]:
        raise ProbeError("approval budget does not cover the probe quote")
    return approval


def _payload(model, seconds):
    # The provider documents an integer duration; 15.0 was rejected as a 500.
    duration = int(seconds) if float(seconds).is_integer() else seconds
    return {"model": model,
            "input": {"prompt": "capability probe: one plain colour field, static camera",
                      "duration": duration, "resolution": "480p",
                      "aspect_ratio": "9:16", "generate_audio": False}}


def _receipt_path(out_dir, model, seconds, live):
    stamp = time.strftime("%Y-%m-%d")
    slug = re.sub(r"[^a-z0-9]+", "-", model.lower()).strip("-")
    kind = "qualification" if live else "selftest"
    return Path(out_dir) / f"{stamp}-{kind}-{slug}-{seconds:g}s.json"


def run_probe(model, seconds, transport, approval, ledger, out_dir, live=False,
              api_key=None):
    if live:
        pipeline.refuse_paid_execution("live capability probe")
    if getattr(transport, "is_paid_transport", False):
        pipeline.refuse_paid_execution("paid capability transport")
    quote = provider_caps.probe_quote(model, seconds)
    validate_approval(approval, model, seconds, quote)
    slug = re.sub(r"[^a-z0-9]+", "-", model.lower())
    attempt = 1 + sum(1 for entry in ledger["entries"]
                      if entry["stage"] == "probe" and entry["ordinal"] == 0)
    key = f"{approval['run_uuid']}-probe-{slug}-{seconds:g}-a{attempt}"
    core.reserve(ledger, float(approval["budget_usd"]), key, quote["base_usd"],
                 "probe", 0)
    try:
        task_id = transport.submit(_payload(model, seconds), api_key)
        core.set_provider(ledger, key, task_id)
        url, info = transport.poll(task_id, api_key)
    except Exception as error:
        core.release(ledger, key, note="probe failed: " + type(error).__name__)
        raise
    credits = float((info or {}).get("creditsConsumed", quote["credits"]))
    usd = round(credits * provider_caps.USD_PER_CREDIT, 4)
    if usd > float(approval["budget_usd"]) + 1e-9:
        # The provider charged more than the approval covered; keep the charge visible.
        core.commit(ledger, key, usd, cost_status="provider")
        raise ProbeError(
            f"probe charge {usd} exceeds approved budget {approval['budget_usd']}; "
            "reconcile before any further spend")
    core.commit(ledger, key, usd, cost_status="provider")
    receipt = {
        "kind": "spend-qualification" if live else "probe-selftest",
        "model": model,
        "seconds": float(seconds),
        "provider": getattr(transport, "name", type(transport).__name__),
        "run_uuid": approval["run_uuid"],
        "plan_sha256": approval["plan_sha256"],
        "task_id": task_id,
        "credits": credits,
        "usd": usd,
        "approved_budget_usd": float(approval["budget_usd"]),
        "result_url": url,
        "provider_record": info,
        "live": bool(live),
        "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    path = _receipt_path(out_dir, model, seconds, live)
    path.parent.mkdir(parents=True, exist_ok=True)
    core._write_json(path, receipt)
    if live:
        provider_caps.record_qualification(model, seconds, str(path))
        receipt["qualified"] = True
    else:
        receipt["qualified"] = False
    return receipt


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True)
    parser.add_argument("--seconds", required=True, type=float)
    parser.add_argument("--approval", required=True,
                        help="JSON approval naming model, seconds, budget and plan sha256")
    parser.add_argument("--out", required=True, help="directory for the dated receipt")
    parser.add_argument("--ledger", default=None)
    parser.add_argument("--live", action="store_true",
                        help="submit one real capped call; without it a self-test runs")
    args = parser.parse_args(argv)
    if args.live:
        try:
            pipeline.refuse_paid_execution("probe --live")
        except pipeline.PaidExecutionDisabled as error:
            print(str(error), file=sys.stderr)
            return 3
    core.load_env_file()
    approval = json.loads(Path(args.approval).read_text(encoding="utf8"))
    ledger = {"entries": []}
    ledger_path = None
    if args.live:
        if not args.ledger:
            print("--live needs --ledger so the charge is recorded", file=sys.stderr)
            return 2
        ledger_path = Path(args.ledger)
        ledger = json.loads(ledger_path.read_text(encoding="utf8"))
        import os
        import video_providers
        api_key = os.environ.get("KIE_API_KEY")
        if not api_key:
            print("--live needs KIE_API_KEY", file=sys.stderr)
            return 2
        transport = video_providers.KieAdapter(api_key)
    else:
        from tests.test_video_providers import MockProvider
        transport = MockProvider()
    try:
        receipt = run_probe(args.model, args.seconds, transport, approval, ledger,
                            args.out, live=args.live,
                            api_key=getattr(transport, "api_key", None))
    except (ProbeError, provider_caps.CapabilityError, core.BudgetError) as error:
        print(str(error), file=sys.stderr)
        return 2
    except Exception as error:
        print(str(error), file=sys.stderr)
        return 2
    finally:
        if ledger_path is not None:
            core._write_json(ledger_path, ledger)
    print(json.dumps(receipt, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
