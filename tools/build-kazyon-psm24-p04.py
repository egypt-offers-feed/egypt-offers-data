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
PAGE = 'p04'
PAGENO = 4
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
    (1, 'ديري جبنة مثلثات دبل ١٦ ق', 33.95, 38.95, '١٦ ق', None, 'pcs', 'ألبان وأجبان',
     [2.2, 2.0, 33.4, 30.3], None, None),
    (2, 'ايطاليانو جبنة موتزاريلا ٨٠٠ جم', 129.95, 141.95, '٨٠٠ جم', 800, 'g', 'ألبان وأجبان',
     [2.2, 30.9, 33.4, 33.7], None, 12.00),
    (3, 'ابو عوف بسكويت محشي تمر ١٢ ق', 64.95, 83.40, '١٢ ق', None, 'pcs', 'سكر وحلويات',
     [2.2, 65.4, 33.4, 26.7], None, 18.45),
    (4, 'عبور لاند جبنة فيتا او اسطنبولي او بالزيتون ٢٥٠ جم', 27.95, 33.95, '٢٥٠ جم', 250, 'g', 'ألبان وأجبان',
     [35.6, 28.4, 31.2, 54.8], None, 6.00),
    (5, 'ريفيولي او جوي صابون ١٦٥ جم ٢ ق', 47.95, None, '١٦٥ جم ٢ ق', None, None, 'العناية الشخصية',
     [66.8, 2.4, 32.8, 27.5], 2, None),
    (6, 'مولبد فوط صحية حماية ناعمة ١٠ فوطة ٢ ق او ١٤ فوطة ٢ ق', 74.95, 99.75,
     '١٠ فوطة ٢ ق او ١٤ فوطة ٢ ق', None, 'pcs', 'العناية الشخصية',
     [66.8, 31.9, 32.8, 31.9], None, 24.80),
    (7, 'جلبد معطر هواء مالتى سبراي انواع مختلفة ٤٦٠ مل', 34.95, 67.95, '٤٦٠ مل', 460, 'ml', 'منظفات',
     [66.8, 64.6, 32.8, 26.7], None, 33.00),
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
    for card, name, price, old, size, sv, su, cat, bx, pcount, sav in CARDS:
        ub, ut, up = unit_bits(su, sv, price, cat)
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
            'packCount': pcount, 'alsoAt': [],
            'srcPage': '%s/%s' % (SLUG, PAGE), 'pageNo': PAGENO,
            'flyerFile': '%s/%s.jpg' % (DIR, PAGE), 'srcBox': list(bx), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': float(price),
            'productKey': name.replace(' ', ''),
            'availabilityNote': 'حتى نفاد الكمية', 'branchNote': None,
            'printedDiscount': None, 'printedSavings': (sav if sav is not None else (round(old - price, 2) if old else None)),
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
