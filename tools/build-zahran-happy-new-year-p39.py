#!/usr/bin/env python3
"""
zahran-market / happy-new-year, page 39 (Household) - 8 cards.

A tall laundry rack on the left spans two bands; three columns, the third wider than the
other two. Tefal pans and oven trays, Pyrex-style carafes, Zahran modern trays and a nylon
utensil set. No card prints a pack size in weight or volume, so no row carries a
sizeValue or a unit price; printedDiscount is the yellow DISCOUNT badge and matches
(old-price)/old within one point for all eight rows.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p39'
PAGENO = 39
STORE = 'زهران ماركت'
SLUG = 'zahran-market/happy-new-year'
DIR = 'magazines/zahran-market/happy-new-year'
SRC_WEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/happy-new-year'
START, END = '2026-12-24', '2027-01-09'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ - ٩ يناير ٢٠٢٧'
BRANCH = 'الإسكندرية · القاهرة · الدلتا · السكة'
CAT = 'منزل وأجهزة'

# (card, name, price, old, size, sizeValue, sizeUnit, packCount, printedDiscount, sizeNote, box)
# box = [x%, y%, w%, h%] measured on the 1650x1650 page.
CARDS = [
    (1, 'منشر غسيل الهلال', 775.0, 999.0,
     None, None, None, None, 22, None, [0.6, 4.2, 24.7, 59.0]),
    (2, 'طقم ٣ قطع مقلاية تيفال انجينيو ٢٤-٢٦ + يد', 1999.0, 3135.0,
     None, None, None, None, 36, None, [25.7, 4.2, 22.9, 30.0]),
    (3, 'طقم ٣ مقالية تيفال كوك ناتشورال ٢٠-٢٢-٢٤', 1499.0, 3797.0,
     None, None, None, None, 61, None, [49.2, 4.2, 38.6, 30.0]),
    (4, 'طقم ٢ طاجن فرن تيفال تيمبو ٣٠-٣٥', 1599.0, 3248.0,
     None, None, None, None, 51, None, [25.7, 34.6, 22.9, 28.6]),
    (5, 'طقم ٢ قارب مستطيل اكسيالنس ٢٢ + ٣٠ سم بالعلبة', 525.0, 799.0,
     None, None, None, None, 34, None, [49.2, 34.6, 38.6, 28.6]),
    (6, 'طقم صواني مودرن ٣ قطع', 299.0, 389.0,
     None, None, None, None, 23, None, [0.6, 63.6, 24.7, 29.0]),
    (7, 'طقم صواني مودرن ٥ قطع', 375.0, 520.0,
     None, None, None, None, 28, None, [25.7, 63.6, 22.9, 29.0]),
    (8, 'طقم توزيع نايلون ٦ قطع اسود - احمر زهران', 399.0, 594.0,
     None, None, None, None, 33, None, [49.2, 63.6, 38.6, 29.0]),
]


def pkey(name, size):
    return (name.replace(' ', '') + '|' + (size or '').replace(' ', ''))


def unit_bits(sizeUnit, sv, price):
    if not sizeUnit or not sv:
        return '', '', None
    if sizeUnit == 'kg':
        return 'كجم', 'وزن', round(price / sv, 2)
    if sizeUnit == 'g':
        return 'كجم', 'وزن', round(price / (sv / 1000.0), 2)
    if sizeUnit == 'l':
        return 'لتر', 'حجم', round(price / sv, 2)
    if sizeUnit == 'ml':
        return 'لتر', 'حجم', round(price / (sv / 1000.0), 2)
    if sizeUnit == 'pcs':
        return 'قطعة', 'قطعة', round(price / sv, 2)
    return '', '', None


def build():
    out = []
    seq = {}
    for card, name, price, old, size, sv, su, pack, pd, note, bx in CARDS:
        seq[card] = seq.get(card, 0) + 1
        idx = ('%02d' % card) if seq[card] == 1 else ('%02d%s' % (card, chr(96 + seq[card])))
        ub, ut, up = unit_bits(su, sv, price)
        if su in ('g', 'ml') and sv and sv <= 50:   # non-food at <=50 g/ml: no unit price
            ub, ut, up = '', '', None
        calc = round((old - price) * 100.0 / old, 1) if old else None
        if pd is not None and calc is not None and abs(pd - calc) > 1:
            pd = None
        out.append({
            'id': 'zahran-hny-%s-%s' % (PAGE, idx),
            'store': STORE, 'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'until_stock', 'category': CAT, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ub, 'unitType': ut, 'unitPrice': up,
            'packCount': pack, 'alsoAt': [],
            'srcPage': '%s/%s' % (SLUG, PAGE), 'pageNo': PAGENO,
            'flyerFile': '%s/%s.jpg' % (DIR, PAGE), 'srcBox': list(bx), 'srcWeb': SRC_WEB,
            'printedDiscount': pd, 'printedSavings': None,
            'discountCalc': calc,
            'availabilityNote': 'حتى نفاد الكمية', 'branchNote': BRANCH,
            'sizeNote': note, 'productKey': pkey(name, size),
        })
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, '..', 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        ids = {r['id'] for r in data}
        rows = [r for r in rows if r['id'] not in ids]
        data.extend(rows)
        try:
            from fix_printed_discount import normalize
            normalize(data)
        except Exception as e:
            print('fix_printed_discount skipped:', e)
        with open(p, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
        import subprocess
        rc = subprocess.call(['python3', os.path.join(HERE, 'precommit-check.py')])
        if rc:
            print('PRECOMMIT CHECK FAILED - do not commit')
            sys.exit(rc)
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], r['sizeValue'], r['unitPrice'], '| pd', r['printedDiscount'], 'calc', r['discountCalc'], '| box', r['srcBox'])
