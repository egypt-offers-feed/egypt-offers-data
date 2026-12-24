#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 26 (منظفات) - 9 cards, 9 rows.

Tide / Oxi / Persil / Ariel / Peros. The purple "5 KG = EQUALS POWDER" mark on
card 1 is a product claim, not a pack size, so it adds no row.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p26'
PAGENO = 26
STORE = 'زهران ماركت'
SLUG = 'zahran-market/happy-new-year'
DIR = 'magazines/zahran-market/happy-new-year'
SRC_WEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/happy-new-year'
START, END = '2026-12-24', '2027-01-09'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ - ٩ يناير ٢٠٢٧'
BRANCH = 'الإسكندرية · القاهرة · الدلتا · السكة'
CAT = 'منظفات'

# (card, name, price, old, size, sizeValue, sizeUnit, packCount, unitPrice, printedDiscount, sizeNote, box)
# box = [x%, y%, w%, h%] measured on the 1650x1650 page.
CARDS = [
    (1, 'تاید جيل اتوماتيك داوني - لافندر ٢٫٥ كجم', 180.0, 223.0, '٢٫٥ كجم', 2.5, 'kg', None, None, 19, None, [0.0, 2.4, 33.2, 32.4]),
    (2, 'اوكسي مسحوق نسيم العطور - الربيع - لافندر ٥ كجم', 350.0, 360.0, '٥ كجم', 5, 'kg', None, None, 3, None, [34.2, 2.4, 30.5, 32.4]),
    (3, 'برسيل اتوماتيك عادي ٨ كجم', 450.0, 545.0, '٨ كجم', 8, 'kg', None, None, 17, None, [65.8, 2.4, 34.2, 32.4]),
    (4, 'تاید جيل اتوماتيك دارك ١٫٨٥ لتر', 135.0, 178.0, '١٫٨٥ لتر', 1.85, 'l', None, None, 24, None, [0.0, 36.2, 33.2, 25.9]),
    (5, 'اريل جل غسيل داوني - لافندر ٢٫٥ لتر', 210.0, 250.0, '٢٫٥ لتر', 2.5, 'l', None, None, 16, None, [34.2, 36.2, 30.5, 25.9]),
    (6, 'برسيل جل روز - لافندر ٢٫٩ كجم + برسيل جل بلاك ٨٨٠ جم', 385.0, 437.0, '٢٫٩ كجم + ٨٨٠ جم', 3780, 'g', None, None, 12, None, [65.8, 36.2, 34.2, 25.9]),
    (7, 'بيروس كبسولات ملابس - ألوان ٦٢ كبسولة', 400.0, 508.0, '٦٢ كبسولة', None, None, 62, None, 21, None, [0.0, 65.6, 33.2, 25.4]),
    (8, 'اوكسي جل غسيل انواع ٩٠٠ مل', 87.0, 107.0, '٩٠٠ مل', 900, 'ml', None, None, 19, None, [34.2, 65.6, 30.5, 25.4]),
    (9, 'اوكسي جل غسيل نسيم الشرق - لافندر - العطور ٤ لتر', 323.0, 350.0, '٤ لتر', 4, 'l', None, None, 8, None, [65.8, 65.6, 34.2, 25.4]),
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
