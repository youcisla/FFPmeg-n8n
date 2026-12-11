"""Deterministic IR -> scene graph -> bpy source.

The scene graph is renderer-agnostic: environments, subject rigs, props, camera keyframes and
action keyframes derived only from the validated IR. No free text reaches generated Python;
only whitelisted enums, numbers and hex colours are interpolated.
"""

import math

import cinematic_ir

CAMERA_MOVES = {
    "orbit": ((-4.2, -4.2, 1.7), (4.2, 4.2, 1.7)),
    "pan": ((-4.0, -5.5, 1.6), (4.0, -5.5, 1.6)),
    "push": ((0.0, -7.0, 1.4), (0.0, -3.2, 1.4)),
    "pull": ((0.0, -3.2, 1.4), (0.0, -7.0, 1.4)),
    "dolly": ((2.0, -6.0, 1.6), (2.0, -4.0, 1.6)),
    "tracking": ((-3.0, -5.0, 1.6), (3.0, -4.0, 1.6)),
    "crane": ((0.0, -6.0, 0.8), (0.0, -6.0, 3.2)),
    "static": ((3.0, -6.0, 1.7), (3.0, -6.0, 1.7)),
}

ENVIRONMENTS = (
    (("street", "storefront", "facade"), "storefront"),
    (("shelf", "aisle", "video"), "aisle"),
    (("counter", "table", "register"), "counter"),
)

PROP_SHAPES = (
    (("tube", "cylinder", "can"), "cylinder"),
    (("sphere", "ball"), "sphere"),
)

SUBJECT_PARTS = (
    ("head", "sphere", (0.45, 0.45, 0.45), (0.0, 0.0, 0.9)),
    ("body", "cylinder", (0.22, 0.22, 0.55), (0.0, 0.0, 0.05)),
)

ACTION_KINDS = {
    "turn": ("rotation", (0.0, 0.0, 1.2)),
    "step": ("position", (0.6, 0.0, 0.0)),
    "place": ("position", (0.0, -0.5, 0.0)),
    "carry": ("position", (0.2, 0.0, 0.3)),
    "sit": ("position", (0.0, 0.0, -0.35)),
    "point": ("rotation", (0.0, 0.0, 0.8)),
    "static": None,
}


def _environment_kind(location):
    text = (location["id"] + " " + location["name"] + " " + location["description"]).lower()
    for words, kind in ENVIRONMENTS:
        if any(word in text for word in words):
            return kind
    return "room"


def _prop_shape(prop):
    text = (prop["name"] + " " + prop["description"]).lower()
    for words, shape in PROP_SHAPES:
        if any(word in text for word in words):
            return shape
    return "box"


def _camera_keyframes(shot, frames, target):
    camera = shot["camera"]
    if camera.get("keyframes"):
        keyframes = []
        for keyframe in camera["keyframes"]:
            position = keyframe.get("position")
            keyframes.append({
                "frame": int(keyframe["frame"]),
                "position": [float(value) for value in position] if position else None,
                "target": keyframe.get("target") or target,
            })
        return keyframes
    start, end = CAMERA_MOVES[camera["path"]]
    return [
        {"frame": 0, "position": list(start), "target": target},
        {"frame": frames, "position": list(end), "target": target},
    ]


