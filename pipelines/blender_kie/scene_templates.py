"""Reusable procedural scene templates and a stable asset registry (IMP-D3).

The registry in ``scene_templates.json`` is consumed as data: it names characters and props,
declares environment geometry hints, palettes, prop slots and camera motivations. Template
choice is always explicit; no shot text ever selects a template or changes geometry.

``build_from_template`` returns the same scene-graph keys as ``scene_builder.build_shot``:
``shot_id``, ``fps``, ``frames``, ``environment``, ``objects``, ``camera`` and ``actions``.
Only validated strings, enums and finite numbers are emitted, so nothing free-form can reach
generated Python.
"""

import json
import math
import re
from pathlib import Path

import scene_builder

REGISTRY_PATH = Path(__file__).with_name("scene_templates.json")
SCHEMA_VERSION = 1
TOP_KEYS = {"schema_version", "characters", "props", "templates"}
SHAPES = {"box", "sphere", "cylinder"}
ENVIRONMENT_KINDS = {"aisle", "counter", "storefront", "room"}
HEX = re.compile(r"^#[0-9a-fA-F]{6}$")
OVERRIDE_KEYS = {"shot_id", "fps", "frames", "prompt", "staging"}
STAGING_KEYS = {"characters", "props", "actions", "safe_areas", "reference_assets"}
# Attached props sit this far from their target; the only placement rule the hook adds.
CARRY_OFFSET = (0.0, -0.2, 0.9)


def _unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate registry key: " + key)
        result[key] = value
    return result


def _vector3(value, where):
    if not isinstance(value, (list, tuple)) or len(value) != 3:
        raise ValueError(where + " must be a list of 3 numbers")
    result = []
    for item in value:
        if isinstance(item, bool) or not isinstance(item, (int, float)):
            raise ValueError(where + " must contain only numbers")
        number = float(item)
        if not math.isfinite(number):
            raise ValueError(where + " must contain only finite numbers")
        result.append(number)
    return result


def _integer(value, where):
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(where + " must be an integer")
    return value


def _validate_entities(entries, kind, required):
    if not isinstance(entries, dict) or not entries:
        raise ValueError("registry " + kind + "s must be a non-empty object")
    aliases = set()
    for ident, entry in entries.items():
        if not isinstance(entry, dict):
            raise ValueError(kind + " " + ident + " must be an object")
        for field in required:
            if field not in entry:
                raise ValueError(kind + " " + ident + " is missing " + field)
        if not isinstance(entry["palette"], str) or not HEX.fullmatch(entry["palette"]):
            raise ValueError(kind + " " + ident + ".palette must be #rrggbb")
        if "shape" in required and entry["shape"] not in SHAPES:
            raise ValueError(kind + " " + ident + ".shape must be one of " + ", ".join(sorted(SHAPES)))
        if "scale" in required:
            _vector3(entry["scale"], kind + " " + ident + ".scale")
        names = entry.get("aliases")
        if not isinstance(names, list) or not names:
            raise ValueError(kind + " " + ident + ".aliases must be a non-empty list")
        for alias in names:
            if not isinstance(alias, str) or not alias:
                raise ValueError(kind + " " + ident + ".aliases must contain non-empty strings")
            if alias in aliases:
                raise ValueError("duplicate " + kind + " alias: " + alias)
            aliases.add(alias)


