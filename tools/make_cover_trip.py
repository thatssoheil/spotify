#!/usr/bin/env python3
"""Trip's cover — same family as the other lanes, but the only radial-axis motif in the set.

Family rules (see references/playlist-cover-art.md): one flat vertical gradient, one geometric motif,
wordmark bottom-left inside a 56 px margin on the 640 grid with a hairline rule above it, seeded grain.
Only hue and motif change.

Trip's reading: darker and more liquid than Broken. Broken is violet-grey with jagged skyline bars
(vertical axis); Haze is horizontal fog bands; Deep is thin wave lines in the top half; Drift is a pale
cream tile with blurred blobs. Trip takes the axis nobody has used — concentric liquid rings around a
single cold core — so at 150 px it reads as rings-in-the-dark, not as a second skyline.

Renders both the 640 review tile and the 1400 upload file.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.join(ROOT, 'covers')
os.makedirs(OUT, exist_ok=True)
FONT = os.path.expanduser('~/.fonts/itoll/SpaceGrotesk.ttf')

TOP = (0x03, 0x05, 0x09)      # near-black, a touch cooler than Broken's #110f18
BOT = (0x15, 0x20, 0x38)      # deep slate-blue: liquid, and bluer than Broken's violet
INK = (0xdd, 0xe4, 0xea)      # pale ice, the set's bone register
CORE = (0xea, 0xf1, 0xf4)     # the one light source in the sleeve


def gradient(S, top, bot):
    col = Image.new('RGB', (1, S))
    px = col.load()
    for y in range(S):
        f = y / (S - 1)
        px[0, y] = tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3))
    return col.resize((S, S), Image.BILINEAR)


def motif_ripple(S):
    """Concentric rings settling out of a single drop, plus a viscous smear beneath it.

    Rings are radially symmetric but squashed to 0.92 so the surface reads as seen at a slight angle;
    alpha decays outward so the centre stays the only bright thing. Everything stops above the rule.
    """
    layer = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = int(S * 0.50), int(S * 0.335)
    squash = 0.92
    rings = [(0.13, 176, 5), (0.24, 140, 4), (0.36, 108, 4), (0.49, 82, 3),
             (0.63, 60, 3), (0.78, 42, 2), (0.94, 28, 2)]
    for frac, alpha, width in rings:
        r = S * frac
        d.ellipse([cx - r, cy - r * squash, cx + r, cy + r * squash],
                  outline=(*INK, alpha), width=width)
    # liquid body: a soft viscous smear pulled straight down from the core
    for i in range(46):
        t = i / 45
        w = S * (0.046 - 0.030 * t)
        y = cy + S * (0.02 + 0.13 * t)
        d.ellipse([cx - w, y - w * 0.55, cx + w, y + w * 0.55], fill=(*INK, int(26 * (1 - t))))
    layer = layer.filter(ImageFilter.GaussianBlur(1.1))

    # the core: bright, graded, with a halo — the accent must be a light source, never a flat stripe
    halo = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    dh = ImageDraw.Draw(halo)
    hr = S * 0.085
    dh.ellipse([cx - hr, cy - hr * squash, cx + hr, cy + hr * squash], fill=(*CORE, 40))
    halo = halo.filter(ImageFilter.GaussianBlur(S * 0.035))

    core = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    dc = ImageDraw.Draw(core)
    cr = S * 0.030
    dc.ellipse([cx - cr, cy - cr * squash, cx + cr, cy + cr * squash], fill=(*CORE, 226))

    out = Image.alpha_composite(layer, halo)
    out = Image.alpha_composite(out, core)
    return out


def grain(img, amount=14):
    S = img.size[0]
    n = Image.effect_noise((S, S), amount).convert('L')
    return Image.blend(img, Image.merge('RGB', (n, n, n)), 0.06)


def tracked_text(draw, xy, text, font, fill, tracking):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking


def build(S, path):
    img = gradient(S, TOP, BOT).convert('RGBA')
    img = Image.alpha_composite(img, motif_ripple(S)).convert('RGB')
    img = grain(img)

    d = ImageDraw.Draw(img)
    k = S / 640.0                     # every family measurement is expressed on the 640 grid
    margin = int(56 * k)
    d.line([margin, S - int(190 * k), S - margin, S - int(190 * k)], fill=(*INK, 110), width=max(2, int(2 * k)))

    font = ImageFont.truetype(FONT, int(96 * k))
    try:
        font.set_variation_by_axes([700])
    except Exception:
        pass
    tracked_text(d, (margin - int(4 * k), S - int(172 * k)), 'trip', font, INK, 3 * k)

    img.save(path, 'PNG')
    print(path, os.path.getsize(path) // 1024, 'KB')


build(640, os.path.join(OUT, 'trip.png'))      # the review tile, same size as the rest of the family
build(1400, os.path.join(OUT, 'trip-1400.png'))  # the upload file
