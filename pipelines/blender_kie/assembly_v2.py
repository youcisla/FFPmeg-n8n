"""Variable-duration assembly from the Cinematic IR (P5-5).

Each shot is normalized to its own frame count, so a mixed-duration IR assembles
frame-exactly. Only approved candidates are assembled; a rerun reuses a segment only when
its stored cache identity still describes the current source and ffmpeg, and rebuilds the
rest.

shortcut: only the "cut" transition is assembled; fades and dissolves are refused until the
frame-count math for them is defined and tested.
"""

import functools
import os
import subprocess
from pathlib import Path

import cinematic_ir
import long_pipeline as core
import shot_state
import timeline as timeline_v1

# Bump when normalization changes what the same source bytes become.
NORMALIZATION_VERSION = 2


class AssemblyError(ValueError):
    pass


@functools.lru_cache(maxsize=1)
def _ffmpeg_fingerprint():
    """The tool version string that decides how a source is normalized."""
    lines = (core._run(["ffmpeg", "-version"]).stdout or "").strip().splitlines()
    return lines[0].strip() if lines else "ffmpeg"


def _profile_dimensions(ir, width=None, height=None):
    """Output size: explicit arguments win, then the profile kept in the IR's legacy config."""
    if width is None or height is None:
        config = (ir.get("legacy") or {}).get("series_config") or {}
        if "resolution" in config:
            resolution = config["resolution"]
            if not isinstance(resolution, (list, tuple)) or len(resolution) != 2:
                raise AssemblyError(
                    f"profile resolution must be [width, height], got {resolution!r}")
            for value in resolution:
                if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
                    raise AssemblyError(
                        f"profile resolution has an invalid dimension: {value!r}")
            width = resolution[0] if width is None else width
            height = resolution[1] if height is None else height
    return (core.WIDTH if width is None else int(width),
            core.HEIGHT if height is None else int(height))


def segment_identity(shot_id, source, frames, fps, width=None, height=None):
    """Everything a cached segment is bound to; any difference forces a rebuild."""
    return {
        "shot_id": shot_id,
        "source_sha256": core._sha256_file(source),
        "frames": int(frames),
        "fps": fps,
        "width": core.WIDTH if width is None else int(width),
        "height": core.HEIGHT if height is None else int(height),
        "normalization_version": NORMALIZATION_VERSION,
        "ffmpeg": _ffmpeg_fingerprint(),
    }


def _source_path(run_dir, shot_id, stored):
    recorded = str((stored or {}).get("source") or "")
    if not recorded:
        return Path(run_dir) / "shots" / shot_id / "candidate.mp4"
    path = Path(recorded)
    return path if path.is_absolute() else Path(run_dir) / path


def _rebuild(source, target, frames, width, height, fps):
    """Normalize beside the target, fsync, then swap so a crash leaves no partial target."""
    tmp = target.with_name(target.stem + ".tmp" + target.suffix)
    core.normalize_video(source, tmp, frames=frames,
                         width=width, height=height, fps=fps)
    with open(tmp, "rb+") as handle:  # Windows cannot fsync a read-only handle
        os.fsync(handle.fileno())
    os.replace(tmp, target)


def _segment_target(run_dir, ordinal):
    return Path(run_dir) / "assembly" / f"seg-{ordinal:02d}.mp4"


def _segment_reusable(target, stored, identity, frames):
    """True only when the cache entry, the current source and the file bytes all agree."""
    if not (target.exists()
            and stored.get("identity") == identity
            and stored.get("frames") == frames
            and stored.get("segment_sha256") == core._sha256_file(target)):
        return False
    try:
        return core.ffprobe(target)["frames"] == frames
    except (subprocess.CalledProcessError, OSError, ValueError):
        return False


def _segment_record(entry, source, identity, target):
    return {
        "ordinal": entry["ordinal"],
        "shot_id": entry["shot_id"],
        "duration_seconds": entry["duration_seconds"],
        "frames": entry["frames"],
        "source": str(source),
        "source_sha256": identity["source_sha256"],
        "identity": identity,
        "segment": str(target),
        "segment_sha256": core._sha256_file(target),
    }


