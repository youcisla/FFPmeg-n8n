# Narration alignment - business-collapse-short-002 / 2026-12-12-b

Task: IMP-C2. Offline only. No TTS, no paid provider, no network.

## Inputs

- Video: `pipelines/blender_kie/runs/business-collapse-short-002/2026-12-12-b/final.mp4`
  - ffprobe: 94.000 s, H.264 2256 frames at 24/1 fps, AAC stereo 96 kHz
  - sha256: `9e7a7bc12cab6691618a6180253c5b173c8adb8c4fa2a091add4acf4488be6fa`
- Script: `pipelines/blender_kie/series/business-collapse-short-002/script.md`
  - `cinematic.ir.json` does not exist in the series directory; the script used is
    `script.md` plus the `narration` fields in `series.json` (identical text).
- Note: `pipelines/blender_kie/runs/` is ignored by `.gitignore:79`, so the master exists
  only in the main checkout. The worktree copy has no media; the tool read the ignored
  file read-only from the main checkout at the absolute path above. Nothing was copied
  or modified.

## Method

Command (from the worktree root):

```
python -I -B scripts/narration_align.py \
  --video "C:/Users/Y.CHEHBOUB/PERSONAL__DO_NOT_TOUCH/FFPmeg-n8n/pipelines/blender_kie/runs/business-collapse-short-002/2026-12-12-b/final.mp4" \
  --script pipelines/blender_kie/series/business-collapse-short-002/script.md \
  --json-out docs/audit/alignment-2026-12-12.json
```

- ffmpeg extracted 16 kHz mono PCM16 WAV to a temp file outside the repo; the temp file
  was deleted after transcription.
- `faster_whisper` 1.2.1, `WhisperModel("small.en", device="cpu", compute_type="int8",
  local_files_only=True)`. The model was already cached at
  `~/.cache/huggingface/hub/models--Systran--faster-whisper-small.en`; nothing downloaded.
- The installed PyAV 19.0.2 does not accept the `metadata_errors` argument used by
  faster-whisper's `decode_audio`. The tool therefore decodes the ffmpeg WAV to a float32
  NumPy array itself and passes the array to `transcribe`; this bypasses PyAV without
  changing audio.
- `transcribe(language="en", word_timestamps=True)` with default VAD off, so no speech was
  dropped or truncated. Timings are the model's own word start/end values.
- Alignment is `difflib.SequenceMatcher(autojunk=False)` over normalized tokens (lowercase,
  punctuation stripped). Frames are `round(seconds * 24)`.
- Confidence flag: a normalized match with model word probability below 0.5 is
  `uncertain`. Substitutions and missing words are reported separately.

## Measured result

JSON: `docs/audit/alignment-2026-12-12.json`

| Metric | Value |
|---|---|
| Script words | 185 |
| Transcript words | 181 |
| Matched | 174 |
| Matched fraction | 0.9405405405405406 (174/185) |
| Uncertain | 3 |
| Substituted (mismatch) | 3 |
| Missing | 5 |
| Extra | 1 |
| First spoken word | "In" at 1.82 s (frame 44) |
| Last spoken word | "turn." at 85.22-85.58 s (frames 2045-2054) |

## Flagged words

Uncertain (normalized text matched, probability below 0.5):

| Script index | Script word | Start s | End s | Frames | Probability |
|---|---|---|---|---|---|
| 7 | Blockbuster | 4.84 | 5.42 | 116-130 | 0.4136 |
| 52 | in | 21.84 | 22.08 | 524-530 | 0.3065 |
| 138 | but | 67.54 | 67.88 | 1621-1629 | 0.3935 |

Substituted (text differs from the script token):

| Script index | Script word | Transcript word | Start s | End s | Frames | Probability |
|---|---|---|---|---|---|---|
| 78 | fifty | $50 | 36.14 | 36.64 | 867-879 | 0.8344 |
| 115 | storefronts, | store | 54.30 | 54.48 | 1303-1308 | 0.0686 |
| 167 | three | $320 | 79.66 | 80.34 | 1912-1928 | 0.9395 |

Missing (script word has no transcript counterpart; no timing invented):

| Script index | Script word |
|---|---|
| 80 | dollars. |
| 168 | hundred |
| 169 | and |
| 170 | twenty |
| 172 | dollars. |

Extra transcript word:

| Transcript word | Start s | End s | Frames | Probability |
|---|---|---|---|---|
| fronts, | 54.48 | 54.88 | 1308-1317 | 0.9655 |

Reading of the flags (not a correctness claim):

- The `$50` and `$320` tokens are the model writing spoken "fifty million dollars" and
  "three hundred and twenty million dollars" with numeral/currency formatting. That
  accounts for indices 78/80 and 167-172. The deterministic token alignment reports these
  as substitution plus missing tokens; it cannot distinguish formatting from omitted
  speech.
- `storefronts,` was transcribed as two words, `store` + `fronts,`, hence one mismatch and
  one extra at the same timestamp.

## Not verified

- No human listened to the master, and no ASR was cross-checked against a second model or
  a manual transcript. The matched fraction measures token agreement between this script
  and this one model's output, not narration correctness.
- Word probabilities are model-internal confidence, not calibrated accuracy. The 0.5
  threshold is a reporting choice, not a validated gate.
- The tool does not check segment boundaries, card timing, loudness, pronunciation, or
  whether speech is intelligible. It does not verify that each script segment lands in its
  15 s slot.
- The narration ends at 85.58 s in a 94.00 s master; the remaining 8.42 s was not
  inspected for intended silence, music, or missing speech.
- Timings carry the model's normal error bars. Frame values are a rounded conversion of
  second values, not independently measured frame-accurate events.
- The `small.en` model and `base` fallback were not compared; only `small.en` was run.
- The tool was exercised on one file only.