def _validate_registry(registry):
    if not isinstance(registry, dict) or set(registry) != TOP_KEYS:
        raise ValueError("registry must have exactly: " + ", ".join(sorted(TOP_KEYS)))
    if registry["schema_version"] != SCHEMA_VERSION:
        raise ValueError("registry schema_version must be " + str(SCHEMA_VERSION))
    characters = registry["characters"]
    props = registry["props"]
    templates = registry["templates"]
    _validate_entities(characters, "character", {"palette"})
    _validate_entities(props, "prop", {"shape", "scale", "palette"})
    if not isinstance(templates, dict) or not templates:
        raise ValueError("registry templates must be a non-empty object")
    seen_aliases = set()
    for name, template in templates.items():
        if not isinstance(template, dict):
            raise ValueError("template " + name + " must be an object")
        names = template.get("aliases")
        if not isinstance(names, list) or not names:
            raise ValueError("template " + name + ".aliases must be a non-empty list")
        for alias in names:
            if not isinstance(alias, str) or not alias:
                raise ValueError("template " + name + ".aliases must contain non-empty strings")
            if alias in seen_aliases or alias in templates:
                raise ValueError("duplicate template alias or id: " + alias)
            seen_aliases.add(alias)
        fps = _integer(template.get("fps"), "template " + name + ".fps")
        frames = _integer(template.get("frames"), "template " + name + ".frames")
        if fps <= 0 or frames <= 0:
            raise ValueError("template " + name + " fps and frames must be positive")
        environment = template.get("environment")
        if not isinstance(environment, dict):
            raise ValueError("template " + name + ".environment must be an object")
        if environment.get("kind") not in ENVIRONMENT_KINDS:
            raise ValueError("template " + name + " has unknown environment kind: "
                             + repr(environment.get("kind")))
        if not isinstance(environment.get("location"), str) or not environment["location"]:
            raise ValueError("template " + name + ".environment.location must be a string")
        palette = environment.get("palette")
        if not isinstance(palette, dict) or set(palette) != {"ground", "subject", "accent"}:
            raise ValueError("template " + name
                             + ".environment.palette must have ground, subject and accent")
        for key, colour in palette.items():
            if not isinstance(colour, str) or not HEX.fullmatch(colour):
                raise ValueError("template " + name + ".environment.palette." + key
                                 + " must be #rrggbb")
        geometry = environment.get("geometry")
        if not isinstance(geometry, list):
            raise ValueError("template " + name + ".environment.geometry must be a list")
        for index, item in enumerate(geometry):
            if not isinstance(item, dict) or item.get("shape") not in SHAPES:
                raise ValueError("template " + name + ".environment.geometry[" + str(index)
                                 + "].shape is unknown")
            _vector3(item.get("position"), "template " + name + ".geometry[" + str(index)
                     + "].position")
            _vector3(item.get("scale"), "template " + name + ".geometry[" + str(index)
                     + "].scale")
        camera = template.get("camera")
        if not isinstance(camera, dict) or camera.get("path") not in scene_builder.CAMERA_MOVES:
            raise ValueError("template " + name + " has unknown camera path: "
                             + repr(camera.get("path") if isinstance(camera, dict) else camera))
        if not isinstance(camera.get("motivations"), list) or not camera["motivations"]:
            raise ValueError("template " + name + ".camera.motivations must be a non-empty list")
        character_slots = template.get("character_slots")
        prop_slots = template.get("prop_slots")
        if not isinstance(character_slots, list) or not isinstance(prop_slots, list):
            raise ValueError("template " + name + " needs character_slots and prop_slots lists")
        slot_ids = []
        for slot in character_slots:
            ident = slot.get("id") if isinstance(slot, dict) else None
            if ident not in characters:
                raise ValueError("template " + name + " has unknown character slot: " + repr(ident))
            _vector3(slot.get("position"), "template " + name + " character slot " + ident)
            slot_ids.append(ident)
        for slot in prop_slots:
            ident = slot.get("id") if isinstance(slot, dict) else None
            if not isinstance(ident, str) or not ident:
                raise ValueError("template " + name + " prop slot needs an id")
            if slot.get("prop") not in props:
                raise ValueError("template " + name + " prop slot " + ident
                                 + " has unknown prop: " + repr(slot.get("prop")))
            _vector3(slot.get("position"), "template " + name + " prop slot " + ident)
            if "scale" in slot:
                _vector3(slot["scale"], "template " + name + " prop slot " + ident + ".scale")
            slot_ids.append(ident)
        if len(slot_ids) != len(set(slot_ids)):
            raise ValueError("template " + name + " has duplicate slot ids")
        target = camera.get("target")
        if target is not None and target not in slot_ids:
            raise ValueError("template " + name + " camera target is unknown: " + repr(target))


def load_registry():
    """Read and validate the registry. Returns a fresh dict on every call."""
    try:
        text = REGISTRY_PATH.read_text(encoding="utf8")
    except OSError as error:
        raise ValueError("cannot read scene template registry: " + str(REGISTRY_PATH)) from error
    try:
        registry = json.loads(text, object_pairs_hook=_unique_pairs)
    except json.JSONDecodeError as error:
        raise ValueError("scene template registry is not valid JSON: " + error.msg) from error
    _validate_registry(registry)
    return registry


def registry_ids():
    """Stable, sorted ids for every registry group."""
    registry = load_registry()
    return {
        "characters": sorted(registry["characters"]),
        "props": sorted(registry["props"]),
        "templates": sorted(registry["templates"]),
    }


def _find_template(registry, template_id):
    templates = registry["templates"]
    if template_id in templates:
        return template_id, templates[template_id]
    for name in templates:
        if template_id in templates[name]["aliases"]:
            return name, templates[name]
    raise ValueError("unknown scene template: " + repr(template_id))


def _alias_target(entries, requested):
    if requested in entries:
        return requested
    for ident in sorted(entries):
        if requested in entries[ident]["aliases"]:
            return ident
    return None


def _find_character_slot(registry, template, requested):
    for slot in template["character_slots"]:
        if slot["id"] == requested:
            return slot
    canonical = _alias_target(registry["characters"], requested)
    if canonical is None:
        return None
    for slot in template["character_slots"]:
        if slot["id"] == canonical:
            return slot
    return None


