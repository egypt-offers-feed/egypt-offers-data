# STATE

Durable notes about this data repo. Keep it short; facts that a wrong guess would break.

## srcBox

`srcBox` is `[x, y, width, height]` in **percent of the page image (0-100)** — data-rules item 63.
It is not `[x0, y0, x1, y1]`, and not 0-1 fractions.

- Wrong reading: `x0, y0, x1, y1` (crops a sliver in the wrong place, or an empty image).
- Known legacy defect: 299 `رويال هاوس` rows still carry 0-1 fractions (e.g. `0.0466` where `4.66` is meant).
  Treat any box whose four values are all <= 1 as fractions and multiply by 100, then check by eye.
- Before trusting a crop, render it: `python3 ~/brand-audit.py` writes dated contact sheets plus
  `manifest.tsv` under `/downloads/brand-audit/<date>/`.

## offers.json

Single-line minified JSON, no trailing newline. Other JSON files in the repo indent by 1.
Every batch starts by reading `offers.json` from the current GitHub main commit, not the working tree.
