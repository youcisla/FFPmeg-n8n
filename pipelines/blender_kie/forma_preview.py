"""Offline Forma 4-view proxy preview for a scene spec.

Runs before any paid render: translates the blockout geometry from
build_scene.py into Forma-Pipe, renders a still 4-view PNG (zero GPU), and
writes a preview manifest. No network call and no provider spend beyond the
Forma CLI itself.

Usage:
    python forma_preview.py --spec scene_spec.example.json --out runs/forma/demo

FORMA_BIN points at a forma executable; otherwise `npx -y forma-3d` is used.
"""
import argparse
import hashlib
import json
import os
import shlex
import struct
import subprocess
import sys
import time
from pathlib import Path

import build_scene

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _rgb(value):
    return tuple(round(int(value[i:i + 2], 16) / 255, 4) for i in (1, 3, 5))


def spec_to_pipe(spec):
    """Return a Forma-Pipe script that mirrors the bpy blockout primitives."""
    build_scene.validate(spec)
    palette = {k: _rgb(v) for k, v in spec["palette"].items()}
    return "\n".join([
        # 6 m pad instead of the 30 m bpy ground so the auto-framed 4-view
        # stays readable; the pad is a reference surface, not geometry under test.
        'ground = box(6, 6, 0.05) | move(0, 0, -0.025)'
        f' | mat("ground", color={palette["ground"]})',
        'head = sphere(0.45) | move(0, 0, 0.9)'
        f' | mat("subject", color={palette["subject"]})',
        'body = cyl(0.22, 1.1) | move(0, 0, 0.05)'
        f' | mat("subject_body", color={palette["subject"]})',
        'companion = box(1.2, 1.2, 1.2) | move(-1.8, 0, 0.6)'
        f' | mat("accent", color={palette["accent"]})',
        "",
    ])


def png_size(path):
    """Read width/height from a PNG IHDR chunk without extra dependencies."""
    head = Path(path).read_bytes()[:24]
    if len(head) < 24 or head[:8] != PNG_SIGNATURE or head[12:16] != b"IHDR":
        raise ValueError(f"{path}: not a PNG")
    return struct.unpack(">II", head[16:24])


def _forma_command(forma):
    if forma:
        if os.path.isfile(forma):
            return [forma]
        tokens = shlex.split(forma, posix=os.name != "nt")
        return [t[1:-1] if len(t) >= 2 and t[0] == t[-1] == '"' else t for t in tokens]
    env_bin = os.environ.get("FORMA_BIN")
    if env_bin:
        return [env_bin]
    if os.name == "nt":
        return ["cmd", "/c", "npx", "-y", "forma-3d"]
    return ["npx", "-y", "forma-3d"]


def render_preview(spec_path, out_dir, forma=None, timeout=180):
    """Render the 4-view proxy. Returns the preview manifest."""
    spec_path = Path(spec_path)
    spec = json.loads(spec_path.read_text(encoding="utf8"))
    pipe = spec_to_pipe(spec)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    script = out / "proxy.forma"
    png = out / "proxy.png"
    glb = out / "proxy.glb"
    script.write_text(pipe, encoding="utf8")
    command = _forma_command(forma) + [
        "eval", "--strict", "--scene", "--out", str(glb), "--render", str(png),
        str(script),
    ]
    started = time.monotonic()
    result = subprocess.run(command, capture_output=True, text=True,
                            encoding="utf-8", errors="replace", timeout=timeout)
    elapsed = round(time.monotonic() - started, 3)
    if result.returncode != 0:
        raise RuntimeError(
            f"forma exited {result.returncode}: "
            + (result.stderr or result.stdout).strip()[-800:]
        )
    if not png.exists():
        raise RuntimeError("forma produced no render at " + str(png))
    width, height = png_size(png)
    manifest = {
        "spec": str(spec_path),
        "spec_sha256": hashlib.sha256(spec_path.read_bytes()).hexdigest(),
        "pipe": str(script),
        "render": str(png),
        "glb": str(glb) if glb.exists() else None,
        "width": width,
        "height": height,
        "camera_move": spec["camera_move"],
        "resolution": spec["resolution"],
        "elapsed_seconds": elapsed,
    }
    (out / "preview.json").write_text(json.dumps(manifest, indent=2), encoding="utf8")
    return manifest


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--spec", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--forma", default=None,
                        help="forma executable or command; default FORMA_BIN or npx forma-3d")
    parser.add_argument("--timeout", type=int, default=180)
    args = parser.parse_args(argv)
    try:
        manifest = render_preview(args.spec, args.out, args.forma, args.timeout)
    except Exception as error:
        print(json.dumps({"ok": False, "error": str(error)}))
        return 1
    print(json.dumps({"ok": True, **manifest}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