def _find_prop_slot(registry, template, requested, template_name):
    for slot in template["prop_slots"]:
        if slot["id"] == requested:
            return slot
    canonical = _alias_target(registry["props"], requested)
    if canonical is None:
        return None
    matches = [slot for slot in template["prop_slots"] if slot["prop"] == canonical]
    if len(matches) == 1:
        return matches[0]
    if len(matches) > 1:
        raise ValueError("ambiguous prop slot " + repr(requested) + " in template "
                         + repr(template_name) + ": "
                         + ", ".join(slot["id"] for slot in matches))
    return None


def _overrides(shot_overrides):
    if shot_overrides is None:
        return {}
    if not isinstance(shot_overrides, dict):
        raise ValueError("shot_overrides must be a dict")
    unknown = set(shot_overrides) - OVERRIDE_KEYS
    if unknown:
        raise ValueError("unknown shot override: " + sorted(unknown)[0])
    if "prompt" in shot_overrides and not isinstance(shot_overrides["prompt"], str):
        raise ValueError("shot override prompt must be a string")
    return shot_overrides


def _validate_staging_keys(staging):
    if not isinstance(staging, dict):
        raise ValueError("staging must be an object")
    unknown = set(staging) - STAGING_KEYS
    if unknown:
        raise ValueError("unknown staging key: " + sorted(unknown)[0])


def _staged_entries(staging, key):
    entries = staging.get(key, [])
    if not isinstance(entries, list):
        raise ValueError("staging." + key + " must be a list")
    return entries


def _staged_id(entry, where):
    if not isinstance(entry, dict) or "id" not in entry:
        raise ValueError(where + " entry must be an object with an id")
    ident = entry["id"]
    if not isinstance(ident, str) or not ident:
        raise ValueError(where + ".id must be a non-empty string")
    return ident


