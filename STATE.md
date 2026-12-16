# STATE

Durable notes about this data repo. Keep it short; facts that a wrong guess would break.

## srcBox

`srcBox` is `[x, y, width, height]` in **percent of the page image (0-100)** — data-rules item 63.
It is not `[x0, y0, x1, y1]`, and not 0-1 fractions.

- Wrong reading: `x0, y0, x1, y1` (crops a sliver in the wrong place, or an empty image).
- Legacy defect, fixed 16 Dec 2026: 299 `رويال هاوس` rows were stored as 0-1 fractions (e.g. `0.0466`
  where `4.66` is meant), which rendered as empty images on the site. All converted to percent since.
  Rule: any box whose four values are all <= 1 is a fraction set — multiply by 100, then check the crop by eye.
  If it reappears, look for an extractor that normalises by image width/height instead of writing percent.
- Before trusting a crop, render it: `python3 ~/brand-audit.py` writes dated contact sheets plus
  `manifest.tsv` under `/downloads/brand-audit/<date>/`.

## offers.json

Single-line minified JSON, no trailing newline. Other JSON files in the repo indent by 1.
Every batch starts by reading `offers.json` from the current GitHub main commit, not the working tree.
