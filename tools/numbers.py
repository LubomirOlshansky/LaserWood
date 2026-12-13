"""Standard two-column pip layouts with a central spine."""
if not __package__:
    # Keep tools/numbers.py off the stdlib search path (numpy imports numbers).
    import sys
    from pathlib import Path
    sys.path[0] = str(Path(__file__).resolve().parents[1])

import argparse
from tools.studio import Deck, H, SUITS, save
from tools.compose import blank
from tools.pips import pip


def layout(n):
    top, bottom, center = 210, 840, 525
    if n < 4:
        return [(375,y) for y in ([top,bottom] if n == 2 else [top,center,bottom])]
    rows = [top, bottom] if n < 6 else [top, center, bottom] if n < 9 else [top,420,630,bottom]
    middle = {5:[center], 7:[367], 8:[367,683], 9:[center], 10:[315,735]}
    return [(x,y) for x in (225,525) for y in rows] + [(375,y) for y in middle.get(n, [])]


def number(deck, n, suit):
    im = blank(deck, str(n)+suit)
    for x,y in layout(n):
        pip(im, suit, x, y, 118 if n < 9 else 108, y > H/2)
    return im


def build(deck):
    for s in SUITS:
        for n in range(2,11):
            save(number(deck,n,s), deck.out/'cards'/f'{n}{s}.png')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--deck', required=True)
    build(Deck(parser.parse_args().deck))
