# STATE

Durable notes about this data repo. Keep it short; facts that a wrong guess would break.

## Build queue

### 1. Reject a page image that is already in the index (hash on ingest)

Every duplicate group in this repo came from one page image being imported twice under two flyer
ids with different file names (`fl496.webp` / `fl606.jpg` and the pairs in the next section). Removing
rows fixes the symptom; the cause is on ingest, so the fix belongs there and comes first.

- Compute a **perceptual** hash of the page image at ingest: grayscale, resize to 8x8 or 9x8, average,
  threshold to 64 bits. Do not use a plain file hash: `fl496.webp` and `fl606.jpg` differ byte for byte
  (132 KB vs 483 KB, webp vs jpg) yet are the same page (0.11/255 mean pixel difference), so a file
  hash would miss exactly the case we hit.
- Keep a map `flyers/hashes.json`: page id -> 64-bit hash (about 20 bytes per page, ~15 KB for the
  current 699 flyers). Before importing a page, compare against it; if the Hamming distance is <= 4,
  skip the page and append it to `reports/duplicate-pages.json` with both ids.
- Cost estimate: ~30 lines of code, about an hour including the backfill over the 699 existing flyers
  and a test that the known pairs (`fl496`/`fl606`, `fl515`/`fl626`, `fl521`/`fl632`, `fl507`/`fl617`,
  `fl600`/`fl490`, `fl670`/`fl300`, `fl671`/`fl301`, `fl672`/`fl302`, `fl674`/`fl304`, `fl666`/`fl297`)
  are all caught and that two genuinely different pages are not. Runtime ~5-10 ms per page, well under
  a second for a 34-page flyer.
- Until this lands, every re-import of an already-imported leaflet will duplicate all of its cards again.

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

## Duplicate flyer imports (18 Dec 2026) — build-side note

The same flyer page was imported twice under two flyer ids, so every card on it produced two
rows: `fl521`/`fl632`, `fl507`/`fl617`, `fl600`/`fl490` (العثيم), `fl670`/`fl300`, `fl671`/`fl301`,
`fl672`/`fl302`, `fl674`/`fl304`, `fl666`/`fl297` (سبينس), `fl515`/`fl626` (العثيم, personal care),
`fl496`/`fl606` (العثيم, ألبان وأجبان — 13 cards, 26 rows).
The pairs are the same image — mean pixel difference 0.1-0.3 of 255 at the same dimensions — and
all 699 flyer images arrived in one import (`2a179a9`, 15 December), so there is no flyer-level key
to delete: `magazines/index.json` keys wowdeals catalogues (dir + pages), not flyer ids.

The 17 duplicate rows they produced were removed one by one on 18 December (`edaff6b`, `removed-offers.json`).

`fl496`/`fl606` is the same page image (same 1475×2048, 0.11/255 mean difference, webp vs jpg
encoding only) and holds 13 cards, so it left 13 pairs, not one. Only one of them —
`othaim-434d84bf` (المراعي تريتس) — was removed tonight, on the owner's order. The other 12 pairs
are still in `offers.json` and disagree on six sizes (بوجو 250/330 مل، المراعي لبن رايب 330/440 مل،
هاي برو جريك 200/150 جم، دانون هاي برو 260/200 جم، لبتيا 1.5كجم+5 مقابل 105جم×9+3، المراعي
1.5كجم+3 مقابل 9+3): each needs its card read before the losing row goes.
That is a cleanup, not a fix: the next import of the same leaflet will duplicate it again. The fix
belongs on the ingest side — hash the page image on upload and skip a page already imported.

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

## Duplicate hunting: a near-match is a lead, not a verdict

On 19 December 2026 the row detector paired `panda-p43-4` «اوريو بسكوت ٥+١ قطع ٤٨ جم» with
`panda-p43-5` «بوريو بسكوت ٥٠ جم ١٢ قطعة»: same price, same sizeValue, one keystroke apart in the
name. They are two different brands on two different cards (different srcBox), so both stayed. The
one-keystroke tolerance that catches بودلز/يودلز also catches اوريو/بوريو; what separates them is the
box on the page, so read the card before deleting either row.

## Open in tools/duplicate-baseline.json (19 December 2026) - do not assume closed

Three duplicate pairs stay in the baseline because the printed digits could not be settled.
They are open questions, not approved duplicates:

- **كاتشب آد مي** `othaim-027b73fc` (450 جرام) / `othaim-28612c3135` (420 جرام), 56.95, fl616.
  The caption ends «…٢٠ جرام» and the leading digit reads ٣ or ٤ on this print. Neither 450 nor
  420 can be confirmed, so both rows stay.
