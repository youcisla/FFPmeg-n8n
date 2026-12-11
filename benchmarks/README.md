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
