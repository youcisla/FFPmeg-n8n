"""Variable-duration assembly from the Cinematic IR (P5-5).

Each shot is normalized to its own frame count, so a mixed-duration IR assembles
frame-exactly. Only approved candidates are assembled; a rerun reuses every segment that
already has the right frame count and rebuilds only the rest.

shortcut: only the "cut" transition is assembled; fades and dissolves are refused until the
frame-count math for them is defined and tested.
"""

from pathlib import Path

import cinematic_ir
import long_pipeline as core
import shot_state


class AssemblyError(ValueError):
    pass


def plan_frames(ir):
    cinematic_ir.validate(ir)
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


def assemble(run_dir, ir, inputs_sha_for=None):
    """Assemble the whole sequence; refuses unapproved shots or unsupported transitions."""
    run_dir = Path(run_dir)
    entries, total, fps = plan_frames(ir)
    for ordinal, shot in enumerate(ir["shots"], start=1):
        transition = shot.get("transition", "cut")
        if transition != "cut":
            raise AssemblyError(
                f"shot {ordinal:02d}: transition {transition!r} has no frame-exact "
                "implementation yet; only 'cut' is supported")
    shot_state.assert_all_approved(run_dir, _approval_pairs(ir, inputs_sha_for))

    seg_dir = run_dir / "assembly"
    seg_dir.mkdir(parents=True, exist_ok=True)
    segments = []
    for entry in entries:
        source = run_dir / "shots" / entry["shot_id"] / "candidate.mp4"
        if not source.exists():
            raise AssemblyError("approved candidate is missing for shot " + entry["shot_id"])
        target = seg_dir / f"seg-{entry['ordinal']:02d}.mp4"
        present = target.exists() and core.ffprobe(target)["frames"] == entry["frames"]
        if not present:
            core.normalize_video(source, target, frames=entry["frames"])
        segments.append({
            "ordinal": entry["ordinal"],
            "shot_id": entry["shot_id"],
            "duration_seconds": entry["duration_seconds"],
            "frames": entry["frames"],
            "source": str(source),
            "source_sha256": core._sha256_file(source),
            "segment": str(target),
            "segment_sha256": core._sha256_file(target),
        })

    cards = run_dir / "cards"
    cards.mkdir(parents=True, exist_ok=True)
    palette = ir["shots"][0].get("palette") or {}
    title = core.make_card(cards / "title.mp4", palette.get("ground", "#1b2430"),
                           frames=core.CARD_FRAMES, text=ir["project"]["title"],
                           accent=palette.get("accent"))
    outro = core.make_card(cards / "outro.mp4",
                           (ir["shots"][-1].get("palette") or {}).get("ground", "#1b2430"),
                           frames=core.CARD_FRAMES)

    sequence = run_dir / "sequence.mp4"
    core.concat_files([title] + [Path(entry["segment"]) for entry in segments] + [outro],
                      sequence, reencode_video=True, frames=total)
    probe = core.ffprobe(sequence)
    if probe["frames"] != total:
        raise AssemblyError(
            f"sequence has {probe['frames']} frames, expected {total}")
    core._write_json(run_dir / "assembly.json", {
        "fps": fps,
        "card_frames": core.CARD_FRAMES,
        "total_frames": total,
        "total_seconds": round(total / fps, 3),
        "segments": segments,
    })
    return sequence


def check(run_dir, ir, inputs_sha_for=None):
    """Return every mismatch between the IR, the approvals, the segments and the sequence."""
    run_dir = Path(run_dir)
    errors = [f"shot {shot_id}: " + "; ".join(problems)
              for shot_id, problems in shot_state.unapproved(
                  run_dir, _approval_pairs(ir, inputs_sha_for))]
    entries, total, fps = plan_frames(ir)
    manifest = core._read_json(run_dir / "assembly.json") or {}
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
    probe = core.ffprobe(sequence)
    if probe["frames"] != total:
        errors.append(f"sequence has {probe['frames']} frames, expected {total}")
    if (probe["width"], probe["height"]) != (core.WIDTH, core.HEIGHT):
        errors.append(f"sequence is {probe['width']}x{probe['height']}")
    if abs(probe["fps"] - fps) > 0.01:
        errors.append(f"sequence is {probe['fps']} fps, expected {fps}")
    return errors
