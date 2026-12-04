#!/usr/bin/env python3
"""Render the make.fun news-image entry for Friday 4 December 2026.

Draws a one-page newspaper front page ("THE WORLD") with Pillow and saves
a deterministic 1024x1024 PNG. Pure drawing from constants: no photos, no
network, no randomness, no system time, so every run writes byte-identical
output. The graded program (main.py, stdlib only) simply copies the PNG
this script renders into the grader output path.

SPDX-License-Identifier: MIT
"""

import os

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024

PAPER = (251, 248, 241)
INK = (17, 17, 17)
RED = (180, 35, 24)
SKY_TOP = (198, 222, 240)
SKY_BOT = (238, 240, 234)
MALL = (201, 177, 140)
MALL_DARK = (172, 144, 102)
MALL_ROOF = (122, 96, 66)
WINDOW = (31, 41, 55)
WINDOW_LIT = (250, 204, 21)
FLAME_Y = (234, 88, 12)
FLAME_O = (249, 115, 22)
FLAME_R = (220, 38, 38)
SMOKE = (107, 114, 128)
SMOKE_L = (156, 163, 175)
GROUND = (90, 74, 52)
CHIP = (30, 58, 95)
CHIP_PIN = (148, 163, 184)

BASE = os.path.dirname(os.path.abspath(__file__))
SERIF = os.path.join(BASE, "fonts", "DejaVuSerif-Bold.ttf")
SANS = os.path.join(BASE, "fonts", "DejaVuSans-Bold.ttf")


def load_font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(draw, text, path, max_w, start, minimum=10):
    """Largest font size (stepping down by 2) that fits text in max_w."""
    size = start
    f = load_font(path, size)
    while size > minimum and draw.textlength(text, font=f) > max_w:
        size -= 2
        f = load_font(path, size)
    return f


def text_c(draw, y, text, path, size, fill=INK, max_w=None):
    """Draw text centred on the page at height y; returns the font used."""
    f = load_font(path, size) if max_w is None else fit_font(
        draw, text, path, max_w, size
    )
    w = draw.textlength(text, font=f)
    draw.text(((W - w) / 2, y), text, font=f, fill=fill)
    return f


def text_at(draw, x, y, text, path, size, fill=INK):
    f = load_font(path, size)
    draw.text((x, y), text, font=f, fill=fill)
    return f


def text_cc(draw, cx, y, text, path, size, fill=INK, max_w=None):
    """Draw text centred on column centre cx at height y."""
    f = load_font(path, size) if max_w is None else fit_font(
        draw, text, path, max_w, size
    )
    w = draw.textlength(text, font=f)
    draw.text((cx - w / 2, y), text, font=f, fill=fill)
    return f


