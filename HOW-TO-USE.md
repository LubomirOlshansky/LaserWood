# Deck Studio for Vladik

[Українською](HOW-TO-USE.uk.md) · See all 54 cards in [Celtic Court](decks/celtic-court/preview/contact-sheet.png) or [Norse Sagas](decks/norse-sagas/preview/contact-sheet.png).

**Want to print or engrave today?** Open [Celtic Court’s finished files](decks/celtic-court/finished/) or [Norse Sagas’ finished files](decks/norse-sagas/finished/). Both sets are ready for a test. You can use them without AI.

## What’s in the folder

| Where | What you’ll find |
| --- | --- |
| [decks/](decks/) | A folder per deck. Its README lists the cast and finished files. |
| Inside each deck | `figures/` holds approved drawings, `preview/` holds card proofs and `finished/` holds the files for use. |
| `deck.json` and `prompts.json` | Each card’s brief, status and try count in the first file, exact requests to the AI in the second. |
| [locked/](locked/README.md) and [refs/](refs/approved/README.md) | Frames, backs, lettering and suit symbols to copy, plus examples to compare. |
| [STYLE_BIBLE.md](STYLE_BIBLE.md), [WORKFLOW.md](WORKFLOW.md) and [skills/](skills/) | The look of the cards, the order of work and a recipe for each job. |
| [LOG.md](LOG.md) | What passed, what went wrong and where to start next time. |

## Which finished file to open

Look in `decks/<deck>/finished/`. Replace `<deck>` with the folder name, for example `celtic-court`.

- **1-Print** · For A4, use `cards-A4.pdf` for faces, `backs-A4.pdf` for backs and `cut-lines-A4.svg` for cutting from the front. There are six cards per sheet, nine sheets in all. For A3, pair `cards-A3.pdf` with `backs-A3.pdf`. Use `cut-lines-A3.svg` for sheets 1–3 and `cut-lines-A3-last-sheet.svg` for the six cards on sheet 4.
- **2-Laser** · Choose one of 17 drawings by card name, such as `AS.svg` for the ace of spades. Use `BOX-LID.svg` for the lid. **Test the lid design on an offcut of the same material first.** Engrave the black fills only. Never cut these outlines.
- **3-Cards-PNG** · Each PNG is one complete face or the common back, `BACK.png`. The 54 faces include two copies of the same Joker. In `QS.png`, Q means queen and S means spades. J, K and A mean jack, king and ace. H, D and C mean hearts, diamonds and clubs.
- **4-Etsy-images** · Check the whole deck in `all-cards.png`. Use `fan-mockup.png` to plan how to fan the cards for a photo.

**First A4 sheet** · Check all 54 faces and the back. Print page 1 of each A4 PDF on opposite sides of one sheet of white card stock. Choose portrait, **actual size (100%)**, long-edge turn and turn off “fit to page”. Measure **63.5 × 88.9 mm** between trim marks. The extra 3 mm of white on each side will come off. Hold the sheet to the light. If the backs drift, correct the offset and repeat. If marks clip, use larger stock at the same scale. Check one cut sheet before doing the rest.

## Start a new deck with an AI that can open the folder

Open the whole Deck Studio folder in Claude Code, Claude desktop with folder access, or Codex. Say this first, exactly as in the [README](README.md).

> Read README and follow skills/.

Then give it your idea. For example, “Let’s make Forest Tales for a reader who loves woodland legends. I’d like an oak leaf on the lid. Show me two directions for the suits.”

