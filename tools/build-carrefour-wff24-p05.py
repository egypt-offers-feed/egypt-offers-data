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
PAGE = 'p05'
PAGENO = 5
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
    (1, 'فودينا لانشون فراخ باللحم المفروم بالتوابل او بسطرمة ٢٥٠ جم', 71.99, 82.99, '٢٥٠ جم', 250, 'g', 'لحوم باردة',
     [2.2, 6.7, 23.9, 27.5], 1, None, 13),
    (2, 'فودينا لانشون فراخ باللحم مفروم زيتون او فلفل ٢٥٠ جم', 62.99, 74.99, '٢٥٠ جم', 250, 'g', 'لحوم باردة',
     [26.6, 6.7, 23.3, 27.5], 1, None, 16),
    (3, 'ريتش شيش طاووق رومي او ديك رومي ٢٥٠ جم', 104.99, 128.99, '٢٥٠ جم', 250, 'g', 'لحوم باردة',
     [50.5, 6.7, 22.2, 27.5], 1, None, 18),
    (4, 'ريتش تشيكن لانشون مفروم زيتون او فلفل ٢٥٠ جم', 59.99, 73.99, '٢٥٠ جم', 250, 'g', 'لحوم باردة',
     [73.3, 6.7, 24.4, 27.5], 1, None, 18),
    (5, 'فودينا بسطرمة فاكيوم ٢٥٠ جم', 221.99, 249.99, '٢٥٠ جم', 250, 'g', 'لحوم باردة',
     [2.2, 34.2, 23.9, 19.4], 1, None, 11),
    (6, 'فودينا فيليه تشرشري انتركوت او اوراك مدخن ٢٥٠ جم', 129.99, 199.99, '٢٥٠ جم', 250, 'g', 'لحوم باردة',
     [26.6, 34.2, 23.3, 19.4], 1, None, 35),
    (7, 'الحميمي شيش طاووق مدخن ٢٥٠ جم', 99.99, 119.99, '٢٥٠ جم', 250, 'g', 'لحوم باردة',
     [50.5, 34.2, 22.2, 19.4], 1, None, 16),
    (8, 'الحميمي تشيكن لانشون مفروم زيتون او فلفل ٢٥٠ جم', 56.99, 69.99, '٢٥٠ جم', 250, 'g', 'لحوم باردة',
     [73.3, 34.2, 24.4, 19.4], 1, None, 18),
    (9, 'الطحان تمر سيوي ٧٠٠ جم ١+١', 149.99, 221.00, '٧٠٠ جم ١+١', 1400, 'g', 'معلبات وعطارة',
     [2.2, 53.8, 47.7, 42.7], 2, None, 32),
    (10, 'وجبة ربع فرخة', 99.99, 112.99, '١ وجبة', None, None, 'مأكولات طازجة',
     [50.5, 53.8, 47.2, 42.7], 1, None, 11),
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
            'availabilityNote': 'حتى نفاد الكمية', 'branchNote': ('فقط في فروع الهيبر ماركت' if card == 10 else None),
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
