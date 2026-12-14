# FFmpeg and Rust title-card status — 2026-12-14

## FFmpeg (K1) — resolved at OS level, no reinstall needed

- `HKCU\Environment` Path contains the 9.1 entry
  `...\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin`
  and the yt-dlp FFmpeg entry; the dead 8.1.1 directory is gone. Winget rewrote the entry when
  it upgraded 8.1.1 to 9.1 during the 2026-12-13 run.
- A fresh PowerShell/cmd resolves bare `ffmpeg` and `ffprobe` to the 9.1 build:
  `ffmpeg version 9.1-full_build-www.gyan.dev`, `ffprobe version 9.1-full_build`.
- The only stale PATH is the one inherited by the already-running app session on 2026-12-13;
  new shells are correct. No PATH edit was needed this sprint.
- Filters present in 9.1: `ass`, `subtitles`, `loudnorm`, `silencedetect`, `blackdetect`,
  `concat`. Decode, loudness, caption burn, detect and concat were exercised on the Kodak
  and Blockbuster masters this sprint with 0 decode errors.
- `drawtext` segfaults on this Windows build (fontconfig missing); not used anywhere in the
  pipeline (captions go through libass), noted so nobody reaches for it.

## Rust title-card build (K2) — still blocked, exact cause

Command: `cargo build --locked --manifest-path pipelines/blender_kie/title_card/Cargo.toml`
Rust 1.96.0, MSVC present. Result: `build.rs` stops because FFmpeg development files are not
found; verbatim guidance printed:

    To fix this, please do one of the following:
        - Set FFMPEG_DIR to point to your FFmpeg installation directory
        - Install FFmpeg via vcpkg: vcpkg install ffmpeg
        - Install FFmpeg and ensure pkg-config can find it
        - Enable the 'build' feature to compile FFmpeg from source
    warning: build failed, waiting for other jobs to finish...

Cause: winget/Gyan's full build ships executables and DLLs only, no `include/` headers or
import libraries, and `FFMPEG_DIR` is unset. This is the same blocker recorded before; it
was not resolved this sprint. No title-card artifact was produced. HyperFrames remains the
fallback for title cards and is not claimed as a Rust success.

Exact remediation for the owner:
1. Download a Gyan FFmpeg **shared** dev package matching the 9.1 major (it ships `include/`
   and `lib/*.lib`) or run `vcpkg install ffmpeg:x64-windows`.
2. `setx FFMPEG_DIR "<root that contains include/ and lib/>"` and open a new shell.
3. `cargo build --locked --manifest-path pipelines/blender_kie/title_card/Cargo.toml`
4. Report the produced exe and a rendered title-card mp4 in this file.
