"""Offline media gate (IMP-E5): measure a finished file, never score it.

Every field comes from local ffprobe/ffmpeg. A finding pairs a measured value or interval
with one of the documented thresholds below; it is evidence for a human or a later repair
step, not a verdict. Freeze intervals are reported as measurements with no claim about intent.

Only the standard library and the ffmpeg/ffprobe binaries are used; no provider is called.
"""

import json
import math
import re
import subprocess
from pathlib import Path

# Documented thresholds. Change them here, not at a call site.
BLACK_MIN_SECONDS = 0.5
BLACK_PIXEL_THRESHOLD = 0.10
FREEZE_NOISE_DB = -60
FREEZE_MIN_SECONDS = 2.0
SILENCE_NOISE_DB = -35
SILENCE_MIN_SECONDS = 0.4
LOUDNESS_TARGET_LUFS = -14.0
LOUDNESS_TOLERANCE_LUFS = 2.0
TRUE_PEAK_MAX_DBTP = -1.0
AV_DRIFT_LIMIT_MS = 50.0
CAPTION_GAP_MIN_FRAMES = 1

# One ffmpeg/ffprobe call must finish within this budget; a hung binary fails the gate.
SUBPROCESS_TIMEOUT_SECONDS = 300

FINDING_CODES = (
    "decode_error",
    "black_frames",
    "long_freeze",
    "silence_gap",
    "loudness_out_of_target",
    "loudness_unmeasured",
    "true_peak_high",
    "av_drift",
    "caption_gap",
)

_SEVERITY = {
    "decode_error": "error",
    "black_frames": "warning",
    "long_freeze": "info",
    "silence_gap": "warning",
    "loudness_out_of_target": "warning",
    "loudness_unmeasured": "warning",
    "true_peak_high": "warning",
    "av_drift": "warning",
    "caption_gap": "warning",
}

_PROBE_ENTRIES = (
    "index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,"
    "nb_read_frames,nb_frames,duration,sample_rate,channels,pix_fmt"
)


class MediaError(RuntimeError):
    """The input cannot be read as media."""


def _run(command):
    # ffprobe rejects -nostdin, so DEVNULL gives the same no-tty guarantee for both tools.
    try:
        return subprocess.run(command, capture_output=True, text=True,
                              encoding="utf-8", errors="replace",
                              stdin=subprocess.DEVNULL,
                              timeout=SUBPROCESS_TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired:
        raise MediaError(
            f"{command[0]} timed out after {SUBPROCESS_TIMEOUT_SECONDS} s") from None


def _input(source):
    # Explicit file: protocol keeps a path such as -evil.mp4 from parsing as an option.
    return "file:" + str(Path(source).resolve())


def _first_line(text):
    for line in (text or "").splitlines():
        if line.strip():
            return line.strip()
    return ""


def _number(value):
    if value in (None, "", "N/A"):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) else None


def _integer(value):
    number = _number(value)
    return int(number) if number is not None else None


def _seconds(value):
    number = _number(value)
    return round(number, 3) if number is not None else None


def _ratio(value):
    numerator, _, denominator = str(value or "0/1").partition("/")
    try:
        numerator = float(numerator)
        denominator = float(denominator or 1)
    except ValueError:
        return None
    return round(numerator / denominator, 3) if denominator else None


def _probe(source, fps_fallback):
    result = _run([
        "ffprobe", "-v", "error", "-count_frames",
        "-show_entries", "stream=" + _PROBE_ENTRIES,
        "-show_entries", "format=duration", "-of", "json", _input(source),
    ])
    if result.returncode != 0:
        raise MediaError(
            f"ffprobe cannot read {source}: {_first_line(result.stderr)}")
    try:
        data = json.loads(result.stdout)
    except ValueError:
        raise MediaError(f"ffprobe returned no JSON for {source}") from None
    streams = data.get("streams") or []
    if not streams:
        raise MediaError(f"{source}: no media streams")
    container_seconds = _seconds((data.get("format") or {}).get("duration"))
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    return _video_info(video, fps_fallback), _audio_info(audio, container_seconds), \
        container_seconds


