# fframes title cards — trial notes (2026-12-03)

## Verdict

fframes is used for **title cards only**, behind an opt-in environment variable.
It does not replace Blender, JANCTION, KIE or ffmpeg in the pipeline: it cannot
animate 3D, generate AI video, or render in the cloud. What it does well is turn
Rust code into a small SVG-per-frame MP4 locally, which is exactly a title card.

The card costs 2.9 s to render on this laptop for 48 frames, so the
"nothing renders on the laptop" rule is not meaningfully weakened.

## What exists now

- Rust crate: `pipelines/blender_kie/title_card/` — one scene, embedded
  DM Sans Medium font, CLI flags `--title`, `--ground`, `--accent`.
- Pipeline hook: `long_pipeline.py::make_card` uses the binary when
  `FFRAMES_CARD_BIN` is set and a title is passed; otherwise the old solid
  ffmpeg colour card is used unchanged. Only the title card passes text; the
  outro card stays solid.
- Offline test: `tests/test_long_pipeline.py::test_fframes_card_binary_is_used_when_configured`
  asserts the exact command line (85 tests pass).

## Output contract (must not drift)

| Property | Value |
|---|---|
| Frames | 48 (2.0 s) |
| Size | 480x854 |
| Frame rate | 24/1 |
| Codec / pixel format | h264 / yuv420p |
| Audio | none |

`long_pipeline.py` checks the frame count in `make_card` and the frame count +
dimensions again in `stage_assemble` (`CARD_FRAMES`, `WIDTH`, `HEIGHT` at the top
of the file). Change one, change all.

## Versions used on 2026-12-03

| Component | Version |
|---|---|
| `fframes` / `fframes-media` | 1.4.3-rc.0 (crates.io pre-release) |
| `cargo-fframes` (scaffold CLI) | 1.4.3-rc.0 |
| `ffmpeg-sys-fframes` | 9.0.0 |
| Rust | nightly (stable 1.96.0 fails, see below) |
| LLVM / libclang | 23.1.7 |
| FFmpeg (system, shared) | master `N-129461-ga2c031c450` (2026-12-02) |
| MSVC headers | 14.51.36231 (VS 18 Community) |
| Windows SDK headers | 10.0.28000.0 |

## Windows toolchain (the hard part)

Three separate problems cost most of the setup time:

1. **Nightly Rust is required.** `fframes-media` uses
   `map_or_default`, still unstable (rust-lang/rust#138099); stable 1.96.0
   fails with E0658. The `cargo-fframes` scaffold CLI needs nightly too
   (1.4.2 as well as 1.4.3-rc.0). Install with
   `rustup toolchain install nightly --profile minimal` and build with
   `cargo +nightly build --release`.

2. **bindgen needs libclang, MSVC headers and the Windows SDK headers.**
   There is no `libclang.dll` in the llvm-mingw install on PATH. The LLVM
   installer cannot run non-interactively here (`winget install LLVM.LLVM`
   exits 1602), so the MSI was unpacked without installing:

   ```powershell
   Start-Process msiexec.exe -ArgumentList '/a','C:\path\LLVM-23.1.7-win64.msi','/qn','TARGETDIR=C:\path\llvm' -Wait
   ```

   That yields `C:\path\llvm\LLVM\bin\libclang.dll`; point `LIBCLANG_PATH` at
   that `bin` directory. With the official libclang, FFmpeg headers parse only
   when the MSVC and Windows SDK include directories are passed explicitly,
   because clang does not auto-detect the VS 18 install:

   ```
   BINDGEN_EXTRA_CLANG_ARGS="-isystem <VC>/Tools/MSVC/<ver>/include \
   -isystem <Kits>/10/Include/<ver>/ucrt -isystem <Kits>/10/Include/<ver>/shared \
   -isystem <Kits>/10/Include/<ver>/um -isystem <Kits>/10/Include/<ver>/winrt"
   ```

3. **FFmpeg 9 headers on master are newer than `ffmpeg-sys-fframes` expects.**
   As of 2026-12-03 BtbN publishes no `ffmpeg-n9.0-...-shared` asset; the
   `ffmpeg-master-latest-win64-gpl-shared.zip` build is FFmpeg 9 development.
   Its `hwcontext_cuda.h` has `AVCUDAArrayFrameDescriptor` while the crate's
   `hwcontext_wrapper.h` only stubs `CUcontext`/`CUstream`. Two preprocessor
   defines close the gap (bindgen parses the field, generated bindings never
   use it):

   ```
   BINDGEN_EXTRA_CLANG_ARGS="... '-DCUarray=void *' \
     '-DCUDA_ARRAY3D_DESCRIPTOR=struct { unsigned int Width, Height, Depth, Format, NumChannels, Flags; }'"
   ```

Also set `CARGO_HTTP_CHECK_REVOKE=false` for cargo: this machine's schannel
rejects crates.io certificate revocation checks
(`CRYPT_E_NO_REVOCATION_CHECK`).

## Build (bash, Windows)

```bash
cd pipelines/blender_kie/title_card
export CARGO_HTTP_CHECK_REVOKE=false
export FFMPEG_DIR="C:/path/ffmpeg-master-latest-win64-gpl-shared"
export LIBCLANG_PATH="C:/path/llvm/LLVM/bin"
export BINDGEN_EXTRA_CLANG_ARGS='-isystem "C:/Program Files/Microsoft Visual Studio/18/Community/VC/Tools/MSVC/14.51.36231/include" -isystem "C:/Program Files (x86)/Windows Kits/10/Include/10.0.28000.0/ucrt" -isystem "C:/Program Files (x86)/Windows Kits/10/Include/10.0.28000.0/shared" -isystem "C:/Program Files (x86)/Windows Kits/10/Include/10.0.28000.0/um" -isystem "C:/Program Files (x86)/Windows Kits/10/Include/10.0.28000.0/winrt" "-DCUarray=void *" "-DCUDA_ARRAY3D_DESCRIPTOR=struct { unsigned int Width, Height, Depth, Format, NumChannels, Flags; }"'
export PATH="/c/path/ffmpeg-master-latest-win64-gpl-shared/bin:$PATH"
cargo +nightly build --release
```

First build: 17 m 43 s (compile of fframes + tiny-skia + bindings). Later
builds: ~1 min. `target/` is git-ignored; the tested build used
`CARGO_TARGET_DIR=/tmp/tc/target` to reuse the base build's dependency cache.

On macOS/Linux the crate's own README path applies (prebuilt Skia/FFmpeg
downloads), and only `cargo +nightly build --release` is needed.