def plan_frames(ir, width=None, height=None):
    cinematic_ir.validate(ir)
    # Frame counts do not depend on size, but the resolved profile must be valid here too.
    _profile_dimensions(ir, width, height)
    fps = ir["project"]["fps"]
    entries = []
    total = 2 * core.CARD_FRAMES
    for ordinal, shot in enumerate(ir["shots"], start=1):
        frames = int(float(shot["duration_seconds"]) * fps)
        entries.append({"ordinal": ordinal, "shot_id": shot["id"],
                        "duration_seconds": float(shot["duration_seconds"]),
                        "frames": frames})
        total += frames
    return entries, total, fps


def _approval_pairs(ir, inputs_sha_for):
    inputs_sha_for = inputs_sha_for or (lambda shot: shot_state.ir_shot_inputs(ir, shot))
    return [(shot["id"], inputs_sha_for(shot)) for shot in ir["shots"]]


def _validated_timeline(timeline):
    """Validate a timeline-v1 document, naming the first problems in the error."""
    problems = timeline_v1.validate(timeline)
    if problems:
        raise AssemblyError("timeline invalid: " + "; ".join(problems[:3]))


def _caption_texts(doc, cues, width, height):
    """Render the frozen timeline layer's SRT and ASS, surfacing its errors as ours."""
    rational = doc["project"]["fps_rational"]
    try:
        srt = timeline_v1.to_srt(cues, rational)
        ass = timeline_v1.to_ass(cues, rational, width=width, height=height)
    except ValueError as exc:
        raise AssemblyError(f"caption render failed: {exc}") from exc
    return srt, ass


def _write_atomic(path, text):
    tmp = path.with_name(path.stem + ".tmp" + path.suffix)
    try:
        tmp.write_text(text, encoding="utf8", newline="\n")
        os.replace(tmp, path)
    except OSError as exc:
        tmp.unlink(missing_ok=True)
        raise AssemblyError(f"caption write failed: {exc}") from exc


def _clear_captions(run_dir):
    for name in ("captions.srt", "captions.ass", "sequence-captioned.mp4"):
        (run_dir / name).unlink(missing_ok=True)


def _mux_captions(sequence, srt_path, target):
    """Copy video/audio from sequence and add the SRT as a soft subtitle track."""
    tmp = target.with_name(target.stem + ".tmp" + target.suffix)
    try:
        core._run([
            "ffmpeg", "-y", "-loglevel", "error",
            "-i", str(sequence), "-i", str(srt_path),
            "-map", "0:v:0", "-map", "0:a?", "-map", "1:s:0",
            "-c:v", "copy", "-c:a", "copy", "-c:s", "mov_text",
            "-metadata:s:s:0", "language=eng", str(tmp),
        ])
        os.replace(tmp, target)
    except (subprocess.CalledProcessError, OSError) as exc:
        tmp.unlink(missing_ok=True)
        raise AssemblyError(f"caption mux failed: {exc}") from exc


def _has_subtitle_stream(path):
    result = core._run([
        "ffprobe", "-v", "error", "-show_entries", "stream=codec_type",
        "-of", "csv=p=0", str(path)])
    return "subtitle" in result.stdout.split()


