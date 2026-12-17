"""Short, temp-dir memory/time profile for asset scene renders.

Usage:
    python asset_toolkit/profile_render.py episode=<run>/episode.json shot=k03
        [frames=8] [workers=3,6] [width=540] [height=960] [quality=draft] [gpu=1]
        [assets=<path to complete assets/ dir>]

Each worker count renders a truncated copy of the shot into a fresh temp run
dir and prints wall time plus per-role peak memory from memory_profile.json.
Never writes inside the source run directory.
"""
import copy
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import asset_compiler  # noqa: E402


def main(argv):
    args = dict(a.split("=", 1) for a in argv[1:] if "=" in a)
    episode_path = Path(args["episode"])
    episode = json.loads(episode_path.read_text(encoding="utf8"))
    if "assets" in args:
        asset_compiler.ASSETS = Path(args["assets"]).resolve()
        asset_compiler.load_library.cache_clear()
    base_shot = next(s for s in episode["shots"] if s["shot_id"] == args.get("shot", "k03"))
    frames = int(args.get("frames", 8))
    width = int(args.get("width", 540))
    height = int(args.get("height", 960))
    quality = args.get("quality", "draft")
    workers_list = [int(w) for w in args.get("workers", "3,6").split(",")]
    browser_gpu = args.get("gpu", "1") != "0"
    ep = {"width": width, "height": height, "fps": int(episode.get("fps", 24)), "shots": [base_shot]}
    results = []
    for workers in workers_list:
        shot = copy.deepcopy(base_shot)
        shot["end"] = shot["start"] + frames
        with tempfile.TemporaryDirectory(prefix=f"profile_k03_w{workers}_") as tmp:
            run = Path(tmp)
            asset_compiler.render_shot(run, ep, shot, quality=quality, force=True, workers=workers,
                                       browser_gpu=browser_gpu)
            state = json.loads((run / "asset_render_state.json").read_text(encoding="utf8"))[shot["shot_id"]]
            profile = json.loads((run / "memory_profile.json").read_text(encoding="utf8"))[shot["shot_id"]]
            results.append({
                "workers": workers,
                "browser_gpu": browser_gpu,
                "actual_workers": profile.get("actual_workers"),
                "wall_seconds": state["render_seconds"],
                "hyperframes_rendered_seconds": state["hyperframes_rendered_seconds"],
                "hyperframes_capture_seconds": state["hyperframes_capture_seconds"],
                "hyperframes_setup_seconds": state["hyperframes_setup_seconds"],
                "peak_rss_mb": profile["peak_rss_mb"],
                "peak_private_mb": profile["peak_private_mb"],
                "roles": profile["roles"],
                "samples": profile["sample_count"],
            })
    print(json.dumps({
        "shot": base_shot["shot_id"], "frames": frames, "size": [width, height],
        "quality": quality, "results": results,
    }, indent=1))


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
