# egypt-offers-data

Public data only. No code, no personal data.

- offers.json: grocery and clothing offers in Egypt (fields: id, store, name, price, oldPrice, startDate, endDate, dateText, endType, category, image, size, alsoAt, unitPrice, unitBasis, srcPage, srcBox).
- stores.json: official store info (website, phone, delivery) as read from each store site; null means not verified.
- codes.json: store codes, cashback, discounts and installment offers, each with an announced end date (fields: type, store, source, bank, sourceName, code, title, howToUse, validTo, sourceUrl).

Files are replaced whenever new offers are published. Prices come from store flyers and official pages and may be out of date; check with the store.

## Image cut style (required)

Every product image is a crop of the WHOLE tile as printed on the flyer:

- the price badge at the top, including the struck-through old price when the flyer prints one
- the product photo in the middle
- the Arabic caption line under the product
- tight to the tile edges: no neighbouring tile, no page header, no footer, no logo panels

Not a product-only cutout on a whitened background. Applies to every store and every flyer.
Reference crops approved by Moataz: flyers/fl236.jpg tiles (مترو ماركت), December 2026.
