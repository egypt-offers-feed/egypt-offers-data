import json

SRC_WEB = "https://www.wowdeals.me/eg/hyper-one/catalogs/mobile-christmas-savings-16-december"
DIR = "magazines/hyper-one/mobile-christmas-savings-16-december"
START, END = "2026-12-16", "2026-12-25"
DATETEXT = "من ١٦ إلى ٢٥ ديسمبر ٢٠٢٦ (عروض الموبايل - الكريسماس)"

C3 = [(5.0, 33.5), (36.5, 65.5), (68.5, 96.5)]
C3L = [(3.0, 32.5), (35.5, 65.0), (68.0, 97.0)]
C2 = [(9.0, 43.5), (56.0, 90.5)]
C2B = [(8.5, 43.5), (56.5, 90.5)]
C2C = [(6.0, 44.5), (49.5, 90.5)]
C3B = [(4.0, 32.0), (36.5, 64.0), (68.0, 96.0)]
C3C = [(3.0, 33.0), (35.0, 65.0), (67.0, 97.0)]

GRID = {
    2: (C3, [(11.5, 52.5), (56.5, 98.0)]),
    3: (C3, [(11.5, 52.5), (57.0, 98.0)]),
    4: (C2, [(9.0, 52.0), (54.0, 98.0)]),
    5: (None, None),
    6: (None, None),
    7: (C3L, [(11.0, 52.5), (58.0, 97.5)]),
}
GRID5 = {1: (C2B, (8.0, 52.0)), 2: (C3B, (55.5, 98.0))}
GRID6 = {1: (C2C, (13.5, 52.0)), 2: (C3C, (57.5, 94.5))}

ROWS = [
    (2, 1, 1, "MOBILE SAMSUNG S26 ULTRA (12+ 256GB)", 73500, 79300),
    (2, 1, 2, "MOBILE SAMSUNG S26 ULTRA (12+ 512GB)", 85999, 90500),
    (2, 1, 3, "MOBILE SAMSUNG S26+ 12+ 256GB", 54999, 67800),
    (2, 2, 1, "MOBILE SAMSUNG A27 5G (8/ 128GB)", 20499, 22450),
    (2, 2, 2, "MOBILE SAMSUNG A27 5G (8/ 256GB)", 24399, 26800),
    (2, 2, 3, "MOBILE SAMSUNG A18 4G (8+ 256GB )", 20999, 22999),
    (3, 1, 1, "MOBILE SAMSUNG A07s (4+ 64GB)", 8999, 9270),
    (3, 1, 2, "MOBILE SAMSUNG A08 (4+ 64GB)", 9499, 10380),
    (3, 1, 3, "MOBILE SAMSUNG A08 (4+ 128GB)", 11499, 12620),
    (3, 2, 1, "MOBILE SAMSUNG A18 4G 4+ 128GB", 13399, 14240),
    (3, 2, 2, "MOBILE SAMSUNG A08 (6+ 128GB)", 13499, 14760),
    (3, 2, 3, "MOBILE SAMSUNG A18 4G (6+ 128GB )", 15299, 16470),
    (4, 1, 1, "MOBILE VIVO Y31D 6+ 128GB", 13499, 15899),
    (4, 1, 2, "MOBILE VIVO Y500 6+ 256GB", 17999, 18999),
    (4, 2, 1, "MOBILE VIVO Y500 8+ 256GB", 19999, 20999),
    (4, 2, 2, "MOBILE VIVO Y31D (6+ 256GB)", 15499, 16899),
    (5, 1, 1, "MOBILE OPPO A6x(4+ 128)", 11999, 12499),
    (5, 1, 2, "MOBILE OPPO A6 5G (8+256GB)", 19999, 20999),
    (5, 2, 1, "MOBILE OPPOReno15F 5G (8+256GB)", 28999, 31999),
    (5, 2, 2, "MOBILE Infinix SMART 20 (4+128GB)", 9299, 9499),
    (5, 2, 3, "MOBILE Honor Play 20A (4GB+64GB)", 8299, 8499),
    (6, 1, 1, "PRINTER CANON G2420 IJ MFP PIXMA", 6950, 7399),
    (6, 1, 2, "Printer Canon Pixma 5340 +1 Paper", 3199, 3499),
    (6, 2, 1, "PRINTER CANON PIXMA G3410", 6999, 7499),
    (6, 2, 2, "PRINTER Canon PIXMA G3470 Series", 9199, 9999),
    (6, 2, 3, "PRINTER CANON PIXMA G3430 WIFI 3*1", 7299, 7999),
    (7, 1, 1, "MONITOR SAMSUNG 27 G5180 27-HZ IPS QHD", 11500, 12500),
    (7, 1, 2, "LAP LENOVO IP 3 15IRU8/I3-1315U/8G/512G", 26500, 29999),
    (7, 1, 3, "LAP HP 13420H I5512/SSD/8G/RTX3050 6G", 55300, 60000),
    (7, 2, 1, "LAP VIVOBOOK 15I5 120U/8GB/512GB/W/11", 33600, 36000),
    (7, 2, 2, "LAP ACER V15 I713620/H/3050 6G/16G/512G", 63250, 70000),
    (7, 2, 3, "LAP DELL 15250 I3 100U,8GBR4/512GB/1YR", 28000, 30000),
]


def box(page, row, col):
    if page in (5, 6):
        cols, y = (GRID5 if page == 5 else GRID6)[row]
        x0, x1 = cols[col - 1]
        return [round(max(1.0, x0 - 3.5), 1), y[0], x1, y[1]]
    cols, ys = GRID[page]
    x0, x1 = cols[col - 1]
    y0, y1 = ys[row - 1]
    return [round(max(1.0, x0 - 3.5), 1), y0, x1, y1]


out = []
for (page, row, col, name, price, old) in ROWS:
    out.append({
        "id": "hyperone-xmas-p%02d-%d%d" % (page, row, col),
        "store": "هايبر وان",
        "name": name,
        "price": price,
        "oldPrice": old,
        "startDate": START,
        "endDate": END,
        "dateText": DATETEXT,
        "endType": "date",
        "category": "إلكترونيات",
        "size": "",
        "sizeValue": None,
        "sizeUnit": None,
        "unitBasis": None,
        "unitType": None,
        "unitPrice": None,
        "packCount": None,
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