def _video_info(stream, fps_fallback):
    if stream is None:
        return None
    fps = (_ratio(stream.get("r_frame_rate"))
           or _ratio(stream.get("avg_frame_rate")) or fps_fallback)
    frames = _integer(stream.get("nb_read_frames"))
    if frames is None:
        frames = _integer(stream.get("nb_frames"))
    duration = _seconds(stream.get("duration"))
    if duration is None and frames and fps:
        duration = round(frames / fps, 3)
    return {
        "codec": stream.get("codec_name"),
        "width": stream.get("width"),
        "height": stream.get("height"),
        "fps": fps,
        "frames": frames,
        "duration": duration,
        "pix_fmt": stream.get("pix_fmt"),
    }


def _audio_info(stream, container_seconds):
    if stream is None:
        return None
    return {
        "codec": stream.get("codec_name"),
        "sample_rate": _integer(stream.get("sample_rate")),
        "channels": stream.get("channels"),
        "duration": _seconds(stream.get("duration")) or container_seconds,
    }


def _ffmpeg(source, *args):
    return _run(["ffmpeg", "-hide_banner", "-nostdin", "-i", _input(source), *args])


def _decode_errors(source):
    result = _run(["ffmpeg", "-hide_banner", "-nostdin", "-v", "error", "-xerror",
                   "-i", _input(source), "-f", "null", "-"])
    lines = [line.strip() for line in (result.stderr or "").splitlines() if line.strip()]
    return {"count": len(lines), "first_lines": lines[:5],
            "exit_code": result.returncode}


def _interval(start, end, label):
    if end is None or end <= start:
        raise MediaError(
            f"{label} produced an unusable interval {start!r}..{end!r}")
    return {"start": round(start, 3), "end": round(end, 3),
            "duration": round(end - start, 3)}


def _detect_intervals(source, output_args, start_name, end_name, duration, label):
    result = _ffmpeg(source, "-v", "info", *output_args, "-f", "null", "-")
    if result.returncode != 0:
        raise MediaError(
            f"{label} failed with exit code {result.returncode}: "
            f"{_first_line(result.stderr)}")
    log = (result.stdout or "") + (result.stderr or "")
    events = re.findall(
        rf"({start_name}|{end_name}):\s*(-?[\d.]+)", log)
    intervals = []
    pending = None
    for name, value in events:
        value = float(value)
        if name == start_name:
            if pending is not None:
                # Two starts in a row: close the first at the second.
                intervals.append(_interval(pending, value, label))
            pending = value
        elif pending is not None:
            intervals.append(_interval(pending, value, label))
            pending = None
    if pending is not None:
        # The run reaches EOF; close it at the last measured duration.
        if duration is None:
            raise MediaError(
                f"{label}: duration unknown, cannot close an open interval")
        intervals.append(_interval(pending, duration, label))
    return intervals


def _black(source, video_duration):
    return _detect_intervals(
        source,
        ("-vf", f"blackdetect=d={BLACK_MIN_SECONDS}:pic_th=0.98:"
                f"pix_th={BLACK_PIXEL_THRESHOLD}", "-an"),
        "black_start", "black_end", video_duration, "blackdetect")


def _freeze(source, video_duration):
    # Freeze intervals are measurements only; nothing here infers intent.
    return _detect_intervals(
        source,
        ("-vf", f"freezedetect=n={FREEZE_NOISE_DB}dB:d={FREEZE_MIN_SECONDS}", "-an"),
        "freeze_start", "freeze_end", video_duration, "freezedetect")


def _silence(source, audio_duration):
    return _detect_intervals(
        source,
        ("-af", f"silencedetect=noise={SILENCE_NOISE_DB}dB:d={SILENCE_MIN_SECONDS}",
         "-vn"),
        "silence_start", "silence_end", audio_duration, "silencedetect")