- **عصير كل يوم** `othaim-62862c4c8b`: the card prints five packs (five cartons in the photo and a
  «٥ قطعة» badge) and the row now says «٥ قطع» at 5.99/قطعة. The per-pack volume (٢٢٥ against
  ٢٣٥ مل) is still unsettled, so no millilitres are written on the row.
- **اوريو / بوريو** `panda-p43-4` / `panda-p43-5`: one keystroke apart, two different brands on
  two different cards. Kept as the example of why a near-match is a lead, not a verdict.

## The box-overlap guard catches what a name comparison misses (19 December 2026)

When the 44 duplicate flyer pages were merged into their jpg copies, `check-srcbox-overlap.py`
reported 193 overlapping pairs. The first instinct was a scaling error, but the two copies of each
page are the same pixel size (1475x2048, 1080x1440, 1448x2048, 1460x2048, 1241x1754) and the same
crop of the same box on both copies is identical. So the geometry never moved; the boxes were
pointing at cards that already had their own row. The overlap was duplicate rows, and the guard was
the only checker that saw them because the names differed by a letter or two and the duplicate
detector compared names strictly.

The lesson: on a merged page, two boxes that overlap mean two rows on one card. Read them as a
duplicate pair, not as a box to be moved.

`zahran-419ea422` «جبنة كيري (سادة-بسطرمة-رومي) 250 جرام» (32.00, fl192) had its srcBox sitting
inside the neighbouring «ماينز ريكفورد دماركي» card (150.00). No name comparison would ever pair
those two rows; only the box did. It is now boxed on its own card at [73.4, 63.4, 26.4, 28.6].

## Read the card, not the row (19 December 2026, batch 2)

Second batch of the merge dedupe needed the flyer itself, and the card disagreed with both rows
often enough to matter:

- `othaim-*` «فريدا فابريك معطر ملابس» on fl630: the tag prints **٢ لتر**, both rows said 3 لتر.
  The row now says 2 لتر and 69.98/لتر.
- «قيتيلو جبن ملح خفيف» on fl605: rows said «قفايو» and «قنبلة», the card prints «قيتيلو», and the
  old price is 50.95, not 56.
- Spinneys olives/pickles brand is printed **شيخون** (Shaykhon), not «شيبخون» nor «شيكون».
- «حلواني طحينة» on fl616 prints ٥٧٠ جم, but the two rows say 400 and 670. ٥ against ٦ is not
  readable at this print size, so the pair stays open rather than guessed.

## Batch 2b: the card keeps winning (19 December 2026)

Twenty-six more duplicate pairs closed on the merged pages, and again the card beat both rows:

- «ديري جبنة مثلثات» on fl607 prints **٨ القطعة** (and the box prints 16 triangles, i.e. 8 portions).
  The two rows said 6 and 4; neither was right.
- «بن العربي» on fl623 prints **50g** on the bag with «محوج وسط»; the 100 جم «سادة فاتح» row was a
  misread of the same card.
- «فريدا» at 69.95 on fl630 is the **وود منظف الأثاث ٣٠٠ جم** tag, not the carpet foam row it was
  paired with.
- «نسكافيه ريتش» on fl620 prints **١٣ ظرف × ١٨ جم**; the row had 24 ظرف and no gram figure.

Two pairs stayed open on purpose: «طحينة ٤٠٠/٦٧٠» (٥ against ٦ unreadable) and «فايف مينتس ام علي»
(the print reads either «قشطة ٥٤٠ جم / مكسرات ٣٠ جم» or «فستقة ٥٤٠ / مكسرات ٥٤٠», two readings that
contradict each other), plus «سنيكرز» whose quantity line is not readable at all.

The remaining overlap pairs are now mostly **box** errors, not duplicate rows: `spinneys-070e266b`
(جمبري) and `spinneys-b7afa29e` (جمبري بانيه) both sit on the «ملوكي كفتة» card. Those need the box
moved to the right card, not a row deleted.

## Batch 2c-2d: the last 60 pairs, and what the card settled (19 December 2026)

Thirty pairs in 2c and twenty-two in 2d closed on the printed card. The card corrected the row
almost every time, not just the size:

- «جاكوز» is **جاكوار** (JAGUAR Stix / PRIME on the pack).
- «ديتول سائل مطهر» is **ديفا** (Diva 010 on the bottle); «ديتول صابون» is 4 bars of **115 g**, not
  110 g × 3.
