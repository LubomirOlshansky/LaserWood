# One card at a time

Use skills/new-deck once. The folder survives each chat. deck.json stores briefs, tries and status. LOG.md records every decision. The deck's prompts file records reusable wording. The source photograph and passed previews are visual memory. locked/ stores reproducible common parts. Never resume from out/ alone.

1. Read STYLE_BIBLE.md, the chosen deck and the last log entry for the ID. Run `python3 tools/build.py --deck celtic-court --check` for the queue.
2. Follow skills/make-card. Generate one candidate, inspect the six checks, log, then accept or correct the specific fault. Park after four misses. A chat reset does not reset tries. Return the image, prompt, log line and updated JSON entry together if the chat cannot write files.
3. Review the composed proof at 100% and at arm's length. Compare neighbours in preview/. Fix repeated layout problems once in tools. Record recurring generation faults in the bible.
4. Build from the repo root with `python3 tools/build.py --deck celtic-court`. Follow print-and-cut and vectorize-for-laser before making stock. Use etsy-listing for the photo plan and draft. Keep proofs separate from customer files.

## Starter for a free chat (paste with one brief and the references)

> Help me make one original engraving for LaserWoodUA. My deck is [theme]. My ID is [ID], next try [n] of four. Here is its brief [brief] and the last problem [log row]. Use the attached sheet and approved example for line weight and clothing only. Code supplies borders, ranks, pips and rotation. Generate one isolated illustration on white. No words or frame. Black ink, fine spaced hatching, real over-under Celtic bands, no grey washes. For a court show a calm, realistic adult from hair to a straight waist crop. Keep the upper right clear for pips, upper left on Joker. Show one anatomically clear grip. For an ace draw the entire upright double-outlined suit with the requested emblem and heads. Red aces have white knots on #B3262E. Check inks, brief, eyes and fingers, knot crossings, fit and absence of text. Name any failure precisely. Give me the PNG, exact prompt, updated status and one log row with ID, try, verdict and fix. Stop after this candidate.
