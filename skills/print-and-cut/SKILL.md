# Print and cut

Use when 54 faces are accepted and a physical proof or a run is due.

**Hard rules** White stock, 300 dpi, actual size, no fit-to-page. Each 63.5 × 88.9 mm trim has 3 mm white bleed on each side. Keep sheet marks off the finished cards.

1. Run `python3 tools/build.py --deck celtic-court`. Choose print-sheets.pdf (A4) or print-sheets-A3.pdf. Match backs.pdf or backs-A3.pdf. Pages are portrait. Pair front page n with back page n, flipping on the long edge. The back positions already reverse columns.
2. Print one pair first. Measure across the trim marks and check both faces against a light. Correct printer offsets before running the rest. If the printer clips marks use larger stock without scaling.
3. Align the matching cut.svg or cut-A3.svg in mm to the four cross centres using the plotter software. These are generic targets. Add vendor registration marks if needed. For the partial A3 sheet use cut-A3-last.svg. Disable the black registration group before cutting. For hand trimming follow the short crop lines, preserving alignment until the last cuts.

**Check** Count thirteen ranks in each suit and two Jokers. Fan both ways, check edge uniformity, opacity, corner readability and back registration. Measure stack thickness before making a box.
