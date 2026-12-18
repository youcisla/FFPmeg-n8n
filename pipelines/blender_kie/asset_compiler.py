"""Asset-driven scene compiler, renderer and content-addressed shot cache.

Compiles a shot whose `asset_scene` block references library assets, prefab
environments and lighting presets into a self-contained HyperFrames project,
preloading every GLB/HDR before frame capture. Shots without `asset_scene`
stay on the original film_builder path, unchanged.

CLI:
    python asset_compiler.py validate run=<run dir>
    python asset_compiler.py build    run=<run dir> [only=k01,k02] [width=1080] [height=1920]
    python asset_compiler.py render   run=<run dir> [only=k01] [quality=delivery]
                                      [subdir=renders] [force=1] [width=1080] [height=1920]
                                      [workers=3]

Reads:  assets/library.json, asset_prefabs.json, asset_runtime.js, episode.json
Writes: <run>/scenes/<shot>/{index.html,shot.json,vendor/,assets/}
        <run>/<subdir>/<shot>.mp4, <run>/.shot_cache/, <run>/asset_render_state.json
"""
import copy
import hashlib
import json
import math
import os
import shutil
import stat
import subprocess
import sys
import time
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import shortfilm  # noqa: E402
import cinematic_ir  # noqa: E402

ASSETS = HERE / "assets"
PREFABS = HERE / "asset_prefabs.json"
RUNTIME_JS = HERE / "asset_runtime.js"
HYPERFRAMES = "hyperframes@0.10.36"
CACHE_VERSION = "ffpmeg.shot-cache/v2"
FPS = 24
CLIP_DURATION_FALLBACK = 3.0
VENDOR_FILES = (
    "three.module.js", "three.core.js", "gsap.min.js",
    "loaders/GLTFLoader.js", "loaders/HDRLoader.js",
    "utils/BufferGeometryUtils.js", "utils/SkeletonUtils.js",
)
IN_PLACE_CLIPS = {"walk", "walk_slow", "walk_stroll", "walk_start", "walk_stop"}
TEMPLATE = """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <style>
      html, body { margin: 0; width: __WIDTH__px; height: __HEIGHT__px; overflow: hidden;
                   background: __GROUND__; }
      #root { width: __WIDTH__px; height: __HEIGHT__px; }
      canvas { display: block; }
    </style>
    <script src="./vendor/gsap.min.js"></script>
    <script type="importmap">{ "imports": { "three": "./vendor/three.module.js", "three/addons/": "./vendor/" } }</script>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0"
         data-duration="__DURATION__" data-width="__WIDTH__" data-height="__HEIGHT__"
         data-fps="__FPS__"></div>
    <script type="module">
      import * as THREE from "three";
      import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
      import { HDRLoader } from "three/addons/loaders/HDRLoader.js";
      import { clone as skeletonClone } from "three/addons/utils/SkeletonUtils.js";
__KIT__
__RUNTIME__
    </script>
  </body>
</html>
"""


@lru_cache(maxsize=1)
def load_library():
    return json.loads((ASSETS / "library.json").read_text(encoding="utf8"))


@lru_cache(maxsize=1)
def load_prefabs():
    return json.loads(PREFABS.read_text(encoding="utf8"))


@lru_cache(maxsize=1)
def runtime_source():
    return RUNTIME_JS.read_text(encoding="utf8")


def _vec3(value, where):
    if not isinstance(value, list) or len(value) != 3 or not all(
            isinstance(v, (int, float)) and not isinstance(v, bool) for v in value):
        raise ValueError(where + " must be a three-number array")
    return [float(v) for v in value]


def _asset(library, asset_id, kind, where):
    entry = library["assets"].get(asset_id)
    if not entry:
        raise ValueError(f"{where}: unknown asset '{asset_id}'")
    if entry["kind"] != kind:
        raise ValueError(f"{where}: asset '{asset_id}' is {entry['kind']}, expected {kind}")
    return entry


def _resolve_prop(prop, library, prefabs, where, used_files):
    if not isinstance(prop, dict) or "asset" not in prop:
        raise ValueError(where + ": prop needs an asset id")
    entry = _asset(library, prop["asset"], "model", where)
    out = dict(prop)
    out["url"] = "assets/" + entry["file"]
    for f in entry["files"]:
        used_files.add(f["path"])
    if "pos" in out:
        out["pos"] = _vec3(out["pos"], where + ".pos")
    if "rot" in out:
        out["rot"] = _vec3(out["rot"], where + ".rot")
    if out.get("anchor") not in (None, "bottom", "center"):
        raise ValueError(where + ".anchor must be bottom or center")
    return out


def _glb_node_names(path):
    import struct
    data = Path(path).read_bytes()
    if len(data) < 20 or data[:4] != b"glTF":
        raise ValueError("character asset is not a GLB: " + str(path))
    length = struct.unpack_from("<I", data, 12)[0]
    doc = json.loads(data[20:20 + length].decode("utf8"))
    return {node.get("name") for node in doc.get("nodes", []) if node.get("name")}


