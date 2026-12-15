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
import os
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


def build_narration(run_dir, piper=None, voice=None, length_scale=1.06, sentence_silence=0.30,
                    gap=0.60, total=None, backend="piper", speed=1.0):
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
    for beat in doc["beats"]:
        wav = out / f"{beat['beat_id']}.wav"
        key = {"text": beat["text"], "backend": backend, "voice": voice, "speed": speed}
        if wav.exists() and cache.get(beat["beat_id"]) == key:
            durations[beat["beat_id"]] = _duration(wav)
            continue
        if backend == "kokoro":
            _kokoro_tts(beat["text"], wav, voice, speed, npx)
        else:
            subprocess.run([str(piper), "--model", str(voice), "--length_scale", str(length_scale),
                            "--sentence_silence", str(sentence_silence), "--output_file", str(wav)],
                           input=beat["text"].encode("utf8"), check=True,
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


def _style_override(ass_text, width, height):
    """The frozen contract fixes structure, not type size. Vertical needs 62px."""
    out = []
    for line in ass_text.splitlines():
        if line.startswith("Style: Default,"):
            fields = line.split(",")
            fields[2] = "54" if height > width else "42"
            fields[7] = "-1"
            fields[15] = "3"
            fields[16] = "0"
            fields[21] = "220" if height > width else "48"
            line = ",".join(fields)
        out.append(line)
    return "\n".join(out) + "\n"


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
    import math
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


def refit_for_burn(cues, limit=30):
    """Split cues so every burned caption is at most two lines at the delivery font size."""
    out = []
    for cue in cues:
        groups = _groups(" ".join(cue["lines"]), limit)
        start, end = int(cue["start_frame"]), int(cue["end_frame"])
        span = end - start
        total = sum(len(g) for g in groups) or 1
        bounds = [start]
        consumed = 0
        for group in groups[:-1]:
            consumed += len(group)
            bounds.append(start + round(span * consumed / total))
        bounds.append(end)
        for index in range(1, len(bounds) - 1):
            bounds[index] = max(bounds[index], bounds[index - 1] + 2)
        for group, a, b in zip(groups, bounds, bounds[1:]):
            out.append({"start_frame": a, "end_frame": b, "lines": _wrap(group, limit)})
    for previous, current in zip(out, out[1:]):
        if current["start_frame"] < previous["end_frame"]:
            raise SystemExit("refit produced overlapping cues")
    return out


def build_captions(run_dir):
    run_dir = Path(run_dir)
    doc = json.loads((run_dir / "cinematic_timeline.json").read_text(encoding="utf8"))
    cues = timeline.build_cues(doc)
    (run_dir / "subtitles.srt").write_text(timeline.to_srt(cues, FPS_RATIONAL), encoding="utf8")
    # Re-split from the beat text, not from the contract's 2x42 cues, so each burned
    # caption is balanced and never a stray one-word line.
    beat_cues = [{"start_frame": b["start_frame"], "end_frame": b["end_frame"], "lines": [b["text"]]}
                 for b in doc["beats"] if b["text"]]
    burn = refit_for_burn(beat_cues)
    ass = timeline.to_ass(burn, FPS_RATIONAL, width=1080, height=1920, margin_v=220)
    (run_dir / "subtitles.ass").write_text(_style_override(ass, 1080, 1920), encoding="utf8")
    gaps = timeline.gaps(doc)
    return {"cues": cues, "gaps": gaps}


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


def assemble(run_dir):
    run_dir = Path(run_dir)
    shots = [run_dir / "renders" / f"{s['shot_id']}.mp4" for s in _episode_shots(run_dir)]
    missing = [str(p) for p in shots if not p.exists()]
    if missing:
        raise SystemExit("missing shot renders: " + ", ".join(missing))
    counts = []
    size = None
    for p in shots:
        n, w, h = frame_count(p)
        counts.append(n)
        size = size or (w, h)
        if (w, h) != size:
            raise SystemExit(f"{p} is {w}x{h}, expected {size}")
    video = _concat(run_dir, shots, run_dir / "video.mp4", sum(counts))
    norm = run_dir / "narration_norm.wav"
    measured = _loudnorm(run_dir / "narration.wav", norm)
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
    shots = [run_dir / "renders_draft" / f"{s['shot_id']}.mp4" for s in _episode_shots(run_dir)]
    missing = [str(p) for p in shots if not p.exists()]
    if missing:
        raise SystemExit("missing draft renders: " + ", ".join(missing))
    counts = [frame_count(p)[0] for p in shots]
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
    return report


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[1]
    args = dict(a.split("=", 1) for a in argv[2:] if "=" in a)
    run_dir = Path(args.get("run", ".")).resolve()
    if cmd == "narration":
        backend = args.get("backend", "piper")
        piper = args.get("piper") or os.environ.get("PIPER_BIN")
        voice = args.get("voice") or (None if backend == "kokoro" else os.environ.get("PIPER_VOICE"))
        if backend == "kokoro":
            voice = voice or "am_adam"
        elif not piper or not voice:
            raise SystemExit("set PIPER_BIN and PIPER_VOICE, or pass piper= and voice=")
        print(json.dumps(build_narration(run_dir, piper, voice,
                                         length_scale=float(args.get("scale", 1.06)),
                                         total=float(args["total"]) if "total" in args else None,
                                         backend=backend, speed=float(args.get("speed", 1.0)))))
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
        print(json.dumps(assemble(run_dir), indent=1))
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
