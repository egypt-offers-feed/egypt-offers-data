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
- Second legacy defect, fixed 16 Dec 2026 on `رويال هاوس` (271 rows): boxes stored as `x0, y0, x1, y1`
  (e.g. `[49.4, 85.7, 82.4, 99.6]`). Detection: under the correct reading `x + w > 100` or `y + h > 100`,
  so the crop runs off the page and fills black. Fix: `[x0, y0, x1-x0, y1-y0]`, then check by eye.
  Ambiguous boxes (valid under both readings) are the grid pages: if the height is more than ~1.6x the
  page's usual cell height, it spans several rows and is really `x0, y0, x1, y1`.
  Repo-wide count at that date: 2753 of 6294 boxes with srcBox, across 14 other stores — not fixed yet.
- Before trusting a crop, render it: `python3 ~/brand-audit.py` writes dated contact sheets plus
  `manifest.tsv` under `/downloads/brand-audit/<date>/`.

## offers.json

Single-line minified JSON, no trailing newline. Other JSON files in the repo indent by 1.
Every batch starts by reading `offers.json` from the current GitHub main commit, not the working tree.

## Known bad flyers (srcBox does not match the printed cards)

- `magazines/spinneys/dokki-opening-offers-16-december/` — boxes sit ~11% above the cards and use a
  uniform 4-column grid on pages whose lower rows are 3 columns. Converting the convention does not
  fix them; they need a manual crop pass. Left untouched on 16 Dec 2026 (26 rows).

## srcBox sweep progress (16 Dec 2026)

Fixed store by store with `tools/srcbox-fix.py` (convert + ink/black check + crop sheet).
Commits: العثيم `88f4b1f` (662) · باسم ماركت `f5f66aa` (469) · سبينس `3a154ec` (318, dokki flyer left) ·
كارفور `133a2c3` (359) · زهران + خير زمان `9ecc6ee` (267 + 217).

Left alone, needs a decision or a manual pass:
- `kheir-39eabe9a`, `kheir-68a9c1bc`, `kheir-7f954a00`, `kheir-4e585162` - boxes point at the p11 footer strip.
- 3 khair rows on p16 at y 98.6-100 are on the 79 missing-photo list.
- Rows whose box is 2-20x the page's median cell (a whole section): per data-rules 46 not a data error, but the
  crop shows several products.
- `magazines/spinneys/dokki-opening-offers-16-december/` — boxes sit above the cards, 4-col grid on 3-col rows.
- 6 stores done last: بيت الجملة · الراية ماركت · لولو · كازيون · بيم · فتح الله ماركت (فتح الله had only 1 bad box).

## The 79 offers with no image (16 Dec 2026)

- 29 of them are سعودي ماركت, and **no** Seoudi row (0 of 588) has a `flyerFile` or `srcPage`, so there is no
  page to crop. They need an image URL from the Seoudi site, not a srcBox.
- The other 50 already have a srcBox. 43 of them crop to a clear product card with price and name (checked by
  eye on two contact sheets, `/downloads/sb/miss-1.png` and `miss-2.png`), so their missing image is an
  image-pipeline issue on the build side, not a data one.
- 7 are genuinely mis-boxed, all خير زمان: `1aad16a2` `7b5ab289` `d9c121e5` `e751e698` on p04 (y 92.3, the
  footer strip) and `35d4c11c` `65f279d0` `d5d76f0e` on p16 (y 98.6-100, the bottom edge).
