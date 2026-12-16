# -*- coding: utf-8 -*-
"""Awlad Ragab "Merry Christmas" 10-23 December 2026 (wowdeals issue 375/273837).

Page images are Instagram squares (1080x1080), 6 cards per page in a 3x2 grid.
Sizes are only written when the caption is legible at 4x; the rest are left out
and listed for review rather than guessed.
"""
import json

OUT = "offers.json"
STORE = "أولاد رجب"
SRC_WEB = "https://www.wowdeals.me/eg/awlad-ragab/catalogs/merry-christmas-10-december"
DIR = "magazines/awlad-ragab/merry-christmas-10-december"
START, END = "2026-12-10", "2026-12-23"
DATETEXT = "من ١٠ إلى ٢٣ ديسمبر ٢٠٢٦ (Merry Christmas)"

COLS = [(1.7, 31.8), (35.0, 31.8), (68.3, 30.6)]
ROWS = [(15.3, 35.2), (53.5, 34.9)]

# (page, row, col, name, price, oldPrice, size, sizeValue, sizeUnit, category, printedDiscount)
DATA = [
    (2, 1, 1, "كلوس اب معجون اسنان منتول اخضر ٥٠ مل", 44.95, None, "٥٠ مل", 50.0, "ml", "العناية الشخصية", 25),
    (2, 1, 2, "ون كريم ازالة شعر حساس / عادي / عسل ٤٠ مل", 21.95, None, "٤٠ مل", 40.0, "ml", "العناية الشخصية", None),
    (2, 1, 3, "هانيسلك زيت لتساقط الشعر / لشعر ناعم ٥٠ مل", 71.95, None, "٥٠ مل", 50.0, "ml", "العناية الشخصية", None),
    (2, 2, 1, "اوريجنال هاند بلسم انواع ٥٠٠ مل", 37.95, None, "٥٠٠ مل", 500.0, "ml", "العناية الشخصية", None),
    (2, 2, 2, "دافو شاورجل انواع ١ لتر", 129.95, None, "١ لتر", 1000.0, "ml", "العناية الشخصية", None),
    (2, 2, 3, "ايفا كريم بشرة انواع ٧٠ جم", 61.95, None, "٧٠ جم", 70.0, "g", "العناية الشخصية", None),

    (3, 1, 1, "پانتين بلسم انواع ٣٦٠ مل", 164.95, None, "٣٦٠ مل", 360.0, "ml", "العناية الشخصية", None),
    (3, 1, 2, "دوف شامبو ٤٠٠ مل ضد تساقط الشعر", 149.95, None, "٤٠٠ مل", 400.0, "ml", "العناية الشخصية", None),
    (3, 1, 3, "هيد اند شولدرز شامبو انواع", 239.95, None, "", None, None, "العناية الشخصية", None),
    (3, 2, 1, "ڤاتيكا حنة انواع", 34.95, None, "", None, None, "العناية الشخصية", None),
    (3, 2, 2, "ڤاتيكا حمام كريم انواع", 79.95, None, "", None, None, "العناية الشخصية", None),
    (3, 2, 3, "هيركود جيل الترا هولد برطمان ٢٥٠ مل", 22.95, None, "٢٥٠ مل", 250.0, "ml", "العناية الشخصية", None),
]


def main():
    rows = json.load(open(OUT, encoding="utf-8"))
    have = {r["id"] for r in rows}
    added = 0
    for page, ri, ci, name, price, old, size, sv, su, cat, disc in DATA:
        rid = "ragab-xmas16-p%02d-%02d" % (page, (ri - 1) * 3 + ci)
        if rid in have:
            continue
        up = basis = utype = None
        # Owner rule 16 Dec 2026: a non-food item sized 50 g/ml or less carries no
        # unit price (per-kg numbers there are noise, not a comparison).
        small_nonfood = cat == "العناية الشخصية" and su in ("g", "ml") and sv and sv <= 50
        if sv and not small_nonfood:
            if su == "pcs":
                basis, utype, up = "قطعة", "عدد", round(price / sv, 2)
            else:
                basis = "لتر" if su == "ml" else "كجم"
                utype = "حجم" if su == "ml" else "وزن"
                up = round(price / (sv / 1000.0), 2)
        bx, bw = COLS[ci - 1]
        by, bh = ROWS[ri - 1]
        rows.append({
            "id": rid, "store": STORE, "name": name, "price": price, "oldPrice": old,
            "startDate": START, "endDate": END, "dateText": DATETEXT, "endType": "date",
            "category": cat, "image": "", "size": size, "alsoAt": [],
            "unitPrice": up, "unitBasis": basis, "unitType": utype,
            "sizeValue": sv, "sizeUnit": su,
            "srcPage": "%s/p%02d" % (DIR, page),
            "srcBox": [bx, by, bw, bh],
            "pageNo": page, "srcWeb": SRC_WEB, "flyerFile": "%s/p%02d.jpg" % (DIR, page),
            "printedDiscount": disc, "printedSavings": None,
        })
        added += 1
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(rows, fh, ensure_ascii=False, separators=(",", ":"))
    print("added %d total %d" % (added, len(rows)))


if __name__ == "__main__":
    main()
