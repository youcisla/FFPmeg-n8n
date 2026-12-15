"""Build Capital Unmade characters and the shared skeletal animation library.

Runs inside Blender 4.5 headless:
    blender -b --python build_characters.py -- src=<rb_src> out=<assets dir> [chars=investigator,executive,analyst,worker] [anim_lib=1]

Sources are Microsoft Rocketbox avatars + animations (MIT), resized 1024px
textures, converted to GLB. The investigator adds a thin wire-frame glasses
mesh skinned to the head bone. The animation library is exported once from
the shared Bip01 skeleton; clips are addressed by id (idle, walk, read, ...).
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent

# clip id -> (rocketbox take name, source folder)
CLIPS = {
    "idle_breathe": ("m_idle_breathe_01", "static"),
    "idle_neutral": ("m_idle_neutral_01", "static"),
    "idle_look_around": ("m_idle_look_around_01", "static"),
    "idle_look_around_2": ("m_idle_look_around_02", "static"),
    "idle_roll_head": ("m_idle_roll_head_01", "static"),
    "talk_neutral": ("m_gestic_talk_neutral_01", "static"),
    "talk_neutral_2": ("m_gestic_talk_neutral_02", "static"),
    "talk_relaxed": ("m_gestic_talk_relaxed_01", "static"),
    "think": ("m_gestic_thoughtful_01", "static"),
    "present_left": ("m_gestic_presentation_left_01", "static"),
    "present_right": ("m_gestic_presentation_right_01", "static"),
    "shrug": ("m_gestic_shrug_01", "static"),
    "sit_idle": ("m_sit_chair_idle_neutral_01", "static"),
    "sit_look_around": ("m_sit_chair_idle_look_around", "static"),
    "sit_think": ("m_sit_chair_gestic_thoughtful", "static"),
    "read_documents": ("m_documents_idle", "static"),
    "check_documents": ("m_documents_check", "static"),
    "pick_up": ("m_documents_take", "static"),
    "hand_out": ("m_documents_out", "static"),
    "hand_in": ("m_documents_in", "static"),
    "note_documents": ("m_documents_note", "static"),
    "read_file": ("m_documentfile_idle", "static"),
    "read_newspaper": ("m_newspaper_hand_idle", "static"),
    "work_table": ("m_work_table", "static"),
    "work_mid": ("m_work_mid", "static"),
    "phone_talk": ("m_cell_phone_talk_01", "static"),
    "phone_listen": ("m_cell_phone_listen_01", "static"),
    "sit_down": ("m_sit_down_chair_01", "xyz"),
    "stand_up": ("m_sit_stand_up_chair_01", "xyz"),
    "turn_left": ("m_turn_left_90", "xyz"),
    "turn_right": ("m_turn_right_90", "xyz"),
    "present_left_2": ("m_gestic_presentation_left_02", "xyz"),
    "talk_assured": ("m_gestic_talk_self_assured_01", "xyz"),
    "walk": ("m_walk_neutral", "xy"),
    "walk_slow": ("m_walk_slow_01", "xy"),
    "walk_stroll": ("m_walk_stroll_01", "xy"),
    "walk_start": ("m_walk_start", "xy"),
    "walk_stop": ("m_walk_stop", "xy"),
}

CHARS = {
    "investigator": {"avatar": "Business_Male_01", "exp": "m005", "glasses": True,
                     "coat": True, "out": "characters/investigator/investigator.glb"},
    "executive": {"avatar": "Business_Male_02", "exp": "m008", "glasses": False,
                  "out": "characters/executive/executive.glb"},
    "analyst": {"avatar": "Business_Female_01", "exp": "f014", "glasses": False,
                "out": "characters/analyst/analyst.glb"},
    "worker": {"avatar": "Construction_Male_02", "exp": "m101", "glasses": False,
               "out": "characters/worker/worker.glb"},
}


def log(*a):
    print("BUILD", *a, flush=True)


def resize_textures(src_dir, dst_dir):
    dst_dir.mkdir(parents=True, exist_ok=True)
    for tga in sorted(src_dir.glob("*.tga")):
        is_opacity = "opacity" in tga.name.lower()
        suffix = ".png" if is_opacity else ".jpg"
        target = dst_dir / (tga.stem + suffix)
        if target.exists() and target.stat().st_size > 0:
            continue
        size = 512 if is_opacity else 1024
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(tga),
               "-vf", f"scale={size}:{size}:flags=lanczos"]
        cmd += ["-q:v", "3", str(target)] if not is_opacity else [str(target)]
        subprocess.run(cmd, check=True)


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.render.fps = 30


def import_avatar(fbx):
    bpy.ops.import_scene.fbx(filepath=str(fbx))
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    mesh = next(o for o in bpy.data.objects if o.type == "MESH")
    return arm, mesh


def retarget_textures(resized_dir):
    for img in bpy.data.images:
        stem = Path(img.filepath.replace("\\", "/")).stem if img.filepath else ""
        if not stem:
            stem = Path(img.name).stem
        for suffix in (".png", ".jpg"):
            cand = resized_dir / (stem + suffix)
            if cand.exists():
                img.filepath = str(cand)
                try:
                    img.reload()
                except Exception as exc:  # noqa: BLE001
                    log("image reload failed", stem, exc)
                break


def _mat(name, color, metallic, roughness):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    mat.diffuse_color = (*color, 1.0)
    return mat


def _finish_parts(parts, arm, mesh, obj_name):
    """Join unskinned parts into the skinned avatar mesh (vertex groups by bone name)."""
    bpy.ops.object.select_all(action="DESELECT")
    for part in parts:
        part.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    if len(parts) > 1:
        bpy.ops.object.join()
    joined = bpy.context.active_object
    joined.name = obj_name
    bpy.ops.object.select_all(action="DESELECT")
    joined.select_set(True)
    mesh.select_set(True)
    bpy.context.view_layer.objects.active = mesh
    bpy.ops.object.join()


def _assign_weights(obj, weights_per_vert):
    groups = {}
    for idx, weights in enumerate(weights_per_vert):
        total = sum(weights.values()) or 1.0
        for bone, w in weights.items():
            if w <= 0:
                continue
            if bone not in groups:
                groups[bone] = obj.vertex_groups.get(bone) or obj.vertex_groups.new(name=bone)
            groups[bone].add([idx], w / total, "REPLACE")


def _clamp01(v):
    return max(0.0, min(1.0, v))


def _torso_weights(x, z):
    if z >= 1.321:
        return {"Bip01 Spine2": 1.0}
    anchors = [("Bip01 Pelvis", 0.86), ("Bip01 Spine", 1.015),
               ("Bip01 Spine1", 1.168), ("Bip01 Spine2", 1.321)]
    if z >= 0.86:
        for (b0, z0), (b1, z1) in zip(anchors, anchors[1:]):
            if z0 <= z <= z1:
                t = (z - z0) / (z1 - z0)
                return {b0: 1.0 - t, b1: t}
    thigh = _clamp01((0.86 - z) / 0.36) * 0.72
    side = _clamp01(0.5 + x / 0.16)
    return {"Bip01 Pelvis": 1.0 - thigh,
            "Bip01 L Thigh": thigh * side,
            "Bip01 R Thigh": thigh * (1.0 - side)}


def _loft_ring_points(z, rx, ry, gap, cy, n=26):
    a0 = -math.pi / 2.0 + gap
    a1 = 3.0 * math.pi / 2.0 - gap
    return [(rx * math.cos(a0 + (a1 - a0) * i / (n - 1)),
             cy + ry * math.sin(a0 + (a1 - a0) * i / (n - 1)), z)
            for i in range(n)]


def _build_shell(name, rings, mat, thickness=0.012):
    """Lofted open-front cloth shell (rings = list of point lists, same length)."""
    verts, faces = [], []
    n = len(rings[0])
    for ring in rings:
        verts.extend(ring)
    for r in range(len(rings) - 1):
        for i in range(n - 1):
            a, b = r * n + i, r * n + i + 1
            c, d = (r + 1) * n + i + 1, (r + 1) * n + i
            faces.append((a, b, c, d))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    obj = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(obj)
    obj.data.materials.append(mat)
    for poly in me.polygons:
        poly.use_smooth = True
    mod = obj.modifiers.new("Solidify", "SOLIDIFY")
    mod.thickness = thickness
    mod.offset = 1.0
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    return obj


def add_investigator_coat(arm, mesh):
    """Construct a dark trench coat (shell, collar, lapels, belt, buttons, sleeves)."""
    coat_mat = _mat("trench_coat", (0.011, 0.012, 0.017), 0.0, 0.78)
    lapel_mat = _mat("trench_lapel", (0.015, 0.016, 0.022), 0.0, 0.56)
    belt_mat = _mat("belt_leather", (0.012, 0.009, 0.007), 0.0, 0.34)
    brass_mat = _mat("brass_dark", (0.075, 0.058, 0.030), 0.85, 0.34)
    parts = []

    # (z, half-width x, half-depth y, front gap rad) from shoulders to below knee
    profile = [
        (1.50, 0.215, 0.115, 0.34), (1.44, 0.225, 0.130, 0.32),
        (1.36, 0.225, 0.140, 0.28), (1.28, 0.215, 0.135, 0.24),
        (1.20, 0.200, 0.128, 0.20), (1.12, 0.192, 0.125, 0.16),
        (1.04, 0.205, 0.132, 0.12), (0.95, 0.222, 0.142, 0.08),
        (0.84, 0.238, 0.152, 0.05), (0.72, 0.252, 0.162, 0.03),
        (0.60, 0.265, 0.170, 0.02), (0.50, 0.275, 0.176, 0.02),
    ]
    rings = [_loft_ring_points(z, rx, ry, gap, -0.005) for z, rx, ry, gap in profile]
    body = _build_shell("coat_body", rings, coat_mat, 0.012)
    _assign_weights(body, [_torso_weights(v.co.x, v.co.z) for v in body.data.vertices])
    parts.append(body)

    # Stand collar, open at the throat
    collar_rings = [
        _loft_ring_points(z, rx, ry, gap, 0.005, 22)
        for z, rx, ry, gap in [(1.47, 0.150, 0.112, 0.78),
                               (1.52, 0.116, 0.100, 0.72),
                               (1.555, 0.108, 0.098, 0.68)]
    ]
    collar = _build_shell("coat_collar", collar_rings, lapel_mat, 0.010)
    _assign_weights(collar, [{"Bip01 Spine2": 0.8, "Bip01 Neck": 0.2}
                             for _ in collar.data.vertices])
    parts.append(collar)

    # Lapels: folded strip along each front edge, widest at chest
    lapel_rows = [(1.49, 0.022), (1.44, 0.040), (1.38, 0.052),
                  (1.32, 0.048), (1.26, 0.034), (1.20, 0.015)]
    def prof_at(z):
        for (z0, rx0, ry0, g0), (z1, rx1, ry1, g1) in zip(profile, profile[1:]):
            if z1 <= z <= z0:
                t = (z0 - z) / (z0 - z1)
                return (rx0 + (rx1 - rx0) * t, ry0 + (ry1 - ry0) * t,
                        g0 + (g1 - g0) * t)
        return profile[-1][1:]

    for side in (-1.0, 1.0):
        verts, faces, weights = [], [], []
        for z, width in lapel_rows:
            rx, ry, gap = prof_at(z)
            x_edge = side * rx * math.sin(gap)
            y_edge = -0.005 - ry * math.cos(gap)
            x_out = x_edge + side * width
            y_out = y_edge - 0.014
            verts.extend([(x_edge, y_edge, z), (x_out, y_out, z - 0.012)])
            weights.extend([_torso_weights(x_edge, z), _torso_weights(x_out, z)])
        for r in range(len(lapel_rows) - 1):
            faces.append((2 * r, 2 * r + 1, 2 * r + 3, 2 * r + 2))
        me = bpy.data.meshes.new("lapel")
        me.from_pydata(verts, [], faces)
        me.update()
        lap = bpy.data.objects.new("lapel", me)
        bpy.context.scene.collection.objects.link(lap)
        lap.data.materials.append(lapel_mat)
        mod = lap.modifiers.new("Solidify", "SOLIDIFY")
        mod.thickness = 0.007
        mod.offset = -1.0
        bpy.context.view_layer.objects.active = lap
        bpy.ops.object.modifier_apply(modifier=mod.name)
        _assign_weights(lap, [_torso_weights(v.co.x, v.co.z) for v in lap.data.vertices])
        parts.append(lap)

    # Belt band + buckle
    belt = _build_shell(
        "belt",
        [_loft_ring_points(z, 0.203, 0.134, 0.0, -0.005, 32) for z in (1.10, 1.145)],
        belt_mat, 0.008)
    _assign_weights(belt, [_torso_weights(v.co.x, v.co.z) for v in belt.data.vertices])
    parts.append(belt)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, -0.146, 1.1225))
    buckle = bpy.context.active_object
    buckle.scale = (0.058, 0.014, 0.050)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    buckle.data.materials.append(brass_mat)
    _assign_weights(buckle, [{"Bip01 Spine1": 1.0} for _ in buckle.data.vertices])
    parts.append(buckle)

    # Double-breasted buttons
    for x in (-0.062, 0.062):
        for z in (1.36, 1.29, 1.22):
            y = -0.012 - 0.137 * math.sqrt(max(0.0, 1.0 - (x / 0.21) ** 2))
            bpy.ops.mesh.primitive_cylinder_add(
                radius=0.011, depth=0.008, vertices=12,
                location=(x, y, z), rotation=(math.radians(90), 0, 0))
            btn = bpy.context.active_object
            btn.data.materials.append(brass_mat)
            _assign_weights(btn, [{"Bip01 Spine1": 0.6, "Bip01 Spine2": 0.4}
                                  for _ in btn.data.vertices])
            parts.append(btn)

    # Trench sleeves following the A-pose arm, skinned upper arm -> forearm
    for side, upper, fore in ((1.0, "Bip01 L UpperArm", "Bip01 L Forearm"),
                              (-1.0, "Bip01 R UpperArm", "Bip01 R Forearm")):
        pts = [Vector((side * 0.195, 0.020, 1.440)),
               Vector((side * 0.416, 0.019, 1.230)),
               Vector((side * 0.565, -0.068, 1.065))]
        radii = [0.088, 0.082, 0.074, 0.064, 0.059, 0.062]
        # resample along shoulder->elbow->wrist polyline at 6 stations
        seg1 = (pts[1] - pts[0]).length
        seg2 = (pts[2] - pts[1]).length
        total = seg1 + seg2
        ring_verts, weights = [], []
        n = 14
        elbow_t = seg1 / total
        for k, r in enumerate(radii):
            d = total * k / (len(radii) - 1)
            if d <= seg1:
                c = pts[0] + (pts[1] - pts[0]) * (d / seg1)
                tang = (pts[1] - pts[0]).normalized()
            else:
                c = pts[1] + (pts[2] - pts[1]) * ((d - seg1) / seg2)
                tang = (pts[2] - pts[1]).normalized()
            v = Vector((0.0, 1.0, 0.0))
            u = tang.cross(v).normalized()
            v = u.cross(tang).normalized()
            t = d / total
            w_f = _clamp01((t - (elbow_t - 0.07)) / 0.14)
            if t < 0.06:
                w = {"Bip01 Spine2": 0.30, upper: 0.70}
            else:
                w = {upper: 1.0 - w_f, fore: w_f}
            for j in range(n):
                a = 2.0 * math.pi * j / n
                ring_verts.append(tuple(c + u * (math.cos(a) * r) + v * (math.sin(a) * r)))
                weights.append(w)
        faces = []
        for r in range(len(radii) - 1):
            for j in range(n):
                a = r * n + j
                b = r * n + (j + 1) % n
                c2 = (r + 1) * n + (j + 1) % n
                d2 = (r + 1) * n + j
                faces.append((a, b, c2, d2))
        me = bpy.data.meshes.new("sleeve")
        me.from_pydata(ring_verts, [], faces)
        me.update()
        sleeve = bpy.data.objects.new("sleeve", me)
        bpy.context.scene.collection.objects.link(sleeve)
        sleeve.data.materials.append(coat_mat)
        for poly in me.polygons:
            poly.use_smooth = True
        _assign_weights(sleeve, weights)
        mod = sleeve.modifiers.new("Solidify", "SOLIDIFY")
        mod.thickness = 0.008
        mod.offset = 1.0
        bpy.context.view_layer.objects.active = sleeve
        bpy.ops.object.modifier_apply(modifier=mod.name)
        parts.append(sleeve)

    _finish_parts(parts, arm, mesh, "trench_coat")
    log("trench coat joined; parts", len(parts), "verts", len(mesh.data.vertices))


def add_investigator_glasses(arm, mesh):
    bones = arm.data.bones
    head = arm.matrix_world @ bones["Bip01 Head"].matrix_local
    reye = arm.matrix_world @ bones["Bip01 REye"].head_local
    leye = arm.matrix_world @ bones["Bip01 LEye"].head_local
    eye_mid = (reye + leye) / 2.0
    head_pos = arm.matrix_world @ bones["Bip01 Head"].head_local
    forward = -1.0 if eye_mid.y <= head_pos.y else 1.0
    eye_span = abs(reye.x - leye.x) or 0.065
    ring_r = max(0.021, eye_span * 0.36)
    front_y = eye_mid.y + forward * 0.030
    parts = []
    mat = _mat("glasses_frame", (0.02, 0.021, 0.024), 0.9, 0.24)
    for eye in (reye, leye):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=ring_r, minor_radius=0.0012,
            major_segments=32, minor_segments=8,
            location=(eye.x, front_y, eye.z + 0.004),
            rotation=(math.radians(90), 0, 0))
        ring = bpy.context.active_object
        ring.name = "glasses_ring"
        ring.scale = (1.0, 1.0, 0.86)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        parts.append(ring)
    inner = abs(reye.x - leye.x) - 2 * ring_r
    bpy.ops.mesh.primitive_cylinder_add(
        radius=0.0011, depth=max(0.004, inner), vertices=8,
        location=(eye_mid.x, front_y, eye_mid.z + 0.006),
        rotation=(0, math.radians(90), 0))
    parts.append(bpy.context.active_object)
    # Temples: straight thin arms from outer ring top back toward the ears
    ear_back_y = eye_mid.y - forward * 0.085
    for sign in (-1.0, 1.0):
        p0 = Vector((eye_mid.x + sign * (eye_span / 2.0 + ring_r), front_y, eye_mid.z + 0.008))
        p1 = Vector((eye_mid.x + sign * (eye_span / 2.0 + ring_r + 0.008),
                     ear_back_y, eye_mid.z + 0.004))
        delta = p1 - p0
        bpy.ops.mesh.primitive_cylinder_add(radius=0.0011, depth=delta.length, vertices=8,
                                            location=tuple((p0 + p1) / 2.0))
        temple = bpy.context.active_object
        temple.rotation_euler = delta.to_track_quat("Z", "Y").to_euler()
        parts.append(temple)
    for p in parts:
        p.data.materials.clear()
        p.data.materials.append(mat)
        vg = p.vertex_groups.new(name="Bip01 Head")
        vg.add(range(len(p.data.vertices)), 1.0, "REPLACE")
    _finish_parts(parts, arm, mesh, "glasses")
    log("glasses joined; head", tuple(round(v, 3) for v in head_pos),
        "eye_span", round(eye_span, 4), "forward", forward)


def polish_rocketbox_materials():
    """Rocketbox specular-workflow FBX imports glTF with Metallic=1; fix PBR factors."""
    for mat in bpy.data.materials:
        if not mat.use_nodes or not mat.name.startswith(("m0", "f0")):
            continue
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        if not bsdf:
            continue
        bsdf.inputs["Metallic"].default_value = 0.0
        if mat.name.endswith("_head"):
            bsdf.inputs["Roughness"].default_value = 0.62
        elif mat.name.endswith("_opacity"):
            bsdf.inputs["Roughness"].default_value = 0.56
        else:
            bsdf.inputs["Roughness"].default_value = 0.68


def export_glb(objs, target, animations=False, active_action=False):
    target.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.object.select_all(action="DESELECT")
    for obj in objs:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    kwargs = dict(filepath=str(target), export_format="GLB", use_selection=True,
                  export_animations=animations, export_skins=True,
                  export_yup=True, export_apply=False,
                  export_cameras=False, export_lights=False, export_morph=False)
    if animations:
        kwargs.update(export_animation_mode="ACTIVE_ACTIONS" if active_action else "NLA_TRACKS",
                      export_frame_range=False,
                      export_force_sampling=True, export_optimize_animation_size=True,
                      export_anim_single_armature=True)
    bpy.ops.export_scene.gltf(**kwargs)
    log("exported", target, target.stat().st_size)


def build_character(name, src_root, assets_root, resized_root):
    spec = CHARS[name]
    reset()
    avatar_dir = src_root / "avatars" / spec["avatar"]
    resize_textures(avatar_dir, resized_root / spec["avatar"])
    arm, mesh = import_avatar(avatar_dir / (spec["avatar"] + ".fbx"))
    retarget_textures(resized_root / spec["avatar"])
    polish_rocketbox_materials()
    if spec.get("coat"):
        add_investigator_coat(arm, mesh)
    if spec["glasses"]:
        add_investigator_glasses(arm, mesh)
    export_glb([arm, mesh], assets_root / spec["out"], animations=False)


def import_clip_action(src_root, take, folder):
    fbx = src_root / "anims" / (take + ".fbx")
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=str(fbx))
    new_objs = [o for o in bpy.data.objects if o not in before]
    arm = next(o for o in new_objs if o.type == "ARMATURE")
    action = arm.animation_data.action if arm.animation_data else None
    if action is None:
        cands = [a for a in bpy.data.actions if a.name.startswith("Bip01")]
        action = max(cands, key=lambda a: a.frame_range[1] - a.frame_range[0])
    return action, arm, new_objs


def _depth(bone):
    d = 0
    while bone.parent:
        bone = bone.parent
        d += 1
    return d


def retarget_action(action, tarm, sarm):
    """Retarget Rocketbox FK animation onto the avatar armature.

    The animation armature's rest pose already is its natural base pose, while
    the avatar rest pose is an A-pose, so local deltas cannot be copied. Each
    bone instead receives the source bone's absolute armature-space orientation
    solved into the avatar's local rest frames; child translations come from FK
    and the root keeps source motion (needed for walk / turn / sit clips).
    """
    scn = bpy.context.scene
    first, last = int(round(action.frame_range[0])), int(round(action.frame_range[1]))
    frames = list(range(first, last + 1))
    bones = sorted(tarm.data.bones, key=_depth)
    names = [b.name for b in bones]
    rest_t = {b.name: b.matrix_local.to_quaternion() for b in bones}
    root_name = bones[0].name
    rot = {n: [] for n in names}
    root_loc = []
    prev = {}
    for f in frames:
        scn.frame_set(f)
        target_q = {}
        for b in bones:
            n = b.name
            pb_s = sarm.pose.bones.get(n)
            Q = pb_s.matrix.to_quaternion() if pb_s else rest_t[n]
            Rt = rest_t[n]
            if b.parent:
                rest_local = rest_t[b.parent.name].inverted() @ Rt
                basis = rest_local.inverted() @ (target_q[b.parent.name].inverted() @ Q)
            else:
                basis = Rt.inverted() @ Q
            basis.normalize()
            if n in prev and basis.dot(prev[n]) < 0:
                basis = -basis
            prev[n] = basis.copy()
            target_q[n] = Q
            rot[n].append(basis.copy())
        pb_root = sarm.pose.bones.get(root_name)
        ts = pb_root.matrix.translation if pb_root else rest_t[root_name].translation
        root_loc.append(rest_t[root_name].inverted() @ (ts - tarm.data.bones[root_name].matrix_local.translation))
    for fc in action.fcurves:
        dp = fc.data_path
        if not dp.startswith('pose.bones["'):
            continue
        name = dp.split('"')[1]
        if name not in rot:
            continue
        for kp in fc.keyframe_points:
            idx = min(max(int(round(kp.co[0])) - first, 0), len(frames) - 1)
            if dp.endswith(".rotation_quaternion"):
                kp.co[1] = rot[name][idx][fc.array_index]
            elif dp.endswith(".location"):
                kp.co[1] = root_loc[idx][fc.array_index] if name == root_name else 0.0
            elif dp.endswith(".scale"):
                kp.co[1] = 1.0
            kp.interpolation = "LINEAR"
        fc.update()
    scn.frame_set(first)


def build_anim_library(src_root, assets_root, resized_root):
    manifest = {}
    avatar_fbx = src_root / "avatars" / "Business_Male_01" / "Business_Male_01.fbx"
    anim_dir = assets_root / "characters" / "animations"
    anim_dir.mkdir(parents=True, exist_ok=True)
    for clip_id, (take, folder) in CLIPS.items():
        reset()
        arm, mesh = import_avatar(avatar_fbx)
        bpy.data.objects.remove(mesh, do_unlink=True)
        action, sarm, new_objs = import_clip_action(src_root, take, folder)
        retarget_action(action, arm, sarm)
        for obj in new_objs:
            bpy.data.objects.remove(obj, do_unlink=True)
        action.name = clip_id
        action.use_fake_user = True
        start, end = action.frame_range
        if arm.animation_data is None:
            arm.animation_data_create()
        arm.animation_data.action = None
        track = arm.animation_data.nla_tracks.new()
        track.name = clip_id
        strip = track.strips.new(clip_id, int(start), action)
        strip.name = clip_id
        manifest[clip_id] = {"take": take, "folder": folder,
                             "file": f"characters/animations/{clip_id}.glb",
                             "frames": [round(start, 2), round(end, 2)],
                             "seconds": round((end - start) / 30.0, 3)}
        export_glb([arm], anim_dir / (clip_id + ".glb"), animations=True, active_action=False)
        log("clip", clip_id, "->", take, "frames", start, end)
    (HERE.parent / "assets" / "characters").mkdir(parents=True, exist_ok=True)
    (HERE.parent / "assets" / "characters" / "animation_library.json").write_text(
        json.dumps({"schema": "ffpmeg.animation-library/v1", "fps": 30,
                    "source": "https://github.com/microsoft/Microsoft-Rocketbox",
                    "license": "MIT", "clips": manifest}, indent=1, sort_keys=True),
        encoding="utf8")


def main(argv):
    args = dict(a.split("=", 1) for a in argv[argv.index("--") + 1:] if "=" in a) \
        if "--" in argv else {}
    src_root = Path(args.get("src", "."))
    assets_root = Path(args.get("out", str(HERE.parent / "assets")))
    resized_root = src_root / "resized"
    chars = args.get("chars", "investigator").split(",")
    if args.get("anim_lib", "1") == "1":
        build_anim_library(src_root, assets_root, resized_root)
    for name in chars:
        if name:
            build_character(name, src_root, assets_root, resized_root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
