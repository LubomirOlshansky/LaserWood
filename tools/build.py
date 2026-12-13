"""Build all outputs from local sources, without an API or system font."""
if not __package__:
    # Keep tools/numbers.py off the stdlib search path (numpy imports numbers).
    import sys
    from pathlib import Path
    sys.path[0] = str(Path(__file__).resolve().parents[1])

import argparse
import shutil
from tools import compose, contact_sheet, frame, numbers, pips, sheets, vectorize
from tools.studio import Deck, LOCK


def build(deck):
    deck.check()
    for master in (frame,pips):
        master.build()
    for stage in (numbers,compose,sheets,vectorize,contact_sheet):
        print(stage.__name__,flush=True)
        stage.build(deck)
    shutil.copyfile(LOCK/'back.png',deck.out/'back.png')
    preview = deck.base/'preview'
    preview.mkdir(exist_ok=True)
    shutil.copyfile(deck.out/'contact-sheet.png',preview/'contact-sheet.png')
    for key in ('AS','AH','10C','JD','QH','KS'):
        shutil.copyfile(deck.out/'cards'/f'{key}.png',preview/f'{key}.png')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--deck',required=True)
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    deck = Deck(args.deck)
    if args.check:
        deck.check(require=False)
    else:
        build(deck)
