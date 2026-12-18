"""Offline validator for Cinematic IR v2.

Mirrors cinematic.schema.json with the standard library; no runtime consumer yet (P1-2 adds
the v1 adapter). Every malformed input raises ValueError, never TypeError/OverflowError.
Reads JSON, writes nothing, never touches the network.

Validation contract: the JSON Schema covers shape, types, enums, patterns, array uniqueness
and the narration/music/SFX payload rules. These checks are Python-only by design because
Draft-07 cannot express them:
  - global uniqueness of ids across characters/locations/props;
  - unique shot ids (case-insensitive);
  - reference resolution (dangling ids, reference entity vs role pool);
  - action/transform membership in the shot cast;
  - frame bounds derived from duration_seconds * project.fps;
  - action intervals require start < end (ordering is independent of the frame bounds);
  - audio start_seconds must not exceed the shot duration;
  - legacy containers are JSON-safe and at most 128 levels deep;
  - explicit staging (optional `staging` object) resolves every id against the shot and the
    document: staged characters/props must be in the shot cast, attach_to must name a staged
    character or prop, actions are frame-bounded, safe areas stay in 0..49 percent, camera
    lens_mm stays in 8..300, and reference_assets must name an `asset` already declared in the
    shot's `references` (the existing document-level asset mechanism). Asset blobs are resolved
    later by reference_adapter/asset_store; validate() never touches a store or the filesystem.

The staging extension is additive to schema_version 2: `staging`, `camera.lens_mm` and
`actions[].beat_id` are optional, so every document that omitted them validates and behaves
exactly as before. The version is not bumped because a bump would reject those documents.
"""

import copy
import json
import math
import re
from pathlib import Path

SCHEMA_VERSION = 2
ID = re.compile(r"^[a-z][a-z0-9_-]{0,31}$")
PROJECT_ID = re.compile(r"^[a-z0-9][a-z0-9-]{1,63}$")
HEX = re.compile(r"^#[0-9a-fA-F]{6}$")
CAMERA_PATHS = {"orbit", "pan", "push", "pull", "dolly", "tracking", "crane", "static"}
ACTIONS = {"turn", "step", "place", "carry", "sit", "point", "static"}
TRANSITIONS = {"cut", "fade", "dissolve"}
AUDIO_KINDS = {"narration", "music", "sfx"}
REFERENCE_ROLES = {"character", "location", "prop"}
REFERENCE_KINDS = {"image", "video", "audio"}
TOP = {"schema_version", "legacy", "project", "characters", "locations", "props", "shots"}
PROJECT = {"id", "title", "fps", "creative_direction"}
ENTITY = {"id", "name", "description", "reference_asset"}
CHARACTER = ENTITY | {"palette"}
SHOT = {"id", "legacy_id", "legacy_fields", "duration_seconds", "location", "characters",
        "props", "prompt", "staging", "asset_scene",
        "action_text", "sound", "palette", "camera", "actions", "transforms", "lighting",
        "transition", "dialogue", "audio", "negative", "references"}
CAMERA = {"path", "detail", "target", "keyframes", "lens_mm"}
CAMERA_KEYFRAME = {"frame", "position", "target"}
TRANSFORM = {"entity", "frame", "position", "rotation"}
ACTION = {"character", "action", "start", "end", "beat_id"}
AUDIO = {"kind", "text", "asset", "start_seconds"}
REFERENCE = {"asset", "role", "legacy_role", "entity", "name", "kind", "url"}
STAGING = {"characters", "props", "actions", "safe_areas", "reference_assets"}
STAGING_CHARACTER = {"id", "position", "rotation", "beat_id"}
STAGING_PROP = {"id", "position", "attach_to"}
ASSET_SCENE = {"environment", "lighting", "hdri", "hdri_intensity", "background", "fog",
               "exposure", "props", "characters", "shell", "labels", "lights"}
ASSET_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,63}$")
ASSET_CLIP = {"clip", "start", "loop", "speed", "in_place"}
ASSET_MOVE = {"from", "to", "start", "end", "ease", "face_move"}
ASSET_LOOK = {"target", "weight"}
ASSET_CHAR_FIELDS = {"id", "asset", "pos", "rot", "scale", "clips", "move", "look_at",
                     "visible", "recolor", "env_intensity", "ground",
                     "contacts", "schedule"}
ASSET_CONTACT = {"kind", "bone", "start", "end", "target", "offset"}
ASSET_SCHEDULE = {"blendFrames"}
BONE_NAME = re.compile(r"^[A-Za-z][A-Za-z0-9_ .-]{0,63}$")
ASSET_PROP_FIELDS = {"id", "asset", "pos", "rot", "scale", "fit_height", "fit_width",
                     "fit_depth", "anchor", "motion", "y_offset", "visible", "recolor",
                     "env_intensity", "cast_shadow"}
SHELL_FIELDS = {"shape", "size", "pos", "rot", "material", "cast_shadow"}
LABEL_FIELDS = {"text", "pos", "rot", "size", "fg", "bg", "font_px", "res", "emissive",
                "emissive_intensity", "transparent"}
LIGHT_FIELDS = {"type", "color", "sky", "ground", "intensity", "pos", "target", "distance",
                "decay", "cast_shadow", "shadow_size", "shadow_extent", "shadow_far",
                "shadow_bias", "pulse"}


