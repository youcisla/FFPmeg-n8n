"""8-minute business case-study pipeline: 32 previz shots, voiceover, KIE, assembly.

Plan: PLAN-8MIN.md (approved revision 4). One command produces a 484 s vertical video:
  1. validate series.json and estimate the cost from the fixture
  2. render 32 x 15 s Blender previz jobs on JANCTION (480x854, 24 fps)
  3. synthesize 32 ElevenLabs narration chunks
  4. render 32 x 15 s Seedance 2 Mini 480p clips on KIE from the previz references
  5. normalize, concat, mux voice, check frame counts

Nothing here spends money unless `render` is called with `--approve-budget`.
No network call happens in `plan` except that an opt-in `--forma-preview`
render may fetch the forma-3d npm package on first use. Keys come from the
environment.
"""

import argparse
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
import uuid
from contextlib import contextmanager
from fractions import Fraction
from pathlib import Path

import build_scene
import forma_preview
import pipeline
import provider_caps
import scene_builder
import sculta_previz

SEGMENTS = 32
FPS = 24
SEGMENT_SECONDS = 15
SEGMENT_FRAMES = SEGMENT_SECONDS * FPS  # 360
CARD_FRAMES = 48
LEAD_SECONDS = 2
TAIL_SECONDS = 2
TOTAL_FRAMES = CARD_FRAMES * 2 + SEGMENTS * SEGMENT_FRAMES  # 11616
TOTAL_SECONDS = TOTAL_FRAMES / FPS  # 484


def total_frames(segment_count):
    return CARD_FRAMES * 2 + segment_count * SEGMENT_FRAMES


def total_seconds(segment_count):
    return total_frames(segment_count) / FPS
WIDTH, HEIGHT = 480, 854
SAMPLE_RATE = 48000

JANCTION_GPU_SECONDS_PER_FRAME = 0.525
JANCTION_JPY_PER_GPU_SECOND = 0.1
JPY_PER_USD = 3.83 / 605  # measured: 605 JPY for 32 x 360 frames
KIE_CREDITS_PER_SECOND = provider_caps.KIE_CREDITS_PER_SECOND
USD_PER_CREDIT = provider_caps.USD_PER_CREDIT
KIE_MODEL = "bytedance/seedance-2-mini"
PREVIZ_PROVIDERS = ("janction", "sculta", "threejs")
KIE_TASK_CREDITS = provider_caps.quote(
    KIE_MODEL, SEGMENT_SECONDS, SEGMENT_SECONDS, for_spend=False)["credits"]  # 72
TTS_USD_PER_CREDIT = 0.0002  # ElevenLabs Starter: $6 / 30,000 credits
TTS_ATTEMPT_FACTOR = 2  # initial request plus one permitted regeneration per chunk
UPLOAD_TTL_SECONDS = 24 * 3600
UPLOAD_SAFETY_SECONDS = 3600
RETRY_RESERVE_FRACTION = 0.10
MIN_FREE_BYTES = 2 * 1024 ** 3
ENV_FILE = Path(__file__).resolve().parents[2] / ".env"

SHOT_ID = re.compile(r"[A-Za-z0-9_-]{1,32}")
WINDOWS_RESERVED = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}

ELEVEN_TTS = "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
ELEVEN_SUBSCRIPTION = "https://api.elevenlabs.io/v1/user/subscription"
KIE_CREDIT_URL = pipeline.KIE_API + "/chat/credit"
STYLE_SUFFIX = pipeline.STYLE_SUFFIX


class TtsRejected(RuntimeError):
    """The TTS provider refused the request outright; no audio was generated."""

    def __init__(self, message, status):
        super().__init__(message)
        self.status = status


class BudgetError(RuntimeError):
    pass


class JanctionError(RuntimeError):
    def __init__(self, message, output=""):
        super().__init__(message)
        self.output = output


JANCTION_TERMINAL_FAILURES = {"failed", "canceled", "expired"}


# ---------------------------------------------------------------- validation


def _reject_constant(value):
    raise ValueError("non-finite JSON number is not allowed: " + value)


def load_series(path):
    return json.loads(Path(path).read_text(encoding="utf8"),
                      parse_constant=_reject_constant)


def _finite_number(value, label, minimum=0.0):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(label + " must be a number")
    try:
        number = float(value)
    except OverflowError:
        raise ValueError(label + " is out of range") from None
    if not math.isfinite(number) or number < minimum:
        raise ValueError(label + " must be finite and >= " + str(minimum))
    return number


def safe_component(value, label):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}", value):
        raise ValueError(label + " must be a safe path component")
    stem = value.split(".")[0].rstrip(".").upper()
    if stem in WINDOWS_RESERVED or value in (".", ".."):
        raise ValueError(label + " is a reserved name")
    return value


def validate_run_path(path, series):
    """The run directory must be a relative path under ./runs/<series>/<run>."""
    if path is None:
        return None
    safe_component(series["series_id"], "series_id")
    safe_component(series["run_id"], "run_id")
    raw = Path(path)
    if raw.is_absolute():
        raise ValueError("run directory must be relative to the working directory")
    if ".." in raw.parts:
        raise ValueError("run directory must not contain ..")
    resolved = raw.resolve()
    root = (Path.cwd() / "runs").resolve()
    if not resolved.is_relative_to(root):
        raise ValueError("run directory escapes the runs root: " + str(resolved))
    expected = Path("runs", series["series_id"], series["run_id"])
    if resolved.parts[-3:] != expected.parts:
        raise ValueError(f"run directory must end with {expected}; got {resolved}")
    return resolved


def _redact_credentials(text):
    """Provider errors must never echo a key, including Requests' escaped forms."""
    for name in ("JANCTION_RENDER_API_KEY", "KIE_API_KEY", "ELEVENLABS_API_KEY"):
        value = os.environ.get(name)
        if not value:
            continue
        variants = {
            value,
            value.strip(),
            value.replace("\n", "\\n").replace("\r", "\\r"),
        }
        for variant in variants:
            if variant:
                text = text.replace(variant, "REDACTED")
    return text


def narration_words(text):
    return len(str(text).split())


def series_voice_id(series):
    """The trimmed configured voice id; empty for any non-string or blank value."""
    raw = (series.get("voice") or {}).get("voice_id")
    return raw.strip() if isinstance(raw, str) else ""


def validate_series(series, dry_run=False, check_music=True,
                    segments_range=(SEGMENTS, SEGMENTS)):
    if not isinstance(series, dict):
        raise ValueError("series must be an object")
    for key in ("series_id", "run_id", "title"):
        if not str(series.get(key, "")).strip():
            raise ValueError(key + " is required")
    if series.get("fps") != FPS:
        raise ValueError(f"fps must be {FPS}")
    resolution = series.get("resolution")
    if not isinstance(resolution, (list, tuple)) or list(resolution) != [WIDTH, HEIGHT]:
        raise ValueError(f"resolution must be [{WIDTH}, {HEIGHT}]")
    if series.get("segment_seconds") != SEGMENT_SECONDS:
        raise ValueError(f"segment_seconds must be {SEGMENT_SECONDS}")
    kie = series.get("kie") or {}
    if not isinstance(kie, dict):
        raise ValueError("kie must be an object")
    if kie.get("model") != KIE_MODEL:
        raise ValueError(f"kie.model must be {KIE_MODEL}")
    provider_caps.check_request(kie["model"], series["segment_seconds"])
    if kie.get("resolution") != "480p":
        raise ValueError("kie.resolution must be 480p")
    if kie.get("aspect_ratio") != "9:16":
        raise ValueError("kie.aspect_ratio must be 9:16")
    if kie.get("generate_audio") is not False:
        raise ValueError("kie.generate_audio must be false; narration is separate")
    voice = series.get("voice") or {}
    if not isinstance(voice, dict):
        raise ValueError("voice must be an object")
    if voice.get("provider") != "elevenlabs":
        raise ValueError("voice.provider must be elevenlabs")
    voice_id = series_voice_id(series)
    if not voice_id:
        raise ValueError("voice.voice_id is required")
    if not dry_run and voice_id == "REPLACE_ME":
        if not _voice_env_id():
            raise ValueError(
                "voice.voice_id still holds the placeholder and "
                "ELEVENLABS_VOICE_ID is not set")
    safe_component(series["series_id"], "series_id")
    safe_component(series["run_id"], "run_id")
    budget = _finite_number(series.get("budget_usd"), "budget_usd")
    if budget <= 0:
        raise ValueError("budget_usd must be positive")
    music = series.get("music")
    if music is not None and check_music:
        if (not isinstance(music, str) or "://" in music
                or music[:1] in ("\\", "/")):
            raise ValueError("music must be a local file path, not a URL or network share")
        if not Path(music).expanduser().is_file():
            raise ValueError("music file does not exist: " + music)

    segments = series.get("segments")
    low, high = segments_range
    if not isinstance(segments, list) or not low <= len(segments) <= high:
        if low == high:
            raise ValueError(f"segments must contain exactly {SEGMENTS} entries")
        raise ValueError(f"segments must contain between {low} and {high} entries")
    seen = set()
    for ordinal, segment in enumerate(segments, start=1):
        where = f"segments[{ordinal - 1}]"
        if not isinstance(segment, dict):
            raise ValueError(where + " must be an object")
        shot_id = segment.get("shot_id")
        if not isinstance(shot_id, str) or not SHOT_ID.fullmatch(shot_id):
            raise ValueError(where + ".shot_id must match ^[A-Za-z0-9_-]{1,32}$")
        if shot_id.upper() in WINDOWS_RESERVED:
            raise ValueError(where + ".shot_id is a Windows reserved name")
        folded = shot_id.casefold()
        if folded in seen:
            raise ValueError("duplicate shot_id (case-insensitive): " + shot_id)
        seen.add(folded)
        narration = segment.get("narration")
        if not isinstance(narration, str) or not narration.strip():
            raise ValueError(where + ".narration is required")
        if "\n" in narration or "\r" in narration or "<" in narration:
            raise ValueError(where + ".narration must be one plain-text line")
        if not 25 <= narration_words(narration) <= 42:
            raise ValueError(where + ".narration must be 25-42 words")
        if "duration_seconds" in segment:
            raise ValueError(
                where + ".duration_seconds is not supported by the v1 path; "
                "mixed durations require the IR render path (P5-5)")
        palette = segment.get("palette") or {}
        if not isinstance(palette, dict):
            raise ValueError(where + ".palette must be an object")
        if set(palette) != {"ground", "subject", "accent"}:
            raise ValueError(where + ".palette must contain exactly ground, subject, accent")
        for key in ("ground", "subject", "accent"):
            if not re.fullmatch(r"#[0-9a-fA-F]{6}", str(palette.get(key, ""))):
                raise ValueError(f"{where}.palette.{key} must be a #rrggbb colour")
        build_scene.validate(derive_scene_spec(series, segment))
    return series


def derive_scene_spec(series, segment):
    """Copy a shot's visual fields and inject the series timing; snapshot untouched."""
    spec = {
        key: segment[key]
        for key in ("shot_id", "prompt", "action", "camera_move", "camera_detail",
                    "negative_prompt", "palette", "references")
        if key in segment
    }
    spec["duration_seconds"] = series["segment_seconds"]
    spec["fps"] = series["fps"]
    spec["resolution"] = list(series["resolution"])
    return spec


# ---------------------------------------------------------------- estimates


def narration_characters(series):
    return sum(len(segment["narration"]) for segment in series["segments"])


def estimate(series, previz_provider="janction"):
    count = len(series["segments"])
    local_previz = previz_provider in ("sculta", "threejs")
    previz_yen = (
        0.0 if local_previz else
        count * SEGMENT_FRAMES * JANCTION_GPU_SECONDS_PER_FRAME
        * JANCTION_JPY_PER_GPU_SECOND
    )
    per_clip = provider_caps.quote(
        series["kie"]["model"], series["segment_seconds"], series["segment_seconds"],
        for_spend=False)
    kie_credits = count * per_clip["credits"]
    tts_credits = narration_characters(series)
    previz_usd = previz_yen * JPY_PER_USD
    kie_usd = kie_credits * USD_PER_CREDIT
    tts_usd = tts_credits * TTS_USD_PER_CREDIT
    return {
        "janction_jobs": 0 if local_previz else count,
        "janction_yen": round(previz_yen, 2),
        "janction_usd": round(previz_usd, 2),
        "kie_tasks": count,
        "kie_credits": round(kie_credits, 2),
        "kie_usd": round(kie_usd, 2),
        "tts_requests": count,
        "tts_characters": tts_credits,
        "tts_usd": round(tts_usd, 2),
        "total_usd": round(previz_usd + kie_usd + tts_usd, 2),
    }


def plan_summary(series, previz_provider="janction"):
    summary = estimate(series, previz_provider)
    count = len(series["segments"])
    summary.update({
        "series_id": series["series_id"],
        "run_id": series["run_id"],
        "segments": count,
        "frames_per_clip": SEGMENT_FRAMES,
        "card_frames": CARD_FRAMES,
        "total_frames": total_frames(count),
        "total_seconds": total_seconds(count),
        "shots": [
            {"ordinal": i, "shot_id": s["shot_id"],
             "narration_words": narration_words(s["narration"])}
            for i, s in enumerate(series["segments"], start=1)
        ],
    })
    if previz_provider != "janction":
        summary["previz_provider"] = previz_provider
    return summary


# ---------------------------------------------------------------- atomic state


def _write_json(path, data):
    path = Path(path)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, allow_nan=False), encoding="utf8")
    os.replace(tmp, path)


def _read_json(path, default=None):
    path = Path(path)
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf8"), parse_constant=_reject_constant)


def _sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def _sha256_lf(path):
    """LF-canonical hash: a CRLF checkout must not change a reviewed digest."""
    return _sha256_bytes(Path(path).read_bytes().replace(b"\r\n", b"\n"))


class ReviewError(ValueError):
    """A content review binding is missing, ambiguous, or not approved."""


def _is_link(path):
    path = Path(path)
    return path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction())


def _latest_review_section(text):
    lines = text.splitlines()
    starts = [index for index, line in enumerate(lines) if line.startswith("## ")]
    if not starts:
        return "", []
    start = starts[-1]
    return lines[start].strip(), lines[start:]


