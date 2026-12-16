# -*- coding: utf-8 -*-
"""Al Rayah Hello Winter p26 (grocery/drinks): 24 rows, per-card boxes from 5% grid overlays.
Held back (uncertain, needs approval): the 99.95/120.75 Nescafe card (no readable name/size)
and the 8.00/10.95 Nestle water card (caption ambiguous)."""
import json

OUT = "offers.json"
STORE = "الراية ماركت"
SRC_WEB = "https://www.wowdeals.me/eg/alrayah-market/catalogs/hello-winter-16-december"
DIR = "magazines/alrayah-market/hello-winter-16-december"
START, END = "2026-12-16", "2026-12-26"
DATETEXT = "من ١٦ إلى ٢٦ ديسمبر ٢٠٢٦ (Hello Winter)"
PAGE = 26

DATA = [
 ("زبدة نيوزيلاندي طبيعي مستوردة ٢٠٠ جم", 99.95, 129.99, "٢٠٠ جم", 200.0, 'g', "ألبان وأجبان", (5.0, 35.0, 44.0, 20.0)),
 ("اوراك رومي فريش ١ كجم", 159.95, 179.95, "١ كجم", 1000.0, 'g', "لحوم ودواجن وأسماك", (50.0, 35.0, 46.0, 20.0)),
 ("بدوي جلاش ٣٥٠ جم", 14.95, 18.75, "٣٥٠ جم", 350.0, 'g', "مجمدات", (5.0, 55.0, 44.0, 20.0)),
 ("دانون زيادي طبيعي ١٢ كوب ٨٥ جم", 84.95, 95.0, "١٢ كوب × ٨٥ جم", 1020.0, 'g', "ألبان وأجبان", (50.0, 55.0, 46.0, 20.0)),
 ("فريدا معطر جو ٤٦٠ مل", 69.95, 79.5, "٤٦٠ مل", 460.0, 'ml', "منظفات المنزل", (5.0, 75.0, 44.0, 21.0)),
 ("هارفست صلصة طحينة ٨٠٠ جم", 69.95, 82.0, "٨٠٠ جم", 800.0, 'g', "معلبات وعطارة", (50.0, 75.0, 46.0, 21.0)),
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
