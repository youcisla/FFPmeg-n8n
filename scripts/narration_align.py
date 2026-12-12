"""Align an existing video's speech to its episode script.

Offline only: audio is extracted with ffmpeg to a temp file, transcribed with a
cached faster-whisper model (local_files_only=True), and the transcript words
are aligned to script words with a deterministic sequence alignment.

The alignment function is pure so tests can feed small word lists without a
model. Timestamps and frames come from the model's own word timestamps; words
the transcript does not contain get no timing at all.
"""

from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import subprocess
import sys
import tempfile

FPS = 24
DEFAULT_THRESHOLD = 0.5
DEFAULT_MODEL = "small.en"

_TOKEN_RE = re.compile(r"[a-z0-9']+")


def normalize_token(text):
    """Lowercase and keep letters, digits, apostrophes: 'In 1985,' -> 'in', '1985'."""
    return _TOKEN_RE.findall(text.lower())


def normalize_words(words):
    """Flatten raw words into a token list, one token per raw word.

    A raw word that normalizes to several tokens joins them without a space so
    transcript and script token counts stay comparable.
    """
    tokens = []
    for word in words:
        parts = normalize_token(word)
        if parts:
            # shortcut: hyphenated words join into one token; split if scripts gain hyphens
            tokens.append("".join(parts))
    return tokens


def _frame(seconds, fps):
    return int(round(seconds * fps))


def align_words(script_words, transcript_words, fps=FPS, threshold=DEFAULT_THRESHOLD):
    """Align script words to transcript words.

    script_words: list of raw strings from the script.
    transcript_words: list of dicts with word/start/end/probability.
    Returns a dict with per-script-word records and the summary counts.
    Missing/substituted-by-absence words carry null timestamps.
    """
    script_norm = normalize_words(script_words)
    transcript_norm = normalize_words([w["word"] for w in transcript_words])

    records = [None] * len(script_words)
    matched = 0
    uncertain = 0
    mismatched = 0
    missing = 0
    extra = []

    def use_transcript(i, j, equal):
        nonlocal matched, uncertain, mismatched, missing
        tw = transcript_words[j] if j is not None else None
        probability = tw["probability"] if tw is not None else None
        if tw is None:
            status = "missing"
            missing += 1
        elif not equal:
            status = "mismatch"
            mismatched += 1
        elif probability is not None and probability < threshold:
            status = "uncertain"
            uncertain += 1
        else:
            status = "match"
            matched += 1
        record = {
            "index": i,
            "script_word": script_words[i],
            "normalized": script_norm[i],
            "status": status,
            "transcript_word": tw["word"].strip() if tw is not None else None,
            "probability": probability,
            "start": tw["start"] if tw is not None else None,
            "end": tw["end"] if tw is not None else None,
            "start_frame": _frame(tw["start"], fps) if tw is not None else None,
            "end_frame": _frame(tw["end"], fps) if tw is not None else None,
        }
        records[i] = record

    matcher = difflib.SequenceMatcher(
        a=script_norm, b=transcript_norm, autojunk=False
    )
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            for offset in range(i2 - i1):
                use_transcript(i1 + offset, j1 + offset, True)
        elif tag == "replace":
            paired = min(i2 - i1, j2 - j1)
            for offset in range(paired):
                use_transcript(i1 + offset, j1 + offset, False)
            for i in range(i1 + paired, i2):
                use_transcript(i, None, False)
            for j in range(j1 + paired, j2):
                tw = transcript_words[j]
                extra.append(
                    {
                        "transcript_word": tw["word"].strip(),
                        "normalized": transcript_norm[j],
                        "probability": tw["probability"],
                        "start": tw["start"],
                        "end": tw["end"],
                        "start_frame": _frame(tw["start"], fps),
                        "end_frame": _frame(tw["end"], fps),
                    }
                )
        elif tag == "delete":
            for i in range(i1, i2):
                use_transcript(i, None, False)
        elif tag == "insert":
            for j in range(j1, j2):
                tw = transcript_words[j]
                extra.append(
                    {
                        "transcript_word": tw["word"].strip(),
                        "normalized": transcript_norm[j],
                        "probability": tw["probability"],
                        "start": tw["start"],
                        "end": tw["end"],
                        "start_frame": _frame(tw["start"], fps),
                        "end_frame": _frame(tw["end"], fps),
                    }
                )

    return {
        "fps": fps,
        "threshold": threshold,
        "script_word_count": len(script_words),
        "transcript_word_count": len(transcript_words),
        "matched_count": matched,
        "uncertain_count": uncertain,
        "mismatch_count": mismatched,
        "missing_count": missing,
        "extra_count": len(extra),
        "matched_fraction": matched / len(script_words) if script_words else 0.0,
        "words": records,
        "substituted": [r for r in records if r["status"] == "mismatch"],
        "missing": [r for r in records if r["status"] == "missing"],
        "uncertain": [r for r in records if r["status"] == "uncertain"],
        "extra": extra,
    }


def parse_script(text):
    """Return script words. Uses 'Narration:' lines when present, else all text."""
    lines = [
        line.split(":", 1)[1]
        for line in text.splitlines()
        if line.strip().lower().startswith("narration:")
    ]
    body = "\n".join(lines) if lines else text
    return body.split()


def extract_audio(video_path, wav_path):
    command = [
        "ffmpeg",
        "-nostdin",
        "-hide_banner",
        "-loglevel",
        "error",
        "-y",
        "-i",
        video_path,
        "-vn",
        "-ac",
        "1",
        "-ar",
        "16000",
        "-f",
        "wav",
        wav_path,
    ]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {result.stderr.strip()}")


def read_wav_float32(wav_path):
    """Decode the ffmpeg PCM16 WAV ourselves; faster-whisper's PyAV path is broken here."""
    import wave

    import numpy as np

    with wave.open(wav_path, "rb") as handle:
        frames = handle.readframes(handle.getnframes())
    return np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0


def transcribe_words(wav_path, model_name=DEFAULT_MODEL):
    from faster_whisper import WhisperModel

    model = WhisperModel(
        model_name, device="cpu", compute_type="int8", local_files_only=True
    )
    audio = read_wav_float32(wav_path)
    segments, _info = model.transcribe(audio, language="en", word_timestamps=True)
    words = []
    for segment in segments:
        for word in segment.words:
            words.append(
                {
                    "word": word.word,
                    "start": word.start,
                    "end": word.end,
                    "probability": word.probability,
                }
            )
    return words


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--video", required=True)
    parser.add_argument("--script", required=True)
    parser.add_argument("--json-out", required=True)
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--threshold", type=float, default=DEFAULT_THRESHOLD)
    args = parser.parse_args(argv)

    with open(args.script, "r", encoding="utf-8") as handle:
        script_words = parse_script(handle.read())

    fd, wav_path = tempfile.mkstemp(suffix=".wav", prefix="narration-align-")
    os.close(fd)
    try:
        extract_audio(args.video, wav_path)
        transcript_words = transcribe_words(wav_path, args.model)
    finally:
        os.unlink(wav_path)

    result = align_words(
        script_words, transcript_words, fps=FPS, threshold=args.threshold
    )
    with open(args.json_out, "w", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, ensure_ascii=False)
        handle.write("\n")

    print(
        "script_words={script_word_count} transcript_words={transcript_word_count} "
        "matched={matched_count} fraction={matched_fraction:.6f} "
        "uncertain={uncertain_count} mismatch={mismatch_count} "
        "missing={missing_count} extra={extra_count}".format(**result)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