def _hex_color(value, where):
    if not isinstance(value, str) or not HEX.fullmatch(value):
        raise ValueError(where + " must be a #rrggbb colour")


def _asset_ref(value, where):
    if not isinstance(value, str) or not ASSET_ID.fullmatch(value):
        raise ValueError(where + " must be an asset id ([A-Za-z0-9_.-])")


def _asset_vec(value, where):
    _vector3(value, where)


def validate_asset_scene(scene, where="asset_scene"):
    """Validate the optional asset-driven scene block (additive to schema_version 2).

    Asset-pipeline fields reference environment prefabs, lighting presets, character
    and prop asset ids, animation clip ids, positions, moves and narrative timeline
    events. The validator is renderer-free and storage-free; asset_compiler.py
    resolves the referenced ids against assets/library.json and asset_prefabs.json.
    """
    _keys(scene, ASSET_SCENE, {"environment"}, where)
    if not isinstance(scene["environment"], str) or not ID.fullmatch(scene["environment"]):
        raise ValueError(where + ".environment must be an environment prefab id")
    if "lighting" in scene:
        if not isinstance(scene["lighting"], str) or not ID.fullmatch(scene["lighting"]):
            raise ValueError(where + ".lighting must be a lighting preset id")
    if "hdri" in scene and scene["hdri"] is not None:
        _asset_ref(scene["hdri"], where + ".hdri")
    if "hdri_intensity" in scene:
        _number(scene["hdri_intensity"], where + ".hdri_intensity", 0, 4)
    if "background" in scene:
        _hex_color(scene["background"], where + ".background")
    if "exposure" in scene:
        _number(scene["exposure"], where + ".exposure", 0.1, 4)
    if "fog" in scene and scene["fog"] is not None:
        _keys(scene["fog"], {"color", "near", "far"}, {"color", "near", "far"}, where + ".fog")
        _hex_color(scene["fog"]["color"], where + ".fog.color")
        _number(scene["fog"]["near"], where + ".fog.near", 0, 500)
        _number(scene["fog"]["far"], where + ".fog.far", 0, 500)
    for i, shell in enumerate(_list(scene.get("shell", []), where + ".shell")):
        sw = f"{where}.shell[{i}]"
        _keys(shell, SHELL_FIELDS, {"size"}, sw)
        if shell.get("shape", "box") != "box":
            raise ValueError(sw + ".shape must be box")
        _asset_vec(shell["size"], sw + ".size")
        for key in ("pos", "rot"):
            if key in shell:
                _asset_vec(shell[key], sw + "." + key)
        if "material" in shell and not isinstance(shell["material"], str):
            if not isinstance(shell["material"], dict):
                raise ValueError(sw + ".material must be a material id or object")
    for i, label in enumerate(_list(scene.get("labels", []), where + ".labels")):
        lw = f"{where}.labels[{i}]"
        _keys(label, LABEL_FIELDS, {"text", "pos", "size"}, lw)
        _text(label["text"], lw + ".text")
        _asset_vec(label["pos"], lw + ".pos")
        if "rot" in label:
            _asset_vec(label["rot"], lw + ".rot")
        size = _list(label["size"], lw + ".size")
        if len(size) != 2:
            raise ValueError(lw + ".size must be [w, h]")
    for i, light in enumerate(_list(scene.get("lights", []), where + ".lights")):
        lw = f"{where}.lights[{i}]"
        _keys(light, LIGHT_FIELDS, {"type"}, lw)
        _enum(light["type"], {"directional", "point", "hemisphere", "ambient"}, lw + ".type")
        if "intensity" in light:
            _number(light["intensity"], lw + ".intensity", 0, 10000)
        if "pos" in light:
            _asset_vec(light["pos"], lw + ".pos")
        if "target" in light:
            _asset_vec(light["target"], lw + ".target")
        for key in ("color", "sky", "ground"):
            if key in light:
                _hex_color(light[key], lw + "." + key)
    ids = set()
    prop_ids = set()
    for i, prop in enumerate(_list(scene.get("props", []), where + ".props")):
        pw = f"{where}.props[{i}]"
        _keys(prop, ASSET_PROP_FIELDS, {"asset"}, pw)
        _asset_ref(prop["asset"], pw + ".asset")
        if "id" in prop:
            _asset_ref(prop["id"], pw + ".id")
            if prop["id"] in ids:
                raise ValueError(pw + ".id duplicates an earlier staging id")
            ids.add(prop["id"])
            prop_ids.add(prop["id"])
        for key in ("pos", "rot"):
            if key in prop:
                _asset_vec(prop[key], pw + "." + key)
        for key in ("scale", "fit_height", "fit_width", "fit_depth"):
            if key in prop:
                _number(prop[key], pw + "." + key, 0.0001, 1000)
        if prop.get("anchor") not in (None, "bottom", "center"):
            raise ValueError(pw + ".anchor must be bottom or center")
        if "motion" in prop and not isinstance(prop["motion"], dict):
            raise ValueError(pw + ".motion must be an object")
        if "recolor" in prop:
            _hex_color(prop["recolor"], pw + ".recolor")
    for i, char in enumerate(_list(scene.get("characters", []), where + ".characters")):
        cw = f"{where}.characters[{i}]"
        _keys(char, ASSET_CHAR_FIELDS, {"asset", "pos"}, cw)
        _asset_ref(char["asset"], cw + ".asset")
        if "id" in char:
            _asset_ref(char["id"], cw + ".id")
            if char["id"] in ids:
                raise ValueError(cw + ".id duplicates an earlier staging id")
            ids.add(char["id"])
        _asset_vec(char["pos"], cw + ".pos")
        if "rot" in char:
            _asset_vec(char["rot"], cw + ".rot")
        if "scale" in char:
            _number(char["scale"], cw + ".scale", 0.01, 100)
        for j, clip in enumerate(_list(char.get("clips", []), cw + ".clips")):
            kw = f"{cw}.clips[{j}]"
            _keys(clip, ASSET_CLIP, {"clip"}, kw)
            _asset_ref(clip["clip"], kw + ".clip")
            if "start" in clip:
                _integer(clip["start"], kw + ".start", 0, 100000)
            if "speed" in clip:
                _number(clip["speed"], kw + ".speed", 0.01, 20)
            for key in ("loop", "in_place"):
                if key in clip and not isinstance(clip[key], bool):
                    raise ValueError(kw + "." + key + " must be boolean")
        if "move" in char:
            mw = cw + ".move"
            _keys(char["move"], ASSET_MOVE, {"from", "to"}, mw)
            _asset_vec(char["move"]["from"], mw + ".from")
            _asset_vec(char["move"]["to"], mw + ".to")
            if char["move"].get("ease") not in (None, "linear", "smooth"):
                raise ValueError(mw + ".ease must be linear or smooth")
        if "look_at" in char:
            lw = cw + ".look_at"
            _keys(char["look_at"], ASSET_LOOK, {"target"}, lw)
            if isinstance(char["look_at"]["target"], list):
                _asset_vec(char["look_at"]["target"], lw + ".target")
            else:
                _asset_ref(char["look_at"]["target"], lw + ".target")
            if "weight" in char["look_at"]:
                _number(char["look_at"]["weight"], lw + ".weight", 0, 1)
        if "schedule" in char:
            sw = cw + ".schedule"
            if not isinstance(char["schedule"], dict):
                raise ValueError(sw + " must be an object")
            _keys(char["schedule"], ASSET_SCHEDULE, set(), sw)
            if "blendFrames" in char["schedule"]:
                _integer(char["schedule"]["blendFrames"], sw + ".blendFrames", 0, 12)
        if "contacts" in char:
            locks = []
            for j, contact in enumerate(_list(char["contacts"], cw + ".contacts")):
                kw = f"{cw}.contacts[{j}]"
                _keys(contact, ASSET_CONTACT,
                      {"kind", "bone", "start", "end", "target", "offset"}, kw)
                kind = _enum(contact["kind"], {"sole", "grip", "reach"}, kw + ".kind")
                bone = contact["bone"]
                if not isinstance(bone, str) or not BONE_NAME.fullmatch(bone):
                    raise ValueError(kw + ".bone must be a plain bone name")
                start = _integer(contact["start"], kw + ".start", 0, 100000)
                end = _integer(contact["end"], kw + ".end", 1, 100000)
                if end <= start:
                    raise ValueError(kw + " has a reversed contact interval")
                target = contact["target"]
                if isinstance(target, list):
                    if (len(target) != 3 or any(
                            not isinstance(v, (int, float)) or isinstance(v, bool)
                            or not math.isfinite(v) for v in target)):
                        raise ValueError(kw + ".target must be three finite metres")
                    target_key = ("world", tuple(float(v) for v in target))
                elif isinstance(target, str) and ASSET_ID.fullmatch(target):
                    if target not in prop_ids:
                        raise ValueError(kw + ".target names an undefined prop id")
                    target_key = ("prop", target)
                else:
                    raise ValueError(kw + ".target must be world xyz or a prop id")
                offset = contact["offset"]
                if isinstance(offset, dict):
                    ow = kw + ".offset"
                    _keys(offset, {"pos", "quat"}, {"pos", "quat"}, ow)
                    pos, quat = offset["pos"], offset["quat"]
                elif isinstance(offset, list) and len(offset) == 7:
                    pos, quat = offset[:3], offset[3:]
                else:
                    raise ValueError(kw + ".offset must be {pos, quat} or seven numbers")
                if (not isinstance(pos, list) or len(pos) != 3 or any(
                        not isinstance(v, (int, float)) or isinstance(v, bool)
                        or not math.isfinite(v) for v in pos)):
                    raise ValueError(kw + ".offset pos must be three finite numbers")
                if (not isinstance(quat, list) or len(quat) != 4 or any(
                        not isinstance(v, (int, float)) or isinstance(v, bool)
                        or not math.isfinite(v) for v in quat)):
                    raise ValueError(kw + ".offset quat must be four finite numbers")
                norm = math.sqrt(sum(float(v) ** 2 for v in quat))
                if abs(norm - 1.0) > 1e-3:
                    raise ValueError(kw + ".offset quat must be normalized")
                key = (kind, target_key,
                       tuple(float(v) for v in pos), tuple(float(v) for v in quat))
                for lock in locks:
                    if (lock["bone"] == bone and lock["start"] < end
                            and start < lock["end"] and lock["key"] != key):
                        raise ValueError(
                            kw + " overlaps a contradictory lock on bone " + bone)
                locks.append({"bone": bone, "start": start, "end": end, "key": key})
    return scene
