"""Fit a single original, with no reflection or text from the image model."""
if not __package__:
    # Keep tools/numbers.py off the stdlib search path (numpy imports numbers).
    import sys
    from pathlib import Path
    sys.path[0] = str(Path(__file__).resolve().parents[1])

import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from tools.studio import Deck, LOCK, W, H, RED, FIGURES, on_white, save
from tools.pips import ink, pip


def glyph(im, rank, y, height, color):
    with Image.open(LOCK/'type'/f'{rank}.png') as src:
        w = min(56, round(src.width*height/src.height))
        m = src.resize((w, height), Image.Resampling.LANCZOS)
    x = 697-w//2
    im.paste(color, (x,y,x+w,y+height), m)


def blank(deck, key):
    im = on_white(deck.masters/'frame.png')
    if key.startswith('JOKER'):
        # Drop the side braid below the longer five-letter index.
        strip = im.crop((666,140,695,250))
        im.paste("white",(666,140,695,250))
        im.paste(strip,(666,216))
        for i, letter in enumerate('JOKER'):
            glyph(im, letter, 32+36*i, 31, RED)
    else:
        s = key[-1]
        glyph(im, key[:-1], 30, 57, ink(s))
        pip(im, s, 697, 117, 46)
    im.paste(im.crop((0,0,W,H//2)).transpose(Image.Transpose.ROTATE_180), (0,H//2))
    return im


def artwork(deck, key, source=None):
    """Map paper and edge coverage to the press inks before resizing."""
    src = on_white(source or deck.source(key))
    rgb = np.asarray(src, dtype=np.float32)
    r, g, _ = rgb.transpose(2,0,1)
    tone = np.clip((g-38)/190, 0, 1)
    out = np.repeat(tone[:,:,None], 3, axis=2)
    if key in ('AH', 'AD'):
        # Keep black outlines on red fields, discard hue drift.
        red = np.array([179,38,46])/255
        amount = np.clip((r-g)/110, 0, 1)
        white = np.clip((g-38)/190, 0, 1)
        out = white[:,:,None] + np.minimum(1-white,amount)[:,:,None]*red
    im = Image.fromarray(np.rint(out*255).astype('uint8'))
    box = im.convert('L').point(lambda v: 255 if v < 185 else 0).getbbox()
    if not box:
        raise ValueError(f'{key} has no ink')
    im = im.crop(box)
    if not key.startswith('A'):
        # A short horizontal baseline can double into a dark bar at rotation.
        # Only trim a near-solid rule in the bottom 1% of the waist crop.
        tail = max(1, im.height//100)
        rows = np.asarray(im.convert('L'))[-tail:]
        rules = np.flatnonzero((rows < 160).mean(axis=1) > .85)
        if rules.size:
            bottom = im.height-tail+int(rules[0])
            im = im.crop((0, 0, im.width, max(1, bottom-2)))
    return im


def compose(deck, key, source=None):
    im = blank(deck, key)
    art = artwork(deck, key, source)
    if key.startswith('A'):
        art = ImageOps.contain(art, (530,790), Image.Resampling.LANCZOS)
        im.paste(art, ((W-art.width)//2,(H-art.height)//2))
    else:
        joker = key == 'JOKER'
        art = ImageOps.contain(art, (530,398), Image.Resampling.LANCZOS)
        x = 375-art.width//2
        y = H//2-art.height
        im.paste(art, (x,y))
        # Keep pips clear of hair and props.
        px = 155 if joker else 612
        py = 174 if joker else 159
        for size in range(84, 50, -2):
            region = im.crop((px-size//2-3, py-size//2-3, px+size//2+3, py+size//2+3))
            if region.convert('L').getextrema()[0] > 200:
                break
        else:
            raise ValueError(f'{key} leaves no room for its suit pip')
        pip(im, 'S' if joker else key[-1], px, py, size)
        if not joker:
            pip(im, key[-1], 649, 105, 29)
        ImageDraw.Draw(im).line((72,524,677,524), '#AAAAAA')
        half = im.crop((0,0,W,H//2))
        im.paste(half.transpose(Image.Transpose.ROTATE_180), (0,H//2))
    return im


def build(deck, ids=FIGURES):
    for key in ids:
        im = compose(deck, key)
        for card in (['JOKER1','JOKER2'] if key == 'JOKER' else [key]):
            save(im, deck.out/'cards'/f'{card}.png')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--deck', required=True)
    parser.add_argument('--card', choices=FIGURES)
    parser.add_argument('--candidate', help='Proof an unapproved source PNG in out/NAME/review')
    args = parser.parse_args()
    if args.candidate:
        if not args.card:
            parser.error('--candidate requires --card')
        deck = Deck(args.deck)
        save(compose(deck, args.card, args.candidate), deck.out/'review'/f'{args.card}-proof.png')
        raise SystemExit
    build(Deck(args.deck), [args.card] if args.card else FIGURES)
