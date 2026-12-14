# One drawing at a time

Open the [style bible](STYLE_BIBLE.md), [workshop sheet](refs/source/workshop-sheet-photo.jpg) and the latest accepted example of the same kind. For a first drawing, compare the [Celtic king](decks/celtic-court/preview/KS.png) and [Norse ace](decks/norse-sagas/preview/AS.png).

## Where the work lives

| To find out… | Read or update… |
| --- | --- |
| What stays consistent across decks? | STYLE_BIBLE.md and the [locked parts](locked/README.md). Record deliberate exceptions in the individual deck. |
| Who comes next? | The deck’s deck.json holds the theme, briefs, status and tries. Match it to that deck’s latest rows in [LOG.md](LOG.md). |
| What changed on a retry? | prompts.json keeps each exact prompt. LOG.md records the verdict, reason, fix and next step. |
| What does a pass look like? | figures/ holds approved originals. Compare the framed proofs in preview/ and the [approved examples](refs/approved/README.md). |
| What can the maker use? | The deck README describes finished/. Keep candidates beside deck.json until reviewed. |

## Pick up the loop

1. **Idea and style.** For a fresh theme follow [new-deck](skills/new-deck/SKILL.md). Agree on a frame, back, lid motif and 17 briefs. For an existing deck, follow the last handoff. Finish any outstanding proof before making another drawing. Otherwise take the first pending ID in deck order. If counts disagree, reconcile prompts and log before another try. Never reset a count.
2. **Draw and check.** Follow [make-figure](skills/make-figure/SKILL.md) for one pending ID. Check section 8, including a temporary fit in the frame. Save the prompt, verdict and count. Retry one specific fault, park at four misses or move a pass into figures/.
3. **Assemble and compare.** Use [assemble-card](skills/assemble-card/SKILL.md). Show the maker one court and one ace at card size. Wait for the maker’s decision on the style before continuing in deck order. Fix placement in the editor. If the drawing needs work, reopen that ID and count the edit. A parked ID blocks completion.
4. **Proof the whole deck.** Require 17 accepted originals, 54 checked faces and one matching back. Review the contact sheet with the maker. [Print and cut](skills/print-and-cut/SKILL.md) one sheet first. After it passes, check the full stack before sizing a box.
5. **Finish.** For a lid, follow [laser-engrave](skills/laser-engrave/SKILL.md) and wait for the maker’s scrap test. [Draft the offer](skills/etsy-listing/SKILL.md) from the verified product. Leave publication to the maker.

**End every chat** by saving the files and appending a handoff to LOG.md. For example, “Forest Tales · QS rejected on try 2, thumb fused. Next, edit only the grip on try 3. KS and AS approved by the maker.” If the chat cannot write, return the changed records and images for the maker to save. Never claim a check that nobody performed.

## Starter pack for a free chat

[Two-page illustrated guide](docs/How-to-make-more-decks-with-AI.pdf)

Attach the style bible, the relevant skill, the workshop photo, the chosen frame and one approved court or ace. For a new deck include [an example record](decks/celtic-court/deck.json). To resume, send your own deck record, relevant prompts, latest log rows and any drawing to edit. If uploads are limited, paste the text and attach just the pictures.

> Help me make [theme] with the Deck Studio rules. Start at [stage or ID]. Read the attached files first. For a new idea, propose a cast of 17 and wait for my choice. For a drawing, use [brief], try [number] and [last fix]. Make one original portrait half or ace centre on white. Use references for style only. Leave the frame, lettering, pips and rotation to assembly. Apply all six checks, including fit. If you lack image editing, tell me what to check in Photopea and wait for the proof. Return the PNG if generated, exact prompt, updated records, one log row and the next step. Stop after one candidate. Park after four misses.

Save the PNG beside deck.json until it passes. Save the updated deck.json and prompts.json, then append the log row to LOG.md before switching chats. A text-only chat can prepare the prompt. Bring the resulting image back for review and count it once.
