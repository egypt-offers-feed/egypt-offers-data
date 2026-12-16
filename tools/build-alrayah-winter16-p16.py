# -*- coding: utf-8 -*-
"""Al Rayah Hello Winter p16 (grocery/drinks): 24 rows, per-card boxes from 5% grid overlays.
Held back (uncertain, needs approval): the 99.95/120.75 Nescafe card (no readable name/size)
and the 8.00/10.95 Nestle water card (caption ambiguous)."""
import json

OUT = "offers.json"
STORE = "الراية ماركت"
SRC_WEB = "https://www.wowdeals.me/eg/alrayah-market/catalogs/hello-winter-16-december"
DIR = "magazines/alrayah-market/hello-winter-16-december"
START, END = "2026-12-16", "2026-12-26"
DATETEXT = "من ١٦ إلى ٢٦ ديسمبر ٢٠٢٦ (Hello Winter)"
PAGE = 16

DATA = [
 ("كوكي دبوس دجاج ٧٠٠ جرام عادي", 189.95, 194.95, "٧٠٠ جرام", 700.0, "g", "مجمدات", (6.0, 24.0, 24.0, 26.0)),
 ("كوكي وجبة دجاج ١٢ قطعة عادي أو حار مع بطاطس", 249.95, 275.50, "١٢ قطعة", None, None, "مجمدات", (36.0, 24.0, 24.0, 26.0)),
 ("كوكي كرانشى بانيه ٢٠ قطعة عادي أو حار", 229.95, 234.95, "٢٠ قطعة", None, None, "مجمدات", (66.0, 24.0, 28.0, 26.0)),
 ("كوكي ناجتس الدجاج ٦٠ قطعة مع بطاطس مجانا", 289.95, 321.95, "٦٠ قطعة", None, None, "مجمدات", (6.0, 51.0, 24.0, 25.0)),
 ("كوكي أجنحة دجاج ٧٠٠ جرام عادي", 149.95, 152.95, "٧٠٠ جرام", 700.0, "g", "مجمدات", (36.0, 51.0, 24.0, 25.0)),
 ("كوكي تشيكن ستربس ١ كيلو عادي أو حار", 299.95, 324.95, "١ كيلو", 1000.0, "g", "مجمدات", (66.0, 51.0, 28.0, 25.0)),
 ("كوكي برجر دجاج ٨ قطع", 139.95, 155.75, "٨ قطع", None, None, "مجمدات", (14.0, 77.0, 26.0, 21.0)),
 ("كوكي بيف هوت دوج ٣٠ قطعة", 229.95, 242.95, "٣٠ قطعة", None, None, "مجمدات", (48.0, 77.0, 30.0, 21.0)),
]


def main():
    rows = json.load(open(OUT, encoding="utf-8"))
    have = {r["id"] for r in rows}
    added = 0
    for i, (name, price, old, size, sv, su, cat, box) in enumerate(DATA, 1):
        rid = "alrayah-w16-p%02d-%02d" % (PAGE, i)
        if rid in have:
            continue
        up = basis = None
        if sv and sv > 50:
            basis = "لتر" if su == "ml" else "كجم"
            up = round(price / (sv / 1000.0), 2)
        rows.append({
            "id": rid, "store": STORE, "name": name, "price": price, "oldPrice": old,
            "startDate": START, "endDate": END, "dateText": DATETEXT, "endType": "date",
            "category": cat, "image": "", "size": size, "alsoAt": [],
            "unitPrice": up, "unitBasis": basis, "sizeValue": sv, "sizeUnit": su,
            "srcPage": "%s/p%02d" % (DIR, PAGE),
            "srcBox": [round(b, 1) for b in box],
            "pageNo": PAGE, "srcWeb": SRC_WEB, "flyerFile": "%s/p%02d.jpg" % (DIR, PAGE),
            "printedDiscount": None, "printedSavings": None,
        })
        added += 1
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(rows, fh, ensure_ascii=False, separators=(",", ":"))
    print("added %d total %d" % (added, len(rows)))


if __name__ == "__main__":
    main()
