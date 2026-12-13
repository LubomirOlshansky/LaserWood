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

    def finish(self, name, folder):
        raster = self.im.resize((W,H), Image.Resampling.LANCZOS)
        # Remove subpixel differences caused by stroke rounding on the back.
        top = raster.crop((0,0,W,H//2))
        raster.paste(top.transpose(Image.Transpose.ROTATE_180), (0,H//2))
        save(raster, folder/f'{name}.png')
        (folder/f'{name}.svg').write_text('\n'.join(self.svg+['</svg>']))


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


def staves(pen, x, y, length, count, vertical=False):
    # Small isolated marks between the returning knots. No fonts.
    shapes = [
        [[(-5,10),(-5,-10)], [(-5,-2),(6,-10)], [(-5,5),(6,-3)]],
        [[(-7,-3),(0,-10),(7,-3)], [(0,-10),(0,10)]],
        [[(-7,-10),(0,0),(7,-10)], [(0,-10),(0,10)]],
        [[(0,-10),(7,0),(0,10),(-7,0),(0,-10)]],
        [[(-6,10),(-6,-10),(6,-3),(-6,3),(6,10)]],
        [[(-7,-10),(7,10),(7,-10),(-7,10),(-7,-10)]],
    ]
    for i in range(count):
        d = (i+.5)*length/count
        for stroke in shapes[i % len(shapes)]:
            pen.line([(x-v,y+d+u) if vertical else (x+d+u,y+v) for u,v in stroke], 2.4)


def saga_back(pen):
    staves(pen,51,65,648,28)
    staves(pen,65,90,870,38,True)

    def circle(x,y,r,w=2,both=True):
        pen.line([(x+r*cos(i*pi/120),y+r*sin(i*pi/120)) for i in range(241)], w, both=both)

    # Wind rose. Draw diametrically opposed spokes together.
    for r in (253,247,215,208,177,172,44,39,15):
        circle(375,525,r,both=False)
    for i in range(16):
        a = i*pi/16
        def radial(points,w=2):
            pen.line([(375+r*cos(a)-h*sin(a),525+r*sin(a)+h*cos(a)) for r,h in points],w)
        radial([(215,0),(231,20),(247,0),(231,-20),(215,0)],2.6)
        radial([(226,0),(231,7),(236,0),(231,-7),(226,0)])
        radial([(180,0),(191,10),(204,0),(191,-10),(180,0)])
        if i%2:
            radial([(50,0),(91,7),(124,0),(91,-7),(50,0)])
        else:
            radial([(45,0),(162,0)],3)
            radial([(119,-15),(136,0),(119,15)],3)
            radial([(147,-20),(162,-20),(162,20),(147,20)],3)
            radial([(80,-10),(96,0),(80,10)] if i%4 else [(93,-14),(93,14)],3)

    # Two longships, each with a striped sail and a row of round shields.
    pen.line([(375,112),(375,235)],4)
    pen.ribbon([(378,113),(435,119),(378,126),(378,113)],5)
    pen.line([(279,135),(471,135)],4)
    for side in (-1,1):
        def hull(points,w=2):
            pen.line([(375+side*x,y) for x,y in points],w)
        hull([(87,136),(175,210)])
        hull([(80,136),(95,167),(96,207),(0,207)],3)
        for x in range(8,80,16):
            hull([(x,137),(x*1.17,167),(x*1.2,205)],6)
        hull([(110,224),(159,209),(198,181),(212,149),(198,139),
              (201,159),(181,149),(190,125),(217,121),(233,145),
              (217,193),(161,241),(90,264),(0,264)],4)
        hull([(0,218),(104,218),(110,224)])
        hull([(0,256),(90,256),(158,233),(211,189),(225,147),(214,130)])
        hull([(113,231),(167,213),(204,183)])
        circle(375+side*209,133,3)
        for x in (14,42,70,98):
            circle(375+side*x,235,13,3)
            circle(375+side*x,235,5)
        for y in range(278,399,12):
            start = (260**2-(525-y)**2)**.5
            hull([(u,y+3*sin((u-start)*pi/16)) for u in range(int(start),263,2)])


def build(design='classic'):
    runic = design == 'runic'
    folder = LOCK/'runic' if runic else LOCK
    folder.mkdir(exist_ok=True)
    pen = Pen()
    pen.line([(65,905),(65,77),(662,77)])
    pen.line([(71,905),(71,421),(100,421),(100,112),(316,112),(316,83),(662,83)], .8)
    pen.line([(65,425),(104,425),(104,116),(320,116),(320,77)])
    if runic:
        staves(pen, 113, 96, 172, 8)
        staves(pen, 84, 125, 267, 12, vertical=True)
    else:
        braid(pen, 113, 96, 173, 6, 29)
        braid(pen, 84, 125, 267, 9, 29, True)
    # Knotted corner roundel and small detached end loops
    for x, y, r in [(85,97,15),(301,96,10),(84,407,10)]:
        pen.ribbon([(x+r*sin(t)*cos(2*t), y+r*cos(t)*cos(2*t))
                    for t in [i*pi/80 for i in range(161)]], r*.40)
    braid(pen, 680, 162, 76, 3, 16, True)
    pen.finish('frame', folder)

    # Shared two-way rails, enclosing either the ships or the guilloche sun.
    pen = Pen()
    for d in (38,44,87,93):
        pen.line([(d,H-d),(d,d),(W-d,d)], 2)
    if runic:
        saga_back(pen)
        pen.finish('back', folder)
        return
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
    pen.finish('back', folder)


if __name__ == '__main__':
    build()
