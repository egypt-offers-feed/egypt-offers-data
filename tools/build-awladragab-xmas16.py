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
# p05 row 2 carries four cards instead of three.
COLS4 = [(2.3, 23.3), (26.1, 22.8), (49.4, 22.8), (73.2, 23.3)]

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
    (4, 1, 1, "اونا منظف وملمع زجاج + اونا منظف وملمع زجاج غيار", 54.95, None, "", None, None, "منظفات", None),
    (4, 1, 2, "دافو منظف حمامات ٥٠٠ مل", 47.95, None, "٥٠٠ مل", 500.0, "ml", "منظفات", None),
    (4, 1, 3, "موبيليكس ملمع استانتلس اسبري ٤٥٠ مل", 42.95, None, "٤٥٠ مل", 450.0, "ml", "منظفات", None),
    (4, 2, 1, "كلوركس مناديل مبلله مطهره ليمون / فريش", 34.95, None, "", None, None, "منظفات", None),
    (4, 2, 2, "الويز انتعاش الالوفيرا ٨ فوطة ماكسى طويله / طويل جدا", 29.95, None, "٨ فوطة", 8.0, "pcs", "منظفات", None),
    (4, 2, 3, "ديلفا مطبخ اقتصادي ٦ رول", 74.95, None, "٦ رول", 6.0, "pcs", "منظفات", None),
    (5, 1, 1, "فومو مسحوق غسالات عادية", 36.95, None, "", None, None, "منظفات", None),
    (5, 1, 2, "اريال جل ملابس ٢.٥ كجم", 224.95, None, "٢.٥ كجم", 2500.0, "g", "منظفات", None),
    (5, 1, 3, "برسيل مسحوق اتوماتيك عرض", 194.95, None, "", None, None, "منظفات", None),
    (5, 2, 1, "موبيليكس متعدد الاغراض اسبري ٤٥٠ مل", 42.95, None, "٤٥٠ مل", 450.0, "ml", "منظفات", None),
    (5, 2, 2, "دافو مذيب دهون انواع ليمون / أوريجنال / لافندر", 54.95, None, "", None, None, "منظفات", None),
    (5, 2, 3, "فاست سائل اطباق ليمون اصفر / اخضر ٤ لتر", 99.95, None, "٤ لتر", 4000.0, "ml", "منظفات", None),
    (5, 2, 4, "جرين منعم ومعطر ملابس بنك / بلو ٣ لتر", 129.95, None, "٣ لتر", 3000.0, "ml", "منظفات", None),
    (6, 1, 1, "ارابيا بن محوج غامق / وسط / فاتح ١٠٠ جرام", 74.95, None, "١٠٠ جرام", 100.0, "g", "مشروبات", None),
    (6, 1, 2, "ارابيا بن سادة غامق / وسط / فاتح ١٠٠ جرام", 64.95, None, "١٠٠ جرام", 100.0, "g", "مشروبات", None),
    (6, 1, 3, "العروسة شاي ناعم ٢٥٠ جرام", 51.95, None, "٢٥٠ جرام", 250.0, "g", "مشروبات", None),
    (6, 2, 1, "فانكيز كيك محشي شيكولاتة / كريمة / فراولة كبير", 8.95, None, "", None, None, "مشروبات", None),
    (6, 2, 2, "نسلة مياة معدنية ١.٥ لتر / ٤٠٠ مل كرتونة", 114.95, None, "", None, None, "مشروبات", None),
    (6, 2, 3, "مشروب طاقة بوم بوم ٢٥٠ مل", 24.95, None, "٢٥٠ مل", 250.0, "ml", "مشروبات", None),
    (7, 1, 1, "كلاسيك نسكافيه ظرف ٨ جرام", 4.45, None, "٨ جرام", 8.0, "g", "مشروبات", None),
    (7, 1, 2, "كلاسيك نسكافيه شيكولاتة / بندق / كراميل ٣ × ٨ جرام", 5.95, None, "٣ × ٨ جرام", 24.0, "g", "مشروبات", None),
    (7, 1, 3, "نسكافيه ريتش ٣ × ١١ جرام", 10.95, None, "٣ × ١١ جرام", 33.0, "g", "مشروبات", None),
    (7, 2, 1, "ليتون شاي ١٠٠ فتلة افضل شكل جديد", 109.95, None, "١٠٠ فتلة", 100.0, "pcs", "مشروبات", None),
    (7, 2, 2, "ليتون شاي ناعم ٢٥٠ جرام", 59.95, None, "٢٥٠ جرام", 250.0, "g", "مشروبات", None),
    (7, 2, 3, "نستله كوفي ميت ٤٠٠ جم", 179.95, None, "٤٠٠ جم", 400.0, "g", "مشروبات", None),
    (8, 1, 1, "هاينز كاتشب دوي باك ٥٥٠ جم", 21.95, None, "٥٥٠ جم", 550.0, "g", "بقالة", None),
    (8, 1, 2, "هاينز مايونيز دوي باك ٥٥٠ جم", 26.95, None, "٥٥٠ جم", 550.0, "g", "بقالة", None),
    (8, 1, 3, "مورانا طحينة سمسسم ٨٠٠ جرام", 84.95, None, "٨٠٠ جرام", 800.0, "g", "بقالة", None),
    (8, 2, 1, "امتنان عسل زهور الربيع ٤٥٠ جم", 69.95, None, "٤٥٠ جم", 450.0, "g", "بقالة", None),
    (8, 2, 2, "شانه عسل نحل نواره البرسيم ٤٥٠ جم", 99.95, None, "٤٥٠ جم", 450.0, "g", "بقالة", None),
    (8, 2, 3, "البوادي حلاوة ساده", 51.95, None, "", None, None, "بقالة", None),
    (8, 2, 4, "حلواني مربى تين / فراولة ٣٤٠ جرام", 36.95, None, "٣٤٠ جرام", 340.0, "g", "بقالة", None),
    (9, 1, 1, "صن رايز تونة قطع ١٤٠ جم", 44.99, None, "١٤٠ جم", 140.0, "g", "معلبات وعطارة", None),
    (9, 1, 2, "دولفين تونة مفتتة سهله بارد / حار", 44.95, None, "", None, None, "معلبات وعطارة", None),
    (9, 1, 3, "ماليزي سمن بطعم ورائحة الزبدة الفلاحي ٣٠٠ جم", 29.95, None, "٣٠٠ جم", 300.0, "g", "معلبات وعطارة", None),
    (9, 2, 1, "امريكانا فول مدمس سادة ٤٠٠ جم س*ف", 19.95, None, "٤٠٠ جم", 400.0, "g", "معلبات وعطارة", None),
    (9, 2, 2, "ابو عوف بهارات محشي / خضروات / حواوشي / برجر ٧٠ جرام", 29.95, None, "٧٠ جرام", 70.0, "g", "معلبات وعطارة", None),
    (9, 2, 3, "صن رايز تونة مفتتة ١٤٠ جم ستار / حار", 28.95, None, "١٤٠ جم", 140.0, "g", "معلبات وعطارة", None),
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
        cols = COLS4 if (page, ri) in ((5, 2), (8, 2)) else COLS
        bx, bw = cols[ci - 1]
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
