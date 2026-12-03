#[cfg(all(
    not(test),
    feature = "dynamic-linking",
    any(target_os = "macos", target_os = "linux"),
    not(target_feature = "crt-static"),
))]
use fframes_dylib as _;
use fframes::cli::clap; // the derive below expands to `clap::...`
use fframes::{EncoderOptions, RenderOptions, StaticMediaProvider, cli};
use std::process::ExitCode;
use title_card::{TitleCardMedia, TitleCardVideo};

/// Extra flags next to the standard fframes ones (render, frame, strip, ...).
/// Run `title-card.exe --help`.
#[derive(Debug, clap::Args)]
struct VideoArgs {
    /// Text drawn on the card.
    #[arg(long, default_value = "Title Card", global = true)]
    title: String,
    /// Background colour, `#rrggbb`.
    #[arg(long, default_value = "#d9c7a3", global = true)]
    ground: String,
    /// Glow and underline colour, `#rrggbb`.
    #[arg(long, default_value = "#e05a3f", global = true)]
    accent: String,
}

fn main() -> ExitCode {
    let args = cli::parse::<VideoArgs>();
    let media = TitleCardMedia::prepare().expect("media");
    let video = TitleCardVideo::new(
        &media,
        &args.app.title,
        &args.app.ground,
        &args.app.accent,
    );
    cli::new(
        &video,
        RenderOptions {
            media: Some(&media),
            video_encoder_options: EncoderOptions {
                preferred_encoder: Some("libx264"),
                codec_params: Some(&[("crf", "18"), ("preset", "medium"), ("tune", "animation")]),
                ..Default::default()
            },
            ..Default::default()
        },
    )
    .args(args)
    .run()
}
