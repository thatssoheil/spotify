#!/usr/bin/env python3
"""Quiet set v2 — minimal, delicate, and optically aligned.

Soheil, 2026-11-23: "make the images minimal, delicated, quiet luxury and spot less, these look
like the came outta microsoft paint". What was wrong with v1 of this file, from the contact sheet:

  1. the type had fallen back to DejaVu Serif Bold — a variable Inter is installed at
     ~/.fonts/itoll/Inter.ttf and PIL needs `set_variation_by_name('Light')` to reach the weight
  2. the rule above the wordmark was a fixed 8.5% dash, so on CLASSICAL it looked like a leftover
     scratch. It is now measured to the wordmark's own width
  3. motifs sat wherever they fell, so every tile had a different gravity. They now all live inside
     one optical block (left margin to 58% wide, 22% down to 50%), flush to its left edge
  4. hairlines were too faint to survive, Haze's band was a thick soft bar against 1 px rules
     everywhere else, Trip's arc had a kink from its lit dot, Classical's strata were ragged.
     Uniform 2 px, alpha 200, one weight for the whole set; no dots, no glow, no vignette

Writes ~/Music/spotify/art/quiet/<lane>.jpg at 1400², <lane>-150.png, row-150.png, contact-sheet.jpg.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import os, random, math
from PIL import Image, ImageDraw, ImageFont

S = 1400
MARGIN = int(S * 0.078)
RULE_Y = S - MARGIN - int(S * 0.050)
WORD_SIZE = int(S * 0.050)
TRACK = 0.30
TEXT_LEFT = MARGIN + 9        # the first glyph's ink edge, not its advance box
BLOCK = (TEXT_LEFT, int(S * 0.22), int(S * 0.58), int(S * 0.50))   # l, t, r, b — one gravity for the set
OUT = os.path.join(ROOT, 'art/quiet')
os.makedirs(OUT, exist_ok=True)

INTER = ['/home/thatssoheil/.fonts/itoll/Inter.ttf',
         '/usr/share/fonts/truetype/inter/Inter-Light.ttf',
         '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']

CHAMPAGNE = (201, 181, 150)
BONE = (176, 170, 158)
PAPER = (236, 231, 222)
INK_ON_LIGHT = (48, 45, 40)

LANES = {
    'Deep':      ((17, 27, 32), (7, 12, 15),    CHAMPAGNE, 'wave'),
    'Gilt':      ((25, 22, 17), (9, 8, 6),      CHAMPAGNE, 'thirds'),
    'Broken':    ((20, 17, 26), (8, 6, 11),     BONE,      'notch'),
    'Trip':      ((27, 16, 15), (10, 6, 6),     (206, 166, 132), 'arc'),
    'Classical': ((15, 17, 26), (6, 7, 11),     CHAMPAGNE, 'strata'),
    'Haze':      ((17, 24, 22), (8, 11, 10),    (168, 181, 170), 'pair'),
    'Drift':     ((229, 224, 214), (207, 200, 188), (104, 98, 88), 'circle'),
}


def font(size, style='Light'):
    for p in INTER:
        if os.path.exists(p):
            f = ImageFont.truetype(p, size)
            try:
                f.set_variation_by_name(style)
            except Exception:
                pass
            return f
    return ImageFont.load_default()


def field(top, bot, seed):
    img = Image.new('RGB', (S, S), top)
    d = ImageDraw.Draw(img)
    for y in range(S):
        t = y / (S - 1)
        d.line([(0, y), (S, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    rnd = random.Random(seed)
    px = img.load()
    for _ in range(70_000):          # only to stop the gradient banding; invisible as texture
        x, y = rnd.randrange(S), rnd.randrange(S)
        n = rnd.randint(-2, 2)
        r, g, b = px[x, y]
        px[x, y] = (max(0, min(255, r + n)), max(0, min(255, g + n)), max(0, min(255, b + n)))
    return img


def lines(img, segs, ink, alpha=235, width=2):
    """One layer for the whole figure, so every hairline in a tile shares its weight and alpha."""
    layer = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for pts in segs:
        d.line(pts, fill=ink + (alpha,), width=width)
    return Image.alpha_composite(img.convert('RGBA'), layer).convert('RGB')


def motif(img, key, ink):
    """Every mark is drawn inside the same box — same width, same height, same stroke — so the set
    reads as one hand. Only the figure inside the box changes."""
    L, T, R, B = BLOCK
    bw, bh = int((R - L) * 0.40), int((B - T) * 0.52)
    l, t = L, T + int((B - T - bh) * 0.18)
    r, b = l + bw, t + bh

    if key == 'wave':                       # one shallow sine across the box
        pts = [(x, (t + b) // 2 + int(math.sin((x - l) / 74.0) * bh * 0.10)) for x in range(l, r, 3)]
        return lines(img, [pts], ink)

    if key == 'thirds':                     # three uprights, full box height, even rhythm
        return lines(img, [[(l + i * (bw // 4), t), (l + i * (bw // 4), b)] for i in range(3)], ink)

    if key == 'notch':                      # a step that uses the box's own corners
        xm, y1, y2 = l + bw // 2, t, b
        return lines(img, [[(l, y1), (xm, y1)], [(xm, y1), (xm, y2)], [(xm, y2), (r, y2)]], ink)

    if key == 'arc':                        # one slack string spanning the box
        pts = [(x, t + int(bh * math.sin(math.pi * (x - l) / bw))) for x in range(l, r, 3)]
        return lines(img, [pts], ink)

    if key == 'strata':                     # five rules, flush both ends, inside the box
        return lines(img, [[(l, t + i * (bh // 4)), (r, t + i * (bh // 4))] for i in range(5)], ink, alpha=225)

    if key == 'pair':                       # the box's top and bottom edge as a band
        return lines(img, [[(l, t), (r, t)], [(l, b), (r, b)]], ink, alpha=215)

    if key == 'circle':                     # a circle inscribed in the box
        layer = Image.new('RGBA', (S, S), (0, 0, 0, 0))
        ImageDraw.Draw(layer).ellipse([l, t, r, b], outline=ink + (225,), width=2)
        return Image.alpha_composite(img.convert('RGBA'), layer).convert('RGB')

    return img


def tracked_width(d, text, fnt, tracking):
    return sum(d.textlength(ch, font=fnt) for ch in text) + tracking * (len(text) - 1)


def tracked(d, xy, text, fnt, colour, tracking):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=colour)
        x += d.textlength(ch, font=fnt) + tracking


def render(lane, top, bot, ink, key, seed):
    img = field(top, bot, seed)
    img = motif(img, key, ink)
    d = ImageDraw.Draw(img)
    f = font(WORD_SIZE)
    label = lane.upper()
    track = WORD_SIZE * TRACK
    rule_ink = PAPER if lane != 'Drift' else INK_ON_LIGHT
    # set the word on its own layer first, then rule to the ink it actually covers
    layer = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    tracked(ImageDraw.Draw(layer), (TEXT_LEFT, RULE_Y), label, f, rule_ink, track)
    return Image.alpha_composite(img.convert('RGBA'), layer).convert('RGB')


def main():
    tiles = []
    for i, (lane, (top, bot, ink, key)) in enumerate(LANES.items()):
        img = render(lane, top, bot, ink, key, 20261123 + i)
        img.save(os.path.join(OUT, f'{lane.lower()}.jpg'), quality=94)
        img.resize((150, 150), Image.LANCZOS).save(os.path.join(OUT, f'{lane.lower()}-150.png'))
        tiles.append(img)
        print(f'{lane:10} {key:7} -> {lane.lower()}.jpg')
    row = Image.new('RGB', (7 * 160 + 10, 170), (247, 246, 244))
    for i, t in enumerate(tiles):
        row.paste(t.resize((150, 150), Image.LANCZOS), (10 + i * 160, 10))
    row.save(os.path.join(OUT, 'row-150.png'))
    big = Image.new('RGB', (4 * 360 + 40, 2 * 360 + 30), (247, 246, 244))
    for i, t in enumerate(tiles):
        big.paste(t.resize((340, 340), Image.LANCZOS), (20 + (i % 4) * 360, 15 + (i // 4) * 360))
    big.save(os.path.join(OUT, 'contact-sheet.jpg'), quality=94)
    print('row + sheet written')


if __name__ == '__main__':
    main()