1. [new-deck](skills/new-deck/SKILL.md) asks about the recipient, suits and lid. **You choose** classic braids and sun or runes and longships, then approve the 17 briefs. That’s 12 different jacks, queens and kings, four aces and one Joker used twice. The AI starts a fresh folder with all 17 marked `pending` at zero tries. Earlier decks stay intact.
2. [make-figure](skills/make-figure/SKILL.md) makes one waist-up portrait or one ace centre on white per try. It checks the drawing, tests the fit and records each result. Start with one court card and one ace, one at a time.
3. [assemble-card](skills/assemble-card/SKILL.md) puts the drawings into the saved frame in an editor. **Approve both proofs together at card size** before the AI continues. Once all 17 drawings pass, the set comes to 54 faces with 12 courts, four aces, 36 number cards and two identical Jokers. Review and approve the 9 × 6 grid in `preview/contact-sheet.png` and the matching back before printing.
4. [print-and-cut](skills/print-and-cut/SKILL.md) prepares matching sheets and guides. You check the first sheet and decide whether to run the rest.
5. [laser-engrave](skills/laser-engrave/SKILL.md) prepares the lid artwork to your measurements. You judge the scrap test.
6. [etsy-listing](skills/etsy-listing/SKILL.md) drafts the offer from the tested product. You choose the offer, check the facts and decide when to publish.

Only you operate machines, place orders, spend money or publish a listing.

## Make one drawing in a free chat without folder access

