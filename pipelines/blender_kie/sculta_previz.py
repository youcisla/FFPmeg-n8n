"""Local blockout previz with sculta-3d (external GPL tool) + ffmpeg motion proxy.

sculta-3d is used strictly as an external subprocess (`npx -p sculta-3d@0.4.6`);
no sculta code is vendored or linked into this repository. The pipe script
mirrors the capsule blockout in build_scene.py. The still renderer has no
interpolation, so ffmpeg turns the still into the 360-frame 480x854 previz clip
and fakes the camera move (push/pan/static) before KIE sees it.
"""

import json
import shutil
import subprocess
from pathlib import Path

SCULTA_PACKAGE = "sculta-3d@0.4.6"
SCULTA_SIZE = 512
# Bump when the still/motion recipe changes so local previz re-renders on resume.
REVISION = "2"
# sculta renders square studio images on a light backdrop; pad with the same tone.
PAD_COLOR = "0xf2f2f2"
VIEWS = {"orbit": "iso", "push": "front", "pan": "iso", "static": "front"}


def _hex_rgb(value):
    return tuple(round(int(value[i:i + 2], 16) / 255, 4) for i in (1, 3, 5))


def build_script(series, segment):
    """Return a Sculta-Pipe script matching build_scene.py's subject layout."""
    palette = segment.get("palette") or {}
    subject = _hex_rgb(palette["subject"])
    accent = _hex_rgb(palette["accent"])
    return (
        f"head = sphere(0.45) | move(0, 0, 0.9) "
        f'| mat("subject_head", color={subject}, roughness=0.6)\n'
        f"body = cyl(0.22, 1.1) | move(0, 0, 0.05) "
        f'| mat("subject_body", color={subject}, roughness=0.6)\n'
        f"companion = box(1.2, 1.2, 1.2) | move(-1.8, 0, 0.6) "
        f'| mat("accent", color={accent}, roughness=0.6)\n'
    )


def still_ok(path):
    path = Path(path)
    if not path.exists():
        return False
    ffprobe = shutil.which("ffprobe") or "ffprobe"
    try:
        result = subprocess.run(
            [ffprobe, "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=codec_name,width,height", "-of", "json", str(path)],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
            timeout=30)
    except (OSError, subprocess.SubprocessError):
        return False
    if result.returncode != 0:
        return False
    streams = (json.loads(result.stdout or "{}").get("streams") or [])
    if not streams:
        return False
    stream = streams[0]
    return (stream.get("codec_name") == "png"
            and stream.get("width") == SCULTA_SIZE
            and stream.get("height") == SCULTA_SIZE)


def render_still(script_text, script_path, png_path, camera_move, timeout=180):
    """Render one square PNG with sculta; raises RuntimeError with provider output."""
    script_path = Path(script_path)
    png_path = Path(png_path)
    script_path.write_text(script_text, encoding="utf8")
    npx = shutil.which("npx") or "npx"
    command = [npx, "-y", "-p", SCULTA_PACKAGE, "sculta", "render", "--scene",
               "--view", VIEWS[camera_move], "--size", str(SCULTA_SIZE),
               "--out", str(png_path), str(script_path)]
    try:
        result = subprocess.run(command, capture_output=True, text=True,
                                encoding="utf-8", errors="replace", timeout=timeout)
    except (OSError, subprocess.SubprocessError) as error:
        raise RuntimeError("sculta render could not run: " + str(error)) from error
    if result.returncode != 0:
        detail = (result.stdout + result.stderr).strip()[-800:]
        raise RuntimeError("sculta render failed: " + detail)
    if not still_ok(png_path):
        raise RuntimeError("sculta render produced no valid still")


def make_motion_video(still, dst, camera_move, frames, fps, width, height, timeout=180):
    """Turn the still into a previz clip with a synthetic camera move."""
    pad_top = (height - width) // 2
    if camera_move == "push":
        zoom = (f"zoompan=z='1+0.25*on/{frames}':d=1:"
                f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}")
    elif camera_move == "pan":
        zoom = (f"zoompan=z='1.08':d=1:x='(iw-iw/zoom)*on/{frames}':"
                f"y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}")
    elif camera_move == "orbit":
        zoom = (f"zoompan=z='1.08':d=1:x='(iw-iw/zoom)*(1-on/{frames})':"
                f"y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}")
    else:
        zoom = (f"zoompan=z='1':d=1:x='0':y='0':s={width}x{height}:fps={fps}")
    graph = (f"drawbox=x=0:y=0:w=64:h=48:color={PAD_COLOR}:t=fill,"
             f"scale={width}:{width}:flags=lanczos,"
             f"pad={width}:{height}:0:{pad_top}:color={PAD_COLOR},{zoom}")
    command = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1",
               "-framerate", str(fps), "-i", str(still), "-vf", graph,
               "-frames:v", str(frames), "-pix_fmt", "yuv420p",
               "-c:v", "libx264", "-r", str(fps), str(dst)]
    try:
        result = subprocess.run(command, capture_output=True, text=True,
                                encoding="utf-8", errors="replace", timeout=timeout)
    except (OSError, subprocess.SubprocessError) as error:
        raise RuntimeError("previz motion encode could not run: " + str(error)) from error
    if result.returncode != 0:
        raise RuntimeError("previz motion encode failed: " + result.stderr.strip()[-800:])
