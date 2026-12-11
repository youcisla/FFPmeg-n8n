"""Content-addressed reference asset store (P4-1).

One manifest per stable asset id, one blob per content hash. The manifest records the sha256
of its blob and load() rehashes the file, so a tampered or replaced blob is refused rather
than silently reused. Licence is mandatory; expiry is recorded data, enforced only when the
caller asks for a fresh asset.
"""

import hashlib
import json
import os
import re
import time
from pathlib import Path

import cinematic_ir

SHA256 = re.compile(r"^[0-9a-f]{64}$")

REQUIRED = {"asset_id", "sha256", "role", "entity", "provider", "licence",
            "provenance", "path"}
OPTIONAL = {"request_sha256", "mime", "created_at", "expires_at"}
FIELDS = REQUIRED | OPTIONAL


class AssetError(ValueError):
    pass


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def asset_id(role, entity):
    if role not in cinematic_ir.REFERENCE_ROLES:
        raise AssetError("unknown reference role: " + str(role))
    if not isinstance(entity, str) or not cinematic_ir.ID.fullmatch(entity):
        raise AssetError("reference entity is not a valid id: " + repr(entity))
    return f"{role}-{entity}"


def _text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise AssetError(label + " must be a non-empty string")


def _validate(record):
    if not isinstance(record, dict):
        raise AssetError("asset manifest must be an object")
    missing = REQUIRED - set(record)
    if missing:
        raise AssetError("asset manifest missing: " + ", ".join(sorted(missing)))
    unknown = set(record) - FIELDS
    if unknown:
        raise AssetError("asset manifest has unknown fields: " + ", ".join(sorted(unknown)))
    for key in ("asset_id", "role", "entity", "provider", "provenance", "path"):
        _text(record[key], key)
    _text(record["licence"], "licence")
    if record["role"] not in cinematic_ir.REFERENCE_ROLES:
        raise AssetError("unknown reference role: " + record["role"])
    if not isinstance(record["sha256"], str) or not SHA256.fullmatch(record["sha256"]):
        raise AssetError("sha256 must be 64 lowercase hex characters")
    if "request_sha256" in record and not SHA256.fullmatch(str(record["request_sha256"])):
        raise AssetError("request_sha256 must be 64 lowercase hex characters")
    expires = record.get("expires_at")
    if expires is not None and (isinstance(expires, bool)
                                or not isinstance(expires, (int, float))):
        raise AssetError("expires_at must be a number or null")
    return record


def _manifest_path(store, name):
    return Path(store) / "manifests" / (name + ".json")


def _blob_path(store, sha):
    return Path(store) / "blobs" / sha


def _write_atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp, path)


def save(store, record, data):
    """Store bytes under their hash and publish the manifest for record['asset_id']."""
    record = _validate(dict(record))
    if not isinstance(data, (bytes, bytearray)) or not data:
        raise AssetError("asset data must be non-empty bytes")
    actual = sha256_bytes(bytes(data))
    if actual != record["sha256"]:
        raise AssetError(
            f"asset {record['asset_id']}: declared sha256 does not match data ({actual})")
    blob_path = _blob_path(store, actual)
    manifest_path = _manifest_path(store, record["asset_id"])
    blob_path.parent.mkdir(parents=True, exist_ok=True)
    if not blob_path.exists():
        # Blobs are content-addressed and never overwritten; regenerating an asset writes a
        # new blob and repoints the manifest, so no manifest can cite mutated bytes.
        _write_atomic(blob_path, bytes(data))
    _write_atomic(manifest_path,
                  json.dumps(record, indent=2, sort_keys=True).encode("utf8"))
    return record


def load(store, name, require_fresh=False, now=None):
    """Return (record, data); refuse a missing manifest, bad hash, or expired asset."""
    manifest_path = _manifest_path(store, name)
    try:
        record = json.loads(manifest_path.read_text(encoding="utf8"))
    except FileNotFoundError:
        raise AssetError("no manifest for asset: " + name) from None
    except json.JSONDecodeError:
        raise AssetError("manifest is not valid JSON: " + name) from None
    record = _validate(record)
    if record["asset_id"] != name:
        raise AssetError(f"manifest {name} declares asset_id {record['asset_id']}")
    blob_path = _blob_path(store, record["sha256"])
    if not blob_path.exists():
        raise AssetError("blob is missing for asset: " + name)
    data = blob_path.read_bytes()
    actual = sha256_bytes(data)
    if actual != record["sha256"]:
        raise AssetError(
            f"asset {name}: blob hash {actual} does not match manifest {record['sha256']}")
    if require_fresh:
        present = time.time() if now is None else now
        expires = record.get("expires_at")
        if expires is not None and present >= float(expires):
            raise AssetError(f"asset {name} expired at {expires}")
    return record, data


def find(store, name):
    """Manifest only; None when the asset does not exist. Never reads the blob."""
    manifest_path = _manifest_path(store, name)
    try:
        record = json.loads(manifest_path.read_text(encoding="utf8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    return _validate(record)