def review_binding(series_path):
    """Parse only the newest review round; never borrow fields across rounds."""
    series_path = Path(series_path)
    series_dir = series_path.parent
    review = series_dir / "REVIEW.md"
    if not review.exists():
        return None
    text = review.read_text(encoding="utf8")
    heading, lines = _latest_review_section(text)
    section = "\n".join(lines if heading else text.splitlines())
    verdicts = re.findall(
        r"(?im)^\s*[-*]?\s*(?:Verdict|Result):[ \t]*\*{0,2}([A-Za-z]+)\*{0,2}",
        section,
    )
    reviewers = re.findall(r"(?im)^\s*[-*]?\s*Reviewer:[ \t]*(.*?)[ \t]*$", section)
    authors = re.findall(r"(?im)^\s*[-*]?\s*Author:[ \t]*(.*?)[ \t]*$", section)
    normalizations = re.findall(
        r"(?im)^\s*[-*]?\s*Normalization:[ \t]*(.*?)[ \t]*$", section
    )
    script_hashes = re.findall(
        r"(?im)^\s*[-*]?\s*Current raw-byte[^\n]{0,80}?script SHA256[^\n:]*:"
        r"\s*`?([0-9a-f]{64})`?",
        section,
    )
    series_hashes = re.findall(
        r"(?im)^\s*[-*]?\s*Current raw-byte[^\n]{0,80}?series JSON SHA256[^\n:]*:"
        r"\s*`?([0-9a-f]{64})`?",
        section,
    )
    counts = {
        "verdict": len(verdicts),
        "reviewer": len(reviewers),
        "author": len(authors),
        "normalization": len(normalizations),
        "script_sha256": len(script_hashes),
        "series_sha256": len(series_hashes),
    }
    duplicates = [name for name, count in counts.items() if count > 1]
    return {
        "review": str(review.name),
        "section": heading,
        "has_heading": bool(heading),
        "verdict": verdicts[-1].upper() if verdicts else None,
        "reviewer": reviewers[-1].strip() if reviewers else None,
        "author": authors[-1].strip() if authors else None,
        "normalization": normalizations[-1].strip() if normalizations else None,
        "script_sha256": script_hashes[-1] if script_hashes else None,
        "series_sha256": series_hashes[-1] if series_hashes else None,
        "recorded": len(script_hashes) == 1 and len(series_hashes) == 1,
        "duplicates": duplicates,
    }


def validate_review_binding(series_path):
    """Strict pure validation of the latest review round against current bytes."""
    series_path = Path(series_path)
    series_dir = series_path.parent
    review = series_dir / "REVIEW.md"
    script = series_dir / "script.md"
    if _is_link(series_dir) or any(_is_link(path) for path in (review, script, series_path)):
        raise ReviewError(
            "review input is a symlink or junction; refusing to use it"
        )
    if not review.exists():
        raise ReviewError("content review is missing; an APPROVED review is required")
    binding = review_binding(series_path)
    if binding is None:
        raise ReviewError("content review is missing; an APPROVED review is required")
    if binding["duplicates"]:
        raise ReviewError(
            "review round has duplicate fields: " + ", ".join(binding["duplicates"])
        )
    if binding["verdict"] != "APPROVED":
        raise ReviewError(
            f"content review verdict is {binding['verdict'] or 'missing'}, "
            "not APPROVED; refusing to render"
        )
    if not series_path.is_file():
        raise ReviewError("reviewed series JSON is missing; re-review before rendering")
    if not script.is_file():
        raise ReviewError("reviewed script.md is missing; re-review before rendering")
    if not binding["script_sha256"] or not binding["series_sha256"]:
        raise ReviewError(
            "review must record both explicit script SHA256 and series JSON SHA256; "
            "re-review before rendering"
        )
    for field, path in (("script_sha256", script), ("series_sha256", series_path)):
        actual = _sha256_lf(path)
        if actual != binding[field]:
            raise ReviewError(
                f"{path.name} changed since the APPROVED review "
                f"({actual[:8]} != {binding[field][:8]}); re-review before rendering"
            )
    if not binding["has_heading"]:
        raise ReviewError(
            "review must have an explicit round heading; legacy ambiguous reviews "
            "need re-review before rendering"
        )
    normalization = (binding["normalization"] or "").strip()
    if not normalization:
        raise ReviewError(
            "review round must state digest normalization; re-review before rendering"
        )
    lf_named = bool(re.search(r"\blf\b", normalization, re.I))
    lf_described = bool(re.fullmatch(r"lf", normalization, re.I) or re.search(
        r"crlf|line[\s_-]?end|newline|normaliz|convert|canonical", normalization, re.I))
    if not (lf_named and lf_described):
        raise ReviewError(
            "review normalization must state LF normalization consistent with the "
            "digest computation; re-review before rendering"
        )
    placeholder = re.compile(
        r"\b(?:not yet assigned|unassigned|tbd|to be decided|placeholder|n/?a|none|"
        r"unknown|anonymous)\b", re.I)

    def _person(value, role):
        name = (value or "").strip()
        if not name or placeholder.search(name):
            raise ReviewError(
                f"review round must name a verified {role}; re-review before rendering")
        return name

    reviewer = _person(binding["reviewer"], "independent reviewer")
    author = _person(binding["author"], "author")

    def _canonical_person(name):
        stripped = re.sub(r"\([^)]*\)", " ", name)
        return re.sub(r"\s+", " ", stripped).strip().casefold() or name.casefold()

    if _canonical_person(reviewer) == _canonical_person(author):
        raise ReviewError(
            "reviewer must be independent of the author; re-review before rendering"
        )
    return binding


@contextmanager
def run_lock(run_dir):
    """OS-held exclusive lock; released by the kernel if the process dies."""
    lock = Path(run_dir) / "lock"
    handle = open(lock, "a+", encoding="utf8")
    try:
        handle.seek(0)
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        handle.close()
        raise SystemExit("run is locked by another process: " + str(lock))
    handle.seek(0)
    handle.truncate()
    handle.write(str(os.getpid()))
    handle.flush()
    try:
        yield
    finally:
        try:
            if os.name == "nt":
                import msvcrt
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(handle, fcntl.LOCK_UN)
        finally:
            handle.close()


def plan_doc_hash(series=None):
    """SHA256 of the plan document (PLAN-SHORT.md or PLAN-8MIN.md), not of the plan output."""
    short = series is not None and len(series["segments"]) != SEGMENTS
    candidate = Path(__file__).resolve().parents[2] / (
        "PLAN-SHORT.md" if short else "PLAN-8MIN.md")
    if candidate.exists():
        return _sha256_file(candidate)
    return None


def init_run(run_dir, series, approved_budget, previz_provider="janction", review=None):
    if previz_provider not in PREVIZ_PROVIDERS:
        raise SystemExit("previz_provider must be one of " + ", ".join(PREVIZ_PROVIDERS))
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)
    existing = [p for p in run_dir.iterdir() if p.name != "lock"]
    if existing:
        raise SystemExit("run directory is not empty; use resume: " + str(run_dir))
    snapshot = run_dir / "series.snapshot.json"
    _write_json(snapshot, series)
    music = series.get("music")
    music_sha = None
    if music:
        captured = run_dir / ("music" + Path(music).suffix.lower())
        shutil.copyfile(Path(music).expanduser(), captured)
        music_sha = _sha256_file(captured)
    approval = {
        "run_uuid": str(uuid.uuid4()),
        "approved_budget_usd": round(_finite_number(approved_budget, "approved budget"), 2),
        "series_sha256": _sha256_file(snapshot),
        "plan_sha256": plan_doc_hash(series),
        "music_sha256": music_sha,
        "previz_provider": previz_provider,
        "review": review,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    _write_json(run_dir / "approval.json", approval)
    _write_json(run_dir / "ledger.json", {"entries": []})
    _write_json(run_dir / "uploads.json", {"uploads": {}})
    return approval


def load_run(run_dir, segments_range=(SEGMENTS, SEGMENTS)):
    run_dir = Path(run_dir)
    if (run_dir / "approval_v2.json").exists():
        raise SystemExit(
            "this run carries an approval_v2 manifest; v2 execution is not enabled until "
            "the provider layer lands (P3)")
    approval = _read_json(run_dir / "approval.json")
    if not approval:
        raise SystemExit("not a run directory (approval.json missing): " + str(run_dir))
    snapshot = run_dir / "series.snapshot.json"
    if _sha256_file(snapshot) != approval["series_sha256"]:
        raise SystemExit("series snapshot hash mismatch; refusing to resume")
    series = _read_json(snapshot)
    validate_series(series, check_music=False, segments_range=segments_range)
    _finite_number(approval.get("approved_budget_usd"), "approved_budget_usd")
    if approval.get("previz_provider", "janction") not in PREVIZ_PROVIDERS:
        raise SystemExit("approval.json has an unknown previz_provider")
    if approval.get("music_sha256"):
        captured = next(run_dir.glob("music.*"), None)
        if captured is None or _sha256_file(captured) != approval["music_sha256"]:
            raise SystemExit("captured music file is missing or changed; refusing to resume")
    return series, approval


def op_key(approval, stage, ordinal, attempt=1):
    return f"{approval['run_uuid']}-{stage}-{ordinal:02d}-a{attempt}"


# ---------------------------------------------------------------- ledger


def ledger_state(ledger):
    spent = 0.0
    reserved = 0.0
    unknown = []
    for entry in ledger["entries"]:
        if entry["state"] in ("committed", "failed"):
            spent += entry.get("usd", 0.0)
        elif entry["state"] in ("intent", "unknown"):
            reserved += entry.get("usd", 0.0)
        if entry["state"] == "unknown":
            unknown.append(entry["key"])
    return {"spent_usd": round(spent, 4), "reserved_usd": round(reserved, 4),
            "unknown": unknown}


def reserve(ledger, approved_usd, key, usd, stage, ordinal, attempt=1,
            provider_id=None, note=None):
    approved_usd = _finite_number(approved_usd, "approved_usd", minimum=0.0)
    usd = _finite_number(usd, "usd", minimum=0.0)
    if any(entry["key"] == key for entry in ledger["entries"]):
        raise RuntimeError("operation key already recorded: " + key)
    state = ledger_state(ledger)
    if state["spent_usd"] + state["reserved_usd"] + usd > approved_usd + 1e-9:
        raise BudgetError(
            f"{key}: budget {approved_usd} would be exceeded "
            f"(spent {state['spent_usd']}, reserved {state['reserved_usd']}, need {usd})"
        )
    ledger["entries"].append({
        "key": key, "stage": stage, "ordinal": ordinal, "attempt": attempt,
        "state": "intent", "usd": round(usd, 4),
        "reserved_usd": round(usd, 4), "actual_usd": None,
        "cost_status": "estimated",
        "provider_id": provider_id, "note": note,
        "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    })


def amend_reservation(ledger, approved_usd, key, usd):
    """Replace an open intent's estimate while enforcing the full budget."""
    entry = find_entry(ledger, key)
    if entry is None or entry["state"] != "intent":
        raise RuntimeError("no open intent to amend: " + key)
    state = ledger_state(ledger)
    others = state["spent_usd"] + state["reserved_usd"] - entry.get("usd", 0.0)
    if others + usd > approved_usd + 1e-9:
        raise BudgetError(
            f"{key}: amended estimate {usd} would exceed budget {approved_usd} "
            f"(other committed {others})"
        )
    entry["usd"] = round(usd, 4)


def set_provider(ledger, key, provider_id):
    for entry in ledger["entries"]:
        if entry["key"] == key:
            entry["provider_id"] = provider_id
            return
    raise KeyError("no intent for " + key)


def commit(ledger, key, usd=None, cost_status="estimated"):
    for entry in reversed(ledger["entries"]):
        if entry["key"] == key and entry["state"] in ("intent", "unknown"):
            entry["state"] = "committed"
            if usd is not None:
                entry["usd"] = round(usd, 4)
                entry["actual_usd"] = round(usd, 4)
            entry["cost_status"] = cost_status
            entry["committed_at"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
            return
    raise KeyError("no open intent for " + key)


def release(ledger, key, note="terminal provider failure", charged_usd=0.0,
            allow_unknown=False):
    states = ("intent", "unknown") if allow_unknown else ("intent",)
    for entry in reversed(ledger["entries"]):
        if entry["key"] == key and entry["state"] in states:
            entry["state"] = "failed"
            entry["usd"] = round(charged_usd, 4)
            entry["actual_usd"] = round(charged_usd, 4)
            entry["cost_status"] = "provider"
            entry["note"] = note
            return
    raise KeyError("no open intent for " + key)


def mark_unknown(ledger, key):
    for entry in ledger["entries"]:
        if entry["key"] == key and entry["state"] == "intent":
            entry["state"] = "unknown"
            return
    raise KeyError("no open intent for " + key)


def find_entry(ledger, key):
    for entry in reversed(ledger["entries"]):
        if entry["key"] == key:
            return entry
    return None


def blocking_entries(ledger, stage):
    """Open submissions that cannot be reconstructed safely at stage start.

    JANCTION is idempotent, so an open previz intent is resubmitted with the
    same key. A KIE intent with a task ID is polled instead of resubmitted.
    Everything else (TTS, or a KIE intent with no task ID) is a hard stop.
    """
    blocking = []
    for entry in ledger["entries"]:
        if entry["stage"] != stage:
            continue
        if entry["state"] == "unknown":
            blocking.append(entry)
        elif entry["state"] == "intent":
            if stage == "previz":
                continue
            if stage == "kie" and entry.get("provider_id"):
                continue
            blocking.append(entry)
    return blocking


def assert_no_unknown(ledger, stage):
    blocking = blocking_entries(ledger, stage)
    if blocking:
        raise SystemExit(
            "unreconciled submissions must be resolved before continuing: "
            + ", ".join(entry["key"] for entry in blocking)
        )


def record_provider(run_dir, stage, ordinal, value):
    path = Path(run_dir) / "long-run.json"
    record = _read_json(path, {}) or {}
    record.setdefault("providers", {}).setdefault(stage, {})[f"{ordinal:02d}"] = value
    _write_json(path, record)


def _kie_actual(record, fallback_usd):
    credits = (record or {}).get("creditsConsumed")
    return float(credits) * USD_PER_CREDIT if credits is not None else fallback_usd


# ---------------------------------------------------------------- uploads


def _upload_name(run_uuid, ordinal, generation, path):
    return f"{run_uuid}_{ordinal:02d}_g{generation}_{_sha256_file(path)[:12]}.mp4"


def _url_reachable(url):
    try:
        build_scene._validate_reference_url(url)
    except Exception:
        return False
    pipeline.refuse_paid_execution("reference URL probe")
    try:
        response = pipeline._request().head(url, timeout=15, allow_redirects=False)
        return response.status_code == 200
    except Exception:
        return False


def ensure_reference(uploads, run_uuid, ordinal, path, key,
                     upload=None, now=None, probe=None):
    """Return a live KIE reference URL, refreshing an expired or dead upload.

    KIE deletes uploads after 24 h. Reuse a stored URL only inside the safety
    window and only when it still answers; otherwise upload the validated local
    artifact under a new generation name so stale CDN state cannot serve the
    expired object.
    """
    pipeline.refuse_paid_execution("KIE reference upload")
    upload = upload or pipeline.upload_to_kie
    probe = probe or _url_reachable
    now = time.time() if now is None else now
    slot = uploads["uploads"].setdefault(str(ordinal), {"generation": 0})
    expires_at = slot.get("expires_at", 0)
    usable = (
        slot.get("url")
        and slot.get("sha256") == _sha256_file(path)
        and expires_at - UPLOAD_SAFETY_SECONDS > now
        and probe(slot["url"])
    )
    if usable:
        return slot["url"]
    slot["generation"] = int(slot.get("generation", 0)) + 1
    name = _upload_name(run_uuid, ordinal, slot["generation"], path)
    url = upload(path, key, name)
    build_scene._validate_reference_url(url)
    slot.update({
        "url": url,
        "remote_name": name,
        "sha256": _sha256_file(path),
        "uploaded_at": now,
        "expires_at": now + UPLOAD_TTL_SECONDS,
    })
    return url


# ---------------------------------------------------------------- media


def _run(command, **kwargs):
    # ffmpeg echoes paths and filter text; the console code page cannot decode all of it.
    return subprocess.run(command, capture_output=True, text=True, check=True,
                          encoding="utf-8", errors="replace", **kwargs)


def ffprobe(path):
    result = _run([
        "ffprobe", "-v", "error", "-count_frames",
        "-show_entries", "stream=width,height,r_frame_rate,nb_read_frames",
        "-show_entries", "format=duration", "-of", "json", str(path),
    ])
    data = json.loads(result.stdout)
    stream = (data.get("streams") or [{}])[0]
    num, _, den = str(stream.get("r_frame_rate", "0/1")).partition("/")
    fps = float(num) / float(den or 1) if float(den or 1) else 0.0
    return {
        "width": stream.get("width"),
        "height": stream.get("height"),
        "fps": round(fps, 3),
        "frames": int(stream.get("nb_read_frames") or 0),
        "duration": float((data.get("format") or {}).get("duration") or 0.0),
    }


def normalize_video(src, dst, frames=SEGMENT_FRAMES, short_tolerance=0.2,
                    width=None, height=None, fps=None):
    width = WIDTH if width is None else int(width)
    height = HEIGHT if height is None else int(height)
    fps = FPS if fps is None else fps
    probe = ffprobe(src)
    if probe["fps"] <= 0:
        raise ValueError(f"{src}: unknown frame rate")
    seconds = probe["frames"] / probe["fps"]
    if seconds < frames / fps - short_tolerance:
        raise ValueError(
            f"{src}: {seconds:.3f} s, more than {short_tolerance} s short of {frames / fps:.3f} s"
        )
    vf = (
        f"fps={fps},scale={width}:{height}:force_original_aspect_ratio=decrease,"
        f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1,"
        f"tpad=stop_mode=clone:stop_duration={float(short_tolerance)}"
    )
    _run([
        "ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-vf", vf,
        "-frames:v", str(frames), "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-r", str(fps), str(dst),
    ])
    result = ffprobe(dst)
    if result["frames"] != frames or (result["width"], result["height"]) != (width, height):
        raise ValueError(
            f"{dst}: normalized to {result['frames']} frames "
            f"{result['width']}x{result['height']}, expected {frames} {width}x{height}"
        )
    return dst


def make_card(dst, color_hex, frames=CARD_FRAMES, text=None, accent=None,
              width=None, height=None, fps=None):
    width = WIDTH if width is None else int(width)
    height = HEIGHT if height is None else int(height)
    fps = FPS if fps is None else fps
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(color_hex)):
        raise ValueError("card colour must be #rrggbb")
    binary = os.environ.get("FFRAMES_CARD_BIN")
    if binary and text:
        if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(accent)):
            accent = color_hex
        _run([
            binary, "render", "--output", str(dst), "--title", text,
            "--ground", color_hex, "--accent", accent,
        ])
    else:
        color = "0x" + color_hex.lstrip("#")
        _run([
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "lavfi", "-i",
            f"color=c={color}:s={width}x{height}:r={fps}:d={frames / fps}",
            "-frames:v", str(frames), "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-r", str(fps), str(dst),
        ])
    probe = ffprobe(dst)
    if probe["frames"] != frames:
        raise ValueError(f"{dst}: card has {probe['frames']} frames, expected {frames}")
    return dst


def normalize_voice(src, dst, seconds=SEGMENT_SECONDS):
    _run([
        "ffmpeg", "-y", "-loglevel", "error", "-i", str(src),
        "-af", f"apad,atrim=0:{seconds},asetpts=N/SR/TB",
        "-ar", str(SAMPLE_RATE), "-ac", "2", "-c:a", "pcm_s16le", str(dst),
    ])
    return dst


def make_silence(dst, seconds):
    _run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "lavfi", "-i", f"anullsrc=r={SAMPLE_RATE}:cl=stereo",
        "-t", str(seconds), "-c:a", "pcm_s16le", str(dst),
    ])
    return dst


