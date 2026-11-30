#!/usr/bin/env python3
"""Generate the eight lane covers: one typographic system, one palette per lane."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.join(ROOT, 'covers')
os.makedirs(OUT, exist_ok=True)
S = 640
FONT = os.path.expanduser('~/.fonts/itoll/SpaceGrotesk.ttf')

LANES = {
 'haze':   dict(top=(0x1e,0x27,0x26), bot=(0x5b,0x66,0x5e), ink=(0xe9,0xe4,0xd7), motif='fog'),
 'room':   dict(top=(0x07,0x09,0x0b), bot=(0x22,0x27,0x2c), ink=(0xd7,0xda,0xdc), motif='slabs'),
 'peak':   dict(top=(0x1d,0x08,0x07), bot=(0x7c,0x1f,0x13), ink=(0xf6,0xe9,0xd8), motif='flare'),
 'sun':    dict(top=(0x2c,0x17,0x06), bot=(0xb4,0x63,0x1c), ink=(0xff,0xf2,0xde), motif='disc'),
 'deep':   dict(top=(0x05,0x0f,0x17), bot=(0x10,0x38,0x44), ink=(0xd4,0xe7,0xe9), motif='wave'),
 'broken': dict(top=(0x11,0x0f,0x18), bot=(0x2e,0x29,0x37), ink=(0xe7,0xe3,0xeb), motif='steps'),
 'drift':  dict(top=(0xdc,0xd8,0xce), bot=(0xf0,0xed,0xe5), ink=(0x1a,0x1d,0x1e), motif='mist'),
 'signal': dict(top=(0x0a,0x0a,0x0b), bot=(0x12,0x12,0x14), ink=(0xf2,0xf2,0xf2), motif='dot'),
}

def gradient(top, bot):
    col = Image.new('RGB', (1, S))
    px = col.load()
    for y in range(S):
        f = y / (S - 1)
        px[0, y] = tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3))
    return col.resize((S, S), Image.BILINEAR)

def motif_fog(img, ink):
    d = ImageDraw.Draw(img, 'RGBA')
    for i, y in enumerate(range(90, 560, 46)):
        a = 16 + (i % 3) * 7
        d.rectangle([0, y, S, y + 16 + (i % 4) * 9], fill=(*ink, a))
    return img.filter(ImageFilter.GaussianBlur(9))

def motif_slabs(img, ink):
    d = ImageDraw.Draw(img, 'RGBA')
    for x, w, a in [(70, 96, 52), (196, 42, 28), (470, 120, 44)]:
        d.rectangle([x, -20, x + w, S - 205], fill=(*ink, a))
    return img.filter(ImageFilter.GaussianBlur(1.2))

def motif_flare(img, ink):
    glow = Image.new('L', (S, S), 0)
    g = ImageDraw.Draw(glow)
    cx, cy, r = S // 2, 330, 268
    for i in range(r, 0, -3):
        g.ellipse([cx - i, cy - i * 0.42, cx + i, cy + i * 0.42], fill=int(118 * (1 - i / r)))
    glow = glow.filter(ImageFilter.GaussianBlur(26))
    tint = Image.new('RGB', (S, S), (255, 196, 150))
    img.paste(tint, (0, 0), glow)
    return img

def motif_disc(img, ink):
    d = ImageDraw.Draw(img, 'RGBA')
    cx, cy, r = S // 2, 268, 104
    for k in range(9, 0, -1):
        d.ellipse([cx - r - k * 14, cy - r - k * 14, cx + r + k * 14, cy + r + k * 14],
                  fill=(255, 240, 210, 6))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 243, 219, 208))
    return img.filter(ImageFilter.GaussianBlur(0.6))

def motif_wave(img, ink):
    d = ImageDraw.Draw(img, 'RGBA')
    for row in range(7):
        pts = []
        for x in range(0, S + 8, 8):
            y = 210 + row * 26 + math.sin(x / 62 + row * 0.55) * (14 + row * 4)
            pts.append((x, y))
        d.line(pts, fill=(*ink, 62 + row * 12), width=3)
    return img.filter(ImageFilter.GaussianBlur(0.8))

def motif_steps(img, ink):
    d = ImageDraw.Draw(img, 'RGBA')
    random.seed(4)
    x = 0
    while x < S:
        w = random.choice([16, 28, 44, 62])
        h = random.choice([40, 92, 150, 210, 268])
        d.rectangle([x, S - h - 300, x + w - 6, S - 300], fill=(*ink, 26))
        x += w
    return img.filter(ImageFilter.GaussianBlur(1.4))

def motif_mist(img, ink):
    d = ImageDraw.Draw(img, 'RGBA')
    for i in range(5):
        cx = 120 + i * 105
        cy = 210 + (i % 2) * 54
        d.ellipse([cx - 150, cy - 90, cx + 150, cy + 90], fill=(0x2a, 0x2c, 0x2e, 27))
    return img.filter(ImageFilter.GaussianBlur(26))

def motif_dot(img, ink):
    d = ImageDraw.Draw(img, 'RGBA')
    d.ellipse([S // 2 - 17, 240, S // 2 + 17, 274], fill=(*ink, 235))
    return img

MOTIF = dict(fog=motif_fog, slabs=motif_slabs, flare=motif_flare, disc=motif_disc,
             wave=motif_wave, steps=motif_steps, mist=motif_mist, dot=motif_dot)

def grain(img, amount=14):
    n = Image.effect_noise((S, S), amount).convert('L')
    return Image.blend(img, Image.merge('RGB', (n, n, n)), 0.06)

def tracked_text(draw, xy, text, font, fill, tracking):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking

def build(lane, cfg):
    img = gradient(cfg['top'], cfg['bot'])
    img = MOTIF[cfg['motif']](img, cfg['ink'])
    img = grain(img)

    d = ImageDraw.Draw(img)
    ink = cfg['ink']
    margin = 56
    # hairline rule
    d.line([margin, S - 190, S - margin, S - 190], fill=(*ink, 110), width=2)

    font = ImageFont.truetype(FONT, 96)
    font.set_variation_by_axes([700])
    tracked_text(d, (margin - 4, S - 172), lane, font, ink, 3)

    img.save(os.path.join(OUT, f'{lane}.png'), 'PNG')
    print('wrote', lane, os.path.getsize(os.path.join(OUT, f'{lane}.png')) // 1024, 'KB')

for lane, cfg in LANES.items():
    build(lane, cfg)

# contact sheet for review
sheet = Image.new('RGB', (S * 2, S * 4), (12, 12, 13))
for i, lane in enumerate(LANES):
    im = Image.open(os.path.join(OUT, f'{lane}.png')).resize((S, S))
    sheet.paste(im, ((i % 2) * S, (i // 2) * S))
sheet.resize((S, S * 2)).save(os.path.join(OUT, '_contact_sheet.png'))
print('contact sheet written')
