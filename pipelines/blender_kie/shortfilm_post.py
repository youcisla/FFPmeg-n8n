"""Post-production for the local short film: timeline, captions, assembly, gate.

CLI:
    python shortfilm_post.py timeline  run=<run dir>
    python shortfilm_post.py captions  run=<run dir>
    python shortfilm_post.py assemble  run=<run dir>
    python shortfilm_post.py gate      run=<run dir>

Inputs are the files shortfilm.py and the narration step produced. Every stage
is offline: ffmpeg, the frozen timeline contract and the repo media gate only.
"""

import json
import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import media_gate
import timeline

FPS = 24
FPS_RATIONAL = [24, 1]
SHOT_IDS = [f"s{i:02d}" for i in range(1, 10)]
LOUDNESS_TARGET = -14.0
TRUE_PEAK = -1.5


def _ffmpeg(*args, cwd=None):
    exe = shutil.which("ffmpeg") or "ffmpeg"
    subprocess.run([exe, "-v", "error", "-y", *map(str, args)], check=True, cwd=cwd)


def _ffprobe_json(path, entries):
    exe = shutil.which("ffprobe") or "ffprobe"
    out = subprocess.check_output([exe, "-v", "error", "-count_frames",
                                   "-show_entries", entries, "-of", "json", str(path)])
    return json.loads(out)


def frame_count(path):
    data = _ffprobe_json(path, "stream=nb_read_frames:stream=width,height")
    return int(data["streams"][0]["nb_read_frames"]), int(data["streams"][0]["width"]), int(data["streams"][0]["height"])


def _duration(path):
    out = subprocess.check_output([shutil.which("ffprobe") or "ffprobe", "-v", "error",
                                   "-show_entries", "format=duration", "-of", "csv=p=0", str(path)])
    return float(out.strip())


def _silence(seconds, path, rate=22050):
    _ffmpeg("-f", "lavfi", "-i", f"anullsrc=r={rate}:cl=mono", "-t", f"{seconds:.3f}",
            "-c:a", "pcm_s16le", path)


def _sample_rate(path):
    exe = shutil.which("ffprobe") or "ffprobe"
    out = subprocess.check_output([exe, "-v", "error", "-select_streams", "a:0",
                                   "-show_entries", "stream=sample_rate", "-of", "csv=p=0", str(path)])
    return int(out.strip())


_KOKORO_SCRIPT = (
    "import sys, kokoro_onnx, soundfile as sf\n"
    "text, voice, speed, out, model, voices = sys.argv[1:7]\n"
    "k = kokoro_onnx.Kokoro(model, voices)\n"
    "samples, sr = k.create(text, voice=voice, speed=float(speed), lang='en-us')\n"
    "sf.write(out, samples, sr)\n"
)


def _kokoro_tts(text, wav, voice, speed, npx=None):
    # HyperFrames' tts bridge stopped resolving its own venv, so call kokoro-onnx directly
    # with the models it downloaded into the hyperframes cache.
    cache = Path.home() / ".cache" / "hyperframes" / "tts"
    python = (os.environ.get("KOKORO_PYTHON") or os.environ.get("HYPERFRAMES_PYTHON")
              or str(Path(os.environ.get("LOCALAPPDATA", "")) / "ffpmeg-kokoro-venv" / "Scripts" / "python.exe"))
    model = os.environ.get("KOKORO_MODEL") or str(cache / "models" / "kokoro-v1.0.onnx")
    voices = os.environ.get("KOKORO_VOICES") or str(cache / "voices" / "voices-v1.0.bin")
    for path in (python, model, voices):
        if not Path(path).exists():
            raise SystemExit(f"kokoro backend missing file: {path}")
    result = subprocess.run([python, "-c", _KOKORO_SCRIPT, text, voice, str(speed), str(wav), model, voices],
                            capture_output=True, text=True)
    if result.returncode != 0:
        raise SystemExit(f"kokoro tts failed: {result.stderr[-400:]}")


_ONES = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
         "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
         "sixteen", "seventeen", "eighteen", "nineteen")