- «لبتيا» is **لبنيتا** (Labanita on both the triangles box and the ghee jar).
- «شيكيتا» is **شيكينتا** (Chikinta on the bag).
- «شيبخون»/«شيكون» is **شيخون** (Shaykhon printed in Latin), same as the Spinneys olives fix.
- «حابي» medjool dates are **HAPI**, not Linah Farms.
- مولفيكس/مولبيد counts came off the pack badges: 76, 66, 56, 70, and «(١١ أو ١٤ ق)» for the
  Dream Soft 3-pack offer.
- «نسكافية جولد» كيس = **95 جم**; «نسكافية ريتش» = **١٣ ظرف × ١٨ جم**; «نسكافية 2 في 1» = 24 × 10 جم.
- «جرين هاوس ملوخية»: 55.95 → 46.5 is 14% off **one** 400 جم pack, so the row keeps 400 جم.

Ten overlap pairs are left, and six of them are not duplicates at all: on fl299 (رول قرفة 25.95 vs
باجيت 17.95), fl601 (سجق/برجر 409.95 vs شيش طاووق 224.95) and fl295 (جمبري سي كيوب vs كفتة ميلوكي)
two different products share a box area, so the box needs moving, not a row deleting. The other four
are genuinely unreadable: سنيكرز quantity, طحينة ٥ ضد ٦, فايف مينتس أم علي (two contradictory reads),
مولبيد دريم 12 ضد 22, جهينة 1 ضد 1.5 لتر, إيلانو carton count.

## Box moves, and why box-overlap cannot be literally zero (19 December 2026)

Four of the ten overlap pairs were never duplicates: two different products had boxes on the same
area. The rows stayed; the boxes moved, each verified by cropping the new box and looking at it:

- `spinneys-070e266b` (سي كيوب جمبري 465) sat on the kofta card *and* the molokhia card. It now sits
  on its own card at [56, 22, 43, 22]. That closed two pairs at once.
- `spinneys-703b74ba` (رول قرفة 25.95) reached down over the baguette card; now [1.5, 31.9, 47.8, 34.5].
- `othaim-7d208f4a25` (سجق/برجر/كفتة 409.95) reached down over the شيش طاووق card; now
  [2.4, 11.0, 49.5, 18.5].

The six that remain are the eye list itself: two rows on one card where the printed size cannot be
read. Deleting either side means picking a size by guess, which the rule forbids. They are listed in
`tools/srcbox-overlap-baseline.json`, and `check-srcbox-overlap.py` now prints KNOWN vs NEW and exits
non-zero on a new pair, so the gate fails on anything new while the six stay open for review.

## The lentils card carries two prices (19 December 2026)

`othaim-d8a0f6db83` «هالي عدس بجبة / عدس أصفر 500 جرام» 29.95 was flagged as a possible wrong
deletion because the row it was merged into, «هالي عدس بجبة» 24.95, sits at a different price. The
card on fl603 does carry two products at two prices: عدس بجبة 24.95 (was 26) and عدس أصفر 29.95
(was 32). But the yellow lentils were never lost: `othaim-e6c851cb` «هالي عدس أصفر 500 جرام» 29.95
is a live row of its own. The deleted row was the one whose name mixed both variants, so it was a
real duplicate and its `keptAs` simply pointed at the wrong twin.

Both variants now have their own box on their own bag (brown [24, 43.5, 15, 15.5], yellow
[8, 43.5, 16, 15.5]) instead of one wide box over the whole card, and both old prices match the
print. That was the only same-card/different-price case in the whole dedupe.

## The zero-offer shelf (19 December 2026)

`magazines/index.json` listed 65 catalogues; 34 of them had no offers at all. The reason was not a
broken extractor: every catalogue is turned into rows by a hand-written `tools/build-*.py` (32 of
them), and the ones nobody built just sat there. Both Carrefour home & furniture catalogues were in
that group, which is why the furniture pages looked like a pipeline failure.

Measured against the source, 29 of the 34 had already expired (latest 16 December), 2 ended on
20 December (Carrefour's 35 pages and Zahran's 38), and 3 could not be dated because their wowdeals
pages return 404 (two of them, `saudi` and `samy-salama`, are not stores we carry).

So the backlog was not worth an extractor: 73 live pages against 303 dead ones. The dead ones are
pruned (28 catalogues, 300 pages) and their index entries keep `pages`, plus `endDate`,
`pagesRemoved` and `pruneReason`. `spinneys/dokki-opening-offers` stays: 26 offers point at its
`srcPage` even though no `flyerFile` does, which is why a flyerFile-only count said zero.

