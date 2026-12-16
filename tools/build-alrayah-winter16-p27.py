# -*- coding: utf-8 -*-
"""Al Rayah Hello Winter p27 (grocery/drinks): 24 rows, per-card boxes from 5% grid overlays.
Held back (uncertain, needs approval): the 99.95/120.75 Nescafe card (no readable name/size)
and the 8.00/10.95 Nestle water card (caption ambiguous)."""
import json

OUT = "offers.json"
STORE = "الراية ماركت"
SRC_WEB = "https://www.wowdeals.me/eg/alrayah-market/catalogs/hello-winter-16-december"
DIR = "magazines/alrayah-market/hello-winter-16-december"
START, END = "2026-12-16", "2026-12-26"
DATETEXT = "من ١٦ إلى ٢٦ ديسمبر ٢٠٢٦ (Hello Winter)"
PAGE = 27

DATA = [
 ("كوكي بيف هوت دوج ٣٠ قطعة", 4139.1, 4419.0, "كرتونة ١٨ × ٣٠ قطعة", 540.0, 'pcs', "لحوم ودواجن وأسماك", (3.0, 29.0, 47.0, 47.0)),
 ("افانتي جبنه فيتا سادة ٥٠٠ جم", 1079.4, 1575.0, "كرتونة ١٢ × ٥٠٠ جم", 6000.0, 'g', "ألبان وأجبان", (50.0, 29.0, 47.0, 25.0)),
 ("تيميز كورن فليكس ٣٠٠ جم", 227.85, 269.85, "عرض ٣ × ٣٠٠ جم", 900.0, 'g', "بقالة", (50.0, 53.0, 47.0, 22.0)),
 ("كلوس اب معجون اسنان احمر / اخضر ١٠٠ مل", 515.4, 609.0, "كرتونة ١٢ × ١٠٠ مل", 1200.0, 'ml', "العناية الشخصية", (3.0, 74.0, 47.0, 24.0)),
 ("المطعم دقيق ١ كجم", 269.5, 299.5, "كرتونة ١٠ × ١ كجم", 10000.0, 'g', "مكرونة وأرز ودقيق", (50.0, 74.0, 47.0, 24.0)),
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
        if sv and su == "pcs":
            basis = "قطعة"
            up = round(price / sv, 2)
        if sv and su != "pcs" and sv > 50:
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