def assemble(run_dir, ir, inputs_sha_for=None, width=None, height=None, timeline=None):
    """Assemble the whole sequence; refuses unapproved shots or unsupported transitions."""
    run_dir = Path(run_dir)
    cues = None
    if timeline is not None:
        _validated_timeline(timeline)
        try:
            cues = timeline_v1.build_cues(timeline)
        except ValueError as exc:
            raise AssemblyError(f"caption cues failed: {exc}") from exc
    entries, total, fps = plan_frames(ir)
    width, height = _profile_dimensions(ir, width, height)
    for ordinal, shot in enumerate(ir["shots"], start=1):
        transition = shot.get("transition", "cut")
        if transition != "cut":
            raise AssemblyError(
                f"shot {ordinal:02d}: transition {transition!r} has no frame-exact "
                "implementation yet; only 'cut' is supported")
    shot_state.assert_all_approved(run_dir, _approval_pairs(ir, inputs_sha_for))

    seg_dir = run_dir / "assembly"
    seg_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = run_dir / "assembly.json"
    stored_by_slot = {
        (entry.get("ordinal"), entry.get("shot_id")): entry
        for entry in (core._read_json(manifest_path) or {}).get("segments") or []
    }
    segments = []
    manifest = {
        "fps": fps,
        "card_frames": core.CARD_FRAMES,
        "total_frames": total,
        "total_seconds": round(total / fps, 3),
        "segments": segments,
    }
    for entry in entries:
        source = run_dir / "shots" / entry["shot_id"] / "candidate.mp4"
        if not source.exists():
            raise AssemblyError("approved candidate is missing for shot " + entry["shot_id"])
        target = _segment_target(run_dir, entry["ordinal"])
        identity = segment_identity(entry["shot_id"], source, entry["frames"], fps,
                                    width=width, height=height)
        stored = stored_by_slot.get((entry["ordinal"], entry["shot_id"])) or {}
        if not _segment_reusable(target, stored, identity, entry["frames"]):
            _rebuild(source, target, entry["frames"], width, height, fps)
        segments.append(_segment_record(entry, source, identity, target))
        # Persist right after the swap: the segment is now usable and a later crash must
        # not make the next run rebuild or, worse, reuse it under an older identity.
        core._write_json(manifest_path, manifest)

    cards = run_dir / "cards"
    cards.mkdir(parents=True, exist_ok=True)
    palette = ir["shots"][0].get("palette") or {}
    title = core.make_card(cards / "title.mp4", palette.get("ground", "#1b2430"),
                           frames=core.CARD_FRAMES, text=ir["project"]["title"],
                           accent=palette.get("accent"),
                           width=width, height=height, fps=fps)
    outro = core.make_card(cards / "outro.mp4",
                           (ir["shots"][-1].get("palette") or {}).get("ground", "#1b2430"),
                           frames=core.CARD_FRAMES,
                           width=width, height=height, fps=fps)

    sequence = run_dir / "sequence.mp4"
    core.concat_files([title] + [Path(entry["segment"]) for entry in segments] + [outro],
                      sequence, reencode_video=True, frames=total,
                      width=width, height=height, fps=fps, frame_exact=True)
    probe = core.ffprobe(sequence)
    if probe["frames"] != total:
        raise AssemblyError(
            f"sequence has {probe['frames']} frames, expected {total}")
    if timeline is not None:
        _clear_captions(run_dir)
        if cues:
            srt, ass = _caption_texts(timeline, cues, width, height)
            srt_path = run_dir / "captions.srt"
            _write_atomic(srt_path, srt)
            _write_atomic(run_dir / "captions.ass", ass)
            captioned = run_dir / "sequence-captioned.mp4"
            _mux_captions(sequence, srt_path, captioned)
            manifest["captions"] = {
                "cue_count": len(cues),
                "srt_sha256": core._sha256_bytes(srt.encode("utf8")),
                "ass_sha256": core._sha256_bytes(ass.encode("utf8")),
                "captioned_sha256": core._sha256_file(captioned),
            }
        else:
            manifest["captions"] = None
        core._write_json(manifest_path, manifest)
    return sequence


def _caption_errors(run_dir, doc, manifest, width, height):
    """Rebuild the expected captions and compare them to the files and the manifest."""
    errors = []
    problems = timeline_v1.validate(doc)
    if problems:
        return ["timeline: " + problem for problem in problems]
    try:
        cues = timeline_v1.build_cues(doc)
    except ValueError as exc:
        return [f"timeline: {exc}"]
    recorded = manifest.get("captions")
    names = ("captions.srt", "captions.ass", "sequence-captioned.mp4")
    if not cues:
        if recorded is not None:
            errors.append("assembly.json records captions for a timeline with no cues")
        for name in names:
            if (run_dir / name).exists():
                errors.append(name + " exists for a timeline with no cues")
        return errors
    try:
        srt, ass = _caption_texts(doc, cues, width, height)
    except AssemblyError as exc:
        return errors + [str(exc)]
    expected = {
        "cue_count": len(cues),
        "srt_sha256": core._sha256_bytes(srt.encode("utf8")),
        "ass_sha256": core._sha256_bytes(ass.encode("utf8")),
    }
    if not isinstance(recorded, dict):
        errors.append("assembly.json has no caption record")
    else:
        if recorded.get("cue_count") != expected["cue_count"]:
            errors.append(f"caption cue count is {recorded.get('cue_count')}, "
                          f"expected {expected['cue_count']}")
        for name, key in (("captions.srt", "srt_sha256"),
                          ("captions.ass", "ass_sha256")):
            path = run_dir / name
            if not path.exists():
                errors.append(name + " is missing")
            elif core._sha256_file(path) != expected[key]:
                errors.append(name + " does not match the timeline")
            if recorded.get(key) != expected[key]:
                errors.append(f"assembly.json {key} does not match the timeline")
    captioned = run_dir / "sequence-captioned.mp4"
    if not captioned.exists():
        errors.append("sequence-captioned.mp4 is missing")
    else:
        try:
            has_subtitle = _has_subtitle_stream(captioned)
        except (subprocess.CalledProcessError, OSError):
            has_subtitle = False
        if not has_subtitle:
            errors.append("sequence-captioned.mp4 has no subtitle stream")
        if isinstance(recorded, dict) and recorded.get("captioned_sha256") != \
                core._sha256_file(captioned):
            errors.append("sequence-captioned.mp4 does not match the assembly record")
    return errors


