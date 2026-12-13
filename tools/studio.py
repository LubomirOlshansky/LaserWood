"""Shared card dimensions and deck contract. Paths resolve from this checkout."""
import json
import re
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / 'locked'
W, H = 750, 1050
DPI = (300, 300)
RED = '#B3262E'
SUITS = 'SHDC'
FIGURES = [r+s for s in SUITS for r in 'JQKA'] + ['JOKER']
CARDS = [r+s for s in SUITS for r in ['A', *map(str, range(2, 11)), 'J', 'Q', 'K']]
CARDS += ['JOKER1', 'JOKER2']


class Deck:
    def __init__(self, name):
        if not re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', name):
            raise ValueError('Use a lowercase deck slug')
        self.base = ROOT / 'decks' / name
        self.out = ROOT / 'out' / name
        self.data = json.loads((self.base / 'deck.json').read_text(encoding='utf8'))
        self.design = self.data.get('design', 'classic')
        if self.design not in ('classic', 'runic'):
            raise ValueError('Unknown frame and back design')
        self.masters = LOCK if self.design == 'classic' else LOCK/self.design
        self.figures = self.data['figures']
        if self.data['name'] != name or not self.data['theme'] or set(self.figures) != set(FIGURES):
            raise ValueError('Expected matching name, theme and exactly 17 figure IDs')
        if self.data['palette'] != ['#000000', RED, '#FFFFFF']:
            raise ValueError('Palette differs from locked masters')
        for key, row in self.figures.items():
            if (not row['brief'].strip() or row['status'] not in ('pending', 'accepted', 'parked')
                    or row['tries'] not in range(5)
                    or (row['status'] == 'accepted' and row['tries'] == 0)):
                raise ValueError(f'Invalid brief, status or try count for {key}')

    def source(self, key):
        return self.base / 'figures' / (key+'.png')

    def check(self, require=True):
        todo = [k for k, v in self.figures.items()
                if v['status'] != 'accepted' or not self.source(k).is_file()]
        print('17 briefs. Outstanding:', ', '.join(todo) or 'none')
        if require and todo:
            raise SystemExit('Finish the gate before building.')


def on_white(path):
    with Image.open(path) as src:
        rgba = ImageOps.exif_transpose(src).convert('RGBA')
        base = Image.new('RGB', rgba.size, 'white')
        base.paste(rgba, mask=rgba.getchannel('A'))
        return base


def save(image, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, dpi=DPI)