def _loudness(source):
    result = _ffmpeg(
        source, "-v", "info", "-af",
        f"loudnorm=I={LOUDNESS_TARGET_LUFS}:TP={TRUE_PEAK_MAX_DBTP}:LRA=11:"
        "print_format=json", "-f", "null", "-")
    if result.returncode != 0:
        raise MediaError(
            f"loudnorm failed with exit code {result.returncode}: "
            f"{_first_line(result.stderr)}")
    log = (result.stdout or "") + (result.stderr or "")
    block = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", log, re.S)
    if not block:
        return None
    try:
        data = json.loads(block.group(0))
    except ValueError:
        return None
    return {
        "integrated_lufs": _number(data.get("input_i")),
        "lra": _number(data.get("input_lra")),
        "true_peak_dbtp": _number(data.get("input_tp")),
    }


def _cue_frames(cue, total_frames):
    if not isinstance(cue, dict):
        raise MediaError(f"caption cue {cue!r}: expected an object with frame bounds")
    bounds = []
    for name in ("start_frame", "end_frame"):
        value = cue.get(name)
        if isinstance(value, bool) or not isinstance(value, int):
            raise MediaError(f"caption cue {cue!r}: {name} must be an integer")
        bounds.append(value)
    start, end = bounds
    if start < 0:
        raise MediaError(f"caption cue {cue!r}: start_frame is negative")
    if start >= end:
        raise MediaError(f"caption cue {cue!r}: start_frame must be below end_frame")
    if total_frames is not None and end > total_frames:
        raise MediaError(
            f"caption cue {cue!r}: end_frame exceeds the {total_frames}-frame video")
    return start, end


