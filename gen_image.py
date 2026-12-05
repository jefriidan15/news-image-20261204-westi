#!/usr/bin/env python3
"""Generate the make.fun news-image-20261204 entry image.

Draws a newspaper front page, "THE WORLD", summing up Friday
4 December 2026, and writes entry.png (1024x1024, deterministic).

Deterministic: fixed layout, fixed colours, fixed fonts, no random,
no network, no timestamps. Run: python3 gen_image.py
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36

PAPER = (248, 244, 233)   # warm newsprint
INK = (17, 17, 17)
GREY = (90, 86, 76)
ACCENT = (150, 30, 25)    # deep red for kickers
DARK = (24, 24, 28)
SKY = (58, 64, 78)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF_REG = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap returning a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centred(draw, y, text, fnt, fill=INK, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def rule(draw, y, x0=MARGIN, x1=W - MARGIN, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_skyline(draw, x0, y0, x1, y1):
    """Simple deterministic Kyiv skyline silhouette (rectangles only)."""
    draw.rectangle([x0, y0, x1, y1], fill=(226, 220, 205))
    # Building heights fixed by hand; ground line at y1.
    buildings = [
        (0, 44), (52, 30), (104, 58), (158, 36), (212, 66),
        (268, 40), (322, 54), (378, 28), (432, 62), (488, 34),
        (544, 56), (598, 42), (652, 64), (708, 30), (762, 50),
        (818, 38), (872, 58), (922, 34),
    ]
    span = x1 - x0
    bw = span / len(buildings)
    for i, (_, hgt) in enumerate(buildings):
        bx0 = x0 + i * bw + 2
        bx1 = x0 + (i + 1) * bw - 2
        draw.rectangle([bx0, y1 - hgt, bx1, y1], fill=SKY)
        # tiny lit windows
        for wx in range(int(bx0) + 6, int(bx1) - 4, 12):
            for wy in range(int(y1 - hgt) + 8, int(y1) - 8, 14):
                if (wx * 7 + wy * 13) % 5 == 0:
                    draw.rectangle([wx, wy, wx + 3, wy + 4], fill=(240, 210, 120))


def draw_tile(draw, x0, y0, w, h, kicker, headline, deck):
    rule(draw, y0, x0, x0 + w, width=2, fill=ACCENT)
    kf = font(SANS_BOLD, 15)
    draw.text((x0, y0 + 8), kicker, font=kf, fill=ACCENT)
    hf = font(SERIF, 23)
    lines = wrap(draw, headline, hf, w)
    y = y0 + 32
    for line in lines[:3]:
        draw.text((x0, y), line, font=hf, fill=INK)
        y += 28
    df = font(SANS, 16)
    dlines = wrap(draw, deck, df, w)
    for line in dlines[:2]:
        draw.text((x0, y + 4), line, font=df, fill=GREY)
        y += 21


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # --- top date line ---
    tf = font(SANS_BOLD, 16)
    draw.text((MARGIN, 22), "FRIDAY", font=tf, fill=INK)
    right = "No. 338  •  WORLD EDITION"
    draw.text((W - MARGIN - draw.textlength(right, font=tf), 22),
              right, font=tf, fill=GREY)
    rule(draw, 48, width=2)

    # --- masthead ---
    mf = font(SERIF, 108)
    centred(draw, 58, "THE WORLD", mf)
    rule(draw, 178, width=1)
    df = font(SANS_BOLD, 27)
    centred(draw, 188, "4  D E C E M B E R  2 0 2 6", df, fill=ACCENT)
    rule(draw, 228, width=3)

    # --- lead story ---
    kf = font(SANS_BOLD, 17)
    draw.text((MARGIN, 244), "KYIV  —  WAR IN UKRAINE", font=kf, fill=ACCENT)
    hf = font(SERIF, 46)
    lead = "Russia strikes shopping centre in Kyiv, four killed"
    lines = wrap(draw, lead, hf, W - 2 * MARGIN)
    y = 272
    for line in lines:
        draw.text((MARGIN, y), line, font=hf, fill=INK)
        y += 54
    sf = font(SERIF_REG, 21)
    stand = ("City mourns on a third straight day of deadly attacks. Germany to "
             "send more IRIS-T air-defence missiles after its Kyiv embassy was "
             "damaged in an airstrike.")
    slines = wrap(draw, stand, sf, W - 2 * MARGIN)
    y += 6
    for line in slines:
        draw.text((MARGIN, y), line, font=sf, fill=(40, 40, 40))
        y += 27

    # skyline illustration band
    draw_skyline(draw, MARGIN, y + 8, W - MARGIN, y + 68)

    # --- tiles: 3 x 2 grid ---
    grid_y = y + 88
    col_w = (W - 2 * MARGIN - 2 * 18) // 3
    row_h = 190
    tiles = [
        ("HORMUZ  •  GAZA",
         "Iran vows to break US naval blockade on its oil",
         "US to deploy 500 international troops to Gaza within 60 days."),
        ("PYONGYANG",
         "Kim Jong Un returns home after state visit to China",
         "Met President Xi Jinping in Beijing."),
        ("WASHINGTON",
         "Nvidia chips smuggled into China, Huang tells Senate",
         "CEO Jensen Huang warns senators of black-market flows."),
        ("ROME",
         "Italy hit by general strike",
         "Transport and schools disrupted across the country."),
        ("MARKETS",
         "Bitcoin tumbles about 14%",
         "Crypto sell-off rattles markets ahead of the US jobs report."),
        ("TALLINN",
         "Estonia closes border with Russia",
         "Cites alleged sabotage and arson plots."),
    ]
    for i, (kick, head, deck) in enumerate(tiles):
        cx = MARGIN + (i % 3) * (col_w + 18)
        cy = grid_y + (i // 3) * row_h
        draw_tile(draw, cx, cy, col_w, row_h - 16, kick, head, deck)

    # --- footer strip: also today ---
    fy = grid_y + 2 * row_h + 6
    fy = min(fy, H - MARGIN - 66)  # keep the strip fully on the page
    draw.rectangle([MARGIN, fy, W - MARGIN, fy + 66], fill=DARK)
    ff = font(SANS_BOLD, 17)
    draw.text((MARGIN + 14, fy + 8), "ALSO TODAY", font=ff, fill=(240, 210, 120))
    bf = font(SANS, 16)
    also = ("US jobs report due  •  Rubio: Russia \u201cnot serious\u201d on peace  "
            "•  Duterte trial at The Hague  •  Carney drops 2030 target  •  "
            "Norway ousts Nobel chair")
    alines = wrap(draw, also, bf, W - 2 * MARGIN - 28)
    y = fy + 30
    for line in alines[:2]:
        draw.text((MARGIN + 14, y), line, font=bf, fill=(235, 232, 222))
        y += 20

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
