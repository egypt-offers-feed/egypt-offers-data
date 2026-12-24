#!/usr/bin/env python3
"""هايبر بنده / weekend-offers-3, pages 6-7 (snacks, coffee, chocolate).

Offers valid 24 to 26 December 2026 or until stock runs out.
p06 card 1 (Pringles): the Arabic size line is unreadable at 1072 px, so the row
carries no size and no unit price; the cans print 165 g and that is reported, not used.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = 'هايبر بنده'
SLUG = 'hyper-panda/weekend-offers-3'
DIR = 'magazines/hyper-panda/weekend-offers-3'
SRC_WEB = 'https://www.wowdeals.me/eg/hyper-panda/catalogs/weekend-offers-3'
START, END = '2026-12-24', '2026-12-26'
DATETEXT = 'العروض سارية من ٢٤ ديسمبر وحتى ٢٦ ديسمبر ٢٠٢٦ أو حتى نفاد الكمية'

# (page, n, name, price, old, size, sv, su, pc, up, cat, box, pdisc, note)
CARDS = [
    (8, 1, 'جولدن رويال مكرونة ٤٠٠ جم انواع', 14.50, 16.95, '٤٠٠ جم', 400, 'g', 1, 36.25, 'مكرونة وأرز ودقيق',
     [5.6, 23.8, 42.9, 58.8], 14, None),
    (8, 2, 'عافية زيت ذره بلس ١ لتر', 221.95, 254.95, '١ لتر', 1000, 'ml', 1, 221.95, 'زيوت وسمن',
     [50.4, 23.8, 43.8, 58.8], 13, None),
    (9, 1, 'توست حبه كامله ١ قطعة', 39.95, 49.95, '١ قطعة', 1, 'pcs', 1, 39.95, 'مخبوزات',
     [5.6, 23.8, 42.9, 28.4], 20, None),
    (9, 2, 'حلويات شرقية ١ كجم', 169.95, 179.95, '١ كجم', 1000, 'g', 1, 169.95, 'مخبوزات',
     [50.4, 23.8, 43.8, 28.4], None, 'الكارت مطبوع عليه 10% لكن السعرين يدّوا 5.6% — سبت printedDiscount فاضي'),
    (9, 3, 'دونتس ٥ قطع', 79.95, 89.95, '٥ قطع', 5, 'pcs', 1, 15.99, 'مخبوزات',
     [5.6, 55.0, 42.9, 29.0], 11, None),
    (9, 4, 'فينو ميديم ١٠ قطع', 34.95, 39.95, '١٠ قطع', 10, 'pcs', 1, 3.50, 'مخبوزات',
     [50.4, 55.0, 43.8, 29.0], 13, None),
]


def build():
    out = []
    for page, n, name, price, old, size, sv, su, pc, up, cat, bx, pdisc, note in CARDS:
        calc = round((old - price) * 100.0 / old, 1) if old else None
        basis = {'g': 'كجم', 'ml': 'لتر', 'pcs': 'قطعة'}.get(su)
        utype = {'g': 'وزن', 'ml': 'حجم', 'pcs': 'عدد'}.get(su)
        out.append({
            'id': 'panda-wo3-p%02d-%02d' % (page, n),
            'store': STORE, 'name': name,
            'price': float(price), 'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'until_stock', 'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': basis, 'unitType': utype, 'unitPrice': up,
            'packCount': pc, 'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page), 'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page), 'srcBox': list(bx), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': float(price),
            'productKey': name.replace(' ', ''),
            'availabilityNote': 'حتى نفاد الكمية', 'branchNote': None,
            'sizeNote': note,
            'printedDiscount': pdisc,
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
            print(r['id'], r['name'][:44], '|', r['price'], r['oldPrice'], '|', r['size'], r['sizeValue'], r['unitPrice'], '| calc', r['discountCalc'], 'printed', r['printedDiscount'])