SAFE_AREAS = {"top", "bottom", "left", "right"}
SAFE_AREA_MAX = 49
LENS_MM_MIN = 8.0
LENS_MM_MAX = 300.0


def _reject_constant(value):
    raise ValueError("non-finite JSON number is not allowed: " + value)


def _keys(value, allowed, required, where):
    if not isinstance(value, dict):
        raise ValueError(where + " must be an object")
    for key in value:
        # Check before set()/sorting/formatting: a non-string key may be unhashable or
        # recursive to render.
        if not isinstance(key, str):
            raise ValueError(where + " has a non-string key")
    extra = set(value) - allowed
    if extra:
        raise ValueError(where + " has unknown fields: " + ", ".join(sorted(extra)))
    missing = required - set(value)
    if missing:
        raise ValueError(where + " is missing: " + ", ".join(sorted(missing)))


def _text(value, where, allow_empty=False):
    if not isinstance(value, str):
        raise ValueError(where + " must be a string")
    if not allow_empty and not value:
        raise ValueError(where + " must be a non-empty string")


def _id(value, where):
    if not isinstance(value, str) or not ID.fullmatch(value):
        raise ValueError(where + " must match ^[a-z][a-z0-9_-]{0,31}$")


def _number(value, where, low=None, high=None):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(where + " must be a number")
    try:
        number = float(value)
    except OverflowError:
        raise ValueError(where + " is out of range") from None
    if not math.isfinite(number):
        raise ValueError(where + " must be finite")
    if (low is not None and number < low) or (high is not None and number > high):
        raise ValueError(f"{where} must be between {low} and {high}")
    return number


