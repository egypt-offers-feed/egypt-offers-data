#!/usr/bin/env python3
"""هايبر بنده / weekend-offers-3, pages 4-5.

Offers valid 24 to 26 December 2026 or until stock runs out.
p04: 5 household cards (granite cook set, blanket, rug cover, trash/table roll,
thermal flask). p05: tissues eco pack (30 packs x 550) and 9 kg washing powder.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = 'هايبر بنده'
SLUG = 'hyper-panda/weekend-offers-3'
DIR = 'magazines/hyper-panda/weekend-offers-3'
SRC_WEB = 'https://www.wowdeals.me/eg/hyper-panda/catalogs/weekend-offers-3'
START, END = '2026-12-24', '2026-12-26'
DATETEXT = 'العروض سارية من ٢٤ ديسمبر وحتى ٢٦ ديسمبر ٢٠٢٦ أو حتى نفاد الكمية'

# (page, n, name, price, old, size, sizeValue, sizeUnit, unitBasis, unitType, unitPrice, cat, box, pdisc, note)
CARDS = [
    (4, 1, 'طقم شيف طهي جرانيت ٥ قطع (حلة مقاس ٢٤٠، ومقلاة مقاس ٢٤)', 2999.95, 4599.95,
     '٥ قطع', 5, 'pcs', 'قطعة', 'عدد', 599.99, 'منزل وأجهزة', [5.6, 23.8, 42.9, 22.8], 35, None),
    (4, 2, 'الفتال بطانية دبل كبيرة اشكال', 1299.95, 2499.95,
     '', None, None, None, None, None, 'منزل وأجهزة', [50.4, 23.8, 43.8, 22.8], 48, None),
    (4, 3, 'الفتال حافظة سجادة كبيرة مقاس ٣٠٠ × ٤٠٠ سم اشكال', 599.95, 879.95,
     '٣٠٠ × ٤٠٠ سم', None, None, None, None, None, 'منزل وأجهزة', [5.6, 55.0, 28.9, 29.4], 32,
     'مقاس السجادة مش كمية'),
    (4, 4, 'بنده رول قمامة او رول مفرش سفرة ١ كجم', 69.95, 109.95,
     '١ كجم', 1000, 'g', 'كجم', 'وزن', 69.95, 'عروض متنوعة', [36.4, 55.0, 28.9, 29.4], 36, None),
    (4, 5, 'ترمس حراري مط الهوان', 129.95, 279.95,
     '', None, None, None, None, None, 'منزل وأجهزة', [67.2, 55.0, 27.0, 29.4], 54, None),
    (5, 1, 'كلاسي ايكو باك مناديل وجه ٥٥٠ منديل × ٣٠ قطعة', 79.95, 109.95,
     '٣٠ × ٥٥٠ منديل', 30, 'pcs', 'قطعة', 'عدد', 2.67, 'مناديل وورقيات', [5.6, 23.8, 42.9, 59.2], 27,
     '٣٠ باكو × ٥٥٠ منديل — السعر على الباكو'),
    (5, 2, 'بنده مسحوق غسيل اوتوماتيك لافندر ٩ كجم', 349.95, 399.95,
     '٩ كجم', 9000, 'g', 'كجم', 'وزن', 38.88, 'منظفات', [50.4, 23.8, 43.8, 59.2], 13, None),
]


def build():
    out = []
    for page, n, name, price, old, size, sv, su, ub, ut, up, cat, bx, pdisc, note in CARDS:
        calc = round((old - price) * 100.0 / old, 1) if old else None
        out.append({
            'id': 'panda-wo3-p%02d-%02d' % (page, n),
            'store': STORE, 'name': name,
            'price': float(price), 'oldPrice': float(old) if old else None,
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
            print(r['id'], r['name'][:48], '|', r['price'], r['oldPrice'], '|', r['size'], r['sizeValue'], r['unitPrice'], '| calc', r['discountCalc'], '| printed', r['printedDiscount'])
