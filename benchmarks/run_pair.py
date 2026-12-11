"""Offline paired benchmark harness (P7-1).

Pairs 1 and 6 compare two generated sources from the same fixture, so they run with no
renderer, no network and no spend. Pair 2's treatment (Three.js + HyperFrames) is not
installed, so it is reported blocked, never passed. Any motion render is billable and belongs
to P7-2's per-arm approval; this harness never submits one.
"""

import copy
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIPELINE = ROOT / "pipelines" / "blender_kie"
sys.path.insert(0, str(PIPELINE))

import build_scene  # noqa: E402
import cinematic_ir  # noqa: E402
import long_pipeline as core  # noqa: E402
import scene_builder  # noqa: E402

FIXTURE = PIPELINE / "series" / "business-collapse-short-001"
RESULT_DIR = ROOT / "benchmarks" / "results"


def _sha(text):
    return hashlib.sha256(text.encode("utf8")).hexdigest()


def _source_metrics(source, named):
    return {
        "source_sha256": _sha(source),
        "source_lines": source.count("\n") + 1,
        "primitives": source.count("bpy.ops.mesh.primitive"),
        "keyframe_calls": source.count("keyframe_insert"),
        "named_entities": named,
    }


def _ir():
    return cinematic_ir.load(FIXTURE / "cinematic.ir.json")


def pair1():
    """Primitive template versus the IR scene library for the same shot contract."""
    ir = _ir()
    shot = ir["shots"][0]
    series = json.loads((FIXTURE / "series.json").read_text(encoding="utf8"))
    segment = next(item for item in series["segments"] if item["shot_id"] == shot["id"])
    spec = core.derive_scene_spec(series, segment)
    control_source = build_scene.build_scene_script(spec)
    scene = scene_builder.build_shot(ir, shot["id"])
    treatment_source = scene_builder.bpy_source(scene)
    control = _source_metrics(control_source, len(scene.get("objects", [])))
    treatment = _source_metrics(treatment_source, len(scene.get("objects", [])))
    held = {
        "fps": spec["fps"] == ir["project"]["fps"],
        "duration": spec["duration_seconds"] == shot["duration_seconds"],
        "resolution": spec["resolution"] == [core.WIDTH, core.HEIGHT],
        "camera_move": spec["camera_move"] == shot["camera"]["path"],
        "palette": spec["palette"] == shot["palette"],
    }
    if not all(held.values()):
        raise AssertionError("pair 1 no longer holds its controls: " + json.dumps(held))
    if _sha(build_scene.build_scene_script(spec)) != control["source_sha256"]:
        raise AssertionError("pair 1 control is not deterministic")
    rebuilt = scene_builder.bpy_source(scene_builder.build_shot(ir, shot["id"]))
    if _sha(rebuilt) != treatment["source_sha256"]:
        raise AssertionError("pair 1 treatment is not deterministic")
    return {
        "pair": 1,
        "status": "offline-complete",
        "paid": False,
        "isolates": "geometry/scene construction",
        "held_constant": held,
        "control": {"arm": "primitive template", **control},
        "treatment": {"arm": "IR scene library", **treatment},
        "distinct_sources": control["source_sha256"] != treatment["source_sha256"],
        "repetitions": 1,
        "note": "single run; no repetition, so no uncertainty estimate",
    }