def _resolve_character(char, library, where, used_files, prefab_world):
    if not isinstance(char, dict) or "asset" not in char:
        raise ValueError(where + ": character needs an asset id")
    entry = _asset(library, char["asset"], "character", where)
    out = dict(char)
    out["url"] = "assets/" + entry["file"]
    for f in entry["files"]:
        used_files.add(f["path"])
    for key in ("pos", "rot"):
        if key in out:
            out[key] = _vec3(out[key], f"{where}.{key}")
    clips = []
    for i, sched in enumerate(char.get("clips") or []):
        cw = f"{where}.clips[{i}]"
        if not isinstance(sched, dict) or "clip" not in sched:
            raise ValueError(cw + ": needs a clip id")
        clip_id = sched["clip"]
        if clip_id not in entry.get("animations", []):
            raise ValueError(f"{cw}: character '{char['asset']}' has no clip '{clip_id}'")
        clip_entry = _asset(library, "anim_" + clip_id, "animation", cw)
        sc = dict(sched)
        sc["url"] = "assets/" + clip_entry["file"]
        sc.setdefault("start", 0)
        sc.setdefault("loop", clip_id not in {
            "sit_down", "stand_up", "turn_left", "turn_right", "pick_up",
            "hand_out", "hand_in", "present_left_2"})
        if clip_id in IN_PLACE_CLIPS:
            sc.setdefault("in_place", True)
        clips.append(sc)
        for f in clip_entry["files"]:
            used_files.add(f["path"])
    out["clips"] = clips
    if "move" in out:
        mv = out["move"]
        mv["from"] = _vec3(mv["from"], where + ".move.from")
        mv["to"] = _vec3(mv["to"], where + ".move.to")
    if "look_at" in out:
        la = out["look_at"]
        if isinstance(la.get("target"), list):
            la["target"] = _vec3(la["target"], where + ".look_at.target")
    if "schedule" in out:
        schedule = dict(out["schedule"] or {})
        schedule.setdefault("blendFrames", 0)
        out["schedule"] = schedule
    prop_ids = {p.get("id") for p in (prefab_world or {}).get("props", [])
                if isinstance(p, dict) and p.get("id")}
    contacts = []
    node_names = None
    for i, contact in enumerate(out.get("contacts") or []):
        cw = f"{where}.contacts[{i}]"
        item = dict(contact)
        offset = item["offset"]
        if isinstance(offset, list):
            pos = _vec3(offset[:3], cw + ".offset.pos")
            quat = [float(v) for v in offset[3:]]
        else:
            pos = _vec3(offset["pos"], cw + ".offset.pos")
            quat = [float(v) for v in offset["quat"]]
        item["offset"] = {"pos": pos, "quat": quat}
        if isinstance(item.get("target"), list):
            item["target"] = _vec3(item["target"], cw + ".target")
        elif item.get("target") not in prop_ids:
            raise ValueError(cw + ": contact target prop '" + str(item.get("target"))
                             + "' is undefined")
        if node_names is None:
            node_names = _glb_node_names(ASSETS / entry["file"])
        if item["bone"] not in node_names:
            raise ValueError(cw + ": contact bone '" + item["bone"]
                             + "' is missing from character '" + char["asset"] + "'")
        contacts.append(item)
    out["contacts"] = contacts
    return out


TEXTURE_KEYS = ("map", "normal_map", "roughness_map", "metalness_map")


def _vec_sub(a, b):
    return [float(a[i]) - float(b[i]) for i in range(3)]


def _vec_norm(v):
    return math.sqrt(sum(float(x) * float(x) for x in v))


def _vec_unit(v, fallback=(0.0, 1.0, 0.0)):
    length = _vec_norm(v)
    if length <= 1e-12:
        return [float(x) for x in fallback]
    return [float(x) / length for x in v]


def gait_clip_speed(path_speed, stride_m, cycle_seconds):
    """Playback speed for a walk clip matching planted-foot path speed."""
    if not all(isinstance(v, (int, float)) and not isinstance(v, bool)
               and math.isfinite(v) for v in (path_speed, stride_m, cycle_seconds)):
        raise ValueError("gait inputs must be finite numbers")
    if stride_m <= 0 or cycle_seconds <= 0:
        raise ValueError("zero or invalid stride/cycle cannot match a path")
    clip_speed = float(path_speed) * float(cycle_seconds) / float(stride_m)
    if not 0.8 <= clip_speed <= 1.2:
        raise ValueError("clip speed outside 0.8-1.2; restage the path")
    return clip_speed


def solve_two_link(origin, target, upper_len, lower_len, pole=(0.0, 1.0, 0.0),
                   strict=True):
    """Law-of-cosines two-link contact solve with pole; no link stretch."""
    if upper_len <= 0 or lower_len <= 0:
        raise ValueError("link lengths must be positive")
    delta = _vec_sub(target, origin)
    distance = _vec_norm(delta)
    if distance <= 1e-9:
        raise ValueError("contact target coincides with parent joint")
    reachable = distance <= upper_len + lower_len + 1e-9
    if not reachable:
        if strict:
            raise ValueError("unreachable contact: target beyond link sum")
        scale = (upper_len + lower_len - 1e-6) / distance
        delta = [x * scale for x in delta]
        distance = upper_len + lower_len - 1e-6
    distance = max(abs(upper_len - lower_len) + 1e-6,
                   min(upper_len + lower_len - 1e-6, distance))
    axis = _vec_unit(delta)
    cos_upper = max(-1.0, min(1.0, (upper_len ** 2 + distance ** 2 - lower_len ** 2)
                             / (2.0 * upper_len * distance)))
    sin_upper = math.sqrt(max(0.0, 1.0 - cos_upper ** 2))
    pole_vec = [float(p) for p in pole]
    along = sum(pole_vec[i] * axis[i] for i in range(3))
    perp = [pole_vec[i] - axis[i] * along for i in range(3)]
    if _vec_norm(perp) <= 1e-9:
        fallback = [1.0, 0.0, 0.0] if abs(axis[0]) < 0.9 else [0.0, 0.0, 1.0]
        along = sum(fallback[i] * axis[i] for i in range(3))
        perp = [fallback[i] - axis[i] * along for i in range(3)]
    perp = _vec_unit(perp)
    joint = [float(origin[i]) + axis[i] * upper_len * cos_upper
             + perp[i] * upper_len * sin_upper for i in range(3)]
    end = [float(origin[i]) + axis[i] * distance for i in range(3)]
    return {"joint": joint, "end": end, "reachable": reachable}


