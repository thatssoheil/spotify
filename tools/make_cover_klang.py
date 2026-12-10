#!/usr/bin/env python3
"""Klangkoerper sleeve — hard techno, drawn not stocked.

Palette: cold concrete ink (the coldest sleeve; Forge's gunmetal is warmer) with one cold-white
seam. Motif: a wall of struck bars that grows and compresses toward the seam, quantised so the
rhythm reads as machined rather than random, then a second, decaying wall on the far side. The
seam is the only bright thing. Type sits below the field; the rule spans the field and is closed
at its right end by the count, so nothing dangles. 1400 px so the 150 px thumbnail still reads:
seam 4 px, wordmark 118 px bold (=> ~13 px at 150 px wide).
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT  # noqa: E402
import os
import math
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.join(ROOT, 'covers')
os.makedirs(OUT, exist_ok=True)
S = 1400
FONT = os.path.expanduser('~/.fonts/itoll/SpaceGrotesk.ttf')

TOP = (0x05, 0x06, 0x07)
BOT = (0x18, 0x1b, 0x1e)
INK = (0xe6, 0xe8, 0xe9)
DIM = (0x8f, 0x96, 0x9b)
SEAM = (0xe4, 0xf4, 0xff)

TITLE = 'KLANGKÖRPER'
X0, X1 = 150, 1250
SEAM_X = 985
TOP_Y = 250


def gradient(top, bot):
    col = Image.new('RGB', (1, S))
    px = col.load()
    for y in range(S):
        f = y / (S - 1)
        px[0, y] = tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3))
    return col.resize((S, S), Image.BILINEAR)


def grain(img, amp=4, seed=20261209):
    rnd = random.Random(seed)
    px = img.load()
    for y in range(S):
        for x in range(S):
            n = rnd.randint(-amp, amp)
            r, g, b = px[x, y]
            px[x, y] = (max(0, min(255, r + n)), max(0, min(255, g + n)), max(0, min(255, b + n)))
    return img


def wall(img):
    """Machined, not random: bar height follows one smooth ramp, quantised in fours."""
    d = ImageDraw.Draw(img, 'RGBA')
    # near wall — grows and compresses into the seam
    x, i = X0, 0
    while x < SEAM_X - 10:
        t = (x - X0) / (SEAM_X - X0)
        w = int(15 - 9 * t)
        gap = int(44 - 32 * t)
        ramp = 300 + 330 * (t ** 0.85)               # 300 -> 630 px, smooth
        step = 18 if (i // 4) % 2 == 0 else 0        # a four-bar phrase, then a breath
        h = int(ramp + step - 30 * ((i // 8) % 3))
        d.rectangle([x, TOP_Y, x + w, TOP_Y + h], fill=(*INK, int(24 + 54 * t)))
        x += w + gap
        i += 1
    # far wall — same grammar, decaying and lower, sharing the top edge
    x = SEAM_X + 46
    while x < X1:
        t = (x - SEAM_X) / (X1 - SEAM_X)
        w = int(13 - 5 * t)
        gap = int(40 + 46 * t)
        h = int(470 - 220 * t)
        d.rectangle([x, TOP_Y, x + w, TOP_Y + h], fill=(*INK, int(70 - 52 * t)))
        x += w + gap


def seam(img):
    """One crack of cold light and a tight bloom — crisp at the core, no smeared halo."""
    d = ImageDraw.Draw(img, 'RGBA')
    y0, y1 = TOP_Y - 60, TOP_Y + 700
    d.rectangle([SEAM_X - 2, y0, SEAM_X + 2, y1], fill=(*SEAM, 222))
    glow = Image.new('L', (S, S), 0)
    ImageDraw.Draw(glow).rectangle([SEAM_X - 5, y0, SEAM_X + 6, y1], fill=58)
    glow = glow.filter(ImageFilter.GaussianBlur(9))
    img.paste(Image.new('RGB', (S, S), SEAM), (0, 0), glow)


def tracked(draw, xy, text, font, fill, tracking):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += font.getlength(ch) + tracking
    return x - tracking


def font(size, weight='Bold'):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def label(img):
    """One word, that is all: no rule, no subtitle, no catalogue line."""
    d = ImageDraw.Draw(img)
    big = font(126, 'Bold')
    tracked(d, (X0, 1112), TITLE, big, INK, 16)


def vignette(img):
    inner = Image.new('L', (S, S), 0)
    ImageDraw.Draw(inner).ellipse([-S * 0.25, -S * 0.35, S * 1.25, S * 1.25], fill=255)
    inner = inner.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(img, Image.new('RGB', (S, S), (0, 0, 0)), inner)


def build():
    img = gradient(TOP, BOT)
    wall(img)
    seam(img)
    img = vignette(img)
    img = grain(img, amp=3)
    label(img)
    return img


if __name__ == '__main__':
    img = build()
    png = os.path.join(OUT, 'klangkoerper.png')
    jpg = os.path.join(OUT, 'klangkoerper.jpg')
    img.save(png)
    img.save(jpg, quality=88, optimize=True, progressive=True)
    img.resize((150, 150), Image.LANCZOS).save(os.path.join(OUT, '_klang-150.png'))
    print(png, os.path.getsize(png))
    print(jpg, os.path.getsize(jpg))
