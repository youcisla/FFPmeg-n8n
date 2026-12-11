"""CLI verbs for the v2 run state (P6-1).

The dashboard forwards to these verbs; every dashboard action exists here first. All verbs
are offline: none submits to a paid provider. `promote` requires an existing candidate file;
spending is a separate, approval-gated step.
"""

import argparse
import json
import sys
from pathlib import Path

import assembly_v2
import cinematic_ir
import long_pipeline as core
import shot_metrics
import shot_review
import shot_state


class CliError(RuntimeError):
    pass


def model_for(ir):
    return shot_state.ir_model(ir)


def inputs_for(ir, shot):
    return shot_state.ir_shot_inputs(ir, shot)


def load_ir(path):
    return cinematic_ir.load(path)


def _emit(data):
    print(json.dumps(data, indent=2, sort_keys=True))
    return 0


def cmd_timeline(args):
    ir = load_ir(args.ir)
    run = Path(args.run)
    model = model_for(ir)
    shots = []
    for ordinal, shot in enumerate(ir["shots"], start=1):
        inputs = shot_state.shot_inputs_sha256(shot, model)
        errors = shot_state.verify_shot(run, shot["id"], inputs)
        attempts = []
        folder = run / "shots" / shot["id"] / "attempts"
        if folder.exists():
            for path in sorted(folder.glob("attempt-*.json")):
                record = core._read_json(path) or {}
                attempts.append({"attempt": record.get("attempt"),
                                 "sha256": record.get("sha256"),
                                 "usd": record.get("usd")})
        shots.append({
            "ordinal": ordinal,
            "shot_id": shot["id"],
            "duration_seconds": float(shot["duration_seconds"]),
            "frames": int(float(shot["duration_seconds"]) * ir["project"]["fps"]),
            "inputs_sha256": inputs,
            "attempts": attempts,
            "candidate": str(run / "shots" / shot["id"] / "candidate.mp4"),
            "approved": not errors,
            "problems": errors,
        })
    final = run / "sequence.mp4"
    return _emit({
        "project": ir["project"]["id"],
        "fps": ir["project"]["fps"],
        "shots": shots,
        "final": str(final),
        "final_problems": shot_state.final_approved(run, final) if final.exists()
        else ["final video missing"],
        "all_shots_approved": all(entry["approved"] for entry in shots),
    })


def cmd_approve_shot(args):
    ir = load_ir(args.ir)
    shot = next((item for item in ir["shots"] if item["id"] == args.shot), None)
    if shot is None:
        raise CliError("unknown shot: " + args.shot)
    inputs = shot_state.shot_inputs_sha256(shot, model_for(ir))
    record = shot_state.approve_shot(args.run, args.shot, inputs, args.reviewer,
                                     args.verdict, args.note)
    return _emit({"ok": True, "approval": record})


def cmd_promote(args):
    ir = load_ir(args.ir)
    shot = next((item for item in ir["shots"] if item["id"] == args.shot), None)
    if shot is None:
        raise CliError("unknown shot: " + args.shot)
    inputs = shot_state.shot_inputs_sha256(shot, model_for(ir))
    record = shot_state.promote(args.run, args.shot, args.clip, inputs,
                                args.usd, args.cap)
    return _emit({"ok": True, "attempt": record})


def cmd_assemble(args):
    ir = load_ir(args.ir)
    sequence = assembly_v2.assemble(args.run, ir)
    return _emit({"ok": True, "sequence": str(sequence),
                  "errors": assembly_v2.check(args.run, ir)})


def cmd_check(args):
    ir = load_ir(args.ir)
    errors = assembly_v2.check(args.run, ir)
    errors += ["final: " + error for error in shot_state.final_approved(
        Path(args.run), Path(args.run) / "sequence.mp4")]
    _emit({"ok": not errors, "errors": errors})
    return 1 if errors else 0


def cmd_metrics(args):
    expected = {}
    if args.frames is not None:
        expected["frames"] = args.frames
    if args.width is not None:
        expected["width"] = args.width
    if args.height is not None:
        expected["height"] = args.height
    metrics = shot_metrics.collect(args.file)
    return _emit({"metrics": metrics,
                  "errors": shot_metrics.compare(expected, metrics) if expected else []})