## Render and verify

```bash
target/release/title-card.exe render --output card.mp4 \
  --title "business collapse 001" --ground "#d9c7a3" --accent "#e05a3f"

ffprobe -v error -count_frames -select_streams v:0 \
  -show_entries stream=width,height,nb_read_frames,pix_fmt,r_frame_rate \
  -of csv=p=0 card.mp4
# 480,854,yuv420p,24/1,48
```

The binary links FFmpeg 9 dynamically on Windows: the FFmpeg `bin` directory
holding the DLLs must be on `PATH` when the binary runs, not only at build time.

Measured: 48/48 frames in 2.3 s of render time, 2.9 s wall clock, 45 KB.

## Pipeline integration

```bash
export FFRAMES_CARD_BIN="$PWD/pipelines/blender_kie/title_card/target/release/title-card.exe"
python long_pipeline.py assemble --... 
```

- Title card only. `stage_assemble` passes `series["title"]` and the first
  segment's `palette.ground` / `palette.accent`; a missing or invalid accent
  falls back to the ground colour.
- `make_card` still validates `#rrggbb`, still probes the frame count, and the
  assembly gate still checks frame count and dimensions.
- Unset `FFRAMES_CARD_BIN` → byte-identical old behaviour (solid ffmpeg card).
- `plan --dry-run` is untouched: no network, no spend, no binary needed.

## Files

| Path | Role |
|---|---|
| `pipelines/blender_kie/title_card/` | Rust crate (Cargo.lock committed) |
| `pipelines/blender_kie/title_card/src/lib.rs` | Scene, text fitting, animation |
| `pipelines/blender_kie/title_card/src/main.rs` | CLI flags + encoder settings |
| `pipelines/blender_kie/title_card/media/DMSans-Medium.ttf` | Embedded font |
| `pipelines/blender_kie/long_pipeline.py` | `make_card` branch + title call site |
| `pipelines/blender_kie/tests/test_long_pipeline.py` | Command-line regression test |

## Risks / limitations

- **Pre-release dependency.** `1.4.3-rc.0` is pinned exactly; it needs nightly.
  Upgrading means re-checking all three Windows workarounds above. If a stable
  release lands, drop `+nightly` and re-run the build and one render.
- **Local render.** Contradicts the no-laptop constraint formally; acceptable
  because a card is 2 s of SVG, not a 3D render.
- **FFmpeg DLL coupling.** A machine building the binary also needs the FFmpeg 9
  shared runtime on `PATH`. Keep `FFMPEG_DIR` and the runtime `PATH` pointing at
  the same directory.
- **Bindings vs. headers.** The CUDA stub defines are a workaround, not a
  guarantee. A future FFmpeg master change can break bindgen again; the fix
  belongs upstream (`ffmpeg-sys-fframes` wrapper).
- **Text is one line.** Titles longer than the 86%-width fit shrink to 18 px
  rather than wrap. Keep series titles short.
- **No preview.** CPU backend chosen to avoid the Skia build; `frame`/`strip`
  commands still work for spot checks.

## Reusing fframes elsewhere

The same crate pattern (custom `clap` args next to the standard fframes
commands) supports captions, audio visualisation and 2D motion graphics —
useful for explainer segments, but not a substitute for Seedance footage.
Examples live in the fframes repository under `examples/`; scaffold a new
project with `cargo fframes new <name>` (nightly). Keep each video's contract
in its README the way this card does.
