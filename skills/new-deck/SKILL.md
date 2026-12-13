# Start a deck

Use when a new theme or a new edition needs its own source of truth.

**Hard rules** Give it a fresh lowercase hyphenated name. Never overwrite a previous deck or copy its verdicts. Keep 17 briefs, two inks and one shared Joker. Document any deliberate style exception.

1. Decide who receives the box, which motif belongs on the lid and how the four houses differ. Choose a hair silhouette, prop and brooch for each court. Read the reference and section 5 for ace emblems.
2. Create decks/NAME/figures and copy just the structure of decks/celtic-court/deck.json. Set name, theme, palette and figures. Use rank then suit, J Q K A times S H D C, and JOKER. Each entry needs brief, status pending and tries 0. Write one visually testable sentence per brief. Omit design for the classic masters or set it to "runic" for the runic frame and longship back. Start a fresh prompts.json with an empty JSON object. Preserve the palette or update the studio masters deliberately.
3. Start a LOG.md section, run the check below and run make-card for one court and one ace. Compare at print size before extending the series. Resume pending IDs in file order.

**Check** Run `python3 tools/build.py --deck NAME --check`. Expect 17 distinct IDs, no missing briefs and an accurate pending list. A full build requires all 17 acceptances.