Rule from here: a catalogue is not "pulled" until someone knows how it becomes rows. The hourly poll
now says, for every new slug, whether a build script exists and when the catalogue expires.

## The size is part of the key (19 December 2026, owner rule)

Two rows with the same name and a different size are not duplicates. A size may only be folded into
another row when the printed card is read and shows one size for both rows; a price that "looks like"
the 1.5 لتر price is not enough. Of today's 329 removals, 174 name the printed card in their reason and
only two leaned on other stores' prices: جهينة حليب (the card prints «١,٥ لتر» on both cartons and
"1.5 L" in English, so the 1 لتر row was a misread) and إيلانو (the card prints «٦٠٠ مل / ١,٥ لتر
كرتونة» with no count at all, so both rows had invented counts; the row now says «كرتونة» with no
unit price rather than a guess).

Evidence kept with the rule: `docs/evidence/juhayna-1.5L-spinneys.jpg` (both cartons and the English caption print
1.5 L) and `docs/evidence/elano-carton-no-count.jpg` (the carton line prints no count).

## Wholesale editions re-publish the main catalogue (19 December 2026)

A «عروض الجملة» catalogue is usually a re-issue of pages that already sit in the store's main
catalogue, with a new start date. Before extracting one, search the store's other catalogues for each
page first. On 19 December الراية `wholesale-offers-18-december` turned out to be the same five cards as
`hello-winter-16-december` p27 - same names, sizes, prices, struck prices and the same 26 December end
date - so it was registered with `rowsAdded: 0` and `duplicateOf` instead of adding five duplicate rows.

## The badge under a card names the card below it (19 December 2026, owner rule)

On فتح الله's appliance pages the brand badge or logo printed at the foot of a card belongs to the
card underneath it, not the one above. Read the caption printed on the card itself before recording a
brand. On `year-end-appliance-offers` p05 the LG 43NU850B6LA card carries a «TCL» badge under it, and
that badge names the TCL 43S5K card below; the «SARY» badge under that one names the third-row SARY
card. p09's green «هيرازي» oval is a distributor badge, not the brand: both Kiriazi captions print
«كريازي», so those rows stay Kiriazi.

Sizes that are printed but impossible are not recorded either: p07 prints «٤٠ لتر» on a full-size LG
fridge and p08 prints «١٩ لتر» on a White Point mini bar. Appliances carry no unit price, so the size
there is descriptive, and a wrong capacity reads as a wrong fact on the site. `size`, `sizeValue` and
`sizeUnit` stay empty and the number is dropped from the name.

## Stage 2 of فتح الله `year-end-appliance-offers` (p11-p17, 19 December 2026)

65 rows added across p11-p17, with no collage on any page. Five cards print only a BEST PRICE sticker
and no price at all and were skipped rather than given a guessed price: the three oil heaters on p11
(بالك اند جيدر ١٣ ريشة · ديلونجي ١١ ريشة TRRS12 · ديلونجي ٩ ريشة TRRS092), the أباجورة طبق on p16, and the
Braun AIO3500 on p17.

Rule, as the owner set it: a `BEST PRICE` badge that takes the place of the card's own price badge means
**no price printed**, not a hidden price. The card stays out of the data. On p17 the sticker sits in the
badge slot of the card itself, so it is not always a page logo sitting under a neighbouring card.

A wattage that stayed unreadable at 3.4x magnification is dropped from the name instead of guessed:
p14's نوفال بويلي, غلاية بيركس and اوشن بورسلينا rows carry no wattage. Capacity, price and struck price on
those three are printed and clear.

## A new store needs a slug in the site build, not only a stores.json row (19 December 2026)

`stores.json` alone does not put a store on the site. The site build keeps its own slug list for the
store page (`app.js`) and for the SEO pages (`build-seo.mjs`), and a store missing from it has rows in
the data and no page to show them on. سوپيكو went in with only the `stores.json` row, and `build-sync-guard`
failed until the build side registered the slug.

From now on a new store is two edits in the same round: the `stores.json` row here, and the slug in the
build's `STORE_SLUGS` (both files). Until both are in, the store's rows are in the data but not published,
and the store is not counted as live.

## سوپيكو p03 overlapping boxes (19 December 2026)