1. Open the [starter pack in WORKFLOW.md](WORKFLOW.md#starter-pack-for-a-free-chat). Paste the whole quoted message beginning “Help me make”. Fill in the theme, stage or card ID, brief, try number and last fix. For a new idea, start with [new-deck](skills/new-deck/SKILL.md) and attach the [example record](decks/celtic-court/deck.json). After choosing the cast, save the new records in your own deck folder with `figures/`, `preview/` and `finished/` inside.
2. Attach the [style bible](STYLE_BIBLE.md), the skill for this step, the [workshop photo](refs/source/vladik-sheet-photo.jpg), your [classic](locked/frame.png) or [runic](locked/runic/frame.png) frame and **two approved cards**. Start with the [Celtic king](decks/celtic-court/preview/KS.png) and [Norse ace](decks/norse-sagas/preview/AS.png). Switch to your own pair once approved. If uploads are limited, paste the text and attach the pictures.
3. For a drawing, paste the [make-figure prompt template](skills/make-figure/SKILL.md#prompt-template). Fill in one brief and the matching composition from just below it. On a retry specify one change. Leave the frame, letters, corner symbols and rotation for the editor. A text-only chat can fill out the prompt for an image tool. Bring the PNG back for review and count it once.
4. Save the PNG beside `deck.json`, for example `QS-2.png` for try 2. Keep it and its test layout outside `figures/` and `preview/`. Inspect the original at 100% and try it in the frame at printed size. If the chat cannot assemble it, use the steps below and send the proof back.

### Six checks for every try

1. Are the lines black on white, with deep red only where allowed? Can you see white between the hatch lines?
2. Do the person and object match the brief? For an ace, check the suit, emblem and number of heads.
3. Are the eyes aligned? Can you account for four fingers and a thumb? On an ace, inspect the little heads for distortion.
4. Can you follow each ribbon over and under without forks or dead ends?
5. Do the hair, object and suit symbols fit? Do the waists meet cleanly after rotation? Are all ace tips clear of the frame?
6. Is the original free of writing, signatures, watermarks and an AI-drawn frame?

- **All six pass** · Mark the drawing `accepted`. For the queen of spades, save the unframed original as `figures/QS.png` and the checked card as `preview/QS.png`.
- **A check failed** · Keep the drawing `pending` and name one fix. After four misses, mark it `parked` and stop.
- **A check is missing** · Log “awaiting proof”, keep the drawing `pending` and finish checking that same try before asking for another. Update its verdict in the log.

## Save before closing any chat

Ask for the changed files, images, log entry and next step. If the chat can’t write to your folder, save them yourself with the exact filenames.

- **After each image**, save the exact prompt in `prompts.json` under `QS`, then `QS-2`, `QS-3` or `QS-4`. Update the status and try count in `deck.json`. Append the deck, card, try, verdict, observation and fix to [LOG.md](LOG.md).
- **At the end of the session**, record your decisions, proof locations, any tests still needed and the next step in the log. Link newly approved proofs in [refs/approved/README.md](refs/approved/README.md). Keep exceptions for this deck in `deck.json`. If the same fault appears on three cards, add the lesson to [STYLE_BIBLE.md](STYLE_BIBLE.md).

**Next chat** · Reopen the folder and use the first sentence above. In a free chat, resend the starter pack with your current deck record, relevant prompts, latest log rows and any drawing to edit. Here’s an example of where to pick up.

> Continue Forest Tales. I approved KS and AS together. QS failed try 2 because the thumb merged with the fingers. Check the records, then edit only the grip on try 3.

If counts disagree, match the prompts to the log before drawing. Finish any outstanding proof first, then take the first pending card in deck order.

## Assemble a card by hand in Photopea or Canva

Use [assemble-card](skills/assemble-card/SKILL.md) for exact positions and a [finished card](decks/celtic-court/finished/3-Cards-PNG/) of the same rank for comparison. Work on copies.

1. **Layers** · Make a white 750 × 1050 px page at 300 dpi. Stretch the matching frame edge to edge and lock it. Add centre guides at 375 px across and 525 px down. Keep the drawing, letters and suit symbols on separate layers.
2. **Corner index** · Above the small [suit symbol](locked/pips/), place the [rank](locked/type/) outside the frame at top right. In Photopea, invert the white letter and remove the white background before colouring it. Use black for ♠ ♣ and deep red #B3262E for ♥ ♦. Bring transparent letters into Canva if needed.
3. **Court** · Trim excess white and any solid waist line. Fit the portrait proportionally inside 530 × 398 px, centred with the waist on the middle guide. Keep the top 127 px clear of the portrait. Inside the frame at upper right add a large matching suit symbol and a small companion.
4. **Joker** · Stack red JOKER letters down the corner in place of the index. Move the little braid below the R. Inside the frame use just one black spade at upper left, opposite the staff.
5. **Lower half** · For courts and Jokers, copy the entire top half including frame, index and symbols. **Rotate 180°** and place it below the guide. A mirror flip reverses the letters. Leave only a faint line at the waist. Export the same Joker as `JOKER1.png` and `JOKER2.png`.
6. **Aces and numbers** · Rotate a copy of the index around the page centre to bottom left. Centre one upright ace inside 530 × 790 px. For 2–10, reuse the matching deck’s PNGs or follow the [pip positions](skills/assemble-card/SKILL.md#number-cards). Turn only the symbols below the middle.

Save an editable copy. Reopen the exported PNG at 100% and at card size. Turn it both ways and check the corners, braids, shading and join.

## From the first proof to the shop

**[Print and cut](skills/print-and-cut/SKILL.md)** · Once the first sheet passes, match pages by number. Cut by the short crop marks or align all four crosses on the plotter, disable the black marks and cut only the red rectangles. Count 13 cards per suit and two Jokers. Fan both ways, check the backs and shuffle. Measure the stack before sizing the box.

**[Engrave the lid](skills/laser-engrave/SKILL.md)** · Measure the usable area, lock proportions and set the width in millimetres. Check the filled preview against the original. If the hatching or knot openings close up on scrap, revise the mask and test again. Record the material, size and result before engraving the lid.

**[Prepare the Etsy listing](skills/etsy-listing/SKILL.md)** · Choose cards alone, a boxed set or a download. Use your own photos of the physical offer and label mockups. For a download, list the files and say no parcel ships. Check the price and contents, explain the AI’s role and your work, and name any production partner. Keep the draft separate from customer files.

## When something goes wrong

- **Too many tries** · Every generated edit counts across chats. Moving a layer costs no try. After four misses on one card, mark it `parked` and stop trying it. Review the brief before returning to it. The deck stays incomplete while any card is parked.
- **Style drift** · Put the latest approved card of the same kind beside the workshop photo. Compare line weight, white space and fit. Use the same suit for an ace if possible.
- **Wrong fingers** · Ask for one local edit. “Keep the face and clothing. Change only the grip to four separate curled fingers and one opposing thumb. Hide the other hand.”
- **Chat too long** · Save the files and one sentence about what comes next. Start a fresh chat with that sentence and the records. Keep the try count.
