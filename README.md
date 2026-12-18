# egypt-offers-data

Public data only. No code, no personal data.

- offers.json: grocery and clothing offers in Egypt (fields: id, store, name, price, oldPrice, startDate, endDate, dateText, endType, category, image, size, alsoAt, unitPrice, unitBasis, srcPage, srcBox).
- stores.json: official store info (website, phone, delivery) as read from each store site; null means not verified.
- codes.json: store codes, cashback, discounts and installment offers, each with an announced end date (fields: type, store, source, bank, sourceName, code, title, howToUse, validTo, sourceUrl).

Files are replaced whenever new offers are published. Prices come from store flyers and official pages and may be out of date; check with the store.

## Index files (required)

`magazines/index.json`, `photos.json`, `stores.json`, `sources.json`, `codes.json` and
`bank-offers.json` map keys to small values, and they are edited one key at a time. Never
write one of them from a merged copy: a snapshot pasted over an index file silently drops
every key it does not carry, which is how 10 magazine declarations disappeared in a single
merge (`ca541e6`, 11 December 2026) and stayed missing for 11 days.

- Add or change a key with `python3 tools/index-add.py <file> <key> '<json>'`. It changes that
  one key and refuses to write if any existing key would disappear.
- `tools/check-index-keys.py` stops a commit that shrinks an index file, and the
  `check-index-keys` workflow runs the same check over every pushed commit.

## Struck prices (required)

A flyer's struck-through price is always higher than the current price it sits next to.
When a row comes in the other way round, the two numbers were read swapped or one of them
is not a price at all; never publish it as is.

- `tools/check-old-price.py` fails when any row has `oldPrice <= price`. Run it before every
  upload, with `--store <name>` to scope it to the store you are working on.
- `tools/check-old-price.workflow.yml` is the same check as a workflow, ready to install.

## Image cut style (required)

Every product image is a crop of the WHOLE tile as printed on the flyer:

- the price badge at the top, including the struck-through old price when the flyer prints one
- the product photo in the middle
- the Arabic caption line under the product
- tight to the tile edges: no neighbouring tile, no page header, no footer, no logo panels

Not a product-only cutout on a whitened background. Applies to every store and every flyer.
Reference crops approved by Moataz: flyers/fl236.jpg tiles (مترو ماركت), December 2026.

## srcBox format (required)

`srcBox` is `[x, y, width, height]` in percent of the page image, for every row and every store:
`x`/`y` are the top-left corner, `width`/`height` the size. It is never `[x0, y0, x1, y1]`.
A row written as corners runs past 100 and its crop falls off the page.

- `tools/check-srcbox.py` fails when a box is not four numbers in 0..100, when a side is too
  small to crop, or when `x + width` / `y + height` runs past 100. Run it before every upload.
  A corners-written box that still fits inside 100 cannot be told apart by the check: open the
  crop before trusting such a row.

## One offer, one row (required)

The same offer must not appear twice: same store, same product, same price, same size, even
when it is printed on two different flyers of the same store, or when the two rows spell the
size differently (`50مل` / `50 مل`) or the name differently (`أو حريمي` / `او حريري`). Two cards
for one offer is what the customer sees, and it reads as a mistake.

- `tools/check-duplicates.py` compares store + normalised name + price + normalised size and
  fails on a new duplicate group. Rows already known on 18 December 2026 are listed in
  `tools/duplicate-baseline.json` and are being checked against their flyers one by one;
  delete a baseline line in the same commit that fixes its group, so the list only shrinks.
- Two rows that look identical can still be two different cards: on Fathalla p57 the 3-pack and
  the 6-pack of Família face tissues are both 165, and the two 126 tissues differ by a word in
  the caption. Open the page before deleting anything.

- `tools/scan-pack-count.py` is a report, not a gate: it lists rows where the piece count in the
  name and the count in the size share no value, the error class of 18 December 2026 (a 4×235 ml
  juice written from the 2-pack, «3*80» on a one-pack of 80 nappies). Run it after a batch and
  read the cards it lists; a bonus pack («٥+١ مجانًا» against «6 لفة») is not a suspect.

## Rows that need the store to confirm (required)

Some cards cannot be settled from the flyer: the pack prints one quantity and the caption
another, or the size is printed too small to read. Those rows go into
`needs-merchant-check.json` instead of carrying a guess — the owner is given one number,
«فيه N صف محتاج تأكيد من المتجر», not a trail of commit messages.

- Every entry carries `id`, `kind` (`contradiction` or `unreadable`), `what` (`count`, `size`,
  `weight`, `price`, `name`), the Arabic `reason` and where the card is.
- A row in this list carries no unit price and no guessed quantity; the note in the row says why.
- `tools/check-needs-merchant.py` fails when an entry's row no longer exists (fix the row, delete
  the entry in the same commit), when the same row is listed twice, or when an entry has no
  reason. The list only shrinks when a card is actually resolved.

## Offers sourced from a store's own social post
Some offers come from a store's official Instagram post rather than a flyer page. Those records
carry the post URL in srcWeb and no flyer page, so srcPage and the image fields are empty.
Two things to keep in mind when reading them (Kazyon, 7-8 December 2026, is the first case):
- The posters print no currency symbol. EGP is inferred from the store's Egypt pricing, not printed.
- Produce items carry a 1 ك marker on the poster, so their price is per kilo; the name says 1 ك.
