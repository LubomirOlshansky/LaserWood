"""Render the same sampled contours to SVG masters and antialiased masks."""
if not __package__:
    # Keep tools/numbers.py off the stdlib search path (numpy imports numbers).
    import sys
    from pathlib import Path
    sys.path[0] = str(Path(__file__).resolve().parents[1])

from functools import lru_cache
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw
from tools.studio import LOCK, RED, SUITS


def contour(s):
    points = []

    def curve(x, y, u, v, a, b):
        i, j = points[-1]
        for step in range(1, 41):
            t = step/40
            r = 1-t
            points.append((i*r**3+3*x*r*r*t+3*u*r*t*t+a*t**3,
                           j*r**3+3*y*r*r*t+3*v*r*t*t+b*t**3))

    if s == 'D':
        points = [(50, 0), (91, 50), (50, 100)]
    elif s == 'H':
        points = [(50, 19)]
        curve(66, -17, 105, 3, 95, 38)
        curve(90, 58, 61, 79, 50, 100)
    else:
        points = [(50, 0)]
        if s == 'S':
            curve(61, 17, 96, 39, 96, 59)
            curve(96, 83, 68, 89, 54, 70)
        elif s == 'C':
            curve(76, 0, 81, 29, 63, 42)
            curve(106, 22, 108, 87, 74, 82)
            curve(63, 82, 59, 77, 54, 70)
        else:
            raise ValueError(s)
        curve(55, 87, 63, 95, 72, 100)
        points.append((50, 100))
    return points + [(100-x, y) for x, y in points[-2:0:-1]]


def ink(s):
    return RED if s in 'HD' else '#000000'


@lru_cache(None)
def mask(s, size):
    polygon = ET.parse(LOCK/'pips'/f'{s}.svg').getroot()[0]
    vertices = [map(float, pair.split(',')) for pair in polygon.attrib['points'].split()]
    im = Image.new('L', (4*size, 4*size))
    ImageDraw.Draw(im).polygon([(x*size/25, y*size/25) for x, y in vertices], 255)
    return im.resize((size, size), Image.Resampling.LANCZOS)


def pip(im, s, x, y, size, flip=False):
    m = mask(s, size)
    if flip:
        m = m.transpose(Image.Transpose.ROTATE_180)
    im.paste(ink(s), (round(x-size/2), round(y-size/2),
                      round(x-size/2)+size, round(y-size/2)+size), m)


def build():
    mask.cache_clear()
    folder = LOCK/'pips'
    folder.mkdir(parents=True, exist_ok=True)
    for s in SUITS:
        data = ' '.join(f'{x:.3f},{y:.3f}' for x,y in contour(s))
        (folder/f'{s}.svg').write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
            f'<polygon points="{data}" fill="{ink(s)}"/></svg>\n')


if __name__ == '__main__':
    build()
