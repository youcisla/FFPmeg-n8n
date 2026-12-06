# Proposal — 8-minute vs short-form, and what to build first

Date: 2026-12-06. Author: Claude Code. Status: proposal accepted by the user's brief
(`docs/SHORT-PIPELINE-DASHBOARD-BRIEF.md`).

## Question

Should the channel switch from the approved 8-minute, 32-shot format to a 90-second format to
learn the pipeline faster, publish sooner, and spend less?

## Answer

Yes for the working format, with two corrections:

1. Cost per output second does not change. A shorter video is cheaper only because it is
   shorter (~$0.034/s either way).
2. The real wins are volume and script effort: about $3.14 and ~220 words per 90 s episode vs
   $16.65 and ~1,150 words per 8-minute episode. At a EUR 50/month frame that is roughly 15
   episodes vs 3.

| Item | 8 min (32 shots) | 94 s (6 shots) |
|---|---|---|
| KIE Mini 480p | 2,304 credits / $11.52 | 432 credits / $2.16 |
| JANCTION previz | 605 JPY / $3.83 | 113.4 JPY / $0.72 |
| ElevenLabs | 6,492 chars / $1.30 | 1,325 chars / $0.27 |
| **Dry-run total** | **$16.65** | **$3.14** |
| Frames | 11,616 | 2,256 |

## Why not build the dashboard first

A top operator would ship one real video before building a cockpit. The controls were built
anyway because the user asked for them, but the dashboard is deliberately a thin adapter over
the CLI: it cannot spend, validate, or price anything on its own.

## What a professional adds that was not asked

- One parameterized core instead of two diverging pipelines; the 8-minute CLI keeps its
  exact-32 contract and byte-identical dry-run output.
- A JSON contract between UI and pipeline; the only Rust-side number is the display duration,
  pinned to the Python table by tests.
- Prices as data with source URL and verification date, plus live balance probes.
- Scripts stay reviewed, hashed files in the repo, never edited into a database.
- Refusal states treated as features: over-budget, missing key, provider rejection.

## Constraints that remain

- The ElevenLabs library voice is plan-gated (402 on TTS); Starter (~$5/month) is required
  regardless of video length.
- JANCTION is the tight balance for a 6-shot run: 100 JPY available vs 124.7 JPY required
  including the 10% retry reserve.
- A live run needs the user's explicit budget approval; none has been stated.

## Evidence

- `dashboard/evidence/parity.txt` — 8-minute byte parity and dashboard-vs-CLI field equality.
- `dashboard/evidence/*.png` — plan, over-budget, missing-key, provider-error states.
- `PLAN-SHORT.md`, `docs/DASHBOARD-ADR.md`, `tasks/DASHBOARD-SHORT/claude-codex.md`.
