#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٦٣ (مراتب aldora + مخدات وخداديات 4BED) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — المراتب والمخدات — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — مراتب ومخدات'
CAT = 'منزل وأجهزة'

MAT_COLS = [57.5, 67.5, 77.5, 87.3]
MAT_W = 9.5
CARD_COLS = [2.2, 34.4, 66.6]
CARD_W = 31.0
AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')

MATS = [
    ('مرتبة سرير روك بوكيت منفصلة', 'aldora — ارتفاع ٢٦ سم', 22.0, 8.8, MAT_COLS,
     [(160, 7199.0, 7670.0), (150, 6799.0, 7195.0), (120, 5399.0, 5760.0), (100, 4499.0, 4800.0)]),
    ('مرتبة سرير سامبا', 'aldora — ارتفاع ٢٣ سم', 42.4, 8.6, [76.6, 86.7],
     [(120, 3799.0, 3990.0), (100, 3199.0, 3330.0)]),
]

# (col, name, size, price, old, note, y, h)
PILLOWS = [
    (2, 'مخدة فايبر 4BED', 'مقاس ٤٥×١٠٠ سم', 369.0, 473.0, '4BED — مقاس 45×100 سم', 53.0, 21.0),
    (1, 'مخدة فايبر 4BED', 'مقاس ٤٥×١٦٠ سم', 559.0, 733.0, '4BED — مقاس 45×160 سم', 53.0, 21.0),
    (0, 'مخدة فايبر 4BED', 'مقاس ٤٥×١٢٠ سم', 399.0, 543.0, '4BED — مقاس 45×120 سم', 53.0, 21.0),
    (2, 'خدادية فايبر 4BED', 'مقاس ٦٥×٤٥ سم', 179.0, 242.0, '4BED — مقاس 65×45 سم - 650 جرام تقريبًا', 75.3, 19.0),
    (1, 'خدادية فايبر 4BED', 'مقاس ٦٥×٤٥ سم', 199.0, 267.0, '4BED — مقاس 65×45 سم - 800 جرام تقريبًا', 75.3, 19.0),
    (0, 'خدادية فايبر 4BED', 'مقاس ٦٥×٤٥ سم', 259.0, 337.0, '4BED — مقاس 65×45 سم - 1000 جرام تقريبًا', 75.3, 19.0),
]


def base(rid, name, size, price, old, note, box):
    return {
        'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
        'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
        'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
        'srcPage': DIR + '/p63', 'flyerFile': DIR + '/p63.jpg',
        'srcBox': box, 'pageNo': 63, 'srcWeb': WEB,
        'id': rid, 'flyer': FLYER,
        'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
        'sizeNote': note, 'packCount': None,
        'sizeValue': None, 'sizeUnit': None,
        'unitBasis': None, 'unitType': None,
        'unitPrice': None,
        'discountCalc': round((old - price) / old * 100, 1),
    }


def rows():
    out, i = [], 1
    for name, note, y, h, cols, variants in MATS:
        for k, (width_cm, price, old) in enumerate(variants):
            out.append(base('raneen-cb1-p63-%02d' % i, name,
                            'مقاس %s×%s سم' % (str(195).translate(AR), str(width_cm).translate(AR)),
                            price, old, note,
                            [cols[k], y, MAT_W, h]))
            i += 1
    for col, name, size, price, old, note, y, h in PILLOWS:
        out.append(base('raneen-cb1-p63-%02d' % i, name, size, price, old, note,
                        [CARD_COLS[col], y, CARD_W, h]))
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
            print(r['id'], r['name'][:34], '|', r['size'], '|', r['price'], '/', r['oldPrice'], r['srcBox'])