def _integer(value, where, low=None, high=None):
    # JSON Schema treats 24.0 as an integer, so accept integral floats here too.
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(where + " must be an integer")
    if isinstance(value, float):
        if not math.isfinite(value) or not value.is_integer():
            raise ValueError(where + " must be an integer")
        value = int(value)
    if (low is not None and value < low) or (high is not None and value > high):
        raise ValueError(f"{where} must be between {low} and {high}")
    return value


def _list(value, where):
    if not isinstance(value, list):
        raise ValueError(where + " must be a list")
    return value


LEGACY_DEPTH = 128


def _json_safe(value, where, depth=0):
    """Legacy containers are free-form but must stay JSON-safe, finite and bounded."""
    if depth > LEGACY_DEPTH:
        raise ValueError(where + " is nested too deeply")
    if value is None or isinstance(value, (str, bool)):
        return
    if isinstance(value, int):
        return
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError(where + " contains a non-finite number")
        return
    if isinstance(value, list):
        for item in value:
            _json_safe(item, where + "[]", depth + 1)
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(where + " has a non-string key")
            _json_safe(item, where + "." + key, depth + 1)
        return
    raise ValueError(where + " contains a non-JSON value")


def _enum(value, allowed, where):
    if not isinstance(value, str):
        # Never repr an arbitrary value: a deep structure would recurse while formatting.
        raise ValueError(where + " must be a string enum value")
    if value not in allowed:
        raise ValueError(f"{where} is invalid: {value!r}")
    return value


def _member(pool, value, where, kind="id"):
    if not isinstance(value, str):
        raise ValueError(where + " must be a string id")
    if value not in pool:
        raise ValueError(f"{where} references unknown {kind}: {value}")


def _entities(ir, key, allow_palette):
    items = _list(ir[key], key)
    allowed = CHARACTER if allow_palette else ENTITY
    ids = set()
    for index, item in enumerate(items):
        where = f"{key}[{index}]"
        _keys(item, allowed, {"id", "name", "description"}, where)
        _id(item["id"], where + ".id")
        if item["id"] in ids:
            raise ValueError(f"{key} has a duplicate id: {item['id']}")
        ids.add(item["id"])
        _text(item["name"], where + ".name")
        _text(item["description"], where + ".description", allow_empty=True)
        if "palette" in item:
            if not isinstance(item["palette"], str) or not HEX.fullmatch(item["palette"]):
                raise ValueError(where + ".palette must be #rrggbb")
        if "reference_asset" in item:
            _text(item["reference_asset"], where + ".reference_asset")
    return ids


def _vector3(value, where):
    values = _list(value, where)
    if len(values) != 3:
        raise ValueError(where + " must contain 3 numbers")
    for item in values:
        _number(item, where + "[]", -100000, 100000)


