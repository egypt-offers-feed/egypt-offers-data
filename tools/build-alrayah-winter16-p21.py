# -*- coding: utf-8 -*-
"""Al Rayah Hello Winter p21 (grocery/drinks): 24 rows, per-card boxes from 5% grid overlays.
Held back (uncertain, needs approval): the 99.95/120.75 Nescafe card (no readable name/size)
and the 8.00/10.95 Nestle water card (caption ambiguous)."""
import json

OUT = "offers.json"
STORE = "الراية ماركت"
SRC_WEB = "https://www.wowdeals.me/eg/alrayah-market/catalogs/hello-winter-16-december"
DIR = "magazines/alrayah-market/hello-winter-16-december"
START, END = "2026-12-16", "2026-12-26"
DATETEXT = "من ١٦ إلى ٢٦ ديسمبر ٢٠٢٦ (Hello Winter)"
PAGE = 21

DATA = [
 ("جبنة براميلي سادة / فلفل ٢٠٠ جم", 39.95, 41.95, "٢٠٠ جم", 200.0, 'g', "ألبان وأجبان", (4.5, 18.0, 19.0, 15.5)),
 ("جبنة شيدر مستورد ٢٠٠ جم", 89.95, 101.99, "٢٠٠ جم", 200.0, 'g', "ألبان وأجبان", (24.0, 18.0, 19.0, 15.5)),
 ("جبنة رومي شمع اكسترا ٢٠٠ جم", 89.95, 99.99, "٢٠٠ جم", 200.0, 'g', "ألبان وأجبان", (49.0, 18.0, 45.0, 31.0)),
 ("جبنة قريش ٢٠٠ جم", 21.95, 23.99, "٢٠٠ جم", 200.0, 'g', "ألبان وأجبان", (4.5, 33.5, 19.0, 15.0)),
 ("الجبنة الطرية ملح خفيف ٢٠٠ جم", 27.95, 32.99, "٢٠٠ جم", 200.0, 'g', "ألبان وأجبان", (24.0, 33.5, 19.0, 15.0)),
 ("افانتي جبنة فلمنك ٢٠٠ جم", 114.95, 119.0, "٢٠٠ جم", 200.0, 'g', "ألبان وأجبان", (4.5, 49.0, 19.0, 16.0)),
 ("افانتي جبنة شيدر انواع ٢٠٠ جم", 69.95, 78.59, "٢٠٠ جم", 200.0, 'g', "ألبان وأجبان", (24.0, 49.0, 19.0, 16.0)),
 ("افانتي جبنة براميلي سادة / فلفل / فيتا كريمه ٢٠٠ جم", 49.95, 50.99, "٢٠٠ جم", 200.0, 'g', "ألبان وأجبان", (49.0, 49.0, 19.0, 16.0)),
 ("جبنة كيري بالقشطة ٢٠٠ جم", 19.95, 20.99, "٢٠٠ جم", 200.0, 'g', "ألبان وأجبان", (69.0, 49.0, 26.0, 16.0)),
 ("تست بيور لانشون بقري / بالزيتون / بالفلفل ٢٠٠ جم", 52.95, 53.99, "٢٠٠ جم", 200.0, 'g', "لحوم باردة", (4.5, 65.0, 19.0, 16.0)),
 ("حلواني لانشون سادة / بهارات / زيتون ٢٠٠ جم", 74.95, 79.2, "٢٠٠ جم", 200.0, 'g', "لحوم باردة", (24.0, 65.0, 19.0, 16.0)),
 ("الفتح حلاوة سادة / شيكولاتة ٢٠٠ جم", 19.95, 22.99, "٢٠٠ جم", 200.0, 'g', "سكر وحلويات", (49.0, 65.0, 19.0, 16.0)),
 ("رويال جبنة جودة مستورد قرص كبير ٢٠٠ جم", 99.95, 104.99, "٢٠٠ جم", 200.0, 'g', "ألبان وأجبان", (69.0, 65.0, 26.0, 16.0)),
 ("رنجة هولاندي ممتازة ١ كجم", 169.95, 184.95, "١ كجم", 1000.0, 'g', "لحوم ودواجن وأسماك", (4.5, 81.0, 19.0, 16.0)),
 ("طراشي مشكل يوناني ٥٠٠ جم", 8.95, 10.13, "٥٠٠ جم", 500.0, 'g', "معلبات وعطارة", (24.0, 81.0, 19.0, 16.0)),
 ("زيتون اخضر حلقات سادة ٢٠٠ جم", 34.95, 45.45, "٢٠٠ جم", 200.0, 'g', "معلبات وعطارة", (49.0, 81.0, 19.0, 16.0)),
 ("علام بسطرمة بلدي بالثوم ٢٠٠ جم", 119.95, 129.99, "٢٠٠ جم", 200.0, 'g', "لحوم باردة", (69.0, 81.0, 26.0, 16.0)),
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
