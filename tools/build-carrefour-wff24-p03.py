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
PAGE = 'p03'
PAGENO = 3
STORE = 'كارفور'
SLUG = 'carrefour/weekend-fresh-food-offers'
DIR = 'magazines/carrefour/weekend-fresh-food-offers'
SRC_WEB = 'https://www.wowdeals.me/eg/carrefour/catalogs/weekend-fresh-food-offers'
START, END = '2026-12-24', '2026-12-27'
DATETEXT = 'من ٢٤ ديسمبر إلى ٢٧ ديسمبر ٢٠٢٦'
CAT = 'عروض متنوعة'

# (card, name, price, old, size, sizeValue, sizeUnit, category, box)
# box = [x%, y%, w%, h%] on the 1200x1600 page.
CARDS = [
    (1, 'رستو بقري بلدي ١ كجم', 599.99, 679.99, '١ كجم', 1, 'kg', 'لحوم ودواجن وأسماك',
     [3.9, 6.7, 28.3, 22.7], None, None, 11),
    (2, 'كتف ضاني ١ كجم', 499.99, None, '١ كجم', 1, 'kg', 'لحوم ودواجن وأسماك',
     [35.5, 6.7, 28.9, 22.7], None, None, None),
    (3, 'رقبة ضاني ١ كجم', 489.99, None, '١ كجم', 1, 'kg', 'لحوم ودواجن وأسماك',
     [67.1, 6.7, 28.9, 22.7], None, None, None),
    (4, 'ريب اي او انتركوت بقري بلدي ١ كجم', 539.99, 599.99, '١ كجم', 1, 'kg', 'لحوم ودواجن وأسماك',
     [3.9, 29.4, 28.3, 22.4], None, None, 10),
    (5, 'رقبة او سن بقري بلدي ١ كجم', 489.99, 579.99, '١ كجم', 1, 'kg', 'لحوم ودواجن وأسماك',
     [35.5, 29.4, 28.9, 22.4], None, None, 15),
    (6, 'برجر او كفتة او سجق بقري بلدي ١ كجم', 429.99, 479.99, '١ كجم', 1, 'kg', 'لحوم ودواجن وأسماك',
     [67.1, 29.4, 28.9, 22.4], None, None, 10),
    (7, 'موزة بقري بلدي ١ كجم', 529.99, 599.99, '١ كجم', 1, 'kg', 'لحوم ودواجن وأسماك',
     [3.9, 52.2, 28.3, 22.3], None, None, 11),
    (8, 'مكعبات بقري بلدي ١ كجم', 429.99, 569.99, '١ كجم', 1, 'kg', 'لحوم ودواجن وأسماك',
     [35.5, 52.2, 28.9, 22.3], None, None, 24),
    (9, 'مفروم بقري بلدي ١ كجم', 429.99, 489.99, '١ كجم', 1, 'kg', 'لحوم ودواجن وأسماك',
     [67.1, 52.2, 28.9, 22.3], None, None, 12),
    (10, 'مفروم مجمد ٨٥٠ جم', 329.99, 374.99, '٨٥٠ جم', 850, 'g', 'لحوم ودواجن وأسماك',
     [3.9, 74.9, 28.3, 22.0], 1, None, 12),
    (11, 'كبدة مجمدة شرائح ٨٥٠ جم', 264.99, 299.99, '٨٥٠ جم', 850, 'g', 'لحوم ودواجن وأسماك',
     [35.5, 74.9, 28.9, 22.0], 1, None, 11),
    (12, 'كفتة ضاني او بقري او سجق ٨٥٠ جم', 289.99, 340.99, '٨٥٠ جم', 850, 'g', 'لحوم ودواجن وأسماك',
     [67.1, 74.9, 28.9, 22.0], 1, None, 14),
]


FOOD_CATS = {'مشروبات', 'ألبان وأجبان', 'معلبات وعطارة', 'لحوم ودواجن وأسماك', 'سكر وحلويات',
             'خضار وفاكهة', 'بقالة', 'مكرونة وأرز ودقيق', 'حاجات الأطفال', 'مناديل وورقيات',
             'منظفات', 'مجمدات', 'مخبوزات'}


def unit_bits(sizeUnit, sv, price, cat=None):
    if not sizeUnit or not sv:
        return '', '', None
    if cat not in FOOD_CATS and sizeUnit in ('g', 'ml') and sv <= 50:
        return None, None, None
    if sizeUnit == 'g':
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
    for card, name, price, old, size, sv, su, cat, bx, pcount, sav, pdisc in CARDS:
        ub, ut, up = unit_bits(su, sv, price, cat)
        calc = round((old - price) * 100.0 / old, 1) if old else None
        out.append({
            'id': 'carrefour-wff-%s-%02d' % (PAGE, card),
            'store': STORE, 'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'date', 'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ub, 'unitType': ut, 'unitPrice': up,
            'packCount': pcount, 'alsoAt': [],
            'srcPage': '%s/%s' % (SLUG, PAGE), 'pageNo': PAGENO,
            'flyerFile': '%s/%s.jpg' % (DIR, PAGE), 'srcBox': list(bx), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': float(price),
            'productKey': name.replace(' ', ''),
            'availabilityNote': 'حتى نفاد الكمية', 'branchNote': None,
            'printedDiscount': pdisc, 'printedSavings': (sav if sav is not None else (round(old - price, 2) if old else None)),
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
