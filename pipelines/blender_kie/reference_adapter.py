"""Ledgered reference-generation adapter (P4-2) and shot reference binding (P4-3).

Generation spends money only through long_pipeline's reservation ledger and only with an
APPROVED run approval. An asset whose request is unchanged is reused with no ledger entry.
Binding resolves stored assets in a fixed order so prompt tags and payload images cannot
disagree.
"""

import hashlib
import json
import math
import time

import asset_store
import long_pipeline

GENERATION_FIELDS = ("prompt", "provider", "size", "style", "model")


class ApprovalError(RuntimeError):
    pass


def request_sha256(request):
    body = {key: request[key] for key in GENERATION_FIELDS if request.get(key) is not None}
    canonical = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf8")).hexdigest()


def require_approval(approval):
    if not isinstance(approval, dict) or not str(approval.get("run_uuid", "")).strip():
        raise ApprovalError("reference generation needs an approval with a run id")
    if approval.get("verdict") != "APPROVED":
        raise ApprovalError("reference generation needs an APPROVED verdict")


def ensure_asset(store, request, generator, ledger, approved_usd, approval, ordinal):
    """Return the stored asset, generating it only when its request changed.

    The no-op path runs before any reservation, so reuse adds no ledger entry at all.
    """
    require_approval(approval)
    for key in ("role", "entity", "licence", "provenance", "prompt"):
        if not str(request.get(key, "")).strip():
            raise asset_store.AssetError("reference request needs " + key)
    name = asset_store.asset_id(request["role"], request["entity"])
    fingerprint = request_sha256(request)
    existing = asset_store.find(store, name)
    if existing is not None and existing.get("request_sha256") == fingerprint:
        record, data = asset_store.load(store, name)
        return {"record": record, "data": data, "generated": False, "usd": 0.0}

    usd = float(generator.quote(request))
    if not math.isfinite(usd) or usd < 0:
        raise ValueError("reference quote must be finite and non-negative")
    attempt = 1 + sum(1 for entry in ledger["entries"]
                      if entry["stage"] == "reference" and entry["ordinal"] == ordinal)
    key = long_pipeline.op_key(approval, "reference", ordinal, attempt)
    long_pipeline.reserve(ledger, approved_usd, key, usd, "reference", ordinal)
    try:
        data = generator.generate(request)
    except Exception as error:
        long_pipeline.release(ledger, key,
                              note="reference generation failed: " + type(error).__name__)
        raise
    record = {
        "asset_id": name,
        "sha256": asset_store.sha256_bytes(data),
        "role": request["role"],
        "entity": request["entity"],
        "provider": generator.name,
        "licence": request["licence"],
        "provenance": request["provenance"],
        "request_sha256": fingerprint,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "expires_at": request.get("expires_at"),
        "path": "",
    }
    record["path"] = "blobs/" + record["sha256"]
    try:
        asset_store.save(store, record, data)
    except Exception:
        # The provider already did the work; keep the charge visible rather than hiding it.
        long_pipeline.commit(ledger, key, usd)
        raise
    long_pipeline.commit(ledger, key, usd)
    return {"record": record, "data": data, "generated": True, "usd": usd}


def bind_shot(store, shot, url_for, require_fresh=False):
    """Resolve a shot's reference assets into payload images, prompt refs and evidence.

    url_for(record, data) returns the URL the provider will fetch; production uploads the
    blob, tests return a fixed URL. The same asset yields the same sha256 and URL in every
    shot that names it, which is the identity the caller records.
    """
    images, references, evidence = [], [], []
    for index, reference in enumerate(shot.get("references") or [], start=1):
        name = reference["asset"]
        record, data = asset_store.load(store, name, require_fresh=require_fresh)
        if record["role"] != reference["role"]:
            raise asset_store.AssetError(
                f"shot {shot.get('id')} cites {name} as {reference['role']}, "
                f"stored role is {record['role']}")
        entity = reference.get("entity")
        if entity is not None and entity != record["entity"]:
            raise asset_store.AssetError(
                f"shot {shot.get('id')} cites {name} as {entity}, "
                f"stored entity is {record['entity']}")
        url = url_for(record, data)
        if not isinstance(url, str) or not url.strip():
            raise asset_store.AssetError("asset url must be a non-empty string")
        tag = "@image" + str(index)
        images.append(url)
        references.append({"tag": tag, "asset_id": name, "role": record["role"],
                           "entity": record["entity"]})
        evidence.append({"asset_id": name, "sha256": record["sha256"],
                         "role": record["role"], "entity": record["entity"],
                         "url": url})
    return {"images": images, "references": references, "evidence": evidence}
