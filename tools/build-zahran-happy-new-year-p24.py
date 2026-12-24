#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 24 (الحلويات والتسالي) - 10 cards, 12 rows.

Card 1 (سليبريشن) carries THREE badges (١٦٣ / ٣٤٠ / ٥٥٠ جم) -> three rows.
Card 2 (ميلكا) is one row with the flavours in the name.
Cards 5, 6, 8, 11, 12 print no readable size: the size is left empty rather
than guessed (parent rule: a wrong unit is worse than nothing). Card 7 prints
only «قطعة» -> size قطعة / 1 pcs, same convention as alrayah-w16-p24-06.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p24'
PAGENO = 24
STORE = 'زهران ماركت'
SLUG = 'zahran-market/happy-new-year'
DIR = 'magazines/zahran-market/happy-new-year'
SRC_WEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/happy-new-year'
START, END = '2026-12-24', '2027-01-09'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ - ٩ يناير ٢٠٢٧'
BRANCH = 'الإسكندرية · القاهرة · الدلتا · السكة'
CAT = 'سكر وحلويات'

# (card, name, price, old, size, sizeValue, sizeUnit, packCount, unitPrice, printedDiscount, sizeNote, box)
# box = [x%, y%, w%, h%] measured on the 1650x1650 page.
CARDS = [
    (1, 'سليبريشن شوكولاتة ١٦٣ جم', 200.0, 250.0, '١٦٣ جم', 163, 'g', None, None, 20, None, [1.0, 3.0, 46.6, 32.5]),
    (1, 'سليبريشن شوكولاتة ٣٤٠ جم', 350.0, 450.0, '٣٤٠ جم', 340, 'g', None, None, 22, None, [1.0, 3.0, 46.6, 32.5]),
    (1, 'سليبريشن شوكولاتة ٥٥٠ جم', 700.0, 850.0, '٥٥٠ جم', 550, 'g', None, None, 18, None, [1.0, 3.0, 46.6, 32.5]),
    (2, 'ميلكا شوكولاتة مصري انواع ٩٠ جم', 90.0, 110.0, '٩٠ جم', 90, 'g', None, None, 18, None, [49.0, 3.0, 50.5, 32.5]),
    (3, 'وافل كونز هاتلو فستق', 44.95, 52.5, '', None, '', None, None, 14, None, [0.0, 36.0, 24.7, 34.5]),
    (4, 'وافل كونز هاتلو شوكولاتة - بسكوت - قهوة', 24.95, 29.95, '', None, '', None, None, 17, None, [25.1, 36.0, 24.7, 34.5]),
    (5, 'ام اند ام شوكولاتة بالسوداني ١٥٠ جم', 175.0, 200.0, '١٥٠ جم', 150, 'g', None, None, 13, None, [50.2, 36.0, 24.7, 34.5]),
    (6, 'ام اند ام شوكولاتة بالسوداني', 100.0, 125.0, '', None, '', None, None, 20, None, [75.3, 36.0, 24.6, 34.5]),
    (7, 'ماكسيلو ويفر بالشوكولاتة - بندق - فينجرز فانيليا - فراولة قطعة', 8.5, 10.0, 'قطعة', 1, 'pcs', None, None, 15, None, [0.0, 71.0, 24.7, 24.5]),
    (8, 'ماكسيلو سوييس رول شوكولاتة بكريمة فانيليا - فراولة - شوكولاتة ٥٠ جم', 8.5, 10.0, '٥٠ جم', 50, 'g', None, None, 15, None, [25.1, 71.0, 24.7, 24.5]),
    (9, 'ابو عوف معمول بالتمر مغطي بالشوكولاتة - بيضاء - فراولة', 5.5, 7.25, '', None, '', None, None, 24, None, [50.2, 71.0, 24.7, 24.5]),
    (10, 'وافل كونز هاتلو فراولة - مانجو', 22.5, 27.5, '', None, '', None, None, 18, None, [75.3, 71.0, 24.6, 24.5]),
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
    return '', '', None


def build():
    out = []
    seq = {}
    for card, name, price, old, size, sv, su, pack, _up, pd, note, bx in CARDS:
        seq[card] = seq.get(card, 0) + 1
        idx = ('%02d' % card) if seq[card] == 1 else ('%02d%s' % (card, chr(96 + seq[card])))
        ub, ut, up = unit_bits(su, sv, price)
        calc = round((old - price) * 100.0 / old, 1) if old else None
        if pd is not None and calc is not None and abs(pd - calc) > 2:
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
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], r['sizeValue'], r['unitPrice'], '| pd', r['printedDiscount'], 'calc', r['discountCalc'], '| box', r['srcBox'])