`supeco-67e29-p03-05` (الرشيدي الميزان طحينة) and `-p03-06` (جاردينيو خل) shared 21% of their area: box 05
ended at 71% and box 06 started at 66%. The real card divider sits at about 71%, so 06 now starts there
and is 22 wide instead of 24, `[71, 48, 22, 22]`. Cropped and looked at both cards before the move: the
new box holds the vinegar bottle, its وفّر badge and its 17.00 tag, and no part of the tahini price tag.

## The guards, verified one by one (19 December 2026)

On 19 December two guards were giving false comfort in the same day: `check-quantity` was an old copy,
and `check-srcbox-overlap` never fired on a real 21% overlap. So every guard in `tools/` was given a
deliberate defect and had to catch it. The mutation used is recorded here so the test can be repeated.

| guard | the defect it was given, and caught |
| --- | --- |
| check-crop-content | a box moved onto the page header: «tags=0 product=0.08%» |
| check-duplicate-pages | p03 copied to p77 inside the same edition: «ERROR same page twice» |
| check-duplicates | a row duplicated verbatim under a new id: «ERROR new duplicate» |
| check-gift-size | «١ لتر + ٥٠٠ مل هدية» with sizeValue 500: «gift not counted» |
| check-index-keys | one key deleted from magazines/index.json: refuses the shrink |
| check-index-pages | a page count raised by one: «index says 9 pages, 8 files on disk» |
| check-latin-digit-misread | the historical «تمارا مناديل EEE» name: printed the row |
| check-needs-merchant | an id that is not in offers.json: «not in offers.json any more» |
| check-old-price | oldPrice set below price: «oldPrice 106.99» |
| check-printed-discount | printedDiscount 50 on a row that saves 2.6%: printed the row |
| check-printed-size | size «٤٠٠ جم» with no sizeValue: listed under SIMPLE |
| check-quantity | «٨ × ٣ قطع» with no packCount: «size prints 8 × 3 but packCount is empty» |
| check-rare-words | one letter changed (طحينة → طحبنة): printed the pair |
| check-size-ranges | a two-number range with a unit price on the larger number: «spread is 66.7%» |
| check-size-text | size «٧٢٠ جم» with sizeValue 72: printed the row |
| check-small-size-report | 50 جم at 5000/kg: listed the row |
| check-srcbox-area | a box at 154 against a page median of 576: violations() returns it |
| check-srcbox-order | a row moved above the one before it: «y goes back» |
| check-srcbox-overlap | the real supeco p03 pair at 21%: «NEW 0.21» |
| check-srcbox | a box at [90,90,20,20]: «runs past the page» |
| check-store-names | a store renamed «سبينيز»: «1 with a store name the site does not know» |

`check-srcbox-overlap` was not broken, its line was drawn too low: 35% of the smaller box. It is now
20%, the same as the site build's box-overlap-guard. At 20% it finds 43 pairs already in the data on
31 pages - a review queue, not a clearance. Nothing is in tools/srcbox-overlap-baseline.json until a
pair has been looked at.

`check-crop-content.py` could not be run at all: it had no `__main__` and nothing called it, so it
protected nothing while sitting in the tools directory. It now has a report-only CLI
(`python3 tools/check-crop-content.py offers.json [flyerFile]`); it is a review aid, not a gate.

## Overlapping srcBoxes: 21 boxes narrowed (19 December 2026)

The 20% overlap guard flagged 43 pairs. Every pair at 25% or more was opened and fixed: 18 pairs,
21 boxes (three rows sat in more than one pair). None of the 18 turned out to be a false alarm - in
each one a box did reach into the card next door.

The repeated defect, and the rule it gives: on فتح الله `household-grocery-offers-15-december` the
three columns are 1-33.5 / 34-66.5 / 67-100, but five middle-column boxes were 38 to 42 wide, so they
ran 7 to 10 points into the right-hand card and covered its price tag. Middle column is 32 wide from
x=34-35. Pages p19, p21 and p29 had the same mistake.

The rest were single boxes whose edge sat over the neighbour: a card box that ran past the column
divider (zahran fl192 and fl213, royalhouse p13, panda p58), a box whose height reached into the row
below (fergany p36, alrayah p05, panda p36, spinneys fl282, panda p09), and two Panda p16 boxes that
started too far left.

The guard now measures what the site build measures: overlap as a fraction of the smaller box at a 20%
threshold, a pair at 98% or more treated as one printed cell and skipped, and it reads
`data/box-overlap-baseline.json` when the build hands that file over. 24 pairs remain in the 20-25%
band, unreviewed and not in any baseline.

## Guards read the same overlap list as the site build (19 December 2026)

