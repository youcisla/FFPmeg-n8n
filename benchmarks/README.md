# Benchmarks

Offline benchmark fixtures for the cinematic pipeline. Nothing here submits paid work; a paid
arm runs only under its own capped approval from `docs/MIGRATION-PLAN-2026-12-10.md` §3.

Layout:

```
benchmarks/
  manifest.schema.json            # shape of a fixture manifest
  validate_manifest.py            # stdlib validator; no dependencies
  <fixture>/manifest.json         # one manifest per fixture
```

Validate:

```bash
python benchmarks/validate_manifest.py benchmarks/business-collapse-short-001/manifest.json
```

The validator checks required fields, unique arm ids, metric names, and that the manifest's
shot count and duration agree with the referenced `series.json`. It never opens the network.

## Offline pairs (P7-1)

`run_pair.py` computes the offline pairs and refuses a pair that stops holding its controls.
It never renders and never submits paid work.

```bash
python benchmarks/run_pair.py --self-test     # control checks only
python benchmarks/run_pair.py --write         # results/pair-{1,2,6}.json
```

- Pair 1: primitive template vs IR scene library, same fps/duration/resolution/camera/palette.
- Pair 2: existing Blender previz vs Three.js + HyperFrames. **Blocked** — no renderer installed.
- Pair 6: static vs orbit camera, otherwise identical shot.

Paid pairs (3, 4, 5) and production promotion stay blocked until P7-0a/P7-0b approvals exist;
see `docs/SCORECARD-2026-12-10.md` §8.

## Capability probe (P7-0a/P7-0b)

`pipelines/blender_kie/probe.py` runs one capped probe and writes a dated receipt. Without
`--live` it runs a self-test that never qualifies a model. A live run needs an approval file
naming the exact model, duration and budget:

```bash
python probe.py --model bytedance/seedance-2-mini --seconds 15 \
  --approval probe-approval.json --ledger ledger.json --out qualifications --live
```

Only a live success records the qualification; a failure, an overage or a self-test leaves the
configuration provisional.
