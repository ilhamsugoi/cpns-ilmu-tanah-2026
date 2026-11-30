"""Generate a crisp 1200x630 Open Graph / WhatsApp share banner for the web app."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT_PATH = Path(__file__).resolve().parent / "web" / "og-banner.png"
W, H = 1200, 630

FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_REG = r"C:\Windows\Fonts\segoeui.ttf"


def make_gradient(w: int, h: int) -> Image.Image:
    img = Image.new("RGBA", (w, h))
    px = img.load()
    # Deep forest green diagonal gradient
    c1 = (13, 55, 37)
    c2 = (22, 91, 62)
    c3 = (18, 72, 50)
    for y in range(h):
        ty = y / (h - 1)
        for x in range(w):
            tx = x / (w - 1)
            t = 0.55 * tx + 0.45 * ty
            if t < 0.5:
                k = t * 2
                r = int(c1[0] + (c2[0] - c1[0]) * k)
                g = int(c1[1] + (c2[1] - c1[1]) * k)
                b = int(c1[2] + (c2[2] - c1[2]) * k)
            else:
                k = (t - 0.5) * 2
                r = int(c2[0] + (c3[0] - c2[0]) * k)
                g = int(c2[1] + (c3[1] - c2[1]) * k)
                b = int(c2[2] + (c3[2] - c2[2]) * k)
            px[x, y] = (r, g, b, 255)
    return img


def draw_soil_logo(draw: ImageDraw.ImageDraw, x: int, y: int, size: int) -> None:
    s = size / 64.0
    # Rounded square backing
    draw.rounded_rectangle(
        [x, y, x + size, y + size],
        radius=int(14 * s),
        fill=(255, 255, 255, 28),
        outline=(255, 255, 255, 65),
        width=2,
    )
    # Soil horizon bands
    draw.rounded_rectangle(
        [x + int(10 * s), y + int(42 * s), x + int(54 * s), y + int(53 * s)],
        radius=int(4 * s),
        fill=(217, 119, 6, 255),
    )
    draw.rounded_rectangle(
        [x + int(10 * s), y + int(32 * s), x + int(54 * s), y + int(41 * s)],
        radius=int(4 * s),
        fill=(146, 64, 14, 255),
    )
    # Sprout leaves (crisp polygons)
    cx = x + size // 2
    cy = y + int(31 * s)
    draw.ellipse(
        [cx - int(5 * s), y + int(11 * s), cx + int(5 * s), cy],
        fill=(134, 239, 172, 255),
    )
    draw.polygon(
        [(cx, cy), (cx - int(15 * s), cy - int(6 * s)), (cx - int(8 * s), cy + int(2 * s))],
        fill=(74, 222, 128, 255),
    )
    draw.polygon(
        [(cx, cy), (cx + int(15 * s), cy - int(6 * s)), (cx + int(8 * s), cy + int(2 * s))],
        fill=(74, 222, 128, 255),
    )


def main() -> None:
    img = make_gradient(W, H)
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # Subtle ambient glow circles on right side
    draw.ellipse([760, -140, 1340, 440], fill=(74, 222, 128, 22))
    draw.ellipse([900, 260, 1360, 720], fill=(217, 119, 6, 26))

    # Soil horizon accent bars along very bottom
    draw.rectangle([0, H - 14, W, H], fill=(217, 119, 6, 255))
    draw.rectangle([0, H - 22, W, H - 14], fill=(146, 64, 14, 255))

    # Fonts
    f_pill = ImageFont.truetype(FONT_BOLD, 20)
    f_title = ImageFont.truetype(FONT_BOLD, 64)
    f_sub = ImageFont.truetype(FONT_REG, 26)
    f_kpi_num = ImageFont.truetype(FONT_BOLD, 46)
    f_kpi_lbl = ImageFont.truetype(FONT_REG, 20)
    f_foot = ImageFont.truetype(FONT_BOLD, 20)
    f_foot_sub = ImageFont.truetype(FONT_REG, 19)

    pad_x = 72

    # Top row: logo + badge pill
    draw_soil_logo(draw, pad_x, 54, 68)

    pill_x = pad_x + 86
    pill_y = 66
    pill_text = "DATA RESMI SSCASN BKN  •  CASN NASIONAL 2026"
    bbox = draw.textbbox((0, 0), pill_text, font=f_pill)
    pill_w = (bbox[2] - bbox[0]) + 44
    draw.rounded_rectangle(
        [pill_x, pill_y, pill_x + pill_w, pill_y + 44],
        radius=22,
        fill=(255, 255, 255, 28),
        outline=(134, 239, 172, 110),
        width=2,
    )
    draw.text((pill_x + 22, pill_y + 9), pill_text, font=f_pill, fill=(220, 252, 231, 255))

    # Main Title
    draw.text((pad_x, 148), "Info Formasi CPNS", font=f_title, fill=(255, 255, 255, 255))
    draw.text((pad_x, 222), "Ilmu Tanah 2026", font=f_title, fill=(134, 239, 172, 255))

    # Load live counts from web/data/formasi.json
    import json
    data_path = Path(__file__).resolve().parent / "web" / "data" / "formasi.json"
    meta = json.loads(data_path.read_text(encoding="utf-8"))["meta"]
    c = meta["counts"]
    q = meta["quotas"]
    fmt = lambda n: f"{int(n):,}".replace(",", ".")
    s1_cpns_cnt = c["ilmu_tanah"] + c["sdl"] + c["pertanian"]
    s1_cpns_q = q["ilmu_tanah"] + q["sdl"] + q["pertanian"]

    # Subtitle
    draw.text(
        (pad_x, 310),
        "S-1 Ilmu Tanah  •  Sumber Daya Lahan  •  Pertanian  •  S-2  •  PPPK",
        font=f_sub,
        fill=(226, 244, 235, 235),
    )

    # 3 KPI Cards
    cards = [
        (fmt(c["ilmu_tanah"]), "Formasi S-1 Ilmu Tanah", f"{fmt(q['ilmu_tanah'])} kuota (Kemenhut & Kementan)", (74, 222, 128, 255)),
        (fmt(s1_cpns_cnt), "Total Formasi CPNS S-1", f"{fmt(s1_cpns_q)} kuota + {fmt(c.get('s2', 0))} S-2", (251, 191, 36, 255)),
        ("37+", "Provinsi & Alamat Kantor", "Analisis Persaingan + Excel", (147, 197, 253, 255)),
    ]
    card_y = 374
    card_h = 148
    gap = 24
    card_w = (W - pad_x * 2 - gap * 2) // 3

    for idx, (num, title, sub, accent) in enumerate(cards):
        cx = pad_x + idx * (card_w + gap)
        draw.rounded_rectangle(
            [cx, card_y, cx + card_w, card_y + card_h],
            radius=18,
            fill=(255, 255, 255, 24),
            outline=(255, 255, 255, 58),
            width=2,
        )
        # Left accent bar
        draw.rounded_rectangle(
            [cx + 14, card_y + 20, cx + 21, card_y + card_h - 20],
            radius=4,
            fill=accent,
        )
        draw.text((cx + 36, card_y + 18), num, font=f_kpi_num, fill=(255, 255, 255, 255))
        draw.text((cx + 36, card_y + 76), title, font=f_kpi_lbl, fill=(240, 253, 244, 255))
        draw.text((cx + 36, card_y + 104), sub, font=f_foot_sub, fill=(187, 247, 208, 220))

    # Footer bar
    foot_y = 550
    draw.text(
        (pad_x, foot_y),
        "cpns-ilmu-tanah-2026.netlify.app",
        font=f_foot,
        fill=(255, 255, 255, 240),
    )
    credit = "Disusun oleh ilhamsugoi  •  Gratis untuk Mahasiswa Ilmu Tanah"
    cb = draw.textbbox((0, 0), credit, font=f_foot_sub)
    draw.text(
        (W - pad_x - (cb[2] - cb[0]), foot_y + 1),
        credit,
        font=f_foot_sub,
        fill=(253, 230, 138, 235),
    )

    out = Image.alpha_composite(img, overlay).convert("RGB")
    out.save(OUT_PATH, format="PNG", optimize=True)
    size_kb = OUT_PATH.stat().st_size / 1024
    print(f"Saved {OUT_PATH} ({W}x{H}, {size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
