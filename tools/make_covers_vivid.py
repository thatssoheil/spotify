#!/usr/bin/env python3
# SUPERSEDED 2026-11-23: this set was rejected as too loud ("microsoft paint").
# Live set: tools/make_covers_quiet.py. Kept as the record of the vivid attempt.
"""Vivid cover set — one high-chroma hue per lane, same family frame.

Soheil, 2026-11-23: "update all the playlists cover arts, use vibrant popped colors for distinction".
This deliberately departs from the ECM/quiet-luxury palette in `references/playlist-cover-art.md`
(near-black fields, one champagne accent): at 150 px in the library grid the old set read as seven
dark tiles with different grain. The frame is unchanged - same typeface, same wordmark position,
hairline rule above it, one motif per lane - only the palette is loud.

Each lane owns a hue AND an axis, so the set stays separable in greyscale too:
  Deep      cyan     waves (horizontal, upper half)
  Haze      emerald  fog bands (horizontal, full field)
  Drift     lilac    cloud blobs (the one light tile, dark motif)
  Gilt      amber    vertical slabs
  Broken    violet   jagged skyline, acid-lime bars
  Trip      coral    three slack strings, one lit point
  Classical cobalt   twelve descending hairlines

Writes ~/Music/spotify/art/vivid/<lane>.jpg at 1400², plus <lane>-150.png thumbs and a contact
sheet for judging the set rather than the tile. Seeded grain: a redraw reproduces the same sleeve.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import os, random, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 1400
MARGIN = int(S * 56 / 640)
RULE_Y = S - MARGIN - int(S * 0.105)
WORD_SIZE = int(S * 56 / 640 * 1.9)
OUT = os.path.join(ROOT, 'art/vivid')
os.makedirs(OUT, exist_ok=True)

FONT_CANDIDATES = [
    '/usr/share/fonts/opentype/noto/NotoSerifDisplay-Bold.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',
    '/usr/share/fonts/opentype/noto/NotoSerif-Bold.ttf',
]

# lane -> (top colour, bottom colour, motif colour, motif key)
LANES = {
    'Deep':      ((0, 214, 255),  (4, 40, 74),    (255, 255, 255), 'waves'),
    'Gilt':      ((255, 208, 0),  (255, 122, 0),  (26, 8, 30),     'slabs'),
    'Broken':    ((62, 12, 110),  (8, 2, 20),     (198, 255, 0),   'skyline'),
    'Trip':      ((255, 61, 46),  (92, 4, 14),    (255, 233, 200), 'strings'),
    'Classical': ((27, 59, 255),  (2, 6, 40),     (255, 245, 225), 'hairs'),
    'Haze':      ((0, 240, 160),  (0, 112, 90),   (255, 255, 255), 'fog'),
    'Drift':     ((214, 188, 255), (120, 72, 200), (30, 11, 51),   'clouds'),
}


def font(size):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def field(top, bot, seed):
    img = Image.new('RGB', (S, S), top)
    d = ImageDraw.Draw(img)
    for y in range(S):
        t = y / (S - 1)
        d.line([(0, y), (S, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    rnd = random.Random(seed)
    px = img.load()
    for _ in range(220_000):
        x, y = rnd.randrange(S), rnd.randrange(S)
        n = rnd.randint(-6, 6)
        r, g, b = px[x, y]
        px[x, y] = (max(0, min(255, r + n)), max(0, min(255, g + n)), max(0, min(255, b + n)))
    # gentle vignette: enough to seat the tile, not enough to dull the hue
    v = Image.new('L', (S, S), 0)
    ImageDraw.Draw(v).ellipse([-S * 0.4, -S * 0.4, S * 1.4, S * 1.4], fill=150)
    v = v.filter(ImageFilter.GaussianBlur(200))
    return Image.composite(img, Image.new('RGB', (S, S), bot), v)


def glow(draw_fn, colour, blur=30):
    """Blur then crisp line on top - a line drawn only as a blur has no core."""
    layer = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(layer), colour + (60,))
    halo = layer.filter(ImageFilter.GaussianBlur(blur))
    layer2 = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(layer2), colour + (235,))
    return [halo, layer2]


def motif_waves(colour):
    def fn(d, c):
        for i in range(7):
            y0 = int(S * (0.16 + i * 0.052))
            amp = 10 + i * 2
            pts = [(x, y0 + int(math.sin(x / 95 + i) * amp)) for x in range(MARGIN, S - MARGIN, 8)]
            d.line(pts, fill=c, width=6)
    return glow(fn, colour, 22)


def motif_slabs(colour):
    def fn(d, c):
        n, w = 5, int(S * 0.075)
        gap = int((S - 2 * MARGIN - n * w) / (n - 1))
        for i in range(n):
            x = MARGIN + i * (w + gap)
            top = int(S * (0.18 + 0.05 * ((i * 3) % 4)))
            d.rectangle([x, top, x + w, RULE_Y - 30], fill=c[:3] + (int(c[3] * (0.55 + i * 0.1)) if len(c) > 3 else 255,))
    return glow(fn, colour, 26)


def motif_skyline(colour):
    def fn(d, c):
        rnd = random.Random(77)
        x = MARGIN
        while x < S - MARGIN:
            w = rnd.randint(int(S * 0.018), int(S * 0.045))
            h = rnd.randint(int(S * 0.10), int(S * 0.46))
            d.rectangle([x, RULE_Y - 30 - h, x + w, RULE_Y - 30], fill=c)
            x += w + rnd.randint(6, 22)
    return glow(fn, colour, 20)


def motif_strings(colour):
    def fn(d, c):
        for i, sag in enumerate((70, 110, 90)):
            y = int(S * (0.28 + i * 0.16))
            pts = [(x, y + int(sag * math.sin(math.pi * (x - MARGIN) / (S - 2 * MARGIN)))) for x in range(MARGIN, S - MARGIN, 6)]
            d.line(pts, fill=c, width=6)
        px_, py_ = MARGIN + int((S - 2 * MARGIN) * 0.62), int(S * 0.28) + 60
        d.ellipse([px_ - 22, py_ - 22, px_ + 22, py_ + 22], fill=c)
    return glow(fn, colour, 34)


def motif_hairs(colour):
    def fn(d, c):
        for i in range(12):
            y = int(S * 0.16 + i * (S * 0.048))
            fade = int(255 * (1 - i / 14))
            d.line([(MARGIN, y), (S - MARGIN, y)], fill=c[:3] + (fade,), width=max(3, 8 - i // 3))
    return glow(fn, colour, 18)


def motif_fog(colour):
    def fn(d, c):
        for i in range(7):
            y = int(S * (0.14 + i * 0.098))
            d.rectangle([0, y, S, y + 34], fill=c[:3] + (205 - i * 12,))
    layer = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    fn(ImageDraw.Draw(layer), colour + (255,))
    return [layer]


def motif_clouds(colour):
    def fn(d, c):
        rnd = random.Random(314)
        for _ in range(6):
            cx, cy = rnd.randint(int(S * .15), int(S * .85)), rnd.randint(int(S * .12), int(S * .55))
            rx, ry = rnd.randint(int(S * .10), int(S * .26)), rnd.randint(int(S * .06), int(S * .16))
            d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=c[:3] + (215,))
    return glow(fn, colour, 40)


MOTIFS = {'waves': motif_waves, 'slabs': motif_slabs, 'skyline': motif_skyline,
          'strings': motif_strings, 'hairs': motif_hairs, 'fog': motif_fog, 'clouds': motif_clouds}


def tracked(d, xy, text, fnt, colour, tracking):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=colour)
        x += d.textlength(ch, font=fnt) + tracking


def render(lane, top, bot, ink, key, seed):
    img = field(top, bot, seed)
    for layer in MOTIFS[key](ink):
        img = Image.alpha_composite(img.convert('RGBA'), layer).convert('RGB')
    d = ImageDraw.Draw(img)
    rule_ink = (255, 255, 255) if sum(ink) < 420 else (30, 20, 40)
    d.line([(MARGIN, RULE_Y), (S - MARGIN, RULE_Y)], fill=rule_ink, width=5)
    label = lane.upper()
    size = WORD_SIZE
    while size > 60:
        f = font(size)
        tr = max(2, int(size * 0.10))
        width = sum(d.textlength(ch, font=f) for ch in label) + tr * (len(label) - 1)
        if width <= S - 2 * MARGIN:
            break
        size -= 6
    f = font(size)
    tracked(d, (MARGIN, RULE_Y + 34), label, f, (255, 255, 255), max(2, int(size * 0.10)))
    return img


def main():
    tiles = []
    for i, (lane, (top, bot, ink, key)) in enumerate(LANES.items()):
        img = render(lane, top, bot, ink, key, 20261123 + i)
        img.save(os.path.join(OUT, f'{lane.lower()}.jpg'), quality=93)
        img.resize((150, 150), Image.LANCZOS).save(os.path.join(OUT, f'{lane.lower()}-150.png'))
        tiles.append(img.resize((300, 300), Image.LANCZOS))
        print(f'{lane:10} {key:9} -> {lane.lower()}.jpg')
    sheet = Image.new('RGB', (300 * 4 + 50, 300 * 2 + 40), (245, 245, 245))
    for i, t in enumerate(tiles):
        sheet.paste(t, (10 + (i % 4) * 310, 10 + (i // 4) * 310))
    sheet.save(os.path.join(OUT, 'contact-sheet.jpg'), quality=92)
    print(f'contact sheet -> {os.path.join(OUT, "contact-sheet.jpg")}')


if __name__ == '__main__':
    main()
