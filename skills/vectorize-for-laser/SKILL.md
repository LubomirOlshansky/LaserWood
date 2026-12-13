# Engrave the artwork

Use when a passed figure, ace or matching lid needs a single-ink engraving.

**Hard rules** Filled paths are engraving masks. Never send their outlines to a cut operation. Keep the source PNG unchanged. Measure the lid and check the material with the workshop before production.

1. Run `python3 tools/vectorize.py --deck celtic-court`. Open out/celtic-court/laser/AS.svg and box-lid.svg. Red translates to solid ink, white stays clear.
2. Set the measured width in mm with proportions locked. Check negative spaces and little islands at final scale in the machine preview. Use even-odd fill. Compare eyes, hatch gaps and knot holes against the PNG.
3. If hatching merges try a lighter mask with `--threshold 135`. Raise toward 180 to recover pale edges. Save the chosen threshold in the deck record as laser_threshold and rebuild. Test on an offcut of the actual stock.

**Check** Count 17 masks. Verify dimensions after import, filled scan preview, white holes and a readable scrap impression. Record stock and result in LOG.md.