`data/box-overlap-baseline.json` is the build's list of 48 reviewed pairs, copied in as handed over
(41 of the old 76 were dropped: their ids or pages no longer exist). `tools/check-srcbox-overlap.py`
reads it when present, skips a pair at 98% or more as one printed cell, and blocks only on a pair
above 20% that is not on the list. On the 6344 rows it now reports 23 pairs, all 23 on the list, none
new. One pair above the threshold was not on the list - `fathalla-86a6e512 / fathalla-b05a4760` on
household-grocery p27 at exactly 20% - and the flour box was starting 8 points inside the pasta bag,
so it was narrowed to x=52 and the pair went away.

## Deferred: CI for the guards (19 December 2026)

`.github/workflows/` could not be pushed: GitHub refuses a personal access token without `workflow`
scope («refusing to allow a Personal Access Token to create or update workflow ... without
`workflow` scope»). The two workflow files are parked in `tools/` (check-index-keys.yml,
check-srcbox.yml) and the run was reverted. To finish it: a token with `workflow` scope from Moataz,
or the two files uploaded through the web UI. Not asked of him today - the guards run locally before
every commit either way.

## supeco22 patch from the monitor applied (19 December 2026)

Applied as a per-row field merge on top of the box repairs, not as a text patch (the file is one
line, so a hunk patch would have thrown away the twenty-two box fixes). 61 of 61 Supeco rows now
carry a category from the site's vocabulary. Four boxes replaced with the monitor's values measured
on the real crop: p03-05 [44.5,47.5,29.5,23.5], p03-06 [74.2,47.5,24.8,23.5], p08-04 [50,24.5,24.4,24],
p08-05 [74.5,25,24.5,23]. p03-06 at x=71 was my earlier fix and it was too far left - the neighbouring
card reaches 74, so the box was still inside it. p07-02 بابيا got oldPrice 266.99 and discountCalc 33.3.
The other three oldPrice values the monitor read (كلوركس 30, وايز 141, نيفيا 92) were already in the
data from the earlier pass, so nothing changed there. p08-06 نيفيا lost unitPrice/unitBasis/unitType:
50 ml is not a priced unit. gift-size went 4156 to 4155, and that one row is the whole difference.

## هايبر إيجل was missing from stores.json (19 December 2026)

The store had 32 rows in `offers.json` and a magazine registered, but no row in `stores.json`: the repo
file listed 23 stores while the file the site serves listed 24, and the missing one was هايبر إيجل.
The row was added from the served file, word for word (same `sourceKind: none` placeholder as سوپيكو,
with the note that the official page and hotline are not collected yet). The other 23 entries were
compared field by field against the served file and are identical, so nothing else was stale.

`check-store-names.py` used to report a served-but-missing store as a note and pass. That is how this
went unnoticed: a store with rows but no directory row is exactly the silent loss the guard exists to
catch. It now fails when a store that has rows in `offers.json` is missing from the repo file, and the
mutation test confirms it: drop the entry and it exits 1 with the 32 rows named. No other store in the
data is missing from `stores.json`. سامي سلامة is the reverse case, a directory row with no offers,
which is not a defect.

The build side already serves the store and its slug is `hyper-eagle` (the row ids carry it), so
`STORE_SLUGS` has it; nothing to register there.

## رنين mobiles-accessories-discounts-20-december: 27 rows (19 December 2026)

The catalogue is 5 pages: a cover, then 4 grid pages (p02 phones, p03 sound systems, p04 accessories,
p05 accessories again). 27 rows, all with an explicit category «إلكترونيات». The box for each card was
measured from the red price badges found on the page rather than eyeballed: a badge sits at a fixed
inset from its card's left edge and its bottom is the card's bottom, so the rows and columns come out
of the badge positions. Every struck price was re-read on a 2x zoom of its badge before being written;
that is where a wrong digit hides, and one card (Connectme watch, 832 to 299) is a large enough drop
that it was checked twice.

Naming keeps the card's own words: brand and model in Latin as printed (SAMSUNG Galaxy S26 Ultra
12GB/256GB, PLATINUM Trolly speaker AH-8050), no transliteration invented. The warranty badge goes into
`promoNote` where one is printed, and stays empty where none is - the absence is the card's information.

## Backlog: a one-product-per-page reader (19 December 2026)

