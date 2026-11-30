#!/usr/bin/env python3
"""Render the 'kept' shells' sleeves — the family look, one mark apart.

The lane sleeves (tools/cover_art.py) are an ink field, seeded grain, a vignette and a single warm
hairline. A kept shell belongs to the same family and must read as its sibling at 64 px in a
playlist row, not as a different cover artist: same field, same letterspaced small caps, and one
mark that only the kept sleeves carry — a small diamond sitting under the hairline. Colour of the
line carries the lane (plum for Deep, steel for Broken, gold for Trip, paper-inverted for the
recital), so the family is recognisable at a glance and the lane is still legible.

Everything is drawn, nothing is stock; the grain is seeded so a redraw reproduces the same sleeve.

usage: python3 make_kept_covers.py [lane ...]      (default: every lane with a shell)
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W = H = 1400
OUT = os.path.join(ROOT, 'covers')
os.makedirs(OUT, exist_ok=True)

FONTS = [
    '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',
    '/usr/share/fonts/opentype/noto/NotoSerif-Regular.ttf',
]

# lane -> (line colour, title colour, subtitle colour, ivory field?)
LANES = {
    'Deep':      ((214, 186, 208), (201, 194, 206), (132, 124, 138), False),
    'Broken':    ((186, 190, 196), (196, 198, 202), (124, 126, 130), False),
    'Trip':      ((201, 163, 96),  (206, 190, 164), (138, 122, 98),  False),
    'Classical': ((60, 56, 50),    (44, 41, 37),    (104, 98, 88),   True),
    'Haze':      ((150, 176, 178), (186, 196, 197), (120, 130, 131), False),
    'Drift':     ((150, 146, 168), (188, 186, 198), (120, 118, 130), False),
}


def font(size):
    for p in FONTS:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def field(ivory=False):
    """Ink (or paper) gradient, seeded film grain, soft vignette — the lane family's base."""
    top, bot = ((246, 243, 236), (223, 218, 207)) if ivory else ((10, 12, 15), (22, 24, 27))
    img = Image.new('RGB', (W, H), top)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    rnd = random.Random(20261118)
    px = img.load()
    for _ in range(220_000):
        x, y = rnd.randrange(W), rnd.randrange(H)
        n = rnd.randint(-5, 5)
        r, g, b = px[x, y]
        px[x, y] = (max(0, min(255, r + n)), max(0, min(255, g + n)), max(0, min(255, b + n)))
    v = Image.new('L', (W, H), 0)
    dv = ImageDraw.Draw(v)
    dv.ellipse([-W * 0.35, -H * 0.35, W * 1.35, H * 1.35], fill=95 if not ivory else 55)
    v = v.filter(ImageFilter.GaussianBlur(180))
    edge = (4, 5, 6) if not ivory else (208, 203, 192)
    return Image.composite(img, Image.new('RGB', (W, H), edge), v)


def hairline(img, y, x0, x1, colour, glow=26, opacity=190, width=4):
    line = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(line)
    dl.line([(x0, y), (x1, y)], fill=tuple(colour) + (opacity,), width=width)
    halo = line.filter(ImageFilter.GaussianBlur(glow))
    img = Image.alpha_composite(img.convert('RGBA'), halo)
    return Image.alpha_composite(img, line).convert('RGB')


def diamond(img, cx, cy, r, colour, opacity=210):
    """The kept mark: a small rotated square under the hairline."""
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)],
              outline=tuple(colour) + (opacity,), width=3)
    img = Image.alpha_composite(img.convert('RGBA'), layer.filter(ImageFilter.GaussianBlur(16)))
    return Image.alpha_composite(img, layer).convert('RGB')


def tracking_text(img, text, xy, size, colour, track=18):
    f = font(size)
    d = ImageDraw.Draw(img)
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=colour)
        x += d.textlength(ch, font=f) + track
    return img


def sleeve(lane):
    line_col, title_col, sub_col, ivory = LANES[lane]
    img = field(ivory)
    y = int(H * 0.575)
    img = hairline(img, y, int(W * 0.105), int(W * 0.895), line_col)
    img = diamond(img, int(W * 0.105) + 16, y + 46, 11, line_col)
    img = tracking_text(img, lane.upper(), (int(W * 0.105) + 44, y + 22), 58, title_col, 22)
    img = tracking_text(img, 'KEPT  ·  WHAT STAYS', (int(W * 0.105), int(H * 0.705)), 19, sub_col, 9)
    p = os.path.join(OUT, f'{lane.lower()}-kept.jpg')
    img.save(p, 'JPEG', quality=95, subsampling=0)
    return p


if __name__ == '__main__':
    wanted = sys.argv[1:] or list(LANES)
    for lane in wanted:
        if lane not in LANES:
            print(f'skip {lane}: no sleeve recipe')
            continue
        print(sleeve(lane))
