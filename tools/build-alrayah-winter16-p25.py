# -*- coding: utf-8 -*-
"""Al Rayah Hello Winter p25 (grocery/drinks): 24 rows, per-card boxes from 5% grid overlays.
Held back (uncertain, needs approval): the 99.95/120.75 Nescafe card (no readable name/size)
and the 8.00/10.95 Nestle water card (caption ambiguous)."""
import json

OUT = "offers.json"
STORE = "الراية ماركت"
SRC_WEB = "https://www.wowdeals.me/eg/alrayah-market/catalogs/hello-winter-16-december"
DIR = "magazines/alrayah-market/hello-winter-16-december"
START, END = "2026-12-16", "2026-12-26"
DATETEXT = "من ١٦ إلى ٢٦ ديسمبر ٢٠٢٦ (Hello Winter)"
PAGE = 25

DATA = [
 ("كباب حلة كندوز بلدي ١ كجم", 474.95, 524.95, "١ كجم", 1000.0, 'g', "لحوم ودواجن وأسماك", (2.0, 17.5, 24.0, 20.0)),
 ("لحم كندوز خضار ١ كجم", 329.95, 404.0, "١ كجم", 1000.0, 'g', "لحوم ودواجن وأسماك", (26.0, 17.5, 24.0, 20.0)),
 ("بتلو كندوز بلدي صافي ١ كجم", 494.95, 555.5, "١ كجم", 1000.0, 'g', "لحوم ودواجن وأسماك", (50.0, 17.5, 47.0, 40.0)),
 ("كبدة وقلب وكلوي كندوز ١ كجم", 499.95, 533.25, "١ كجم", 1000.0, 'g', "لحوم ودواجن وأسماك", (2.0, 38.0, 24.0, 19.0)),
 ("مفروم ممتاز بلدي ١ كجم", 379.95, 422.25, "١ كجم", 1000.0, 'g', "لحوم ودواجن وأسماك", (26.0, 38.0, 24.0, 19.0)),
 ("كبده امريكي ١ كجم", 199.95, 219.95, "١ كجم", 1000.0, 'g', "لحوم ودواجن وأسماك", (2.0, 58.0, 24.0, 19.0)),
 ("كباب حله امامي مستورد ١ كجم", 299.95, 314.95, "١ كجم", 1000.0, 'g', "لحوم ودواجن وأسماك", (26.0, 58.0, 24.0, 19.0)),
 ("كندوز خضار مستورد ١ كجم", 279.95, 331.75, "١ كجم", 1000.0, 'g', "لحوم ودواجن وأسماك", (50.0, 58.0, 22.0, 19.0)),
 ("سجق شرقي بلدي ١ كجم", 359.95, 404.0, "١ كجم", 1000.0, 'g', "لحوم ودواجن وأسماك", (72.0, 58.0, 26.0, 19.0)),
 ("شيش دجاج متبل ١ كجم", 164.95, 213.75, "١ كجم", 1000.0, 'g', "لحوم ودواجن وأسماك", (2.0, 78.0, 24.0, 19.0)),
 ("وراك بالعظم دجاج متبل ١ كجم", 104.95, 120.75, "١ كجم", 1000.0, 'g', "لحوم ودواجن وأسماك", (26.0, 78.0, 24.0, 19.0)),
 ("العابد بط فريش ١ كجم", 134.95, 139.75, "١ كجم", 1000.0, 'g', "لحوم ودواجن وأسماك", (50.0, 78.0, 48.0, 19.0)),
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
