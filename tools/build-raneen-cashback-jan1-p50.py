#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٥٠ (borcam زجاج حراري) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — الأدوات المنزلية — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — أدوات منزلية'
CAT = 'منزل وأجهزة'

L, M, R = 2.5, 35.0, 67.5
RW = 30.0

# (box, name, pack, price, old, note)
P50 = [
    ([R, 17.2, RW, 19.2], 'طقم طاجن ٢ قطعة', 2, 449.0, 605.0, 'borcam — زجاج حراري - تركي'),
    ([M, 17.2, RW, 19.2], 'طاجن بورجام مربع زجاج حراري', 1, 280.0, 360.0, 'borcam — سعة 3200 ملي'),
    ([L, 17.2, RW, 19.2], 'طقم طاجن بورجام ٣ قطع', 3, 599.0, 735.0, 'borcam — مربع - بيضاوي - مستطيل'),
    ([R, 37.0, RW, 19.6], 'طقم صينية تركي ٣ قطع', 3, 599.0, 765.0, 'borcam — زجاج حراري - مقاس 1.55 لتر - 2.36 لتر - 3.2 لتر'),
    ([M, 37.0, RW, 19.6], 'طقم صينية بيتزا ٢ قطعة', 2, 399.0, 535.0, 'borcam — مقاس (32 سم - 26 سم)'),
    ([L, 37.0, RW, 19.6], 'طقم طاجن ٢ قطعة', 2, 449.0, 605.0, 'borcam — مقاس (1950 ملي - 3200 ملي)'),
    ([R, 57.0, RW, 19.4], 'طقم زجاج ٢٤ قطعة', 24, 649.0, 780.0, 'borcam — سادة'),
    ([M, 57.0, RW, 19.4], 'طقم عصير زجاج ١٣ قطعة', 13, 699.0, 885.0, 'borcam — ١ دورق 1400 ملي + ٦ شوب 320 ملي + ٦ كوب 240 ملي - أشكال و مقاسات مختلفة'),
    ([L, 57.0, RW, 19.4], 'طقم عصير زجاج تركي ازور ٧ قطع', 7, 449.0, 600.0, 'borcam — ٦ كوب 320 ملي + دورق 1400 ملي'),
    ([R, 77.0, RW, 19.4], 'طقم زجاج ١٨ قطعة', 18, 499.0, 635.0, 'borcam — ازور'),
    ([M, 77.0, RW, 19.4], 'طقم عصير زجاج ٧ قطع', 7, 449.0, 530.0, 'borcam — لونا - ٦ شوب 370 ملي - دورق 1650 ملي'),
    ([L, 77.0, RW, 19.4], 'طقم عصير زجاج ٧ قطع', 7, 599.0, 715.0, 'borcam — ٦ شوب 370 ملي - دورق 1650 ملي'),
]

AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')


def rows():
    out = []
    for i, (box, name, pack, price, old, note) in enumerate(P50, 1):
        size = ('%s قطعة' % pack).translate(AR) if pack > 1 else ''
        out.append({
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
            'srcPage': DIR + '/p50', 'flyerFile': DIR + '/p50.jpg',
            'srcBox': box, 'pageNo': 50, 'srcWeb': WEB,
            'id': 'raneen-cb1-p50-%02d' % i, 'flyer': FLYER,
            'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
            'sizeNote': note, 'packCount': pack,
            'sizeValue': float(pack), 'sizeUnit': 'pcs' if pack > 1 else None,
            'unitBasis': 'قطعة' if pack > 1 else None, 'unitType': 'عدد' if pack > 1 else None,
            'unitPrice': round(price / pack, 2),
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
            print(r['id'], r['name'][:48], r['price'], '/', r['oldPrice'], '| unit', r['unitPrice'])
