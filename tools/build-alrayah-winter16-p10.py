"""Al Rayah Hello Winter p10: Quality brand Christmas page, 10 rows from three magnified strips."""
import json

OUT = "offers.json"
STORE = "الراية ماركت"
SRC_WEB = "https://www.wowdeals.me/eg/alrayah-market/catalogs/hello-winter-16-december"
DIR = "magazines/alrayah-market/hello-winter-16-december"
START, END = "2026-12-16", "2026-12-26"
DATETEXT = "من ١٦ إلى ٢٦ ديسمبر ٢٠٢٦ (Hello Winter)"
# per-card boxes read off a 5%-labeled grid overlay (page has a red Christmas frame, so no
# white-band grid works here); order matches DATA row-major: 3 header cards, 4, then 3
BOXES = [
    (6.0, 28.0, 33.0, 46.0), (36.0, 28.0, 63.0, 46.0), (67.0, 28.0, 96.5, 46.0),
    (4.0, 46.5, 31.0, 63.5), (31.0, 46.5, 57.0, 63.5), (56.5, 46.5, 82.0, 63.5), (82.5, 46.5, 96.5, 63.5),
    (5.0, 66.0, 30.0, 88.0), (36.0, 66.0, 65.0, 88.0), (66.0, 66.0, 96.5, 88.0),
]
PAGE = 10

# (row, col, variant, name, price, oldPrice, size, sizeValue, sizeUnit, category)
DATA = [
    (1, 1, "", "دايموند شوكولاتة كاكاو خام ٨٠ جم", 81.95, 96.50, "٨٠ جم", 80.0, "g", "سكر وحلويات"),
    (1, 2, "", "كوالتي مكسرات مشكلة ١٣٠ جم", 189.95, 227.75, "١٣٠ جم", 130.0, "g", "بقالة"),
    (1, 3, "", "كوالتي شرائح أناناس ٨٥٠ جم", 154.95, 175.00, "٨٥٠ جم", 850.0, "g", "بقالة"),
    (2, 1, "", "كوالتي كوكيز فانيليا بقطع الشوكولاتة ٦ قطع", 30.95, 36.95, "٦ قطع", None, None, "سكر وحلويات"),
    (2, 2, "", "كوالتي كوكيز شوكولاتة بقطع الشوكولاتة ٦ قطع", 30.95, 36.95, "٦ قطع", None, None, "سكر وحلويات"),
    (2, 3, "", "كوالتي أرز بسمتي تايلاندي فاخر ٩٠٠ جم", 85.00, 109.00, "٩٠٠ جم", 900.0, "g", "مكرونة وأرز ودقيق"),
    (2, 4, "", "كوالتي دقيق الحبة الكاملة ١ كيلو", 31.95, 35.95, "١ كجم", 1000.0, "g", "مكرونة وأرز ودقيق"),
    (3, 1, "", "كوالتي معمول تمر فاخر سادة علبة ١٢ قطعة", 65.00, 72.75, "١٢ قطعة", None, None, "سكر وحلويات"),
    (3, 2, "", "كوالتي تمر مغطى بالشوكولاتة البيضاء ١٢ قطعة", 57.95, 66.75, "١٢ قطعة", None, None, "سكر وحلويات"),
    (3, 3, "", "كوالتي تمر مغطى بالبيستاشيو ١٢ قطعة", 62.95, 73.25, "١٢ قطعة", None, None, "سكر وحلويات"),
]


def main():
    rows = json.load(open(OUT, encoding="utf-8"))
    have = {r["id"] for r in rows}
    added = 0
    for idx, (r, c, var, name, price, old, size, sv, su, cat) in enumerate(DATA):
        rid = "alrayah-w16-p%02d-%d%d%s" % (PAGE, r, c, var)
        if rid in have:
            continue
        x0, y0, x1, y1 = BOXES[idx]
        up = basis = None
        if sv and su and sv > 50:
            basis = {"g": "كجم", "ml": "لتر"}[su]
            up = round(price / (sv / 1000.0), 2)
        rows.append({
            "id": rid, "store": STORE, "name": name, "price": price, "oldPrice": old,
            "startDate": START, "endDate": END, "dateText": DATETEXT, "category": cat,
            "image": "", "size": size, "alsoAt": [], "unitPrice": up, "unitBasis": basis,
            "sizeValue": sv, "sizeUnit": su,
            "srcPage": "%s/p%02d" % (DIR, PAGE),
            "srcBox": [round(x0, 1), round(y0, 1), round(x1 - x0, 1), round(y1 - y0, 1)],
            "pageNo": PAGE, "srcWeb": SRC_WEB, "flyerFile": "%s/p%02d.jpg" % (DIR, PAGE),
            "printedDiscount": None, "printedSavings": None,
        })
        added += 1
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(rows, fh, ensure_ascii=False, separators=(",", ":"))
    print("added %d total %d" % (added, len(rows)))


if __name__ == "__main__":
    main()