def _staging(shot, where, characters, props, frames):
    """Explicit staging for new documents. All ids resolve inside the shot or the document."""
    if "staging" not in shot:
        return
    staging = shot["staging"]
    sw = where + ".staging"
    _keys(staging, STAGING, set(), sw)

    staged_characters = set()
    for index, entry in enumerate(_list(staging.get("characters", []),
                                        sw + ".characters")):
        ew = f"{sw}.characters[{index}]"
        _keys(entry, STAGING_CHARACTER, {"id", "position"}, ew)
        _id(entry["id"], ew + ".id")
        _member(characters, entry["id"], ew + ".id", "character")
        if entry["id"] not in shot.get("characters", []):
            raise ValueError(ew + ".id is not in this shot's characters")
        if entry["id"] in staged_characters:
            raise ValueError(ew + ".id is staged twice")
        staged_characters.add(entry["id"])
        _vector3(entry["position"], ew + ".position")
        if "rotation" in entry:
            _vector3(entry["rotation"], ew + ".rotation")
        if "beat_id" in entry:
            _text(entry["beat_id"], ew + ".beat_id")

    staged_props = set()
    prop_entries = []
    for index, entry in enumerate(_list(staging.get("props", []), sw + ".props")):
        ew = f"{sw}.props[{index}]"
        _keys(entry, STAGING_PROP, {"id"}, ew)
        _id(entry["id"], ew + ".id")
        _member(props, entry["id"], ew + ".id", "prop")
        if entry["id"] not in shot.get("props", []):
            raise ValueError(ew + ".id is not in this shot's props")
        if entry["id"] in staged_props:
            raise ValueError(ew + ".id is staged twice")
        staged_props.add(entry["id"])
        prop_entries.append((ew, entry))
    for ew, entry in prop_entries:
        if "position" in entry:
            _vector3(entry["position"], ew + ".position")
        if "attach_to" in entry:
            _id(entry["attach_to"], ew + ".attach_to")
            target = entry["attach_to"]
            if target == entry["id"] or target not in staged_characters | staged_props:
                raise ValueError(
                    ew + ".attach_to references unknown character or prop: " + target)

    # A prop may attach to a character or another staged prop; prop chains must not cycle.
    edges = {entry["id"]: entry["attach_to"] for _, entry in prop_entries
             if "attach_to" in entry and entry["attach_to"] in staged_props}
    for start in sorted(edges):
        path = []
        node = start
        while node in edges:
            if node in path:
                cycle = path[path.index(node):] + [node]
                raise ValueError(sw + ".props attach_to cycle: " + " -> ".join(cycle))
            path.append(node)
            node = edges[node]

    for index, action in enumerate(_list(staging.get("actions", []), sw + ".actions")):
        aw = f"{sw}.actions[{index}]"
        _keys(action, ACTION, ACTION - {"beat_id"}, aw)
        _id(action["character"], aw + ".character")
        _member(characters, action["character"], aw + ".character", "character")
        if action["character"] not in shot.get("characters", []):
            raise ValueError(aw + ".character is not in this shot")
        _enum(action["action"], ACTIONS, aw + ".action")
        start = _integer(action["start"], aw + ".start")
        end = _integer(action["end"], aw + ".end")
        if not 0 <= start < end <= frames:
            raise ValueError(aw + " frame range must satisfy 0 <= start < end <= "
                             + str(frames))
        if "beat_id" in action:
            _text(action["beat_id"], aw + ".beat_id")

    if "safe_areas" in staging:
        safe = staging["safe_areas"]
        _keys(safe, SAFE_AREAS, SAFE_AREAS, sw + ".safe_areas")
        for key in sorted(SAFE_AREAS):
            _number(safe[key], sw + ".safe_areas." + key, 0, SAFE_AREA_MAX)

    if "reference_assets" in staging:
        declared = {reference["asset"] for reference in shot.get("references", [])}
        seen_assets = set()
        for index, name in enumerate(_list(staging["reference_assets"],
                                           sw + ".reference_assets")):
            rw = f"{sw}.reference_assets[{index}]"
            _text(name, rw)
            if name in seen_assets:
                raise ValueError(rw + " is listed twice")
            seen_assets.add(name)
            if name not in declared:
                raise ValueError(rw + " references unknown reference asset: " + name)


