"""Fetch CC0 Poly Haven models and HDRIs into the local asset library.

Stdlib only. Downloads the 1k glTF variant (gltf + bin + textures) for each
model and the 1k HDR variant for each HDRI, then writes per-file checksums in
assets/source_manifest.json. All Poly Haven assets are CC0 1.0 Universal; the
author and source page for every asset come from the Poly Haven info API.

CLI:
    python fetch_polyhaven.py [only=id,id] [force=1] [hdri_only=1]
"""
import hashlib
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
API = "https://api.polyhaven.com"
UA = {"User-Agent": "ffpmeg-capital-unmade-asset-fetch/1.0"}
LICENSE = "CC0-1.0"
LICENSE_URL = "https://creativecommons.org/publicdomain/zero/1.0/"

MODEL_IDS = [
    # historical camera / film / electronics
    "vintage_video_camera", "filmstrip_projector_8mm", "Camera_01",
    "television_02", "boombox", "portable_cassette_player",
    "vintage_telephone_wall_clock", "vintage_radio_transceiver", "circuit_board",
    # lab / office / paperwork
    "industrial_microscope", "vintage_microscope", "chemistry_set",
    "bunsen_burner", "metal_office_desk", "modern_arm_chair_01",
    "mid_century_lounge_chair", "drawer_cabinet", "vintage_cabinet_01",
    "classic_laptop", "office_notepads", "clipboard", "vintage_stapler",
    "binder_notebook", "book_encyclopedia_set_01", "projector_screen",
    "wall_clock", "desk_lamp_arm_01", "round_spectacles", "vintage_suitcase",
    # factory / industrial
    "overhead_crane", "modular_factory_facade", "old_drill_press",
    "drill_press_01", "mounted_fluorescent_lights", "industrial_caged_sconce",
    "industrial_storage_cart", "tool_cart", "Barrel_01", "barrel_03",
    "plastic_crate_03", "hand_truck", "cardboard_box_01", "industrial_pipe_lamp",
    "portable_generator", "bench_vice_01",
    # retail / street
    "Shelf_01", "steel_frame_shelves_01", "wooden_display_shelves_01",
    "CashRegister_01", "modular_urban_apartments_facade", "rollershutter_door",
    "rollershutter_window_01", "covered_car",
]
HDRI_IDS = ["empty_workshop", "machine_shop_01", "brown_photostudio_02"]
TEXTURE_IDS = [
    # cam_lab_1975: parquet floor, warm plaster wall, dark wood
    "herringbone_parquet", "painted_plaster_wall", "dark_paneled_wood",
    # film_factory: worn concrete floor, weathered plaster, brick
    "concrete_floor_worn_001", "damaged_plaster", "brick_wall_006",
    # chapter_11: office carpet, dark office wall panels
    "dirty_carpet", "wooden_panels",
]


def _get(url, binary=False):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = resp.read()
    return data if binary else json.loads(data.decode("utf8"))


def _download(url, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and target.stat().st_size > 0:
        return
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=300) as resp, open(target, "wb") as out:
        while True:
            chunk = resp.read(1 << 16)
            if not chunk:
                break
            out.write(chunk)


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def _safe_rel(rel):
    parts = [p for p in rel.replace("\\", "/").split("/") if p not in ("", ".", "..")]
    return "/".join(parts)


def fetch_model(asset_id):
    info = _get(f"{API}/info/{asset_id}")
    files = _get(f"{API}/files/{asset_id}")
    gltf = files["gltf"]["1k"]["gltf"]
    out_dir = ASSETS / "models" / asset_id
    url = gltf["url"]
    base = url.rsplit("/", 1)[0] + "/"
    local = out_dir / urllib.parse.unquote(url.rsplit("/", 1)[1])
    _download(url, local)
    entries = []
    seen = [local]
    for rel, meta in sorted(gltf.get("include", {}).items()):
        inc_url = meta.get("url") or (base + rel)
        # Poly Haven include keys are already relative to the gltf directory.
        target = out_dir / _safe_rel(rel)
        _download(inc_url, target)
        seen.append(target)
    for path in seen:
        entries.append({
            "path": str(path.relative_to(ASSETS)).replace("\\", "/"),
            "bytes": path.stat().st_size,
            "sha256": _sha256(path),
        })
    return {
        "kind": "model",
        "category": "polyhaven-model",
        "file": str(local.relative_to(ASSETS)).replace("\\", "/"),
        "source": f"https://polyhaven.com/a/{asset_id}",
        "name": info.get("name", asset_id),
        "authors": list(info.get("authors", {}).keys()),
        "license": LICENSE,
        "license_url": LICENSE_URL,
        "attribution_required": False,
        "tags": sorted(set(info.get("categories", []) + info.get("tags", []))),
        "dimensions": info.get("dimensions"),
        "polycount": info.get("polycount"),
        "files": entries,
    }


