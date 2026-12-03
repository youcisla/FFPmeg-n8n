//! Title card for the Blender/KIE pipeline: one scene, 2 s, 480x854 @ 24 fps.
//!
//! `render_frame` returns an SVG tree for every frame; `svgr!` is SVG with
//! `{rust expressions}` in attributes and text. The output contract is fixed by
//! `long_pipeline.py`: exactly 48 frames, 480x854, yuv420p, no audio.
use fframes::{
    AudioMap, Color, Duration, FFramesContext, FontQuery, Frame, Svgr, Transform, Video,
    animation::Easing, include_media_dir,
};
use std::sync::OnceLock;

// Every file of `media/` is embedded into the binary. Fonts are used by family name.
include_media_dir!(pub struct TitleCardMedia, "media");

pub const WIDTH: usize = 480;
pub const HEIGHT: usize = 854;
const FPS: usize = 24;
const SECONDS: f32 = 2.0;

const FONT: &str = "DM Sans";
const WEIGHT: u16 = 500;
/// 1.0 at 1080p: multiply sizes and distances by it.
const UNIT: f32 = WIDTH as f32 / 1080.0;
const MAX_TEXT: f32 = 150.0 * UNIT;

/// Dark ink on light grounds, light ink on dark grounds. Threshold on luma.
fn ink_for(hex: &str) -> &'static str {
    let value = u32::from_str_radix(hex.trim_start_matches('#'), 16).unwrap_or(0);
    let r = ((value >> 16) & 0xff) as f32;
    let g = ((value >> 8) & 0xff) as f32;
    let b = (value & 0xff) as f32;
    if 0.2126 * r + 0.7152 * g + 0.0722 * b > 150.0 {
        "#0f172a"
    } else {
        "#f8fafc"
    }
}

pub struct TitleCardVideo<'a> {
    pub media: &'a TitleCardMedia,
    title: String,
    ground: String,
    accent: String,
    ink: &'static str,
    /// Font size of the title, measured once so it fits the width.
    title_size: OnceLock<usize>,
}

impl<'a> TitleCardVideo<'a> {
    pub fn new(media: &'a TitleCardMedia, title: &str, ground: &str, accent: &str) -> Self {
        Self {
            media,
            title: title.to_string(),
            ground: ground.to_string(),
            accent: accent.to_string(),
            ink: ink_for(ground),
            title_size: OnceLock::new(),
        }
    }

    /// Largest size at which the title fits 86% of the width.
    fn title_size<'b>(&'b self, frame: &mut Frame, ctx: &FFramesContext<'b, '_>) -> usize {
        if let Some(size) = self.title_size.get() {
            return *size;
        }
        let max_width = WIDTH as f32 * 0.86;
        let mut size = MAX_TEXT as usize;
        loop {
            let font = FontQuery {
                family: FONT,
                size,
                weight: WEIGHT,
                ..Default::default()
            };
            match frame.text_width(ctx, font, &self.title) {
                Some(width) if width as f32 > max_width && size > 18 => size -= 2,
                Some(_) => return *self.title_size.get_or_init(|| size),
                None => return size,
            }
        }
    }
}

impl std::fmt::Debug for TitleCardVideo<'_> {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.debug_struct("TitleCardVideo").field("title", &self.title).finish()
    }
}

impl Video for TitleCardVideo<'_> {
    const FPS: usize = FPS;
    const WIDTH: usize = WIDTH;
    const HEIGHT: usize = HEIGHT;
    const BACKGROUND_COLOR: Color = Color::WHITE;

    fn duration(&self) -> Duration<'_> {
        Duration::Seconds(SECONDS)
    }

    fn audio(&self) -> AudioMap<'_> {
        AudioMap::none()
    }

    fn render_frame<'a>(&'a self, mut frame: Frame, ctx: &FFramesContext<'a, '_>) -> Svgr<'a> {
        let spring = Easing::Spring {
            mass: 1.0,
            stiffness: 170.0,
            damping: 21.0,
        };
        let size = self.title_size(&mut frame, ctx);
        // The title springs up and fades in; the accent underline follows.
        let rise = frame.animate(&fframes::timeline!(at 0.15, animate 26.0_f32 => 0.0, spring));
        let fade_in = frame.animate(&fframes::timeline!(at 0.15 => 0.5, animate 0.0_f32 => 1.0, Easing::EaseOut));
        let underline = frame.animate(&fframes::timeline!(at 0.3 => 0.85, animate 0.5_f32 => 96.0, Easing::EaseInOut));
        // A slow drift keeps the background alive while the text holds.
        let drift = frame.animate(&fframes::timeline!(at 0.0 => 2.0, animate 0.0_f32 => 18.0, Easing::EaseInOut));
        let (cx, cy) = (WIDTH as f32 / 2., HEIGHT as f32 / 2.);
        fframes::svgr!(
            <svg xmlns="http://www.w3.org/2000/svg" viewBox={format!("0 0 {WIDTH} {HEIGHT}")} width={WIDTH} height={HEIGHT}>
                <defs>
                    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
                        <stop offset="0" stop-color={self.accent.as_str()} stop-opacity="0.55" />
                        <stop offset="1" stop-color={self.accent.as_str()} stop-opacity="0" />
                    </radialGradient>
                </defs>
                <rect width={WIDTH} height={HEIGHT} fill={self.ground.as_str()} />
                <circle cx={cx - drift} cy={cy * 0.8 + drift * 0.4} r={300.} fill="url(#glow)" opacity={0.35} />
                <g opacity={fade_in} transform={Transform::translate(0, rise)}>
                    <text x={cx} y={cy} font-family={FONT} font-size={size} font-weight={WEIGHT} fill={self.ink} text-anchor="middle">
                        {self.title.as_str()}
                    </text>
                    <rect x={cx - underline / 2.} y={cy + 24. * UNIT} width={underline} height={6. * UNIT} rx={3. * UNIT} fill={self.accent.as_str()} />
                </g>
            </svg>
        )
    }
}