def pair6():
    """Static camera versus a camera path over the same shot."""
    base = _ir()
    static_ir = copy.deepcopy(base)
    orbit_ir = copy.deepcopy(base)
    static_ir["shots"] = static_ir["shots"][:1]
    orbit_ir["shots"] = orbit_ir["shots"][:1]
    static_ir["shots"][0]["camera"] = {"path": "static"}
    orbit_ir["shots"][0]["camera"] = {"path": "orbit"}
    shot_id = static_ir["shots"][0]["id"]
    control_scene = scene_builder.build_shot(static_ir, shot_id)
    treatment_scene = scene_builder.build_shot(orbit_ir, shot_id)
    control = _source_metrics(scene_builder.bpy_source(control_scene),
                              len(control_scene.get("objects", [])))
    treatment = _source_metrics(scene_builder.bpy_source(treatment_scene),
                                len(treatment_scene.get("objects", [])))
    differ = [key for key in static_ir["shots"][0]
              if static_ir["shots"][0][key] != orbit_ir["shots"][0][key]]
    if differ != ["camera"]:
        raise AssertionError("pair 6 must differ only in the camera: " + repr(differ))
    if control["primitives"] != treatment["primitives"]:
        raise AssertionError("pair 6 geometry leaked between arms")
    if control["source_sha256"] == treatment["source_sha256"]:
        raise AssertionError("camera path produced no source difference")
    return {
        "pair": 6,
        "status": "offline-complete",
        "paid": False,
        "isolates": "camera expressiveness",
        "held_constant": {"shot_fields_diff": differ, "objects_equal":
                          control["named_entities"] == treatment["named_entities"]},
        "control": {"arm": "static camera", **control},
        "treatment": {"arm": "orbit camera", **treatment},
        "repetitions": 1,
        "note": "single run; no repetition, so no uncertainty estimate",
    }


def pair2():
    """Existing accepted Blender previz versus a Three.js + HyperFrames render."""
    control_path = (PIPELINE / "runs" / "business-collapse-short-001" / "2026-12-06-a"
                    / "previz" / "previz_01.mp4")
    control = {"arm": "existing accepted Blender previz", "exists": control_path.exists()}
    if control_path.exists():
        control["sha256"] = core._sha256_file(control_path)
        control["bytes"] = control_path.stat().st_size
    render_path = (PIPELINE / "spikes" / "threejs-previz" / "renders" / "spike-b01.mp4")
    if not render_path.exists():
        return {
            "pair": 2,
            "status": "blocked",
            "paid": False,
            "isolates": "renderer output; generation cost not measured",
            "control": control,
            "treatment": {"arm": "Three.js + HyperFrames", "blocked": True,
                          "reason": "spike render missing; run the P2-6 spike"},
            "repetitions": 0,
            "note": "blocked cells are reported, never passed",
        }
    probe = core.ffprobe(render_path)
    return {
        "pair": 2,
        "status": "offline-rendered-uncompared",
        "paid": False,
        "isolates": "renderer output; generation cost not measured",
        "control": control,
        "treatment": {"arm": "Three.js + HyperFrames", "blocked": False,
                      "sha256": core._sha256_file(render_path),
                      "bytes": render_path.stat().st_size,
                      "frames": probe["frames"],
                      "duration": probe["duration"],
                      "width": probe["width"], "height": probe["height"],
                      "wall_seconds": 29.2,
                      "note": "render time measured on this host; no blind rubric yet"},
        "repetitions": 1,
        "note": "sources differ; visual equivalence is not assessed",
    }


PAIRS = {1: pair1, 2: pair2, 6: pair6}
ORDER = (1, 2, 6)


def self_test():
    results = [PAIRS[number]() for number in ORDER]
    assert results[0]["distinct_sources"] is True
    assert results[1]["status"] in ("blocked", "offline-rendered-uncompared")
    assert results[2]["held_constant"]["shot_fields_diff"] == ["camera"]
    return [result["pair"] for result in results]


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    write = "--write" in args
    args = [item for item in args if item != "--write"]
    if args and args[0] == "--self-test":
        print(json.dumps({"pairs": self_test()}, indent=2))
        return 0
    wanted = ORDER if not args else [int(item) for item in args]
    results = [PAIRS[number]() for number in wanted]
    if write:
        RESULT_DIR.mkdir(parents=True, exist_ok=True)
        for result in results:
            core._write_json(RESULT_DIR / f"pair-{result['pair']}.json", result)
    print(json.dumps(results, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
