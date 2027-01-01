#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٥٩ (بطاطين وألحفة ودفايات) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — المفروشات — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — مفروشات'
CAT = 'منزل وأجهزة'

CW = 31.0
COLS = [2.2, 34.4, 66.6]
ROWS = [(10.5, 20.5), (32.0, 20.5), (53.0, 20.5), (73.5, 22.0)]

# (row, col, name, pieces|None, price, old, note)
P59 = [
    (0, 0, 'طقم لحاف فرو سادة ٤ قطع', 4, 3399.0, 3979.0,
     'Tabark — لحاف مقاس 240×260 سم + ٢ خدادية مقاس 55×75 سم + كوشن مقاس 45×45 سم - رسومات و ألوان'),
    (0, 1, 'طقم لحاف مايكروفايبر شبابي ٤ قطع', 4, 1699.0, 2215.0,
     'Lily — أشكال و ألوان - ٢ لحاف مقاس 180×240 سم + ٢ خدادية مقاس 55×75 سم'),
    (0, 2, 'طقم لحاف قطيفة حفر شبابي ٤ قطع', 4, 3499.0, 4299.0,
     'Tabark — ٢ لحاف مقاس 200×240 سم + ٢ خدادية مقاس 55×75 سم'),
    (1, 0, 'طقم لحاف قطيفة شتوي ٤ قطع', 4, 3399.0, 3779.0,
     'الأمير — ٢ لحاف مقاس 190×230 سم + ٢ خدادية مقاس 55×75 سم'),
    (1, 1, 'بطانية مورانو كلاود ٢ طبقة', None, 1949.0, 2320.0,
     'MORANO — حفر و رسومات - ألوان - مقاس 220×240 سم - وزن ٧ كيلو تقريبًا'),
    (1, 2, 'بطانية مورانو طبقة واحدة', None, 1349.0, 1790.0,
     'MORANO — ألوان - مقاس 220×240 سم - ٤ كيلو تقريبًا'),
    (2, 0, 'بطانية قطيفة ٢ طبقة', None, 1849.0, 2240.0,
     'MORANO — مطبوع / سادة - ألوان - مقاس 220×240 سم - ٥٥٠٠ جرام تقريبًا'),
    (2, 1, 'طقم بطانية ٢ قطعة أطفال', 2, 999.0, 1099.0,
     'MORANO — أطفال - رسومات و ألوان - مقاس 180×240 سم - وزن ٢٨٠٠ جرام تقريبًا'),
    (2, 2, 'دفاية مورانو قطيفة سادة', None, 589.0, 723.0,
     'MORANO — ألوان - مقاس 220×240 سم - موديل فليفيت - وزن ١٥٠٠ جرام تقريبًا'),
    (3, 0, 'دفاية مورانو فلانيل جاكار سادة', None, 529.0, 638.0,
     'MORANO — ألوان - مقاس 220×240 سم - قطعة واحدة'),
    (3, 1, 'دفاية قطيفة سادة / مطبوع', None, 649.0, 853.0,
     'MORANO — ألوان - مقاس 220×220 سم'),
    (3, 2, 'بطانية مطبوع طبقتبن حفر ليزر', None, 1899.0, 2099.0,
     'الأمير — ألوان و رسومات - مقاس 220×240 سم - وزن ٨ كيلو تقريبًا'),
]


def rows():
    out = []
    for i, (rw, cl, name, pieces, price, old, note) in enumerate(P59, 1):
        y, h = ROWS[rw]
        row = {
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': '', 'alsoAt': [],
            'srcPage': DIR + '/p59', 'flyerFile': DIR + '/p59.jpg',
            'srcBox': [COLS[cl], y, CW, h], 'pageNo': 59, 'srcWeb': WEB,
            'id': 'raneen-cb1-p59-%02d' % i, 'flyer': FLYER,
            'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
            'sizeNote': note, 'packCount': None,
            'sizeValue': None, 'sizeUnit': None,
            'unitBasis': None, 'unitType': None,
            'unitPrice': None,
            'discountCalc': round((old - price) / old * 100, 1),
        }
        if pieces:
            row.update({'size': '%d قطع' % pieces, 'packCount': pieces,
                        'sizeValue': float(pieces), 'sizeUnit': 'pcs',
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
            print(r['id'], r['name'][:38], '|', r['price'], '/', r['oldPrice'], '| unit', r['unitPrice'])