_TENS = ("", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety")


def _below_thousand_words(value):
    if value < 20:
        return _ONES[value]
    if value < 100:
        tens, rest = divmod(value, 10)
        return _TENS[tens] + ("-" + _ONES[rest] if rest else "")
    hundreds, rest = divmod(value, 100)
    out = _ONES[hundreds] + " hundred"
    return out + (" " + _below_thousand_words(rest) if rest else "")


def _integer_words(value):
    if value == 0:
        return "zero"
    names = ((1_000_000_000, "billion"), (1_000_000, "million"), (1_000, "thousand"))
    groups = []
    for scale, name in names:
        count, value = divmod(value, scale)
        if count:
            groups.append(_below_thousand_words(count) + " " + name)
    if value:
        groups.append(_below_thousand_words(value))
    return " ".join(groups)


def _year_words(year):
    value = int(year)
    if value == 2000:
        return "two thousand"
    if 2000 < value < 2010:
        return "two thousand " + _ONES[value - 2000]
    if 1900 <= value < 2000:
        century = "nineteen"
    else:
        century = _below_thousand_words(value // 100)
    remainder = value % 100
    if remainder == 0:
        return century + " hundred"
    if remainder < 10:
        return century + " oh " + _ONES[remainder]
    return century + " " + _below_thousand_words(remainder)


def speech_input(text):
    """Pronunciation substitutions for speech only; captions keep the approved text."""
    out = re.sub(r"\bSasson\b", "Sass-on", text)
    out = re.sub(r"\bFY\s*((?:19|20)\d{2})\b",
                 lambda match: "fiscal year " + _year_words(match.group(1)), out)

    def year(match):
        return _year_words(match.group(0))

    out = re.sub(r"\b(?:19|20)\d{2}\b", year, out)

    def money(match):
        amount = int(match.group(1).replace(",", ""))
        scale = match.group(2)
        words = _integer_words(amount)
        if scale:
            words += " " + scale
        return words + " dollars"

    return re.sub(r"\$([0-9][0-9,]*)(?:\s*(thousand|million|billion))?", money, out,
                  flags=re.I)


def build_narration(run_dir, piper=None, voice=None, length_scale=1.06, sentence_silence=0.30,
                    gap=0.60, total=None, backend="piper", speed=0.92):
    """Synthesize each beat locally and lay them out, keeping existing beat starts."""
    run_dir = Path(run_dir)
    doc = json.loads((run_dir / "script.json").read_text(encoding="utf8"))
    out = run_dir / "narration"
    out.mkdir(exist_ok=True)
    sil = out / "silence"
    sil.mkdir(exist_ok=True)
    durations = {}
    npx = shutil.which("npx") or shutil.which("npx.cmd") or "npx"
    cache_path = run_dir / "narration_cache.json"
    cache = json.loads(cache_path.read_text(encoding="utf8")) if cache_path.exists() else {}
    if backend == "kokoro" and not voice:
        voice = "am_adam"
    for beat in doc["beats"]:
        wav = out / f"{beat['beat_id']}.wav"
        spoken = speech_input(beat["text"])
        key = {"text": beat["text"], "speech_text": spoken, "backend": backend,
               "voice": voice, "speed": speed}
        if wav.exists() and cache.get(beat["beat_id"]) == key:
            durations[beat["beat_id"]] = _duration(wav)
            continue
        if backend == "kokoro":
            _kokoro_tts(spoken, wav, voice, speed, npx)
        else:
            subprocess.run([str(piper), "--model", str(voice), "--length_scale", str(length_scale),
                            "--sentence_silence", str(sentence_silence), "--output_file", str(wav)],
                           input=spoken.encode("utf8"), check=True,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        cache[beat["beat_id"]] = key
        cache_path.write_text(json.dumps(cache, indent=1), encoding="utf8")
        durations[beat["beat_id"]] = _duration(wav)
    rate = _sample_rate(out / f"{doc['beats'][0]['beat_id']}.wav")
    timing_path = run_dir / "timing.json"
    previous = json.loads(timing_path.read_text(encoding="utf8")) if timing_path.exists() else None
    entries, beats = [], {}
    clock = 0.0
    order = [b["beat_id"] for b in doc["beats"]]
    for index, beat in enumerate(doc["beats"]):
        beat_id = beat["beat_id"]
        start = previous["beats"][beat_id]["start"] if previous else clock
        if previous and start < clock - 1e-6:
            raise SystemExit(f"{beat_id} no longer fits its slot: needs {clock:.3f}s, slots at {start:.3f}s")
        pad = start - clock
        if pad > 0.001:
            path = sil / f"pad_{beat_id}.wav"
            _silence(pad, path, rate)
            entries.append(path)
        elif pad < -0.001:
            raise SystemExit(f"{beat_id} overlaps the previous beat")
        wav = out / f"{beat_id}.wav"
        entries.append(wav)
        beats[beat_id] = {"start": round(start, 3), "end": round(start + durations[beat_id], 3),
                          "text": beat["text"], "claim_id": beat["claim_id"], "shot": beat["shot"]}
        clock = start + durations[beat_id]
        if index < len(order) - 1:
            if previous:
                nxt = previous["beats"][order[index + 1]]["start"]
                silence_seconds = nxt - clock
                if silence_seconds <= 0:
                    raise SystemExit(f"no room for the pause before {order[index + 1]}")
                path = sil / f"gap_{beat_id}.wav"
                _silence(silence_seconds, path, rate)
                entries.append(path)
                clock += silence_seconds
            else:
                path = sil / f"gap_{beat_id}.wav"
                _silence(gap, path, rate)
                entries.append(path)
                clock += gap
    total_target = total or (previous["total_seconds"] if previous else clock + 0.9)
    tail = total_target - clock
    if tail <= 0:
        raise SystemExit("no room for the closing tail")
    path = sil / "tail.wav"
    _silence(tail, path, rate)
    entries.append(path)
    listing = sil / "list.txt"
    listing.write_text("".join(f"file '{p.as_posix()}'\n" for p in entries), encoding="utf8")
    _ffmpeg("-f", "concat", "-safe", "0", "-i", listing, "-c", "copy", run_dir / "narration.wav")
    total = _duration(run_dir / "narration.wav")
    timing_path.write_text(json.dumps({
        "fps": FPS, "total_seconds": round(total, 3), "frames": round(total * FPS),
        "beats": beats}, indent=2), encoding="utf8")
    return {"total_seconds": round(total, 3), "frames": round(total * FPS), "beats": len(beats)}


def build_timeline(run_dir):
    run_dir = Path(run_dir)
    timing = json.loads((run_dir / "timing.json").read_text(encoding="utf8"))
    beats = []
    for beat_id, entry in timing["beats"].items():
        beats.append({
            "beat_id": beat_id,
            "start_frame": round(entry["start"] * FPS),
            "end_frame": round(entry["end"] * FPS),
            "text": entry["text"],
            "claim_id": entry["claim_id"],
        })
    beats.sort(key=lambda b: b["start_frame"])
    doc = {
        "schema": timeline.SCHEMA,
        "project": {"fps": FPS, "fps_rational": FPS_RATIONAL,
                    "total_frames": int(timing["frames"])},
        "beats": beats,
    }
    problems = timeline.validate(doc)
    if problems:
        raise SystemExit("timeline invalid: " + "; ".join(problems))
    (run_dir / "cinematic_timeline.json").write_text(json.dumps(doc, indent=1), encoding="utf8")
    return doc


_UNITS = {"zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
          "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13,
          "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18,
          "nineteen": 19, "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60,
          "seventy": 70, "eighty": 80, "ninety": 90}
_SCALES = {"thousand": 1000, "million": 1000000, "billion": 1000000000}
_FILLER = {"and", "dollars", "dollar"}


def _canon_tokens(tokens):
    """Collapse number phrases so 'fifty million dollars' equals '$50 million'."""
    import re
    cleaned = [t for t in (re.sub(r"[^a-z0-9$]", "", w.lower()) for w in tokens) if t]

    def starts(word):
        return (word in _UNITS or word == "hundred" or word in _SCALES
                or bool(re.fullmatch(r"\$?\d[\d,]*", word)))

    out, index = [], 0
    while index < len(cleaned):
        if not starts(cleaned[index]):
            out.append(("w", cleaned[index], index, index + 1))
            index += 1
            continue
        cursor = index
        total = 0
        current = 0
        while cursor < len(cleaned):
            word = cleaned[cursor]
            match = re.fullmatch(r"\$?(\d[\d,]*)", word)
            if match:
                current += int(match.group(1).replace(",", ""))
            elif word in _UNITS:
                current += _UNITS[word]
            elif word == "hundred":
                current = (current or 1) * 100
            elif word in _SCALES:
                total += (current or 1) * _SCALES[word]
                current = 0
            elif word in _FILLER:
                pass
            else:
                break
            cursor += 1
        out.append(("n", total + current, index, max(cursor, index + 1)))
        index = max(cursor, index + 1)
    return out


def align_words(run_dir, model_name="small.en"):
    """Align the approved script to the narration with a local ASR model."""
    import numpy as np
    from faster_whisper import WhisperModel

    run_dir = Path(run_dir)
    raw = subprocess.run([shutil.which("ffmpeg") or "ffmpeg", "-v", "error",
                          "-i", str(run_dir / "narration.wav"), "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, dtype=np.float32)
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segments, info = model.transcribe(audio, word_timestamps=True, beam_size=5, vad_filter=False)
    asr = [{"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)}
           for segment in segments for w in (segment.words or [])]
    (run_dir / "asr_words.json").write_text(json.dumps(asr, indent=1), encoding="utf8")

    import re
    script = []
    for beat in json.loads((run_dir / "script.json").read_text(encoding="utf8"))["beats"]:
        # Hyphens and punctuation split words, so "Twenty-five" aligns with "25".
        for clean in re.findall(r"[A-Za-z0-9$]+", beat["text"]):
            script.append({"beat_id": beat["beat_id"], "word": clean})

    left = _canon_tokens([s["word"] for s in script])
    right = _canon_tokens([a["word"] for a in asr])
    key_left = [(k, v) for k, v, _, _ in left]
    key_right = [(k, v) for k, v, _, _ in right]
    n, m = len(key_left), len(key_right)
    match, miss, gap = 2, -1, -1
    score = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        score[i][0] = score[i - 1][0] + gap
    for j in range(1, m + 1):
        score[0][j] = score[0][j - 1] + gap
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            same = match if key_left[i - 1] == key_right[j - 1] else miss
            score[i][j] = max(score[i - 1][j - 1] + same, score[i - 1][j] + gap, score[i][j - 1] + gap)
    pairs, dropped_right = [], []
    i, j = n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and score[i][j] == score[i - 1][j - 1] + (match if key_left[i - 1] == key_right[j - 1] else miss):
            if key_left[i - 1] == key_right[j - 1]:
                pairs.append((i - 1, j - 1))
            i -= 1
            j -= 1
        elif i > 0 and score[i][j] == score[i - 1][j] + gap:
            i -= 1
        else:
            dropped_right.append(j - 1)
            j -= 1
    pairs.reverse()

    words = [{"beat_id": s["beat_id"], "word": s["word"], "start": None, "end": None,
              "start_frame": None, "end_frame": None, "match": "unmatched"} for s in script]
    matched = 0
    for li, ri in pairs:
        kind, _, s0, s1 = left[li]
        _, _, a0, a1 = right[ri]
        start, end = asr[a0]["start"], asr[a1 - 1]["end"]
        if kind == "n":
            span = s1 - s0
            for k in range(span):
                a = start + (end - start) * k / span
                b = start + (end - start) * (k + 1) / span
                words[s0 + k].update(start=round(a, 3), end=round(b, 3),
                                     start_frame=round(a * FPS), end_frame=max(round(b * FPS), round(a * FPS) + 1),
                                     match="number_equivalent")
        else:
            words[s0].update(start=start, end=end, start_frame=round(start * FPS),
                             end_frame=max(round(end * FPS), round(start * FPS) + 1), match="exact")
        matched += s1 - s0
    extra = [asr[t]["word"] for ri in sorted(dropped_right) for t in range(right[ri][2], right[ri][3])]
    doc = {"engine": f"faster-whisper {model_name} int8, local, 0 USD", "fps": FPS,
           "asr_language": info.language,
           "script_words": len(script), "asr_words": len(asr), "matched_words": matched,
           "matched_fraction": round(matched / len(script), 4) if script else 0.0,
           "matched_note": ("matched_words counts script tokens covered by an alignment; an ASR "
                            "number token such as $50 expands to several script tokens, so "
                            "matched_words can exceed asr_words"),
           "missing": [w["word"] for w in words if w["match"] == "unmatched"],
           "extra_asr": extra, "words": words}
    (run_dir / "word_timestamps.json").write_text(json.dumps(doc, indent=1), encoding="utf8")
    return doc


DEFAULT_WIDTH = 1080
DEFAULT_HEIGHT = 1920
PORTRAIT_MARGIN = 220
LANDSCAPE_MARGIN = 48


def _episode_profile(run_dir):
    width, height = DEFAULT_WIDTH, DEFAULT_HEIGHT
    episode = Path(run_dir) / "episode.json"
    if episode.exists():
        data = json.loads(episode.read_text(encoding="utf8"))
        width = int(data.get("width", width))
        height = int(data.get("height", height))
    if width <= 0 or height <= 0:
        raise ValueError("episode raster must be positive")
    portrait = height >= width
    margin = PORTRAIT_MARGIN if portrait else LANDSCAPE_MARGIN
    return {"width": width, "height": height, "portrait": portrait,
            "margin_lr": margin, "margin_v": margin,
            "font_px": 54 if portrait else 42}


def _style_override(ass_text, width, height):
    """The frozen contract fixes structure, not type size. Vertical needs 62px."""
    portrait = height >= width
    margin = PORTRAIT_MARGIN if portrait else LANDSCAPE_MARGIN
    out = []
    for line in ass_text.splitlines():
        if line.startswith("Style: Default,"):
            fields = line.split(",")
            fields[2] = "54" if portrait else "42"
            fields[7] = "-1"
            fields[15] = "3"
            fields[16] = "0"
            fields[19] = str(margin)
            fields[20] = str(margin)
            fields[21] = str(margin)
            line = ",".join(fields)
        out.append(line)
    return "\n".join(out) + "\n"


def _glyph_factor(ch):
    if ch == " ":
        return 0.28
    if ch in "ilI.,:;'|!":
        return 0.28
    if ch in "ftjr()-":
        return 0.36
    if ch in "mwMW":
        return 0.88
    if ch.isupper():
        return 0.68
    if ch.isdigit() or ch == "$":
        return 0.58
    return 0.54


def measure_text_width(text, font_px):
    """Conservative deterministic Arial-like advance width in pixels."""
    if font_px <= 0:
        raise ValueError("font_px must be positive")
    return round(sum(_glyph_factor(ch) * font_px for ch in text), 3)


def _wrap(text, limit):
    lines, cur = [], ""
    for word in text.split():
        candidate = (cur + " " + word).strip()
        if len(candidate) > limit and cur:
            lines.append(cur)
            cur = word
        else:
            cur = candidate
    if cur:
        lines.append(cur)
    return lines


def _groups(text, limit):
    """Split text into balanced chunks that each wrap to at most two lines."""
    words = text.split()
    if len(words) <= 1:
        return [" ".join(words)]
    count = max(1, math.ceil(len(text) / (limit * 2)))
    target = math.ceil(len(text) / count)
    groups, current = [], []
    for word in words:
        candidate = " ".join(current + [word])
        if current and len(candidate) > target and len(groups) < count - 1:
            groups.append(" ".join(current))
            current = [word]
        else:
            current.append(word)
    if current:
        groups.append(" ".join(current))
    out = []
    for group in groups:
        if len(_wrap(group, limit)) > 2 and len(group.split()) > 1:
            out.extend(_groups(group, limit))
        else:
            out.append(group)
    return out


def _wrap_width(text, max_width_px, font_px):
    lines, cur = [], ""
    for word in text.split():
        candidate = (cur + " " + word).strip()
        if cur and measure_text_width(candidate, font_px) > max_width_px:
            lines.append(cur)
            cur = word
        else:
            cur = candidate
    if cur:
        lines.append(cur)
    return lines


def _groups_width(text, max_width_px, font_px):
    """Split text into balanced chunks that each wrap to at most two lines by width."""
    words = text.split()
    if len(words) <= 1:
        return [" ".join(words)]
    if len(_wrap_width(text, max_width_px, font_px)) <= 2:
        return [text]
    total = measure_text_width(text, font_px)
    target = total / 2
    best_index, best_delta, running = 1, None, 0.0
    for index in range(1, len(words)):
        running = measure_text_width(" ".join(words[:index]), font_px)
        delta = abs(running - target)
        if best_delta is None or delta < best_delta:
            best_index, best_delta = index, delta
    left = " ".join(words[:best_index])
    right = " ".join(words[best_index:])
    return _groups_width(left, max_width_px, font_px) + _groups_width(right, max_width_px, font_px)


def refit_for_burn(cues, limit=30, max_width_px=None, font_px=None):
    """Split cues so every burned caption is at most two lines at the delivery font size."""
    use_width = max_width_px is not None and font_px is not None

    def units(text):
        return measure_text_width(text, font_px) if use_width else len(text)

    def split(text):
        if use_width:
            return _groups_width(text, max_width_px, font_px)
        return _groups(text, limit)

    def wrap(text):
        if use_width:
            return _wrap_width(text, max_width_px, font_px)
        return _wrap(text, limit)

    out = []
    for cue in cues:
        groups = split(" ".join(cue["lines"]))
        start, end = int(cue["start_frame"]), int(cue["end_frame"])
        span = end - start
        total = sum(units(g) for g in groups) or 1
        bounds = [start]
        consumed = 0
        for group in groups[:-1]:
            consumed += units(group)
            bounds.append(start + round(span * consumed / total))
        bounds.append(end)
        for index in range(1, len(bounds) - 1):
            bounds[index] = max(bounds[index], bounds[index - 1] + 2)
        for group, a, b in zip(groups, bounds, bounds[1:]):
            out.append({"start_frame": a, "end_frame": b, "lines": wrap(group)})
    for previous, current in zip(out, out[1:]):
        if current["start_frame"] < previous["end_frame"]:
            raise SystemExit("refit produced overlapping cues")
    return out


def _parse_ass_time(value):
    match = re.fullmatch(r"\s*(\d+):(\d{2}):(\d{2})\.(\d{2})\s*", value)
    if not match:
        raise ValueError("malformed ASS timestamp: " + repr(value))
    hours, minutes, seconds, centis = (int(part) for part in match.groups())
    return ((hours * 60 + minutes) * 60 + seconds) * 100 + centis


def parse_ass_dialogues(ass_text):
    cues = []
    for line in ass_text.splitlines():
        if not line.startswith("Dialogue:"):
            continue
        parts = line.split(",", 9)
        if len(parts) != 10:
            raise ValueError("malformed ASS Dialogue line")
        raw = parts[9]
        plain = re.sub(r"\{[^}]*\}", " ", raw).replace("\\N", " ").replace("\\n", " ")
        words = re.findall(r"[a-z0-9$]+", plain.lower())
        cues.append({"start_cs": _parse_ass_time(parts[1]), "end_cs": _parse_ass_time(parts[2]),
                     "text": raw, "words": words})
    return cues


def _caption_words(text):
    return re.findall(r"[a-z0-9$]+", str(text).lower())


def profile_errors(ass_text, width, height):
    errors = []
    res_x = re.search(r"^PlayResX:\s*(\d+)\s*$", ass_text, re.M)
    res_y = re.search(r"^PlayResY:\s*(\d+)\s*$", ass_text, re.M)
    if not res_x or int(res_x.group(1)) != width:
        errors.append(f"ASS PlayResX must be {width}")
    if not res_y or int(res_y.group(1)) != height:
        errors.append(f"ASS PlayResY must be {height}")
    portrait = height >= width
    margin = PORTRAIT_MARGIN if portrait else LANDSCAPE_MARGIN
    font_px = 54 if portrait else 42
    style = next((line for line in ass_text.splitlines()
                  if line.startswith("Style: Default,")), None)
    if style is None:
        errors.append("ASS Default style missing")
    else:
        fields = style.split(",")
        if len(fields) < 22:
            errors.append("ASS Default style malformed")
        else:
            if fields[2] != str(font_px):
                errors.append(f"ASS font size must be {font_px} for {width}x{height}")
            if fields[21] != str(margin):
                errors.append(f"ASS MarginV must be {margin} for {width}x{height}")
            if fields[19] != str(margin) or fields[20] != str(margin):
                errors.append(f"ASS MarginL/R must be {margin} for {width}x{height}")
    return errors


def validate_ass_profile(ass_text, width, height):
    errors = profile_errors(ass_text, width, height)
    if errors:
        raise ValueError("; ".join(errors))


def validate_ass_captions(ass_text, transcript_beats, timeline_beats=None, tolerance_cs=6):
    """Compare decoded ASS words and cue boundaries to the approved transcript."""
    errors = []
    try:
        cues = parse_ass_dialogues(ass_text)
    except ValueError as error:
        return [str(error)]
    if not cues:
        return ["ASS contains no Dialogue cues"]
    previous_end = -1
    for index, cue in enumerate(cues, start=1):
        if cue["start_cs"] >= cue["end_cs"]:
            errors.append(f"cue {index} has non-positive duration")
        if previous_end >= 0 and cue["start_cs"] < previous_end:
            errors.append(f"cue {index} overlaps the previous cue")
        if not cue["words"]:
            errors.append(f"cue {index} has no words")
        previous_end = cue["end_cs"]
    expected = []
    for beat in transcript_beats:
        expected.extend(_caption_words(beat.get("text", "")))
    actual = [word for cue in cues for word in cue["words"]]
    if actual != expected:
        errors.append(
            f"caption words differ from approved transcript "
            f"(captions {len(actual)} words, transcript {len(expected)})")
    if timeline_beats is not None:
        windows = []
        for beat in timeline_beats:
            words = _caption_words(beat.get("text", ""))
            if not words:
                continue
            start_cs = round(int(beat["start_frame"]) * 100 / FPS)
            end_cs = round(int(beat["end_frame"]) * 100 / FPS)
            windows.append((beat.get("beat_id"), start_cs, end_cs, words))
        for index, cue in enumerate(cues, start=1):
            if not any(cue["start_cs"] >= start - tolerance_cs
                       and cue["end_cs"] <= end + tolerance_cs
                       for _bid, start, end, _words in windows):
                errors.append(
                    f"cue {index} [{cue['start_cs']}cs-{cue['end_cs']}cs] falls outside "
                    "the approved beat boundaries")
        for beat_id, start, end, words in windows:
            assigned = [cue for cue in cues
                        if cue["start_cs"] >= start - tolerance_cs
                        and cue["end_cs"] <= end + tolerance_cs]
            if not assigned:
                errors.append(f"beat {beat_id} has no burned caption")
                continue
            if abs(assigned[0]["start_cs"] - start) > tolerance_cs:
                errors.append(f"cue starts outside the approved beat boundaries for {beat_id}")
            if abs(assigned[-1]["end_cs"] - end) > tolerance_cs:
                errors.append(f"cue ends outside the approved beat boundaries for {beat_id}")
            beat_actual = [word for cue in assigned for word in cue["words"]]
            if beat_actual != words:
                errors.append(f"beat {beat_id} caption words differ from approved transcript")
    return errors


def build_captions(run_dir):
    run_dir = Path(run_dir)
    profile = _episode_profile(run_dir)
    doc = json.loads((run_dir / "cinematic_timeline.json").read_text(encoding="utf8"))
    cues = timeline.build_cues(doc)
    (run_dir / "subtitles.srt").write_text(timeline.to_srt(cues, FPS_RATIONAL), encoding="utf8")
    # Re-split from the beat text, not from the contract's 2x42 cues, so each burned
    # caption is balanced and never a stray one-word line.
    beat_cues = [{"start_frame": b["start_frame"], "end_frame": b["end_frame"], "lines": [b["text"]]}
                 for b in doc["beats"] if b["text"]]
    max_width = profile["width"] - 2 * profile["margin_lr"]
    burn = refit_for_burn(beat_cues, max_width_px=max_width, font_px=profile["font_px"])
    ass = timeline.to_ass(burn, FPS_RATIONAL, width=profile["width"], height=profile["height"],
                          margin_lr=profile["margin_lr"], margin_v=profile["margin_v"])
    styled = _style_override(ass, profile["width"], profile["height"])
    validate_ass_profile(styled, profile["width"], profile["height"])
    script_path = run_dir / "script.json"
    if script_path.exists():
        script = json.loads(script_path.read_text(encoding="utf8"))
        transcript = script.get("beats") or [b for b in doc["beats"] if b["text"]]
        caption_errors = validate_ass_captions(styled, transcript, doc["beats"])
        if caption_errors:
            raise SystemExit("captions invalid: " + "; ".join(caption_errors))
    (run_dir / "subtitles.ass").write_text(styled, encoding="utf8")
    gaps = timeline.gaps(doc)
    return {"cues": cues, "gaps": gaps, "profile": profile}


def _concat(run_dir, shot_paths, out_path, expected_frames):
    # The concat demuxer drops a frame at a boundary on some builds; the concat filter
    # re-bases timestamps and keeps the count exact, which caption frame indices depend on.
    inputs = []
    for path in shot_paths:
        inputs += ["-i", path]
    graph = "".join(f"[{i}:v]" for i in range(len(shot_paths)))
    graph += f"concat=n={len(shot_paths)}:v=1:a=0[out]"
    _ffmpeg(*inputs, "-filter_complex", graph, "-map", "[out]",
            "-r", str(FPS), "-fps_mode", "cfr",
            "-c:v", "libx264", "-preset", "medium", "-crf", "16",
            "-pix_fmt", "yuv420p", "-an", out_path)
    got, _w, _h = frame_count(out_path)
    if got != expected_frames:
        raise SystemExit(f"concat produced {got} frames, expected {expected_frames}")
    return out_path


def _loudnorm_json(path):
    probe = subprocess.run([shutil.which("ffmpeg") or "ffmpeg", "-hide_banner", "-nostats",
                            "-i", str(path), "-af", "loudnorm=print_format=json",
                            "-f", "null", "-"], capture_output=True, text=True, check=True)
    text = probe.stderr
    return json.loads(text[text.rfind("{"):text.rfind("}") + 1])


def _loudnorm(src, dst):
    measured = _loudnorm_json(src)
    # Kokoro peaks sit high relative to loudness; a gentle compressor keeps the linear
    # loudnorm pass able to reach the target without breaching the true-peak ceiling.
    pre = "acompressor=threshold=-20dB:ratio=3:attack=8:release=140:makeup=2,"
    filt = (pre + f"loudnorm=I={LOUDNESS_TARGET}:TP={TRUE_PEAK}:LRA=11:"
            f"measured_I={measured['input_i']}:measured_TP={measured['input_tp']}:"
            f"measured_LRA={measured['input_lra']}:measured_thresh={measured['input_thresh']}:"
            f"offset={measured['target_offset']}:linear=true")
    _ffmpeg("-i", src, "-af", filt, "-ar", "48000", dst)
    result = _loudnorm_json(dst)
    if abs(float(result["input_i"]) - LOUDNESS_TARGET) > 0.5:
        dyn = pre + f"loudnorm=I={LOUDNESS_TARGET}:TP={TRUE_PEAK}:LRA=11"
        _ffmpeg("-i", src, "-af", dyn, "-ar", "48000", dst)
        measured["fallback"] = "dynamic"
    return measured


def _episode_shots(run_dir):
    """Shot specs from episode.json when a run has one, else the Blockbuster SHOTS."""
    episode = Path(run_dir) / "episode.json"
    if episode.exists():
        return json.loads(episode.read_text(encoding="utf8"))["shots"]
    import shortfilm
    return shortfilm.SHOTS


def _parse_rate(value):
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    if isinstance(value, str) and "/" in value:
        numerator, denominator = value.split("/", 1)
        try:
            top, bottom = float(numerator), float(denominator)
        except ValueError:
            return None
        return top / bottom if bottom else None
    return None


def _probe_shot(path):
    data = _ffprobe_json(
        path,
        "stream=codec_type,nb_read_frames,width,height,r_frame_rate,avg_frame_rate")
    streams = [s for s in data.get("streams", []) if s.get("codec_type") == "video"]
    if len(streams) != 1:
        raise ValueError("expected one video stream")
    stream = streams[0]
    rates = [rate for rate in (
        _parse_rate(stream.get("r_frame_rate")), _parse_rate(stream.get("avg_frame_rate")))
        if rate is not None and rate > 0]
    if not rates or max(rates) - min(rates) > 1e-3:
        raise ValueError("mixed or missing frame rates")
    return {"frames": int(stream["nb_read_frames"]), "width": int(stream["width"]),
            "height": int(stream["height"]), "fps": rates[0]}


def validate_shot_intervals(shots):
    errors = []
    cursor = 0
    for shot in shots:
        shot_id = shot.get("shot_id", "?")
        start, end = int(shot["start"]), int(shot["end"])
        if end <= start:
            errors.append(f"{shot_id} has non-positive frame interval {start}-{end}")
        if start != cursor:
            errors.append(f"{shot_id} interval starts at {start}, expected {cursor} "
                          "(gap or overlap)")
        cursor = end
    return errors


def validate_shot_probes(shots, probes, width=None, height=None, fps=FPS):
    errors = []
    total = 0
    for shot, info in zip(shots, probes):
        shot_id = shot.get("shot_id", "?")
        expected_frames = int(shot["end"]) - int(shot["start"])
        if info["frames"] != expected_frames:
            errors.append(f"{shot_id} has {info['frames']} frames, expected {expected_frames}")
        if width is not None and (info["width"], info["height"]) != (width, height):
            errors.append(f"{shot_id} raster {info['width']}x{info['height']} "
                          f"does not match declared {width}x{height}")
        if abs(info["fps"] - fps) > 0.01:
            errors.append(f"{shot_id} fps {info['fps']} does not match {fps}")
        total += info["frames"]
    expected_total = sum(int(s["end"]) - int(s["start"]) for s in shots)
    if total != expected_total:
        errors.append(f"total frames {total} do not match declared {expected_total}")
    return errors


def _validate_renders(run_dir, specs, paths, width=None, height=None, fps=FPS):
    errors = validate_shot_intervals(specs)
    probes = []
    for path in paths:
        try:
            probes.append(_probe_shot(path))
        except Exception as error:  # noqa: BLE001 - report every bad shot
            errors.append(f"{path.name}: {error}")
    if len(probes) == len(specs):
        errors.extend(validate_shot_probes(specs, probes, width, height, fps))
        timeline_path = Path(run_dir) / "cinematic_timeline.json"
        if timeline_path.exists():
            doc = json.loads(timeline_path.read_text(encoding="utf8"))
            declared = (doc.get("project") or {}).get("total_frames")
            actual = sum(info["frames"] for info in probes)
            if declared is not None and int(declared) != actual:
                errors.append(f"timeline total {declared} does not match rendered {actual}")
    if errors:
        raise SystemExit("shot validation failed: " + "; ".join(errors))
    return [info["frames"] for info in probes]


def inspect_decoded_burn(run_dir, tolerance_cs=6):
    run_dir = Path(run_dir)
    profile = _episode_profile(run_dir)
    ass_path = run_dir / "subtitles.ass"
    captioned = run_dir / "final_captioned.mp4"
    errors = []
    if not ass_path.exists():
        errors.append("subtitles.ass missing")
    if not captioned.exists():
        errors.append("final_captioned.mp4 missing")
    if errors:
        raise SystemExit("burned caption validation failed: " + "; ".join(errors))
    ass_text = ass_path.read_text(encoding="utf8")
    errors.extend(profile_errors(ass_text, profile["width"], profile["height"]))
    doc = json.loads((run_dir / "cinematic_timeline.json").read_text(encoding="utf8"))
    beats = [b for b in doc.get("beats", []) if b.get("text")]
    errors.extend(validate_ass_captions(ass_text, beats, doc.get("beats"), tolerance_cs))
    info = None
    try:
        info = _probe_shot(captioned)
    except Exception as error:  # noqa: BLE001
        errors.append(f"final_captioned.mp4 probe failed: {error}")
    if info is not None:
        if (info["width"], info["height"]) != (profile["width"], profile["height"]):
            errors.append(f"final_captioned raster {info['width']}x{info['height']} "
                          f"does not match {profile['width']}x{profile['height']}")
        if abs(info["fps"] - FPS) > 0.01:
            errors.append(f"final_captioned fps {info['fps']} does not match {FPS}")
        expected_frames = (doc.get("project") or {}).get("total_frames")
        if expected_frames is not None and info["frames"] != int(expected_frames):
            errors.append(f"final_captioned frames {info['frames']} do not match "
                          f"timeline {expected_frames}")
    ffmpeg = shutil.which("ffmpeg") or "ffmpeg"
    decoded = subprocess.run(
        [ffmpeg, "-v", "error", "-xerror", "-i", str(captioned), "-f", "null", "-"],
        capture_output=True, text=True)
    if decoded.returncode != 0 or decoded.stderr.strip():
        errors.append("final_captioned decode failed: " + decoded.stderr.strip()[:200])
    if errors:
        raise SystemExit("burned caption validation failed: " + "; ".join(errors))
    return {"cues": len(parse_ass_dialogues(ass_text)),
            "frames": info["frames"] if info else None,
            "width": profile["width"], "height": profile["height"], "decoded": True}


SAMPLE_RATE = 48000


def validate_mix_levels(speech_db, bed_db, duck_db=6.0):
    errors = []
    if speech_db - bed_db < 18.0:
        errors.append("bed must start at least 18 dB below speech")
    if duck_db < 0 or duck_db > 6.0:
        errors.append("duck must stay within 0-6 dB")
    return errors


def mix_filter_graph(events, speech_level_db=0.0, sample_rate=SAMPLE_RATE, duck_db=6.0):
    if not events:
        raise ValueError("at least one cleared sound source is required")
    if duck_db < 0 or duck_db > 6.0:
        raise ValueError("duck must stay within 0-6 dB")
    for event in events:
        if not event.get("cleared"):
            raise ValueError("sound source is not cleared")
        if event.get("role", "cue") == "bed":
            target = float(event.get("gain_db", -24.0))
            if target > -18.0:
                raise ValueError("bed must start at least 18 dB below speech")
            if "trim_db" not in event:
                raise ValueError("bed event needs measured trim_db")
    chains = [f"[0:a]aresample={sample_rate},asplit=2[sp][sc]"]
    beds, cues = [], []
    for index, event in enumerate(events, start=1):
        start = float(event.get("start", 0.0))
        end = event.get("end")
        trim = f"atrim=start={start:.3f}" + (f":end={float(end):.3f}" if end is not None else "")
        delay_samples = int(round(start * sample_rate))
        if event.get("role", "cue") == "bed":
            gain = float(event["trim_db"])
        else:
            gain = float(event.get("gain_db", 0.0))
        label = f"[e{index}]"
        chains.append(
            f"[{index}:a]aresample={sample_rate},{trim},asetpts=PTS-STARTPTS,"
            f"adelay={delay_samples}S:all=1,volume={gain}dB{label}")
        (beds if event.get("role", "cue") == "bed" else cues).append(label)
    mix_inputs = ["[sp]"]
    if beds:
        if len(beds) == 1:
            chains.append(f"{beds[0]}anull[bed]")
        else:
            chains.append(f"{''.join(beds)}amix=inputs={len(beds)}:normalize=0[bed]")
        threshold_db = float(speech_level_db) - 2.0 * float(duck_db)
        chains.append(f"[bed][sc]sidechaincompress=threshold={threshold_db:.1f}dB:ratio=2:"
                      "attack=20:release=250:makeup=1[bedduck]")
        mix_inputs.append("[bedduck]")
    mix_inputs.extend(cues)
    chains.append(f"{''.join(mix_inputs)}amix=inputs={len(mix_inputs)}:"
                  "normalize=0:duration=first[mix]")
    return ";".join(chains)


def verify_aac_decode(path):
    data = _ffprobe_json(path, "stream=codec_name,codec_type")
    streams = [s for s in data.get("streams", []) if s.get("codec_type") == "audio"]
    if not streams or streams[0].get("codec_name") != "aac":
        raise ValueError("expected an AAC audio stream")
    ffmpeg = shutil.which("ffmpeg") or "ffmpeg"
    decoded = subprocess.run([ffmpeg, "-v", "error", "-xerror", "-i", str(path), "-f", "null", "-"],
                             capture_output=True, text=True)
    if decoded.returncode != 0 or decoded.stderr.strip():
        raise ValueError("AAC decode failed: " + decoded.stderr.strip()[:200])
    return True


def mix_sound(run_dir, events, duck_db=6.0):
    run_dir = Path(run_dir)
    if not (run_dir / "timing.json").exists():
        raise SystemExit("timing lock must exist before mixing sound")
    speech = run_dir / "narration.wav"
    if not speech.exists():
        raise SystemExit("narration.wav missing")
    if not events:
        raise ValueError("at least one cleared sound source is required")
    speech_db = float(_loudnorm_json(speech)["input_i"])
    if not math.isfinite(speech_db):
        raise ValueError("speech loudness could not be measured")
    prepared = []
    levels = {"speech_db": round(speech_db, 2), "beds": []}
    for event in events:
        path = Path(event["path"])
        if not event.get("cleared"):
            raise ValueError("sound source is not cleared")
        if not path.exists():
            raise FileNotFoundError("sound source missing: " + str(path))
        item = {**event, "path": str(path)}
        if item.get("role", "cue") == "bed":
            target = float(item.get("gain_db", -24.0))
            if target > -18.0:
                raise ValueError("bed must start at least 18 dB below speech")
            source_db = float(_loudnorm_json(path)["input_i"])
            if not math.isfinite(source_db):
                raise ValueError("bed loudness could not be measured")
            trim_db = speech_db + target - source_db
            item["trim_db"] = round(trim_db, 3)
            levels["beds"].append({
                "path": str(path), "source_db": round(source_db, 2),
                "target_relative_db": target, "trim_db": round(trim_db, 2),
            })
        prepared.append(item)
    graph = mix_filter_graph(prepared, speech_level_db=speech_db, duck_db=duck_db)
    raw = run_dir / "narration_mix_raw.wav"
    args = ["-i", str(speech)]
    for event in prepared:
        args += ["-i", event["path"]]
    _ffmpeg(*args, "-filter_complex", graph, "-map", "[mix]", "-ar", str(SAMPLE_RATE),
            "-ac", "2", raw)
    norm = run_dir / "narration_mix_norm.wav"
    measured = _loudnorm(raw, norm)
    aac = run_dir / "narration_mix.m4a"
    _ffmpeg("-i", norm, "-c:a", "aac", "-b:a", "192k", "-ar", str(SAMPLE_RATE),
            "-movflags", "+faststart", aac)
    verify_aac_decode(aac)
    return {"raw": raw, "normalized": norm, "aac": aac,
            "loudness_measured": measured, "filter": graph, "levels": levels}


def assemble(run_dir, mixed_narration=None):
    run_dir = Path(run_dir)
    profile = _episode_profile(run_dir)
    specs = _episode_shots(run_dir)
    shots = [run_dir / "renders" / f"{s['shot_id']}.mp4" for s in specs]
    missing = [str(p) for p in shots if not p.exists()]
    if missing:
        raise SystemExit("missing shot renders: " + ", ".join(missing))
    counts = _validate_renders(run_dir, specs, shots,
                               profile["width"], profile["height"])
    size = (profile["width"], profile["height"])
    video = _concat(run_dir, shots, run_dir / "video.mp4", sum(counts))
    norm = run_dir / "narration_norm.wav"
    narration = Path(mixed_narration) if mixed_narration else run_dir / "narration.wav"
    measured = _loudnorm(narration, norm)
    final = run_dir / "final.mp4"
    duration = sum(counts) / FPS
    # apad, not -shortest: the narration is 10 ms shorter than the picture and -shortest
    # would drop the last frame.
    _ffmpeg("-i", video, "-i", norm, "-map", "0:v:0", "-map", "1:a:0", "-af", "apad",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-t", f"{duration:.6f}", "-movflags", "+faststart", final)
    captioned = run_dir / "final_captioned.mp4"
    # A drive letter inside the ass filter breaks ffmpeg's option parser; run from the
    # run directory and pass a bare filename instead.
    _ffmpeg("-i", "final.mp4", "-vf", "ass=subtitles.ass",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart",
            "final_captioned.mp4", cwd=run_dir)
    return {"shots": counts, "total_frames": sum(counts), "size": size,
            "loudness_measured": measured}


def build_animatic(run_dir):
    """Assemble the 540x960 draft renders into the animatic, using the final audio."""
    run_dir = Path(run_dir)
    specs = _episode_shots(run_dir)
    shots = [run_dir / "renders_draft" / f"{s['shot_id']}.mp4" for s in specs]
    missing = [str(p) for p in shots if not p.exists()]
    if missing:
        raise SystemExit("missing draft renders: " + ", ".join(missing))
    counts = _validate_renders(run_dir, specs, shots)
    _concat(run_dir, shots, run_dir / "animatic_video.mp4", sum(counts))
    _ffmpeg("-i", "animatic_video.mp4", "-i", "narration_norm.wav", "-map", "0:v:0", "-map", "1:a:0",
            "-af", "apad", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
            "-t", f"{sum(counts) / FPS:.6f}", "-movflags", "+faststart", "animatic.mp4", cwd=run_dir)
    return {"shots": counts, "frames": sum(counts), "seconds": round(sum(counts) / FPS, 3)}


def manifest(run_dir):
    import hashlib
    run_dir = Path(run_dir)

    def digest(path):
        h = hashlib.sha256()
        with open(path, "rb") as handle:
            for block in iter(lambda: handle.read(1 << 20), b""):
                h.update(block)
        return h.hexdigest()

    import shortfilm
    shots = []
    for shot in _episode_shots(run_dir):
        path = run_dir / "renders" / f"{shot['shot_id']}.mp4"
        frames, width, height = frame_count(path)
        shots.append({
            "shot_id": shot["shot_id"], "env": shot["env"], "beat": shot["beat"],
            "start_frame": shot["start"], "end_frame": shot["end"],
            "frames": frames, "width": width, "height": height,
            "file": str(path.relative_to(run_dir).as_posix()),
            "bytes": path.stat().st_size, "sha256": digest(path),
        })
    total = sum(s["frames"] for s in shots)
    script_path = run_dir / "script.json"
    script_doc = json.loads(script_path.read_text(encoding="utf8")) if script_path.exists() else {}
    voice = script_doc.get("voice") or {"engine": "piper", "model": "en_US-ryan-high", "cost_usd": 0}
    doc = {
        "schema": "ffpmeg.render_manifest/v1",
        "toolchain": {"renderer": "hyperframes@0.10.36", "three": "vendored r187",
                      "gsap": "vendored 3.15.0",
                      "ffmpeg_masters": "8.1.1-full_build (build string as it stood when the "
                                        "masters were encoded; not recorded in the artifacts)",
                      "ffmpeg_measured_with": "9.1-full_build",
                      "ffmpeg_note": ("winget replaced 8.1.1 with 9.1 during the run; the claim that "
                                      "the masters were encoded by 8.1.1 cannot be proven from the "
                                      "files, only that they decode cleanly under 9.1")},
        "project": {"fps": FPS, "width": shots[0]["width"], "height": shots[0]["height"],
                    "total_frames": total, "duration_seconds": round(total / FPS, 6)},
        "voice": voice,
        "shots": shots,
        "narration": {"file": "narration.wav", "sha256": digest(run_dir / "narration.wav")},
        "masters": {
            name: {"sha256": digest(run_dir / name), "bytes": (run_dir / name).stat().st_size}
            for name in ("final.mp4", "final_captioned.mp4", "animatic.mp4")
            if (run_dir / name).exists()
        },
        "captions": {"srt": digest(run_dir / "subtitles.srt"),
                     "ass": digest(run_dir / "subtitles.ass")},
        "media_generation_cost_usd": 0,
        "cloud_rendering_cost_usd": 0,
    }
    (run_dir / "render_manifest.json").write_text(json.dumps(doc, indent=1), encoding="utf8")
    return doc


def _short_holds(path, min_seconds=0.5, noise_db=-60):
    """List holds shorter than the gate's freeze threshold, so 'none' is interpretable."""
    import re
    proc = subprocess.run([shutil.which("ffmpeg") or "ffmpeg", "-hide_banner", "-nostats",
                           "-i", str(path), "-vf", f"freezedetect=n={noise_db}dB:d={min_seconds}",
                           "-f", "null", "-"], capture_output=True, text=True)
    starts = [float(m) for m in re.findall(r"freeze_start:\s*([0-9.]+)", proc.stderr)]
    ends = [float(m) for m in re.findall(r"freeze_end:\s*([0-9.]+)", proc.stderr)]
    holds = []
    for index, start in enumerate(starts):
        end = ends[index] if index < len(ends) else None
        holds.append({"start": round(start, 3), "end": None if end is None else round(end, 3),
                      "duration": None if end is None else round(end - start, 3)})
    return holds


def gate(run_dir):
    run_dir = Path(run_dir)
    doc = json.loads((run_dir / "cinematic_timeline.json").read_text(encoding="utf8"))
    cues = timeline.build_cues(doc)
    report = media_gate.inspect(run_dir / "final_captioned.mp4", fps=FPS, caption_cues=cues)
    ass = (run_dir / "subtitles.ass").read_text(encoding="utf8")
    report["captions"] = {
        "srt_cues": len(cues), "srt_source": "timeline.build_cues(cinematic_timeline.json)",
        "burned_cues": sum(1 for line in ass.splitlines() if line.startswith("Dialogue:")),
        "burn_source": "shortfilm_post.refit_for_burn",
        "coverage_measured_on": "srt cues",
    }
    report["thresholds"] = {
        "freeze": {"noise_db": media_gate.FREEZE_NOISE_DB,
                   "min_seconds": media_gate.FREEZE_MIN_SECONDS,
                   "note": "the freeze list above only contains holds at or above this threshold"},
        "silence": {"noise_db": media_gate.SILENCE_NOISE_DB,
                    "min_seconds": media_gate.SILENCE_MIN_SECONDS},
        "black": {"pixel_threshold": media_gate.BLACK_PIXEL_THRESHOLD,
                  "picture_threshold": 0.98,
                  "min_seconds": media_gate.BLACK_MIN_SECONDS},
        "loudness": {"filter": f"loudnorm=I={media_gate.LOUDNESS_TARGET_LUFS}:"
                               f"TP={media_gate.TRUE_PEAK_MAX_DBTP}:LRA=11"},
    }
    report["caption_coverage_note"] = ("coverage is measured on the SRT cues derived from the "
                                       "timeline; media_gate names its span field 'speech_frames', "
                                       "which is the cue span, not an ASR speech count")
    holds = _short_holds(run_dir / "final_captioned.mp4")
    report["holds_below_freeze_threshold"] = holds
    lengths = [h["duration"] for h in holds if h["duration"]]
    if lengths:
        report["holds_note"] = (f"Deliberate near-static compositions hold for "
                                f"{min(lengths):.2f}-{max(lengths):.2f} s. They are listed here so an "
                                f"empty freeze list is not read as 'no static stretches'.")
    else:
        report["holds_note"] = ("No near-static holds below the freeze threshold were detected; "
                                "the picture keeps moving between cuts.")
    (run_dir / "media_quality_report.json").write_text(json.dumps(report, indent=1), encoding="utf8")
    try:
        report["burn_validation"] = inspect_decoded_burn(run_dir)
    except SystemExit as error:
        report.setdefault("findings", []).append(str(error))
    (run_dir / "media_quality_report.json").write_text(json.dumps(report, indent=1), encoding="utf8")
    return report


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[1]
    args = dict(a.split("=", 1) for a in argv[2:] if "=" in a)
    run_dir = Path(args.get("run", ".")).resolve()
    if cmd == "narration":
        piper = args.get("piper") or os.environ.get("PIPER_BIN")
        legacy_piper = args.get("backend") == "piper" or (
            "backend" not in args and bool(piper))
        backend = args.get("backend", "piper" if legacy_piper else "kokoro")
        voice = args.get("voice") or (None if backend == "kokoro" else os.environ.get("PIPER_VOICE"))
        if backend == "kokoro":
            voice = voice or "am_adam"
        elif not piper or not voice:
            raise SystemExit("set PIPER_BIN and PIPER_VOICE, or pass piper= and voice=")
        print(json.dumps(build_narration(run_dir, piper, voice,
                                         length_scale=float(args.get("scale", 1.06)),
                                         total=float(args["total"]) if "total" in args else None,
                                         backend=backend, speed=float(args.get("speed", 0.92)))))
        return 0
    if cmd == "align":
        doc = align_words(run_dir, args.get("model", "small.en"))
        print(json.dumps({"matched": doc["matched_words"], "fraction": doc["matched_fraction"],
                          "missing": doc["missing"], "extra": doc["extra_asr"]}))
        return 0
    if cmd == "timeline":
        doc = build_timeline(run_dir)
        print(json.dumps({"beats": len(doc["beats"]), "frames": doc["project"]["total_frames"]}))
        return 0
    if cmd == "captions":
        info = build_captions(run_dir)
        print(json.dumps({"cues": len(info["cues"]), "gaps": info["gaps"]}))
        return 0
    if cmd == "assemble":
        mixed = args.get("narration")
        if not mixed and args.get("mix") == "1":
            mixed = str(run_dir / "narration_mix_norm.wav")
        print(json.dumps(assemble(run_dir, mixed_narration=mixed), indent=1))
        return 0
    if cmd == "mix":
        events_path = args.get("events")
        if not events_path:
            raise SystemExit("mix requires events=<json list of cleared sources>")
        events = json.loads(Path(events_path).read_text(encoding="utf8"))
        result = mix_sound(run_dir, events, duck_db=float(args.get("duck_db", 6.0)))
        print(json.dumps({
            "aac": str(result["aac"]),
            "normalized": str(result["normalized"]),
            "raw": str(result["raw"]),
            "levels": result["levels"],
            "filter": result["filter"],
        }, indent=1))
        return 0
    if cmd == "animatic":
        print(json.dumps(build_animatic(run_dir)))
        return 0
    if cmd == "manifest":
        doc = manifest(run_dir)
        print(json.dumps({"shots": len(doc["shots"]), "frames": doc["project"]["total_frames"]}))
        return 0
    if cmd == "gate":
        report = gate(run_dir)
        print(json.dumps(report.get("findings", []), indent=1))
        return 0
    print("unknown command: " + cmd)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