def _caption_coverage(cues, total_frames=None):
    """Coverage of the cue span, plus coverage of the whole video when frames are known.

    Each cue is a frame range that carries a caption. The cue span runs from the first cue
    start to the last cue end; covered frames are the union of the cue ranges and the
    uncovered ranges are the gaps between them inside that span. fraction and
    uncovered_ranges describe that span only; video_coverage divides the same covered
    frames by the video's total frame count. Cues outside the video, negative, empty or
    reversed raise MediaError instead of inflating coverage.
    """
    ranges = sorted(_cue_frames(cue, total_frames) for cue in cues)
    if not ranges:
        return {"fraction": None, "coverage_scope": "cue_span",
                "video_coverage": 0.0 if total_frames else None,
                "covered_frames": 0, "speech_frames": 0, "uncovered_ranges": []}
    merged = [list(ranges[0])]
    for start, end in ranges[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    covered = sum(end - start for start, end in merged)
    speech = merged[-1][1] - merged[0][0]
    uncovered = [{"start_frame": merged[index][1], "end_frame": merged[index + 1][0]}
                 for index in range(len(merged) - 1)]
    assert covered <= speech
    assert total_frames is None or covered <= total_frames
    return {"fraction": round(min(covered / speech, 1.0), 4) if speech else None,
            "coverage_scope": "cue_span",
            "video_coverage": (round(min(covered / total_frames, 1.0), 4)
                               if total_frames else None),
            "covered_frames": covered, "speech_frames": speech,
            "uncovered_ranges": uncovered}


def _finding(code, detail):
    return {"code": code, "severity": _SEVERITY[code], "detail": detail}


def _interval_text(label, interval):
    return (f"{label} {interval['start']:.3f}-{interval['end']:.3f} s "
            f"({interval['duration']:.3f} s)")


def _findings(decoded, black, freeze, silence, loudness, drift_ms, coverage,
              has_audio):
    findings = []
    if decoded["exit_code"]:
        first = decoded["first_lines"][0] if decoded["first_lines"] else "no stderr"
        findings.append(_finding(
            "decode_error",
            f"decode exited with code {decoded['exit_code']}; "
            f"{decoded['count']} error line(s); first: {first}"))
    elif decoded["count"]:
        findings.append(_finding(
            "decode_error",
            f"{decoded['count']} decode error line(s); first: {decoded['first_lines'][0]}"))
    for interval in black:
        findings.append(_finding("black_frames", _interval_text("black", interval)))
    for interval in freeze:
        findings.append(_finding("long_freeze", _interval_text("freeze", interval)))
    for interval in silence:
        findings.append(_finding("silence_gap", _interval_text("silence", interval)))
    if has_audio and (loudness is None or loudness["integrated_lufs"] is None):
        findings.append(_finding(
            "loudness_unmeasured",
            "loudness could not be measured (no finite integrated value)"))
    if loudness and loudness["integrated_lufs"] is not None:
        low = LOUDNESS_TARGET_LUFS - LOUDNESS_TOLERANCE_LUFS
        high = LOUDNESS_TARGET_LUFS + LOUDNESS_TOLERANCE_LUFS
        value = loudness["integrated_lufs"]
        if abs(value - LOUDNESS_TARGET_LUFS) > LOUDNESS_TOLERANCE_LUFS:
            findings.append(_finding(
                "loudness_out_of_target",
                f"integrated {value:.2f} LUFS outside {low:.1f}..{high:.1f} LUFS"))
    if loudness and loudness["true_peak_dbtp"] is not None \
            and loudness["true_peak_dbtp"] > TRUE_PEAK_MAX_DBTP:
        findings.append(_finding(
            "true_peak_high",
            f"true peak {loudness['true_peak_dbtp']:.2f} dBTP above "
            f"{TRUE_PEAK_MAX_DBTP:.1f} dBTP"))
    if drift_ms is not None and abs(drift_ms) > AV_DRIFT_LIMIT_MS:
        findings.append(_finding(
            "av_drift",
            f"audio duration minus video duration = {drift_ms:.3f} ms "
            f"(limit {AV_DRIFT_LIMIT_MS:.1f} ms)"))
    if coverage:
        for gap in coverage["uncovered_ranges"]:
            frames = gap["end_frame"] - gap["start_frame"]
            if frames >= CAPTION_GAP_MIN_FRAMES:
                findings.append(_finding(
                    "caption_gap",
                    f"caption gap frames {gap['start_frame']}..{gap['end_frame']} "
                    f"({frames} frames)"))
    return findings


def inspect(path, fps=None, caption_cues=None):
    """Measure one media file and return the report described in the module docstring.

    caption_coverage reports "coverage_scope": "cue_span": its fraction and gaps cover only
    the span from the first cue to the last. video_coverage divides the covered frames by
    the video's total frame count when that count is known, so a short cue inside a long
    video cannot look like full coverage. Cues must be integer frame ranges inside the
    video; invalid cues raise MediaError naming the cue.

    Raises MediaError when the file cannot be read, a stream duration cannot be measured,
    or a detector fails; a failed measurement never looks like "none found".
    """
    source = Path(path)
    if not source.is_file():
        raise MediaError(f"cannot read {source}")
    video, audio, _container = _probe(source, fps)
    if video and video["duration"] is None:
        raise MediaError(f"{source}: video duration cannot be measured")
    if audio and audio["duration"] is None:
        raise MediaError(f"{source}: audio duration cannot be measured")
    total_frames = video["frames"] if video else None
    if total_frames is None and video and video["fps"]:
        total_frames = round(video["fps"] * video["duration"])
    coverage = (_caption_coverage(caption_cues, total_frames)
                if caption_cues is not None else None)
    decoded = _decode_errors(source)
    black = _black(source, video["duration"]) if video else []
    freeze = _freeze(source, video["duration"]) if video else []
    silence = _silence(source, audio["duration"]) if audio else []
    loudness = _loudness(source) if audio else None
    drift_ms = None
    if video and audio:
        drift_ms = round((audio["duration"] - video["duration"]) * 1000.0, 3)
    return {
        "path": str(source),
        "streams": {"video": video, "audio": audio},
        "decode_errors": decoded,
        "black": black,
        "freeze": freeze,
        "silence": silence,
        "loudness": loudness,
        "av_drift_ms": drift_ms,
        "caption_coverage": coverage,
        "findings": _findings(decoded, black, freeze, silence, loudness, drift_ms,
                              coverage, audio is not None),
    }
