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
    (6, 1, 'برينجلز انواع', 124.95, 164.95, '', None, None, 1, None, 'سكر وحلويات',
     [5.6, 23.8, 42.9, 59.2], 24, 'المقاس العربي غير مقروء — العلبة مطبوع عليها 165 g'),
    (6, 2, 'نسكافيه جولد ٤٧٠ جم', 129.95, 152.50, '٤٧٠ جم', 470, 'g', 1, 276.49, 'مشروبات',
     [50.4, 23.8, 43.8, 29.8], 15, None),
    (6, 3, 'حلو الشام جلاسكو كاكاو ٨٠ جم', 19.95, 28.50, '٨٠ جم', 80, 'g', 1, 249.38, 'سكر وحلويات',
     [50.4, 55.0, 43.8, 28.0], 30, None),
    (7, 1, 'كادبوري شوكولاتة سني دي ام بندق او طوفي كراميل ١٠٥ جم', 79.95, 126.95, '١٠٥ جم', 105, 'g', 1, 761.43,
     'سكر وحلويات', [5.6, 23.8, 43.8, 28.4], 37, None),
    (7, 2, 'سليبريشنز تشكيلة من الشوكولاتة ٥٥٠ جم', 649.95, 849.95, '٥٥٠ جم', 550, 'g', 1, 1181.73,
     'سكر وحلويات', [50.8, 23.8, 43.4, 28.4], 24, None),
    (7, 3, 'تودو بومب او براونيز ١ قطعة', 9.95, 14.95, '', None, None, 1, None, 'سكر وحلويات',
     [5.6, 55.0, 28.9, 28.0], 33, None),
    (7, 4, 'سنيكرز شوكولاتة ٣ قطع × ٤٠ جم', 79.95, 107.95, '٣ × ٤٠ جم', 120, 'g', 3, 666.25,
     'سكر وحلويات', [35.9, 55.0, 29.4, 28.0], 26, None),
    (7, 5, 'كادبوري ديري ميلك XXL ١٦٠ جم', 119.95, 175.50, '١٦٠ جم', 160, 'g', 1, 749.69,
     'سكر وحلويات', [66.7, 55.0, 27.5, 28.0], 32, None),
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