def validate(ir):
    _keys(ir, TOP, TOP - {"legacy"}, "ir")
    if ir["schema_version"] != SCHEMA_VERSION:
        raise ValueError("schema_version must be 2")
    project = ir["project"]
    _keys(project, PROJECT, {"id", "title", "fps"}, "project")
    if not isinstance(project["id"], str) or not PROJECT_ID.fullmatch(project["id"]):
        raise ValueError("project.id has an invalid format")
    _text(project["title"], "project.title")
    _integer(project["fps"], "project.fps", 12, 60)
    if "creative_direction" in project:
        _text(project["creative_direction"], "project.creative_direction", allow_empty=True)
    if "legacy" in ir:
        if not isinstance(ir["legacy"], dict):
            raise ValueError("legacy must be an object")
        _json_safe(ir["legacy"], "legacy")

    characters = _entities(ir, "characters", allow_palette=True)
    locations = _entities(ir, "locations", allow_palette=False)
    props = _entities(ir, "props", allow_palette=False)
    known = set()
    for group in (characters, locations, props):
        overlap = known & group
        if overlap:
            raise ValueError("entity ids must be globally unique: " + ", ".join(sorted(overlap)))
        known |= group

    shots = _list(ir["shots"], "shots")
    if not shots:
        raise ValueError("shots must be a non-empty list")
    seen = set()
    fps = project["fps"]
    for index, shot in enumerate(shots):
        where = f"shots[{index}]"
        _keys(shot, SHOT, {"id", "duration_seconds", "location", "camera"}, where)
        _id(shot["id"], where + ".id")
        folded = shot["id"].casefold()
        if folded in seen:
            raise ValueError("duplicate shot id: " + shot["id"])
        seen.add(folded)
        if "legacy_id" in shot:
            _text(shot["legacy_id"], where + ".legacy_id")
        if "legacy_fields" in shot:
            if not isinstance(shot["legacy_fields"], dict):
                raise ValueError(where + ".legacy_fields must be an object")
            _json_safe(shot["legacy_fields"], where + ".legacy_fields")
        duration = _number(shot["duration_seconds"], where + ".duration_seconds", 4, 30)
        frames = int(duration * fps)
        _member(locations, shot["location"], where + ".location")

        cast = set()
        for key, pool in (("characters", characters), ("props", props)):
            values = _list(shot.get(key, []), f"{where}.{key}") if key in shot else []
            seen_cast = set()
            for value in values:
                _id(value, f"{where}.{key}[]")
                if value in seen_cast:
                    raise ValueError(f"{where}.{key} lists a duplicate")
                seen_cast.add(value)
                _member(pool, value, f"{where}.{key}")
                cast.add(value)

        for key in ("prompt", "action_text", "sound", "dialogue"):
            if key in shot:
                _text(shot[key], where + "." + key, allow_empty=True)
        if "palette" in shot:
            _keys(shot["palette"], {"ground", "subject", "accent"},
                  {"ground", "subject", "accent"}, where + ".palette")
            for key, value in shot["palette"].items():
                if not isinstance(value, str) or not HEX.fullmatch(value):
                    raise ValueError(f"{where}.palette.{key} must be #rrggbb")

        if "lighting" in shot:
            _text(shot["lighting"], where + ".lighting", allow_empty=True)
        camera = shot["camera"]
        _keys(camera, CAMERA, {"path"}, where + ".camera")
        _enum(camera["path"], CAMERA_PATHS, where + ".camera.path")
        if "detail" in camera:
            _text(camera["detail"], where + ".camera.detail", allow_empty=True)
        if "lens_mm" in camera:
            _number(camera["lens_mm"], where + ".camera.lens_mm",
                    LENS_MM_MIN, LENS_MM_MAX)
        if "target" in camera:
            _id(camera["target"], where + ".camera.target")
            _member(cast | {shot["location"]}, camera["target"],
                    where + ".camera.target", "entity in this shot")
        keyframes = _list(camera.get("keyframes", []), where + ".camera.keyframes")
        for kf_index, keyframe in enumerate(keyframes):
            kw = f"{where}.camera.keyframes[{kf_index}]"
            _keys(keyframe, CAMERA_KEYFRAME, {"frame"}, kw)
            _integer(keyframe["frame"], kw + ".frame", 0, frames)
            if "position" in keyframe:
                _vector3(keyframe["position"], kw + ".position")
            if "target" in keyframe:
                _member(cast | {shot["location"]}, keyframe["target"],
                        kw + ".target", "entity in this shot")

        for action_index, action in enumerate(_list(shot.get("actions", []),
                                                   where + ".actions")):
            aw = f"{where}.actions[{action_index}]"
            _keys(action, ACTION, ACTION - {"beat_id"}, aw)
            _id(action["character"], aw + ".character")
            if action["character"] not in shot.get("characters", []):
                raise ValueError(aw + ".character is not in this shot")
            _enum(action["action"], ACTIONS, aw + ".action")
            if "beat_id" in action:
                _text(action["beat_id"], aw + ".beat_id")
            start = _integer(action["start"], aw + ".start")
            end = _integer(action["end"], aw + ".end")
            if not 0 <= start < end <= frames:
                raise ValueError(aw + " frame range must satisfy 0 <= start < end <= " + str(frames))

        for t_index, transform in enumerate(_list(shot.get("transforms", []),
                                                  where + ".transforms")):
            tw = f"{where}.transforms[{t_index}]"
            _keys(transform, TRANSFORM, {"entity", "frame"}, tw)
            _member(cast, transform["entity"], tw + ".entity", "entity in this shot")
            _integer(transform["frame"], tw + ".frame", 0, frames)
            if "position" not in transform and "rotation" not in transform:
                raise ValueError(tw + " needs position or rotation")
            for key in ("position", "rotation"):
                if key in transform:
                    _vector3(transform[key], tw + "." + key)

        _enum(shot.get("transition", "cut"), TRANSITIONS, where + ".transition")
        for cue_index, cue in enumerate(_list(shot.get("audio", []), where + ".audio")):
            cw = f"{where}.audio[{cue_index}]"
            _keys(cue, AUDIO, {"kind"}, cw)
            _enum(cue["kind"], AUDIO_KINDS, cw + ".kind")
            if "text" in cue:
                _text(cue["text"], cw + ".text", allow_empty=True)
            if "asset" in cue:
                _text(cue["asset"], cw + ".asset")
            if "start_seconds" in cue:
                _number(cue["start_seconds"], cw + ".start_seconds", 0, duration)
            if cue["kind"] == "narration":
                _text(cue.get("text"), cw + ".text")
            else:
                _text(cue.get("asset"), cw + ".asset")
        for negative in _list(shot.get("negative", []), where + ".negative"):
            _text(negative, where + ".negative[]", allow_empty=True)
        for ref_index, reference in enumerate(_list(shot.get("references", []),
                                                    where + ".references")):
            rw = f"{where}.references[{ref_index}]"
            _keys(reference, REFERENCE, {"asset", "role"}, rw)
            _text(reference["asset"], rw + ".asset")
            _enum(reference["role"], REFERENCE_ROLES, rw + ".role")
            if "legacy_role" in reference:
                _text(reference["legacy_role"], rw + ".legacy_role", allow_empty=True)
            if "entity" in reference:
                pool = {"character": characters, "location": locations, "prop": props}[
                    reference["role"]]
                _member(pool, reference["entity"], rw + ".entity", reference["role"])
            if "name" in reference:
                _text(reference["name"], rw + ".name", allow_empty=True)
            if "kind" in reference:
                _enum(reference["kind"], REFERENCE_KINDS, rw + ".kind")
            if "url" in reference:
                _text(reference["url"], rw + ".url", allow_empty=True)
        _staging(shot, where, characters, props, frames)
        if "asset_scene" in shot:
            validate_asset_scene(shot["asset_scene"], where + ".asset_scene")
    return ir