def rule(draw, y, x0=42, x1=982, width=3, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_top(draw):
    """Masthead, date line, headline and sub-headline."""
    rule(draw, 26, width=4)
    text_c(draw, 44, "THE WORLD", SERIF, 108, max_w=940)
    rule(draw, 176, width=2)
    text_c(draw, 192, "FRIDAY, 4 DECEMBER 2026", SANS, 34, fill=RED, max_w=940)
    rule(draw, 240, width=2)
    text_c(draw, 258, "KYIV MALL HIT \u2014 4 DEAD", SERIF, 66, max_w=940)
    text_c(
        draw,
        336,
        "Russia\u2019s third straight day of strikes on the Ukrainian capital",
        SANS,
        27,
        max_w=940,
    )


def draw_illustration(draw):
    """Framed drawing: the OASIS mall, fire and smoke kept inside the frame.

    Frame: x 42..982, y 372..668. The mall's name sits on its own roof
    band (y 448..480), so the sign is never covered: flames rise behind
    the roof band (apexes y >= 408, bases at y 448) and smoke drifts
    above them (y >= 376), all inside the frame.
    """
    x0, y0, x1, y1 = 42, 372, 982, 668
    # Sky: stacked horizontal bands, light at the bottom.
    bands = 24
    for i in range(bands):
        t = i / (bands - 1)
        col = tuple(
            round(SKY_TOP[c] + (SKY_BOT[c] - SKY_TOP[c]) * t) for c in range(3)
        )
        y_a = y0 + 2 + (y1 - y0 - 4) * i // bands
        y_b = y0 + 2 + (y1 - y0 - 4) * (i + 1) // bands
        draw.rectangle([x0 + 2, y_a, x1 - 2, y_b], fill=col)
    # Ground strip.
    draw.rectangle([x0 + 2, 622, x1 - 2, y1 - 2], fill=(226, 214, 188))
    draw.line([(x0 + 2, 622), (x1 - 2, 622)], fill=GROUND, width=3)
    # Smoke first, so it sits behind the flames and the roof.
    puffs = [
        (430, 380, 90, 36, SMOKE),
        (540, 376, 96, 38, SMOKE_L),
        (650, 382, 80, 34, SMOKE),
    ]
    for (px, py, pw, ph, col) in puffs:
        draw.ellipse([px, py, px + pw, py + ph], fill=col)
    # Flames licking the roof: nested triangles, bases on the roof band.
    for (fx0, fx1, top, col) in [
        (352, 520, 420, FLAME_R),
        (392, 560, 408, FLAME_O),
        (440, 600, 416, FLAME_Y),
        (620, 700, 424, FLAME_R),
        (648, 690, 412, FLAME_O),
    ]:
        draw.polygon([(fx0, 448), (fx1, 448), ((fx0 + fx1) // 2, top)], fill=col)
    # The mall: a three-storey block; its name rides on the roof band.
    mx0, mx1 = 300, 724
    my0, my1 = 480, 622
    draw.rectangle([mx0, my0, mx1, my1], fill=MALL, outline=MALL_DARK, width=3)
    draw.rectangle([mx0 - 14, my0 - 32, mx1 + 14, my0], fill=MALL_ROOF)
    text_c(draw, my0 - 28, "OASIS", SANS, 26, fill=(255, 255, 255), max_w=280)
    # Three floors of windows; a few lit by the fire.
    for floor in range(3):
        wy = my0 + 16 + floor * 44
        for col_i in range(6):
            wx = mx0 + 22 + col_i * 66
            lit = (floor == 0 and col_i in (1, 4)) or (floor == 1 and col_i == 3)
            draw.rectangle(
                [wx, wy, wx + 40, wy + 28],
                fill=WINDOW_LIT if lit else WINDOW,
                outline=MALL_DARK,
                width=2,
            )
    # Entrance doors.
    draw.rectangle([mx0 + 182, my1 - 46, mx1 - 182, my1], fill=WINDOW)
    # Debris on the ground.
    for (dx, dy, dw, dh) in [(120, 640, 26, 8), (180, 648, 18, 6), (830, 642, 30, 8), (890, 650, 20, 6)]:
        draw.rectangle([dx, dy, dx + dw, dy + dh], fill=GROUND)
    # Frame border, drawn last so it sits on top of everything inside.
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=4)


def draw_columns(draw):
    """Three bottom columns: heat, chips, music. y 692..936."""
    y_top, y_bot = 692, 936
    divs = [354, 670]
    for x in divs:
        draw.line([(x, y_top + 8), (x, y_bot - 8)], fill=INK, width=2)

    # Column 1 — heat: a thermometer at the left, the reading at the right.
    draw.rounded_rectangle([82, 716, 106, 850], radius=12, fill=(255, 255, 255), outline=INK, width=3)
    draw.ellipse([70, 836, 118, 884], fill=(255, 255, 255), outline=INK, width=3)
    draw.rectangle([90, 750, 98, 850], fill=RED)
    draw.ellipse([78, 844, 110, 876], fill=RED)
    for ty in (760, 796, 832):
        draw.line([(106, ty), (120, ty)], fill=INK, width=2)
    text_at(draw, 140, 716, "+2.0\u00b0C", SANS, 38, fill=RED)
    text_at(draw, 140, 766, "EL NI\u00d1O HEAT", SANS, 22)
    text_at(draw, 140, 796, "Oceans warmest", SANS, 20)
    text_at(draw, 140, 822, "on record", SANS, 20)
    text_at(draw, 140, 848, "at +2.05\u00b0C", SANS, 20)

    # Column 2 — chips: a processor and the Senate hearing.
    cx = 512
    draw.rectangle([cx - 58, 716, cx + 58, 832], fill=CHIP, outline=INK, width=3)
    draw.rectangle([cx - 34, 740, cx + 34, 808], fill=(255, 255, 255), outline=INK, width=2)
    text_c(draw, 756, "AI", SANS, 34, fill=CHIP, max_w=60)
    for px in (cx - 44, cx - 14, cx + 16):
        draw.line([(px, 700), (px, 716)], fill=CHIP_PIN, width=5)
        draw.line([(px, 832), (px, 848)], fill=CHIP_PIN, width=5)
    text_c(draw, 856, "HUANG FACES", SANS, 26, max_w=300)
    text_c(draw, 888, "U.S. SENATE", SANS, 26, max_w=300)

    # Column 3 — music: a drawn note at the left, a big 5, the Wrapped winner.
    cx = 826
    draw.ellipse([700, 806, 734, 830], fill=INK)
    draw.line([(732, 808), (732, 730)], fill=INK, width=5)
    draw.line([(732, 730), (760, 742)], fill=INK, width=5)
    text_cc(draw, 826, 700, "5", SERIF, 96, max_w=120)
    text_cc(draw, 826, 836, "BAD BUNNY", SANS, 26, max_w=300)
    text_cc(draw, 826, 868, "TOPS SPOTIFY", SANS, 26, max_w=300)
    text_cc(draw, 826, 898, "Wrapped 2026 No. 1", SANS, 20, max_w=300)


def draw_footer(draw):
    rule(draw, 952, width=2)
    text_c(
        draw,
        964,
        "KYIV \u2022 HEAT \u2022 CHIPS \u2022 MUSIC \u2014 THE WORLD, 4 DECEMBER 2026",
        SANS,
        22,
        max_w=940,
    )


def render():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)
    draw_top(draw)
    draw_illustration(draw)
    draw_columns(draw)
    draw_footer(draw)
    return img


def main():
    out = os.environ.get("OUTPUT_PATH") or os.path.join(BASE, "out", "entry.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img = render()
    img.save(out, format="PNG", optimize=True)
    print("wrote " + out)


if __name__ == "__main__":
    main()
