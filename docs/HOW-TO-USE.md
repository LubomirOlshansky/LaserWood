# Deck Studio for Vladik

[Українською](HOW-TO-USE.uk.md) · [Celtic Court](../decks/celtic-court/preview/contact-sheet.png) · [Norse Sagas](../decks/norse-sagas/preview/contact-sheet.png)

Open either picture to see all 54 cards. For printing or engraving, build the deck on your computer first. You only need AI when you want new drawings.

## Where to look

- `decks/` holds the originals. Each deck has 17 pictures in `figures/`, a list of what to draw and what passed in `deck.json`, the exact requests in `prompts.json` and sample cards in `preview/`.
- `LOG.md` records each try. `STYLE_BIBLE.md` and the [workshop photo](../refs/source/vladik-sheet-photo.jpg) show what a good card looks like. Keep these and your decks backed up.
- `tools/` makes the cards from the pictures. `locked/` contains the shared designs. `skills/` has step-by-step recipes for the AI.
- `out/` holds the results. A rebuild replaces them. Save your own changes elsewhere.

## Set up once

Download and install Python 3.10 or newer from [python.org](https://www.python.org/downloads/). On Windows enable “Add Python to PATH” if offered. Unzip the whole project. Open the folder containing `README.md`, `tools` and `decks` in Terminal. On Windows right-click the folder and choose **Open in Terminal**. On a Mac type `cd ` with a space, drag the folder into Terminal and press Return.

## Five commands

Copy one line at a time and press Enter. On Windows replace `python3` with `py` throughout. Line 1 needs internet. If installation is blocked by a managed Python installation, use the [isolated setup](../README.md#isolated-setup) first.

```sh
python3 -m pip install "Pillow>=10" numpy
python3 tools/build.py --deck norse-sagas --check
python3 tools/compose.py --deck norse-sagas --card QS
python3 tools/build.py --deck norse-sagas
python3 tools/vectorize.py --deck norse-sagas --threshold 135
```

1. Install the two picture tools once.
2. Check the queue. “Outstanding: none” means the 17 approved pictures are in place. If you see letters, finish those pictures first.
3. See one card. `QS` is the queen of spades. Open `out/norse-sagas/cards/QS.png`. For `JOKER` look for `JOKER1.png` and `JOKER2.png`.
4. Make everything, including the normal engraving files. For the other deck change `norse-sagas` to `celtic-court` in any line.
5. Optional. Try lighter engraving if fine lines fill in. This replaces the engraving files. Line 4 restores the saved setting. To keep the lighter version ask the AI to set `laser_threshold` to 135 in the deck file.

## Make a deck with an AI

**Codex or Claude with the folder open** can save the files for you. Give it this request, changing the name and theme.

> Read AGENTS.md and the studio guides. Follow skills/new-deck for a fresh deck called forest-tales about woodland legends. Keep all earlier decks. Use the classic frame. Write 17 short briefs, then use skills/make-card for one court and one ace. Show me the proofs before continuing. Record each try, stop after four misses per picture and never publish or operate equipment.

**ChatGPT, Gemini or another free chat** can work one picture at a time. Use a chat with image generation available. A text-only chat can write the request for a separate image tool.

1. Attach the starter pack below. Ask for a fresh `deck.json` with 17 pending entries and zero tries. Create `decks/forest-tales/figures/`. Save the new file beside that folder, using plain text with the exact filename. Use the new name in line 2.
2. Paste the [starter message](WORKFLOW.md#starter-for-a-free-chat-paste-with-one-brief-and-the-references) with one brief, its next try and last log row. J, Q, K and A mean jack, queen, king and ace. S, H, D and C mean spades, hearts, diamonds and clubs. One Loki or jester picture serves both Jokers. The computer makes all number cards, lettering, frames and rotations.
3. Download the PNG as `candidate.png` beside README. For an unapproved queen, use line 3 with the new deck name and add ` --candidate candidate.png` at the end. Open `out/forest-tales/review/QS-proof.png`. Check the original and the card at full size. Check inks, subject, eyes and fingers, woven crossings, fit and absence of stray writing. Start with a court and an ace. Compare both at actual size.
4. Ask the chat for the updated files and one log row. Append that row to LOG.md. Keep each prompt in prompts.json, first as `QS`, next as `QS-2`, and so on. Save the updated deck.json after every try, including edits. For a pass, copy the original PNG into `figures/QS.png`, mark it `accepted` and run line 3 normally. Keep misses outside figures. Explain one problem to fix next time. After four misses mark that picture `parked` and stop. A new chat continues the count.
5. Resume with the next pending picture. When line 2 reports none outstanding, run line 4. Check the [workflow](WORKFLOW.md) if a file is missing.

**Starter pack** — attach [style](../STYLE_BIBLE.md), [workflow](WORKFLOW.md), [new-deck](../skills/new-deck/SKILL.md), [make-card](../skills/make-card/SKILL.md), the workshop photo, [frame](../locked/frame.png), [example deck file](../decks/celtic-court/deck.json) and an approved [court](../decks/celtic-court/preview/KS.png) or [ace](../decks/celtic-court/preview/AS.png). When resuming, include your current deck file, prompts and relevant log rows. If uploads are limited, paste the text and attach the pictures.

## Print and cut

In `out/norse-sagas/`, use `contact-sheet.png` for checking and `fan.png` for planning a photo. Print the PDFs on white card stock. Each PNG is 750 × 1050 pixels at 300 dpi.

| Paper | Fronts | Backs | Front-side cutting guide |
| --- | --- | --- | --- |
| A4, 9 sheets | print-sheets.pdf | backs.pdf | cut.svg |
| A3, 4 sheets | print-sheets-A3.pdf | backs-A3.pdf | cut-A3.svg for 1–3, cut-A3-last.svg for 4 |

Print front page 1 and matching back page 1 on opposite sides, portrait, **actual size / 100%**, flip on the long edge. Disable “fit”. The backs already reverse columns. Measure between trim marks for **63.5 × 88.9 mm**. The extra 3 mm of white on each side gets trimmed. Check against light, correct any offset and use larger stock if marks are clipped. Pair the remaining pages by number.

For hand cutting follow short crop marks, keeping guides for the last cuts. In a plotter preview import the correct guide in mm, align all four crosses and disable the black registration group. Only red rectangles are trim lines. Confirm any special registration marks with the maker. Count 13 cards per suit plus two Jokers, check backs and shuffle. Measure the stack before sizing the box.

## Engrave

Use `laser/AS.svg` for the spade or `box-lid.svg` for the larger lid design. There are 17 masks. Black, including the former red areas, is for **filled engraving only**. White stays clear. Never cut these paths. Measure the lid, lock proportions and check the width in mm and even-odd fill in preview. Compare eyes, hatching and knot openings with the original. Have the maker check the material and test an offcut before a lid. Record the result in LOG.md. Only the maker runs equipment or publishes listings.