def cmd_review(args):
    evaluation = json.loads(Path(args.evaluation).read_text(encoding="utf8"))
    shot_review.validate(evaluation)
    return _emit({"suggestion": shot_review.suggestion(evaluation),
                  "evaluation_sha256": shot_review.evaluation_sha256(evaluation)})


def cmd_approve_final(args):
    record = shot_state.approve_final(args.run, args.file, args.reviewer)
    return _emit({"ok": True, "approval": record})


def _relative(run, path):
    run = Path(run).resolve()
    target = Path(path).resolve()
    try:
        return target.relative_to(run)
    except ValueError:
        raise CliError("media path escapes the run directory") from None


def cmd_media_gate(args):
    run = Path(args.run)
    rel = _relative(run, args.file)
    parts = rel.parts
    if parts and parts[0] in ("sequence.mp4", "final.mp4"):
        problems = shot_state.final_approved(run, Path(args.file))
        if problems:
            raise CliError("final artifact is not approved: " + "; ".join(problems))
        return _emit({"allow": True, "path": rel.as_posix()})
    if len(parts) == 3 and parts[0] == "shots" and parts[2] == "candidate.mp4":
        ir = load_ir(args.ir)
        shot = next((item for item in ir["shots"] if item["id"] == parts[1]), None)
        if shot is None:
            raise CliError("unknown shot: " + parts[1])
        inputs = shot_state.shot_inputs_sha256(shot, model_for(ir))
        problems = shot_state.verify_shot(run, shot["id"], inputs)
        if problems:
            raise CliError("shot artifact is not approved: " + "; ".join(problems))
        return _emit({"allow": True, "path": rel.as_posix()})
    raise CliError("media is limited to approved run artifacts")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    timeline = sub.add_parser("timeline")
    timeline.add_argument("--run", required=True)
    timeline.add_argument("--ir", required=True)
    timeline.set_defaults(fn=cmd_timeline)

    approve = sub.add_parser("approve-shot")
    approve.add_argument("--run", required=True)
    approve.add_argument("--ir", required=True)
    approve.add_argument("--shot", required=True)
    approve.add_argument("--reviewer", required=True)
    approve.add_argument("--verdict", choices=shot_state.VERDICTS, required=True)
    approve.add_argument("--note", default="")
    approve.set_defaults(fn=cmd_approve_shot)

    promote = sub.add_parser("promote")
    promote.add_argument("--run", required=True)
    promote.add_argument("--ir", required=True)
    promote.add_argument("--shot", required=True)
    promote.add_argument("--clip", required=True)
    promote.add_argument("--usd", type=float, required=True)
    promote.add_argument("--cap", type=float, required=True)
    promote.set_defaults(fn=cmd_promote)

    assemble = sub.add_parser("assemble")
    assemble.add_argument("--run", required=True)
    assemble.add_argument("--ir", required=True)
    assemble.set_defaults(fn=cmd_assemble)

    check = sub.add_parser("check")
    check.add_argument("--run", required=True)
    check.add_argument("--ir", required=True)
    check.set_defaults(fn=cmd_check)

    metrics = sub.add_parser("metrics")
    metrics.add_argument("--file", required=True)
    metrics.add_argument("--frames", type=int)
    metrics.add_argument("--width", type=int)
    metrics.add_argument("--height", type=int)
    metrics.set_defaults(fn=cmd_metrics)

    review = sub.add_parser("review")
    review.add_argument("--evaluation", required=True)
    review.set_defaults(fn=cmd_review)

    final = sub.add_parser("approve-final")
    final.add_argument("--run", required=True)
    final.add_argument("--file", required=True)
    final.add_argument("--reviewer", required=True)
    final.set_defaults(fn=cmd_approve_final)

    gate = sub.add_parser("media-gate")
    gate.add_argument("--run", required=True)
    gate.add_argument("--ir", required=True)
    gate.add_argument("--file", required=True)
    gate.set_defaults(fn=cmd_media_gate)

    args = parser.parse_args(argv)
    try:
        return args.fn(args)
    except (CliError, core.BudgetError, shot_state.ShotStateError,
            assembly_v2.AssemblyError, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
