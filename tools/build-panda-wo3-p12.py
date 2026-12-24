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
    (12, 1, 'يوبوليس جريب دبل زيرو ١٥٠ جم / أنواع', 24.95, 50.95, '١٥٠ جم', 150, 'g', 1, 166.33,
     'ألبان وأجبان', [6, 21, 42, 33], 51, None),
    (12, 2, 'جبنة شيدر طبيعي مستوردة ٢٥٠ جم', 88.75, 119.95, '٢٥٠ جم', 250, 'g', 1, 355.0,
     'ألبان وأجبان', [52, 21, 42, 33], 26, None),
    (12, 3, 'بنده جبنة كريمي ٥٠٠ جم أنواع', 115.95, 139.95, '٥٠٠ جم', 500, 'g', 1, 231.9,
     'ألبان وأجبان', [6, 58, 41, 30], 17, None),
    (12, 4, 'جبنة رومي وسط ٢٥٠ جم', 74.95, 92.50, '٢٥٠ جم', 250, 'g', 1, 299.8,
     'ألبان وأجبان', [49, 58, 25, 30], 19, None),
    (12, 5, 'بيريتو شيدر احمر ايرلندي ٢٥٠ جم', 99.95, 141.50, '٢٥٠ جم', 250, 'g', 1, 399.8,
     'ألبان وأجبان', [75, 58, 21, 30], 29, None),
    (13, 1, 'جوافه ١ كجم', 19.95, 34.95, '١ كجم', 1000, 'g', 1, 19.95,
     'خضار وفاكهة', [6, 21, 41, 32], 43, None),
    (13, 2, 'موز بلدي ١ كجم', 29.95, 44.95, '١ كجم', 1000, 'g', 1, 29.95,
     'خضار وفاكهة', [52, 21, 42, 32], 33, None),
    (13, 3, 'يوسفي ١ كجم', 18.95, 28.95, '١ كجم', 1000, 'g', 1, 18.95,
     'خضار وفاكهة', [6, 56, 27, 30], 35, None),
    (13, 4, 'برتقال بسرة ١ كجم', 14.95, 32.95, '١ كجم', 1000, 'g', 1, 14.95,
     'خضار وفاكهة', [34, 56, 27, 30], 55, None),
    (13, 5, 'برتقال عصير ١ كجم', 15.95, 34.95, '١ كجم', 1000, 'g', 1, 15.95,
     'خضار وفاكهة', [62, 56, 27, 30], 54, None),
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
