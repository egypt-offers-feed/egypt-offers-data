#!/usr/bin/env python3
"""lulu/monday-fresh-21-december: 15 rows over p01-p04 (4 pages).

Lulu «صفقات الاثنين الكنعشة» / Monday Fresh, one day only: every page prints
«21 DECEMBER 2026», so startDate = endDate = 2026-12-21. No branch note and no
fine print in the footer (green strip reads «لولو صفقات الاثنين الكنعشة» only).

Layout: p01-p03 are a 2x2 grid (two cards per row); p04 has two cards in the top
row and a third card at the bottom whose product sits left of its price tag, so
its box is wider than a quarter page.

Prices are the red tag; oldPrice is the struck-through figure above it. The
printed «وفر» badge is kept in printedDiscount and the computed figure in
discountCalc; they agree on all 15 cards.
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'monday-fresh-21-december'
DIR = 'magazines/lulu/' + SLUG
KEY = 'lulu/' + SLUG
URL = 'https://www.wowdeals.me/eg/lulu/catalogs/monday-fresh'
DAY = '2026-12-21'
DATE_TEXT = '٢١ ديسمبر ٢٠٢٦ (Lulu Monday Fresh)'
STORE = 'لولو'

TL = [2.0, 30.0, 45.0, 30.0]
TR = [50.0, 30.0, 48.0, 30.0]
BL = [2.0, 60.0, 45.0, 30.0]
BR = [50.0, 60.0, 48.0, 30.0]
WIDE = [10.0, 60.0, 80.0, 30.0]      # p04 mandarin: product left, price tag right

# name, printed name, price, old, printed badge, page, box, category, size text,
# sizeValue, sizeUnit, unitBasis, unitType
ROWS = [
    ('تيست بيور لانشون بقري/دجاج متنوع', 'Taste Pure Beef/Chicken Luncheon Assorted 250 gm',
     67.95, 75.00, 9, 1, TL, 'لحوم باردة', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن'),
    ('بارميزان ايطالي', 'Italian Parmesan 250 gm',
     225.0, 275.00, 18, 1, TR, 'ألبان وأجبان', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن'),
    ('جبنة جرانا بادانو بارميزان', 'Italian Grana Padano Parmesan 250 gm',
     250.0, 300.00, 17, 1, BL, 'ألبان وأجبان', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن'),
    ('المرؤة مخلل مشكل مصري', 'ElMrwa Egyptn Mixed Pickle 1kg',
     25.95, 29.95, 13, 1, BR, 'معلبات وعطارة', '١ كجم', 1000, 'g', 'كجم', 'وزن'),

    ('مكرونة بالدجاج أو اللحمة', 'Pasta With Chicken /Meat 250gm',
     39.50, 49.90, 21, 2, TL, 'مأكولات طازجة', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن'),
    ('شيش طاووق مشوي', 'Grilled Sheesh Tawook 250gm',
     89.95, 140.00, 36, 2, TR, 'لحوم ودواجن وأسماك', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن'),
    ('كرواسون وسط بالزبدة', 'Croissant Butter 4pc',
     69.90, 89.00, 21, 2, BL, 'مخبوزات', '٤ قطع', 4, 'pcs', 'قطعة', 'عدد'),
    ('عيش فينو', 'Fino Bread 5pc',
     17.50, 24.90, 30, 2, BR, 'مخبوزات', '٥ قطع', 5, 'pcs', 'قطعة', 'عدد'),

    ('مكعبات لحم بقري بلدي بالدهن', 'Baladi Beef Cubes With fat 1kg',
     429.95, 489.95, 12, 3, TL, 'لحوم ودواجن وأسماك', '١ كجم', 1000, 'g', 'كجم', 'وزن'),
    ('لحم برجر أو كفتة بلدي', 'Baladi Beef Burger /Kofta 1kg',
     399.95, 449.00, 11, 3, TR, 'لحوم ودواجن وأسماك', '١ كجم', 1000, 'g', 'كجم', 'وزن'),
    ('سي فود مجمد مشكل', 'Frozen Sea Food Mix 1kg',
     86.95, 110.00, 21, 3, BL, 'مجمدات', '١ كجم', 1000, 'g', 'كجم', 'وزن'),
    ('جمبري طازج وسط', 'Fresh Shrimp Medium 1kg',
     449.95, 525.00, 14, 3, BR, 'لحوم ودواجن وأسماك', '١ كجم', 1000, 'g', 'كجم', 'وزن'),

    ('بطاطس تحمير', 'Potato for frying 1kg',
     29.95, 35.00, 14, 4, TL, 'خضار وفاكهة', '١ كجم', 1000, 'g', 'كجم', 'وزن'),
    ('بصل أحمر مصري', 'Onion Red Egyptian 1kg',
     24.95, 30.00, 17, 4, TR, 'خضار وفاكهة', '١ كجم', 1000, 'g', 'كجم', 'وزن'),
    ('يوسفي صيني', 'Mandarin China 1kg',
     19.95, 24.95, 20, 4, WIDE, 'خضار وفاكهة', '١ كجم', 1000, 'g', 'كجم', 'وزن'),
]


def build():
    out = []
    seen = {}
    for (name, printed, price, old, badge, page, box, cat, size,
         sval, sunit, basis, utype) in ROWS:
        seen[page] = seen.get(page, 0) + 1
        rid = 'lulu-mf21-p%02d-%02d' % (page, seen[page])
        row = OrderedDict()
        row['store'] = STORE
        row['name'] = name
        row['price'] = price
        row['oldPrice'] = old
        row['startDate'] = DAY
        row['endDate'] = DAY
        row['dateText'] = DATE_TEXT
        row['endType'] = 'date'
        row['category'] = cat
        row['image'] = ''
        row['size'] = size
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (DIR, page)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = list(box)
        row['pageNo'] = page
        row['srcWeb'] = URL
        row['id'] = rid
        row['flyer'] = 'lulu-' + SLUG
        row['namePrinted'] = printed
        row['printedDiscount'] = badge
        row['sizeValue'] = sval
        row['sizeUnit'] = sunit
        row['unitBasis'] = basis
        row['unitType'] = utype
        row['unitPrice'] = round(price / sval * (1000.0 if sunit == 'g' else 1.0), 2)
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('lulu-mf21-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))

        idx_path = os.path.join(HERE, 'magazines/index.json')
        with open(idx_path, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=OrderedDict)
        idx[KEY] = OrderedDict([
            ('dir', DIR), ('pages', 4), ('start', DAY), ('end', DAY),
            ('srcWeb', URL), ('store', STORE),
        ])
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
        print('rows %d' % len(rows), file=sys.stderr)
