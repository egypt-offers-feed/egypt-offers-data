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
    (10, 1, 'وادي فود اوراك دجاج مجمد ١٠٠٠ - ١١٠٠ جم', 109.95, 124.95, '١٠٠٠ - ١١٠٠ جم', 1000, 'g', 1, 109.95,
     'لحوم ودواجن وأسماك', [5.6, 23.8, 42.9, 28.4], 12, None),
    (10, 2, 'وادي فود دجاج مجمد ٩٠٠ - ١٠٠٠ جم', 129.95, 159.95, '٩٠٠ - ١٠٠٠ جم', 900, 'g', 1, None,
     'لحوم ودواجن وأسماك', [50.4, 23.8, 43.8, 28.4], 19, 'فرق المقاس ١١٪ — سعر الوحدة فاضي'),
    (10, 3, 'كوكي صدور بانية كرانشي حار ٨ قطع', 127.95, 169.95, '٨ قطع', 8, 'pcs', 1, 15.99,
     'لحوم ودواجن وأسماك', [5.6, 55.0, 42.9, 28.0], 25, None),
    (10, 4, 'اربيلا تشيكن استربس دجاج ٤٠٠ جم', 159.95, 179.95, '٤٠٠ جم', 400, 'g', 1, 399.88,
     'لحوم ودواجن وأسماك', [50.4, 55.0, 43.8, 28.0], 11, None),
    (11, 1, 'بسطرمه بلدي بدون توم ٢٥٠ جم', 162.50, 212.50, '٢٥٠ جم', 250, 'g', 1, 650.0,
     'لحوم ودواجن وأسماك', [5.6, 23.8, 42.9, 28.4], 24, None),
    (11, 2, 'بنده بيض ابيض ٣٠ قطعة', 124.95, 144.95, '٣٠ قطعة', 30, 'pcs', 1, 4.17,
     'ألبان وأجبان', [50.4, 23.8, 43.8, 28.4], 14, None),
    (11, 3, 'المراعي زيادي عادي او لايت ٩+٣ قطعة', 87.95, 112.95, '٩+٣ قطعة', 1, 'pcs', 12, 7.33,
     'ألبان وأجبان', [5.6, 55.0, 42.9, 28.0], 22,
     'الكارت مطبوع «١.٥ جم ٩+٣» — الرقم غير منطقي (غالباً ١٠٥ جم)، فمسجلش؛ السعر على ١٢ كوب'),
    (11, 4, 'زبدة نيوزيلاندي طبيعي ٢٥٠ جم', 97.50, 144.95, '٢٥٠ جم', 250, 'g', 1, 390.0,
     'ألبان وأجبان', [50.4, 55.0, 43.8, 28.0], 33, None),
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
