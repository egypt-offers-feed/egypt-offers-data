#!/usr/bin/env python3
"""
bim / fireway-frozen-meat-offers, page 1 - the whole catalogue, 7 cards.

Three-day weekend offer, Thursday 24 to Saturday 26 December 2026. Page header prints
"بدون فول صويا" (no soy) and the Egyptian-salty seal. Two cards on top (kofte, burger),
three in the middle (sausage, beef with vegetables, minced with fat), two at the bottom
(beef liver slices, green kofte). Every card prints 500 g, so every row carries
sizeValue 500 / g and a per-kg unit price. The printed -% badge sits beside the two
prices; the green kofte badge prints 6% where the prices give 7.1%, so that one row
carries no printedDiscount (the flyer's own rounding, not a data error).
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p01'
PAGENO = 1
STORE = 'بيم'
SLUG = 'bim/fireway-frozen-meat-offers'
DIR = 'magazines/bim/fireway-frozen-meat-offers'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/fireway-frozen-meat-offers'
START, END = '2026-12-24', '2026-12-26'
DATETEXT = 'من ٢٤ ديسمبر إلى ٢٦ ديسمبر ٢٠٢٦'
CAT = 'مجمدات'

# (card, name, price, old, size, sizeValue, sizeUnit, printedDiscount, box)
# box = [x%, y%, w%, h%] measured on the 720x900 page.
CARDS = [
    (1, 'كفتة بقري مايوراي ٥٠٠ جم', 132.95, 143.95, '٥٠٠ جم', 500, 'g', 8, [3.75, 21.0, 44.7, 21.6]),
    (2, 'برجر بقري مايوراي ٥٠٠ جم', 132.95, 143.95, '٥٠٠ جم', 500, 'g', 8, [51.8, 21.0, 45.1, 21.6]),
    (3, 'سجق بقري مايوراي ٥٠٠ جم', 143.95, 156.95, '٥٠٠ جم', 500, 'g', 8, [2.8, 43.9, 29.9, 27.0]),
    (4, 'لحم خضار مايوراي ٥٠٠ جم', 188.95, 196.95, '٥٠٠ جم', 500, 'g', 4, [34.6, 43.9, 30.7, 27.0]),
    (5, 'لحم مفروم بالدسم مايوراي ٥٠٠ جم', 168.95, 179.95, '٥٠٠ جم', 500, 'g', 6, [66.3, 43.9, 30.7, 27.0]),
    (6, 'كبدة برازيلي شرائح مايوراي ٥٠٠ جم', 132.95, 139.95, '٥٠٠ جم', 500, 'g', 5, [2.8, 71.8, 45.7, 22.4]),
    (7, 'كفتة خضراء مايوراي ٥٠٠ جم', 129.95, 139.95, '٥٠٠ جم', 500, 'g', 6, [51.8, 71.8, 45.1, 22.4]),
]


def pkey(name):
    return name.replace(' ', '')


def unit_bits(sizeUnit, sv, price):
    if not sizeUnit or not sv:
        return '', '', None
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
    for card, name, price, old, size, sv, su, pd, bx in CARDS:
        ub, ut, up = unit_bits(su, sv, price)
        calc = round((old - price) * 100.0 / old, 1) if old else None
        if pd is not None and calc is not None and abs(pd - calc) > 1:
            pd = None
        out.append({
            'id': 'bim-ffm24-%s-%02d' % (PAGE, card),
            'store': STORE, 'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'date', 'category': CAT, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ub, 'unitType': ut, 'unitPrice': up,
            'packCount': None, 'alsoAt': [],
            'srcPage': '%s/%s' % (SLUG, PAGE), 'pageNo': PAGENO,
            'flyerFile': '%s/%s.jpg' % (DIR, PAGE), 'srcBox': list(bx), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': float(price),
            'productKey': pkey(name),
            'availabilityNote': '', 'branchNote': None,
            'printedDiscount': pd, 'printedSavings': None,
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
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], r['sizeValue'], r['unitPrice'], '| pd', r['printedDiscount'], 'calc', r['discountCalc'], '| box', r['srcBox'])