def _concat_streams(path):
    """First video and audio stream of one concat input, or None for a missing kind."""
    streams = _streams(path)
    video = next((stream for stream in streams if stream.get("codec_type") == "video"), None)
    audio = next((stream for stream in streams if stream.get("codec_type") == "audio"), None)
    return video, audio


def _video_signature(stream):
    return (stream.get("codec_name"), stream.get("width"), stream.get("height"),
            stream.get("pix_fmt"), stream.get("r_frame_rate"))


def _audio_signature(stream):
    return (stream.get("codec_name"), stream.get("sample_rate"), stream.get("channels"))


def _rate(value):
    """Frame rate as an exact rational; floats snap to a readable fraction."""
    if isinstance(value, Fraction):
        return value
    if isinstance(value, str) and "/" in value:
        numerator, _, denominator = value.partition("/")
        return Fraction(int(numerator), int(denominator))
    if isinstance(value, (tuple, list)) and len(value) == 2:
        return Fraction(int(value[0]), int(value[1]))
    return Fraction(value).limit_denominator(1000000)


def _rate_text(value):
    rate = _rate(value)
    return f"{rate.numerator}/{rate.denominator}"


def _parse_rate_text(text):
    """Parse an ffprobe ``num/den`` rate, None when absent or unusable."""
    text = str(text or "")
    if "/" not in text:
        return None
    try:
        rate = _rate(text)
    except (TypeError, ValueError, ZeroDivisionError):
        return None
    return rate if rate > 0 else None


def _stream_rate(stream):
    """Nominal frame rate of a probed video stream, None when unreadable."""
    if not stream:
        return None
    return _parse_rate_text(stream.get("r_frame_rate"))


def _concat_plan(paths, reencode_video):
    """Pick the safe concat path; refuse inputs whose streams ffmpeg would drop."""
    probes = [_concat_streams(path) for path in paths]
    has_video = [video is not None for video, _ in probes]
    if any(has_video) and not all(has_video):
        raise ValueError("concat inputs mix video and audio-only files")
    has_audio = [audio is not None for _, audio in probes]
    if any(has_audio) and not all(has_audio):
        raise ValueError(
            "concat inputs mix files with and without audio; refusing to drop the "
            "audio stream silently")
    if not any(has_video) and not any(has_audio):
        raise ValueError("concat input has no audio or video stream")
    video_fps = [_stream_rate(video) for video, _ in probes]
    if not any(has_video):
        signatures = {_audio_signature(audio) for _, audio in probes}
        return ("copy" if len(signatures) == 1 else "filter_audio"), True, video_fps
    video_signatures = {_video_signature(video) for video, _ in probes}
    audio_signatures = {_audio_signature(audio) for _, audio in probes if audio is not None}
    mismatched = len(video_signatures) > 1 or len(audio_signatures) > 1
    if not mismatched:
        return ("demuxer" if reencode_video else "copy"), all(has_audio), video_fps
    return "filter_video", all(has_audio), video_fps


def _video_timing(path):
    """Decoded frames, nominal/avg rate and duration of the first video stream."""
    result = _run([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
        "-show_entries", "stream=nb_read_frames,r_frame_rate,avg_frame_rate,duration",
        "-show_entries", "format=duration", "-of", "json", str(path),
    ])
    data = json.loads(result.stdout)
    stream = (data.get("streams") or [{}])[0]

    def seconds(value):
        try:
            return float(value)
        except (TypeError, ValueError):
            return None

    duration = seconds(stream.get("duration"))
    if duration is None:
        duration = seconds((data.get("format") or {}).get("duration"))
    return {
        "frames": int(stream.get("nb_read_frames") or 0),
        "rate": _stream_rate(stream),
        "avg_rate": _parse_rate_text(stream.get("avg_frame_rate")),
        "duration": duration,
    }


def _assert_cfr(path, timing):
    """Refuse frame-exact resampling when the input is not constant frame rate."""
    frames = timing["frames"]
    rate = timing["rate"]
    avg_rate = timing["avg_rate"]
    if rate and avg_rate and rate != avg_rate:
        raise ValueError(
            f"{path}: frame-exact concat refuses a variable frame rate input "
            f"(average {avg_rate} vs nominal {rate} fps)")
    if rate and timing["duration"]:
        natural = float(rate) * timing["duration"]
        if abs(frames - natural) > 1.0:
            raise ValueError(
                f"{path}: frame-exact concat refuses a variable frame rate input "
                f"({frames} decoded frames over {timing['duration']:.3f} s at "
                f"{rate} fps)")


def _expected_contributions(timings, mode, fps):
    """Per-input frames this concat path will produce, using half-up integers."""
    out_rate = _rate(fps)
    contributions = []
    for timing in timings:
        frames = timing["frames"]
        in_rate = timing["rate"]
        if mode in ("demuxer", "filter_video") and in_rate and in_rate != out_rate:
            denominator = out_rate.denominator * in_rate.numerator
            numerator = frames * out_rate.numerator * in_rate.denominator
            frames = (numerator + denominator // 2) // denominator
        contributions.append(frames)
    return contributions


def _video_frames(path):
    """Decoded frame count of the first video stream, zero when there is none."""
    result = _run([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
        "-show_entries", "stream=nb_read_frames", "-of", "json", str(path),
    ])
    stream = (json.loads(result.stdout).get("streams") or [{}])[0]
    return int(stream.get("nb_read_frames") or 0)


def _concat_video_filter(paths, dst, frames, width, height, fps, has_audio):
    """Decode every input, normalize it, then concatenate in one filter graph."""
    inputs = [arg for path in paths for arg in ("-i", str(path))]
    count = len(paths)
    graphs = []
    for index in range(count):
        graphs.append(
            f"[{index}:v]fps={_rate_text(fps)},"
            f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p[v{index}]")
        if has_audio:
            graphs.append(
                f"[{index}:a]aresample={SAMPLE_RATE},"
                f"aformat=sample_fmts=fltp:channel_layouts=stereo,"
                f"asetpts=N/SR/TB[a{index}]")
    if has_audio:
        joined = "".join(f"[v{index}][a{index}]" for index in range(count))
        graph = ";".join(graphs) + f";{joined}concat=n={count}:v=1:a=1[v][a]"
        maps = ["-map", "[v]", "-map", "[a]", "-c:a", "aac", "-b:a", "192k"]
    else:
        joined = "".join(f"[v{index}]" for index in range(count))
        graph = ";".join(graphs) + f";{joined}concat=n={count}:v=1:a=0[v]"
        maps = ["-map", "[v]"]
    command = ["ffmpeg", "-y", "-loglevel", "error", *inputs,
               "-filter_complex", graph, *maps,
               "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", _rate_text(fps)]
    if frames is not None:
        command += ["-frames:v", str(frames)]
    _run([*command, str(dst)])


def _concat_audio_filter(paths, dst):
    """Decode every audio input, resample it, then concatenate in one filter graph."""
    inputs = [arg for path in paths for arg in ("-i", str(path))]
    count = len(paths)
    graphs = [
        f"[{index}:a]aresample={SAMPLE_RATE},"
        f"aformat=sample_fmts=s16:channel_layouts=stereo[a{index}]"
        for index in range(count)]
    joined = "".join(f"[a{index}]" for index in range(count))
    graph = ";".join(graphs) + f";{joined}concat=n={count}:v=0:a=1[a]"
    _run(["ffmpeg", "-y", "-loglevel", "error", *inputs,
          "-filter_complex", graph, "-map", "[a]", "-c:a", "pcm_s16le", str(dst)])


def _safe_unlink(path):
    """Remove a partial artifact without masking the error that caused cleanup."""
    try:
        Path(path).unlink(missing_ok=True)
    except OSError:
        pass


def _concat_copy(paths, dst, listing):
    """Stream-copy already-normalized inputs through the concat demuxer."""
    listing.write_text(
        "".join("file '" + str(Path(p).resolve()).replace("'", "'\\''") + "'\n"
                for p in paths),
        encoding="utf8",
    )
    _run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
          "-i", str(listing), "-c", "copy", str(dst)])


def _normalize_concat_inputs(paths, contributions, dst, width, height, fps, has_audio):
    """Resample every input on its own so a concatenated timeline is never resampled."""
    work = Path(dst).with_suffix(".concat.d")
    work.mkdir(parents=True, exist_ok=True)
    targets = []
    try:
        for index, (path, expected) in enumerate(zip(paths, contributions)):
            target = work / f"n{index:03d}.mp4"
            command = [
                "ffmpeg", "-y", "-loglevel", "error", "-i", str(path),
                "-vf", f"fps={_rate_text(fps)},"
                       f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
                       f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1,"
                       f"format=yuv420p",
                "-map", "0:v:0",
            ]
            if has_audio:
                command += ["-map", "0:a:0", "-af", f"aresample={SAMPLE_RATE}",
                            "-ac", "2", "-c:a", "aac", "-b:a", "192k"]
            else:
                command += ["-an"]
            command += ["-c:v", "libx264", "-pix_fmt", "yuv420p", str(target)]
            _run(command)
            actual = _video_frames(target)
            if actual != expected:
                raise ValueError(
                    f"{path}: resampled to {actual} frames at {_rate_text(fps)} fps, "
                    f"expected {expected}; refusing to truncate the output")
            targets.append(target)
        return targets, work
    except BaseException:
        shutil.rmtree(work, ignore_errors=True)
        raise


def concat_files(paths, dst, reencode_video=False, frames=None,
                 width=None, height=None, fps=None, frame_exact=False):
    """Concatenate media without letting ffmpeg silently drop or shorten a stream.

    Every input is probed first. Matching streams keep the cheap legacy path: stream
    copy unless ``reencode_video`` asks for one re-encode pass. Mismatched codecs,
    pixel formats, sizes or rates are decoded and normalized through a concat filter.
    Audio present in only some inputs is refused rather than silently dropped.

    ``frame_exact`` requires the output video to equal each input's decoded frames,
    rescaled by ``fps`` on the paths that resample frame rate. A supplied ``frames``
    must equal that expectation, so a short or truncated input raises instead of
    producing fewer frames. A failed call removes its partial output and concat list.
    """
    paths = [Path(path) for path in paths]
    if not paths:
        raise ValueError("concat needs at least one input")
    width = WIDTH if width is None else int(width)
    height = HEIGHT if height is None else int(height)
    fps = FPS if fps is None else fps
    mode, has_audio, input_fps = _concat_plan(paths, reencode_video)
    expected = None
    contributions = None
    if frame_exact:
        timings = [_video_timing(path) for path in paths]
        for path, timing in zip(paths, timings):
            _assert_cfr(path, timing)
        contributions = _expected_contributions(timings, mode, fps)
        expected = sum(contributions)
        if expected <= 0:
            raise ValueError("frame-exact concat needs video inputs")
        if frames is not None and int(frames) != expected:
            raise ValueError(
                f"frame-exact concat expected {frames} frames but its inputs total "
                f"{expected}; a short or truncated input would shorten the output")
        frames = expected
    resample = bool(
        frame_exact
        and mode in ("demuxer", "filter_video")
        and any(rate and rate != _rate(fps) for rate in input_fps))
    listing = Path(dst).with_suffix(".concat.txt")
    try:
        if resample:
            targets, work = _normalize_concat_inputs(
                paths, contributions, dst, width, height, fps, has_audio)
            try:
                _concat_copy(targets, dst, work / "concat.txt")
            finally:
                shutil.rmtree(work, ignore_errors=True)
        else:
            listing.write_text(
                "".join("file '" + str(Path(p).resolve()).replace("'", "'\\''") + "'\n"
                        for p in paths),
                encoding="utf8",
            )
            if mode == "copy":
                _run([
                    "ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
                    "-i", str(listing), "-c", "copy", str(dst),
                ])
            elif mode == "demuxer":
                command = [
                    "ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
                    "-i", str(listing),
                    "-vf", f"fps={_rate_text(fps)},scale={width}:{height},setsar=1",
                ]
                if not frame_exact:
                    command += ["-frames:v", str(frames or TOTAL_FRAMES)]
                command += ["-c:v", "libx264", "-pix_fmt", "yuv420p",
                            "-r", _rate_text(fps), str(dst)]
                _run(command)
            elif mode == "filter_audio":
                _concat_audio_filter(paths, dst)
            else:
                _concat_video_filter(paths, dst, None if frame_exact else frames,
                                     width, height, fps, has_audio)
        if frame_exact:
            actual = _video_frames(dst)
            if actual != expected:
                raise ValueError(
                    f"{dst}: concatenation produced {actual} frames, expected {expected}")
    except BaseException:
        _safe_unlink(dst)
        _safe_unlink(listing)
        raise
    return dst


