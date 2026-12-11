"""Deterministic per-shot metrics (P5-1).

Every field is derived from the media itself through ffprobe/ffmpeg; nothing is sampled by a
model and nothing depends on wall time, so the same file yields the same metrics.
"""

import long_pipeline as core


def collect(path, probe=None, black_runs=None, loudness=None, volume=None):
    probe = probe or core.ffprobe
    black_runs = black_runs or core.black_runs
    loudness = loudness or core.integrated_loudness
    volume = volume or core.mean_volume
    probe_data = probe(path)
    runs = black_runs(path)
    return {
        "frames": int(probe_data["frames"]),
        "duration": round(float(probe_data["duration"]), 3),
        "fps": round(float(probe_data["fps"]), 3),
        "width": probe_data["width"],
        "height": probe_data["height"],
        "black_seconds": round(sum(end - start for start, end in runs), 3),
        "mean_volume": volume(path),
        "integrated_loudness": loudness(path),
    }


def compare(expected, actual, tolerance_frames=0, tolerance_seconds=0.25):
    """Return human-readable mismatches; empty means the shot matches its contract."""
    errors = []
    for key in ("frames", "width", "height"):
        if key in expected and expected[key] != actual.get(key):
            if key == "frames" and abs(int(expected[key]) - int(actual.get(key, 0))) \
                    <= tolerance_frames:
                continue
            errors.append(f"{key}: expected {expected[key]}, got {actual.get(key)}")
    if "duration" in expected:
        if abs(float(expected["duration"]) - float(actual.get("duration", 0))) \
                > tolerance_seconds:
            errors.append(
                f"duration: expected {expected['duration']}, got {actual.get('duration')}")
    if "fps" in expected and abs(float(expected["fps"]) - float(actual.get("fps", 0))) > 0.01:
        errors.append(f"fps: expected {expected['fps']}, got {actual.get('fps')}")
    return errors