def load(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf8"),
                          parse_constant=_reject_constant)
    except RecursionError:
        raise ValueError("JSON nesting is too deep") from None
    return validate(data)


# ---------------------------------------------------------------- planning


def plan_ir(ir, model, card_frames=48):
    """Offline plan for a v2 IR. Costs are quoted only; nothing is reserved or submitted."""
    import provider_caps

    validate(ir)
    fps = ir["project"]["fps"]
    shots = []
    total_frames = card_frames * 2
    total_usd = 0.0
    total_credits = 0.0
    for index, shot in enumerate(ir["shots"], start=1):
        duration = float(shot["duration_seconds"])
        frames = int(duration * fps)
        quote = provider_caps.quote(model, duration, duration, for_spend=False)
        total_frames += frames
        total_usd += quote["base_usd"]
        total_credits += quote["credits"]
        shots.append({
            "ordinal": index,
            "id": shot["id"],
            "duration_seconds": duration,
            "frames": frames,
            "credits": quote["credits"],
            "base_usd": quote["base_usd"],
        })
    return {
        "project": ir["project"]["id"],
        "fps": fps,
        "shots": shots,
        "card_frames": card_frames,
        "total_frames": total_frames,
        "total_seconds": round(total_frames / fps, 3),
        "kie_credits": round(total_credits, 4),
        "kie_usd": round(total_usd, 4),
        "variable_duration": len({shot["duration_seconds"] for shot in shots}) > 1,
        "render_supported": False,
    }


# ---------------------------------------------------------------- v1 compatibility


def _project_id(value):
    slug = re.sub(r"[^a-z0-9-]+", "-", str(value).lower()).strip("-")
    if not slug:
        slug = "series"
    if not slug[0].isalnum():
        slug = "series-" + slug
    if len(slug) < 2:
        slug = "series-" + slug
    return slug[:64]


def _shot_id(value, ordinal):
    slug = re.sub(r"[^a-z0-9_-]+", "-", str(value).lower()).strip("-")
    if not slug or not slug[0].isalpha():
        slug = f"shot-{ordinal}"
    return slug[:32]


def _unique_id(base, used):
    candidate = base
    suffix = 2
    while candidate in used:
        tail = f"-{suffix}"
        candidate = base[:32 - len(tail)] + tail
        suffix += 1
    used.add(candidate)
    return candidate


def _v1_check(series):
    """Structural check of a v1 series before any indexing or copying."""
    if not isinstance(series, dict):
        raise ValueError("series must be an object")
    # Depth/finiteness first: str() on an over-deep value would raise RecursionError.
    for key, value in series.items():
        if not isinstance(key, str):
            raise ValueError("series has a non-string key")
        if key == "segments" and isinstance(value, list):
            for index, segment in enumerate(value):
                _json_safe(segment, f"series.segments[{index}]")
        else:
            _json_safe(value, "series." + key)
    for key in ("series_id", "run_id", "title"):
        # The v1 validator tests str(value).strip(), so non-string scalars are accepted.
        if not str(series.get(key, "")).strip():
            raise ValueError("series." + key + " is required")
    _integer(series.get("fps"), "series.fps", 12, 60)
    _number(series.get("segment_seconds"), "series.segment_seconds", 0.1)
    segments = _list(series.get("segments"), "series.segments")
    if not segments:
        raise ValueError("series.segments must not be empty")
    for index, segment in enumerate(segments):
        where = f"series.segments[{index}]"
        if not isinstance(segment, dict):
            raise ValueError(where + " must be an object")
        _text(segment.get("shot_id"), where + ".shot_id")
        if "duration_seconds" in segment:
            raise ValueError(where + ".duration_seconds is not a v1 field")
        _enum(segment.get("camera_move"), CAMERA_PATHS, where + ".camera_move")
        _text(segment.get("narration"), where + ".narration", allow_empty=True)
        # v1 validates only these prose fields; sound/dialogue are never type-checked.
        for key in ("prompt", "action", "camera_detail", "negative_prompt"):
            if key in segment and segment[key] is not None:
                _text(segment[key], f"{where}.{key}", allow_empty=True)
        if "palette" in segment:
            palette = segment["palette"]
            if not isinstance(palette, dict):
                raise ValueError(where + ".palette must be an object")
            for key, value in palette.items():
                if not isinstance(value, str) or not HEX.fullmatch(value):
                    raise ValueError(f"{where}.palette.{key} must be #rrggbb")
        if "references" in segment and segment["references"] is not None:
            references = _list(segment["references"], where + ".references")
            for ref_index, reference in enumerate(references):
                rw = f"{where}.references[{ref_index}]"
                if not isinstance(reference, dict):
                    raise ValueError(rw + " must be an object")
                if not str(reference.get("name", "")).strip():
                    raise ValueError(rw + ".name is required")
                if not str(reference.get("role", "")).strip():
                    raise ValueError(rw + ".role is required")
                if "kind" in reference:
                    _enum(reference["kind"], REFERENCE_KINDS, rw + ".kind")


