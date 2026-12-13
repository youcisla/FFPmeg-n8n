"""Compose deterministic per-platform publishing metadata for one series.

Offline only: reads ``series.json`` (and ``cinematic.ir.json`` for duration),
validates against the rules verified in
``docs/RESEARCH-REGISTER-2026-12-10.md`` section D T-13, and returns
JSON-serializable data. No encoding, upload, publishing or network.

T-13 gap: the register verifies duration caps, TikTok's 360-4096 px / 23-60 fps
bounds and the AI disclosure requirement, but it records no title or
description length limits. ``ADVISORY_TEXT_LIMITS`` below are platform-published
figures, marked advisory and not register-verified; they are never enforced
unless the caller passes ``text_limits`` to :func:`variants`.

``series.json`` fields:
  - ``resolution``: either ``[width, height]`` or
    ``{"landscape": [...], "portrait": [...]}``; a landscape resolution must be
    16:9 and a portrait one 9:16 (small ratio tolerance).
  - ``fps``: positive number; the TikTok variant must fall in the API's
    23-60 fps range (T-13).
  - ``format``: non-empty string (container/format label).
  - ``title`` / ``description``: optional strings; checked only against
    caller-supplied limits.
  - ``duration_seconds``: optional; when both it and the cinematic IR exist
    they must agree within one second. Otherwise the IR shot sum, then
    ``segments * segment_seconds``, supplies the duration.

T-13's 180 s YouTube Shorts cap applies only to Shorts, so
``youtube_long.max_duration_seconds`` stays ``None`` and the cap is reported
separately as ``shorts_max_duration_seconds``.
"""

from __future__ import annotations

import json
from pathlib import Path

# T-13: YouTube Shorts are capped at 180 s; long form carries no Shorts cap.
YOUTUBE_SHORTS_MAX_DURATION_SECONDS = 180
# T-13: TikTok Content Posting API accepts up to 600 s, 360-4096 px, 23-60 fps.
TIKTOK_MAX_DURATION_SECONDS = 600
TIKTOK_MIN_DIMENSION_PX = 360
TIKTOK_MAX_DIMENSION_PX = 4096
TIKTOK_MIN_FPS = 23
TIKTOK_MAX_FPS = 60

# Advisory only: platform-published text limits, not verified in T-13. Apply
# them by passing text_limits={"youtube_long": {"title": 100, ...}, ...}.
ADVISORY_TEXT_LIMITS = {
    "youtube_long": {"title": 100, "description": 5000},
    "tiktok_short": {"title": 150, "description": 2200},
}

# T-13: realistic synthetic content requires AI disclosure on both platforms.
DISCLOSURE_REQUIRED = True

_ASPECT_TOLERANCE = 0.01
_ASPECT_RATIOS = {"16:9": 16 / 9, "9:16": 9 / 16}

_THUMBNAIL_SUGGESTIONS = {
    "youtube_long": "1280x720 landscape key frame; keep the title in the left third",
    "tiktok_short": "1080x1920 vertical key frame; keep the subject above the caption area",
}

_CAPTION_SIDECARS = ["captions.srt", "captions.ass"]


def _load_json(path, label):
    try:
        with path.open(encoding="utf-8") as handle:
            return json.load(handle)
    except FileNotFoundError:
        raise ValueError(f"{label}: not found at {path}") from None
    except json.JSONDecodeError as exc:
        raise ValueError(f"{label}: invalid JSON ({exc})") from None


def _require(series, field):
    if field not in series:
        raise ValueError(f"series.json: missing field '{field}'")
    return series[field]


def _required_text(series, field):
    value = _require(series, field)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field}: must be a non-empty string")
    return value


def _optional_text(series, field):
    value = series.get(field)
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValueError(f"{field}: must be a string")
    return value


def _positive_number(value, field):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{field}: must be a number")
    if value <= 0:
        raise ValueError(f"{field}: must be positive")
    return float(value)


def _dims(value, field):
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        raise ValueError(f"{field}: must be [width, height]")
    try:
        width, height = int(value[0]), int(value[1])
    except (TypeError, ValueError):
        raise ValueError(f"{field}: width and height must be integers") from None
    if width <= 0 or height <= 0:
        raise ValueError(f"{field}: width and height must be positive")
    return [width, height]


def _aspect(dims, field):
    width, height = dims
    ratio = width / height
    for label, target in _ASPECT_RATIOS.items():
        if abs(ratio - target) / target <= _ASPECT_TOLERANCE:
            return label
    raise ValueError(
        f"{field}: {width}x{height} is neither 16:9 landscape nor 9:16 portrait"
    )


def _aspect_must(dims, field, expected):
    aspect = _aspect(dims, field)
    if aspect != expected:
        raise ValueError(f"{field}: {dims[0]}x{dims[1]} is {aspect}, not {expected}")
    return aspect


def _resolution_pair(series):
    value = _require(series, "resolution")
    if isinstance(value, dict):
        landscape = _dims(value.get("landscape"), "resolution.landscape")
        _aspect_must(landscape, "resolution.landscape", "16:9")
        portrait = _dims(value.get("portrait"), "resolution.portrait")
        _aspect_must(portrait, "resolution.portrait", "9:16")
        return landscape, portrait
    if isinstance(value, (list, tuple)):
        # shortcut: one source resolution serves its own orientation and is
        # transposed for the other; pass a mapping when both outputs are
        # deliberate composition choices.
        width, height = _dims(value, "resolution")
        if _aspect([width, height], "resolution") == "16:9":
            return [width, height], [height, width]
        return [height, width], [width, height]
    raise ValueError("resolution: must be [width, height] or {'landscape': [...], 'portrait': [...]}")