def fetch_hdri(asset_id):
    info = _get(f"{API}/info/{asset_id}")
    files = _get(f"{API}/files/{asset_id}")
    hdr = files["hdri"]["1k"]["hdr"]
    name = hdr["url"].rsplit("/", 1)[1]
    target = ASSETS / "hdri" / name
    _download(hdr["url"], target)
    return {
        "kind": "hdri",
        "category": "polyhaven-hdri",
        "file": str(target.relative_to(ASSETS)).replace("\\", "/"),
        "source": f"https://polyhaven.com/a/{asset_id}",
        "name": info.get("name", asset_id),
        "authors": list(info.get("authors", {}).keys()),
        "license": LICENSE,
        "license_url": LICENSE_URL,
        "attribution_required": False,
        "tags": sorted(set(info.get("categories", []))),
        "files": [{
            "path": str(target.relative_to(ASSETS)).replace("\\", "/"),
            "bytes": target.stat().st_size,
            "sha256": _sha256(target),
        }],
    }


def fetch_texture(asset_id):
    """1k CC0 PBR maps as JPG: Diffuse, nor_gl (OpenGL normal), and arm (AO/Rough/Metal)."""
    info = _get(f"{API}/info/{asset_id}")
    files = _get(f"{API}/files/{asset_id}")
    out_dir = ASSETS / "textures" / asset_id
    maps = {}
    for key in ("Diffuse", "nor_gl", "arm"):
        slot = files.get(key, {}).get("1k", {})
        fmt = "jpg" if "jpg" in slot else ("png" if "png" in slot else None)
        if not fmt:
            continue
        meta = slot[fmt]
        name = meta["url"].rsplit("/", 1)[1]
        target = out_dir / name
        _download(meta["url"], target)
        maps[key] = str(target.relative_to(ASSETS)).replace("\\", "/")
    if "Diffuse" not in maps:
        raise RuntimeError(f"texture {asset_id}: no 1k Diffuse map")
    return {
        "kind": "texture",
        "category": "polyhaven-texture",
        "file": maps["Diffuse"],
        "maps": maps,
        "source": f"https://polyhaven.com/a/{asset_id}",
        "name": info.get("name", asset_id),
        "authors": list(info.get("authors", {}).keys()),
        "license": LICENSE,
        "license_url": LICENSE_URL,
        "attribution_required": False,
        "tags": sorted(set(info.get("categories", []) + info.get("tags", []))),
        "files": [{
            "path": rel,
            "bytes": (ASSETS / rel).stat().st_size,
            "sha256": _sha256(ASSETS / rel),
        } for rel in sorted(maps.values())],
    }


def main(argv):
    args = dict(a.split("=", 1) for a in argv[1:] if "=" in a)
    only = set(args["only"].split(",")) if "only" in args else None
    manifest_path = ASSETS / "source_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf8")) if manifest_path.exists() else {}
    manifest.setdefault("schema", "ffpmeg.asset-source-manifest/v1")
    manifest.setdefault("polyhaven", {})
    ids = ([i for i in MODEL_IDS if not only or i in only] +
           [i for i in HDRI_IDS if not only or i in only] +
           [i for i in TEXTURE_IDS if not only or i in only])
    for asset_id in ids:
        if asset_id in HDRI_IDS:
            entry = fetch_hdri(asset_id)
        elif asset_id in TEXTURE_IDS:
            entry = fetch_texture(asset_id)
        else:
            entry = fetch_model(asset_id)
        manifest["polyhaven"][asset_id] = entry
        print("ok", asset_id, entry["file"])
    manifest_path.write_text(json.dumps(manifest, indent=1, sort_keys=True), encoding="utf8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
