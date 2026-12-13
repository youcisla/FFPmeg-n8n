"""Compose deterministic per-platform publishing metadata for one series.

Offline only: reads ``series.json`` (and ``cinematic.ir.json`` for duration),
validates against the platform rules verified in
``docs/RESEARCH-REGISTER-2026-12-10.md`` section D T-13, and returns
JSON-serializable data. No encoding, upload, publishing or network.

``series.json`` fields:
  - ``resolution``: either ``[width, height]`` or
    ``{"landscape": [...], "portrait": [...]}``; each output variant must match
    its own aspect.
  - ``fps``: positive number; the TikTok variant must fall in the API's
    23-60 fps range (T-13).
  - ``format``: non-empty string (container/format label).
  - ``title`` / ``description``: optional strings, checked against the
    platform-published length limits below.
  - ``duration_seconds``: optional; otherwise the duration is the sum of the
    cinematic IR shots, then ``segments * segment_seconds``.
"""

from __future__ import annotations

import json
from pathlib import Path

# T-13: YouTube Shorts are capped at 180 s; long form carries no Shorts cap.
# T-13: TikTok Content Posting API accepts up to 600 s, 360-4096 px, 23-60 fps.
TIKTOK_MAX_DURATION_SECONDS = 600
TIKTOK_MIN_FPS = 23
TIKTOK_MAX_FPS = 60

# Platform-published text limits (YouTube Help; TikTok Content Posting API).
TEXT_LIMITS = {
    "youtube_long": {"title": 100, "description": 5000},
    "tiktok_short": {"title": 150, "description": 2200},
}

# T-13: realistic synthetic content requires AI disclosure on both platforms.
DISCLOSURE_REQUIRED = True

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


def _oriented(dims, field, landscape):
    width, height = dims
    if landscape and width <= height:
        raise ValueError(f"{field}: {width}x{height} is not landscape (16:9)")
    if not landscape and height <= width:
        raise ValueError(f"{field}: {width}x{height} is not portrait (9:16)")
    return dims


def _resolution_pair(series):
    value = _require(series, "resolution")
    if isinstance(value, dict):
        landscape = _oriented(
            _dims(value.get("landscape"), "resolution.landscape"), "resolution.landscape", True
        )
        portrait = _oriented(
            _dims(value.get("portrait"), "resolution.portrait"), "resolution.portrait", False
        )
        return landscape, portrait
    if isinstance(value, (list, tuple)):
        # shortcut: one source resolution serves its own orientation and is
        # transposed for the other; pass a mapping when both outputs are
        # deliberate composition choices.
        width, height = _dims(value, "resolution")
        if width == height:
            raise ValueError("resolution: square is neither landscape nor portrait")
        return ([width, height], [height, width]) if width > height else ([height, width], [width, height])
    raise ValueError("resolution: must be [width, height] or {'landscape': [...], 'portrait': [...]}")


def _duration_seconds(series_dir, series):
    if "duration_seconds" in series:
        return _positive_number(series["duration_seconds"], "duration_seconds")

    ir_path = series_dir / "cinematic.ir.json"
    if ir_path.is_file():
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


def _variant(platform, aspect, resolution, max_duration, duration, fps, series):
    title = _optional_text(series, "title")
    description = _optional_text(series, "description")
    limits = TEXT_LIMITS[platform]

    if title is not None and len(title) > limits["title"]:
        raise ValueError(
            f"title: {len(title)} characters exceeds {platform} limit of {limits['title']}"
        )
    if description is not None and len(description) > limits["description"]:
        raise ValueError(
            f"description: {len(description)} characters exceeds {platform} "
            f"limit of {limits['description']}"
        )
    if max_duration is not None and duration > max_duration:
        raise ValueError(
            f"duration_seconds: {duration:g} exceeds {platform} limit of {max_duration}"
        )
    if platform == "tiktok_short" and not TIKTOK_MIN_FPS <= fps <= TIKTOK_MAX_FPS:
        raise ValueError(
            f"fps: {fps:g} outside TikTok {TIKTOK_MIN_FPS}-{TIKTOK_MAX_FPS} range"
        )

    return {
        "platform": platform,
        "aspect": aspect,
        "resolution": list(resolution),
        "max_duration_seconds": max_duration,
        "disclosure_required": DISCLOSURE_REQUIRED,
        "title": title,
        "description": description,
        "thumbnail_suggestion": _THUMBNAIL_SUGGESTIONS[platform],
        "caption_sidecar": list(_CAPTION_SIDECARS),
    }


def variants(series_dir):
    """Return ``{"youtube_long": {...}, "tiktok_short": {...}}`` for a series."""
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
            "youtube_long", "16:9", landscape, None, duration, fps, series
        ),
        "tiktok_short": _variant(
            "tiktok_short",
            "9:16",
            portrait,
            TIKTOK_MAX_DURATION_SECONDS,
            duration,
            fps,
            series,
        ),
    }
