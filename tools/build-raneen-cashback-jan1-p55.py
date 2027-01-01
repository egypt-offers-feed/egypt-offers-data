#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٥٥ (فوط وبشاكير وبرنس) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — المفروشات — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — مفروشات'
CAT = 'منزل وأجهزة'

CW = 31.0
COLS = [2.5, 35.0, 67.0]
ROWS = [(14.5, 19.5), (35.0, 19.5), (55.5, 19.5), (75.5, 19.0)]

# (row, col, name, size, size_value, size_unit, pack, price, old, note)
P55 = [
    (0, 0, 'طقم فوط مطبخ قطن ٦ قطع', '٣٠×٥٠ سم × ٦ قطع', 30.0, 'cm', 6, 139.0, 177.0,
     'رسومات و ألوان - مقاس 30×50 سم — ٦ قطع في الطقم'),
    (0, 1, 'طقم فوط تواليت قطن ٦ قطع', '٣٠×٣٠ سم × ٦ قطع', 30.0, 'cm', 6, 89.0, 112.0,
     'ألوان - مقاس 30×30 سم — ٦ قطع في الطقم'),
    (0, 2, 'فوطة قطن', '٥٠×١٠٠ سم', 50.0, 'cm', 1, 70.0, 95.0, 'جاكار - رسومات - مقاس 50×100 سم'),
    (1, 0, 'طقم فوط قطن جاكار ٤ قطع', '٦٠×١٢٠ سم × ٤ قطع', 60.0, 'cm', 4, 999.0, 1208.0,
     'EX Elegance — ألوان - مقاس 60×120 سم — ٤ قطع في الطقم'),
    (1, 1, 'طقم فوط قطن مطبخ ٦ قطع', '٤٠×٦٠ سم × ٦ قطع', 40.0, 'cm', 6, 349.0, 468.0,
     'EX Elegance — سادة - ألوان - مقاس 40×60 سم — ٦ قطع في الطقم'),
    (1, 2, 'طقم فوط تواليت قطن ٦ قطع', '٣٠×٣٠ سم × ٦ قطع', 30.0, 'cm', 6, 179.0, 237.0,
     'ألوان - سادة - مقاس 30×30 سم — ٦ قطع في الطقم'),
    (2, 0, 'بشكير قطن مخلوط', '٧٠×١٤٠ سم', 70.0, 'cm', 1, 75.0, 97.0, 'ألوان - مقاس 70×140 سم'),
    (2, 1, 'فوطة قطن سادة', '٥٠×١٠٠ سم', 50.0, 'cm', 1, 55.0, 75.0, 'مقاس 50×100 سم - ألوان مختلفة'),
    (2, 2, 'برنس قطيفة سادة', 'free size', None, None, 1, 369.0, 449.0, 'ألوان - free size'),
    (3, 0, 'بشكير قطن سادة كتار جاكار', '٩٠×١٥٠ سم', 90.0, 'cm', 1, 379.0, 449.0, 'ألوان - مقاس 90×150 سم'),
    (3, 1, 'بشكير قطن سادة كتار جاكار', '٧٠×١٤٠ سم', 70.0, 'cm', 1, 259.0, 329.0, 'مقاس 70×140 سم - ألوان'),
    (3, 2, 'فوطة قطن', '٥٠×٩٠ سم', 50.0, 'cm', 1, 129.0, 149.0, 'سادة كتار جاكار - مقاس 50 × 90 سم'),
]


def rows():
    out = []
    for i, (rw, cl, name, size, sv, su, pack, price, old, note) in enumerate(P55, 1):
        y, h = ROWS[rw]
        out.append({
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
            'srcPage': DIR + '/p55', 'flyerFile': DIR + '/p55.jpg',
            'srcBox': [COLS[cl], y, CW, h], 'pageNo': 55, 'srcWeb': WEB,
            'id': 'raneen-cb1-p55-%02d' % i, 'flyer': FLYER,
            'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
            'sizeNote': note, 'packCount': pack,
            'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ('قطعة' if sv is not None else None),
            'unitType': ('عدد' if sv is not None else None),
            'unitPrice': (round(price / pack, 2) if sv is not None else None),
            'discountCalc': round((old - price) / old * 100, 1),
        })
    return out


if __name__ == '__main__':
    new = rows()
    if '--apply' in sys.argv:
        data = json.load(open('offers.json', encoding='utf-8'))
        have = {r['id'] for r in data}
        for r in new:
            assert r['id'] not in have, r['id']
        data.extend(new)
        open('offers.json', 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(new), 'total', len(data))
    else:
        for r in new:
            print(r['id'], r['name'][:40], '|', r['size'], '|', r['price'], '/', r['oldPrice'], '| unit', r['unitPrice'])