def mux(video, audio, dst, music=None):
    if music:
        _run([
            "ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-i", str(audio),
            "-i", str(music), "-filter_complex",
            "[2:a]volume=0.12[bed];[bed][1:a]sidechaincompress=threshold=0.03:ratio=8[ducked];"
            "[1:a][ducked]amix=inputs=2:duration=first:dropout_transition=0,"
            "loudnorm=I=-14:TP=-1.5:LRA=11[aout]",
            "-map", "0:v", "-map", "[aout]", "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-shortest", str(dst),
        ])
    else:
        _run([
            "ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-i", str(audio),
            "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
            "-map", "0:v", "-map", "1:a", "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-shortest", str(dst),
        ])
    return dst


def mean_volume(path):
    result = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "volumedetect",
         "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if result.returncode != 0:
        raise ValueError("volumedetect failed for " + str(path))
    match = re.search(r"mean_volume:\s*(-?[\d.]+) dB", (result.stdout or "") + (result.stderr or ""))
    if not match:
        raise ValueError("no mean_volume in ffmpeg output for " + str(path))
    return float(match.group(1))


def black_runs(path, duration=0.5, pix_th=0.10):
    result = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(path), "-vf",
         f"blackdetect=d={duration}:pix_th={pix_th}", "-an", "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if result.returncode != 0:
        raise RuntimeError("blackdetect failed: " + (result.stderr or "")[-300:])
    runs = []
    for match in re.finditer(
        r"black_start:([\d.]+)\s+black_end:([\d.]+)\s+black_duration:([\d.]+)",
        (result.stdout or "") + (result.stderr or ""),
    ):
        runs.append(tuple(float(value) for value in match.groups()))
    return runs


def integrated_loudness(path):
    result = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128",
         "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if result.returncode != 0:
        return None
    matches = re.findall(r"I:\s*(-?[\d.]+) LUFS", (result.stdout or "") + (result.stderr or ""))
    return float(matches[-1]) if matches else None


def black_errors(runs, duration=TOTAL_SECONDS):
    """Reject black overlap with the story interval, ignoring card-only black."""
    errors = []
    for start, end, _duration in runs:
        overlap_start = max(start, LEAD_SECONDS)
        overlap_end = min(end, duration - TAIL_SECONDS)
        if overlap_end - overlap_start >= 0.5:
            errors.append(
                f"black run {overlap_start:.2f}-{overlap_end:.2f} s inside the story"
            )
    return errors


def mapping_errors(mapped, expected):
    if not mapped:
        return ["segment mapping is empty"]
    if mapped != expected:
        return ["segment mapping does not match snapshot order"]
    return []


# ---------------------------------------------------------------- provider calls


def _requests():
    return pipeline._request()


def elevenlabs_tts(series, text, key, speed=None):
    pipeline.refuse_paid_execution("ElevenLabs TTS")
    requests = _requests()
    voice = series["voice"]
    payload = {
        "text": text,
        "model_id": voice.get("model_id", "eleven_multilingual_v2"),
        "voice_settings": {
            "stability": voice.get("stability", 0.5),
            "similarity_boost": voice.get("similarity_boost", 0.75),
        },
    }
    if speed:
        payload["voice_settings"]["speed"] = speed
    response = requests.post(
        ELEVEN_TTS.format(voice_id=resolved_voice_id(series)),
        headers={"xi-api-key": key, "Accept": "audio/mpeg",
                 "Content-Type": "application/json"},
        json=payload, timeout=300,
    )
    try:
        response.raise_for_status()
    except Exception:
        # The request URL carries the voice ID; never echo it into logs or reports.
        status = getattr(response, "status_code", "?")
        reason = getattr(response, "reason", "") or ""
        message = f"ElevenLabs TTS failed: HTTP {status} {reason}".strip()
        if isinstance(status, int) and 400 <= status < 500:
            raise TtsRejected(message, status) from None
        raise RuntimeError(message) from None
    return response.content, response.headers.get("request-id")


def _voice_env_id():
    """ELEVENLABS_VOICE_ID, treating the placeholder as unset."""
    value = os.environ.get("ELEVENLABS_VOICE_ID", "").strip()
    return "" if value == "REPLACE_ME" else value


def resolved_voice_id(series):
    """Configured id, or the env id that replaces the placeholder — never a guess.

    The env fallback applies to the placeholder only; a blank or non-string
    configured value is an error even when ELEVENLABS_VOICE_ID is set.
    """
    voice_id = series_voice_id(series)
    if voice_id and voice_id != "REPLACE_ME":
        return voice_id
    if voice_id == "REPLACE_ME":
        env_id = _voice_env_id()
        if env_id:
            return env_id
        raise SystemExit(
            "voice.voice_id is REPLACE_ME and ELEVENLABS_VOICE_ID is not set")
    raise SystemExit("voice.voice_id is empty; validation must reject this series")


def elevenlabs_tier(key):
    return elevenlabs_account(key)[1]


def elevenlabs_remaining(key):
    return elevenlabs_account(key)[0]


def elevenlabs_account(key):
    """Remaining characters and plan tier from a single subscription call."""
    pipeline.refuse_paid_execution("ElevenLabs account lookup")
    requests = _requests()
    response = requests.get(ELEVEN_SUBSCRIPTION, headers={"xi-api-key": key}, timeout=60)
    response.raise_for_status()
    body = response.json()
    remaining = int(body.get("character_limit", 0)) - int(body.get("character_count", 0))
    return remaining, str(body.get("tier", "")).lower()


def kie_credits(key):
    pipeline.refuse_paid_execution("KIE credit lookup")
    requests = _requests()
    response = requests.get(KIE_CREDIT_URL, headers={"Authorization": "Bearer " + key}, timeout=60)
    response.raise_for_status()
    body = response.json()
    if body.get("code") != 200:
        raise RuntimeError("KIE credit check failed: " + json.dumps(body)[:300])
    return float(body["data"])


