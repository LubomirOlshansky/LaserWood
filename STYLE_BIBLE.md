# Style bible

These rules draw on the workshop’s [printed Celtic deck](refs/source/workshop-sheet-photo.jpg) and the LaserWoodUA shop’s
Norse and Celtic laser-engraved woodwork. Every card in every deck follows these rules unless a
deck's `deck.json` overrides one on purpose.

## 1. Card and print

- Poker size 2.5 × 3.5 in (63.5 × 88.9 mm), 750 × 1050 px at 300 dpi, plus 3 mm bleed for print.
- White card stock. Two inks only: **black** (all line art) and **deep red** `#B3262E`
  (hearts and diamonds pips, red indices, red fills on red aces, the JOKER word).
- Everything must also work as **one-colour line art** for the laser: no gradients, no soft
  shading, no grey washes. Tone comes from hatching and line weight only.

## 2. Frame

- A thin **double-line rectangle** (outer 1.6 px, inner 0.8 px, 6 px apart) inset ~9 % from
  the card edge.
- **Knotwork bands in two diagonal corners only**: an L-shaped interlace band running along
  the top-left corner (down the left side and along the top, about 40 % of each side), and the
  same band rotated 180° at the bottom-right. The other two corners stay plain.
- Small single-knot accents (a little triquetra or loop) at the free ends of each band.
- Use the [saved frame and matching back](locked/README.md). The runic pair replaces the Celtic bands and sun with runes and longships. Never generate a frame.

## 3. Indices

- **Top-right outside the frame** and, rotated 180°,
  **bottom-left**. Rank letter above, small suit pip below.
- Rank font: an old-style serif with slight flare (like a book face), caps: `A K Q J 10…2`.
- Colour: red for ♥ ♦, black for ♠ ♣.
- Joker: the word **JOKER** set vertically in red serif caps, rotated 180° on the other side.

## 4. Court cards (J, Q, K) and Joker

- **Double-ended**: a top half and the same half rotated 180°, meeting at a faint thin
  horizontal line across the middle. Draw only the top portrait. Duplicate and rotate it in the editor.
- Half-length figure, facing the viewer, head near the top inside the frame, body cut at the
  waist by the centre line. Hands and held objects may overlap the frame line slightly.
- Courts have one large and one small matching pip at upper right inside the frame. The Joker has one black spade at upper left. Rotate these with the portrait.
- **Engraving / pen-and-ink style**: crisp black outlines, fine cross-hatching for shadow,
  dense ornament on clothing, white background. Think 19th-century book engraving crossed with
  Celtic manuscript art. Not cartoon, not anime, not painterly, not 3D.
- Clothing: fur-trimmed cloaks, tunics with **interlace bands** down the centre and on the
  cuffs, **round brooches** (penannular) at the chest, belts with knot buckles.
- Faces: calm, noble, realistic proportions; men with long hair and braids, beards on kings;
  queens with long wavy hair and a simple circlet.
- **Attributes**: Jack = archer or young warrior (longbow, arrows, spear); Queen = drinking
  horn, distaff, shield-maiden items; King = axe, sword, horn, sceptre; Joker = jester hood with
  bells, carved staff with a beast head, a round sun-disc / compass emblem at the chest.
- Hands: five fingers, clearly drawn. Weapons and horns read clearly at card size.

## 5. Aces

- One **giant suit shape** filling most of the frame, outlined with a thick + thin double line.
- Inside: dense **Celtic knotwork**, and one central round emblem (a compass/sun wheel in ♠ and
  ♥, a square knot in ♦, three triskele roundels in the three lobes of ♣).
- Two **serpent or dragon heads** in interlace grow from the shape's top shoulders (and for ♦,
  from all four points).
- ♥ and ♦ are filled red with the knotwork in white lines; ♠ and ♣ are black line art on white.
- Draw only the ornamental shape on white. Centre it once and add the indices in the editor.

## 6. Number cards 2–10

- Use [saved pips](locked/pips/) in the [standard layouts](skills/assemble-card/SKILL.md).
  Keep the same frame and indices as the courts.

## 7. Do not

- No text, letters or numbers inside generated drawings. Use [saved lettering](locked/type/) for indices.
- No colour other than black and the one red. No grey fills, no gradients, no paper texture.
- No extra or fused fingers, no crossed eyes, no melted ornaments.
- No modern objects, no fantasy armour plates, no horned helmets (historically wrong, looks cheap).
- No copying of existing commercial decks; original designs only.
- Nothing crosses the outer card edge.

## 8. The acceptance checklist (the gate)

1. Line art only, black on white (red only where the rules allow).
2. Matches the brief, including person and prop or suit, emblem and heads.
3. Check eyes and fingers on portraits. On aces, check the heads for distorted features.
4. Ornament is real interlace (strands go over-under, no dead ends).
5. Portrait fits with head at top, waist at the centre and room for pips. All ace tips clear the frame.
6. No stray text, signature, watermark or frame drawn by the AI.

## 9. Details from the workshop sheet

Read the photograph after turning a card until its upper-right rank is upright. Ignore the warm cast, perspective and the faint outer cutting guides.

- The index sits in a break at the plain corner. The two hairlines stop short of the rank and pip. A tiny separate vertical braid sits just below the pip. The ornate L has a square step where it rejoins the thin rail. Keep its white channels open.
- The figures are large. The top of the hair can kiss the top rail and the broad cut at the waist must meet its rotation without a white stripe. Preserve clear paper beside the face. In the diamond row the interior diamond sits high on the viewer's right. Keep the little companion subordinate.
- Both printed Jokers repeat one portrait. A floating black spade sits opposite the staff. Use that single interior pip per half on the Joker, and red stacked letters outside.
- The ace is a tall silhouette with breathing room around its tips. The red field has white engraved paths and a dark keyline. The small heads project beyond the main silhouette. Keep the shape recognisable when reduced to a thumbnail.

## 10. Proofing after composition

A white source rectangle can erase the top braid even when the figure itself fits. Leave the first 127 px of the card clear of the half portrait. Keep the braid under the index below the last letter of JOKER. Check the half-turn at full size before approving the contact sheet.

Several original portraits include a fine solid baseline at the waist. Ask for a straight crop without a pen stroke across the bottom. Trim any solid bottom rule on the working copy before rotation and engraving. Check the folds for a broad dark band as well. If the hatching itself merges, request a local edit with more white space between lines and count the try.
