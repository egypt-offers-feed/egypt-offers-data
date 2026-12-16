# -*- coding: utf-8 -*-
"""Al Rayah Hello Winter p15 (grocery/drinks): 24 rows, per-card boxes from 5% grid overlays.
Held back (uncertain, needs approval): the 99.95/120.75 Nescafe card (no readable name/size)
and the 8.00/10.95 Nestle water card (caption ambiguous)."""
import json

OUT = "offers.json"
STORE = "الراية ماركت"
SRC_WEB = "https://www.wowdeals.me/eg/alrayah-market/catalogs/hello-winter-16-december"
DIR = "magazines/alrayah-market/hello-winter-16-december"
START, END = "2026-12-16", "2026-12-26"
DATETEXT = "من ١٦ إلى ٢٦ ديسمبر ٢٠٢٦ (Hello Winter)"
PAGE = 15

DATA = [
 ("شهرزاد خضار مشكل ٤٠٠ جم", 18.50, 22.75, "٤٠٠ جم", 400.0, "g", "مجمدات", (5.0, 18.0, 22.0, 15.5)),
 ("شهرزاد بامية زيرو ٤٠٠ جم", 41.95, 45.00, "٤٠٠ جم", 400.0, "g", "مجمدات", (26.0, 18.0, 22.0, 15.5)),
 ("شهرزاد ملوخية ٤٠٠ جم", 12.50, 18.75, "٤٠٠ جم", 400.0, "g", "مجمدات", (49.0, 18.0, 22.0, 15.5)),
 ("التوالى الشرقية برجر بيف ٣٠ قطعة (زيادة ٢٠٪ مجانا)", 139.95, 152.95, "٣٠ قطعة", None, None, "مجمدات", (72.0, 18.0, 24.0, 32.0)),
 ("سكاي جمبري صغير ٤٠٠ جم", 294.95, 365.95, "٤٠٠ جم", 400.0, "g", "مجمدات", (5.0, 34.0, 22.0, 16.0)),
 ("عشرة على عشرة سبيط ٤٠٠ جم", 139.95, 152.50, "٤٠٠ جم", 400.0, "g", "مجمدات", (26.0, 34.0, 22.0, 16.0)),
 ("عشرة على عشرة كلمارى ٤٠٠ جم", 139.95, 150.75, "٤٠٠ جم", 400.0, "g", "مجمدات", (49.0, 34.0, 22.0, 16.0)),
 ("تشيكيتا ستربسو عادي / حار ٩٠٠ جم", 189.95, 248.95, "٩٠٠ جم", 900.0, "g", "مجمدات", (5.0, 50.0, 22.0, 16.0)),
 ("الوطنية ناجتس الدجاج ٤٠٠ جم", 94.95, 107.95, "٤٠٠ جم", 400.0, "g", "مجمدات", (26.0, 50.0, 22.0, 16.0)),
 ("ميتكو هوت دوج ١ كجم", 211.95, 254.95, "١ كجم", 1000.0, "g", "مجمدات", (49.0, 50.0, 22.0, 16.0)),
 ("ميتكو برجر جامبو ٦٠٠ جم", 159.95, 199.00, "٦٠٠ جم", 600.0, "g", "مجمدات", (72.0, 50.0, 24.0, 16.0)),
 ("أشهى كفتة بقري ٩٠٠ جم", 129.95, 162.50, "٩٠٠ جم", 900.0, "g", "مجمدات", (5.0, 66.0, 22.0, 14.5)),
 ("كوكي ناجتس كرانشي ٤٠٠ جم ٢٠ قطعة", 121.95, 149.95, "٤٠٠ جم", 400.0, "g", "مجمدات", (26.0, 66.0, 22.0, 14.5)),
 ("كوكي ناجتس ١.٢٥ كجم ٦٠ قطعة", 289.95, 324.95, "١.٢٥ كجم", 1250.0, "g", "مجمدات", (49.0, 66.0, 22.0, 14.5)),
 ("كوكي بانية كرنشي ٦٠ قطعة بارد / حار", 159.95, 165.95, "٦٠ قطعة", None, None, "مجمدات", (72.0, 66.0, 24.0, 14.5)),
 ("كوكي كبد وقوانص ٩٠٠ جم", 34.95, 50.50, "٩٠٠ جم", 900.0, "g", "مجمدات", (5.0, 81.5, 22.0, 15.5)),
 ("الوطنية دجاج ٩٥٠ - ١٠٠٠ جم", 144.95, 191.95, "٩٥٠ - ١٠٠٠ جم", 950.0, "g", "مجمدات", (26.0, 81.5, 22.0, 15.5)),
 ("العابد صدور بط مجمد ١ كجم", 127.95, 136.95, "١ كجم", 1000.0, "g", "مجمدات", (49.0, 81.5, 22.0, 15.5)),
 ("ديك رومي مجمد ١ كجم", 279.95, 289.95, "١ كجم", 1000.0, "g", "مجمدات", (72.0, 81.5, 24.0, 15.5)),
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
