"""Frozen timeline-v1 contract: validation, cues, gaps, SRT and ASS.

Frames are integers. ``fps`` is the nominal integer rate; ``fps_rational`` is
the exact rate (for example 24 and [24000, 1001] for 23.976 fps).
"""

import math
import re

SCHEMA = "ffpmeg.timeline/v1"
LINE_MAX = 42
MAX_LINES = 2
MIN_CUE_SECONDS = 1.0
MAX_CUE_SECONDS = 6.0


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def _rational(doc):
    num, den = doc["project"]["fps_rational"]
    return int(num), int(den)


def _round_half_up(numerator, denominator):
    """round(numerator / denominator) for non-negative integers."""
    return (2 * numerator + denominator) // (2 * denominator)


def _seconds_ms(frames, num, den):
    return _round_half_up(frames * den * 1000, num)


def _seconds_cs(frames, num, den):
    return _round_half_up(frames * den * 100, num)


def validate(doc):
    """Return every contract violation in *doc* as a list of messages."""
    if not isinstance(doc, dict):
        return ["document must be an object"]

    errors = []
    if doc.get("schema") != SCHEMA:
        errors.append(f"schema must be {SCHEMA!r}, got {doc.get('schema')!r}")

    total = None
    project = doc.get("project")
    if not isinstance(project, dict):
        errors.append("project must be an object")
    else:
        fps = project.get("fps")
        if not _is_int(fps) or fps <= 0:
            errors.append("project.fps must be a positive integer")

        rational = project.get("fps_rational")
        if (
            not isinstance(rational, (list, tuple))
            or len(rational) != 2
            or not all(_is_int(part) and part > 0 for part in rational)
        ):
            errors.append("project.fps_rational must be [num, den] positive integers")
        elif _is_int(fps) and fps > 0:
            num, den = rational
            divisor = math.gcd(num, den)
            num, den = num // divisor, den // divisor
            if den == 1:
                matches = num == fps
            else:
                # Nominal integer rate: accept rates within half a frame of it.
                matches = 2 * abs(num - fps * den) < den
            if not matches:
                errors.append(
                    f"project.fps_rational {list(rational)} does not reduce to fps {fps}"
                )

        total = project.get("total_frames")
        if not _is_int(total) or total <= 0:
            errors.append("project.total_frames must be a positive integer")
            total = None

    beats = doc.get("beats")
    if not isinstance(beats, list):
        errors.append("beats must be a list")
        return errors

    previous = []
    for index, beat in enumerate(beats):
        where = f"beat[{index}]"
        if not isinstance(beat, dict):
            errors.append(f"{where} must be an object")
            continue

        beat_id = beat.get("beat_id")
        if not isinstance(beat_id, str) or not beat_id:
            errors.append(f"{where}.beat_id must be a non-empty string")
        else:
            where = f"beat {beat_id}"

        start = beat.get("start_frame")
        end = beat.get("end_frame")
        start_ok = _is_int(start)
        end_ok = _is_int(end)
        if not start_ok:
            errors.append(f"{where}.start_frame must be an integer")
        if not end_ok:
            errors.append(f"{where}.end_frame must be an integer")
        if start_ok and end_ok:
            if start < 0:
                errors.append(f"{where}.start_frame must be >= 0")
            if start >= end:
                errors.append(f"{where}.start_frame must be less than end_frame")
            if total is not None and end > total:
                errors.append(
                    f"{where}.end_frame {end} exceeds total_frames {total}"
                )
        if not isinstance(beat.get("text"), str):
            errors.append(f"{where}.text must be a string")

        timings = beat.get("word_timings")
        if timings is not None:
            if not isinstance(timings, list):
                errors.append(f"{where}.word_timings must be a list")
            else:
                for word_index, timing in enumerate(timings):
                    spot = f"{where}.word_timings[{word_index}]"
                    if not isinstance(timing, dict):
                        errors.append(f"{spot} must be an object")
                        continue
                    word = timing.get("word")
                    if not isinstance(word, str) or not word:
                        errors.append(f"{spot}.word must be a non-empty string")
                    word_start = timing.get("start_frame")
                    word_end = timing.get("end_frame")
                    if not _is_int(word_start) or not _is_int(word_end):
                        errors.append(f"{spot} frames must be integers")
                        continue
                    if word_start >= word_end:
                        errors.append(f"{spot}.start_frame must be less than end_frame")
                    if start_ok and end_ok and not (
                        start <= word_start and word_end <= end
                    ):
                        errors.append(f"{spot} lies outside its beat bounds")

        if start_ok and end_ok and start >= 0 and total is not None and end <= total:
            for prior_id, prior_start, prior_end in previous:
                if start < prior_end and prior_start < end:
                    errors.append(f"{where} overlaps beat {prior_id}")
                    break
            previous.append((beat_id or where, start, end))

    return errors


