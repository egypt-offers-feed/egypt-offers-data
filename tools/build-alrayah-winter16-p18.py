# -*- coding: utf-8 -*-
"""Al Rayah Hello Winter p18 (grocery/drinks): 24 rows, per-card boxes from 5% grid overlays.
Held back (uncertain, needs approval): the 99.95/120.75 Nescafe card (no readable name/size)
and the 8.00/10.95 Nestle water card (caption ambiguous)."""
import json

OUT = "offers.json"
STORE = "الراية ماركت"
SRC_WEB = "https://www.wowdeals.me/eg/alrayah-market/catalogs/hello-winter-16-december"
DIR = "magazines/alrayah-market/hello-winter-16-december"
START, END = "2026-12-16", "2026-12-26"
DATETEXT = "من ١٦ إلى ٢٦ ديسمبر ٢٠٢٦ (Hello Winter)"
PAGE = 18

DATA = [
 ("دومتي عبوات ٤٠٠ جم طبيعي", 132.95, 139.95, "٤٠٠ جم", 400.0, 'g', "ألبان وأجبان", (5.0, 31.0, 28.0, 20.0)),
 ("دومتي كريم ٤٠٠ جم", 161.95, 169.95, "٤٠٠ جم", 400.0, 'g', "ألبان وأجبان", (32.0, 31.0, 31.0, 20.0)),
 ("دومتي ملح خفيف ٥٠٠ جم طبيعي", 234.95, 244.95, "٥٠٠ جم", 500.0, 'g', "ألبان وأجبان", (64.0, 31.0, 30.0, 20.0)),
 ("دومتي موزريلا ٥٠٠ جم", 199.95, 204.95, "٥٠٠ جم", 500.0, 'g', "ألبان وأجبان", (4.0, 52.0, 32.0, 21.0)),
 ("دومتي موزريلا لايت ٨٠٠ جم", 159.95, 169.95, "٨٠٠ جم", 800.0, 'g', "ألبان وأجبان", (32.0, 52.0, 34.0, 21.0)),
 ("دومتي موزريلا جولد ٨٠٠ جم طبيعي", 159.95, 169.95, "٨٠٠ جم", 800.0, 'g', "ألبان وأجبان", (64.0, 52.0, 30.0, 21.0)),
 ("دومتي جولد ٥٠٠ جم طبيعي", 91.95, 101.95, "٥٠٠ جم", 500.0, 'g', "ألبان وأجبان", (4.0, 74.0, 28.0, 22.0)),
 ("دومتي اوريجينال ٥٠٠ جم", 54.95, 59.95, "٥٠٠ جم", 500.0, 'g', "ألبان وأجبان", (31.0, 74.0, 30.0, 22.0)),
 ("دومتي موزريلا ٨٠٠ جم", 99.95, 102.95, "٨٠٠ جم", 800.0, 'g', "ألبان وأجبان", (63.0, 74.0, 31.0, 22.0)),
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