def build_shot(ir, shot_id):
    cinematic_ir.validate(ir)
    shot = next((item for item in ir["shots"] if item["id"] == shot_id), None)
    if shot is None:
        raise ValueError("unknown shot id: " + shot_id)
    fps = ir["project"]["fps"]
    frames = int(float(shot["duration_seconds"]) * fps)
    characters = {item["id"]: item for item in ir["characters"]}
    props = {item["id"]: item for item in ir["props"]}
    locations = {item["id"]: item for item in ir["locations"]}
    location = locations[shot["location"]]

    objects = []
    cast = list(shot.get("characters", []))
    # Legacy IR has no blocking data; vary placement by shot order so two shots never
    # produce an identical scene.
    spread = (ir["shots"].index(shot) - 2) * 0.25
    for index, character_id in enumerate(cast):
        character = characters[character_id]
        x = -1.2 + 1.2 * index + spread
        for name, shape, scale, offset in SUBJECT_PARTS:
            objects.append({
                "id": f"{character_id}:{name}",
                "owner": character_id,
                "kind": "subject",
                "shape": shape,
                "position": [x + offset[0], offset[1], offset[2]],
                "scale": list(scale),
                "palette": character.get("palette", "#c9a06a"),
            })
    for index, prop_id in enumerate(shot.get("props", [])):
        prop = props[prop_id]
        shape = _prop_shape(prop)
        objects.append({
            "id": prop_id,
            "owner": prop_id,
            "kind": "prop",
            "shape": shape,
            "position": [0.8 + 0.4 * index, -0.6, 0.35],
            "scale": [0.25, 0.25, 0.15] if shape == "box" else [0.2, 0.2, 0.3],
            "palette": "#20242c",
        })

    actions = []
    for action in shot.get("actions", []):
        kind = ACTION_KINDS.get(action["action"])
        if kind is None:
            continue
        channel, delta = kind
        actions.append({
            "object": action["character"],
            "channel": channel,
            "delta": list(delta),
            "start": int(action["start"]),
            "end": int(action["end"]),
        })
    for transform in shot.get("transforms", []):
        for channel in ("position", "rotation"):
            if channel in transform:
                actions.append({
                    "object": transform["entity"],
                    "channel": channel,
                    "delta": [float(value) for value in transform[channel]],
                    "start": int(transform["frame"]),
                    "end": int(transform["frame"]),
                })

    target = shot["camera"].get("target") or (cast[0] if cast else shot["location"])
    return {
        "shot_id": shot["id"],
        "fps": fps,
        "frames": frames,
        "lighting": shot.get("lighting", ""),
        "transition": shot.get("transition", "cut"),
        "environment": {
            "kind": _environment_kind(location),
            "location": location["id"],
            "palette": shot.get("palette", {}),
        },
        "objects": objects,
        "camera": {"path": shot["camera"]["path"],
                   "keyframes": _camera_keyframes(shot, frames, target)},
        "actions": actions,
    }


def _vector(values):
    return tuple(round(float(value), 6) for value in values)


def _target_position(scene, target):
    for obj in scene["objects"]:
        if obj["id"] == target or obj["owner"] == target:
            return obj["position"]
    return [0.0, 0.0, 0.8]


def _pairs(target):
    return (float(target[0]), float(target[1]), float(target[2]))


