"""Review grid and an illustrative fan made from actual card faces."""
if not __package__:
    # Keep tools/numbers.py off the stdlib search path (numpy imports numbers).
    import sys
    from pathlib import Path
    sys.path[0] = str(Path(__file__).resolve().parents[1])

import argparse
from PIL import Image, ImageDraw, ImageFilter
from tools.studio import Deck, CARDS, on_white, save


def build(deck):
    def card(key):
        return on_white(deck.out/'cards'/f'{key}.png')

    grid = Image.new('RGB',(9*276+28,6*376+28),'#203C38')
    for i,key in enumerate(CARDS):
        row,col = divmod(i,9)
        x,y = 27+col*276,27+row*376
        grid.paste(card(key).resize((250,350),Image.Resampling.LANCZOS),(x,y))
    save(grid,deck.out/'contact-sheet.png')
    fan = Image.new('RGB',(3190,1590),'#203C38')
    for i,key in enumerate(('back','KS','QD','JC','AH')):
        face = card(key) if key != 'back' else on_white(deck.masters/'back.png')
        alpha = Image.new('L',face.size)
        ImageDraw.Draw(alpha).rounded_rectangle((0,0,749,1049),35,255)
        face.putalpha(alpha)
        face = face.rotate((i-2)*12,Image.Resampling.BICUBIC,expand=True)
        x = 1595+(2-i)*470-face.width//2
        y = 705+(i-2)**2*42-face.height//2
        shadow = face.getchannel('A').filter(ImageFilter.GaussianBlur(16))
        fan.paste('#10201C',(x+8,y+22,x+8+face.width,y+22+face.height),shadow)
        fan.paste(face,(x,y),face)
    save(fan,deck.out/'fan.png')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--deck', required=True)
    build(Deck(parser.parse_args().deck))
