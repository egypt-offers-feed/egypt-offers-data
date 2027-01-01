#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٦٢ (مراتب 4BED و Sealy) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — المراتب — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — مراتب'
CAT = 'منزل وأجهزة'

COLS = [57.5, 67.5, 77.5, 87.3]
CW = 9.5
GROUPS = [
    ('مرتبة 4BED Extra سوست متصلة ألماني', 'فوربد — ارتفاع ٢٧ سم', 22.0, 8.8,
     [(160, 10899.0, 12680.0), (150, 10099.0, 11840.0), (120, 8199.0, 9510.0), (100, 6799.0, 7885.0)]),
    ('مرتبة 4BED Class سوست منفصلة', 'فوربد — ارتفاع ٢٧ سم', 42.6, 8.8,
     [(160, 11899.0, 13845.0), (150, 11099.0, 12970.0), (120, 8899.0, 10390.0), (100, 7399.0, 8615.0)]),
    ('مرتبة سرير فلوريدا ريبوند German', 'Sealy سيلي — ارتفاع ٣١ سم', 63.9, 8.7,
     [(160, 9999.0, 12773.0), (150, 9399.0, 11978.0), (120, 7499.0, 9567.0), (100, 6299.0, 7525.0)]),
    ('مرتبة سرير فرست ريبوند German', 'Sealy سيلي — ارتفاع ٢٦ سم', 83.8, 9.3,
     [(160, 8399.0, 10730.0), (150, 7899.0, 10063.0), (120, 6299.0, 8036.0), (100, 5299.0, 6702.0)]),
]

AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')


def rows():
    out, i = [], 1
    for name, note, y, h, variants in GROUPS:
        for col, (width_cm, price, old) in enumerate(variants):
            out.append({
                'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
                'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
                'category': CAT, 'image': '',
                'size': 'مقاس %s×%s سم' % (str(195).translate(AR), str(width_cm).translate(AR)),
                'alsoAt': [],
                'srcPage': DIR + '/p62', 'flyerFile': DIR + '/p62.jpg',
                'srcBox': [COLS[col], y, CW, h], 'pageNo': 62, 'srcWeb': WEB,
                'id': 'raneen-cb1-p62-%02d' % i, 'flyer': FLYER,
                'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
                'sizeNote': note, 'packCount': None,
                'sizeValue': None, 'sizeUnit': None,
                'unitBasis': None, 'unitType': None,
                'unitPrice': None,
                'discountCalc': round((old - price) / old * 100, 1),
            })
            i += 1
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
            print(r['id'], r['name'][:36], '|', r['size'], '|', r['price'], '/', r['oldPrice'])