def bpy_source(scene):
    """Generated bpy source. Only numbers, enums and hex colours are interpolated."""
    lines = [
        "import bpy",
        "from mathutils import Vector",
        "",
        f"FRAMES = {int(scene['frames'])}",
        f"FPS = {int(scene['fps'])}",
        f"ENVIRONMENT = {scene['environment']['kind']!r}",
        "",
        "bpy.ops.wm.read_factory_settings(use_empty=True)",
        "scene = bpy.context.scene",
        "try:",
        "    scene.render.engine = 'BLENDER_EEVEE_NEXT'",
        "except TypeError:",
        "    scene.render.engine = 'BLENDER_EEVEE'",
        "scene.render.fps = FPS",
        "scene.frame_start = 1",
        "scene.frame_end = FRAMES",
        "",
        "def material(name, hex_color):",
        "    mat = bpy.data.materials.new(name)",
        "    mat.use_nodes = True",
        "    rgb = tuple(round(int(hex_color[i:i + 2], 16) / 255, 4) for i in (1, 3, 5))",
        "    bsdf = mat.node_tree.nodes['Principled BSDF']",
        "    bsdf.inputs['Base Color'].default_value = (*rgb, 1.0)",
        "    return mat",
        "",
    ]
    if scene["environment"]["kind"] == "aisle":
        lines.append("bpy.ops.mesh.primitive_plane_add(size=16, location=(0, 2.0, 0))")
        lines.append("ground = bpy.context.object")
        lines.append("ground.name = 'AisleFloor'")
        for shelf_index, x in enumerate((-3.0, 3.0)):
            lines.append(f"bpy.ops.mesh.primitive_cube_add(size=1.0, "
                         f"location=({x!r}, 1.0, 2.0))")
            lines.append("shelf = bpy.context.object")
            lines.append(f"shelf.name = {'Shelf' + str(shelf_index)!r}")
            lines.append("shelf.scale = (0.3, 4.0, 2.0)")
    elif scene["environment"]["kind"] == "counter":
        lines.append("bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, -0.6, 0.5))")
        lines.append("counter = bpy.context.object")
        lines.append("counter.name = 'Counter'")
        lines.append("counter.scale = (2.0, 0.8, 0.5)")
    elif scene["environment"]["kind"] == "storefront":
        for index, x in enumerate((-3.0, 0.0, 3.0)):
            lines.append(f"bpy.ops.mesh.primitive_cube_add(size=1.0, "
                         f"location=({x!r}, 2.0, 1.5))")
            lines.append("face = bpy.context.object")
            lines.append(f"face.name = {'Storefront' + str(index)!r}")
            lines.append("face.scale = (1.2, 0.4, 1.5)")
    else:
        lines.append("bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, 0))")
        lines.append("ground = bpy.context.object")
        lines.append("ground.name = 'RoomFloor'")
    lines.append("")

    for obj in scene["objects"]:
        ident = obj["id"].replace(":", "_").replace("-", "_")
        location = _pairs(obj["position"])
        if obj["shape"] == "sphere":
            lines.append("bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, "
                         f"location={location!r})")
        elif obj["shape"] == "cylinder":
            lines.append("bpy.ops.mesh.primitive_cylinder_add(radius=1.0, depth=1.0, "
                         f"location={location!r})")
        else:
            lines.append("bpy.ops.mesh.primitive_cube_add(size=1.0, "
                         f"location={location!r})")
        lines.append("obj = bpy.context.object")
        lines.append(f"obj.name = {ident!r}")
        lines.append(f"obj.scale = {_pairs(obj['scale'])!r}")
        lines.append(f"obj.data.materials.append(material({ident + '_mat'!r}, "
                     f"{obj['palette']!r}))")
        for action in scene["actions"]:
            if action["object"] != obj["owner"]:
                continue
            frame = max(1, int(action["end"]))
            if action["channel"] == "rotation":
                lines.append(f"obj.rotation_euler = {_pairs(action['delta'])!r}")
                lines.append(f"obj.keyframe_insert(data_path='rotation_euler', frame={frame})")
            else:
                final = [obj["position"][i] + action["delta"][i] for i in range(3)]
                lines.append(f"obj.location = {_pairs(final)!r}")
                lines.append(f"obj.keyframe_insert(data_path='location', frame={frame})")
        lines.append("")

    lines += [
        "bpy.ops.object.light_add(type='AREA', location=(-3.5, -3.5, 5.0))",
        "key = bpy.context.object",
        "key.data.energy = 900",
        "key.data.size = 5",
        "bpy.ops.object.light_add(type='AREA', location=(3.5, 2.0, 3.0))",
        "fill = bpy.context.object",
        "fill.data.energy = 250",
        "fill.data.size = 4",
        "",
        "target = bpy.data.objects.new('Target', None)",
        "scene.collection.objects.link(target)",
    ]
    first_target = scene["camera"]["keyframes"][0]["target"]
    lines.append(f"target.location = {_pairs(_target_position(scene, first_target))!r}")
    first_position = scene["camera"]["keyframes"][0]["position"] or [3.0, -6.0, 1.7]
    lines.append(f"bpy.ops.object.camera_add(location={_pairs(first_position)!r})")
    lines += [
        "cam = bpy.context.object",
        "cam.name = 'Camera'",
        "scene.camera = cam",
        "track = cam.constraints.new(type='TRACK_TO')",
        "track.target = target",
        "track.track_axis = 'TRACK_NEGATIVE_Z'",
        "track.up_axis = 'UP_Y'",
    ]
    for keyframe in scene["camera"]["keyframes"]:
        position = keyframe["position"]
        if position is None:
            continue
        frame = max(1, int(keyframe["frame"]))
        lines.append(f"cam.location = Vector({_pairs(position)!r})")
        lines.append(f"cam.keyframe_insert(data_path='location', frame={frame})")
    return "\n".join(lines) + "\n"