def check(run_dir, ir, inputs_sha_for=None, width=None, height=None, timeline=None):
    """Return every mismatch between the IR, the approvals, the segments and the sequence."""
    run_dir = Path(run_dir)
    errors = [f"shot {shot_id}: " + "; ".join(problems)
              for shot_id, problems in shot_state.unapproved(
                  run_dir, _approval_pairs(ir, inputs_sha_for))]
    entries, total, fps = plan_frames(ir)
    width, height = _profile_dimensions(ir, width, height)
    manifest = core._read_json(run_dir / "assembly.json") or {}
    if timeline is not None:
        errors.extend(_caption_errors(run_dir, timeline, manifest, width, height))
    segments = manifest.get("segments") or []
    if manifest.get("total_frames") != total:
        errors.append(f"assembly total_frames is {manifest.get('total_frames')}, expected {total}")
    if len(segments) != len(entries):
        errors.append(f"assembly has {len(segments)} segments, expected {len(entries)}")
    for expected, stored in zip(entries, segments):
        label = f"segment {expected['ordinal']:02d}"
        if stored.get("shot_id") != expected["shot_id"]:
            errors.append(label + " is out of order")
        if stored.get("frames") != expected["frames"]:
            errors.append(f"{label} records {stored.get('frames')} frames, "
                          f"expected {expected['frames']}")
        source = _source_path(run_dir, expected["shot_id"], stored)
        if not source.exists():
            errors.append(label + " source is missing")
        else:
            if stored.get("source_sha256") != core._sha256_file(source):
                errors.append(label + " source bytes changed since assembly")
            if stored.get("identity") != segment_identity(
                    expected["shot_id"], source, expected["frames"], fps,
                    width=width, height=height):
                errors.append(label + " cache identity does not match the current shot")
        segment = Path(str(stored.get("segment") or ""))
        if not segment.is_absolute():
            segment = run_dir / segment
        if not segment.exists():
            errors.append(label + " file is missing")
            continue
        probe = core.ffprobe(segment)
        if probe["frames"] != expected["frames"]:
            errors.append(f"{label} has {probe['frames']} frames, "
                          f"expected {expected['frames']}")
        elif stored.get("segment_sha256") != core._sha256_file(segment):
            errors.append(label + " bytes do not match the assembly record")
    sequence = run_dir / "sequence.mp4"
    if not sequence.exists():
        errors.append("sequence.mp4 missing")
        return errors
    try:
        probe = core.ffprobe(sequence)
    except (subprocess.CalledProcessError, OSError, ValueError):
        errors.append("sequence.mp4 cannot be probed")
        return errors
    if probe["frames"] != total:
        errors.append(f"sequence has {probe['frames']} frames, expected {total}")
    if (probe["width"], probe["height"]) != (width, height):
        errors.append(f"sequence is {probe['width']}x{probe['height']}, "
                      f"expected {width}x{height}")
    if abs(probe["fps"] - fps) > 0.01:
        errors.append(f"sequence is {probe['fps']} fps, expected {fps}")
    return errors


# IMP-E6: selective repair. Local segment normalization only; no provider is called.
MAX_REBUILD_ATTEMPTS = 2
_DERIVED_OUTPUTS = ("sequence.mp4", "sequence-captioned.mp4", "captions.srt", "captions.ass")


def _manifest_slot(manifest, entry):
    """The entry's ordinal slot, or None when the manifest cannot hold its record."""
    segments = manifest.get("segments")
    slot = entry["ordinal"] - 1
    if (not isinstance(segments, list) or slot < 0 or slot >= len(segments)
            or not isinstance(segments[slot], dict)
            or (segments[slot].get("ordinal"), segments[slot].get("shot_id"))
            != (entry["ordinal"], entry["shot_id"])):
        return None
    return slot


