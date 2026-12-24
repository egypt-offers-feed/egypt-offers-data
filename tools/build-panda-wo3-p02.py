#!/usr/bin/env python3
"""هايبر بنده / weekend-offers-3, pages 2-3 (cards: heater, hand blender).

Offers valid 24 to 26 December 2026 or until stock runs out.
p02 Zanussi 50 L digital heater 4099 (was 4699, "وفر 600") - no % badge printed.
p03 Mienta hand blender set 1699 (was 2199, "وفر 500"). The spec lines under the
name are too small to read on the 1072x1072 page, so the wattage is left out of
the name instead of being guessed.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = 'هايبر بنده'
SLUG = 'hyper-panda/weekend-offers-3'
DIR = 'magazines/hyper-panda/weekend-offers-3'
SRC_WEB = 'https://www.wowdeals.me/eg/hyper-panda/catalogs/weekend-offers-3'
START, END = '2026-12-24', '2026-12-26'
DATETEXT = 'العروض سارية من ٢٤ ديسمبر وحتى ٢٦ ديسمبر ٢٠٢٦ أو حتى نفاد الكمية'

CARDS = [
    (2, 1, 'زانوسي سخان ٥٠ لتر ديجيتال', 4099, 4699, '٥٠ لتر', 50, 'l', 'منزل وأجهزة',
     [5.6, 24.3, 88.6, 57.8], 'سعة - مقاس مش كمية'),
    (3, 1, 'ميانا هاند بلندر مجموعة', 1699, 2199, '', None, None, 'منزل وأجهزة',
     [5.6, 24.3, 88.6, 57.8], None),
]


def build():
    out = []
    for page, n, name, price, old, size, sv, su, cat, bx, note in CARDS:
        ub = ut = up = None
        if su == 'l' and sv:
            ub, ut, up = 'لتر', 'حجم', round(price / sv, 2)
        calc = round((old - price) * 100.0 / old, 1) if old else None
        out.append({
            'id': 'panda-wo3-p%02d-%02d' % (page, n),
            'store': STORE, 'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'until_stock', 'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ub, 'unitType': ut, 'unitPrice': up,
            'packCount': 1, 'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page), 'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page), 'srcBox': list(bx), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': float(price),
            'productKey': name.replace(' ', ''),
            'availabilityNote': 'حتى نفاد الكمية', 'branchNote': None,
            'sizeNote': note,
            'printedDiscount': None,
            'printedSavings': round(old - price, 2) if old else None,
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
