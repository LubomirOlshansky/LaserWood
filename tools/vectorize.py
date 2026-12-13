"""Trace binary boundaries as closed paths, preserving counters with even-odd fill."""
if not __package__:
    # Keep tools/numbers.py off the stdlib search path (numpy imports numbers).
    import sys
    from pathlib import Path
    sys.path[0] = str(Path(__file__).resolve().parents[1])

import argparse
import numpy as np
from tools.studio import Deck, FIGURES
from tools.compose import artwork


def trace(mask):
    # Clockwise edges around ink. Reverse edges cancel at shared pixel sides.
    m = np.pad(mask.astype(bool), 1)
    edges = {}
    for dy,dx,u,v in [(-1,0,0,0),(0,1,1,0),(1,0,1,1),(0,-1,0,1)]:
        exposed = mask & ~m[1+dy:1+dy+mask.shape[0],1+dx:1+dx+mask.shape[1]]
        ys,xs = np.nonzero(exposed)
        for x,y in zip(xs.tolist(),ys.tolist()):
            edges.setdefault((x+u,y+v),[]).append((-dy,dx))
    for start in list(edges):
        if start not in edges:
            continue
        p = start
        prev = None
        points = []
        while True:
            choices = edges[p]
            if len(choices)>1 and prev:
                right = (-prev[1],prev[0])
                step = right if right in choices else choices[0]
            else:
                step = choices[0]
            choices.remove(step)
            if not choices:
                del edges[p]
            if step != prev:
                points.append(p)
            prev = step
            p = (p[0]+step[0], p[1]+step[1])
            if p == start:
                break
        # Suppress isolated one-pixel dust.
        if len(points)>4 or abs((points[2][0]-start[0])*(points[2][1]-start[1]))>1:
            yield 'M'+' '.join(f'{x},{y}' for x,y in points)+'Z'


def export(mask, width):
    h,w = mask.shape
    path = ''.join(trace(mask))
    if not path:
        raise ValueError('Empty engraving mask')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.3f}mm" '
            f'height="{width*h/w:.3f}mm" viewBox="0 0 {w} {h}">\n'
            f'<path fill="black" fill-rule="evenodd" d="{path}"/>\n</svg>\n')


def build(deck, threshold=None):
    deck.check()
    if threshold is None:
        threshold = deck.data.get('laser_threshold',155)
    if not 1 <= threshold <= 254:
        raise ValueError('Threshold must be 1–254')
    folder = deck.out/'laser'
    folder.mkdir(parents=True, exist_ok=True)
    for key in FIGURES:
        im = artwork(deck,key).convert('L')
        im.thumbnail((850,1200))
        mask = np.asarray(im)<threshold
        (folder/f'{key}.svg').write_text(export(mask, 45))
        if key == 'AS':
            (deck.out/'box-lid.svg').write_text(export(mask, 55))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--deck', required=True)
    parser.add_argument('--threshold', type=int)
    args = parser.parse_args()
    build(Deck(args.deck), args.threshold)
