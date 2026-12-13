"""Run with python3 -m unittest discover -s tests after building both decks."""
import json
import re
import unittest
import xml.etree.ElementTree as ET
import zlib

import numpy as np
from PIL import Image
from tools.numbers import layout
from tools.compose import blank
from tools.pips import mask
from tools.studio import CARDS, Deck, FIGURES, ROOT
from tools.vectorize import trace


class Proof(unittest.TestCase):
    name = 'celtic-court'
    design = 'classic'

    @classmethod
    def setUpClass(cls):
        cls.deck = Deck(cls.name)
        cls.out = cls.deck.out

    def test_gate(self):
        prompts = json.loads((self.deck.base/'prompts.json').read_text())
        log = (ROOT/'LOG.md').read_text()
        for key in FIGURES:
            row = self.deck.figures[key]
            self.assertEqual(row['status'], 'accepted')
            for n in range(1, row['tries']+1):
                self.assertIn(key if n == 1 else f'{key}-{n}', prompts)
                self.assertEqual(log.count(f'| {self.name} | {key} | {n} |'),1)
            with Image.open(self.deck.source(key)) as im:
                im.verify()

    def test_card_files(self):
        folder = self.out/'cards'
        self.assertEqual({p.stem for p in folder.glob('*.png')}, set(CARDS))
        self.assertEqual(len(CARDS),54)
        for key in CARDS:
            with self.subTest(key=key), Image.open(folder/f'{key}.png') as im:
                self.assertEqual(im.size, (750,1050))
                for dpi in im.info['dpi']:
                    self.assertAlmostEqual(dpi,300,places=1)
                rgb = np.asarray(im).astype('int16')
                red = (rgb[:,:,0]-rgb[:,:,1])>90
                self.assertEqual(bool(red.any()),key.startswith('JOKER') or key[-1] in 'HD')
                if key[0] in 'JQK':
                    np.testing.assert_array_equal(rgb,rgb[::-1,::-1])
        self.assertEqual(self.deck.design, self.design)
        self.assertEqual((self.out/'back.png').read_bytes(), (self.deck.masters/'back.png').read_bytes())
        with Image.open(self.out/'back.png') as im:
            rgb = np.asarray(im)
            np.testing.assert_array_equal(rgb,rgb[::-1,::-1])
        self.assertEqual((folder/'JOKER1.png').read_bytes(),(folder/'JOKER2.png').read_bytes())
        previews = list((self.deck.base/'preview').glob('*.png'))
        self.assertEqual(len(previews),7)
        for path in previews:
            src = self.out if path.name=='contact-sheet.png' else folder
            self.assertEqual(path.read_bytes(), (src/path.name).read_bytes())

    def test_clearance(self):
        for key in CARDS:
            with self.subTest(key=key), Image.open(self.out/'cards'/f'{key}.png') as im:
                # The portrait and interior pips cannot erase rails, indices or braids.
                empty = blank(self.deck,key)
                # Exclude the intentional two-row hairline at the rotation.
                for box in ((0,0,109,524),(665,0,750,524),(0,0,570,127),
                            (0,526,85,1050),(665,526,750,1050)):
                    self.assertEqual(im.crop(box).tobytes(), empty.crop(box).tobytes())
                if not key.startswith('JOKER'):
                    actual = np.asarray(im.crop((674,94,720,140)).convert('L'))
                    inside = np.asarray(mask(key[-1],46)) > 240
                    self.assertTrue((actual[inside] < 120).all())
                if key[0] in 'JQK':
                    # After the centre hairline, expect hatching, not a rule or a gap.
                    waist = np.asarray(im.convert('L'))[523,180:570]
                    coverage = (waist < 160).mean()
                    self.assertGreater(coverage, .08)
                    self.assertLess(coverage, .8)

    def test_pips(self):
        for n in range(2,11):
            self.assertEqual(len(set(layout(n))),n)
            for x,y in layout(n):
                self.assertIn((750-x,y),layout(n))

    def test_vectors(self):
        files = list((self.out/'laser').glob('*.svg'))
        self.assertEqual({p.stem for p in files},set(FIGURES))
        for path in files+[self.out/'box-lid.svg']:
            svg = ET.parse(path).getroot()
            self.assertTrue(svg.attrib['width'].endswith('mm'))
            self.assertEqual(len(svg),1)
            self.assertTrue(svg[0].tag.endswith('}path'))
            self.assertEqual(svg[0].get('fill-rule'),'evenodd')
            self.assertEqual(svg[0].get('fill'),'black')
            d = svg[0].get('d')
            self.assertGreater(d.count('M'),20)
            self.assertEqual(d.count('M'),d.count('Z'))
        mask = np.ones((8,8),bool)
        mask[2:6,2:6] = False
        self.assertEqual(len(list(trace(mask))),2)

    def test_print(self):
        for suffix,w,h,pages,slots in [('',210,297,9,6),('-A3',297,420,4,16)]:
            def positions(name):
                pdf = (self.out/f'{name}{suffix}.pdf').read_bytes()
                self.assertIn(f'/MediaBox [0 0 {w*72/25.4:.5f} {h*72/25.4:.5f}]'.encode(),pdf)
                result = []
                if name == 'backs':
                    with Image.open(self.deck.masters/'back.png') as back:
                        expected = back.tobytes()
                    self.assertEqual(pdf.count(b'/Subtype /Image '), 1)
                for m in re.finditer(rb'/Length (\d+) /Filter /FlateDecode >>\nstream\n',pdf):
                    data = zlib.decompress(pdf[m.end():m.end()+int(m[1])])
                    if not data.startswith(b'2.834'):
                        if name == 'backs':
                            self.assertEqual(data, expected)
                        continue
                    pos = re.findall(rb'q 63.5 0 0 88.9 ([\d.]+) ([\d.]+) cm',data)
                    self.assertEqual(data.count(b' l S'),8+8*len(pos))
                    result.append([(float(x),float(y)) for x,y in pos])
                self.assertEqual(len(result),pages)
                self.assertEqual(sum(map(len,result)),54)
                return result

            fronts, backs = positions('print-sheets'),positions('backs')
            for front,back in zip(fronts,backs):
                self.assertEqual(len(front),len(back))
                tail = '-last' if len(front)<slots else ''
                svg = ET.parse(self.out/f'cut{suffix}{tail}.svg').getroot()
                self.assertEqual(len(svg[1]),len(front))
                for (x,y),(u,v),rect in zip(front,back,svg[1]):
                    self.assertAlmostEqual(x+63.5+u,w)
                    self.assertEqual(y,v)
                    self.assertAlmostEqual(float(rect.get('x')),x)
                    self.assertAlmostEqual(float(rect.get('y')),h-y-88.9)
                    self.assertEqual((rect.get('width'),rect.get('height')),('63.5','88.9'))


class NorseProof(Proof):
    name = 'norse-sagas'
    design = 'runic'