def _binding_role(role):
    text = str(role).lower()
    if "char" in text:
        return "character"
    if any(word in text for word in ("loc", "set", "env", "place")):
        return "location"
    return "prop"


def series_v1_to_v2(series):
    """Lossless v1 series -> IR v2. Every v1 field is preserved in `legacy` containers."""
    _v1_check(series)
    fps = series["fps"]
    characters = [{"id": "subject", "name": "Subject",
                   "description": "legacy capsule subject"}]
    locations = [{"id": "scene", "name": "Scene", "description": "legacy blockout scene"}]
    shots = []
    used_ids = set()
    for ordinal, segment in enumerate(series["segments"], start=1):
        references = []
        for reference in segment.get("references") or []:
            kind = reference.get("kind", "image")
            references.append({
                "asset": str(reference.get("url") or reference.get("name") or "legacy-asset"),
                "role": _binding_role(reference.get("role")),
                "legacy_role": str(reference.get("role", "")),
                "name": str(reference.get("name", "")),
                "kind": kind if kind in {"image", "video", "audio"} else "image",
                "url": str(reference.get("url", "")),
            })
        shot = {
            "id": _unique_id(_shot_id(segment["shot_id"], ordinal), used_ids),
            "legacy_id": segment["shot_id"],
            "legacy_fields": copy.deepcopy(segment),
            "duration_seconds": series["segment_seconds"],
            "location": "scene",
            "characters": ["subject"],
            "camera": {"path": segment["camera_move"]},
            "audio": ([{"kind": "narration", "text": segment["narration"]}]
                      if segment.get("narration") else []),
            "references": references,
        }
        for legacy_key, v2_key in (("prompt", "prompt"), ("action", "action_text")):
            if segment.get(legacy_key) is not None:
                shot[v2_key] = segment[legacy_key]
        # v1 does not type-check sound/dialogue; map them only when they are strings.
        for key in ("sound", "dialogue"):
            if isinstance(segment.get(key), str):
                shot[key] = segment[key]
        if segment.get("camera_detail") is not None:
            shot["camera"]["detail"] = segment["camera_detail"]
        if segment.get("negative_prompt") is not None:
            shot["negative"] = [segment["negative_prompt"]]
        if isinstance(segment.get("palette"), dict):
            shot["palette"] = {key: segment["palette"][key]
                               for key in ("ground", "subject", "accent")
                               if key in segment["palette"]}
        shots.append(shot)

    ir = {
        "schema_version": SCHEMA_VERSION,
        "legacy": {"series_config": {key: copy.deepcopy(value)
                                     for key, value in series.items() if key != "segments"}},
        "project": {"id": _project_id(series["series_id"]),
                    "title": str(series["title"]), "fps": fps},
        "characters": characters,
        "locations": locations,
        "props": [],
        "shots": shots,
    }
    return validate(ir)


def ir_v2_to_series(ir):
    """IR v2 built by series_v1_to_v2 -> the exact original series."""
    validate(ir)
    config = (ir.get("legacy") or {}).get("series_config")
    if not isinstance(config, dict):
        raise ValueError("IR has no legacy.series_config; cannot rebuild a v1 series")
    segments = []
    for shot in ir["shots"]:
        legacy = shot.get("legacy_fields")
        if not isinstance(legacy, dict):
            raise ValueError("IR shot has no legacy_fields; cannot rebuild a v1 series")
        segments.append(copy.deepcopy(legacy))
    series = copy.deepcopy(config)
    series["segments"] = segments
    _v1_check(series)
    # The v1 pipeline contract (fps 24, 480x854, 15 s segments, model, voice) lives in
    # long_pipeline; import lazily so this module stays dependency-free at import time.
    from long_pipeline import validate_series
    # (1, 32) is the short-pipeline contract; the 32-shot entry point keeps its own exact check.
    validate_series(series, dry_run=True, check_music=False, segments_range=(1, 32))
    music = series.get("music")
    if music is not None:
        if not isinstance(music, str):
            raise ValueError("series.music must be a local file path")
        try:
            resolved = Path(music).expanduser()
            is_dir = resolved.is_dir()
        except (RuntimeError, OSError):
            raise ValueError("series.music must be a local file path") from None
        if (not music.strip() or "\x00" in music
                or "://" in music or music[:1] in ("\\", "/")
                or music in (".", "..")
                or is_dir):
            raise ValueError("series.music must be a local file path")
    return series
