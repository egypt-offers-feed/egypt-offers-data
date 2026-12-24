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
    (18, 1, 'كتف بتلو مجمد ١ كجم', 319.95, 369.95, '١ كجم', 1000, 'g', 1, 319.95,
     'لحوم ودواجن وأسماك', [6, 22, 88, 61], None, 'الكارت مطبوع «وفر 50 EGP» — مبلغ مش نسبة'),
    (19, 1, 'كندوز لحم مفروم ١ كجم', 349.95, 449.95, '١ كجم', 1000, 'g', 1, 349.95,
     'لحوم ودواجن وأسماك', [6, 24, 27, 28], None, 'الكارت مطبوع «وفر 100 EGP» — مبلغ مش نسبة'),
    (19, 2, 'كندوز موزه بلدي ١ كجم', 399.95, 544.95, '١ كجم', 1000, 'g', 1, 399.95,
     'لحوم ودواجن وأسماك', [34, 24, 27, 28], None, 'الكارت مطبوع «وفر 145 EGP» — مبلغ مش نسبة'),
    (19, 3, 'كندوز وش فخده ١ كجم', 449.95, 549.95, '١ كجم', 1000, 'g', 1, 449.95,
     'لحوم ودواجن وأسماك', [62, 24, 27, 28], None, 'الكارت مطبوع «وفر 100 EGP» — مبلغ مش نسبة'),
    (19, 4, 'كندوز لحم كتف ١ كجم', 349.95, 429.95, '١ كجم', 1000, 'g', 1, 349.95,
     'لحوم ودواجن وأسماك', [6, 55, 27, 30], None, 'الكارت مطبوع «وفر 80 EGP» — مبلغ مش نسبة'),
    (19, 5, 'كندوز مكعبات قليل الدهن ١ كجم', 399.95, 489.95, '١ كجم', 1000, 'g', 1, 399.95,
     'لحوم ودواجن وأسماك', [34, 55, 27, 30], None, 'الكارت مطبوع «وفر 90 EGP» — مبلغ مش نسبة'),
    (19, 6, 'كندوز مكعبات بقري للخضار ١ كجم', 339.95, 424.95, '١ كجم', 1000, 'g', 1, 339.95,
     'لحوم ودواجن وأسماك', [62, 55, 27, 30], None, 'الكارت مطبوع «وفر 85 EGP» — مبلغ مش نسبة'),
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
