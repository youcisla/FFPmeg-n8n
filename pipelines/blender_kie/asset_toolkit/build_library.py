"""Build assets/library.json and assets/PROVENANCE.md from the fetched sources.

Stdlib only. Reads assets/source_manifest.json (Poly Haven models + HDRIs with
checksums), assets/characters/animation_library.json (Rocketbox-derived clips)
and the character GLBs on disk. Writes:
  assets/library.json     catalogue consumed by asset_compiler.py and the runtime
  assets/PROVENANCE.md    human-readable source / author / licence manifest
  assets/Rocketbox-LICENSE.txt   MIT notice for the Microsoft Rocketbox assets

CLI: python build_library.py
"""
import hashlib
import json
import math
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
ROCKETBOX_LICENSE = """MIT License

Copyright (c) 2020 Microsoft

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def read_gltf_json(path):
    raw = Path(path).read_bytes()
    if raw[:4] == b"glTF":
        length = struct.unpack("<I", raw[12:16])[0]
        return json.loads(raw[20:20 + length].decode("utf8"))
    return json.loads(raw.decode("utf8"))


def _mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def _node_matrix(node):
    if "matrix" in node:
        m = node["matrix"]
        return [[m[c * 4 + r] for c in range(4)] for r in range(4)]
    t = node.get("translation", [0, 0, 0])
    r = node.get("rotation", [0, 0, 0, 1])
    s = node.get("scale", [1, 1, 1])
    x, y, z, w = r
    rot = [
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w), 0],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w), 0],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y), 0],
        [0, 0, 0, 1],
    ]
    sc = [[s[0], 0, 0, 0], [0, s[1], 0, 0], [0, 0, s[2], 0], [0, 0, 0, 1]]
    tr = [[1, 0, 0, t[0]], [0, 1, 0, t[1]], [0, 0, 1, t[2]], [0, 0, 0, 1]]
    return _mul(tr, _mul(rot, sc))


def gltf_bounds(path):
    """World-space AABB (min, max) of every POSITION accessor in a glTF/GLB."""
    doc = read_gltf_json(path)
    nodes = doc.get("nodes", [])
    meshes = doc.get("meshes", [])
    accessors = doc.get("accessors", [])
    ident = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    lo = [math.inf] * 3
    hi = [-math.inf] * 3

    def visit(index, parent):
        node = nodes[index]
        world = _mul(parent, _node_matrix(node))
        if "mesh" in node:
            for prim in meshes[node["mesh"]].get("primitives", []):
                pos = prim.get("attributes", {}).get("POSITION")
                if pos is None:
                    continue
                acc = accessors[pos]
                amin, amax = acc.get("min"), acc.get("max")
                if not amin or not amax:
                    continue
                for cx in (amin[0], amax[0]):
                    for cy in (amin[1], amax[1]):
                        for cz in (amin[2], amax[2]):
                            p = [cx, cy, cz, 1.0]
                            w = [sum(world[r][k] * p[k] for k in range(4)) for r in range(3)]
                            for i in range(3):
                                lo[i] = min(lo[i], w[i])
                                hi[i] = max(hi[i], w[i])
        for child in node.get("children", []):
            visit(child, world)

    scenes = doc.get("scenes") or []
    roots = scenes[doc.get("scene", 0)].get("nodes", []) if scenes else \
        [i for i in range(len(nodes)) if not any(i in n.get("children", []) for n in nodes)]
    for root in roots:
        visit(root, ident)
    if lo[0] == math.inf:
        return None
    size = [round(hi[i] - lo[i], 3) for i in range(3)]
    return {"min": [round(v, 3) for v in lo], "max": [round(v, 3) for v in hi],
            "size": {"x": size[0], "y": size[1], "z": size[2]}}


def file_entries(paths, base):
    return [{"path": str(p.relative_to(base)).replace("\\", "/"),
             "bytes": p.stat().st_size, "sha256": sha256(p)} for p in paths]


def main():
    source = json.loads((ASSETS / "source_manifest.json").read_text(encoding="utf8"))
    assets = {}
    for asset_id, entry in sorted(source["polyhaven"].items()):
        if entry["kind"] == "model":
            target = ASSETS / entry["file"]
            entry = dict(entry)
            entry["bounds"] = gltf_bounds(target)
            assets[asset_id] = entry
        elif entry["kind"] == "texture":
            items = {f["path"]: f for f in entry.get("files", [])}
            files = file_entries([ASSETS / rel for rel in sorted(items)], ASSETS)
            assets["texture_" + asset_id] = dict(entry, files=files)
        else:
            assets["hdri_" + asset_id] = dict(entry, hdri_id=asset_id)
    extra_path = ASSETS / "extra_sources.json"
    if extra_path.exists():
        for asset_id, entry in json.loads(extra_path.read_text(encoding="utf8")).items():
            item = dict(entry)
            if item.get("kind") == "model":
                item["bounds"] = gltf_bounds(ASSETS / item["file"])
            assets[asset_id] = item
    lib = json.loads((ASSETS / "characters" / "animation_library.json").read_text(encoding="utf8"))
    clip_ids = sorted(lib["clips"].keys())
    for clip_id, meta in sorted(lib["clips"].items()):
        path = ASSETS / meta["file"]
        assets["anim_" + clip_id] = {
            "kind": "animation",
            "category": "rocketbox-animation",
            "file": meta["file"],
            "source": "https://github.com/microsoft/Microsoft-Rocketbox/tree/master/Assets/Animations",
            "name": meta["take"],
            "authors": ["Microsoft Rocketbox"],
            "license": "MIT",
            "license_url": "https://github.com/microsoft/Microsoft-Rocketbox/blob/master/LICENSE.md",
            "attribution_required": True,
            "clip_id": clip_id,
            "take": meta["take"],
            "frames": meta["frames"],
            "seconds": meta["seconds"],
            "files": file_entries([path], ASSETS),
        }
    chars = {
        "investigator": ("Business_Male_01", "investigator/investigator.glb",
                         "Capital Unmade recurring investigator: dark hair, dark suit, "
                         "thin wire-frame glasses skinned to Bip01 Head."),
        "executive": ("Business_Male_02", "executive/executive.glb",
                      "Reusable business character for offices, boardrooms, courtrooms."),
        "analyst": ("Business_Female_01", "analyst/analyst.glb",
                    "Reusable business character for offices, laboratories and boardrooms."),
        "worker": ("Construction_Male_02", "worker/worker.glb",
                   "Reusable industrial worker in blue coveralls and white hard hat for factory floors."),
    }
    for cid, (avatar, rel, desc) in chars.items():
        path = ASSETS / "characters" / rel
        if not path.exists():
            continue
        assets[cid] = {
            "kind": "character",
            "category": "rocketbox-avatar",
            "file": "characters/" + rel,
            "source": f"https://github.com/microsoft/Microsoft-Rocketbox/tree/master/Assets/Avatars/Professions/{avatar}",
            "name": "Capital Unmade " + cid,
            "authors": ["Microsoft Rocketbox"],
            "license": "MIT",
            "license_url": "https://github.com/microsoft/Microsoft-Rocketbox/blob/master/LICENSE.md",
            "attribution_required": True,
            "description": desc,
            "derived_from": avatar,
            "modifications": "1024px JPEG/PNG textures; converted FBX to GLB; glasses added for investigator",
            "skinned": True,
            "animations": clip_ids,
            "bounds": gltf_bounds(path),
            "files": file_entries([path], ASSETS),
        }
    library = {
        "schema": "ffpmeg.asset-library/v1",
        "generated": "2026-12-15",
        "license_policy": "CC0-1.0 preferred (Poly Haven); MIT for Microsoft Rocketbox characters and animations.",
        "units": "meters (glTF bounds are world-space AABB)",
        "assets": assets,
    }
    (ASSETS / "library.json").write_text(json.dumps(library, indent=1, sort_keys=True), encoding="utf8")
    (ASSETS / "Rocketbox-LICENSE.txt").write_text(ROCKETBOX_LICENSE, encoding="utf8")
    lines = ["# Asset provenance and licensing manifest", "",
             "Generated by `asset_toolkit/build_library.py` from `assets/library.json`.", "",
             "| id | kind | source | author | license |", "|---|---|---|---|---|"]
    for aid, entry in sorted(assets.items()):
        lines.append("| {id} | {kind} | {src} | {auth} | {lic} |".format(
            id=aid, kind=entry["kind"], src=entry["source"],
            auth=", ".join(entry.get("authors", [])) or "unknown",
            lic=entry["license"]))
    lines += ["", "Poly Haven assets are CC0 1.0 Universal (public domain). Microsoft Rocketbox",
              "characters and animations are MIT licensed; see `Rocketbox-LICENSE.txt`.",
              "Mixamo was not used: downloads require an Adobe account sign-in, which the $0 offline",
              "budget and no-credential rule exclude. MakeHuman/MPFB2 evaluation is recorded in the",
              "asset pipeline delivery notes."]
    (ASSETS / "PROVENANCE.md").write_text("\n".join(lines) + "\n", encoding="utf8")
    kinds = {}
    for entry in assets.values():
        kinds[entry["kind"]] = kinds.get(entry["kind"], 0) + 1
    print("library assets:", json.dumps(kinds, sort_keys=True))
    print("total files:", sum(len(e.get("files", [])) for e in assets.values()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
