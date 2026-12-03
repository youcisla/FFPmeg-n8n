# title_card

fframes title card for the Blender/KIE pipeline. Renders a 2 s animated card
with the series title, the segment ground colour and its accent colour.

Output contract (checked by `long_pipeline.py`): 48 frames, 480x854, 24 fps,
H.264, yuv420p, no audio.

## Build

Windows requirements are non-obvious (nightly Rust, libclang, shared FFmpeg 9,
MSVC/SDK headers for bindgen). Full setup, exact environment variables and
versions: [`docs/FFRAMES-TITLE-CARDS-2026-12-03.md`](../../../docs/FFRAMES-TITLE-CARDS-2026-12-03.md).

```bash
cargo +nightly build --release
```

## Render

```bash
target/release/title-card.exe render --output card.mp4 \
  --title "business collapse 001" --ground "#d9c7a3" --accent "#e05a3f"
```

## Pipeline use

Set `FFRAMES_CARD_BIN` to the built binary before `assemble`/`resume`; the title
card then uses fframes and the outro keeps the plain ffmpeg colour card. Unset
the variable to fall back to the old solid card.

```bash
export FFRAMES_CARD_BIN="$PWD/pipelines/blender_kie/title_card/target/release/title-card.exe"
python long_pipeline.py assemble ...
```