def _kill_process_tree(process):
    """Kill a shim and its descendants; a bare .kill() leaves the Node child alive."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"],
                       capture_output=True)
    else:
        process.kill()


def janction_balance_yen():
    pipeline.refuse_paid_execution("JANCTION balance lookup")
    process = subprocess.Popen([pipeline.janction_bin(), "balance"],
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               text=True, encoding="utf-8", errors="replace")
    try:
        stdout, _stderr = process.communicate(timeout=60)
    except subprocess.TimeoutExpired:
        _kill_process_tree(process)
        process.communicate()
        return None
    if process.returncode != 0:
        return None
    try:
        body = json.loads(stdout)
    except ValueError:
        return None
    value = body.get("available_yen")
    if value is None:
        value = body.get("balance_yen")
    return float(value) if value is not None else None


def janction_estimate(scene_path, max_yen):
    pipeline.refuse_paid_execution("JANCTION estimate")
    result = subprocess.run(
        [pipeline.janction_bin(), "estimate", str(scene_path),
         "--frames", f"1-{SEGMENT_FRAMES}", "--size", f"{WIDTH}x{HEIGHT}",
         "--engine", "eevee", "--max-yen", str(max_yen)],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if result.returncode not in (0, 5):
        raise RuntimeError("janction estimate failed: " + (result.stderr or "")[-400:])
    if result.returncode == 5:
        raise SystemExit(f"JANCTION estimate for {scene_path} exceeds --max-yen {max_yen}")
    try:
        body = json.loads(result.stdout)
    except ValueError:
        raise RuntimeError("janction estimate returned no JSON: " + result.stdout[-200:])
    cost = body.get("cost") or {}
    yen = cost.get("reserved_yen") or cost.get("estimated_yen")
    if yen is None:
        raise RuntimeError("janction estimate has no price: " + json.dumps(body)[:300])
    return {"yen": _finite_number(yen, "janction estimate yen"),
            "estimate_id": body.get("estimate_id")}


def janction_status(job_id):
    pipeline.refuse_paid_execution("JANCTION status lookup")
    try:
        result = subprocess.run([pipeline.janction_bin(), "status", job_id],
                                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        if result.returncode != 0:
            return None
        body = json.loads(result.stdout)
        return body if isinstance(body, dict) else None
    except Exception:
        return None


def _gpu_seconds_from_job(job):
    if not isinstance(job, dict):
        return None
    for container in (job, job.get("usage"), job.get("result"), job.get("metrics")):
        if not isinstance(container, dict):
            continue
        for key in ("gpu_seconds", "gpuSeconds"):
            value = container.get(key)
            if value is not None:
                try:
                    return float(value)
                except (TypeError, ValueError):
                    return None
    return None


def janction_render(scene_path, out_dir, max_yen, idem_key, estimate_id=None):
    pipeline.refuse_paid_execution("JANCTION render")
    command = pipeline.render_command(scene_path, {
        "duration_seconds": SEGMENT_SECONDS, "fps": FPS, "resolution": [WIDTH, HEIGHT],
    }, out_dir, max_yen)
    command += ["--idempotency-key", idem_key]
    if estimate_id:
        command += ["--estimate-id", estimate_id]
    command[0] = pipeline.janction_bin()
    result = subprocess.run(command, capture_output=True, text=True,
                            encoding="utf-8", errors="replace")
    output = (result.stdout or "") + (result.stderr or "")
    if result.returncode != 0:
        raise JanctionError(
            f"JANCTION render failed ({result.returncode}): {output[-600:]}", output
        )
    return output


# ---------------------------------------------------------------- stages


def _previz_path(run_dir, ordinal):
    return Path(run_dir) / "previz" / f"previz_{ordinal:02d}.mp4"


def _voice_path(run_dir, ordinal):
    return Path(run_dir) / "voice" / f"voice_{ordinal:02d}.mp3"


def _clip_path(run_dir, ordinal):
    return Path(run_dir) / "clips" / f"clip_{ordinal:02d}.mp4"


def _scene_path(run_dir, ordinal):
    return Path(run_dir) / "previz" / f"scene_{ordinal:02d}.py"


def previz_binding(run_dir, series, ordinal):
    """Return (state, record) for the accepted previz artifact of a shot."""
    path = _previz_path(run_dir, ordinal)
    record = _read_json(Path(run_dir) / "long-run.json", {}) or {}
    entry = (record.get("providers") or {}).get("previz", {}).get(f"{ordinal:02d}")
    if not entry:
        return "missing", None
    segment = series["segments"][ordinal - 1]
    if entry.get("shot_id") != segment["shot_id"]:
        return "mismatch", entry
    if not path.exists() or entry.get("sha256") != _sha256_file(path):
        return "mismatch", entry
    return "ok", entry


def recover_previz(run_dir, series, ordinal, job_id, ledger, ledger_path, key, entry):
    pipeline.refuse_paid_execution("JANCTION recovery")
    work = Path(run_dir) / "previz" / f"job_{ordinal:02d}"
    subprocess.run([pipeline.janction_bin(), "download", job_id, "--out", str(work)],
                   check=True, capture_output=True)
    source = pipeline.find_previz(work)
    final = _previz_path(run_dir, ordinal)
    normalize_video(source, final)
    if not previz_ok(final):
        raise RuntimeError(f"recovered previz {ordinal:02d} failed frame validation")
    note = entry.get("note") or {}
    gpu = _gpu_seconds_from_job(janction_status(job_id))
    record_provider(run_dir, "previz", ordinal, {
        "job_id": job_id,
        "shot_id": series["segments"][ordinal - 1]["shot_id"],
        "sha256": _sha256_file(final),
        "estimate_yen": note.get("estimate_yen"),
        "gpu_seconds": gpu,
    })
    actual_usd = (gpu * JANCTION_JPY_PER_GPU_SECOND * JPY_PER_USD
                  if gpu is not None else entry.get("usd"))
    if entry["state"] == "intent":
        commit(ledger, key, actual_usd,
               cost_status="provider" if gpu is not None else "estimated")
        _write_json(ledger_path, ledger)
    if gpu is None:
        entry["note"] = {**note, "usage_unreconciled": True}
    else:
        entry["note"] = {**note, "usage_unreconciled": False}
    _write_json(ledger_path, ledger)


def stage_previz(run_dir, series, approval, ledger_path, max_yen_per_job):
    run_dir = Path(run_dir)
    provider = approval.get("previz_provider", "janction")
    if provider not in ("sculta", "threejs"):
        pipeline.refuse_paid_execution("paid previz")
    (run_dir / "previz").mkdir(parents=True, exist_ok=True)
    if provider == "sculta":
        return stage_previz_sculta(run_dir, series, approval)
    if provider == "threejs":
        return stage_previz_threejs(run_dir, series, approval)
    ledger = _read_json(ledger_path)
    assert_no_unknown(ledger, "previz")
    for ordinal, segment in enumerate(series["segments"], start=1):
        final = _previz_path(run_dir, ordinal)
        keys = [op_key(approval, "previz", ordinal),
                op_key(approval, "previz", ordinal, attempt=2)]
        entries = [find_entry(ledger, key) for key in keys]

        if previz_ok(final):
            state, binding = previz_binding(run_dir, series, ordinal)
            if state == "ok":
                for entry in entries:
                    if entry and entry["state"] == "intent":
                        commit(ledger, entry["key"], entry.get("usd"),
                               cost_status="estimated")
                        _write_json(ledger_path, ledger)
                continue
            if state == "mismatch":
                raise SystemExit(
                    f"previz {ordinal:02d} bytes differ from the accepted artifact"
                )
            recovered = False
            for entry in reversed(entries):
                if entry and entry.get("provider_id"):
                    recover_previz(run_dir, series, ordinal, entry["provider_id"],
                                   ledger, ledger_path, entry["key"], entry)
                    recovered = True
                    break
            if recovered:
                continue
            raise SystemExit(
                f"previz {ordinal:02d} exists without an accepted provider record"
            )

        for entry in entries:
            if entry and entry["state"] == "committed":
                raise SystemExit(
                    f"previz {ordinal:02d} was recorded as accepted but is missing or invalid"
                )

        a1, a2 = entries
        if a2:
            if a2["state"] == "failed":
                raise SystemExit(f"previz {ordinal:02d} exhausted its retry")
            attempt = 2
        elif a1 and a1["state"] == "failed":
            attempt = 2
        else:
            attempt = 1

        derived = derive_scene_spec(series, segment)
        scene = _scene_path(run_dir, ordinal)
        source = build_scene.build_scene_script(derived)
        if f"FRAMES = {SEGMENT_FRAMES}" not in source:
            raise RuntimeError(f"scene {ordinal:02d} does not declare {SEGMENT_FRAMES} frames")
        if f"WIDTH = {WIDTH}" not in source or f"HEIGHT = {HEIGHT}" not in source:
            raise RuntimeError(f"scene {ordinal:02d} has wrong dimensions")
        scene.write_text(source, encoding="utf8")
        work = run_dir / "previz" / f"job_{ordinal:02d}"

        while attempt <= 2:
            key = op_key(approval, "previz", ordinal, attempt=attempt)
            entry = find_entry(ledger, key)
            if entry and entry["state"] == "committed":
                raise SystemExit(f"previz {ordinal:02d} attempt {attempt} already settled")
            if entry and entry["state"] == "failed":
                if attempt == 2:
                    raise SystemExit(f"previz {ordinal:02d} exhausted its retry")
                attempt = 2
                continue

            estimate_value = janction_estimate(scene, max_yen_per_job)
            ceiling_usd = estimate_value["yen"] * JPY_PER_USD
            if entry is None:
                reserve(ledger, approval["approved_budget_usd"], key, ceiling_usd,
                        "previz", ordinal, attempt,
                        note={"estimate_yen": estimate_value["yen"],
                              "estimate_id": estimate_value["estimate_id"]})
            else:
                amend_reservation(ledger, approval["approved_budget_usd"], key, ceiling_usd)
                entry["note"] = {"estimate_yen": estimate_value["yen"],
                                 "estimate_id": estimate_value["estimate_id"]}
            _write_json(ledger_path, ledger)

            try:
                output = janction_render(scene, work, int(estimate_value["yen"]), key,
                                         estimate_value["estimate_id"])
            except JanctionError as error:
                job = re.search(r"job (j_[A-Za-z0-9]+)", error.output)
                job_id = job.group(1) if job else None
                if job_id:
                    set_provider(ledger, key, job_id)
                    _write_json(ledger_path, ledger)
                job_state = janction_status(job_id) if job_id else None
                status = (job_state or {}).get("status")
                if status in JANCTION_TERMINAL_FAILURES:
                    failure = (job_state or {}).get("failure") or {}
                    charged = failure.get("charged_yen")
                    if charged is None:
                        mark_unknown(ledger, key)
                        _write_json(ledger_path, ledger)
                        raise SystemExit(
                            f"previz {ordinal:02d} failed with unknown billing; "
                            "reconcile before retrying"
                        )
                    charged_usd = float(charged) * JPY_PER_USD
                    release(ledger, key, note="JANCTION terminal failure: " + status,
                            charged_usd=charged_usd)
                    _write_json(ledger_path, ledger)
                    if attempt == 2:
                        raise SystemExit(
                            f"previz {ordinal:02d} failed twice; reconcile manually"
                        )
                    attempt = 2
                    continue
                raise SystemExit(
                    f"previz {ordinal:02d} outcome unresolved "
                    f"(job {job_id or 'unknown'}, status {status or 'unknown'}); "
                    "resume reissues the same idempotency key"
                )

            match = re.search(r"job (j_[A-Za-z0-9]+)", output)
            if match:
                set_provider(ledger, key, match.group(1))
                _write_json(ledger_path, ledger)
                subprocess.run([pipeline.janction_bin(), "download", match.group(1),
                                "--out", str(work)], check=False, capture_output=True)
            source_mp4 = pipeline.find_previz(work)
            normalize_video(source_mp4, final)
            if not previz_ok(final):
                raise RuntimeError(f"previz {ordinal:02d} failed frame validation")
            gpu = re.search(r"gpu_seconds[\"':\s]+([\d.]+)", output)
            actual_usd = (float(gpu.group(1)) * JANCTION_JPY_PER_GPU_SECOND * JPY_PER_USD
                          if gpu else ceiling_usd)
            commit(ledger, key, actual_usd,
                   cost_status="provider" if gpu else "estimated")
            _write_json(ledger_path, ledger)
            record_provider(run_dir, "previz", ordinal, {
                "job_id": match.group(1) if match else None,
                "shot_id": segment["shot_id"],
                "sha256": _sha256_file(final),
                "estimate_yen": estimate_value["yen"],
                "gpu_seconds": float(gpu.group(1)) if gpu else None,
            })
            break


def _previz_still_path(run_dir, ordinal):
    return Path(run_dir) / "previz" / f"still_{ordinal:02d}.png"


def _sculta_scene_path(run_dir, ordinal):
    return Path(run_dir) / "previz" / f"scene_{ordinal:02d}.sculta"


def stage_previz_sculta(run_dir, series, approval):
    """Local previz: sculta still + ffmpeg motion proxy. No provider spend."""
    run_dir = Path(run_dir)
    for ordinal, segment in enumerate(series["segments"], start=1):
        final = _previz_path(run_dir, ordinal)
        still = _previz_still_path(run_dir, ordinal)
        record = _read_json(run_dir / "long-run.json", {}) or {}
        entry = ((record.get("providers") or {}).get("previz") or {}).get(f"{ordinal:02d}")
        same_revision = bool(entry and entry.get("provider") == "sculta"
                             and entry.get("revision") == sculta_previz.REVISION)
        if same_revision:
            if previz_ok(final) and entry.get("sha256") == _sha256_file(final):
                continue
            raise SystemExit(f"previz {ordinal:02d} accepted artifact is missing or invalid")
        if previz_ok(final) and (not entry or entry.get("provider") != "sculta"):
            raise SystemExit(
                f"previz {ordinal:02d} exists without an accepted sculta record"
            )
        # No sculta record, or a stale local revision: (re)render below.
        script = sculta_previz.build_script(series, segment)
        sculta_previz.render_still(script, _sculta_scene_path(run_dir, ordinal),
                                   still, segment["camera_move"])
        sculta_previz.make_motion_video(still, final, segment["camera_move"],
                                        SEGMENT_FRAMES, FPS, WIDTH, HEIGHT)
        if not previz_ok(final):
            raise RuntimeError(f"previz {ordinal:02d} failed frame validation")
        record_provider(run_dir, "previz", ordinal, {
            "provider": "sculta",
            "tool": sculta_previz.SCULTA_PACKAGE,
            "revision": sculta_previz.REVISION,
            "shot_id": segment["shot_id"],
            "sha256": _sha256_file(final),
            "still_sha256": _sha256_file(still),
        })


def _segment_ir(series, segment):
    """A one-shot Cinematic IR for a v1 segment, so non-Blender backends can build it."""
    palette = segment["palette"]
    shot = {
        "id": segment["shot_id"].lower(),
        "duration_seconds": series["segment_seconds"],
        "location": "scene",
        "characters": ["subject"],
        "prompt": segment["prompt"],
        "camera": {"path": segment["camera_move"]},
        "palette": {"ground": palette["ground"], "subject": palette["subject"],
                    "accent": palette["accent"]},
    }
    if segment.get("camera_detail"):
        shot["camera"]["detail"] = segment["camera_detail"]
    return {
        "schema_version": 2,
        "project": {"id": series["series_id"], "title": series["title"],
                    "fps": series["fps"]},
        "characters": [{"id": "subject", "name": "Subject", "description": "",
                        "palette": palette["subject"]}],
        "props": [],
        "locations": [{"id": "scene", "name": "Scene", "description": ""}],
        "shots": [shot],
    }


def _render_threejs(project, final):
    import threejs_previz
    npx = shutil.which("npx")
    if not npx:
        raise SystemExit("npx is not on PATH; Three.js previz needs Node.js and npx")
    started = time.time()
    subprocess.run(
        [npx, "--yes", threejs_previz.HYPERFRAMES, "render", "-f", str(FPS),
         "-o", str(final), str(project)],
        cwd=project, check=True, capture_output=True, text=True,
        encoding="utf-8", errors="replace", timeout=1800)
    return round(time.time() - started, 1)


def stage_previz_threejs(run_dir, series, approval, runner=None):
    """Local previz: deterministic Three.js scene rendered by HyperFrames. No spend."""
    import threejs_previz

    run_dir = Path(run_dir)
    runner = runner or _render_threejs
    for ordinal, segment in enumerate(series["segments"], start=1):
        final = _previz_path(run_dir, ordinal)
        record = _read_json(run_dir / "long-run.json", {}) or {}
        entry = ((record.get("providers") or {}).get("previz") or {}).get(f"{ordinal:02d}")
        same_revision = bool(
            entry and entry.get("provider") == "threejs"
            and entry.get("tool") == threejs_previz.HYPERFRAMES
            and entry.get("revision") == 1)
        if same_revision:
            if previz_ok(final) and entry.get("sha256") == _sha256_file(final):
                continue
            raise SystemExit(f"previz {ordinal:02d} accepted artifact is missing or invalid")
        if previz_ok(final) and (not entry or entry.get("provider") != "threejs"):
            raise SystemExit(
                f"previz {ordinal:02d} exists without an accepted threejs record")
        ir = _segment_ir(series, segment)
        scene = scene_builder.build_shot(ir, ir["shots"][0]["id"])
        project = run_dir / "previz" / f"threejs_{ordinal:02d}"
        threejs_previz.write_project(scene, project)
        wall = runner(project, final)
        if not previz_ok(final):
            raise RuntimeError(f"previz {ordinal:02d} failed frame validation")
        record_provider(run_dir, "previz", ordinal, {
            "provider": "threejs",
            "tool": threejs_previz.HYPERFRAMES,
            "revision": 1,
            "three": "0.187.0",
            "gsap": "3.15.0",
            "shot_id": segment["shot_id"],
            "sha256": _sha256_file(final),
            "project_sha256": _sha256_file(project / "index.html"),
            "wall_seconds": wall,
        })


def previz_ok(path):
    path = Path(path)
    if not path.exists():
        return False
    try:
        probe = ffprobe(path)
    except Exception:
        return False
    return (probe["frames"] == SEGMENT_FRAMES
            and (probe["width"], probe["height"]) == (WIDTH, HEIGHT)
            and abs(probe["fps"] - FPS) <= 0.01)


def voice_ok(path):
    path = Path(path)
    if not path.exists():
        return False
    try:
        probe = ffprobe(path)
        return 0 < probe["duration"] <= 14.5 and mean_volume(path) > -50
    except Exception:
        return False


def _narration_sha(text):
    return _sha256_bytes(text.encode("utf8"))


def record_voice(run_dir, series, ordinal, attempt, request_id):
    path = _voice_path(run_dir, ordinal)
    record = _read_json(Path(run_dir) / "long-run.json", {}) or {}
    record.setdefault("voices", {})[f"{ordinal:02d}"] = {
        "shot_id": series["segments"][ordinal - 1]["shot_id"],
        "narration_sha256": _narration_sha(series["segments"][ordinal - 1]["narration"]),
        "sha256": _sha256_file(path),
        "duration": ffprobe(path)["duration"],
        "attempt": attempt,
        "request_id": request_id,
    }
    _write_json(Path(run_dir) / "long-run.json", record)


def voice_receipt(run_dir, series, ordinal):
    """Provenance receipt for a generated chunk, regardless of media acceptance."""
    record = _read_json(Path(run_dir) / "long-run.json", {}) or {}
    entry = (record.get("voices") or {}).get(f"{ordinal:02d}")
    segment = series["segments"][ordinal - 1]
    path = _voice_path(run_dir, ordinal)
    if not (
        entry
        and path.exists()
        and entry.get("shot_id") == segment["shot_id"]
        and entry.get("narration_sha256") == _narration_sha(segment["narration"])
        and entry.get("sha256") == _sha256_file(path)
    ):
        return None
    return entry


def voice_binding_ok(run_dir, series, ordinal):
    return bool(voice_receipt(run_dir, series, ordinal)) and voice_ok(
        _voice_path(run_dir, ordinal)
    )


def tts_attempts_needed(run_dir, series, ledger, run_uuid, ordinal):
    """Remaining paid TTS requests for one chunk, from durable attempt state."""
    if voice_binding_ok(run_dir, series, ordinal):
        return 0
    keys = [f"{run_uuid}-tts-{ordinal:02d}-a1", f"{run_uuid}-tts-{ordinal:02d}-a2"]
    a1, a2 = (find_entry(ledger, key) for key in keys)
    if any(e and e["state"] == "unknown" for e in (a1, a2)):
        return 0
    if a2:
        if a2["state"] in ("committed", "failed"):
            return 0
        return 1
    if a1:
        if a1["state"] == "committed":
            return 1
        if a1["state"] == "failed":
            # Attempt 1 is spent; only the retry slot can still be paid for.
            return 1
        if voice_receipt(run_dir, series, ordinal):
            return 1
        return 0
    return 2


def stage_voice(run_dir, series, approval, ledger_path, eleven_key):
    pipeline.refuse_paid_execution("ElevenLabs narration stage")
    run_dir = Path(run_dir)
    (run_dir / "voice").mkdir(parents=True, exist_ok=True)
    ledger = _read_json(ledger_path)
    for entry in blocking_entries(ledger, "tts"):
        if voice_receipt(run_dir, series, entry["ordinal"]):
            continue
        raise SystemExit(
            "unreconciled narration submission must be resolved: " + entry["key"]
        )
    pending_chars = sum(
        len(series["segments"][i - 1]["narration"])
        * tts_attempts_needed(run_dir, series, ledger, approval["run_uuid"], i)
        for i in range(1, len(series["segments"]) + 1)
    )
    remaining = elevenlabs_remaining(eleven_key)
    if remaining < pending_chars:
        raise SystemExit(f"ElevenLabs quota too low: {remaining} characters left")

    def generate(ordinal, segment, key, attempt, speed):
        existing = find_entry(ledger, key)
        # Only a fresh key or an open reservation may reach the paid call.
        if existing and existing["state"] != "intent":
            raise SystemExit(
                f"narration {ordinal:02d} attempt {attempt} is already "
                f"{existing['state']}; reconcile manually"
            )
        usd = len(segment["narration"]) * TTS_USD_PER_CREDIT
        if existing is None:
            reserve(ledger, approval["approved_budget_usd"], key, usd, "tts", ordinal, attempt)
            _write_json(ledger_path, ledger)
        try:
            audio, request_id = elevenlabs_tts(series, segment["narration"], eleven_key, speed=speed)
        except TtsRejected as error:
            release(ledger, key,
                    note=f"ElevenLabs rejected the request: HTTP {error.status}",
                    charged_usd=0.0)
            _write_json(ledger_path, ledger)
            raise
        except Exception:
            mark_unknown(ledger, key)
            _write_json(ledger_path, ledger)
            raise
        voice_path = _voice_path(run_dir, ordinal)
        tmp = voice_path.with_suffix(".mp3.tmp")
        tmp.write_bytes(audio)
        os.replace(tmp, voice_path)
        duration = ffprobe(voice_path)["duration"]
        set_provider(ledger, key, request_id)
        record_provider(run_dir, f"tts_a{attempt}", ordinal, {
            "request_id": request_id, "attempt": attempt, "duration": duration,
        })
        # Receipt before settlement: a crash here leaves a resumable binding.
        record_voice(run_dir, series, ordinal, attempt, request_id)
        commit(ledger, key, usd, cost_status="provider")
        _write_json(ledger_path, ledger)
        return duration

    for ordinal, segment in enumerate(series["segments"], start=1):
        first_key = op_key(approval, "tts", ordinal)
        retry_key = op_key(approval, "tts", ordinal, attempt=2)
        if voice_binding_ok(run_dir, series, ordinal):
            for key in (retry_key, first_key):
                entry = find_entry(ledger, key)
                if entry and entry["state"] == "intent":
                    commit(ledger, key, entry.get("usd"), cost_status="provider")
                    _write_json(ledger_path, ledger)
            continue
        receipt = voice_receipt(run_dir, series, ordinal)
        if receipt:
            for key in (retry_key, first_key):
                entry = find_entry(ledger, key)
                if (entry and entry["state"] == "intent"
                        and entry.get("provider_id") == receipt.get("request_id")):
                    commit(ledger, key, entry.get("usd"), cost_status="provider")
                    _write_json(ledger_path, ledger)
        voice_path = _voice_path(run_dir, ordinal)
        first = find_entry(ledger, first_key)
        if find_entry(ledger, retry_key):
            raise SystemExit(
                f"narration {ordinal:02d} already used its retry and is still invalid; "
                "reconcile manually"
            )
        if first and first["state"] == "failed":
            # Attempt 1 was charged at $0 (provider rejection); the paid retry
            # gets its own key and therefore its own reservation, like KIE.
            key, attempt, speed = retry_key, 2, 1.05
        elif first and first["state"] == "committed":
            if not voice_path.exists():
                raise SystemExit(
                    f"narration {ordinal:02d} was paid for but its MP3 is missing; "
                    "reconcile manually"
                )
            if voice_ok(voice_path):
                raise SystemExit(
                    f"narration {ordinal:02d} has audio without a matching accepted "
                    "record; reconcile manually"
                )
            key, attempt, speed = retry_key, 2, 1.05
        else:
            key, attempt, speed = first_key, 1, None
        duration = generate(ordinal, segment, key, attempt, speed)
        if duration > 14.5:
            if attempt == 2:
                raise SystemExit(f"narration {ordinal:02d} still over 14.5 s after retry")
            duration = generate(ordinal, segment, retry_key, 2, 1.05)
            attempt = 2
            if duration > 14.5:
                raise SystemExit(f"narration {ordinal:02d} still over 14.5 s after retry")
        if mean_volume(voice_path) <= -50:
            if attempt == 2:
                raise SystemExit(f"narration {ordinal:02d} is silent after retry")
            generate(ordinal, segment, retry_key, 2, None)
            if not voice_ok(voice_path):
                raise SystemExit(f"narration {ordinal:02d} is silent after retry")


def clip_ok(path):
    path = Path(path)
    if not path.exists():
        return False
    try:
        probe = ffprobe(path)
    except Exception:
        return False
    return (probe["frames"] == SEGMENT_FRAMES
            and (probe["width"], probe["height"]) == (WIDTH, HEIGHT)
            and abs(probe["fps"] - FPS) <= 0.01)


def _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key):
    previz = _previz_path(run_dir, ordinal)
    # The registry limit applies to the file that will actually be uploaded, not to the
    # requested output duration.
    provider_caps.check_request(
        series["kie"]["model"], series["segment_seconds"],
        ref_videos=1, ref_video_seconds=ffprobe(previz)["duration"])
    url = ensure_reference(uploads, approval["run_uuid"], ordinal, previz, kie_key)
    _write_json(Path(run_dir) / "uploads.json", uploads)
    derived = derive_scene_spec(series, segment)
    derived["kie"] = dict(series["kie"])
    return pipeline.kie_payload(derived, url)


def _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key, ledger,
                     ledger_path, key, fallback_usd):
    result_url, record = pipeline.poll_task(task_id, kie_key)
    raw = Path(run_dir) / "clips" / f"raw_{ordinal:02d}.mp4"
    pipeline.download(result_url, raw)
    clip = _clip_path(run_dir, ordinal)
    normalize_video(raw, clip)
    if not clip_ok(clip):
        raise RuntimeError(f"clip {ordinal:02d} failed frame validation")
    _record_clip(run_dir, series, ordinal, task_id, record.get("creditsConsumed"))
    entry = find_entry(ledger, key)
    if entry and entry["state"] == "intent":
        credits = record.get("creditsConsumed")
        commit(ledger, key, _kie_actual(record, fallback_usd),
               cost_status="provider" if credits is not None else "estimated")
        _write_json(ledger_path, ledger)


def _terminal(error):
    return isinstance(error, RuntimeError) and str(error).startswith("KIE task failed:")


def _record_clip(run_dir, series, ordinal, task_id, credits):
    clip = _clip_path(run_dir, ordinal)
    record = _read_json(Path(run_dir) / "long-run.json", {}) or {}
    existing = (record.get("providers") or {}).get("kie", {}).get(f"{ordinal:02d}")
    sha = _sha256_file(clip)
    if existing:
        if existing.get("sha256") != sha:
            raise SystemExit(
                f"clip {ordinal:02d} bytes differ from the accepted artifact; refusing to "
                "rewrite its provenance"
            )
        return
    record_provider(run_dir, "kie", ordinal, {
        "task_id": task_id,
        "shot_id": series["segments"][ordinal - 1]["shot_id"],
        "sha256": sha,
        "credits": credits,
    })


def reconcile_accepted_clip(run_dir, series, ordinal, approval, ledger, ledger_path,
                            kie_key):
    """Clips are skipped only after their accepted-artifact record is verified.

    A local file that differs from the recorded artifact is a substitution, not a clip.
    If the record is missing, the artifact is rebuilt from the persisted provider task.
    """
    keys = [op_key(approval, "kie", ordinal),
            op_key(approval, "kie", ordinal, attempt=2)]
    entries = [find_entry(ledger, key) for key in keys]
    for entry in entries:
        if entry and entry["state"] == "unknown":
            raise SystemExit(f"shot {ordinal:02d} has an unknown paid submission")
        if entry and entry["state"] == "intent" and not entry.get("provider_id"):
            raise SystemExit(
                f"shot {ordinal:02d} has an open submission without a task ID"
            )
    known = [entry for entry in entries
             if entry and entry.get("provider_id")
             and entry["state"] in ("intent", "committed")]
    if not known:
        raise SystemExit(
            f"clip {ordinal:02d} exists without a matching provider record"
        )
    record = _read_json(Path(run_dir) / "long-run.json", {}) or {}
    binding = (record.get("providers") or {}).get("kie", {}).get(f"{ordinal:02d}")
    clip = _clip_path(run_dir, ordinal)
    if binding:
        if binding.get("shot_id") != series["segments"][ordinal - 1]["shot_id"]:
            raise SystemExit(f"clip {ordinal:02d} binding belongs to another shot")
        if binding.get("sha256") != _sha256_file(clip):
            raise SystemExit(
                f"clip {ordinal:02d} bytes differ from the accepted artifact"
            )
        # Verified artifact: settle any still-open attempt with the charge the
        # provider reported when the artifact was accepted.
        for entry in known:
            if entry["state"] == "intent" and entry["provider_id"] == binding.get("task_id"):
                credits = binding.get("credits")
                actual = (float(credits) * USD_PER_CREDIT
                          if credits is not None else entry.get("usd", 0.0))
                commit(ledger, entry["key"], actual,
                       cost_status="provider" if credits is not None else "estimated")
                _write_json(ledger_path, ledger)
        return
    task_id = known[-1]["provider_id"]
    _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key, ledger,
                     ledger_path, known[-1]["key"], known[-1].get("usd", 0.0))


def stage_clips(run_dir, series, approval, ledger_path, kie_key):
    pipeline.refuse_paid_execution("KIE clip stage")
    run_dir = Path(run_dir)
    (run_dir / "clips").mkdir(parents=True, exist_ok=True)
    ledger = _read_json(ledger_path)
    assert_no_unknown(ledger, "kie")
    uploads_path = run_dir / "uploads.json"
    uploads = _read_json(uploads_path)
    settled_usd = provider_caps.quote(
        series["kie"]["model"], series["segment_seconds"], series["segment_seconds"],
        for_spend=False)["base_usd"]

    def submit(ordinal, segment, key, attempt):
        # Qualification and the per-attempt ceiling are checked before the reference is
        # uploaded, so an unqualified retry cannot reach KIE at all.
        measured = ffprobe(_previz_path(run_dir, ordinal))["duration"]
        usd = provider_caps.quote(
            series["kie"]["model"], series["segment_seconds"],
            measured)["reservation_usd"]
        payload = _kie_payload(run_dir, series, segment, ordinal, uploads, approval, kie_key)
        if find_entry(ledger, key) is None:
            reserve(ledger, approval["approved_budget_usd"], key, usd, "kie", ordinal, attempt)
        _write_json(ledger_path, ledger)
        try:
            task_id = pipeline.create_task(payload, kie_key)
        except Exception:
            mark_unknown(ledger, key)
            _write_json(ledger_path, ledger)
            raise
        set_provider(ledger, key, task_id)
        _write_json(ledger_path, ledger)
        return task_id

    def retry_poll_failed(ordinal, key, error):
        """A terminal second-attempt poll must persist as failed, not stay pollable."""
        if not _terminal(error):
            return
        release(ledger, key, note="terminal provider failure")
        _write_json(ledger_path, ledger)
        raise SystemExit(
            f"shot {ordinal:02d} exhausted its KIE retry; reconcile manually") from None

    def finish(ordinal, task_id, key):
        # Finalising a task already submitted spends nothing; settle with the reservation
        # recorded for this attempt when the provider omits the charge.
        entry = find_entry(ledger, key)
        fallback = entry.get("usd", settled_usd) if entry else settled_usd
        _finish_kie_clip(run_dir, series, ordinal, task_id, kie_key,
                         ledger, ledger_path, key, fallback)

    for ordinal, segment in enumerate(series["segments"], start=1):
        if clip_ok(_clip_path(run_dir, ordinal)):
            reconcile_accepted_clip(run_dir, series, ordinal, approval, ledger, ledger_path, kie_key)
            continue
        if not previz_ok(_previz_path(run_dir, ordinal)):
            raise SystemExit(f"previz {ordinal:02d} missing or invalid")
        key1 = op_key(approval, "kie", ordinal)
        key2 = op_key(approval, "kie", ordinal, attempt=2)
        e1, e2 = find_entry(ledger, key1), find_entry(ledger, key2)

        for entry in (e2, e1):
            if entry and entry["state"] == "unknown":
                raise SystemExit(
                    f"shot {ordinal:02d} has an unknown submission; reconcile manually"
                )

        if e2:
            if e2["state"] == "failed":
                raise SystemExit(
                    f"shot {ordinal:02d} exhausted its KIE retry; reconcile manually"
                )
            if e2["state"] == "intent":
                if not e2.get("provider_id"):
                    raise SystemExit(
                        f"retry submission for shot {ordinal:02d} has no task ID"
                    )
                try:
                    _, record = pipeline.poll_task(e2["provider_id"], kie_key)
                except Exception as error:
                    if _terminal(error):
                        release(ledger, key2, note="terminal provider failure")
                        _write_json(ledger_path, ledger)
                        raise SystemExit(
                            f"shot {ordinal:02d} exhausted its KIE retry; reconcile manually"
                        ) from None
                    raise SystemExit(
                        f"KIE retry task {e2['provider_id']} for shot {ordinal:02d} is "
                        f"not finished ({error}); resume to poll it again"
                    ) from None
                finish(ordinal, e2["provider_id"], key2)
                continue
            if not e2.get("provider_id"):
                raise SystemExit(f"shot {ordinal:02d} retry has no task ID")
            _, record = pipeline.poll_task(e2["provider_id"], kie_key)
            finish(ordinal, e2["provider_id"], key2)
            continue

        if e1 and e1["state"] == "failed":
            task_id = submit(ordinal, segment, key2, 2)
            try:
                _, record = pipeline.poll_task(task_id, kie_key)
            except Exception as error:
                retry_poll_failed(ordinal, key2, error)
                raise SystemExit(
                    f"KIE retry task {task_id} for shot {ordinal:02d} did not finish "
                    f"({error}); resume to poll it again"
                )
            finish(ordinal, task_id, key2)
            time.sleep(2)
            continue

        if e1 and e1["state"] == "committed":
            if not e1.get("provider_id"):
                raise SystemExit(f"shot {ordinal:02d} has a committed task without an ID")
            _, record = pipeline.poll_task(e1["provider_id"], kie_key)
            finish(ordinal, e1["provider_id"], key1)
            continue

        if e1 and e1["state"] == "intent":
            if not e1.get("provider_id"):
                raise SystemExit(
                    f"KIE submission for shot {ordinal:02d} has no task ID; reconcile manually"
                )
            try:
                _, record = pipeline.poll_task(e1["provider_id"], kie_key)
            except Exception as error:
                if not _terminal(error):
                    raise SystemExit(
                        f"KIE task {e1['provider_id']} for shot {ordinal:02d} could not "
                        f"be polled ({error}); resume to poll it again"
                    )
                release(ledger, key1, note="terminal provider failure")
                _write_json(ledger_path, ledger)
                task_id = submit(ordinal, segment, key2, 2)
                try:
                    _, record = pipeline.poll_task(task_id, kie_key)
                except Exception as retry_error:
                    retry_poll_failed(ordinal, key2, retry_error)
                    raise SystemExit(
                        f"KIE retry task {task_id} for shot {ordinal:02d} did not finish "
                        f"({retry_error}); resume to poll it again"
                    )
                finish(ordinal, task_id, key2)
                time.sleep(2)
                continue
            finish(ordinal, e1["provider_id"], key1)
            continue

        task_id = submit(ordinal, segment, key1, 1)
        try:
            _, record = pipeline.poll_task(task_id, kie_key)
        except Exception as error:
            if not _terminal(error):
                raise SystemExit(
                    f"KIE task {task_id} for shot {ordinal:02d} could not be polled "
                    f"({error}); resume to poll it again"
                )
            release(ledger, key1, note="terminal provider failure")
            _write_json(ledger_path, ledger)
            if find_entry(ledger, key2):
                raise SystemExit(f"shot {ordinal:02d} already used its KIE retry")
            task_id = submit(ordinal, segment, key2, 2)
            try:
                _, record = pipeline.poll_task(task_id, kie_key)
            except Exception as retry_error:
                retry_poll_failed(ordinal, key2, retry_error)
                raise SystemExit(
                    f"KIE retry task {task_id} for shot {ordinal:02d} did not finish "
                    f"({retry_error}); resume to poll it again"
                )
            finish(ordinal, task_id, key2)
            time.sleep(2)
            continue
        finish(ordinal, task_id, key1)
        time.sleep(2)


def binding_errors(run_dir, series):
    """Each accepted clip must be the recorded artifact for that shot ordinal."""
    record = _read_json(Path(run_dir) / "long-run.json") or {}
    providers = (record.get("providers") or {}).get("kie") or {}
    errors = []
    for ordinal, segment in enumerate(series["segments"], start=1):
        entry = providers.get(f"{ordinal:02d}")
        clip = _clip_path(run_dir, ordinal)
        if not entry:
            errors.append(f"shot {ordinal:02d} has no accepted KIE artifact record")
            continue
        if entry.get("shot_id") != segment["shot_id"]:
            errors.append(f"shot {ordinal:02d} artifact belongs to {entry.get('shot_id')}")
        if not clip.exists():
            errors.append(f"clip {ordinal:02d} missing")
        elif entry.get("sha256") != _sha256_file(clip):
            errors.append(f"clip {ordinal:02d} bytes do not match the accepted artifact")
    return errors


def captured_music(run_dir, series, approval):
    if not series.get("music"):
        return None
    captured = next(Path(run_dir).glob("music.*"), None)
    if captured is None:
        raise SystemExit("approved music file is missing from the run directory")
    if approval.get("music_sha256") != _sha256_file(captured):
        raise SystemExit("captured music hash does not match the approval")
    return captured


def music_problem(path):
    try:
        streams = _streams(path)
        if not any(stream.get("codec_type") == "audio" for stream in streams):
            return "music has no audio stream"
        if ffprobe(path)["duration"] <= 0:
            return "music has no duration"
    except Exception as error:
        return "music cannot be decoded: " + str(error)
    return None


def stage_assemble(run_dir, series, approval):
    run_dir = Path(run_dir)
    count = len(series["segments"])
    errors = binding_errors(run_dir, series)
    if errors:
        raise SystemExit("cannot assemble: " + "; ".join(errors))
    cards = run_dir / "cards"
    cards.mkdir(parents=True, exist_ok=True)
    first = series["segments"][0]["palette"]
    title = make_card(cards / "title.mp4", first["ground"],
                      text=series["title"], accent=first.get("accent"))
    outro = make_card(cards / "outro.mp4", series["segments"][-1]["palette"]["ground"])

    clips = [_clip_path(run_dir, i) for i in range(1, count + 1)]
    missing = [str(p) for p in clips if not p.exists()]
    if missing:
        raise SystemExit("missing clips: " + ", ".join(missing))
    manifest = {"segments": [
        {"ordinal": i, "shot_id": series["segments"][i - 1]["shot_id"],
         "clip": str(clip), "clip_sha256": _sha256_file(clip),
         "voice": str(_voice_path(run_dir, i)),
         "voice_sha256": _sha256_file(_voice_path(run_dir, i))}
        for i, clip in enumerate(clips, start=1)
    ]}
    _write_json(run_dir / "assembly.json", manifest)
    silent = concat_files([title] + clips + [outro], run_dir / "video.mp4",
                          reencode_video=True, frames=total_frames(count),
                          frame_exact=True)

    voice_dir = run_dir / "voice"
    bad_voice = [i for i in range(1, count + 1)
                 if not voice_binding_ok(run_dir, series, i)]
    if bad_voice:
        raise SystemExit("voice artifacts missing or unbound: " + ", ".join(map(str, bad_voice)))
    lead = make_silence(voice_dir / "lead.wav", LEAD_SECONDS)
    tail = make_silence(voice_dir / "tail.wav", TAIL_SECONDS)
    padded = [
        normalize_voice(_voice_path(run_dir, i), voice_dir / f"pad_{i:02d}.wav")
        for i in range(1, count + 1)
    ]
    audio = concat_files([lead] + padded + [tail], run_dir / "voice.wav")

    music = captured_music(run_dir, series, approval)
    final = mux(silent, audio, run_dir / "final.mp4", music=music)
    probe = ffprobe(final)
    if probe["frames"] != total_frames(count):
        raise SystemExit(
            f"final has {probe['frames']} frames, expected {total_frames(count)}")
    return final


# ---------------------------------------------------------------- check


def assembly_errors(run_dir, series):
    manifest = _read_json(Path(run_dir) / "assembly.json") or {}
    entries = manifest.get("segments") or []
    errors = []
    count = len(series["segments"])
    if len(entries) != count:
        return [f"assembly manifest has {len(entries)} segments"]
    for i, entry in enumerate(entries, start=1):
        segment = series["segments"][i - 1]
        if entry.get("ordinal") != i or entry.get("shot_id") != segment["shot_id"]:
            errors.append(f"assembly entry {i} is out of order")
        clip = _clip_path(run_dir, i)
        stored_clip = Path(str(entry.get("clip") or ""))
        if not stored_clip.is_absolute():
            stored_clip = Path(run_dir) / stored_clip
        if stored_clip.resolve() != clip.resolve():
            errors.append(f"assembly entry {i} points at another clip")
        elif entry.get("clip_sha256") != _sha256_file(clip):
            errors.append(f"assembly entry {i} clip hash mismatch")
        voice = _voice_path(run_dir, i)
        stored_voice = Path(str(entry.get("voice") or ""))
        if not stored_voice.is_absolute():
            stored_voice = Path(run_dir) / stored_voice
        if stored_voice.resolve() != voice.resolve():
            errors.append(f"assembly entry {i} points at another voice")
        elif entry.get("voice_sha256") != _sha256_file(voice):
            errors.append(f"assembly entry {i} voice hash mismatch")
    return errors


def check_run(run_dir, allow_candidate=False, segments_range=(SEGMENTS, SEGMENTS)):
    run_dir = Path(run_dir)
    series, approval = load_run(run_dir, segments_range=segments_range)
    count = len(series["segments"])
    errors = []
    ledger = _read_json(run_dir / "ledger.json")
    report = _read_json(run_dir / "long-run.json") or {}
    status = report.get("status")
    candidate = allow_candidate and status == "checking"
    if status != "completed" and not candidate:
        errors.append("run is not marked completed: " + str(status))
    errors.extend("unknown submission: " + entry["key"]
                  for entry in blocking_entries(ledger, "tts")
                           + blocking_entries(ledger, "kie"))

    for ordinal in range(1, count + 1):
        previz = _previz_path(run_dir, ordinal)
        if not previz_ok(previz):
            errors.append(f"previz {ordinal:02d} missing or outside 360 frames 480x854 24 fps")
        clip = _clip_path(run_dir, ordinal)
        if not clip_ok(clip):
            errors.append(f"clip {ordinal:02d} missing or outside 360 frames 480x854 24 fps")

    for card in ("title", "outro"):
        card_path = run_dir / "cards" / f"{card}.mp4"
        if not card_path.exists():
            errors.append(f"{card} card missing")
        else:
            probe = ffprobe(card_path)
            if probe["frames"] != CARD_FRAMES:
                errors.append(f"{card} card has {probe['frames']} frames")
            if (probe["width"], probe["height"]) != (WIDTH, HEIGHT):
                errors.append(f"{card} card has wrong dimensions")

    errors.extend(binding_errors(run_dir, series))
    errors.extend(assembly_errors(run_dir, series))
    errors.extend(
        f"narration {ordinal:02d} missing or unbound"
        for ordinal in range(1, count + 1)
        if not voice_binding_ok(run_dir, series, ordinal)
    )

    final = run_dir / "final.mp4"
    if not final.exists():
        errors.append("final.mp4 missing")
        return errors
    probe = ffprobe(final)
    if probe["frames"] != total_frames(count):
        errors.append(
            f"final has {probe['frames']} frames, expected {total_frames(count)}")
    if (probe["width"], probe["height"]) != (WIDTH, HEIGHT):
        errors.append(f"final is {probe['width']}x{probe['height']}")
    if abs(probe["fps"] - FPS) > 0.01:
        errors.append(f"final is {probe['fps']} fps")
    if abs(probe["duration"] - total_seconds(count)) > 0.25:
        errors.append(
            f"final lasts {probe['duration']:.2f} s, expected {total_seconds(count)}")
    streams = _streams(final)
    video = next((s for s in streams if s.get("codec_type") == "video"), {})
    audio = next((s for s in streams if s.get("codec_type") == "audio"), {})
    if video.get("codec_name") != "h264":
        errors.append("final video codec is not h264")
    if audio.get("codec_name") != "aac":
        errors.append("final audio codec is not aac")
    if audio.get("channels") != 2:
        errors.append("final audio is not stereo")
    if mean_volume(final) <= -50:
        errors.append("final audio is silent")
    errors.extend(black_errors(black_runs(final), duration=total_seconds(count)))

    expected = [segment["shot_id"] for segment in series["segments"]]
    record = _read_json(run_dir / "long-run.json") or {}
    mapped = [entry.get("shot_id") for entry in record.get("segments", [])]
    errors.extend(mapping_errors(mapped, expected))
    loudness = integrated_loudness(final)
    if loudness is None:
        errors.append("integrated loudness could not be measured")
    elif not -16.0 <= loudness <= -12.0:
        errors.append(f"integrated loudness {loudness} LUFS outside -16..-12")
    if not candidate:
        recorded = record.get("final_sha256")
        if not recorded:
            errors.append("no accepted final hash recorded")
        elif recorded != _sha256_file(final):
            errors.append("final.mp4 changed after it was recorded")
    return errors


def _streams(path):
    result = _run([
        "ffprobe", "-v", "error", "-show_entries",
        "stream=codec_type,codec_name,channels,width,height,pix_fmt,"
        "r_frame_rate,sample_rate", "-of", "json", str(path),
    ])
    return json.loads(result.stdout).get("streams") or []


def _safe_duration(path):
    try:
        return ffprobe(path)["duration"]
    except Exception:
        return None


def write_report(run_dir, series, approval, status="completed", error=None):
    run_dir = Path(run_dir)
    ledger = _read_json(run_dir / "ledger.json", {"entries": []})
    record = _read_json(run_dir / "long-run.json", {}) or {}
    final_path = run_dir / "final.mp4"
    observed_final_sha = _sha256_file(final_path) if final_path.exists() else None
    accepted_final_sha = (observed_final_sha if status == "completed"
                          else record.get("final_sha256"))
    record.update({
        "status": status,
        "error": error,
        "series_id": series["series_id"],
        "run_id": series["run_id"],
        "run_uuid": approval["run_uuid"],
        "series_sha256": approval["series_sha256"],
        "plan_sha256": approval.get("plan_sha256"),
        "previz_provider": approval.get("previz_provider", "janction"),
        "approved_budget_usd": approval["approved_budget_usd"],
        "ledger_state": ledger_state(ledger),
        "ledger": ledger,
        "uploads": (_read_json(run_dir / "uploads.json") or {}).get("uploads", {}),
        "segments": [
            {"ordinal": i, "shot_id": s["shot_id"],
             "clip": str(_clip_path(run_dir, i)),
             "clip_sha256": (
                 _sha256_file(_clip_path(run_dir, i))
                 if _clip_path(run_dir, i).exists() else None
             ),
             "voice": str(_voice_path(run_dir, i)),
             "voice_duration": (
                 _safe_duration(_voice_path(run_dir, i))
                 if _voice_path(run_dir, i).exists() else None
             )}
            for i, s in enumerate(series["segments"], start=1)
        ],
        "final": str(run_dir / "final.mp4"),
        "final_sha256": accepted_final_sha,
        "observed_final_sha256": observed_final_sha,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    })
    _write_json(run_dir / "long-run.json", record)
    return record


# ---------------------------------------------------------------- commands


def pending_work(series, run_dir, provider=None):
    """Work that still needs a NEW paid submission, not polling or finalizing."""
    run_dir = Path(run_dir)
    ledger = _read_json(run_dir / "ledger.json", {"entries": []})
    approval = _read_json(run_dir / "approval.json", {})
    run_uuid = approval.get("run_uuid", "")
    provider = provider or approval.get("previz_provider", "janction")
    local_previz = provider != "janction"
    previz = 0
    kie = 0
    kie_exhausted = 0
    kie_credits = 0.0
    kie_usd = 0.0
    kie_retry_usd = 0.0
    voice_chars = 0
    for i in range(1, len(series["segments"]) + 1):
        if not local_previz and not previz_ok(_previz_path(run_dir, i)):
            entries = [find_entry(ledger, f"{run_uuid}-previz-{i:02d}-a{attempt}")
                       for attempt in (1, 2)]
            covered = any(
                e and (
                    e["state"] == "committed"
                    or (e["state"] == "intent" and e.get("provider_id"))
                )
                for e in entries
            )
            exhausted = any(e and e["state"] == "failed" for e in entries[1:])
            if not covered and not exhausted:
                previz += 1
        if not voice_binding_ok(run_dir, series, i):
            voice_chars += (
                len(series["segments"][i - 1]["narration"])
                * tts_attempts_needed(run_dir, series, ledger, run_uuid, i)
            )
        if not clip_ok(_clip_path(run_dir, i)):
            entries = [find_entry(ledger, f"{run_uuid}-kie-{i:02d}-a{attempt}")
                       for attempt in (1, 2)]
            covered = any(
                e and (
                    e["state"] == "committed"
                    or (e["state"] == "intent" and e.get("provider_id"))
                )
                for e in entries
            )
            if not covered:
                e1, e2 = entries
                if e2 and e2["state"] == "failed":
                    attempts = 0
                    kie_exhausted += 1
                elif e1 and e1["state"] == "failed":
                    attempts = 1
                else:
                    attempts = 2
                if attempts:
                    # Price an existing reference at its measured duration, not the nominal
                    # segment length; submission quotes the same value.
                    seconds = series["segment_seconds"]
                    path = _previz_path(run_dir, i)
                    if previz_ok(path):
                        try:
                            seconds = ffprobe(path)["duration"]
                        except Exception:  # noqa: BLE001 - fall back to the nominal length
                            pass
                    per_clip = provider_caps.quote(
                        series["kie"]["model"], series["segment_seconds"], seconds,
                        for_spend=False)
                    kie += 1
                    kie_credits += attempts * per_clip["credits"]
                    kie_usd += attempts * per_clip["base_usd"]
                    kie_retry_usd += (attempts - 1) * per_clip["retry_allowance_usd"]
    previz_yen = (0.0 if local_previz else
                  previz * SEGMENT_FRAMES * JANCTION_GPU_SECONDS_PER_FRAME
                  * JANCTION_JPY_PER_GPU_SECOND)
    previz_usd = previz_yen * JPY_PER_USD
    previz_reserve = previz_usd * RETRY_RESERVE_FRACTION
    tts_usd = voice_chars * TTS_USD_PER_CREDIT
    return {
        "previz_jobs": previz,
        "voice_characters": voice_chars,
        "kie_tasks": kie,
        "kie_exhausted": kie_exhausted,
        "kie_credits": round(kie_credits, 4),
        "previz_yen": previz_yen,
        "usd": round(previz_usd + previz_reserve + kie_usd + tts_usd, 4),
        "retry_reserve_usd": round(previz_reserve + kie_retry_usd, 4),
    }


def command_plan(args, segments_range=(SEGMENTS, SEGMENTS)):
    series = validate_series(load_series(args.series), dry_run=args.dry_run,
                             segments_range=segments_range)
    if args.out:
        validate_run_path(args.out, series)
    summary = plan_summary(series, getattr(args, "previz_provider", "janction"))
    if args.forma_preview:
        if not args.out:
            raise SystemExit("--forma-preview requires --out")
        preview = Path(args.out) / "forma-preview"
        preview.mkdir(parents=True, exist_ok=True)
        spec_path = preview / "scene_spec.json"
        # shortcut: shot 1 only; forma_preview.py --spec covers the other shots
        _write_json(spec_path, derive_scene_spec(series, series["segments"][0]))
        try:
            summary["forma_preview"] = forma_preview.render_preview(spec_path, preview)
        except RuntimeError as error:
            raise SystemExit("forma preview failed: " + str(error))
    estimated = summary["total_usd"]
    if args.dry_run:
        summary["dry_run"] = True
        summary["within_budget"] = estimated <= series["budget_usd"]
    print(json.dumps(summary, indent=2))
    return 0 if estimated <= series["budget_usd"] else 3


def preflight_report(series, approval=None, run_dir=None, provider=None):
    """Every feasibility gate in one place.

    The CLI raises on this report (_preflight); the dashboard only displays it,
    so the two can never disagree about whether a run may start.
    """
    approval = approval or {}
    provider = provider or approval.get("previz_provider", "janction")
    run_dir = Path(run_dir) if run_dir else Path(__file__).resolve().parent
    checks = []

    def add(cid, ok, required, actual, message, fix=""):
        checks.append({"id": cid, "ok": bool(ok), "required": required,
                       "actual": actual, "message": message, "fix": fix})

    binaries = ["ffmpeg", "ffprobe"]
    if provider == "janction":
        binaries.append("janction-render")
    elif provider == "threejs":
        binaries.extend(["node", "npx"])
    else:
        binaries.append("npx")
    for binary in binaries:
        found = shutil.which(binary)
        add("binary:" + binary, bool(found), "on PATH",
            "found" if found else "missing",
            binary + " is not installed", "install " + binary)
    names = ["KIE_API_KEY", "ELEVENLABS_API_KEY"]
    if provider == "janction":
        names.append("JANCTION_RENDER_API_KEY")
    for name in names:
        present = bool(os.environ.get(name))
        add("env:" + name, present, "set", "set" if present else "missing",
            name + " is not set", "export " + name)
    run_dir.mkdir(parents=True, exist_ok=True)
    free = shutil.disk_usage(run_dir).free
    add("disk", free >= MIN_FREE_BYTES, f">= {MIN_FREE_BYTES} bytes", free,
        f"not enough free disk: {free} bytes", "free disk space")
    if series and series.get("music"):
        source = Path(series["music"]).expanduser()
        captured = next(run_dir.glob("music.*"), None)
        target = captured or source
        if target.exists():
            problem = music_problem(target)
        else:
            problem = f"music file not found: {target}"
        add("music", problem is None, "one audio stream with duration",
            problem or "ok", problem or "", "fix or remove the music path")
    pending = pending_work(series, run_dir, provider) if series else None
    if pending and approval.get("approved_budget_usd") is not None:
        state = ledger_state(_read_json(run_dir / "ledger.json", {"entries": []}))
        available = (approval["approved_budget_usd"]
                     - state["spent_usd"] - state["reserved_usd"])
        add("budget", pending["usd"] <= available + 1e-9,
            f"<= ${available:.2f}", f"${pending['usd']}",
            f"remaining work ${pending['usd']} exceeds available authorization "
            f"${available:.2f} (approved ${approval['approved_budget_usd']})",
            "raise the approved budget or trim the series")
    if pending and pending.get("kie_exhausted"):
        add("kie:exhausted", False, "0 shots with exhausted retries",
            pending["kie_exhausted"],
            f"{pending['kie_exhausted']} shot(s) exhausted their KIE retry",
            "reconcile the shot manually before resuming")
    if pending and pending["kie_tasks"]:
        model = series["kie"]["model"]
        caps = provider_caps.CAPABILITIES.get(model) or {}
        qualified = (caps.get("status") == "verified"
                     or provider_caps.is_qualified(model, series["segment_seconds"]))
        add("capability", qualified, f"{model} qualified for spend",
            "qualified" if qualified else caps.get("status", "unknown"),
            f"{model} at {series['segment_seconds']} s is not qualified for spend",
            "run the approved capability probe (P7-0a)")
    if pending and pending["kie_tasks"] and os.environ.get("KIE_API_KEY"):
        need = pending["kie_credits"]
        try:
            credits = kie_credits(os.environ["KIE_API_KEY"])
            add("kie", credits >= need, f">= {need:.0f} credits", credits,
                f"KIE balance too low: {credits} credits", "top up KIE")
        except Exception as error:  # noqa: BLE001 - shown to the operator
            add("kie", False, f">= {need:.0f} credits", "unreadable",
                "KIE balance unavailable: " + _redact_credentials(str(error)),
                "check KIE_API_KEY")
    if pending and pending["voice_characters"] and os.environ.get("ELEVENLABS_API_KEY"):
        need = pending["voice_characters"]
        try:
            remaining, tier = elevenlabs_account(os.environ["ELEVENLABS_API_KEY"])
            add("elevenlabs:quota", remaining >= need, f">= {need} characters",
                remaining, f"ElevenLabs quota too low: {remaining} characters left",
                "top up ElevenLabs")
            add("elevenlabs:tier", tier != "free",
                "a paid plan", tier or "unknown",
                "ElevenLabs API requires a paid plan (tier: free); "
                "upgrade before generating narration", "upgrade ElevenLabs")
        except Exception as error:  # noqa: BLE001
            add("elevenlabs:quota", False, f">= {need} characters", "unreadable",
                "ElevenLabs account unavailable: " + _redact_credentials(str(error)),
                "check ELEVENLABS_API_KEY")
    if pending and pending["previz_jobs"] and provider == "janction":
        need = pending["previz_yen"] * (1 + RETRY_RESERVE_FRACTION)
        try:
            balance = janction_balance_yen()
            if balance is None:
                add("janction", False, f">= {need:.0f} JPY", "unreadable",
                    "JANCTION balance could not be read; refusing to spend",
                    "check janction-render login")
            else:
                add("janction", balance >= need, f">= {need:.0f} JPY", balance,
                    f"JANCTION balance too low: {balance} JPY", "top up JANCTION")
        except Exception as error:  # noqa: BLE001
            add("janction", False, f">= {need:.0f} JPY", "unreadable",
                "JANCTION balance unavailable: " + _redact_credentials(str(error)),
                "check janction-render login")
    failed = [check["id"] for check in checks if not check["ok"]]
    return {"ok": not failed, "checks": checks, "failed": failed,
            "provider": provider,
            "checked_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}


def _preflight(series, approval, run_dir):
    report = preflight_report(series, approval, run_dir)
    for check in report["checks"]:
        if not check["ok"]:
            raise SystemExit(check["message"])


def _execute(out, series, approval, args, segments_range=(SEGMENTS, SEGMENTS),
             gate=True):
    try:
        pipeline.refuse_paid_execution("live paid execution")
    except pipeline.PaidExecutionDisabled as error:
        raise SystemExit(str(error)) from None
    out = Path(out)
    try:
        if gate:
            _preflight(series, approval, out)
        ledger_path = out / "ledger.json"
        stage_previz(out, series, approval, ledger_path, args.max_yen)
        stage_voice(out, series, approval, ledger_path, os.environ["ELEVENLABS_API_KEY"])
        stage_clips(out, series, approval, ledger_path, os.environ["KIE_API_KEY"])
        stage_assemble(out, series, approval)
        write_report(out, series, approval, status="checking")
        errors = check_run(out, allow_candidate=True, segments_range=segments_range)
        if errors:
            raise SystemExit("check failed: " + "; ".join(errors))
        record = write_report(out, series, approval)
        errors = check_run(out, segments_range=segments_range)
        if errors:
            raise SystemExit("check failed: " + "; ".join(errors))
    except BaseException as error:
        message = _redact_credentials(str(error))
        try:
            write_report(out, series, approval, status="failed", error=message)
        except Exception:
            pass
        if isinstance(error, KeyboardInterrupt):
            raise
        if isinstance(error, SystemExit):
            raise SystemExit(message) from None
        raise SystemExit(message) from None
    print("final:", record["final"])


def command_render(args, segments_range=(SEGMENTS, SEGMENTS)):
    series_path = Path(args.series)
    series = validate_series(load_series(series_path), segments_range=segments_range)
    out = validate_run_path(args.out, series)
    approved = min(_finite_number(series["budget_usd"], "budget_usd"),
                   _finite_number(args.approve_budget, "approve budget", minimum=0.01))
    provider = getattr(args, "previz_provider", "janction")
    if provider not in PREVIZ_PROVIDERS:
        raise SystemExit("--previz-provider must be one of " + ", ".join(PREVIZ_PROVIDERS))
    try:
        review = validate_review_binding(series_path)
    except ReviewError as error:
        raise SystemExit(str(error)) from None
    try:
        pipeline.refuse_paid_execution("live render")
    except pipeline.PaidExecutionDisabled as error:
        raise SystemExit(str(error)) from None
    out.mkdir(parents=True, exist_ok=True)
    with run_lock(out):
        # Gate first: a blocked render must not leave an "approved" run behind.
        _preflight(series, {"approved_budget_usd": approved,
                            "previz_provider": provider}, out)
        approval = init_run(out, series, approved, provider, review)
        _execute(out, series, approval, args, segments_range=segments_range,
                 gate=False)
    return 0


def command_resume(args, segments_range=(SEGMENTS, SEGMENTS)):
    try:
        pipeline.refuse_paid_execution("run resume")
    except pipeline.PaidExecutionDisabled as error:
        raise SystemExit(str(error)) from None
    out = Path(args.run)
    series, approval = load_run(out, segments_range=segments_range)
    out = validate_run_path(out, series)
    with run_lock(out):
        _execute(out, series, approval, args, segments_range=segments_range)
    return 0


def command_check(args, segments_range=(SEGMENTS, SEGMENTS)):
    errors = check_run(args.run, segments_range=segments_range)
    if errors:
        for error in errors:
            print("FAIL:", error)
        return 1
    series, _approval = load_run(args.run, segments_range=segments_range)
    count = len(series["segments"])
    print(f"OK: {count} clips, {total_frames(count)} frames, voice present, "
          "no black runs, mapping ordered")
    return 0


def command_previz(args, segments_range=(SEGMENTS, SEGMENTS)):
    """Refresh local previz only. Refuses any run not pinned to sculta."""
    out = Path(args.run)
    series, approval = load_run(out, segments_range=segments_range)
    provider = approval.get("previz_provider", "janction")
    if provider not in ("sculta", "threejs"):
        raise SystemExit(
            f"previz is local-only; this run is pinned to {provider}: {out}")
    out = validate_run_path(out, series)
    with run_lock(out):
        stage_previz(out, series, approval, out / "ledger.json", 0)
    record = _read_json(out / "long-run.json", {}) or {}
    shots = (record.get("providers") or {}).get("previz") or {}
    print(json.dumps({
        "run": str(out),
        "provider": "sculta",
        "revision": sculta_previz.REVISION,
        "shots": {k: {"shot_id": v.get("shot_id"), "sha256": v.get("sha256"),
                      "revision": v.get("revision")}
                  for k, v in sorted(shots.items())},
    }, indent=2))
    return 0


def command_reconcile(args, segments_range=(SEGMENTS, SEGMENTS)):
    """Record the real outcome of an intent/unknown entry; never guesses."""
    out = Path(args.run)
    ledger_path = out / "ledger.json"
    if not ledger_path.exists():
        raise SystemExit("no ledger.json in " + str(out))
    if args.outcome not in ("committed", "failed"):
        raise SystemExit("--outcome must be committed or failed")
    usd = _finite_number(args.usd, "usd", minimum=0.0)
    with run_lock(out):
        ledger = _read_json(ledger_path)
        entry = find_entry(ledger, args.key)
        if entry is None:
            raise SystemExit("no ledger entry for " + args.key)
        if entry["state"] not in ("intent", "unknown"):
            raise SystemExit(f"entry {args.key} is already {entry['state']}")
        if args.outcome == "committed":
            commit(ledger, args.key, usd, cost_status="provider")
        else:
            release(ledger, args.key, note=args.evidence or "reconciled manually",
                    charged_usd=usd, allow_unknown=True)
        find_entry(ledger, args.key)["reconciled"] = {
            "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "outcome": args.outcome,
            "evidence": args.evidence or "",
        }
        _write_json(ledger_path, ledger)
    state = ledger_state(ledger)
    print(json.dumps({"key": args.key, "state": args.outcome,
                      "spent_usd": state["spent_usd"],
                      "reserved_usd": state["reserved_usd"],
                      "unknown": state["unknown"]}, indent=2))
    return 0


def load_env_file(path=ENV_FILE, environ=None):
    """Load KEY=VALUE lines from a .env file; variables already set win."""
    environ = os.environ if environ is None else environ
    try:
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        return
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        environ.setdefault(name.strip(), value)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    plan = sub.add_parser("plan", help="validate the series and print the plan and cost")
    plan.add_argument("--series", required=True)
    plan.add_argument("--out", help="run directory the plan would use")
    plan.add_argument("--dry-run", action="store_true", help="offline; no keys, no network")
    plan.add_argument("--forma-preview", action="store_true",
                      help="render the offline 4-view Forma proxy for shot 1 into --out/forma-preview")
    plan.set_defaults(fn=command_plan)

    render = sub.add_parser("render", help="run the full pipeline; spends money")
    render.add_argument("--series", required=True)
    render.add_argument("--out", required=True)
    render.add_argument("--approve-budget", type=float, required=True, help="USD ceiling")
    render.add_argument("--max-yen", type=int, default=40, help="per-job JANCTION ceiling")
    render.set_defaults(fn=command_render)

    resume = sub.add_parser("resume", help="continue an existing run from its snapshot")
    resume.add_argument("--run", required=True)
    resume.add_argument("--max-yen", type=int, default=40)
    resume.set_defaults(fn=command_resume)

    check = sub.add_parser("check", help="verify artifacts without spending")
    check.add_argument("--run", required=True)
    check.set_defaults(fn=command_check)

    reconcile = sub.add_parser(
        "reconcile", help="record the real outcome of an intent or unknown entry")
    reconcile.add_argument("--run", required=True)
    reconcile.add_argument("--key", required=True, help="ledger operation key")
    reconcile.add_argument("--outcome", required=True, choices=("committed", "failed"))
    reconcile.add_argument("--usd", required=True, type=float,
                           help="amount the provider actually charged")
    reconcile.add_argument("--evidence", default="",
                           help="provider receipt id, statement line, or URL")
    reconcile.set_defaults(fn=command_reconcile)

    args = parser.parse_args(argv)
    if args.command not in ("render", "resume"):
        load_env_file()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
