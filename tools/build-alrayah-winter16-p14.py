# -*- coding: utf-8 -*-
"""Al Rayah Hello Winter p14 (grocery/drinks): 24 rows, per-card boxes from 5% grid overlays.
Held back (uncertain, needs approval): the 99.95/120.75 Nescafe card (no readable name/size)
and the 8.00/10.95 Nestle water card (caption ambiguous)."""
import json

OUT = "offers.json"
STORE = "الراية ماركت"
SRC_WEB = "https://www.wowdeals.me/eg/alrayah-market/catalogs/hello-winter-16-december"
DIR = "magazines/alrayah-market/hello-winter-16-december"
START, END = "2026-12-16", "2026-12-26"
DATETEXT = "من ١٦ إلى ٢٦ ديسمبر ٢٠٢٦ (Hello Winter)"
PAGE = 14

DATA = [
 ("الوطنية ستربس الدجاج سادة / حار / بالبابريكا ١٠٠٠ جم", 239.95, 274.95, "١٠٠٠ جم", 1000.0, "g", "مجمدات", (5.0, 26.0, 26.0, 26.0)),
 ("الوطنية ناجتس الدجاج سادة / حار / بالجبنة ١٠٠٠ جم", 162.95, 199.95, "١٠٠٠ جم", 1000.0, "g", "مجمدات", (32.0, 26.0, 34.0, 26.0)),
 ("الوطنية بانية الدجاج سادة / حار / بالباربكيو ١٠٠٠ جم", 174.95, 199.95, "١٠٠٠ جم", 1000.0, "g", "مجمدات", (62.0, 26.0, 36.0, 26.0)),
 ("الوطنية ميكس ١٠٠٠ جم", 166.95, 194.95, "١٠٠٠ جم", 1000.0, "g", "مجمدات", (6.0, 52.0, 26.0, 23.0)),
 ("الوطنية دبوس الدجاج ٧٥٠ جم", 134.95, 162.95, "٧٥٠ جم", 750.0, "g", "مجمدات", (38.0, 52.0, 27.0, 23.0)),
 ("الوطنية كوكتيل الدجاج ٤٠٠ جم", 94.95, 107.95, "٤٠٠ جم", 400.0, "g", "مجمدات", (74.0, 52.0, 24.0, 23.0)),
 ("الوطنية دجاج مقلي ١٢ قطعة", 174.95, 203.95, "١٢ قطعة", None, None, "مجمدات", (6.0, 76.0, 26.0, 21.0)),
 ("الوطنية كفتة الدجاج ٥٠٠ جم", 72.95, 79.95, "٥٠٠ جم", 500.0, "g", "مجمدات", (40.0, 76.0, 26.0, 21.0)),
 ("الوطنية برجر دجاج بالفسماط ٦ قطعة", 84.95, 99.95, "٦ قطعة", None, None, "مجمدات", (74.0, 76.0, 24.0, 21.0)),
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
