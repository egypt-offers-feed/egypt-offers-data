#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 37 (Household) - 9 cards.

Nova brooms, a dustpan-and-brush, a mop and a mop head under the "Household" header.
No card prints a size, so no row carries a size or a unit price; printedDiscount is the
yellow DISCOUNT badge and matches (old-price)/old within one point for all nine rows.
Three columns hold one tall card whose price tag sits level with the second band.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p37'
PAGENO = 37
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
    (1, 'فرشة دهب باليد المعدن', 219.0, 315.0,
     None, None, None, None, 30, None, [1.0, 1.5, 24.7, 32.6]),
    (2, 'فرشة فضة ناعمة باليد المعدن', 219.0, 315.0,
     None, None, None, None, 30, None, [1.0, 34.5, 24.7, 27.5]),
    (3, 'فرشة نوا ناعم مضاد للبكتيريا يد معدن ١٢٠ سم مدفون', 197.0, 330.0,
     None, None, None, None, 40, None, [1.0, 63.5, 24.7, 29.0]),
    (4, 'جاروف نوا كبير مضاد للبكتيريا باليد + مكنسة', 255.0, 425.0,
     None, None, None, None, 40, None, [25.9, 5.0, 24.1, 57.0]),
    (5, 'فرشة نوا كبيرة ناعمة مضاد للبكتيريا', 118.0, 165.0,
     None, None, None, None, 28, None, [25.9, 63.5, 24.1, 29.0]),
    (6, 'زعافة لهلوبة مروحة نوا', 222.0, 372.0,
     None, None, None, None, 40, None, [49.3, 5.0, 24.1, 57.0]),
    (7, 'فرشة نوا كبيرة خشنة مضاد للبكتيريا', 119.0, 198.0,
     None, None, None, None, 40, None, [49.3, 63.5, 24.1, 29.0]),
    (8, 'موب نوا قطن ١٠٠٪ مضاد للبكتيريا يد معدن ١٢٠ سم مدفون', 139.0, 235.0,
     None, None, None, None, 41, None, [72.6, 8.6, 26.4, 53.4]),
    (9, 'فرشة رمال موكس', 54.0, 78.0,
     None, None, None, None, 31, None, [72.6, 63.5, 26.4, 29.0]),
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