def _word_tokens(text, limit=LINE_MAX):
    """Split source text into tokens carrying exact source offsets."""
    tokens = []
    for match in re.finditer(r"\S+", text):
        first = True
        for start in range(match.start(), match.end(), limit):
            chunk = text[start : min(start + limit, match.end())]
            tokens.append(
                {
                    "text": chunk,
                    "start": start,
                    "end": start + len(chunk),
                    "space": first,
                }
            )
            first = False
    return tokens


def _render(tokens):
    rendered = tokens[0]["text"]
    for token in tokens[1:]:
        rendered += (" " if token["space"] else "") + token["text"]
    return rendered


def _wrap_tokens(tokens, limit=LINE_MAX):
    """Greedy wrap; each line records its token range and source offsets."""
    raw_lines = []
    current = []
    current_len = 0
    for token in tokens:
        if not current:
            current = [token]
            current_len = len(token["text"])
            continue
        extra = len(token["text"]) + (1 if token["space"] else 0)
        if current_len + extra <= limit:
            current.append(token)
            current_len += extra
        else:
            raw_lines.append(current)
            current = [token]
            current_len = len(token["text"])
    if current:
        raw_lines.append(current)
    return [
        {
            "tokens": group,
            "text": _render(group),
            "start": group[0]["start"],
            "end": group[-1]["end"],
        }
        for group in raw_lines
    ]


def _line_groups(lines, count):
    """Group wrapped lines into *count* cues of at most MAX_LINES lines."""
    groups = []
    base, extra = divmod(len(lines), count)
    offset = 0
    for index in range(count):
        size = base + (1 if index < extra else 0)
        groups.append(lines[offset : offset + size])
        offset += size
    return groups


def _split_lines(lines, count):
    """Split lines at token boundaries into *count* single-line cues."""
    line_tokens = [line["tokens"] for line in lines]
    allocation = [1] * len(lines)
    remaining = count - len(lines)
    while remaining > 0:
        choices = [
            index
            for index, tokens in enumerate(line_tokens)
            if allocation[index] < len(tokens)
        ]
        if not choices:
            break
        index = max(
            choices, key=lambda item: (len(line_tokens[item]) / allocation[item], item)
        )
        allocation[index] += 1
        remaining -= 1

    groups = []
    for tokens, parts in zip(line_tokens, allocation):
        base, extra = divmod(len(tokens), parts)
        offset = 0
        for part in range(parts):
            size = base + (1 if part < extra else 0)
            piece = tokens[offset : offset + size]
            groups.append(
                {
                    "tokens": piece,
                    "text": _render(piece),
                    "start": piece[0]["start"],
                    "end": piece[-1]["end"],
                }
            )
            offset += size
    return groups


def _boundaries(start, end, count):
    frames = end - start
    return [start + _round_half_up(frames * index, count) for index in range(count + 1)]


