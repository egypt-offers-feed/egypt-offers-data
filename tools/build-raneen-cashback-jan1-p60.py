#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٦٠ (ستائر) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — الستائر — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — ستائر'
CAT = 'منزل وأجهزة'

CW = 31.0
COLS = [2.2, 34.4, 66.6]
ROWS = [(18.3, 20.2), (39.3, 20.2), (60.3, 20.2), (81.0, 16.0)]

# (row, col, name, size, pieces|None, price, old, note)
P60 = [
    (0, 0, 'طقم ستارة ٢ قطعة', '2 قطعة', 2, 899.0, 1366.0,
     'ألوان - مقاس 135×250 سم - خلفات'),
    (0, 1, 'ستارة قطيفة سادة', 'مقاس ١٣٥×٢٥٠ سم', None, 479.0, 808.0,
     'جولز - مقاس 135×250 سم'),
    (0, 2, 'ستارة شانيليا سادة', 'مقاس ١٣٥×٢٥٠ سم', None, 379.0, 648.0,
     'حلقات - مقاس 135×250 سم'),
    (1, 0, 'ستارة شانيليا سادة', 'مقاس ١٣٥×٢٥٠ سم', None, 349.0, 588.0,
     'سمبوكسة - مقاس 135×250 سم'),
    (1, 1, 'ستارة شانيليا سادة', 'مقاس ١٣٥×٢٦٠ سم', None, 649.0, 1018.0,
     'ألوان - مقاس 135×260 سم'),
    (1, 2, 'ستارة كتان سادة', 'مقاس ١٣٥×٢٦٠ سم', None, 499.0, 818.0,
     'مقاس 135×260 سم'),
    (2, 0, 'ستارة كتان سادة', 'مقاس ١٣٥×٢٥٠ سم', None, 429.0, 698.0,
     'موديل ميلانو - مقاس 135×250 سم'),
    (2, 1, 'ستارة شانيليا سادة', 'مقاس ١٣٥×٢٥٠ سم', None, 419.0, 698.0,
     'منقش - موديل بابلز - مقاس 135×250 سم'),
    (2, 2, 'ستارة تريجر سادة', 'مقاس ١٣٠×٢٥٠ سم', None, 429.0, 688.0,
     'ألوان - حلقات - مقاس 130×250 سم'),
    (3, 0, 'ستارة برنت مشطرط', 'مقاس ١٣٠×٢٥٠ سم', None, 299.0, 528.0,
     'مطبوع - ألوان - حلقات - مقاس 130×250 سم'),
    (3, 1, 'ستارة سوفت سادة', 'مقاس ١٣٠×٢٥٠ سم', None, 289.0, 505.0,
     'ألوان - حلقات - مقاس 130×250 سم'),
    (3, 2, 'ستارة تل مطرز', 'مقاس ١٥٠×٢٦٠ سم', None, 259.0, 458.0,
     'رسومات و ألوان - مقاس 150×260 سم - حلقات'),
]


def rows():
    out = []
    for i, (rw, cl, name, size, pieces, price, old, note) in enumerate(P60, 1):
        y, h = ROWS[rw]
        row = {
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
            'srcPage': DIR + '/p60', 'flyerFile': DIR + '/p60.jpg',
            'srcBox': [COLS[cl], y, CW, h], 'pageNo': 60, 'srcWeb': WEB,
            'id': 'raneen-cb1-p60-%02d' % i, 'flyer': FLYER,
            'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
            'sizeNote': note, 'packCount': None,
            'sizeValue': None, 'sizeUnit': None,
            'unitBasis': None, 'unitType': None,
            'unitPrice': None,
            'discountCalc': round((old - price) / old * 100, 1),
        }
        if pieces:
            row.update({'packCount': pieces, 'sizeValue': float(pieces), 'sizeUnit': 'pcs',
                        'unitBasis': 'قطعة', 'unitType': 'عدد',
                        'unitPrice': round(price / pieces, 2)})
        out.append(row)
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
            print(r['id'], r['name'][:34], '|', r['size'], '|', r['price'], '/', r['oldPrice'], '| unit', r['unitPrice'])
