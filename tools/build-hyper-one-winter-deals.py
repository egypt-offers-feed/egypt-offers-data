import json

SRC_WEB = "https://www.wowdeals.me/eg/hyper-one/catalogs/winter-deals"
DIR = "magazines/hyper-one/winter-deals"
START, END = "2026-12-20", "2026-12-31"
DATETEXT = "من ٢٠ إلى ٣١ ديسمبر ٢٠٢٦"

C3 = [(3.0, 32.0), (35.0, 65.0), (68.0, 97.0)]
C2 = [(6.0, 47.0), (52.0, 96.0)]

C3B = [(8.0, 35.0), (35.0, 64.0), (64.0, 91.0)]

GRID = {
    2: (C3, [(8.0, 52.0), (56.0, 98.0)]),
    3: (C3B, [(23.0, 58.0), (58.0, 93.0)]),
}

# (page, row, col, name, price, oldPrice, category, size, sizeValue, sizeUnit,
#  unitBasis, unitType, unitPrice, packCount)
ROWS = [
    (2, 1, 1, "MOBILE SAMSUNG A07s (4+ 64GB)", 8999, 9270, "إلكترونيات", "", None, None, None, None, None, None),
    (2, 1, 2, "MOBILE SAMSUNG A08 (4+ 64GB)", 9499, 10380, "إلكترونيات", "", None, None, None, None, None, None),
    (2, 1, 3, "MOBILE SAMSUNG A08 (4+ 128GB)", 11499, 12620, "إلكترونيات", "", None, None, None, None, None, None),
    (2, 2, 1, "MOBILE SAMSUNG A18 4G 4+ 128GB", 13399, 14240, "إلكترونيات", "", None, None, None, None, None, None),
    (2, 2, 2, "MOBILE SAMSUNG A08 (6+ 128GB)", 13499, 14760, "إلكترونيات", "", None, None, None, None, None, None),
    (2, 2, 3, "MOBILE SAMSUNG A18 4G (6+ 128GB)", 15299, 16470, "إلكترونيات", "", None, None, None, None, None, None),
    (3, 1, 1, "EARBUDS RECCI REP-W88", 999, 1200, "إلكترونيات", "", None, None, None, None, None, None),
    (3, 1, 2, "WIRELESS SPEAKER RECCI W40", 1999, 2200, "إلكترونيات", "", None, None, None, None, None, None),
    (3, 1, 3, "SMART WATCH JOYROOM FC3", 2699, 2900, "إلكترونيات", "", None, None, None, None, None, None),
    (3, 2, 1, "EARBUDS RECCI G600C PRO", 950, 1099, "إلكترونيات", "", None, None, None, None, None, None),
    (3, 2, 2, "EARBUDS RECCI REP-W99", 766, 850, "إلكترونيات", "", None, None, None, None, None, None),
    (3, 2, 3, "POWER BANK RECCI RPB-W38 10000MAH", 1399, 1599, "إلكترونيات", "", None, None, None, None, None, None),
]


def box(page, row, col):
    cols, ys = GRID[page]
    x0, x1 = cols[col - 1]
    y0, y1 = ys[row - 1]
    x = round(max(1.0, x0 - 1.5), 1)
    return [x, y0, round(x1 - x, 1), round(y1 - y0, 1)]


out = []
for (page, row, col, name, price, old, cat, size, sv, su, ub, ut, up, pc) in ROWS:
    out.append({
        "id": "hyperone-wd-p%02d-%d%d" % (page, row, col),
        "store": "هايبر وان",
        "name": name,
        "price": price,
        "oldPrice": old,
        "startDate": START,
        "endDate": END,
        "dateText": DATETEXT,
        "endType": "date",
        "category": cat,
        "size": size,
        "sizeValue": sv,
        "sizeUnit": su,
        "unitBasis": ub,
        "unitType": ut,
        "unitPrice": up,
        "packCount": pc,
        "srcPage": "%s/p%02d" % (DIR, page),
        "flyerFile": "%s/p%02d.jpg" % (DIR, page),
        "pageNo": page,
        "srcBox": box(page, row, col),
        "srcWeb": SRC_WEB,
        "image": "",
        "alsoAt": [],
    })

p = "offers.json"
d = json.load(open(p, encoding="utf-8"))
byid = {x["id"]: i for i, x in enumerate(d)}
add = []
for r in out:
    if r["id"] in byid:
        d[byid[r["id"]]] = r
    else:
        add.append(r)
d.extend(add)
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("rows built:", len(out), "added:", len(add), "total:", len(d))
