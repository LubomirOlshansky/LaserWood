# Deck Studio

Vladik’s LaserWoodUA workshop can rebuild a poker deck and matching engraving from 17 original illustrations. Code draws every repeated part. You can rebuild either deck offline without an AI model, system font or tracing service.

**Start here** · [English workshop guide](docs/HOW-TO-USE.md) · [Інструкція українською](docs/HOW-TO-USE.uk.md) · [Marketing and four-week launch plan](docs/marketing.md)

| Deck | View all 54 cards | Source and examples | Frame and back |
| --- | --- | --- | --- |
| Celtic Court | [Contact sheet](decks/celtic-court/preview/contact-sheet.png) | [Briefs](decks/celtic-court/deck.json) · [Prompts](decks/celtic-court/prompts.json) · [Proofs](decks/celtic-court/preview/) | [Braids](locked/frame.png) · [Sun](locked/back.png) |
| Norse Sagas | [Contact sheet](decks/norse-sagas/preview/contact-sheet.png) | [Briefs](decks/norse-sagas/deck.json) · [Prompts](decks/norse-sagas/prompts.json) · [Proofs](decks/norse-sagas/preview/) | [Runes](locked/runic/frame.png) · [Longships](locked/runic/back.png) |

## Rebuild and test

From the folder containing this README, use Python 3.10 or later. On Windows use `py` in place of `python3`. The check lists outstanding originals. A full build needs all 17 approvals. Build both before running the tests.

```sh
python3 -m pip install "Pillow>=10" numpy
python3 tools/build.py --deck norse-sagas --check
python3 tools/build.py --deck norse-sagas
python3 tools/build.py --deck celtic-court
python3 -m unittest discover -s tests
```

### Isolated setup

If your system manages Python packages, create a local environment once with `python3 -m venv .venv` and activate it in each new terminal with `source .venv/bin/activate` on macOS or Linux. On Windows use `py -m venv .venv` then `.venv\Scripts\activate.bat` in Command Prompt. Run the lines above with `python` in the active environment.

## Results

Open `out/norse-sagas/` or `out/celtic-court/`. These folders are disposable. Keep the originals, deck records, prompts, previews and log with the project.

| File in the result folder | Use |
| --- | --- |
| cards/ and back.png | 52 faces, JOKER1 and JOKER2 plus the common reverse at 750 × 1050 px, 300 dpi |
| contact-sheet.png and fan.png | Review grid and photo mockup |
| print-sheets.pdf, backs.pdf, cut.svg | A4 fronts, long-edge backs and trim guide |
| print-sheets-A3.pdf, backs-A3.pdf, cut-A3.svg, cut-A3-last.svg | A3 equivalents with a separate guide for the last six cards |
| laser/ and box-lid.svg | 17 one-colour engraving masks and the matching spade lid |

Print at actual size with 3 mm white bleed per side. Check one physical pair and a scrap engraving with the maker. Never use filled engraving masks as cut paths.

## Keep working across chats

- Read the [workflow and free-chat starter](docs/WORKFLOW.md), [style bible](STYLE_BIBLE.md), [photograph](refs/source/vladik-sheet-photo.jpg) and [decision log](LOG.md). Start from [new-deck](skills/new-deck/SKILL.md) and [make-card](skills/make-card/SKILL.md). Only generate original figures and ace centres. Park after four misses.
- For an approved proof use `python3 tools/compose.py --deck celtic-court --card QS`. Add `--candidate candidate.png` to check an unapproved drawing in the result folder’s review/ subfolder.
- See [print and cut](skills/print-and-cut/SKILL.md), [engraving](skills/vectorize-for-laser/SKILL.md), [listing draft](skills/etsy-listing/SKILL.md), [product research](docs/research.md) and [shop snapshot](refs/web-pack.md). Leave publication and machine operation to the maker.
