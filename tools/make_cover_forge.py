#!/usr/bin/env python3
"""Forge cover — same typographic system as the other eight, its own palette and motif.

Palette: cold gunmetal (the only steel lane; the rest sit in warm earth, night or paper)
with one ember seam for heat. Motif 'anvil': heavy horizontal strata that settle onto a
solid mass, with a single molten line as the focal point — the one lane whose art carries
a hot accent, and kept entirely above the label so nothing crosses the type.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import os, random, math
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

OUT = os.path.join(ROOT, 'covers')
S = 640
FONT = os.path.expanduser('~/.fonts/itoll/SpaceGrotesk.ttf')

TOPC, BOTC = (0x07, 0x09, 0x0c), (0x39, 0x43, 0x4b)
INK = (0xe8, 0xea, 0xe6)
EMBER = (0xff, 0x7a, 0x2f)


def gradient(top, bot):
    col = Image.new('RGB', (1, S))
    px = col.load()
    for y in range(S):
        f = y / (S - 1)
        px[0, y] = tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3))
    return col.resize((S, S), Image.BILINEAR)


def motif_anvil(img):
    d = ImageDraw.Draw(img, 'RGBA')
    random.seed(17)
    # strata: heavy bars that grow denser as they fall, all clear of the label zone
    y = 54
    while y < 340:
        h = random.choice([8, 12, 18, 26])
        inset = random.choice([56, 56, 120, 190])
        a = random.choice([20, 28, 40, 54])
        d.rectangle([inset, y, S - inset, y + h], fill=(*INK, a))
        y += h + random.choice([18, 26, 38])

    # the anvil mass
    d.rectangle([56, 352, S - 56, 410], fill=(0x12, 0x15, 0x19, 235))
    d.rectangle([56, 352, S - 56, 358], fill=(*INK, 90))

    # molten seam sitting on top of the mass, with its own glow
    glow = Image.new('L', (S, S), 0)
    g = ImageDraw.Draw(glow)
    g.rectangle([56, 340, S - 56, 352], fill=255)
    glow = glow.filter(ImageFilter.GaussianBlur(12))
    # real heat is hottest where the work is: taper the seam toward both ends
    fall = Image.new('L', (S, 1))
    fp = fall.load()
    for x in range(S):
        f = x / (S - 1)
        fp[x, 0] = int(255 * (0.28 + 0.72 * (math.sin(math.pi * f) ** 0.7)))
    glow = ImageChops.multiply(glow, fall.resize((S, S)))

    img = Image.composite(Image.new('RGB', (S, S), EMBER), img, glow)
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle([56, 342, S - 56, 350], fill=(255, 224, 195, 245))
    return img.filter(ImageFilter.GaussianBlur(0.5))


def grain(img, amount=14):
    n = Image.effect_noise((S, S), amount).convert('L')
    return Image.blend(img, Image.merge('RGB', (n, n, n)), 0.06)


def tracked_text(draw, xy, text, font, fill, tracking):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking


def build(lane):
    img = gradient(TOPC, BOTC)
    img = motif_anvil(img)
    img = grain(img)
    d = ImageDraw.Draw(img)
    margin = 56
    d.line([margin, S - 190, S - margin, S - 190], fill=(*INK, 110), width=2)
    font = ImageFont.truetype(FONT, 96)
    font.set_variation_by_axes([700])
    tracked_text(d, (margin - 4, S - 172), lane, font, INK, 3)
    path = os.path.join(OUT, f'{lane}.png')
    img.save(path, 'PNG')
    print('wrote', lane, os.path.getsize(path) // 1024, 'KB')


build('forge')

order = ['haze', 'room', 'peak', 'sun', 'deep', 'broken', 'drift', 'signal', 'forge']
sheet = Image.new('RGB', (S * 3, S * 3), (12, 12, 13))
for i, lane in enumerate(order):
    im = Image.open(os.path.join(OUT, f'{lane}.png')).resize((S, S))
    sheet.paste(im, ((i % 3) * S, (i // 3) * S))
sheet.resize((S * 2, S * 2)).save(os.path.join(OUT, '_contact_sheet_nine.png'))
print('contact sheet written')
