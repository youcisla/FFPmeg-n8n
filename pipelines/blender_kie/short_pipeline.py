"""Short-form pipeline: 1-32 shots, duration = 4 s + 15 s * N.

Thin CLI over the shared, parameterized core in `long_pipeline.py`. Plan:
PLAN-SHORT.md. The 8-minute pipeline keeps its exact-32 contract; this
entry point accepts any 1-32 segment series and derives every frame total
from the series itself.

Nothing here spends money unless `render` is called with `--approve-budget`.
"""

import argparse
import json
import sys
from functools import partial

import cinematic_ir
import long_pipeline as core

SEGMENT_RANGE = (1, core.SEGMENTS)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    plan = sub.add_parser("plan", help="validate the series and print the plan and cost")
    source = plan.add_mutually_exclusive_group(required=True)
    source.add_argument("--series")
    source.add_argument("--ir", help="Cinematic IR v2 JSON; offline planning only")
    plan.add_argument("--out", help="run directory the plan would use")
    plan.add_argument("--dry-run", action="store_true", help="offline; no keys, no network")
    plan.add_argument("--previz-provider", choices=core.PREVIZ_PROVIDERS,
                      default="janction",
                      help="janction cloud previz (default), local sculta, or Three.js")
    plan.add_argument("--forma-preview", action="store_true",
                      help="render the offline 4-view Forma proxy for shot 1 into --out/forma-preview")
    plan.set_defaults(fn=partial(core.command_plan, segments_range=SEGMENT_RANGE))

    render = sub.add_parser("render", help="run the full pipeline; spends money")
    render.add_argument("--series", required=True)
    render.add_argument("--out", required=True)
    render.add_argument("--approve-budget", type=float, required=True, help="USD ceiling")
    render.add_argument("--max-yen", type=int, default=40, help="per-job JANCTION ceiling")
    render.add_argument("--previz-provider", choices=core.PREVIZ_PROVIDERS,
                        default="janction",
                        help="janction cloud previz (default), local sculta, or Three.js")
    render.set_defaults(fn=partial(core.command_render, segments_range=SEGMENT_RANGE))

    resume = sub.add_parser("resume", help="continue an existing run from its snapshot")
    resume.add_argument("--run", required=True)
    resume.add_argument("--max-yen", type=int, default=40)
    resume.set_defaults(fn=partial(core.command_resume, segments_range=SEGMENT_RANGE))

    check = sub.add_parser("check", help="verify artifacts without spending")
    check.add_argument("--run", required=True)
    check.set_defaults(fn=partial(core.command_check, segments_range=SEGMENT_RANGE))

    previz = sub.add_parser(
        "previz", help="refresh local previz (sculta or Three.js) for an existing run; no spend")
    previz.add_argument("--run", required=True)
    previz.set_defaults(fn=partial(core.command_previz, segments_range=SEGMENT_RANGE))

    reconcile = sub.add_parser(
        "reconcile", help="record the real outcome of an intent or unknown entry")
    reconcile.add_argument("--run", required=True)
    reconcile.add_argument("--key", required=True, help="ledger operation key")
    reconcile.add_argument("--outcome", required=True, choices=("committed", "failed"))
    reconcile.add_argument("--usd", required=True, type=float,
                           help="amount the provider actually charged")
    reconcile.add_argument("--evidence", default="",
                           help="provider receipt id, statement line, or URL")
    reconcile.set_defaults(fn=partial(core.command_reconcile, segments_range=SEGMENT_RANGE))

    args = parser.parse_args(argv)
    if args.command not in ("render", "resume"):
        core.load_env_file()
    if args.command == "plan" and getattr(args, "ir", None):
        data = cinematic_ir.load(args.ir)
        summary = cinematic_ir.plan_ir(data, core.KIE_MODEL)
        print(json.dumps(summary, indent=2))
        return 0
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
