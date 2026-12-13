# Make one card

Use when a brief is pending, or when a proof needs a targeted repair.

**Hard rules** Read STYLE_BIBLE.md and the deck record first. Original figures only. One candidate per try, four tries total per ID across chats. Count edits too. Never ask for a card face, border, indices, type or mirrored art. Keep rejects out of figures and out of approved references.

1. Read the last LOG.md row for this ID. Attach the workshop photo and up to two accepted examples of the same kind as style references if the chat supports images. For aces prefer an example of the same suit to avoid borrowing the wrong silhouette. Show locked/frame.png for clearance only, or locked/runic/frame.png for the runic design. Start with the photo alone if necessary.
2. Substitute the theme, brief and one composition instruction below. Record the actual prompt or its template and substitutions next to the deck.

> Draw one original [theme] illustration. [brief]. Crisp black pen engraving on pure white, varied contour weight, shadows only from spaced hatch lines, continuous over-under Celtic ribbon, clear white channels. [composition]. No scenery, grey fills, gradients, modern objects, lettering, signature, watermark, frame, suits in corners or reflected copy.

- Court or Joker — one waist-up adult facing us, full hair and prop tips in view, broad torso cut straight at bottom. Leave upper right empty for pips (upper left for Joker). One natural hand with four distinct fingers and opposing thumb, other hand concealed. Use the bible's costume.
- Ace — one tall upright giant [suit], all tips visible, double outline, [emblem and heads from the brief or section 5]. Red suits use flat #B3262E with white knots and black outline. Black suits use black ink on white.

3. Save the candidate outside figures, for instance as candidate.png beside README.md. Run `python3 tools/compose.py --deck NAME --card QS --candidate candidate.png` with the actual name and ID. This leaves approved files untouched. Inspect the original and out/NAME/review/QS-proof.png at 100% and at print size. Apply **all six** checks in section 8.
   - [ ] Only allowed inks, hatching stays open.
   - [ ] Correct person and prop or suit, emblem and heads.
   - [ ] Aligned eyes. Count each visible hand and account for any fingers hidden by a grip.
   - [ ] Follow ribbons through crossings. Reject fused spaghetti.
   - [ ] Crown, seam and pip clearance work after rotation. Ace tips clear the rails.
   - [ ] No text, watermark or generated border.
4. Log every attempt immediately as `deck | ID | try | verdict | observation and fix`. Update tries in deck.json even on a miss. Store prompts in prompts.json under the ID, then ID-2, ID-3 or ID-4. For a miss keep the brief and say exactly what to change. Prefer a local edit. At four failures mark parked and stop. A recurring fault on three cards becomes a bible note.
5. Save a passed original as figures/ID.png, set status accepted and tries in deck.json. Run `python3 tools/compose.py --deck NAME --card QS` with its ID. Reopen any collision. For JOKER check both JOKER1.png and JOKER2.png. Only approved proofs become future references.
