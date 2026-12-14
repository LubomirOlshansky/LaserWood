# Make one figure or ace

**When to use** — One pending ID needs a first drawing or a specific repair.

**Hard rules** — One original per try. Generate only a portrait half or one ace centre. Every generated edit counts. Four tries per ID across chats. Keep candidates outside figures/ and preview/.

## Steps

1. Read the brief and tries in deck.json, previous prompts and the last [log](../../LOG.md) row for this ID. Skip parked IDs. Open the [sheet](../../refs/source/workshop-sheet-photo.jpg), the chosen frame and one recent approved example. For aces prefer the same suit. Use them for line weight and clearance only.
2. Fill in the prompt below, choosing one composition. Apply the deck’s exceptions. If the chat cannot draw, give the maker the filled prompt for an image tool. Count the attempt when an image comes back.
3. Save the candidate beside deck.json with its ID and try number. Inspect at full size, then use a temporary [card layout](../assemble-card/SKILL.md) at actual size to check fit. Keep that proof separate until the drawing passes.

## Prompt template

> Draw one original [theme] illustration. [Brief]. Crisp black pen engraving on pure white, varied contours, shadows from spaced hatch lines, continuous over-under ribbons with clear white channels. [Composition]. [Specific correction on a retry]. No scenery, grey washes, gradients, lettering, signature, watermark, frame, corner pips or rotated copy.

- **Court or Joker** — One calm, realistic adult facing us. Show all hair and prop tips, woven cuffs and clasp, one clear grip with four fingers and opposing thumb, other hand hidden. Cut the broad torso straight at the waist without a baseline. Keep the upper right empty. For the Joker put the staff on the right and leave the upper left empty instead.
- **Ace** — One complete, tall upright [suit] with a double outline, [emblem] and [projecting heads]. Keep all tips visible. For hearts and diamonds use flat #B3262E with white knots and a black outline. For spades and clubs use black on white.

## Six checks from [section 8](../../STYLE_BIBLE.md#8-the-acceptance-checklist-the-gate)

1. Are the inks correct and the hatch gaps open?
2. Do the person and prop or the suit, emblem and heads match the brief?
3. Are eyes aligned and fingers accounted for, including the thumb? On an ace inspect the little heads.
4. Can you follow the ribbons over and under without forks or dead ends?
5. Do hair, prop, pips and rotated waist fit without collisions or a dark seam? Are ace tips clear?
6. Is the drawing free of lettering, signature, watermark and frame?

## Log and decide

Save the exact prompt in prompts.json under the ID, then ID-2, ID-3 or ID-4. Update tries in deck.json and append **deck | ID | try | verdict | observation and fix** to LOG.md immediately. If a check is missing, keep the status pending and log “awaiting proof”. Review that same try and update its verdict before generating again.

- **All six pass** — Mark **accepted**, save the original as figures/ID.png and make the framed proof. Only approved proofs become references.
- **Miss** — Keep **pending**. Name the failed check and change only that part. For example, “Keep the tree, round the pointed top into a third club lobe.” See [Norse AC](../../decks/norse-sagas/prompts.json). At four misses mark **parked** and move on. Show the maker the unresolved brief before revisiting it.
- **Later proof fails** — Fix layout without spending a try. For a drawing fault, set aside the superseded art and proof, reopen as pending and keep the count. If all four tries are spent, park it. Add a lesson to the style bible if the same fault appears on three cards.
