# timeline-v1 (frozen 2026-12-12)

Shared contract for narration timing and captions. Coordinator owns this file;
implementers may not change it without a version bump.

## Units

- `project.fps` integer and `project.fps_rational` `[numerator, denominator]`.
- All times are integer frames. Seconds are derived only for display.
- Frame at index `i` covers `[i/fps, (i+1)/fps)`.

## Document

```json
{
  "schema": "ffpmeg.timeline/v1",
  "project": {"fps": 25, "fps_rational": [25, 1], "total_frames": 1500},
  "beats": [
    {"beat_id": "b01", "start_frame": 0, "end_frame": 120,
     "text": "Spoken words.", "claim_id": "c01"}
  ]
}
```

- Frames are integer, `0 <= start < end <= total_frames`.
- Beats must not overlap; they may leave gaps.
- `text` is the spoken text; a beat with empty text is a visual-only beat.
- No word timings are required. If present, `word_timings` is a list of
  `{"word": str, "start_frame": int, "end_frame": int}` inside the beat.

## Captions

- Cue text is derived from beat text only; never invented.
- Cue grouping target: at most 42 characters per line, at most 2 lines.
- Cue duration: at least 1.0 s, at most 6.0 s unless the beat itself is longer.
- Cues are monotonic and non-overlapping within and across beats.
- Joining cue text with spaces must reproduce the beat text words in order.
- Gaps above 0.7 s inside a beat are reported for review, never auto-filled.

## Outputs

- SRT: `HH:MM:SS,mmm` timestamps, blank line between cues.
- ASS: 1920x1080 PlayRes by default, `MarginL/R=60`, `MarginV=48` on 16:9;
  vertical caller passes 1080x1920 with `MarginV` at least 120.
- Caption text must not exceed the safe area after margins.