raneen/home-decor-discounts-20-december is deferred, not rejected: 45 pages, 44 products, and the
section it feeds (مفروشات) has 7 rows. The five Raneen catalogues closed on 19 December (clothing-shoes,
furniture-rugs-mattress, kitchen-products, year-end-sheikh-zayed) share its layout: one product per
page, price badge bottom-left, name bottom-right, sizes in the caption. That layout needs a reader of
its own, simpler than the grid one; it is not built yet because nothing live uses it. Build it when
home-decor comes back.

## Rule: no row without an explicit category (19 December 2026)

A row whose `category` is empty falls into «عروض متنوعة» (689 rows on 19 December), so it is on the
site but hidden among the miscellany. Every new catalogue states its categories before extraction, and
a type the site does not have yet is raised with Moataz rather than invented. «ملابس» is its own
section on the site (`isClothing` in site/js/model.js); every other category becomes a tab.

## سوپيكو new-damietta-branch-opening-offers: 55 rows (19 December 2026)

9 pages: a cover carrying 4 offers, then 8 grid pages of two columns. 55 rows, every one with an
explicit category. The cover's offers are part of the catalogue, not decoration, so they are in.
Appliances (p09: oven, kettle, TV, water filter, iron, blender, heater, floor cushion) carry no unit
price, and the two cards that print no size (water filter, floor cushion) keep `size` empty rather
than a guessed capacity.

Three cards print an old price LOWER than the sale price, which cannot be a discount:

| card | printed sale | printed struck | printed circle |
| --- | --- | --- | --- |
| المزاج أرز أبيض ١ ك (p03) | 32.50 | 28.99 | ٣٣٪ |
| غلاية مياه باركر ١٫٨ لتر (p09) | 1179.00 | 216.00 | ١٦٪ |
| لوكس صابون يد ١٦٥ جم × ٤ (p08) | 139.99 | 109.99 | ٢١٪ |

Each was re-read on a magnified crop of its own badge. They are recorded with the printed sale price
and `oldPrice: null`: the printed pair cannot be a discount, and back-solving the "right" old price
from the printed percentage circle is exactly the invention this data does not do. Moataz decides
whether the badge or the price is the misprint.

The percentage circle is not used anywhere as a source: `discountCalc` is computed from the printed
pair, so cards whose circle disagrees with their own prices (بليزو ٢٥٪ printed against 43% actual,
إندومي ٢٨٪ against 50%) carry the computed value, not the printed one.

## Rule: the one-product-per-page reader is not built (19 December 2026)

A "one product per page" catalogue reader does not exist. When it is built, it is built because a
large catalogue of that shape arrives - not for a handful of rows. Eight rows do not justify a second
reader; the grid reader plus manual reading covers them.

## Rule: sizeValue is the total weight or volume, never the weight of one piece (19 December 2026)

`sizeValue` always carries the whole printed pack: «١٢٠ جم × ٤ قطع» is `sizeValue 480`, «٢٢ جم × ١٢»
is `264`. The per-piece weight lives in the name or in the printed size text, never in `sizeValue`.
So `unitPrice` is `price / sizeValue`, full stop. Any calculation that multiplies by the printed count
on top of `sizeValue` counts the pack twice and makes the unit price 2 to 12 times too low: it would
have put 4 bars of soap at 29.14/kg instead of 116.56, and a 6 x 250 ml milk pack at 7.39/litre
instead of 44.33. This is the second time in one day that a number was multiplied twice; check the
direction of the multiplication before applying any fix file that arrives from outside this repo.

`packCount` is separate metadata: it is the number of pieces printed on the card, and filling it
changes no price. On 19 December it was filled for 60 rows (53 rows whose size prints an explicit
multiplication and 7 plural rows) from the build's `quantity-plural-fix` file, with `price`,
`sizeValue` and `unitPrice` verified unchanged row by row.

## Backlog: endType disagrees with the printed text on 785 rows (19 December 2026)

`endType` is our own classification; `dateText` is what the card prints. On 785 rows the printed line
says «حتى نفاد الكمية» while `endType` is `date` or empty (كارفور 385 · الفرجاني 209 · كازيون 91 ·
هايبر بنده 49 · هايبر إيجل 32 · حلال ماركت 19). `availabilityNote` now follows the printed text, so
the customer sees the condition either way, but `endType` itself is still inconsistent and needs a
review pass of its own. Not fixed here.

## availabilityNote: the printed condition, not our classification (19 December 2026)

