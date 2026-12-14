# Start a deck

**When to use** — The maker has a new theme or wants a separate edition.

**Hard rules** — Give it a fresh folder. Keep earlier decks intact. Use original art, black and deep red on white, one matching pair of [locked parts](../../locked/README.md) and one Joker drawing for both copies.

## Steps

1. Ask who the gift is for, what belongs on the lid and what should distinguish the four suits. Offer two visual directions if the maker is unsure. Agree on one sentence for the theme and choose classic braids or runes.
2. Create a folder such as decks/forest-tales/ with figures/, preview/ and finished/ inside. Add a short README.md for the cast and contents. Make four folders inside finished/ as needed — 1-Print, 2-Laser, 3-Cards-PNG and 4-Etsy-images. Start prompts.json as an empty object `{}`.
3. Use the [Celtic record](../../decks/celtic-court/deck.json) as a pattern for deck.json. Keep the palette. Replace the name with the folder name, write the theme and concept, and set design to classic or runic. Record agreed exceptions as in the [Norse record](../../decks/norse-sagas/deck.json). Leave engraving settings until a test.
4. Replace every brief. Start every entry in figures with status **pending** and tries **0**. Write one sentence that someone can check by eye. For example, “The queen wears a fern circlet and holds a pine cone on the viewer’s left.” Vary silhouette, clasp and prop. Give each ace its suit outline, emblem and head count.

| Suit | Jack | Queen | King | Ace |
| --- | --- | --- | --- | --- |
| Spades | JS | QS | KS | AS |
| Hearts | JH | QH | KH | AH |
| Diamonds | JD | QD | KD | AD |
| Clubs | JC | QC | KC | AC |

Add **JOKER** as the seventeenth ID. Leave space to its upper left for the spade.

## Gate

Confirm 12 distinct courts, four aces and one Joker with the maker. Check that no old approvals or prompts slipped in. Use [make-figure](../make-figure/SKILL.md) and [assemble-card](../assemble-card/SKILL.md) for one court and one ace. Extend the deck only after the maker approves both proofs together.

**Log** — Start a deck section in [LOG.md](../../LOG.md). Record the audience, theme, frame and back, lid, exceptions and first two IDs. Add the maker’s decision after showing both proofs.
