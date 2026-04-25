from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def _lerp(a: int, b: int, t: float) -> int:
    return int(round(a + (b - a) * t))


def _vertical_gradient(size: int, top_rgb: tuple[int, int, int], bot_rgb: tuple[int, int, int]) -> Image.Image:
    img = Image.new("RGB", (size, size), top_rgb)
    px = img.load()
    for y in range(size):
        t = y / max(1, size - 1)
        r = _lerp(top_rgb[0], bot_rgb[0], t)
        g = _lerp(top_rgb[1], bot_rgb[1], t)
        b = _lerp(top_rgb[2], bot_rgb[2], t)
        for x in range(size):
            px[x, y] = (r, g, b)
    return img


def _rounded_mask(size: int, radius: int) -> Image.Image:
    m = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=255)
    return m


def _load_font(preferred: str, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    try:
        return ImageFont.truetype(preferred, size=size)
    except Exception:
        return ImageFont.load_default()


def create_icon_ico(out_path: Path) -> None:
    base = 1024
    bg = _vertical_gradient(base, (18, 168, 180), (36, 105, 255))
    mask = _rounded_mask(base, radius=int(base * 0.22))

    canvas = Image.new("RGBA", (base, base), (0, 0, 0, 0))
    canvas.paste(bg, (0, 0))
    canvas.putalpha(mask)

    draw = ImageDraw.Draw(canvas)

    # Soft highlight ring for depth
    ring_margin = int(base * 0.10)
    ring_box = (ring_margin, ring_margin, base - ring_margin, base - ring_margin)
    draw.ellipse(ring_box, outline=(255, 255, 255, 55), width=int(base * 0.030))

    # Globe
    globe_r = int(base * 0.26)
    cx, cy = int(base * 0.50), int(base * 0.44)
    globe_box = (cx - globe_r, cy - globe_r, cx + globe_r, cy + globe_r)
    draw.ellipse(globe_box, fill=(255, 255, 255, 40), outline=(255, 255, 255, 180), width=int(base * 0.020))

    # Latitude/longitude lines
    line_w = int(base * 0.012)
    for k in (-2, -1, 0, 1, 2):
        yy = cy + int(globe_r * (k / 3.2))
        y_span = int(globe_r * 0.85)
        draw.arc(
            (cx - globe_r, yy - y_span // 2, cx + globe_r, yy + y_span // 2),
            start=210,
            end=-30,
            fill=(255, 255, 255, 120),
            width=line_w,
        )
    for k in (-2, -1, 0, 1, 2):
        xx = cx + int(globe_r * (k / 3.2))
        x_span = int(globe_r * 0.85)
        draw.arc(
            (xx - x_span // 2, cy - globe_r, xx + x_span // 2, cy + globe_r),
            start=120,
            end=420,
            fill=(255, 255, 255, 120),
            width=line_w,
        )

    # Speech bubbles (rounded rectangles)
    def bubble(x: int, y: int, w: int, h: int, alpha: int) -> tuple[int, int, int, int]:
        r = int(min(w, h) * 0.28)
        box = (x, y, x + w, y + h)
        draw.rounded_rectangle(box, radius=r, fill=(255, 255, 255, alpha))
        draw.rounded_rectangle(box, radius=r, outline=(255, 255, 255, 170), width=int(base * 0.010))
        return box

    b_w, b_h = int(base * 0.30), int(base * 0.20)
    left = bubble(int(base * 0.17), int(base * 0.58), b_w, b_h, 50)
    right = bubble(int(base * 0.53), int(base * 0.58), b_w, b_h, 50)

    # Swap arrow between bubbles
    ax0, ay = int(base * 0.47), int(base * 0.68)
    ax1 = int(base * 0.53)
    arrow_w = int(base * 0.016)
    draw.line((ax0, ay, ax1, ay), fill=(255, 255, 255, 220), width=arrow_w)
    head = int(base * 0.022)
    draw.polygon(
        [(ax1, ay), (ax1 - head, ay - head), (ax1 - head, ay + head)],
        fill=(255, 255, 255, 220),
    )
    draw.line((ax1, ay + int(base * 0.035), ax0, ay + int(base * 0.035)), fill=(255, 255, 255, 220), width=arrow_w)
    draw.polygon(
        [(ax0, ay + int(base * 0.035)), (ax0 + head, ay + int(base * 0.035) - head), (ax0 + head, ay + int(base * 0.035) + head)],
        fill=(255, 255, 255, 220),
    )

    # Letters A and ع
    font_a = _load_font("segoeui.ttf", int(base * 0.12))
    font_ar = _load_font("seguiemj.ttf", int(base * 0.12))  # may fall back
    # Fallback Arabic-friendly if available
    if isinstance(font_ar, ImageFont.ImageFont):
        font_ar = _load_font("arial.ttf", int(base * 0.12))

    def center_text(box: tuple[int, int, int, int], text: str, fnt: ImageFont.ImageFont) -> None:
        x0, y0, x1, y1 = box
        tw, th = draw.textbbox((0, 0), text, font=fnt)[2:]
        tx = x0 + (x1 - x0 - tw) // 2
        ty = y0 + (y1 - y0 - th) // 2 - int(base * 0.01)
        draw.text((tx, ty), text, font=fnt, fill=(255, 255, 255, 235))

    center_text(left, "A", font_a)
    center_text(right, "ع", font_ar)

    out_path.parent.mkdir(parents=True, exist_ok=True)

    # Produce a multi-size .ico for Windows
    sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    images = [canvas.resize(s, Image.Resampling.LANCZOS) for s in sizes]
    images[0].save(out_path, format="ICO", sizes=sizes)


if __name__ == "__main__":
    create_icon_ico(Path("app.ico"))

