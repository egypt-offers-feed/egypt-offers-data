#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٦١ (مراتب habitat) — ١ إلى ٦ يناير ٢٠٢٧."""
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
    ('مرتبة رست بلس هايبرتس منفصلة', '٢٧', 28.2, 9.8,
     [(160, 9299.0, 10671.0), (150, 8799.0, 10080.0), (120, 7099.0, 8169.0), (100, 6099.0, 6929.0)]),
    ('مرتبة جولد هايبرتس متصلة', '٢٣', 55.5, 9.2,
     [(160, 6599.0, 7347.0), (150, 6199.0, 6862.0), (120, 4899.0, 5470.0), (100, 4099.0, 4558.0)]),
    ('مرتبة كونتراكت هايبرتس متصلة', '٢٦', 83.4, 9.0,
     [(160, 7599.0, 8435.0), (150, 7199.0, 8001.0), (120, 6099.0, 6748.0), (100, 5199.0, 5775.0)]),
]

AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')


def rows():
    out, i = [], 1
    for name, height, y, h, variants in GROUPS:
        for col, (width_cm, price, old) in enumerate(variants):
            out.append({
                'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
                'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
                'category': CAT, 'image': '',
                'size': 'مقاس %s×%s سم' % (str(195).translate(AR), str(width_cm).translate(AR)),
                'alsoAt': [],
                'srcPage': DIR + '/p61', 'flyerFile': DIR + '/p61.jpg',
                'srcBox': [COLS[col], y, CW, h], 'pageNo': 61, 'srcWeb': WEB,
                'id': 'raneen-cb1-p61-%02d' % i, 'flyer': FLYER,
                'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
                'sizeNote': 'habitat — ارتفاع %s سم' % height, 'packCount': None,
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
            print(r['id'], r['name'][:34], '|', r['size'], '|', r['price'], '/', r['oldPrice'], '|', r['sizeNote'])
