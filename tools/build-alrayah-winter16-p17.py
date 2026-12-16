# -*- coding: utf-8 -*-
"""Al Rayah Hello Winter p17 (grocery/drinks): 24 rows, per-card boxes from 5% grid overlays.
Held back (uncertain, needs approval): the 99.95/120.75 Nescafe card (no readable name/size)
and the 8.00/10.95 Nestle water card (caption ambiguous)."""
import json

OUT = "offers.json"
STORE = "الراية ماركت"
SRC_WEB = "https://www.wowdeals.me/eg/alrayah-market/catalogs/hello-winter-16-december"
DIR = "magazines/alrayah-market/hello-winter-16-december"
START, END = "2026-12-16", "2026-12-26"
DATETEXT = "من ١٦ إلى ٢٦ ديسمبر ٢٠٢٦ (Hello Winter)"
PAGE = 17

DATA = [
 ("المراعي جو مشروب زيادي توت / فراولة / خوخ / مانجو ٢٠٠ مل", 16.5, 19.95, "٢٠٠ مل", 200.0, 'ml', "ألبان وأجبان", (4.5, 18.0, 23.0, 18.0)),
 ("المراعي تريتس زيادي فراولة / مانجو / خوخ ١١٠ جم", 11.95, 14.0, "١١٠ جم", 110.0, 'g', "ألبان وأجبان", (26.5, 18.0, 23.0, 18.0)),
 ("المراعي زيادي يوناني بالفراولة / بالتوت ١٧٠ جم", 37.95, 44.0, "١٧٠ جم", 170.0, 'g', "ألبان وأجبان", (49.5, 18.0, 22.0, 18.0)),
 ("المراعي زيادي طبيعي / لايت ١٠٥ جم ٣+٩ قطعة", 89.95, 106.75, "١٠٥ جم ٣+٩ قطعة", 105.0, 'g', "ألبان وأجبان", (71.5, 18.0, 25.0, 18.0)),
 ("المراعي جبنة مربعات ٦ قطعة", 65.95, 79.95, "٦ قطعة", None, None, "ألبان وأجبان", (4.5, 38.0, 23.0, 18.0)),
 ("دومتي جبنة اسطمبولي / فيتا تترابت ٥٠٠ جم", 54.95, 59.95, "٥٠٠ جم", 500.0, 'g', "ألبان وأجبان", (26.5, 38.0, 23.0, 18.0)),
 ("المراعي زبدة غير مملحة ٤٠٠ جم", 194.95, 274.0, "٤٠٠ جم", 400.0, 'g', "ألبان وأجبان", (49.5, 38.0, 22.0, 18.0)),
 ("المراعي كريمة خفق / طهي ٥٠٠ مل", 58.95, 70.5, "٥٠٠ مل", 500.0, 'ml', "ألبان وأجبان", (71.5, 38.0, 25.0, 18.0)),
 ("لامدي مش بالشطة ٤٠٠ جم", 49.95, 65.75, "٤٠٠ جم", 400.0, 'g', "ألبان وأجبان", (4.5, 58.0, 23.0, 18.0)),
 ("الفراولة جبن مثلثات نباتي ٨ قطعة", 18.95, 22.95, "٨ قطعة", None, None, "ألبان وأجبان", (26.5, 58.0, 23.0, 18.0)),
 ("لامدي تترابك فيتا ٥٠٠ جم", 23.95, 31.95, "٥٠٠ جم", 500.0, 'g', "ألبان وأجبان", (49.5, 58.0, 22.0, 18.0)),
 ("المراعي جبنة مثلثات مطبوخة ١٦ قطعة ٤٢٠ جم", 64.95, 77.75, "١٦ قطعة ٤٢٠ جم", 420.0, 'g', "ألبان وأجبان", (71.5, 58.0, 25.0, 18.0)),
 ("أفانتي جبن أنواع تاسن طبيعي ٤٥٠ جم", 119.95, 146.5, "٤٥٠ جم", 450.0, 'g', "ألبان وأجبان", (4.5, 77.5, 23.0, 18.5)),
 ("أفانتي جبنة فيتا / براميلي / براميلي فلفل ٨٠٠ جم", 169.95, 232.75, "٨٠٠ جم", 800.0, 'g', "ألبان وأجبان", (26.5, 77.5, 23.0, 18.5)),
 ("هاي برو كوكتيل وكريمه / ميكس توت / فراولة ٦٠٠ جم", 59.95, 73.95, "٦٠٠ جم", 600.0, 'g', "ألبان وأجبان", (49.5, 77.5, 22.0, 18.5)),
 ("لامدي مشطة مائدة ١١٠ جم شفافة", 18.95, 19.95, "١١٠ جم", 110.0, 'g', "ألبان وأجبان", (71.5, 77.5, 25.0, 18.5)),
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
