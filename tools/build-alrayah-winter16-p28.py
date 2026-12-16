# -*- coding: utf-8 -*-
"""Al Rayah Hello Winter p28 (grocery/drinks): 24 rows, per-card boxes from 5% grid overlays.
Held back (uncertain, needs approval): the 99.95/120.75 Nescafe card (no readable name/size)
and the 8.00/10.95 Nestle water card (caption ambiguous)."""
import json

OUT = "offers.json"
STORE = "الراية ماركت"
SRC_WEB = "https://www.wowdeals.me/eg/alrayah-market/catalogs/hello-winter-16-december"
DIR = "magazines/alrayah-market/hello-winter-16-december"
START, END = "2026-12-16", "2026-12-26"
DATETEXT = "من ١٦ إلى ٢٦ ديسمبر ٢٠٢٦ (Hello Winter)"
PAGE = 28

DATA = [
 ("دانون طبيعي ١ كوب ٨٥ جم", 47.0, 50.5, "١ كوب × ٨٥ جم", 85.0, 'g', "ألبان وأجبان", (3.0, 29.0, 30.0, 24.0)),
 ("جبنة فلمنك رويال ايدام ٢٠٠ جم", 114.95, 130.65, "٢٠٠ جم", 200.0, 'g', "ألبان وأجبان", (35.0, 29.0, 30.0, 24.0)),
 ("شيفي ميكس خلطة الحواوشي ١٠٠ جم", 26.0, 27.25, "١٠٠ جم", 100.0, 'g', "بقالة", (67.0, 29.0, 30.0, 24.0)),
 ("ريحانة سكر ١ كجم", 35.5, 36.5, "١ كجم", 1000.0, 'g', "سكر وحلويات", (3.0, 51.5, 30.0, 23.5)),
 ("كوكي برجر دجاج ٨ قطعة", 139.95, 155.75, "٨ قطعة", 8.0, 'pcs', "مجمدات", (35.0, 51.5, 30.0, 23.5)),
 ("ستانبل سمبوسك لحمة / جبنة / ورق عنب ٦٠٠ جم", 139.95, 154.95, "٦٠٠ جم", 600.0, 'g', "مجمدات", (67.0, 51.5, 30.0, 23.5)),
 ("ماستر وان كوب كرتون ٩ اونز × ٥٠ قطعة", 34.95, 63.0, "٩ اونز × ٥٠ قطعة", 50.0, 'pcs', "مناديل وورقيات", (3.0, 75.0, 30.0, 22.0)),
 ("هاريبك منطف تواليت ٤٥٠ مل", 99.95, 120.5, "٤٥٠ مل", 450.0, 'ml', "منطفات المنزل", (35.0, 75.0, 30.0, 22.0)),
 ("ريحانة عدس بجبة ٥٠٠ جم", 59.95, 65.0, "٥٠٠ جم", 500.0, 'g', "بقالة", (67.0, 75.0, 30.0, 22.0)),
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
