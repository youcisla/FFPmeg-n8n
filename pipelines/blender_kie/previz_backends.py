"""Previz backend selection.

A backend declares whether it can render motion. Sculta and Forma are still proxies: they
cannot show object animation, so a scene that needs motion is refused before any render.
"""

BACKENDS = {
    "blender": {"motion": True, "paid": True},
    "threejs": {"motion": True, "paid": False},
    "sculta": {"motion": False, "paid": False},
    "forma": {"motion": False, "paid": False},
}


class BackendError(ValueError):
    pass


def motion_required(scene):
    if scene["actions"]:
        return True
    positions = {tuple(keyframe["position"]) for keyframe in scene["camera"]["keyframes"]
                 if keyframe["position"] is not None}
    return len(positions) > 1


def render_plan(scene, backend):
    """What the chosen backend can produce for this scene."""
    import scene_builder

    chosen = choose(backend, scene)
    plan = {"backend": chosen["name"], "still_only": not chosen["motion"],
            "source": None}
    if chosen["name"] == "blender":
        plan["source"] = scene_builder.bpy_source(scene)
    elif chosen["name"] == "threejs":
        import threejs_previz
        plan["source"] = threejs_previz.html_for(scene)
    return plan


def choose(name, scene):
    try:
        backend = BACKENDS[name]
    except KeyError:
        raise BackendError("unknown previz backend: " + str(name)) from None
    if motion_required(scene) and not backend["motion"]:
        raise BackendError(f"{name} cannot render motion for shot {scene['shot_id']}")
    return {"name": name, **backend}