def build_cues(doc):
    """Build monotonic cues from beat text only."""
    num, den = _rational(doc)
    total = int(doc["project"]["total_frames"])
    min_frames = -(-num // den)  # frames needed for 1.0 second
    cues = []
    beats = sorted(doc["beats"], key=lambda beat: (beat["start_frame"], beat["end_frame"]))
    for position, beat in enumerate(beats):
        text = beat["text"]
        tokens = _word_tokens(text)
        if not tokens:
            continue

        start = int(beat["start_frame"])
        end = int(beat["end_frame"])
        frames = end - start
        lines = _wrap_tokens(tokens)

        # Minimum cues needed to keep every cue at or below 6 seconds.
        max_frames = max(1, 6 * num // den)
        time_cues = max(1, -(-frames // max_frames))
        text_cues = math.ceil(len(lines) / MAX_LINES)
        count = max(text_cues, time_cues)
        # A cue must contain at least one word or word chunk and one frame.
        available = sum(len(line["tokens"]) for line in lines)
        count = min(count, available, frames)
        if count <= 0:
            continue
        if count < text_cues:
            raise ValueError(
                f"beat {beat['beat_id']}: text does not fit 2 lines "
                f"within {frames} frame(s)"
            )

        if count >= len(lines):
            groups = [[line] for line in _split_lines(lines, count)]
        else:
            groups = _line_groups(lines, count)

        edges = _boundaries(start, end, count)
        beat_cues = []
        for index, group in enumerate(groups):
            source_start = 0 if index == 0 else group[0]["start"]
            source_end = (
                len(text) if index + 1 == len(groups) else groups[index + 1][0]["start"]
            )
            beat_cues.append(
                {
                    "start_frame": edges[index],
                    "end_frame": edges[index + 1],
                    "lines": [line["text"] for line in group],
                    "text": text[source_start:source_end],
                }
            )

        # Enforce the 1 s cue floor by extending into silence, never into a
        # following cue or cue-producing beat.
        next_limit = total
        for following in beats[position + 1 :]:
            if following["text"].split():
                next_limit = int(following["start_frame"])
                break
        for cue_index, cue in enumerate(beat_cues):
            if cue["end_frame"] - cue["start_frame"] >= min_frames:
                continue
            limit = (
                beat_cues[cue_index + 1]["start_frame"]
                if cue_index + 1 < len(beat_cues)
                else next_limit
            )
            cue["end_frame"] = min(cue["start_frame"] + min_frames, limit)
            if cue["end_frame"] - cue["start_frame"] < min_frames:
                raise ValueError(
                    f"beat {beat['beat_id']}: cue at frame {cue['start_frame']} "
                    "cannot reach 1.0 s without overlap"
                )

        cues.extend(beat_cues)
    return cues


def gaps(doc, threshold_seconds=0.7):
    """Report silent frames above *threshold_seconds*, never filling them."""
    num, den = _rational(doc)
    found = []

    def add(kind, beat_ids, start, end):
        milliseconds = _seconds_ms(end - start, num, den)
        seconds = milliseconds / 1000.0
        if seconds > threshold_seconds:
            found.append(
                {
                    "kind": kind,
                    "beat_ids": beat_ids,
                    "start_frame": start,
                    "end_frame": end,
                    "seconds": seconds,
                }
            )

    beats = sorted(doc["beats"], key=lambda beat: (beat["start_frame"], beat["end_frame"]))
    for beat in beats:
        timings = beat.get("word_timings") or []
        if timings:
            cursor = int(beat["start_frame"])
            for timing in sorted(
                timings, key=lambda item: (item["start_frame"], item["end_frame"])
            ):
                word_start = int(timing["start_frame"])
                word_end = int(timing["end_frame"])
                if word_start > cursor:
                    add("inside", [beat["beat_id"]], cursor, word_start)
                cursor = max(cursor, word_end)
            if int(beat["end_frame"]) > cursor:
                add("inside", [beat["beat_id"]], cursor, int(beat["end_frame"]))

    for current, following in zip(beats, beats[1:]):
        add(
            "between",
            [current["beat_id"], following["beat_id"]],
            int(current["end_frame"]),
            int(following["start_frame"]),
        )

    found.sort(key=lambda gap: (gap["start_frame"], gap["end_frame"]))
    return found


def _check_monotonic(times, unit):
    previous_end = 0
    for index, (start, end) in enumerate(times, start=1):
        if end < start:
            raise ValueError(f"cue {index} ends before it starts after {unit} rounding")
        if start < previous_end:
            raise ValueError(f"cue {index} is not monotonic after {unit} rounding")
        previous_end = end


def _srt_timestamp(milliseconds):
    hours, rest = divmod(milliseconds, 3_600_000)
    minutes, rest = divmod(rest, 60_000)
    seconds, millis = divmod(rest, 1000)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d},{millis:03d}"


def to_srt(cues, fps_rational):
    """Render cues as SRT with millisecond timestamps."""
    num, den = int(fps_rational[0]), int(fps_rational[1])
    times = [
        (
            _seconds_ms(int(cue["start_frame"]), num, den),
            _seconds_ms(int(cue["end_frame"]), num, den),
        )
        for cue in cues
    ]
    _check_monotonic(times, "millisecond")
    blocks = []
    for index, (cue, (start, end)) in enumerate(zip(cues, times), start=1):
        body = "\n".join(cue["lines"])
        blocks.append(
            f"{index}\n{_srt_timestamp(start)} --> {_srt_timestamp(end)}\n{body}"
        )
    return "\n\n".join(blocks) + ("\n" if blocks else "")


def _ass_timestamp(centiseconds):
    hours, rest = divmod(centiseconds, 360_000)
    minutes, rest = divmod(rest, 6000)
    seconds, centis = divmod(rest, 100)
    return f"{hours}:{minutes:02d}:{seconds:02d}.{centis:02d}"


def _escape_ass(text):
    return (
        text.replace("\\", "\\\\")
        .replace("{", "\\{")
        .replace("}", "\\}")
    )


def to_ass(cues, fps_rational, width=1920, height=1080, margin_lr=60, margin_v=48):
    """Render cues as ASS; vertical 1080x1920 needs a safe bottom margin."""
    if width == 1080 and height == 1920 and margin_v < 120:
        raise ValueError("vertical 1080x1920 ASS requires margin_v >= 120")

    num, den = int(fps_rational[0]), int(fps_rational[1])
    times = [
        (
            _seconds_cs(int(cue["start_frame"]), num, den),
            _seconds_cs(int(cue["end_frame"]), num, den),
        )
        for cue in cues
    ]
    _check_monotonic(times, "centisecond")

    header = [
        "[Script Info]",
        "ScriptType: v4.00+",
        f"PlayResX: {width}",
        f"PlayResY: {height}",
        "WrapStyle: 0",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, "
        "OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, "
        "ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
        "MarginR, MarginV, Encoding",
        "Style: Default,Arial,16,&H00FFFFFF,&H000000FF,&H00000000,&H64000000,"
        f"0,0,0,0,100,100,0,0,1,1,0,2,{margin_lr},{margin_lr},{margin_v},1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    events = []
    for cue, (start, end) in zip(cues, times):
        text = r"\N".join(_escape_ass(line) for line in cue["lines"])
        events.append(
            f"Dialogue: 0,{_ass_timestamp(start)},{_ass_timestamp(end)},"
            f"Default,,0,0,0,,{text}"
        )
    return "\n".join(header + events) + "\n"