def _ir_duration_seconds(series_dir):
    ir_path = series_dir / "cinematic.ir.json"
    if not ir_path.is_file():
        return None
    shots = _load_json(ir_path, "cinematic.ir.json").get("shots")
    if not isinstance(shots, list) or not shots:
        raise ValueError("cinematic.ir.json: missing field 'shots'")
    total = 0.0
    for index, shot in enumerate(shots):
        total += _positive_number(
            shot.get("duration_seconds") if isinstance(shot, dict) else None,
            f"cinematic.ir.json.shots[{index}].duration_seconds",
        )
    return total


def _duration_seconds(series_dir, series):
    declared = None
    if "duration_seconds" in series:
        declared = _positive_number(series["duration_seconds"], "duration_seconds")
    from_ir = _ir_duration_seconds(series_dir)

    if declared is not None and from_ir is not None:
        if abs(declared - from_ir) > 1.0:
            raise ValueError(
                f"duration_seconds: series.json says {declared:g} but "
                f"cinematic.ir.json sums to {from_ir:g} (difference > 1 s)"
            )
        return declared
    if declared is not None:
        return declared
    if from_ir is not None:
        return from_ir

    if "segments" in series and "segment_seconds" in series:
        segments = series["segments"]
        if not isinstance(segments, list) or not segments:
            raise ValueError("segments: must be a non-empty list")
        return _positive_number(len(segments), "segments") * _positive_number(
            series["segment_seconds"], "segment_seconds"
        )

    raise ValueError(
        "duration_seconds: missing from series.json and no cinematic.ir.json or segments"
    )


def _text_limit(text_limits, platform, field):
    if text_limits is None:
        return None
    platform_limits = text_limits.get(platform)
    if platform_limits is None:
        return None
    limit = platform_limits.get(field)
    if limit is None:
        return None
    if isinstance(limit, bool) or not isinstance(limit, int) or limit <= 0:
        raise ValueError(f"text_limits.{platform}.{field}: must be a positive integer")
    return limit


def _check_text(text, field, platform, text_limits):
    limit = _text_limit(text_limits, platform, field)
    if text is not None and limit is not None and len(text) > limit:
        raise ValueError(
            f"{field}: {len(text)} characters exceeds {platform} limit of {limit}"
        )


def _variant(platform, resolution, max_duration, duration, fps, series, text_limits):
    title = _optional_text(series, "title")
    description = _optional_text(series, "description")
    _check_text(title, "title", platform, text_limits)
    _check_text(description, "description", platform, text_limits)

    if max_duration is not None and duration > max_duration:
        raise ValueError(
            f"duration_seconds: {duration:g} exceeds {platform} limit of {max_duration}"
        )
    if platform == "tiktok_short":
        width, height = resolution
        for dim in (width, height):
            if not TIKTOK_MIN_DIMENSION_PX <= dim <= TIKTOK_MAX_DIMENSION_PX:
                raise ValueError(
                    f"resolution: {width}x{height} outside TikTok "
                    f"{TIKTOK_MIN_DIMENSION_PX}-{TIKTOK_MAX_DIMENSION_PX} px per side"
                )
        if not TIKTOK_MIN_FPS <= fps <= TIKTOK_MAX_FPS:
            raise ValueError(
                f"fps: {fps:g} outside TikTok {TIKTOK_MIN_FPS}-{TIKTOK_MAX_FPS} range"
            )

    variant = {
        "platform": platform,
        "aspect": _aspect(resolution, f"{platform}.resolution"),
        "resolution": list(resolution),
        "max_duration_seconds": max_duration,
        "disclosure_required": DISCLOSURE_REQUIRED,
        "title": title,
        "description": description,
        "thumbnail_suggestion": _THUMBNAIL_SUGGESTIONS[platform],
        "caption_sidecar": list(_CAPTION_SIDECARS),
    }
    if platform == "youtube_long":
        variant["shorts_max_duration_seconds"] = YOUTUBE_SHORTS_MAX_DURATION_SECONDS
    return variant


def variants(series_dir, text_limits=None):
    """Return ``{"youtube_long": {...}, "tiktok_short": {...}}`` for a series.

    ``text_limits`` is optional and caller-supplied, e.g.
    ``{"youtube_long": {"title": 100, "description": 5000}}``. Without it no
    title or description length is enforced (T-13 records no such limits).
    """
    series_dir = Path(series_dir)
    series = _load_json(series_dir / "series.json", "series.json")
    if not isinstance(series, dict):
        raise ValueError("series.json: top level must be an object")

    landscape, portrait = _resolution_pair(series)
    fps = _positive_number(_require(series, "fps"), "fps")
    _required_text(series, "format")
    duration = _duration_seconds(series_dir, series)

    return {
        "youtube_long": _variant(
            "youtube_long", landscape, None, duration, fps, series, text_limits
        ),
        "tiktok_short": _variant(
            "tiktok_short",
            portrait,
            TIKTOK_MAX_DURATION_SECONDS,
            duration,
            fps,
            series,
            text_limits,
        ),
    }
