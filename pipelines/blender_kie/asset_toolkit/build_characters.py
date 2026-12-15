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
                     "out": "characters/investigator/investigator.glb"},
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


def add_investigator_glasses(arm, mesh):
    bones = arm.data.bones
    head = arm.matrix_world @ bones["Bip01 Head"].matrix_local
    reye = arm.matrix_world @ bones["Bip01 REye"].head_local
    leye = arm.matrix_world @ bones["Bip01 LEye"].head_local
    eye_mid = (reye + leye) / 2.0
    # Character faces -Y if the eyes sit in front of the head joint; otherwise +Y.
    head_pos = arm.matrix_world @ bones["Bip01 Head"].head_local
    forward = -1.0 if eye_mid.y <= head_pos.y else 1.0
    side = 1.0 if reye.x > leye.x else -1.0
    eye_span = abs(reye.x - leye.x) or 0.065
    ring_r = max(0.021, eye_span * 0.36)
    front_y = eye_mid.y + forward * 0.030
    parts = []
    mat = bpy.data.materials.new("glasses_frame")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.015, 0.015, 0.018, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.85
    bsdf.inputs["Roughness"].default_value = 0.28
    for eye in (reye, leye):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=ring_r, minor_radius=0.0014,
            major_segments=28, minor_segments=6,
            location=(eye.x, front_y, eye.z + 0.004),
            rotation=(math.radians(90), 0, 0))
        ring = bpy.context.active_object
        ring.name = "glasses_ring"
        parts.append(ring)
    # bridge
    inner = abs(reye.x - leye.x) - 2 * ring_r
    bpy.ops.mesh.primitive_cylinder_add(
        radius=0.0013, depth=max(0.004, inner), vertices=8,
        location=(eye_mid.x, front_y, eye_mid.z + 0.006),
        rotation=(0, math.radians(90), 0))
    parts.append(bpy.context.active_object)
    # temples toward the ears (behind the eyes)
    ear_x = max(abs(reye.x), abs(leye.x)) + 0.014
    for sign in (-1.0, 1.0):
        x0 = eye_mid.x + sign * (eye_span / 2.0 + ring_r)
        x1 = eye_mid.x + sign * ear_x
        length = math.hypot(x1 - x0, 0.105)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(
            (x0 + x1) / 2.0, front_y - forward * 0.052, eye_mid.z + 0.010))
        temple = bpy.context.active_object
        temple.scale = (length, 0.006, 0.003)
        temple.rotation_euler = (0, 0, math.radians(16) * sign)
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
        parts.append(temple)
    for p in parts:
        p.data.materials.clear()
        p.data.materials.append(mat)
        vg = p.vertex_groups.new(name="Bip01 Head")
        vg.add(range(len(p.data.vertices)), 1.0, "REPLACE")
    bpy.ops.object.select_all(action="DESELECT")
    for p in parts:
        p.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    glasses = bpy.context.active_object
    glasses.name = "glasses"
    # join into the skinned avatar mesh so it travels with the head bone
    bpy.ops.object.select_all(action="DESELECT")
    glasses.select_set(True)
    mesh.select_set(True)
    bpy.context.view_layer.objects.active = mesh
    bpy.ops.object.join()
    log("glasses joined; head", tuple(round(v, 3) for v in head_pos),
        "eye_span", round(eye_span, 4), "forward", forward)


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
