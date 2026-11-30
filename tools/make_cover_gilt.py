#!/usr/bin/env python3
"""Gilt sleeve: a gilded book edge on near-black. Draw it, no stock art.

Motif: the fore-edge of a gilded book — a block of fine champagne hairlines whose spacing
tightens toward the right, so the block reads as light catching stacked gold edges. Below it
a single hairline rule and the wordmark in a tracked serif. Rendered at 1400 so the library
thumbnail still reads: hairlines at 3 px, wordmark at 132 px (=> ~14 px at 150 px wide).
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from paths import ROOT, SKILL_SCRIPTS, ENV_FILE  # noqa: E402  (project root resolver)
import os
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.join(ROOT, 'covers')
os.makedirs(OUT, exist_ok=True)
S = 1400
SERIF = '/usr/share/fonts/truetype/noto/NotoSerifDisplay-Regular.ttf'
INK = (0xd8, 0xc4, 0x9a)          # champagne
TOP = (0x07, 0x07, 0x08)
BOT = (0x1c, 0x19, 0x16)          # warm near-black, not blue


def gradient(top, bot):
    col = Image.new('RGB', (1, S))
    px = col.load()
    for y in range(S):
        f = y / (S - 1)
        px[0, y] = tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3))
    return col.resize((S, S), Image.BILINEAR)


X0, X1 = 190, 1210          # one block width, shared with the rule below: nothing jitters


def gilded_edge(img, ink):
    """A gilded fore-edge: flush edges, spacing compressing downward, a smooth light fall
    from the top of the block to the bottom, and one soft sheen across it. Flush and
    systematic is what reads as machined; ragged ends read as a misprint."""
    d = ImageDraw.Draw(img, 'RGBA')
    y_top, y_bot = 444, 800
    ys, y = [], y_top
    while y < y_bot:
        t = (y - y_top) / (y_bot - y_top)
        ys.append((y, t))
        y += 30 - 19 * t                      # 30 px between edges at the head, 11 px at the tail
    for y, t in ys:
        alpha = int(240 - 118 * t)            # brightest at the head, falling smoothly; floor lifted so
                                              # the last edges survive a mobile JPEG
        d.line([X0, y, X1, y], fill=(*ink, alpha), width=3)
    # sheen: a soft horizontal highlight band across the block, then a faint vignette at both ends
    sheen = Image.new('L', (S, S), 0)
    sd = ImageDraw.Draw(sheen)
    sd.rectangle([0, y_top + 40, S, y_top + 150], fill=46)
    sheen = sheen.filter(ImageFilter.GaussianBlur(38))
    edge = Image.new('L', (S, S), 0)
    ImageDraw.Draw(edge).rectangle([X0 - 40, y_top - 20, X1 + 40, y_bot + 30], fill=255)
    sheen = Image.composite(sheen, Image.new('L', (S, S), 0), edge.filter(ImageFilter.GaussianBlur(60)))
    img.paste(Image.new('RGB', (S, S), (255, 244, 214)), (0, 0), sheen)
    # the head rule, same width as the block
    d.line([X0, y_top - 46, X1, y_top - 46], fill=(*ink, 244), width=5)
    return img


def grain(img, amount=13):
    n = Image.effect_noise((S, S), amount).convert('L')
    return Image.blend(img, Image.merge('RGB', (n, n, n)), 0.05)


def tracked_text(draw, xy, text, font, fill, tracking):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking


def build():
    img = gradient(TOP, BOT)
    img = gilded_edge(img, INK)
    img = grain(img)
    d = ImageDraw.Draw(img)
    margin = 132
    d.line([X0, S - 420, X1, S - 420], fill=(*INK, 120), width=3)
    font = ImageFont.truetype(SERIF, 196)
    tracked_text(d, (margin - 6, S - 392), "GILT", font, INK, 26)
    M = 34
    d.text((margin - 2, S - 150), "TECH HOUSE  ·  MELODIC  ·  120—130", font=ImageFont.truetype(SERIF, 44),
           fill=(*INK, 138))
    path = os.path.join(OUT, 'gilt.png')
    img.save(path, 'PNG')
    small = img.resize((150, 150), Image.LANCZOS)
    small.save(os.path.join(OUT, 'gilt-150.png'), 'PNG')
    print('wrote', path, os.path.getsize(path) // 1024, 'KB')


if __name__ == '__main__':
    build()
