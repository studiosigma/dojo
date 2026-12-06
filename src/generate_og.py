"""Generate a crisp 1200x630 Open Graph preview image using the DOJO branding logo."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT / "assets" / "img" / "og-image.png"
LOGO_PATH = ROOT / "assets" / "img" / "dojo-logo.png"

FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def main() -> None:
    W, H = 1200, 630
    BG = "#FAFAF9"
    SURFACE = "#FFFFFF"
    TEXT = "#111111"
    MUTED = "#6B7280"
    BORDER = "#E5E7EB"
    ACCENT = "#213759"
    ACCENT_SOFT = "#F1F5F9"
    ACCENT_BORDER = "#CBD5E1"

    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Subtle architectural grid lines
    for x in range(80, W, 80):
        draw.line([(x, 0), (x, H)], fill="#F1F1EF", width=1)
    for y in range(80, H, 80):
        draw.line([(0, y), (W, y)], fill="#F1F1EF", width=1)

    pad = 56
    draw.rounded_rectangle(
        [(pad, pad), (W - pad, H - pad)],
        radius=20,
        fill=SURFACE,
        outline=BORDER,
        width=2,
    )

    f_eyebrow = ImageFont.truetype(FONT_BOLD, 15)
    f_h1 = ImageFont.truetype(FONT_BOLD, 64)
    f_sub = ImageFont.truetype(FONT_REG, 25)
    f_pillars = ImageFont.truetype(FONT_BOLD, 18)
    f_node = ImageFont.truetype(FONT_BOLD, 18)
    f_node_sub = ImageFont.truetype(FONT_REG, 14)

    left_x = 112

    # Composite actual DOJO branding logo
    logo = Image.open(LOGO_PATH).convert("RGBA")
    target_h = 42
    target_w = round(logo.width * (target_h / logo.height))
    logo_resized = logo.resize((target_w, target_h), Image.Resampling.LANCZOS)
    img.paste(logo_resized, (left_x, 108), logo_resized)

    # Eyebrow text (clean, no dot/pill clutter)
    draw.text((left_x, 188), "DIGITAL OPTIMIZATION JOURNEY", font=f_eyebrow, fill=ACCENT)

    # Headline
    draw.text((left_x, 224), "Build. Get Found.", font=f_h1, fill=TEXT)
    draw.text((left_x, 298), "Grow.", font=f_h1, fill=TEXT)

    # Subtitle
    draw.text((left_x, 392), "Helping UMKM build, get found, and grow online.", font=f_sub, fill=MUTED)

    # Clean typographic pillars line
    draw.text((left_x, 466), "Website  ·  SEO  ·  Meta Ads  ·  Google Ads", font=f_pillars, fill=TEXT)

    # Right column clean architectural flow panel
    panel_x1, panel_y1, panel_x2, panel_y2 = 770, 108, 1088, 522
    draw.rounded_rectangle([(panel_x1, panel_y1), (panel_x2, panel_y2)], radius=14, fill=BG, outline=BORDER, width=2)

    nodes = [
        ("01 BUILD", "Website", False),
        ("02 GET FOUND", "SEO", False),
        ("03 CAPTURE & DEMAND", "Google + Meta Ads", False),
        ("04 SCALE", "Leads & Growth", True),
    ]
    ny = panel_y1 + 26
    for idx, (tag, title, is_dark) in enumerate(nodes):
        nh = 74
        nx1, nx2 = panel_x1 + 22, panel_x2 - 22
        fill_col = TEXT if is_dark else SURFACE
        border_col = TEXT if is_dark else BORDER
        title_col = "#FFFFFF" if is_dark else TEXT
        tag_col = "#9CA3AF" if is_dark else ACCENT

        draw.rounded_rectangle([(nx1, ny), (nx2, ny + nh)], radius=10, fill=fill_col, outline=border_col, width=1)
        draw.text((nx1 + 16, ny + 14), tag, font=f_node_sub, fill=tag_col)
        draw.text((nx1 + 16, ny + 36), title, font=f_node, fill=title_col)

        if idx < len(nodes) - 1:
            cx = (nx1 + nx2) // 2
            draw.line([(cx, ny + nh + 2), (cx, ny + nh + 18)], fill="#9CA3AF", width=2)
        ny += nh + 20

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT_PATH, format="PNG", optimize=True)
    print(f"Generated {OUT_PATH} ({W}x{H})")


if __name__ == "__main__":
    main()
