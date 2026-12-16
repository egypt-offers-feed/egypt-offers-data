# -*- coding: utf-8 -*-
"""Al Rayah Hello Winter p22 (grocery/drinks): 24 rows, per-card boxes from 5% grid overlays.
Held back (uncertain, needs approval): the 99.95/120.75 Nescafe card (no readable name/size)
and the 8.00/10.95 Nestle water card (caption ambiguous)."""
import json

OUT = "offers.json"
STORE = "الراية ماركت"
SRC_WEB = "https://www.wowdeals.me/eg/alrayah-market/catalogs/hello-winter-16-december"
DIR = "magazines/alrayah-market/hello-winter-16-december"
START, END = "2026-12-16", "2026-12-26"
DATETEXT = "من ١٦ إلى ٢٦ ديسمبر ٢٠٢٦ (Hello Winter)"
PAGE = 22

DATA = [
 ("مدور رومي / مدور دجاج / لحم بقري مدخن ٢٠٠ جم", 93.95, None, "٢٠٠ جم", 200.0, 'g', "لحوم باردة", (12.0, 26.5, 72.0, 20.5)),
 ("لانشون بقري قطع بسطرمة / قطع لحم ٢٠٠ جم", 76.4, None, "٢٠٠ جم", 200.0, 'g', "لحوم باردة", (4.0, 47.0, 40.0, 18.0)),
 ("بيف قاشر ٢٠٠ جم", 46.0, None, "٢٠٠ جم", 200.0, 'g', "لحوم باردة", (52.0, 47.0, 33.0, 18.0)),
 ("لانشون بقري / لانشون دجاج سادة - زيتون - فلفل اسود ٢٠٠ جم", 62.95, None, "٢٠٠ جم", 200.0, 'g', "لحوم باردة", (4.0, 69.0, 47.0, 19.0)),
 ("سلامي مدخن ٢٠٠ جم", 93.59, None, "٢٠٠ جم", 200.0, 'g', "لحوم باردة", (54.0, 68.0, 33.0, 20.0)),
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
