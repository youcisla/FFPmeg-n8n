"""Authenticated, idempotent worker boundary for n8n deliveries (P6-2).

A durable request record is created with O_EXCL before any provider call, so a duplicate
delivery can never submit twice. A record left in `in_flight` without a task id means the
process died around submit; the provider has no idempotency key, so the boundary refuses to
resubmit and asks for reconciliation instead. Cancel never submits: it polls a recorded task
and reconciles what the original operation already spent.
"""

import hashlib
import hmac
import json
import math
import time
from pathlib import Path

import long_pipeline as core

REQUIRED = ("request_id", "series_id", "run_id", "prompt", "model", "seconds",
            "reference_url", "reference_seconds", "budget_usd", "approval")
TERMINAL = ("completed", "failed", "cancelled", "reconciled")


class WorkerError(RuntimeError):
    pass


class AuthError(WorkerError):
    pass


class BindingError(WorkerError):
    pass


def _finite(value, label, minimum=0.0):
    if isinstance(value, bool) or not isinstance(value, (int, float)) \
            or not math.isfinite(float(value)) or float(value) < minimum:
        raise BindingError(label + " must be finite and >= " + str(minimum))
    return float(value)


def authenticate(secret, presented):
    if not isinstance(secret, str) or not secret.strip():
        raise AuthError("worker secret is not configured")
    if not isinstance(presented, str) or not hmac.compare_digest(secret, presented):
        raise AuthError("worker authentication failed")


def validate_binding(request):
    if not isinstance(request, dict):
        raise BindingError("request must be an object")
    missing = [key for key in REQUIRED if key not in request]
    if missing:
        raise BindingError("request missing: " + ", ".join(missing))
    for key in ("request_id", "series_id", "run_id", "prompt", "model"):
        if not str(request[key]).strip():
            raise BindingError(key + " must be a non-empty string")
    _finite(request["seconds"], "seconds")
    _finite(request["reference_seconds"], "reference_seconds")
    _finite(request["budget_usd"], "budget_usd", minimum=1e-9)
    approval = request["approval"]
    if not isinstance(approval, dict):
        raise BindingError("approval must be an object")
    if approval.get("verdict") != "APPROVED":
        raise BindingError("approval verdict must be APPROVED")
    if approval.get("run_uuid") != request["run_id"]:
        raise BindingError("approval is bound to another run")
    plan = approval.get("plan_sha256")
    if not isinstance(plan, str) or len(plan) != 64:
        raise BindingError("approval must carry the plan sha256 it approved")
    budget = approval.get("budget_usd")
    if isinstance(budget, bool) or not isinstance(budget, (int, float)) \
            or abs(float(budget) - float(request["budget_usd"])) > 1e-9:
        raise BindingError("request budget does not match the approved budget")
    return request


def _path(store, request_id):
    digest = hashlib.sha256(request_id.encode("utf8")).hexdigest()
    return Path(store) / "requests" / (digest + ".json")


def _read(path):
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf8"))


def _write(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    core._write_json(path, record)
    return record


def _create(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(path, "xb") as handle:
            handle.write(json.dumps(record, indent=2, sort_keys=True).encode("utf8"))
        return True
    except FileExistsError:
        return False


def _key(request_id):
    return "worker-" + hashlib.sha256(request_id.encode("utf8")).hexdigest()[:16]


def _payload(provider, request):
    return provider.payload(request["prompt"], request["model"], request["seconds"],
                            request["reference_url"])


def handle(request, secret, store, provider, ledger, approved_usd, presented=None):
    """Accept one delivery; replays return the recorded outcome without submitting."""
    authenticate(secret, presented if presented is not None else request.get("token"))
    validate_binding(request)
    path = _path(store, request["request_id"])
    existing = _read(path)
    if existing is not None:
        if existing["state"] in TERMINAL:
            return {"replayed": True, **existing}
        if existing["state"] == "submitted":
            return _finish(path, existing, provider, ledger)
        if existing["state"] == "in_flight":
            return {"replayed": True, "ambiguous": True, **existing,
                    "note": "an earlier delivery may have reached the provider; "
                            "reconcile before any retry"}
        raise WorkerError("unknown request state: " + str(existing.get("state")))

    key = _key(request["request_id"])
    quote = provider.quote(request["model"], request["seconds"],
                           request["reference_seconds"])
    record = {
        "request_id": request["request_id"],
        "series_id": request["series_id"],
        "run_id": request["run_id"],
        "plan_sha256": request["approval"]["plan_sha256"],
        "state": "in_flight",
        "key": key,
        "usd": quote["reservation_usd"],
        "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    if not _create(path, record):
        return {"replayed": True, "ambiguous": True, **_read(path),
                "note": "concurrent delivery already owns this request"}
    try:
        core.reserve(ledger, approved_usd, key, quote["reservation_usd"], "kie", 0)
    except Exception:
        record.update({"state": "failed", "note": "reservation refused"})
        _write(path, record)
        raise
    task_id = provider.submit(_payload(provider, request), key)
    record.update({"state": "submitted", "task_id": task_id,
                   "submitted_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")})
    _write(path, record)
    return _finish(path, record, provider, ledger)


def _finish(path, record, provider, ledger):
    try:
        url, info = provider.poll(record["task_id"], record["key"])
    except Exception as error:
        core.release(ledger, record["key"],
                     note="worker terminal provider failure: " + type(error).__name__)
        record.update({"state": "failed", "error": type(error).__name__})
        return {"replayed": False, **_write(path, record)}
    core.commit(ledger, record["key"], record["usd"], cost_status="estimated")
    record.update({"state": "completed", "result_url": url,
                   "provider_record": info})
    return {"replayed": False, **_write(path, record)}


def cancel(request_id, store, provider, ledger):
    """Cancel without submitting: poll the original task or demand reconciliation."""
    path = _path(store, request_id)
    record = _read(path)
    if record is None:
        raise WorkerError("no request to cancel: " + request_id)
    if record["state"] in TERMINAL:
        return record
    if record["state"] == "submitted":
        try:
            url, info = provider.poll(record["task_id"], record["key"])
        except Exception as error:
            core.release(ledger, record["key"],
                         note="cancelled after submission: " + type(error).__name__)
            record.update({"state": "cancelled", "error": type(error).__name__})
            return _write(path, record)
        core.commit(ledger, record["key"], record["usd"], cost_status="estimated")
        record.update({"state": "completed", "result_url": url, "provider_record": info,
                       "note": "cancelled too late; the provider charge stands"})
        return _write(path, record)
    core.mark_unknown(ledger, record["key"])
    record.update({"state": "needs_reconcile",
                   "note": "no task id was recorded; reconcile the charge manually"})
    return _write(path, record)


def reconcile(request_id, store, ledger, outcome, usd, evidence=""):
    path = _path(store, request_id)
    record = _read(path)
    if record is None:
        raise WorkerError("no request to reconcile: " + request_id)
    if record["state"] not in ("needs_reconcile", "failed"):
        raise WorkerError("request is not awaiting reconciliation: " + record["state"])
    _finite(usd, "usd")
    if outcome not in ("committed", "failed"):
        raise WorkerError("outcome must be committed or failed")
    if outcome == "failed":
        core.release(ledger, record["key"], note="reconciled: " + str(evidence),
                     charged_usd=usd, allow_unknown=True)
    else:
        core.commit(ledger, record["key"], usd, cost_status="provider")
    record.update({"state": "reconciled", "outcome": outcome, "actual_usd": round(usd, 4),
                   "evidence": str(evidence)})
    return _write(path, record)
