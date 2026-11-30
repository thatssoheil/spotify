#!/usr/bin/env python3
"""Trip's cover, second identity — Colombian, Spanish, quiet luxury.

Same family frame as every other lane (one flat vertical gradient, one geometric motif, wordmark
bottom-left inside a 56 px margin on the 640 grid with a hairline rule above it, seeded grain).
Only hue and motif change.

The old Trip sleeve was cold rings around a light in slate blue: night, machines, a needle drop.
This one is warm and lower — oxblood-to-near-black, one slack string sagging across the field with a
single champagne point where it was plucked. It says what the lane now is: a room, a voice, a note that
falls instead of resolving. No photography, no flags, no map of Colombia — the register is the sleeve.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.join(ROOT, 'covers')
os.makedirs(OUT, exist_ok=True)
FONT = os.path.expanduser('~/.fonts/itoll/SpaceGrotesk.ttf')

TOP = (0x11, 0x0a, 0x08)      # near-black, warmer than any other lane in the set
BOT = (0x36, 0x1a, 0x14)      # oxblood: the one lane whose dark carries heat
INK = (0xe6, 0xd9, 0xc2)      # champagne bone — same family ink as Classical's accent
CORE = (0xf5, 0xec, 0xd8)     # the pluck point, the only light source


def gradient(S, top, bot, seed=1114):
    col = Image.new('RGB', (1, S))
    px = col.load()
    for y in range(S):
        f = y / (S - 1)
        px[0, y] = tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3))
    return col.resize((S, S), Image.BILINEAR)


def string_curve(x, x0, x1, y0, sag, y1, S):
    """A slack string: parabolic sag from (x0,y0) to (x1,y1) with its lowest point at the middle."""
    t = (x - x0) / float(x1 - x0)
    base = y0 + (y1 - y0) * t
    return base + sag * 4 * t * (1 - t)


def motif_string(S):
    """One string, slack, with two quieter echoes above it and a pluck point near the left third."""
    layer = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    margin = S * 56.0 / 640.0
    x0, x1 = margin * 0.55, S - margin * 0.55

    strings = [  # (y at left, sag, y at right, alpha, width)
        (S * 0.255, S * 0.050, S * 0.290, 112, 4),
        (S * 0.320, S * 0.072, S * 0.355, 124, 5),
        (S * 0.395, S * 0.105, S * 0.435, 205, 8),
    ]
    for y0, sag, y1, alpha, width in strings:
        pts = [(_x, string_curve(_x, x0, x1, y0, sag, y1, S)) for _x in range(int(x0), int(x1) + 1, 2)]
        d.line(pts, fill=(*INK, alpha), width=int(width * S / 640.0), joint='curve')

    # the pluck: a bright point on the lowest string, a third of the way in, with a short halo
    # (the string is displaced upward there, which is what a pluck looks like in a still frame)
    px_ = x0 + (x1 - x0) * 0.33
    py_ = string_curve(px_, x0, x1, S * 0.395, S * 0.105, S * 0.435, S) - S * 0.026
    halo = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    dh = ImageDraw.Draw(halo)
    hr = S * 0.055
    dh.ellipse([px_ - hr, py_ - hr, px_ + hr, py_ + hr], fill=(*CORE, 34))
    halo = halo.filter(ImageFilter.GaussianBlur(S * 0.022))
    dot = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dot)
    dr = S * 0.014
    dd.ellipse([px_ - dr, py_ - dr, px_ + dr, py_ + dr], fill=(*CORE, 232))

    out = Image.alpha_composite(layer, halo)
    return Image.alpha_composite(out, dot)


def grain(img, amount=14, seed=1114):
    S = img.size[0]
    n = Image.effect_noise((S, S), amount).convert('L')
    return Image.blend(img, Image.merge('RGB', (n, n, n)), 0.055)


def tracked_text(draw, xy, text, font, fill, tracking):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking


def build(S, path):
    img = gradient(S, TOP, BOT).convert('RGBA')
    img = Image.alpha_composite(img, motif_string(S)).convert('RGB')
    img = grain(img)

    d = ImageDraw.Draw(img)
    k = S / 640.0
    margin = int(56 * k)
    d.line([margin, S - int(190 * k), S - margin, S - int(190 * k)],
           fill=(*INK, 105), width=max(2, int(2 * k)))

    font = ImageFont.truetype(FONT, int(96 * k))
    try:
        font.set_variation_by_axes([700])
    except Exception:
        pass
    tracked_text(d, (margin - int(4 * k), S - int(172 * k)), 'trip', font, INK, 3 * k)

    img.save(path, 'PNG')
    print(path, os.path.getsize(path) // 1024, 'KB')


if __name__ == '__main__':
    build(640, os.path.join(OUT, 'trip-colombia.png'))        # review tile
    build(1400, os.path.join(OUT, 'trip-colombia-1400.png'))  # upload file
    # thumbnail gate: how it actually lives in the library grid
    im = Image.open(os.path.join(OUT, 'trip-colombia-1400.png')).resize((150, 150), Image.LANCZOS)
    im.save(os.path.join(OUT, 'trip-colombia-150.png'))
    print('thumbnail written')
