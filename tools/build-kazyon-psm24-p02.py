#!/usr/bin/env python3
"""
kazyon / price-smash-offers-1, page 1 - 6 cards.

Offer runs Thursday 24 to Monday 28 December 2026, limited quantity. Three cards carry
an old price plus a save badge (Nescafe, Miss Cafe, Gorilla) and three print a single
price under an "اوفر سعر" tag (Aseel flour, Heinz ketchup, Heinz mayonnaise). Both Heinz
pouches print 285 g, read at 6x off the 1200x1600 page.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p02'
PAGENO = 2
STORE = 'كازيون'
SLUG = 'kazyon/price-smash-offers-1'
DIR = 'magazines/kazyon/price-smash-offers-1'
SRC_WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/price-smash-offers-1'
START, END = '2026-12-24', '2026-12-28'
DATETEXT = 'من ٢٤ ديسمبر إلى ٢٨ ديسمبر ٢٠٢٦'
CAT = 'عروض متنوعة'

# (card, name, price, old, size, sizeValue, sizeUnit, category, box)
# box = [x%, y%, w%, h%] on the 1200x1600 page.
CARDS = [
    (1, 'ايفا كريم لليد ٧٠ جم', 52.95, 59.95, '٧٠ جم', 70, 'g', 'العناية الشخصية',
     [3.2, 6.5, 32.3, 40.4]),
    (2, 'فلورو معجون اسنان اطفال ٥٠ جم', 29.95, 34.95, '٥٠ جم', 50, 'g', 'العناية الشخصية',
     [3.2, 49.3, 32.3, 42.8]),
    (3, 'الو ايفا كريم حمام بالصبار ٢٥٠ مل', 59.95, 79.95, '٢٥٠ مل', 250, 'ml', 'العناية الشخصية',
     [35.6, 19.4, 33.4, 39.6]),
    (4, 'وان كريم لازالة الشعر بشرة حساسة ٤٠ جم', 23.95, 27.95, '٤٠ جم', 40, 'g', 'العناية الشخصية',
     [31.3, 66.2, 42.0, 25.8]),
    (5, 'ايفا صابون سائل للاستحمام انواع مختلفة ١ لتر', 94.95, 114.95, '١ لتر', 1, 'l', 'العناية الشخصية',
     [67.9, 3.6, 32.1, 43.2]),
    (6, 'ايفا غسول وجه و مزيل مكياج ١٠٠ مل', 54.95, 67.95, '١٠٠ مل', 100, 'ml', 'العناية الشخصية',
     [67.9, 50.1, 32.1, 42.0]),
]


def unit_bits(sizeUnit, sv, price):
    if not sizeUnit or not sv:
        return '', '', None
    if sizeUnit == 'g':
        if sv <= 50:  # check-size-ranges: no unit price on non-food at 50 g or less
            return None, None, None
        return 'كجم', 'وزن', round(price / (sv / 1000.0), 2)
    if sizeUnit == 'kg':
        return 'كجم', 'وزن', round(price / sv, 2)
    if sizeUnit == 'ml':
        return 'لتر', 'حجم', round(price / (sv / 1000.0), 2)
    if sizeUnit == 'l':
        return 'لتر', 'حجم', round(price / sv, 2)
    if sizeUnit == 'pcs':
        return 'قطعة', 'قطعة', round(price / sv, 2)
    return '', '', None


def build():
    out = []
    for card, name, price, old, size, sv, su, cat, bx in CARDS:
        ub, ut, up = unit_bits(su, sv, price)
        calc = round((old - price) * 100.0 / old, 1) if old else None
        out.append({
            'id': 'kazyon-psm24-%s-%02d' % (PAGE, card),
            'store': STORE, 'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'date', 'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ub, 'unitType': ut, 'unitPrice': up,
            'packCount': None, 'alsoAt': [],
            'srcPage': '%s/%s' % (SLUG, PAGE), 'pageNo': PAGENO,
            'flyerFile': '%s/%s.jpg' % (DIR, PAGE), 'srcBox': list(bx), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': float(price),
            'productKey': name.replace(' ', ''),
            'availabilityNote': 'حتى نفاد الكمية', 'branchNote': None,
            'printedDiscount': None, 'printedSavings': (round(old - price, 2) if old else None),
            'discountCalc': calc,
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
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], r['sizeValue'], r['unitPrice'], '| calc', r['discountCalc'], '| box', r['srcBox'])
