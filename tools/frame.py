"""Shared frame. Coordinates in 300 dpi card pixels. SVG and raster use one pen."""
if not __package__:
    # Keep tools/numbers.py off the stdlib search path (numpy imports numbers).
    import sys
    from pathlib import Path
    sys.path[0] = str(Path(__file__).resolve().parents[1])

from math import cos, sin, pi
from PIL import Image, ImageDraw
from tools.studio import W, H, LOCK, save


class Pen:
    def __init__(self):
        self.im = Image.new('RGB', (4*W, 4*H), 'white')
        self.draw = ImageDraw.Draw(self.im)
        self.svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="63.5mm" height="88.9mm" '
                    'viewBox="0 0 750 1050" fill="none" stroke-linejoin="round" stroke-linecap="round">']

    def line(self, pts, width=1.6, color='black', both=True):
        for turn in range(1+both):
            if turn:
                pts = [(W-x, H-y) for x,y in pts]
            data = ' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)
            self.svg.append(f'<polyline points="{data}" stroke-width="{width}" stroke="{color}"/>')
            self.draw.line([(round(x*4), round(y*4)) for x,y in pts],
                           color, round(width*4), joint='curve')

    def ribbon(self, pts, w, both=True):
        for scale, color in [(1.35,'white'), (1,'black'), (.56,'white')]:
            self.line(pts, scale*w, color, both)

    def finish(self, name):
        raster = self.im.resize((W,H), Image.Resampling.LANCZOS)
        # Remove subpixel differences caused by stroke rounding on the back.
        top = raster.crop((0,0,W,H//2))
        raster.paste(top.transpose(Image.Transpose.ROTATE_180), (0,H//2))
        save(raster, LOCK/f'{name}.png')
        (LOCK/f'{name}.svg').write_text('\n'.join(self.svg+['</svg>']))


def braid(pen, x, y, length, count, width, vertical=False):
    # Two sinusoidal strands, joined by curved returns. Re-stroke alternate
    # bridges with a paper knockout, so each strand passes over then under.
    def point(t, h):
        return (x+h, y+t) if vertical else (x+t, y+h)

    a = width*.30
    step = (length-2*a)/count

    def wave(i, side):
        return point(a+i*step, side*a*cos(pi*i))

    n = count*24
    loop = [wave(i/24, 1) for i in range(n+1)]
    loop += [point(length-a+a*sin(i*pi/24), (-1)**count*a*cos(i*pi/24)) for i in range(25)]
    loop += [wave(i/24, -1) for i in range(n, -1, -1)]
    loop += [point(a-a*sin(i*pi/24), -a*cos(i*pi/24)) for i in range(25)]
    pen.ribbon(loop, width*.36)
    for j in range(count):
        pen.ribbon([wave(j+i/24, (-1)**j) for i in range(5,20)], width*.36)


def build():
    pen = Pen()
    pen.line([(65,905),(65,77),(662,77)])
    pen.line([(71,905),(71,421),(100,421),(100,112),(316,112),(316,83),(662,83)], .8)
    pen.line([(65,425),(104,425),(104,116),(320,116),(320,77)])
    braid(pen, 113, 96, 173, 6, 29)
    braid(pen, 84, 125, 267, 9, 29, True)
    # Knotted corner roundel and small detached end loops
    for x, y, r in [(85,97,15),(301,96,10),(84,407,10)]:
        pen.ribbon([(x+r*sin(t)*cos(2*t), y+r*cos(t)*cos(2*t))
                    for t in [i*pi/80 for i in range(161)]], r*.40)
    braid(pen, 680, 162, 76, 3, 16, True)
    pen.finish('frame')

    # Common two-way back, woven rails enclosing a guilloche sun.
    pen = Pen()
    for d in (38,44,87,93):
        pen.line([(d,H-d),(d,d),(W-d,d)], 2)
    braid(pen,68,66,614,18,34)
    braid(pen,66,94,862,26,34,True)
    for cy, r in [(525,256),(212,90)]:
        both = cy != 525

        def ring(rad, amp=0, freq=0, phase=0):
            pts = []
            for i in range(1001):
                t = 2*pi*i/1000
                v = r*(rad+amp*cos(freq*t+phase))
                pts.append((375+v*cos(t),cy+v*sin(t)))
            return pts

        for rad in (1,.97,.75,.71,.21,.18):
            pen.line(ring(rad), 2, both=both)
        for i in range(12):
            pen.line(ring(.46,.23,8,pi*i/6), 1.5, both=both)
        for i in range(6):
            pen.line(ring(.86,.09,24,pi*i/3), 1.5, both=both)
    pen.finish('back')


if __name__ == '__main__':
    build()