`availabilityNote` carries the wording printed on the card, verbatim: «حتى نفاد الكمية» and, where
كازيون prints it, «حتى نفاد الكمية (الكمية محدودة)». The wording is not normalised: two printed
variants stay two values. A branch scope printed on the same line («فروع القاهرة وشبين الكوم» at بيت
الجملة) goes into `branchNote`, never into `availabilityNote`, because it says where the offer runs,
not how long. رويال هاوس is left empty: 572 of its rows carry `endType: until_stock` but no printed
condition, so there is nothing to quote.

## Audit: the nine live defects reported on 19 December 2026

Checked one by one against the printed card before touching anything; five were confirmed and fixed,
four were not confirmed on the page and were left alone.

Fixed (5 rows, one commit): `othaim-122fcd029a` — the card prints «لذة باميه ملوكي ٣٠٠ جرام» with a
«2 قطعة» badge, so the name was «ملوخية» instead of «ملوكي» and the size «2 × 400 جم» instead of
«2 × 300 جم» (sizeValue 800 → 600, unitPrice 17.38 → 23.17). `othaim-63dc707264` — the card prints
«كوكتيل», the row said «كوكيل». `othaim-96e9649b` — the pack and the caption both read «يودلز», the
row said «بودلز»; the row is renamed and the removed twin `othaim-7be922d21c` stays removed, because
restoring it would re-create the duplicate it was removed as. `kheir-2c7cd0a6` — the card prints
٢٧٩٫٩٠ (struck ٤٥٠٫٠٠) for ٦ × ١ لتر, the row carried ٧٩٫٩٠ (old ١٤٥٫٠) — a dropped leading digit;
price and unitPrice corrected (13.32 → 46.65/لتر). `kheir-48236767` — the cover prints a struck
١٣٤٫٩٥ above ١٣٤٫٩٠, so `oldPrice` was filled with 134.95; the price itself (134.90) was already
right.

Not confirmed, nothing changed: `othaim-8bcdb92d91` ماكسي — the caption prints «٣٠٠ ملل», not ٤٠٠, so
the row's 300 ml stands. `panda-p11-3` ملاية استك — both the caption («مقاس ١٦٠×٢٠٠ سم لونان») and the
pack photo («FITTED SHEET 160x200x30») print 160×200, not 120×200. `othaim-837b4669` /
`othaim-23b08336` ليبتون — the card shows one stick pack and prints no count, so there is no printed
number to divide by and no unit price is invented. And the 301-vs-404 routing item is a site/build
concern, not data.

## Catalogue coverage notes

- `fathalla-market/household-grocery-offers-15-december` (58 pages, 476 rows): pages 1-4 and 15
  carry no price cards and need no rows — p01 cover, p02 lifestyle/cover, p03/p04 are
  Fathalla Kitchen meal ads (أرغفة سجق بلدي at 200 and 130 EGP, restaurant not grocery),
  p15 is a brand-wide «خصم ١٠٪ على جميع منتجات شركة الدم» banner with no product or price.
- `carrefour/weekend-home-furniture-offers` (19 pages, 18 rows) and
  `fathalla-market/year-end-appliance-offers` (17 pages, 132 rows): page 1 is the cover.
- `carrefour/share-member-prices-december` (4 pages, 35 rows), `kazyon/one-day-savings-1`
  (3 pages, 3 rows): every page has rows.
- `royal-house-supermarket/weekend-offers` (12 pages, 13 rows): every page is a product card, no
  cover. p04 is the only page with two prices on one card — the same Luminarc plate as غويط ١٨ سم at
  62.00/74.00 and مسطح ٢٥ سم at 65.00/76.00 — so it is two rows with the box split at the panel
  midpoint, each holding its own price badge. p05 prints «طبق رمادي لومينارك (١٨سم)» at 63.00/76.00,
  a third price for an 18 cm plate one page after p04's 62.00: both are printed, both are kept, and
  the site shows the two as separate rows. All twelve pages are housewares, so no row carries a
  sizeValue or a unit price (the printed sizes are specs, not comparable quantities).
- `awlad-ragab/happy-new-year-offers` (17 pages, 96 rows): p01 is the cover (dates, QR, hotlines)
  and carries no card. Pages 2-17 are 96 product cards (4+4, 3+4, 4+4, 4+1, 4+5, 4+0, 3+3, 4+4,
  4+3, 3+2, 2+2, 2+2, 3+2, 3+3, 3+2, 3+2). The flyer prints some zeros as dots («٤.. جم»), so 11
  rows carry no size and no unit price rather than a guessed one; where the pack photo printed the
  weight in Latin (MAZAGHY 400g, Lipton 100 TEA BAGS / 25) the size comes from the photo.
