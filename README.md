# Deck Studio

Consistent AI-made playing-card decks for **LaserWoodUA**, a Ukrainian maker of laser-engraved
wooden boxes and leather notebooks in a Norse and Celtic style. The point is to get a whole deck
out of AI **without 20–30 tries per card** and **without re-explaining frames and colours** in
every chat.

## The idea in one line

**Code draws everything that repeats. AI draws only what is new. Files remember everything.**

| Part of a card | Made by | Why |
| --- | --- | --- |
| Card size, frame, knotwork border, corner indices | code (`tools/`) | identical on every card, zero tries |
| Number cards 2–10 (pip layout) | code | standard layouts, only the pip art differs |
| Double-ended court cards (mirror) | code | AI draws the top half once, code mirrors it |
| Court figures (J, Q, K × 4), 4 ace centres, Joker | AI (Codex Astra 6.3 image generation) | the only creative part, 17 images per deck |
| Print sheets with cut marks, laser SVGs | code | ready for the printer, plotter and laser |

So a deck is **17 AI images**, not 54. Each one is checked against a fixed checklist before it
is accepted.

## Folder layout

```
STYLE_BIBLE.md            the design rules every card follows (read this first)
decks/<deck>/deck.json    one deck: theme, palette, the 17 figure briefs, status per card
decks/<deck>/figures/     accepted AI figures (top halves, transparent PNG)
decks/<deck>/cards/       finished cards, 750×1050 px at 300 dpi (2.5×3.5 in)
locked/                   approved master frame, card back, suit pips, index font
refs/approved/            accepted cards: the style reference for every new one
refs/rejected/            a few bad results, with why, so the AI sees what to avoid
skills/make-card/SKILL.md the recipe: prompt template, checklist, how to log
tools/                    scripts: frame, pips, compose, mirror, sheets, vectorize
LOG.md                    one line per AI image: card, tries, verdict, what fixed it
out/                      build output (gitignored): print PDFs, laser SVGs, previews
```

## The loop (one gate)

1. **Brief.** Pick the next card in `deck.json`. The skill builds the prompt from the style
   bible, the deck theme and that card's brief.
2. **Generate 2–4 versions** of the top half only, with the master frame and 2 accepted cards
   attached as references.
3. **Gate: checklist.** Line art only; palette correct; face and hands clean (count fingers);
   ornaments match the bible; nothing crosses the frame; no stray text or letters.
   Fail means: name exactly what is wrong, fix the prompt, try again. Max 6 tries, then the
   card is parked with a note.
4. **Fix by editing** small flaws (inpaint or vector clean-up) instead of regenerating.
5. **Compose** with `tools/compose.py`: frame + figure + mirror + indices.
6. **Log** the line in `LOG.md`. A mistake seen three times becomes a rule in the style bible.

## Outputs

- `out/<deck>/cards/*.png`: every card at 300 dpi.
- `out/<deck>/print-sheets.pdf`: A4/A3 sheets with crop and registration marks for the cutter.
- `out/<deck>/laser/*.svg`: clean single-colour vectors (potrace) of the figures and aces,
  for engraving.
- `out/<deck>/box-lid.svg`: an engraving for a matching wooden deck box, in the shop's style.
- `out/<deck>/contact-sheet.png`: the whole deck on one image, for Etsy and for review.

## Decks in this repo

| Deck | Theme | State |
| --- | --- | --- |
| `celtic-court` | Celtic court: knotwork frames, warriors, queens, a jester. Continues the existing deck style | planned |
| `norse-sagas` | Norse sagas: Odin, Freya, Thor as kings and queens, Loki as the Joker, runes and Yggdrasil in the aces. Matches the shop's best sellers | planned |

## How to run it

The work is done by **OpenAI Codex with GPT-6.3 Astra** (code and image generation), steered
by the files above. Any AI that can read this folder can continue: Claude Code, Codex, or a
chat with the style bible and skill pasted in.

```sh
python3 tools/build.py --deck=celtic-court      # frame, pips, compose, sheets, previews
python3 tools/vectorize.py --deck=celtic-court  # laser SVGs
```

## Rules

- Original art only. Designs are inspired by Celtic and Norse tradition, never copied from
  existing commercial decks.
- No real people's likeness.
- Every accepted image is logged; nothing enters `refs/approved/` without passing the gate.
