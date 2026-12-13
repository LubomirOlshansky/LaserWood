"""Lossless PDF with physical placement in mm and matching trim geometry."""
if not __package__:
    # Keep tools/numbers.py off the stdlib search path (numpy imports numbers).
    import sys
    from pathlib import Path
    sys.path[0] = str(Path(__file__).resolve().parents[1])

import argparse
import zlib
from tools.studio import CARDS, Deck, on_white

TW, TH = 63.5, 88.9
DX, DY = TW+6, TH+6
FORMATS = {'':(210,297,2,3), '-A3':(297,420,4,4)}


class PDF:
    def __init__(self):
        self.objects = [b'<< /Type /Catalog /Pages 2 0 R >>', b'']
        self.pages = []

    def add(self, data):
        self.objects.append(data)
        return len(self.objects)

    def stream(self, data, attrs=''):
        compressed = zlib.compress(data)
        header = f'<< {attrs} /Length {len(compressed)} /Filter /FlateDecode >>\nstream\n'
        return self.add(header.encode()+compressed+b'\nendstream')

    def image(self, path):
        im = on_white(path)
        if im.size != (750,1050):
            raise ValueError(path.name)
        return self.stream(im.tobytes(), '/Type /XObject /Subtype /Image /Width 750 /Height 1050 '
                           '/ColorSpace /DeviceRGB /BitsPerComponent 8')

    def page(self, w, h, drawings, refs):
        content = self.stream('\n'.join(drawings).encode())
        names = ' '.join(f'/I{i} {i} 0 R' for i in sorted(refs))
        self.pages.append(self.add((
            f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {w*72/25.4:.5f} {h*72/25.4:.5f}] '
            f'/Resources << /XObject << {names} >> >> /Contents {content} 0 R >>').encode()))

    def write(self, path):
        kids = ' '.join(f'{i} 0 R' for i in self.pages)
        self.objects[1] = f'<< /Type /Pages /Kids [{kids}] /Count {len(self.pages)} >>'.encode()
        with path.open('wb') as f:
            f.write(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n')
            offsets = []
            for i, data in enumerate(self.objects,1):
                offsets.append(f.tell())
                f.write(f'{i} 0 obj\n'.encode()+data+b'\nendobj\n')
            start = f.tell()
            n = len(offsets)+1
            f.write(f'xref\n0 {n}\n0000000000 65535 f \n'.encode())
            for offset in offsets:
                f.write(f'{offset:010d} 00000 n \n'.encode())
            f.write(f'trailer\n<< /Size {n} /Root 1 0 R >>\nstartxref\n{start}\n%%EOF\n'.encode())


def marks(w, h):
    for x in (6,w-6):
        for y in (6,h-6):
            yield (x-2,y,x+2,y)
            yield (x,y-2,x,y+2)


def sheet(deck, suffix, backs):
    w,h,cols,rows = FORMATS[suffix]
    count = cols*rows
    left = (w-cols*DX)/2+3
    top = (h-rows*DY)/2+3
    pdf = PDF()
    if backs:
        back = pdf.image(deck.masters/'back.png')
    for start in range(0,len(CARDS),count):
        # PDF origin at bottom left. Keep the raster upright.
        cmd = [f'{72/25.4:.9f} 0 0 {72/25.4:.9f} 0 0 cm 0.12 w 0 G']
        refs = set()
        lines = list(marks(w,h))
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" '
               f'viewBox="0 0 {w} {h}" fill="none" stroke-width=".12">',
               '<g id="registration" stroke="black">']
        for a,b,c,d in lines:
            svg.append(f'<path d="M{a} {b}L{c} {d}"/>')
        svg.append('</g><g id="trim" stroke="red">')
        for j,key in enumerate(CARDS[start:start+count]):
            row,col = divmod(j,cols)
            x = left+(cols-1-col if backs else col)*DX
            y = top+row*DY
            i = back if backs else pdf.image(deck.out/'cards'/f'{key}.png')
            refs.add(i)
            cmd.append(f'q {TW} 0 0 {TH} {x:.3f} {h-y-TH:.3f} cm /I{i} Do Q')
            svg.append(f'<rect x="{x:.3f}" y="{y:.3f}" width="{TW}" height="{TH}"/>')
            for u,dx in [(x,-1),(x+TW,1)]:
                for v,dy in [(y,-1),(y+TH,1)]:
                    lines.extend([(u+dx*.7,v,u+dx*2.6,v),(u,v+dy*.7,u,v+dy*2.6)])
        for a,b,c,d in lines:
            cmd.append(f'{a:.3f} {h-b:.3f} m {c:.3f} {h-d:.3f} l S')
        pdf.page(w,h,cmd,refs)
        if not backs and (start == 0 or start+count > len(CARDS)):
            tail = '-last' if start else ''
            (deck.out/f'cut{suffix}{tail}.svg').write_text('\n'.join(svg+['</g></svg>']))
    name = 'backs' if backs else 'print-sheets'
    pdf.write(deck.out/f'{name}{suffix}.pdf')


def build(deck):
    for suffix in FORMATS:
        for backs in (False,True):
            sheet(deck, suffix, backs)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--deck', required=True)
    build(Deck(parser.parse_args().deck))