def bounded_pelvis_correction(anchor, current, max_correction_m=0.03):
    """Clamp sole lock pelvis correction; residual means the contact is unreachable."""
    delta = _vec_sub(anchor, current)
    distance = _vec_norm(delta)
    if distance <= max_correction_m + 1e-9:
        correction = delta
        reachable = True
    else:
        scale = max_correction_m / distance
        correction = [x * scale for x in delta]
        reachable = False
    position = [float(current[i]) + correction[i] for i in range(3)]
    residual = _vec_norm(_vec_sub(anchor, position))
    return {"correction": correction, "position": position,
            "reachable": reachable, "residual_m": residual}


def _resolve_material_textures(mat, where, used):
    if not isinstance(mat, dict) or "textures" not in mat:
        return
    tex = mat["textures"]
    if not isinstance(tex, dict) or not tex:
        raise ValueError(where + ".textures must be a non-empty object")
    unknown = set(tex) - set(TEXTURE_KEYS)
    if unknown:
        raise ValueError(where + ".textures has unknown keys: " + ", ".join(sorted(unknown)))
    assets_root = ASSETS.resolve()
    out = {}
    for key, rel in tex.items():
        if not isinstance(rel, str) or not rel:
            raise ValueError(f"{where}.textures.{key} must be a path string")
        if Path(rel).is_absolute():
            raise ValueError(f"{where}.textures.{key} must be relative to assets/")
        path = (ASSETS / rel).resolve()
        try:
            path.relative_to(assets_root)
        except ValueError:
            raise ValueError(f"{where}.textures.{key} escapes assets/: {rel}")
        if not path.is_file():
            raise ValueError(f"{where}.textures.{key} missing asset file: {rel}")
        norm = Path(rel).as_posix()
        out[key] = "assets/" + norm
        used.add(norm)
    mat["textures"] = out
    if "repeat" in mat:
        rep = mat["repeat"]
        if (not isinstance(rep, list) or len(rep) != 2 or
                not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in rep)):
            raise ValueError(where + ".repeat must be a two-number array")
    if "normal_scale" in mat and not (
            isinstance(mat["normal_scale"], (int, float)) and not isinstance(mat["normal_scale"], bool)):
        raise ValueError(where + ".normal_scale must be a number")


def resolve_scene(shot, library=None, prefabs=None):
    """Merge prefab + lighting preset + shot asset_scene into a runtime spec.

    Returns (resolved_scene, used_asset_files) where used_asset_files are paths
    relative to assets/ that must be copied into the scene project.
    """
    library = library or load_library()
    prefabs = prefabs or load_prefabs()
    raw = shot.get("asset_scene")
    if not isinstance(raw, dict):
        raise ValueError("shot has no asset_scene block")
    cinematic_ir.validate_asset_scene(raw, "asset_scene")
    allowed = {"environment", "lighting", "hdri", "hdri_intensity", "background",
               "fog", "exposure", "props", "characters", "shell", "labels", "lights"}
    extra = set(raw) - allowed
    if extra:
        raise ValueError("asset_scene has unknown fields: " + ", ".join(sorted(extra)))
    env_id = raw.get("environment")
    env = copy.deepcopy(prefabs["environments"].get(env_id))
    if env is None:
        raise ValueError(f"unknown environment prefab '{env_id}'")
    light_preset = None
    if raw.get("lighting"):
        light_preset = prefabs.get("lighting", {}).get(raw["lighting"])
        if light_preset is None:
            raise ValueError(f"unknown lighting preset '{raw['lighting']}'")
    resolved = {
        "environment": env_id,
        "hdri": None, "hdri_intensity": 0.75,
        "background": env.get("background", shot.get("palette", {}).get("ground", "#10151c")),
        "fog": env.get("fog"),
        "exposure": env.get("exposure", 1.05),
        "shell": [], "labels": [], "lights": [], "props": [], "characters": [],
    }
    used = set()

    def apply_light_source(src):
        if not src:
            return
        for key in ("hdri", "hdri_intensity", "background", "fog", "exposure"):
            if key in src:
                resolved[key] = copy.deepcopy(src[key])
        if "lights" in src and src["lights"] is not None:
            resolved["lights"] = copy.deepcopy(src["lights"])
        for key in ("shell", "labels"):
            if key in src and src[key] is not None:
                resolved[key] = copy.deepcopy(src[key])

    apply_light_source(env)
    apply_light_source(light_preset)
    for key in ("hdri", "hdri_intensity", "background", "fog", "exposure", "shell",
                "labels", "lights"):
        if key in raw:
            if key == "lights":
                resolved["lights"] = copy.deepcopy(raw["lights"])
            elif key == "shell":
                resolved["shell"] = copy.deepcopy(raw["shell"])
            elif key == "labels":
                resolved["labels"] = copy.deepcopy(raw["labels"])
            else:
                resolved[key] = copy.deepcopy(raw[key])

    if resolved.get("hdri"):
        hid = resolved["hdri"]
        if hid not in library["assets"] and ("hdri_" + hid) in library["assets"]:
            hid = "hdri_" + hid
        entry = _asset(library, hid, "hdri", "asset_scene.hdri")
        resolved["hdri"] = "assets/" + entry["file"]
        for f in entry["files"]:
            used.add(f["path"])

    for i, s in enumerate(resolved["shell"]):
        sw = f"shell[{i}]"
        if s.get("shape", "box") != "box":
            raise ValueError(sw + ": shell supports box only")
        s["size"] = _vec3(s.get("size"), sw + ".size")
        s.setdefault("pos", [0, 0, 0])
        s["pos"] = _vec3(s["pos"], sw + ".pos")
        s.setdefault("rot", [0, 0, 0])
        s["rot"] = _vec3(s["rot"], sw + ".rot")
        if isinstance(s.get("material"), str):
            mat = prefabs.get("materials", {}).get(s["material"])
            if mat is None:
                raise ValueError(f"{sw}: unknown material '{s['material']}'")
            s["material"] = copy.deepcopy(mat)
        if isinstance(s.get("material"), dict):
            _resolve_material_textures(s["material"], sw + ".material", used)
    for i, lab in enumerate(resolved["labels"]):
        lw = f"labels[{i}]"
        lab["pos"] = _vec3(lab.get("pos", [0, 1.5, 0]), lw + ".pos")
        lab["size"] = lab.get("size") or [1.5, 0.4]
        if not isinstance(lab["size"], list) or len(lab["size"]) != 2:
            raise ValueError(lw + ".size must be [w, h]")
        lab["rot"] = _vec3(lab.get("rot", [0, 0, 0]), lw + ".rot")
        if not isinstance(lab.get("text"), str) or not lab["text"]:
            raise ValueError(lw + ".text must be a non-empty string")
    all_props = []
    for i, p in enumerate(list(env.get("props") or []) + list(raw.get("props") or [])):
        all_props.append(_resolve_prop(p, library, prefabs, f"props[{i}]", used))
    resolved["props"] = all_props
    resolved["characters"] = [
        _resolve_character(c, library, f"characters[{i}]", used, resolved)
        for i, c in enumerate(raw.get("characters") or [])
    ]
    ids = [p.get("id") for p in all_props if p.get("id")] + \
          [c.get("id") for c in resolved["characters"] if c.get("id")]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate prop/character ids: " + ", ".join(sorted(ids)))
    for c in resolved["characters"]:
        if c.get("look_at") and isinstance(c["look_at"].get("target"), str):
            if c["look_at"]["target"] not in ids:
                raise ValueError(f"look_at target '{c['look_at']['target']}' not found")
    return resolved, used


