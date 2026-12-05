# egypt-offers-data

Public data only. No code, no personal data.

- offers.json: grocery and clothing offers in Egypt (fields: id, store, name, price, oldPrice, startDate, endDate, dateText, endType, category, image, size, alsoAt, unitPrice, unitBasis, srcPage, srcBox).
- stores.json: official store info (website, phone, delivery) as read from each store site; null means not verified.
- codes.json: store codes, cashback, discounts and installment offers, each with an announced end date (fields: type, store, source, bank, sourceName, code, title, howToUse, validTo, sourceUrl).

Files are replaced whenever new offers are published. Prices come from store flyers and official pages and may be out of date; check with the store.
