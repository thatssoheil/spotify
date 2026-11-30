#!/usr/bin/env python3
"""Render Classical's cover art — ECM-sleeve register: ink field, one warm hairline, no decoration.

Three variants, 1400x1400 (Spotify accepts up to 3000; 1400 is plenty and stays under any limit).
Everything is drawn, nothing is stock: the grain is seeded so a redraw reproduces the same sleeve.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import os, random, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W = H = 1400
OUT = os.path.join(ROOT, 'art')
os.makedirs(OUT, exist_ok=True)

INK_TOP = (10, 12, 15)
INK_BOT = (22, 24, 27)
CHAMPAGNE = (201, 181, 150)
WARM_GREY = (150, 141, 126)

FONTS = [
    '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',
    '/usr/share/fonts/opentype/noto/NotoSerif-Regular.ttf',
]


def font(size):
    for p in FONTS:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def field():
    """Vertical ink gradient, then film grain, then a faint vignette."""
    img = Image.new('RGB', (W, H), INK_TOP)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(INK_TOP[i] + (INK_BOT[i] - INK_TOP[i]) * t) for i in range(3)))
    # grain — fine, low amplitude, seeded
    rnd = random.Random(20261111)
    px = img.load()
    for _ in range(260_000):
        x, y = rnd.randrange(W), rnd.randrange(H)
        n = rnd.randint(-5, 5)
        r, g, b = px[x, y]
        px[x, y] = (max(0, min(255, r + n)), max(0, min(255, g + n)), max(0, min(255, b + n)))
    # vignette
    v = Image.new('L', (W, H), 0)
    dv = ImageDraw.Draw(v)
    dv.ellipse([-W * 0.35, -H * 0.35, W * 1.35, H * 1.35], fill=95)
    v = v.filter(ImageFilter.GaussianBlur(180))
    img = Image.composite(img, Image.new('RGB', (W, H), (4, 5, 6)), v)
    return img


def hairline(img, y, x0, x1, colour=CHAMPAGNE, glow=26, opacity=190):
    """A single warm line with a soft halo — the only 'light' in the sleeve."""
    line = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(line)
    dl.line([(x0, y), (x1, y)], fill=colour + (opacity,), width=4)
    halo = line.filter(ImageFilter.GaussianBlur(glow))
    img = Image.alpha_composite(img.convert('RGBA'), halo)
    return Image.alpha_composite(img, line).convert('RGB')


def tracking_text(img, text, xy, size, colour=WARM_GREY, track=14):
    """Letterspaced small caps — drawn char by char because PIL has no tracking."""
    f = font(size)
    d = ImageDraw.Draw(img)
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=colour)
        x += d.textlength(ch, font=f) + track
    return img


def save(img, name, quality=95):
    p = os.path.join(OUT, name)
    img.save(p, 'JPEG', quality=quality, subsampling=0)
    print(p)


# A — ink field, champagne horizon, title under it
a = field()
a = hairline(a, int(H * 0.615), int(W * 0.105), int(W * 0.895))
a = tracking_text(a, 'CLASSICAL', (int(W * 0.105), int(H * 0.655)), 52, (188, 178, 160), 20)
a = tracking_text(a, 'TWELVE WORKS  ·  MMXXVI', (int(W * 0.105), int(H * 0.705)), 18, (124, 116, 104), 8)
save(a, 'classical-a.jpg')

# B — the descending scale, twelve hairlines, no horizon
b = field()
d = ImageDraw.Draw(b)
step = int(W * 0.79 / 11)
x = (W - step * 11) // 2
for i in range(12):
    top = int(H * (0.26 + i * 0.026))
    d.line([(x + i * step, top), (x + i * step, int(H * 0.66))], fill=CHAMPAGNE + (70 + i * 10,), width=5)
b = b.filter(ImageFilter.GaussianBlur(0.4))
b = tracking_text(b, 'CLASSICAL', (x, int(H * 0.705)), 56, (192, 182, 163), 20)
save(b, 'classical-b.jpg')

# C — a single off-centre ring of light, nothing else but the title
c = field()
ring = Image.new('RGBA', (W, H), (0, 0, 0, 0))
dr = ImageDraw.Draw(ring)
cx, cy, r = int(W * 0.72), int(H * 0.30), int(W * 0.30)
dr.ellipse([cx - r, cy - r, cx + r, cy + r], outline=CHAMPAGNE + (120,), width=4)
c = Image.alpha_composite(c.convert('RGBA'), ring.filter(ImageFilter.GaussianBlur(18)))
c = Image.alpha_composite(c, ring).convert('RGB')
c = tracking_text(c, 'CLASSICAL', (int(W * 0.105), int(H * 0.74)), 52, (188, 178, 160), 20)
save(c, 'classical-c.jpg')