def shot_doc(shot, width, height, fps):
    doc = dict(shot)
    doc.update({
        "width": width, "height": height, "fps": fps,
        "frames": shot["end"] - shot["start"],
        "duration": round((shot["end"] - shot["start"]) / fps, 6),
        "seed": int("".join(ch for ch in shot["shot_id"] if ch.isdigit()) or "1") * 7919,
    })
    doc.pop("start", None)
    doc.pop("end", None)
    return doc


def html_for(shot, width, height, fps, resolved=None):
    resolved = resolved or resolve_scene(shot)[0]
    doc = shot_doc(shot, width, height, fps)
    doc["asset_scene"] = resolved
    kit = shortfilm.KIT_JS.replace("/*__SHOT__*/", json.dumps(doc, sort_keys=True))
    return (TEMPLATE
            .replace("__KIT__", kit)
            .replace("__RUNTIME__", runtime_source())
            .replace("__WIDTH__", str(width))
            .replace("__HEIGHT__", str(height))
            .replace("__FPS__", str(fps))
            .replace("__DURATION__", f"{doc['duration']:g}")
            .replace("__GROUND__", shot["palette"]["ground"]))


def _is_reparse_point(path):
    try:
        info = os.lstat(path)
    except FileNotFoundError:
        return False
    if stat.S_ISLNK(info.st_mode):
        return True
    attrs = getattr(info, "st_file_attributes", 0)
    return bool(attrs & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0))


def _safe_path(root, *parts):
    root = Path(root)
    if _is_reparse_point(root):
        raise ValueError("reparse point refused: " + str(root))
    current = root
    for part in parts:
        if (not isinstance(part, str) or not part or part in (".", "..")
                or "/" in part or "\\" in part or ":" in part or "\x00" in part
                or os.path.isabs(part)):
            raise ValueError("unsafe path component: " + repr(part))
        current = current / part
        if _is_reparse_point(current):
            raise ValueError("reparse point refused: " + str(current))
    try:
        current.resolve().relative_to(root.resolve())
    except ValueError as error:
        raise ValueError("path escapes root: " + str(current)) from error
    return current


def _safe_relative_parts(rel):
    if (not isinstance(rel, str) or not rel or os.path.isabs(rel)
            or "\\" in rel or ":" in rel or "\x00" in rel):
        raise ValueError("unsafe relative path: " + repr(rel))
    parts = rel.split("/")
    if any(not part or part in (".", "..") for part in parts):
        raise ValueError("unsafe relative path: " + repr(rel))
    return parts


def _safe_relative(root, rel):
    return _safe_path(root, *_safe_relative_parts(rel))


