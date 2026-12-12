"""Turn a small JSON spec into a bpy script for headless cloud Blender."""

import json
import re
from urllib.parse import unquote, urlparse

CAMERA_MOVES = {"orbit", "push", "pan", "static"}
HEX = re.compile(r"^#[0-9a-fA-F]{6}$")
TEXT_FIELDS = ("shot_id", "action", "camera_detail", "sound", "dialogue", "negative_prompt")
REFERENCE_KINDS = {"image", "video", "audio"}
# KIE fetches these URLs server-side. Allow only KIE's own file CDN so a spec
# cannot turn KIE into an SSRF proxy for arbitrary hosts.
REFERENCE_HOSTS = {
    "tempfile.redpandaai.co",
    "kieai.redpandaai.co",
    "tempfile.aiquickdraw.com",
}


def _validate_reference_url(value):
    parsed = urlparse(str(value))
    if parsed.scheme != "https":
        raise ValueError("reference url must use https://")
    if parsed.username or parsed.password:
        raise ValueError("reference url must not contain credentials")
    if parsed.port not in (None, 443):
        raise ValueError("reference url must use port 443")
    path = parsed.path
    for _ in range(3):
        decoded = unquote(path)
        if decoded == path:
            break
        path = decoded
    if unquote(path) != path:
        raise ValueError("reference url path is encoded too deeply to validate")
    path = path.replace("\\", "/")
    if "%" in path:
        raise ValueError("reference url path must not contain encoded content")
    if any(part == "." or ".." in part for part in path.split("/")):
        raise ValueError("reference url must not contain path traversal")
    host = (parsed.hostname or "").rstrip(".").lower()
    if host not in REFERENCE_HOSTS:
        raise ValueError(
            "reference url must be a KIE file CDN URL; upload the asset to KIE first"
        )


def _validate_references(references):
    if references is None:
        return
    if not isinstance(references, list):
        raise ValueError("references must be a list")
    for index, reference in enumerate(references):
        if not isinstance(reference, dict):
            raise ValueError(f"references[{index}] must be an object")
        for key in ("name", "role"):
            if not str(reference.get(key, "")).strip():
                raise ValueError(f"references[{index}].{key} is required")
        kind = reference.get("kind", "image")
        if kind not in REFERENCE_KINDS:
            raise ValueError(
                f"references[{index}].kind must be one of "
                + ", ".join(sorted(REFERENCE_KINDS))
            )
        url = reference.get("url")
        if url is not None:
            _validate_reference_url(url)


def validate(spec):
    if not isinstance(spec, dict):
        raise ValueError("spec must be an object")
    prompt = spec.get("prompt", "")
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("prompt is required")
    for field in TEXT_FIELDS:
        value = spec.get(field)
        if value is not None and not isinstance(value, str):
            raise ValueError(field + " must be a string")
    _validate_references(spec.get("references"))
    if spec.get("camera_move") not in CAMERA_MOVES:
        raise ValueError("camera_move must be one of " + ", ".join(sorted(CAMERA_MOVES)))
    duration = spec.get("duration_seconds")
    if not isinstance(duration, int) or not 1 <= duration <= 30:
        raise ValueError("duration_seconds must be an integer from 1 to 30")
    fps = spec.get("fps")
    if not isinstance(fps, int) or not 12 <= fps <= 60:
        raise ValueError("fps must be an integer from 12 to 60")
    width, height = spec.get("resolution", [0, 0])
    if not (isinstance(width, int) and isinstance(height, int) and width > 0 and height > 0):
        raise ValueError("resolution must be [width, height]")
    palette = spec.get("palette") or {}
    for key in ("ground", "subject", "accent"):
        if not HEX.match(str(palette.get(key, ""))):
            raise ValueError("palette." + key + " must be a #rrggbb colour")
    return spec


def _hex_rgb(value):
    return tuple(round(int(value[i:i + 2], 16) / 255, 4) for i in (1, 3, 5))


def build_scene_script(spec):
    """Return Python source that builds the blockout when run inside Blender."""
    validate(spec)
    frames = spec["duration_seconds"] * spec["fps"]
    palette = {k: _hex_rgb(v) for k, v in spec["palette"].items()}
    camera = spec["camera_move"]
    # Each move sets the camera's start and end positions; the script keyframes them.
    moves = {
        "orbit": ((4.2, -4.2, 1.7), (4.2, 4.2, 1.7)),
        "push": ((0.0, -7.0, 1.4), (0.0, -3.2, 1.4)),
        "pan": ((-4.0, -5.5, 1.6), (4.0, -5.5, 1.6)),
        "static": ((3.0, -6.0, 1.7), (3.0, -6.0, 1.7)),
    }
    start, end = moves[camera]
    return f'''import bpy
from mathutils import Vector

FRAMES = {frames}
FPS = {spec["fps"]}
WIDTH = {spec["resolution"][0]}
HEIGHT = {spec["resolution"][1]}
GROUND = {palette["ground"]!r}
SUBJECT = {palette["subject"]!r}
ACCENT = {palette["accent"]!r}
CAM_START = {start!r}
CAM_END = {end!r}

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
try:
    scene.render.engine = "BLENDER_EEVEE_NEXT"
except TypeError:
    scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = WIDTH
scene.render.resolution_y = HEIGHT
scene.render.fps = FPS
scene.frame_start = 1
scene.frame_end = FRAMES


def material(name, rgb, roughness=0.65):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    return mat


bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
ground = bpy.context.object
ground.name = "Ground"
ground.data.materials.append(material("GroundMat", GROUND))

# Subject is a simple capsule built from primitives so it reads as a character.
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.45, location=(0, 0, 0.9))
head = bpy.context.object
head.name = "SubjectHead"
head.data.materials.append(material("SubjectMat", SUBJECT))

bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=1.1, location=(0, 0, 0.05))
body = bpy.context.object
body.name = "SubjectBody"
body.data.materials.append(material("SubjectMat2", SUBJECT))

# Friendly cube actor, fixed on the opposite side of the orbit path.
bpy.ops.mesh.primitive_cube_add(size=1.2, location=(-1.8, 0, 0.6))
cube = bpy.context.object
cube.name = "Companion"
cube.data.materials.append(material("AccentMat", ACCENT))

bpy.ops.object.light_add(type="AREA", location=(-3.5, -3.5, 5.0))
key = bpy.context.object
key.name = "Key"
key.data.energy = 900
key.data.size = 5

bpy.ops.object.light_add(type="AREA", location=(3.5, 2.0, 3.0))
fill = bpy.context.object
fill.name = "Fill"
fill.data.energy = 250
fill.data.size = 4

world = bpy.data.worlds.new("World")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.05, 0.06, 0.08, 1)
scene.world = world

bpy.ops.object.camera_add(location=CAM_START)
cam = bpy.context.object
cam.name = "Camera"
scene.camera = cam

target = bpy.data.objects.new("Target", None)
scene.collection.objects.link(target)
target.location = (-0.9, 0, 0.8)
track = cam.constraints.new(type="TRACK_TO")
track.target = target
track.track_axis = "TRACK_NEGATIVE_Z"
track.up_axis = "UP_Y"

for frame, position in ((1, CAM_START), (FRAMES, CAM_END)):
    cam.location = Vector(position)
    cam.keyframe_insert(data_path="location", frame=frame)
'''
