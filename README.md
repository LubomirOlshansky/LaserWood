# Deck Studio

Vladik's LaserWoodUA workshop can build a poker deck and matching engraving from 17 original illustrations. Code draws the repeated parts. The brief, attempts and accepted artwork travel with the project across chats.

## Rebuild Celtic Court

Run from the repository root with Python 3.10 or later, Pillow 10 or later and NumPy. No model, network, tracing service or system font is needed to rebuild.

```sh
python3 -m pip install Pillow numpy
python3 tools/build.py --deck=celtic-court --check
python3 tools/build.py --deck=celtic-court
python3 -m unittest discover -s tests
```

The first command after installation reports pending or missing sources. The full build waits for all 17 approvals, then regenerates the masters, cards, sheets, vectors, mockup and seven preview files. [See the whole deck](decks/celtic-court/preview/contact-sheet.png).

| Location | What to use |
| --- | --- |
| [STYLE_BIBLE.md](STYLE_BIBLE.md) and [sheet](refs/source/vladik-sheet-photo.jpg) | Visual contract and acceptance checklist |
| [Workflow](docs/WORKFLOW.md) and [research](docs/research.md) | Free-chat starter, handoff, shop and product notes |
| skills/ | Recipes for new-deck, make-card, print-and-cut, vectorize-for-laser and etsy-listing |
| decks/celtic-court/ | deck.json, prompts.json, white-ground PNG originals in figures/ and passed examples in preview/ |
| [LOG.md](LOG.md) | One decision per generated candidate, four tries maximum per ID |
| locked/ | Frame and back masters, suit contours and serif index masks |
| out/celtic-court/cards/ | 52 faces plus JOKER1 and JOKER2, 750 × 1050 at 300 dpi |
| out/celtic-court/ | contact-sheet.png, fan.png mockup, back.png, print-sheets.pdf, backs.pdf and cut.svg for A4, plus -A3 variants and cut-A3-last.svg |
| out/celtic-court/laser/ | 17 one-colour filled SVG masks. The matching spade lid is one level up in box-lid.svg |

The PDFs place trim-size faces on white paper with 3 mm of white bleed per side and vector marks. Print at actual size. Pair fronts and backs by page number, long-edge duplex. Check a physical proof and test the engraving on scrap. The SVGs trace pixel boundaries and include fine details. Never use the engraving paths as cut lines.

## Make a change

- For one proof use `python3 tools/compose.py --deck celtic-court --card QS`. For engraving alone use `python3 tools/vectorize.py --deck celtic-court`.
- Read the [make-card skill](skills/make-card/SKILL.md) before replacing any artwork. Use original designs and fictional faces. Log every attempt. Leave the photograph and accepted originals intact.
- To start Norse Sagas or another theme follow [new-deck](skills/new-deck/SKILL.md). Keep machine outputs under ignored out/ and the portable source files under decks/.
