# -*- coding: utf-8 -*-
"""Al Rayah Hello Winter p23 (grocery/drinks): 24 rows, per-card boxes from 5% grid overlays.
Held back (uncertain, needs approval): the 99.95/120.75 Nescafe card (no readable name/size)
and the 8.00/10.95 Nestle water card (caption ambiguous)."""
import json

OUT = "offers.json"
STORE = "الراية ماركت"
SRC_WEB = "https://www.wowdeals.me/eg/alrayah-market/catalogs/hello-winter-16-december"
DIR = "magazines/alrayah-market/hello-winter-16-december"
START, END = "2026-12-16", "2026-12-26"
DATETEXT = "من ١٦ إلى ٢٦ ديسمبر ٢٠٢٦ (Hello Winter)"
PAGE = 23

DATA = [
 ("خليط فيجيتال عادي / حار ٥٠٠ جم", 30.0, 32.5, "٥٠٠ جم", 500.0, 'g', "بقالة", (3.0, 17.5, 25.0, 21.5)),
 ("ارز بلدي عريض ١ كجم", 31.95, 36.75, "١ كجم", 1000.0, 'g', "مكرونة وأرز ودقيق", (26.0, 17.5, 25.0, 21.5)),
 ("دقيق ابيض فاخر ١ كجم", 22.0, 28.0, "١ كجم", 1000.0, 'g', "مكرونة وأرز ودقيق", (50.0, 17.5, 47.0, 39.5)),
 ("شوفان ٥٠٠ جم", 36.0, 40.0, "٥٠٠ جم", 500.0, 'g', "بقالة", (3.0, 39.0, 23.0, 18.0)),
 ("حمص الشام ٥٠٠ جم", 55.0, 65.75, "٥٠٠ جم", 500.0, 'g', "بقالة", (26.0, 39.0, 25.0, 18.0)),
 ("كنوز كورن فليكس سادة ٢٠٠ جم", 24.75, 27.75, "٢٠٠ جم", 200.0, 'g', "بقالة", (3.0, 57.0, 22.0, 20.0)),
 ("كسبرة حصى / ناعم ١٠٠ جم", 14.0, 17.5, "١٠٠ جم", 100.0, 'g', "معلبات وعطارة", (26.0, 57.0, 22.0, 20.0)),
 ("فلفل اسود حصى / ناعم ١٠٠ جم", 45.0, 49.5, "١٠٠ جم", 100.0, 'g', "معلبات وعطارة", (50.0, 57.0, 22.0, 20.0)),
 ("عدس اصفر ٥٠٠ جم", 30.0, 31.0, "٥٠٠ جم", 500.0, 'g', "بقالة", (72.0, 57.0, 25.0, 20.0)),
 ("الوادي بلح طري فاخر ٥٠٠ جم", 42.5, 60.0, "٥٠٠ جم", 500.0, 'g', "بقالة", (3.0, 77.0, 46.0, 20.5)),
 ("مقرمشات فنكوش ملون ٢٥٠ جم", 17.5, 19.75, "٢٥٠ جم", 250.0, 'g', "بقالة", (50.0, 77.0, 22.0, 20.5)),
 ("توابل الشرق الاقصي ١٠٠ جم", 28.0, 30.5, "١٠٠ جم", 100.0, 'g', "معلبات وعطارة", (72.0, 77.0, 25.0, 20.5)),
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
