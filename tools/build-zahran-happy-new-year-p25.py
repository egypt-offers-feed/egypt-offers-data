#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 25 (فيريرو / نوتيلا) - 6 cards, 6 rows.

No discount percentages printed on this page -> printedDiscount None.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p25'
PAGENO = 25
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
    (1, 'فيريرو روشية شوكولاتة ٣٠٠ جم ٢٤ قطعة', 749.95, 789.95, '٣٠٠ جم', 300, 'g', 24, None, None, None, [1.0, 2.0, 38.0, 38.0]),
    (2, 'فيريرو روشية شوكولاتة ١٠٠ جم ٨ قطع', 249.95, 264.95, '١٠٠ جم', 100, 'g', 8, None, None, None, [40.0, 5.0, 24.0, 35.0]),
    (3, 'نوتيلا شوكولاتة سبريد ٣٥٠ جم', 242.0, 273.5, '٣٥٠ جم', 350, 'g', None, None, None, None, [67.0, 2.0, 31.0, 38.0]),
    (4, 'فيريرو روشية شوكولاتة ٢٠٠ جم ١٦ قطعة', 439.95, 464.95, '٢٠٠ جم', 200, 'g', 16, None, None, None, [1.0, 41.0, 39.0, 34.0]),
    (5, 'فيريرو كولكشن ١٧٢ جم ١٥ قطعة', 554.95, 584.95, '١٧٢ جم', 172, 'g', 15, None, None, None, [40.0, 41.0, 25.0, 34.0]),
    (6, 'نوتيلا كريمة شوكولاتة ٦٠٠ جم', 388.0, 430.0, '٦٠٠ جم', 600, 'g', None, None, None, None, [67.0, 41.0, 31.0, 34.0]),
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