def build_from_template(template_id, shot_overrides=None):
    """Build a scene graph from an explicit template.

    ``shot_overrides`` may carry ``shot_id``, ``fps``, ``frames``, ``prompt`` and a D1
    ``staging`` block. ``prompt`` is accepted for interface parity with a shot but is never
    inspected: template selection is explicit and no keyword inference happens here.
    Staging positions and attachments override the template defaults. Only characters, props
    and actions are consumed; safe areas and reference assets are ignored.
    """
    registry = load_registry()
    name, template = _find_template(registry, template_id)
    overrides = _overrides(shot_overrides)
    staging = overrides.get("staging") or {}
    _validate_staging_keys(staging)

    shot_id = overrides.get("shot_id", name)
    if not isinstance(shot_id, str) or not shot_id:
        raise ValueError("shot_id must be a non-empty string")
    fps = _integer(overrides.get("fps", template["fps"]), "fps")
    frames = _integer(overrides.get("frames", template["frames"]), "frames")
    if fps <= 0 or frames <= 0:
        raise ValueError("fps and frames must be positive")

    staged_characters = {}
    staged_props = {}
    raw_to_slot = {}
    for entry in _staged_entries(staging, "characters"):
        requested = _staged_id(entry, "staging.characters")
        slot = _find_character_slot(registry, template, requested)
        if slot is None:
            raise ValueError("unknown character slot " + repr(requested)
                             + " in template " + repr(name))
        if slot["id"] in staged_characters:
            raise ValueError("character staged twice: " + repr(requested))
        if requested in raw_to_slot:
            raise ValueError("staging id used twice: " + repr(requested))
        staged_characters[slot["id"]] = entry
        raw_to_slot[requested] = slot["id"]
    for entry in _staged_entries(staging, "props"):
        requested = _staged_id(entry, "staging.props")
        slot = _find_prop_slot(registry, template, requested, name)
        if slot is None:
            raise ValueError("unknown prop slot " + repr(requested)
                             + " in template " + repr(name))
        if slot["id"] in staged_props:
            raise ValueError("prop staged twice: " + repr(requested))
        if requested in raw_to_slot:
            raise ValueError("staging id used twice: " + repr(requested))
        staged_props[slot["id"]] = entry
        raw_to_slot[requested] = slot["id"]

    for slot_id, entry in staged_props.items():
        if "attach_to" not in entry:
            continue
        target = entry["attach_to"]
        if not isinstance(target, str) or not target:
            raise ValueError("staging prop " + repr(entry.get("id"))
                             + ".attach_to must be a non-empty string")
        if target == entry.get("id"):
            raise ValueError("staging prop " + repr(entry.get("id")) + " cannot attach to itself")
        if target not in raw_to_slot:
            raise ValueError("staging prop " + repr(entry.get("id"))
                             + " has dangling attach_to " + repr(target))

    character_positions = {}
    for slot in template["character_slots"]:
        entry = staged_characters.get(slot["id"])
        if entry is not None and "position" in entry:
            character_positions[slot["id"]] = _vector3(
                entry["position"], "staging character " + repr(entry.get("id")) + ".position")
        else:
            character_positions[slot["id"]] = _vector3(
                slot["position"], "template " + name + " character slot " + slot["id"])

    prop_positions = {}
    for slot in template["prop_slots"]:
        entry = staged_props.get(slot["id"])
        if entry is not None and "position" in entry:
            prop_positions[slot["id"]] = _vector3(
                entry["position"], "staging prop " + repr(entry.get("id")) + ".position")
        else:
            prop_positions[slot["id"]] = _vector3(
                slot["position"], "template " + name + " prop slot " + slot["id"])

    def final_prop_position(slot_id, trail):
        entry = staged_props.get(slot_id)
        if entry is None or "attach_to" not in entry or "position" in entry:
            return prop_positions[slot_id]
        if slot_id in trail:
            raise ValueError("staging attach cycle: " + " -> ".join(trail + [slot_id]))
        target_slot = raw_to_slot[entry["attach_to"]]
        base = character_positions.get(target_slot)
        if base is None:
            base = final_prop_position(target_slot, trail + [slot_id])
        return [base[0] + CARRY_OFFSET[0], base[1] + CARRY_OFFSET[1],
                base[2] + CARRY_OFFSET[2]]

    for slot_id in prop_positions:
        prop_positions[slot_id] = final_prop_position(slot_id, [])

    objects = []
    for slot in template["character_slots"]:
        ident = slot["id"]
        base = character_positions[ident]
        palette = registry["characters"][ident]["palette"]
        for part, shape, scale, offset in scene_builder.SUBJECT_PARTS:
            objects.append({
                "id": ident + ":" + part,
                "owner": ident,
                "kind": "subject",
                "shape": shape,
                "position": [base[0] + offset[0], base[1] + offset[1], base[2] + offset[2]],
                "scale": [float(value) for value in scale],
                "palette": palette,
            })
    for slot in template["prop_slots"]:
        ident = slot["id"]
        prop = registry["props"][slot["prop"]]
        objects.append({
            "id": ident,
            "owner": ident,
            "kind": "prop",
            "shape": prop["shape"],
            "position": list(prop_positions[ident]),
            "scale": _vector3(slot.get("scale", prop["scale"]), "prop slot " + ident + ".scale"),
            "palette": prop["palette"],
        })

    target = template["camera"].get("target")
    if target is None:
        target = (template["character_slots"][0]["id"]
                  if template["character_slots"] else template["environment"]["location"])
    path = template["camera"]["path"]
    start, end = scene_builder.CAMERA_MOVES[path]
    camera = {
        "path": path,
        "keyframes": [
            {"frame": 0, "position": [float(value) for value in start], "target": target},
            {"frame": frames, "position": [float(value) for value in end], "target": target},
        ],
    }

    actions = []
    for entry in _staged_entries(staging, "actions"):
        if not isinstance(entry, dict):
            raise ValueError("staging.actions entries must be objects")
        requested = entry.get("character")
        if not isinstance(requested, str) or not requested:
            raise ValueError("staging action needs a character id")
        slot = _find_character_slot(registry, template, requested)
        if slot is None:
            raise ValueError("unknown character slot " + repr(requested) + " in staging action")
        action_name = entry.get("action")
        if action_name not in scene_builder.ACTION_KINDS:
            raise ValueError("unknown staging action " + repr(action_name))
        mapped = scene_builder.ACTION_KINDS[action_name]
        start_frame = _integer(entry.get("start"), "staging action start")
        end_frame = _integer(entry.get("end"), "staging action end")
        if not 0 <= start_frame < end_frame <= frames:
            raise ValueError("staging action frames must satisfy 0 <= start < end <= "
                             + str(frames))
        if mapped is None:
            continue
        channel, delta = mapped
        actions.append({
            "object": slot["id"],
            "channel": channel,
            "delta": [float(value) for value in delta],
            "start": start_frame,
            "end": end_frame,
        })

    # retail_aisle declares kind "room" on purpose: bpy_source then emits only its generic
    # floor, and the template's own shelf/counter objects are the single source of shelves.
    environment = {
        "kind": template["environment"]["kind"],
        "location": template["environment"]["location"],
        "palette": dict(template["environment"]["palette"]),
        "geometry": [dict(item) for item in template["environment"]["geometry"]],
    }
    return {
        "shot_id": shot_id,
        "fps": fps,
        "frames": frames,
        "lighting": "",
        "transition": "cut",
        "environment": environment,
        "objects": objects,
        "camera": camera,
        "actions": actions,
    }