def _sequence_error(errors):
    """True when check() blamed sequence.mp4 itself, not the captioned copy."""
    return any(error.startswith("sequence.mp4")
               or error.startswith("sequence has ")
               or error.startswith("sequence is ")
               for error in errors)


def repair(run_dir, ir, inputs_sha_for=None, timeline=None):
    """Rebuild only the invalid segments and report what else must be regenerated.

    Segment files are normalized locally, at most MAX_REBUILD_ATTEMPTS times each; approvals
    and the ledger are never touched. Derived outputs are invalidated in the returned plan,
    not deleted: the caller re-runs assemble to regenerate them.
    """
    run_dir = Path(run_dir)
    entries, _, fps = plan_frames(ir)
    width, height = _profile_dimensions(ir)
    if timeline is not None:
        _validated_timeline(timeline)
    errors = check(run_dir, ir, inputs_sha_for=inputs_sha_for, timeline=timeline)

    manifest_path = run_dir / "assembly.json"
    manifest = core._read_json(manifest_path) or {}
    stored_by_slot = {
        (entry.get("ordinal"), entry.get("shot_id")): entry
        for entry in (manifest.get("segments") or [])
    }
    (run_dir / "assembly").mkdir(parents=True, exist_ok=True)

    rebuild, valid_segments, rebuilt, blocked = [], [], [], []
    records, manifest_incomplete = [], False
    for entry in entries:
        shot_id = entry["shot_id"]
        source = run_dir / "shots" / shot_id / "candidate.mp4"
        target = _segment_target(run_dir, entry["ordinal"])
        stored = stored_by_slot.get((entry["ordinal"], shot_id)) or {}
        if source.exists():
            identity = segment_identity(shot_id, source, entry["frames"], fps,
                                        width=width, height=height)
            if _segment_reusable(target, stored, identity, entry["frames"]):
                valid_segments.append(shot_id)
                continue
        rebuild.append(shot_id)
        if not source.exists():
            blocked.append({"shot_id": shot_id, "reason": "source is missing"})
            continue
        last_error = None
        for attempt in range(1, MAX_REBUILD_ATTEMPTS + 1):
            try:
                _rebuild(source, target, entry["frames"], width, height, fps)
                frames = core.ffprobe(target)["frames"]
                if frames != entry["frames"]:
                    raise ValueError(f"rebuilt segment has {frames} frames, "
                                     f"expected {entry['frames']}")
            except (subprocess.CalledProcessError, OSError, ValueError) as exc:
                last_error = f"attempt {attempt}: {exc}"
                continue
            slot = _manifest_slot(manifest, entry)
            if slot is None:
                blocked.append({"shot_id": shot_id,
                                "reason": "manifest incomplete; run assemble"})
                manifest_incomplete = True
                break
            records.append((slot, _segment_record(entry, source, identity, target)))
            rebuilt.append(shot_id)
            break
        else:
            blocked.append({
                "shot_id": shot_id,
                "reason": f"rebuild failed after {MAX_REBUILD_ATTEMPTS} attempts: "
                          f"{last_error}",
            })

    if records and not manifest_incomplete:
        for slot, record in records:
            manifest["segments"][slot] = record
        core._write_json(manifest_path, manifest)

    invalidated, valid_outputs = set(), set()
    if rebuild or _sequence_error(errors):
        invalidated.update(("sequence.mp4", "sequence-captioned.mp4"))
        if timeline is not None:
            invalidated.update(("captions.srt", "captions.ass"))
    elif (run_dir / "sequence.mp4").exists():
        valid_outputs.add("sequence.mp4")
    if timeline is not None:
        caption_problems = _caption_errors(run_dir, timeline, manifest, width, height)
        if rebuild or caption_problems:
            invalidated.update(("sequence-captioned.mp4", "captions.srt", "captions.ass"))
        else:
            for name in ("sequence-captioned.mp4", "captions.srt", "captions.ass"):
                if (run_dir / name).exists():
                    valid_outputs.add(name)

    return {
        "rebuild": rebuild,
        "rebuilt": rebuilt,
        "valid_segments": valid_segments,
        "invalidated": [name for name in _DERIVED_OUTPUTS if name in invalidated],
        "valid_outputs": [name for name in _DERIVED_OUTPUTS if name in valid_outputs],
        "blocked": blocked,
        "errors": errors,
    }
