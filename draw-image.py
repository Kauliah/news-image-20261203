#!/usr/bin/env python3
"""Draw the news-image-20261203 entry: one broadsheet image summing up
Thursday 3 December 2026 world news. All artwork is vector shapes drawn
with PIL; no external images are used. 1024x1024 PNG, under 1 MiB."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 234)          # warm paper
NAVY = (20, 38, 63)
INK = (24, 34, 48)
GREY = (74, 84, 96)
BORDER = (198, 190, 172)
WHITE = (255, 255, 255)

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

f_date = ImageFont.truetype(SANS_B, 66)
f_sub = ImageFont.truetype(SANS, 23)
f_kicker = ImageFont.truetype(SANS_B, 20)
f_head = ImageFont.truetype(SANS_B, 33)
f_body = ImageFont.truetype(SANS, 20)
f_foot = ImageFont.truetype(SANS, 20)


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, max_w, max_lines, start_size, min_size, bold=True):
    """Largest font size (bold DejaVu) at which text wraps to <= max_lines."""
    path = SANS_B if bold else SANS
    for size in range(start_size, min_size - 1, -1):
        f = ImageFont.truetype(path, size)
        if len(wrap(draw, text, f, max_w)) <= max_lines:
            return f
    return ImageFont.truetype(path, min_size)


# ---------------------------------------------------------------- panels
# (kicker, colour, headline, sub-line, icon key)
PANELS = [
    ("EUROPE · WAR", (178, 52, 44),
     "KYIV MALL HIT, 4 KILLED",
     "Russian strike on the Oasis centre in Obolon wounds 26; Germany summons Russia's envoy over its damaged embassy.",
     "mall"),
    ("MIDDLE EAST · WAR", (176, 84, 26),
     "IRAN SAYS TANKER HIT A MINE",
     "Guards claim a tanker exploded in the Strait of Hormuz; no ship is named and the US disputes the claim.",
     "ship"),
    ("ASIA · DISASTER", (38, 96, 140),
     "NEPAL DECLARES 3,915 FLOOD MISSING DEAD",
     "August's glacier floods toll rises to 5,366; families can now claim death certificates.",
     "flood"),
    ("ASIA · SECURITY", (24, 110, 88),
     "CHINA-JAPAN TENSIONS FLARE IN THE AIR",
     "Japan scrambles jets as China flies patrols over the East China Sea; Tokyo says it stays alert.",
     "jets"),
    ("AMERICAS · TECH", (106, 62, 158),
     "NVIDIA CHIEF GRILLED OVER CHINA CHIPS",
     "Jensen Huang tells the US Senate that computers with Nvidia chips are being smuggled into China.",
     "chip"),
    ("SCIENCE · SPACE", (16, 120, 130),
     "EUROPA CLIPPER SWINGS PAST EARTH",
     "NASA probe passes 3,200 km above Earth for a gravity boost to Jupiter, arriving in April 2030.",
     "orbit"),
]


def icon(draw, key, cx, cy, col):
    """Small geometric pictogram centred at (cx, cy), ~96x96 box."""
    s = 46  # half-size
    if key == "mall":
        # storefront: awning, door, windows, and a blast star above the roof
        draw.rectangle([cx - 36, cy - 2, cx + 36, cy + 38], outline=col, width=5)
        draw.polygon([(cx - 42, cy - 2), (cx + 42, cy - 2), (cx + 36, cy - 18),
                      (cx - 36, cy - 18)], fill=col)
        draw.rectangle([cx - 8, cy + 14, cx + 8, cy + 38], fill=col)
        draw.rectangle([cx - 28, cy + 8, cx - 14, cy + 22], outline=col, width=3)
        draw.rectangle([cx + 14, cy + 8, cx + 28, cy + 22], outline=col, width=3)
        for dx, dy in [(-26, -40), (0, -46), (26, -40)]:
            draw.line([cx, cy - 24, cx + dx, cy + dy], fill=col, width=4)
        draw.ellipse([cx - 8, cy - 32, cx + 8, cy - 16], fill=col)
    elif key == "ship":
        # tanker hull with waves and a flame
        draw.polygon([(cx - 42, cy - 2), (cx + 42, cy - 2), (cx + 30, cy + 26),
                      (cx - 30, cy + 26)], fill=col)
        draw.rectangle([cx - 18, cy - 22, cx + 6, cy - 2], fill=col)
        for i, yy in enumerate((cy + 34, cy + 42)):
            draw.arc([cx - 46, yy - 8, cx - 6, yy + 8], 0, 180, fill=col, width=4)
            draw.arc([cx + 2, yy - 8, cx + 46, yy + 8], 0, 180, fill=col, width=4)
        draw.polygon([(cx + 16, cy - 44), (cx + 26, cy - 22), (cx + 8, cy - 22)],
                     fill=(214, 120, 30))
    elif key == "flood":
        # mountain with a rising wave
        draw.polygon([(cx - 44, cy + 36), (cx - 6, cy - 38), (cx + 30, cy + 36)],
                     outline=col, width=5)
        draw.polygon([(cx - 6, cy - 38), (cx + 8, cy - 12), (cx - 16, cy - 8)],
                     fill=col)
        for yy in (cy + 18, cy + 32):
            draw.arc([cx - 48, yy - 10, cx - 8, yy + 10], 180, 360, fill=col, width=5)
            draw.arc([cx - 4, yy - 10, cx + 48, yy + 10], 180, 360, fill=col, width=5)
    elif key == "jets":
        # one jet climbing, with speed lines behind it
        draw.polygon([(cx - 40, cy + 26), (cx - 8, cy - 34), (cx + 2, cy - 8),
                      (cx + 34, cy + 6), (cx + 6, cy + 16), (cx - 12, cy + 10)],
                     fill=col)
        draw.line([cx - 46, cy + 40, cx - 12, cy + 40], fill=col, width=4)
        draw.line([cx - 40, cy + 28, cx - 16, cy + 28], fill=col, width=4)
        draw.line([cx - 30, cy - 40, cx + 4, cy - 40], fill=col, width=4)
    elif key == "chip":
        # microchip
        draw.rectangle([cx - 26, cy - 26, cx + 26, cy + 26], outline=col, width=5)
        draw.rectangle([cx - 12, cy - 12, cx + 12, cy + 12], fill=col)
        for i in range(-1, 2):
            off = i * 18
            draw.line([cx + off, cy - 40, cx + off, cy - 26], fill=col, width=4)
            draw.line([cx + off, cy + 26, cx + off, cy + 40], fill=col, width=4)
            draw.line([cx - 40, cy + off, cx - 26, cy + off], fill=col, width=4)
            draw.line([cx + 26, cy + off, cx + 40, cy + off], fill=col, width=4)
    elif key == "orbit":
        # planet with a tilted orbit ring and a probe dot on the ring
        draw.arc([cx - 48, cy - 16, cx + 48, cy + 16], 0, 360, fill=col, width=4)
        draw.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], outline=col, width=5)
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=col)
        draw.ellipse([cx + 38, cy - 18, cx + 50, cy - 6], fill=(214, 120, 30))


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- header band
    d.rectangle([0, 0, W, 118], fill=NAVY)
    title = "3 DECEMBER 2026"
    tw = d.textlength(title, font=f_date)
    d.text(((W - tw) / 2, 14), title, font=f_date, fill=WHITE)
    sub = "THURSDAY  ·  THE WORLD IN ONE IMAGE"
    sw = d.textlength(sub, font=f_sub)
    d.text(((W - sw) / 2, 86), sub, font=f_sub, fill=(168, 186, 205))

    # ---- panels: 2 columns x 3 rows
    mx, gap = 16, 14
    pw = (W - 2 * mx - gap) // 2          # 489
    top = 132
    ph = 276
    for i, (kicker, col, head, body, ikey) in enumerate(PANELS):
        r, c = divmod(i, 2)
        x0 = mx + c * (pw + gap)
        y0 = top + r * (ph + gap)
        x1, y1 = x0 + pw, y0 + ph
        d.rectangle([x0, y0, x1, y1], fill=WHITE, outline=BORDER, width=2)
        d.rectangle([x0, y0, x1, y0 + 7], fill=col)
        # icon on the left
        icon(d, ikey, x0 + 62, y0 + 62, col)
        tx = x0 + 122
        tw_ = x1 - tx - 14
        d.text((tx, y0 + 24), kicker, font=f_kicker, fill=col)
        hf = fit_font(d, head, tw_, 2, 33, 26)
        hlines = wrap(d, head, hf, tw_)
        hy = y0 + 52
        lh = hf.size + 5
        for ln in hlines:
            d.text((tx, hy), ln, font=hf, fill=INK)
            hy += lh
        bf = fit_font(d, body, tw_, 3, 20, 17, bold=False)
        blines = wrap(d, body, bf, tw_)
        by = hy + 6
        for ln in blines:
            d.text((tx, by), ln, font=bf, fill=GREY)
            by += bf.size + 6

    # ---- footer
    foot = "Every story above happened or was first reported on 3 December 2026."
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, H - 34), foot, font=f_foot, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