def _link_or_copy(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        if dst.stat().st_size == src.stat().st_size:
            return
        dst.unlink()
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


def write_project(run_dir, shot, width, height, fps=FPS, resolved=None, used=None):
    if resolved is None or used is None:
        resolved, used = resolve_scene(shot)
    out = _safe_path(Path(run_dir), "scenes", shot["shot_id"])
    (out / "vendor").mkdir(parents=True, exist_ok=True)
    for rel in VENDOR_FILES:
        source = shortfilm.VENDOR / rel
        if not source.exists():
            raise FileNotFoundError("vendored dependency is missing: " + str(source))
        _link_or_copy(source, out / "vendor" / rel)
    for rel in sorted(used):
        source = ASSETS / rel
        if not source.exists():
            raise FileNotFoundError("asset file missing: " + rel)
        _link_or_copy(source, out / "assets" / rel)
    (out / "index.html").write_text(html_for(shot, width, height, fps, resolved), encoding="utf8")
    (out / "shot.json").write_text(json.dumps(shot_doc(shot, width, height, fps), indent=1), encoding="utf8")
    return out / "index.html"


def _file_digest(path, cache):
    key = str(Path(path).resolve())
    if key not in cache:
        data = Path(path).read_bytes()
        cache[key] = (len(data), hashlib.sha256(data).hexdigest())
    return cache[key]


def _scene_hash(shot, resolved, used, width, height, fps, quality, library,
                browser_gpu=True, workers=None, renderer_version=None):
    for name, value in (("width", width), ("height", height), ("fps", fps)):
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError(name + " must be a positive integer")
    if not isinstance(workers, (type(None), int)) or isinstance(workers, bool):
        raise ValueError("workers must be an integer or None")
    worker_count = int(workers or 3)
    if worker_count <= 0:
        raise ValueError("workers must be positive")
    file_cache = {}
    registry = {}
    for asset in library.get("assets", {}).values():
        for entry in asset.get("files", []):
            registry.setdefault(entry["path"], entry)
    vendor = []
    for rel in VENDOR_FILES:
        path = _safe_relative(shortfilm.VENDOR, rel)
        if not path.is_file():
            raise FileNotFoundError("vendored dependency is missing: " + str(path))
        vendor.append([rel, _file_digest(path, file_cache)[1]])
    assets = []
    for rel in sorted(used):
        path = _safe_relative(ASSETS, rel)
        if not path.is_file():
            raise FileNotFoundError("asset file missing: " + rel)
        size, digest = _file_digest(path, file_cache)
        registered = registry.get(rel)
        if registered is not None:
            expected_digest = registered.get("sha256")
            expected_bytes = registered.get("bytes")
            if expected_digest != digest or (expected_bytes is not None and expected_bytes != size):
                raise ValueError(
                    "asset registry mismatch for " + rel + ": registry "
                    f"{expected_digest}/{expected_bytes}, actual {digest}/{size}")
        assets.append([rel, digest])
    payload = {
        "version": CACHE_VERSION,
        "renderer": renderer_version or HYPERFRAMES,
        "doc": shot_doc(shot, width, height, fps),
        "resolved": resolved,
        "quality": quality,
        "fps": fps,
        "width": width,
        "height": height,
        "browser_gpu": bool(browser_gpu),
        "workers": worker_count,
        "template_sha256": hashlib.sha256(TEMPLATE.encode("utf8")).hexdigest(),
        "kit_sha256": hashlib.sha256(shortfilm.KIT_JS.encode("utf8")).hexdigest(),
        "runtime_sha256": hashlib.sha256(runtime_source().encode("utf8")).hexdigest(),
        "vendor": vendor,
        "assets": assets,
    }
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf8")).hexdigest()[:16]


def scene_hash(shot, width, height, fps, quality, library=None, prefabs=None,
               browser_gpu=True, workers=None, renderer_version=None):
    resolved, used = resolve_scene(shot, library, prefabs)
    library = library or load_library()
    return _scene_hash(shot, resolved, used, width, height, fps, quality, library,
                       browser_gpu=browser_gpu, workers=workers,
                       renderer_version=renderer_version)


MEMORY_ROLES = ("driver", "browser", "gpu", "renderer", "other")


def _memory_role(proc):
    try:
        name = (proc.name() or "").lower()
        cmdline = " ".join(proc.cmdline() or []).lower()
    except Exception:  # noqa: BLE001
        return "other"
    if any(t in name for t in ("chrome", "chromium", "msedge", "brave")):
        if "--type=gpu-process" in cmdline:
            return "gpu"
        if "--type=renderer" in cmdline or "--type=utility" in cmdline:
            return "renderer"
        return "browser"
    if any(t in name for t in ("node", "npx", "npm")) or "hyperframes" in cmdline:
        return "driver"
    return "other"


def _peak_memory_sampler(pid, stop_event, result):
    try:
        import psutil  # optional; absent -> no memory numbers recorded
    except Exception:  # noqa: BLE001
        return
    try:
        root = psutil.Process(pid)
    except Exception:  # noqa: BLE001
        return
    start = time.monotonic()
    roles = {}
    for role in MEMORY_ROLES:
        roles[role] = {"peak_rss_bytes": 0, "peak_private_bytes": 0, "peak_count": 0}
    result["roles"] = roles
    result["samples"] = []
    private_seen = False
    while not stop_event.is_set():
        procs = {}
        try:
            procs[root.pid] = root
            for child in root.children(recursive=True):
                procs[child.pid] = child
        except Exception:  # noqa: BLE001
            pass
        total_rss = 0
        total_private = 0
        counts = {role: 0 for role in MEMORY_ROLES}
        role_rss = {role: 0 for role in MEMORY_ROLES}
        role_private = {role: 0 for role in MEMORY_ROLES}
        for proc in procs.values():
            try:
                info = proc.memory_info()
                rss = int(getattr(info, "rss", 0) or 0)
                private = getattr(info, "private", None)
            except Exception:  # noqa: BLE001
                continue
            role = _memory_role(proc)
            counts[role] += 1
            total_rss += rss
            role_rss[role] += rss
            if private is not None:
                private_seen = True
                total_private += int(private)
                role_private[role] += int(private)
        result["peak_rss_bytes"] = max(result.get("peak_rss_bytes", 0), total_rss)
        if private_seen:
            result["peak_private_bytes"] = max(result.get("peak_private_bytes", 0), total_private)
        for role in MEMORY_ROLES:
            entry = roles[role]
            entry["peak_rss_bytes"] = max(entry["peak_rss_bytes"], role_rss[role])
            entry["peak_private_bytes"] = max(entry["peak_private_bytes"], role_private[role])
            entry["peak_count"] = max(entry["peak_count"], counts[role])
        result["samples"].append({
            "t": round(time.monotonic() - start, 2),
            "rss_mb": round(total_rss / (1024 * 1024), 1),
            "private_mb": round(total_private / (1024 * 1024), 1) if private_seen else None,
            "counts": dict(counts),
            "role_rss_mb": {r: round(role_rss[r] / (1024 * 1024), 1) for r in MEMORY_ROLES},
        })
        stop_event.wait(1.0)


def _mb(value):
    return round(value / (1024 * 1024), 1) if value else None


def _memory_profile(shot_id, key, mem, requested_workers, actual_workers):
    roles = {}
    for role in MEMORY_ROLES:
        entry = (mem.get("roles") or {}).get(role, {})
        roles[role] = {
            "peak_rss_mb": _mb(entry.get("peak_rss_bytes", 0)) or 0.0,
            "peak_private_mb": _mb(entry.get("peak_private_bytes", 0)) or 0.0,
            "peak_count": entry.get("peak_count", 0),
        }
    return {
        "schema": "ffpmeg.asset-memory-profile/v1",
        "shot_id": shot_id,
        "hash": key,
        "requested_workers": requested_workers,
        "actual_workers": actual_workers,
        "peak_rss_mb": _mb(mem.get("peak_rss_bytes", 0)),
        "peak_private_mb": _mb(mem.get("peak_private_bytes", 0)),
        "private_metric": "psutil memory_info().private (Windows commit); summed process-tree values overcount shared pages",
        "roles": roles,
        "sample_count": len(mem.get("samples") or []),
        "samples": mem.get("samples") or [],
    }


CACHE_META_KEYS = {"version", "key", "sha256", "bytes", "width", "height", "fps", "frames"}


def _sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _unlink_quiet(path):
    try:
        Path(path).unlink()
    except FileNotFoundError:
        pass


def _temp_path(path):
    return path.with_name(f"{path.stem}.{os.getpid()}.{time.monotonic_ns()}.tmp{path.suffix}")


def _write_json_atomic(path, data):
    path = Path(path)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.{time.monotonic_ns()}.tmp")
    try:
        tmp.write_text(json.dumps(data, indent=1, sort_keys=True), encoding="utf8")
        os.replace(tmp, path)
    finally:
        _unlink_quiet(tmp)


def _cache_metadata_valid(meta, key, width, height, fps, frames, size):
    if not isinstance(meta, dict) or set(meta) != CACHE_META_KEYS:
        return False
    if meta["version"] != CACHE_VERSION or meta["key"] != key:
        return False
    digest = meta["sha256"]
    if (not isinstance(digest, str) or len(digest) != 64
            or any(ch not in "0123456789abcdef" for ch in digest)):
        return False
    for field, expected in (("bytes", size), ("width", width), ("height", height),
                            ("fps", fps), ("frames", frames)):
        value = meta[field]
        if not isinstance(value, int) or isinstance(value, bool) or value != expected:
            return False
    return True


def _load_cache_entry(cache_file, meta_file, key, width, height, fps, frames):
    try:
        if not cache_file.is_file() or not meta_file.is_file():
            return None
        meta = json.loads(meta_file.read_text(encoding="utf8"))
        size = cache_file.stat().st_size
        if not _cache_metadata_valid(meta, key, width, height, fps, frames, size):
            return None
        if _sha256_file(cache_file) != meta["sha256"]:
            return None
        return meta
    except (OSError, ValueError, json.JSONDecodeError, UnicodeDecodeError):
        return None


def _copy_cache_to_output(cache_file, output, meta):
    temp = _temp_path(output)
    try:
        digest = hashlib.sha256()
        size = 0
        with open(cache_file, "rb") as src, open(temp, "wb") as dst:
            for chunk in iter(lambda: src.read(1024 * 1024), b""):
                digest.update(chunk)
                size += len(chunk)
                dst.write(chunk)
        if size != meta["bytes"] or digest.hexdigest() != meta["sha256"]:
            return False
        os.replace(temp, output)
        return True
    finally:
        _unlink_quiet(temp)


def _ffprobe_path():
    configured = os.environ.get("FFPROBE")
    if configured:
        return configured
    found = shutil.which("ffprobe")
    if found:
        return found
    local = os.environ.get("LOCALAPPDATA")
    if local:
        matches = sorted(Path(local).glob(
            "Microsoft/WinGet/Packages/Gyan.FFmpeg*/**/bin/ffprobe.exe"))
        if matches:
            return str(matches[-1])
    raise RuntimeError("ffprobe not found; install FFmpeg or set FFPROBE")


def _parse_rate(value):
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    if isinstance(value, str) and "/" in value:
        numerator, denominator = value.split("/", 1)
        try:
            top, bottom = float(numerator), float(denominator)
        except ValueError:
            return None
        return top / bottom if bottom else None
    return None


def _probe_video(path):
    cmd = [_ffprobe_path(), "-v", "error", "-count_frames", "-select_streams", "v:0",
           "-show_entries",
           "stream=codec_type,width,height,r_frame_rate,avg_frame_rate,duration,nb_read_frames",
           "-show_entries", "format=duration", "-of", "json", str(path)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise ValueError("ffprobe failed: " + (proc.stderr or proc.stdout or "").strip())
    try:
        payload = json.loads(proc.stdout or "{}")
    except json.JSONDecodeError as error:
        raise ValueError("ffprobe returned invalid JSON") from error
    streams = payload.get("streams") or []
    if len(streams) != 1 or streams[0].get("codec_type") != "video":
        raise ValueError("expected exactly one video stream")
    stream = streams[0]
    rates = [rate for rate in (
        _parse_rate(stream.get("r_frame_rate")), _parse_rate(stream.get("avg_frame_rate")))
        if rate is not None and rate > 0]
    if not rates:
        raise ValueError("ffprobe reported no frame rate")
    if max(rates) - min(rates) > 1e-3:
        raise ValueError("ffprobe frame rates disagree: " + repr(rates))
    raw_frames = stream.get("nb_read_frames")
    try:
        frame_count = int(raw_frames)
    except (TypeError, ValueError) as error:
        raise ValueError("ffprobe reported no decoded frame count") from error
    raw_duration = stream.get("duration")
    if raw_duration in (None, "N/A"):
        raw_duration = (payload.get("format") or {}).get("duration")
    try:
        duration = float(raw_duration)
        video_width = int(stream["width"])
        video_height = int(stream["height"])
    except (KeyError, TypeError, ValueError) as error:
        raise ValueError("ffprobe metadata incomplete") from error
    return {"width": video_width, "height": video_height, "fps": rates[0],
            "frames": frame_count, "duration": duration}


def _validate_rendered_video(path, width, height, fps, frames):
    info = _probe_video(path)
    if not isinstance(info, dict):
        raise ValueError("video probe returned no data")
    try:
        actual_width = int(info["width"])
        actual_height = int(info["height"])
        actual_fps = float(info["fps"])
        actual_frames = int(info["frames"])
        actual_duration = float(info["duration"])
    except (KeyError, TypeError, ValueError) as error:
        raise ValueError("video probe metadata incomplete") from error
    if actual_width != width or actual_height != height:
        raise ValueError(
            f"rendered raster {actual_width}x{actual_height} does not match {width}x{height}")
    if abs(actual_fps - fps) > 1e-3:
        raise ValueError(f"rendered fps {actual_fps} does not match {fps}")
    if actual_frames != frames:
        raise ValueError(f"rendered frame count {actual_frames} does not match {frames}")
    expected_duration = frames / float(fps)
    tolerance = max(0.1, 0.5 / float(fps))
    if abs(actual_duration - expected_duration) > tolerance:
        raise ValueError(
            f"rendered duration {actual_duration} does not match {expected_duration}")
    return info


def render_shot(run_dir, episode, shot, quality="delivery", subdir="renders", force=False, workers=None,
                width=None, height=None, browser_gpu=True):
    import threading
    run_dir = Path(run_dir)
    _safe_path(run_dir)
    shot_id = shot.get("shot_id")
    if (not isinstance(shot_id, str) or not shot_id or shot_id in (".", "..")
            or any(ch in shot_id for ch in "/\\:\x00")):
        raise ValueError("unsafe shot_id: " + repr(shot_id))
    width = int(width if width is not None else episode.get("width", 1080))
    height = int(height if height is not None else episode.get("height", 1920))
    fps = int(episode.get("fps", FPS))
    if width <= 0 or height <= 0 or fps <= 0:
        raise ValueError("width, height and fps must be positive")
    frames = int(shot["end"]) - int(shot["start"])
    if frames <= 0:
        raise ValueError("shot must span at least one frame")
    resolved, used = resolve_scene(shot)
    key = _scene_hash(shot, resolved, used, width, height, fps, quality, load_library(),
                      browser_gpu=browser_gpu, workers=workers)
    subdir_parts = _safe_relative_parts(subdir)
    output = _safe_path(run_dir, *subdir_parts, shot_id + ".mp4")
    cache_file = _safe_path(run_dir, ".shot_cache", f"{shot_id}-{key}.mp4")
    meta_file = _safe_path(run_dir, ".shot_cache", f"{shot_id}-{key}.json")
    state_path = _safe_path(run_dir, "asset_render_state.json")
    profile_path = _safe_path(run_dir, "memory_profile.json")
    log_path = _safe_path(run_dir, "render_logs", f"{shot_id}.log")
    project_dir = _safe_path(run_dir, "scenes", shot_id)
    cache_file.parent.mkdir(parents=True, exist_ok=True)
    output.parent.mkdir(parents=True, exist_ok=True)
    state = json.loads(state_path.read_text(encoding="utf8")) if state_path.exists() else {}
    record = state.get(shot_id, {})
    t0 = time.monotonic()
    if not force:
        meta = _load_cache_entry(cache_file, meta_file, key, width, height, fps, frames)
        if meta is not None and _copy_cache_to_output(cache_file, output, meta):
            seconds = round(time.monotonic() - t0, 3)
            state[shot_id] = {
                "hash": key, "cache_hit": True, "output": str(output.relative_to(run_dir)).replace("\\", "/"),
                "has_subdir": subdir, "render_seconds": 0, "link_seconds": seconds,
                "asset_count": len(used), "peak_rss_mb": record.get("peak_rss_mb"),
                "peak_private_mb": record.get("peak_private_mb"),
                "first_render_seconds": record.get("first_render_seconds", record.get("render_seconds")),
            }
            _write_json_atomic(state_path, state)
            print(f"cached {output} ({key})")
            return output
    write_project(run_dir, shot, width, height, fps, resolved, used)
    npx = shutil.which("npx") or shutil.which("npx.cmd") or "npx"
    render_tmp = _temp_path(output)
    cmd = [npx, "--yes", HYPERFRAMES, "render", "-f", str(fps),
           "-o", str(render_tmp), "-q", quality, "--format", "mp4",
           "--browser-gpu" if browser_gpu else "--no-browser-gpu"]
    cmd.extend(["--workers", str(workers or 3)])
    cmd.append(str(project_dir))
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    mem = {}
    stop_event = threading.Event()
    sampler = threading.Thread(target=_peak_memory_sampler, args=(proc.pid, stop_event, mem), daemon=True)
    sampler.start()
    lines = []
    try:
        for line in proc.stdout:
            lines.append(line.rstrip())
            if len(lines) > 400:
                lines = lines[-400:]
        code = proc.wait()
    finally:
        stop_event.set()
        sampler.join(timeout=2)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    log_path.write_text("\n".join(lines) + "\n", encoding="utf8")
    if code != 0:
        print("\n".join(lines[-25:]))
        raise subprocess.CalledProcessError(code, cmd)
    try:
        if not render_tmp.is_file():
            raise RuntimeError("renderer produced no output")
        _validate_rendered_video(render_tmp, width, height, fps, frames)
        rendered_size, rendered_sha = _file_digest(render_tmp, {})
        cache_tmp = _temp_path(cache_file)
        try:
            shutil.copyfile(render_tmp, cache_tmp)
            copied_size, copied_sha = _file_digest(cache_tmp, {})
            if copied_size != rendered_size or copied_sha != rendered_sha:
                raise RuntimeError("cache copy digest mismatch")
            os.replace(cache_tmp, cache_file)
        finally:
            _unlink_quiet(cache_tmp)
        os.replace(render_tmp, output)
        metadata = {
            "version": CACHE_VERSION, "key": key, "sha256": rendered_sha,
            "bytes": rendered_size, "width": width, "height": height,
            "fps": fps, "frames": frames,
        }
        _write_json_atomic(meta_file, metadata)
    finally:
        _unlink_quiet(render_tmp)
    seconds = round(time.monotonic() - t0, 3)
    import re
    text = "\n".join(lines)
    hf_rendered = re.search(r"rendered in (?:(\d+)m )?([0-9.]+)s", text)
    hf_workers = re.search(r"\((\d+) workers?\)", text)
    hf_capture = re.search(r"capture (?:(\d+)m )?([0-9.]+)s", text)
    hf_setup = re.search(r"setup (?:(\d+)m )?([0-9.]+)s", text)
    actual_workers = int(hf_workers.group(1)) if hf_workers else None
    profile = _memory_profile(shot_id, key, mem, workers, actual_workers)
    if mem:
        profiles = json.loads(profile_path.read_text(encoding="utf8")) if profile_path.exists() else {}
        profiles[shot_id] = profile
        _write_json_atomic(profile_path, profiles)
    state[shot_id] = {
        "hash": key, "cache_hit": False, "output": str(output.relative_to(run_dir)).replace("\\", "/"),
        "has_subdir": subdir, "render_seconds": seconds,
        "first_render_seconds": record.get("first_render_seconds") if record.get("hash") == key and record.get("first_render_seconds") else seconds,
        "asset_count": len(used), "peak_rss_mb": profile["peak_rss_mb"] or None,
        "peak_private_mb": profile["peak_private_mb"],
        "memory_roles": profile["roles"] if mem else None,
        "frame_count": frames,
        "hyperframes_rendered_seconds": (round(int(hf_rendered.group(1) or 0) * 60 + float(hf_rendered.group(2)), 1) if hf_rendered else None),
        "hyperframes_capture_seconds": (round(int(hf_capture.group(1) or 0) * 60 + float(hf_capture.group(2)), 1) if hf_capture else None),
        "hyperframes_setup_seconds": (round(int(hf_setup.group(1) or 0) * 60 + float(hf_setup.group(2)), 1) if hf_setup else None),
        "workers": actual_workers,
    }
    _write_json_atomic(state_path, state)
    print(f"rendered {output} in {seconds}s ({key})")
    return output


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[1]
    args = dict(a.split("=", 1) for a in argv[2:] if "=" in a)
    run_dir = Path(args.get("run", ".")).resolve()
    episode = json.loads((run_dir / "episode.json").read_text(encoding="utf8"))
    width = int(args.get("width", episode.get("width", 1080)))
    height = int(args.get("height", episode.get("height", 1920)))
    fps = int(episode.get("fps", FPS))
    only = set(args["only"].split(",")) if "only" in args else None
    shots = [s for s in episode["shots"] if (not only or s["shot_id"] in only)]
    if cmd == "validate":
        checked = 0
        for shot in shots:
            if not shot.get("asset_scene"):
                continue
            resolved, used = resolve_scene(shot)
            key = scene_hash(shot, width, height, fps, args.get("quality", "delivery"))
            print("valid", shot["shot_id"], resolved["environment"], f"{len(used)} files", key)
            checked += 1
        print(f"validated {checked} asset scenes")
        return 0
    if cmd == "build":
        for shot in shots:
            if not shot.get("asset_scene"):
                continue
            print(write_project(run_dir, shot, width, height, fps))
        return 0
    if cmd == "render":
        for shot in shots:
            if not shot.get("asset_scene"):
                continue
            render_shot(run_dir, episode, shot, args.get("quality", "delivery"),
                        args.get("subdir", "renders"), force=args.get("force") == "1",
                        workers=int(args["workers"]) if "workers" in args else None,
                        width=width, height=height)
        return 0
    print("unknown command: " + cmd)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
