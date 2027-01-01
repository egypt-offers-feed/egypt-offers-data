#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٥٨ (أطقم ملايات وألحفة) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — المفروشات — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — مفروشات'
CAT = 'منزل وأجهزة'

CW = 31.0
COLS = [2.5, 35.0, 67.0]
ROWS = [(13.5, 20.0), (34.0, 20.5), (55.0, 20.5), (76.2, 18.8)]

# (row, col, name, pieces, price, old, note)
P58 = [
    (0, 0, 'طقم ملاية أستك مطبوع ٤ قطع', 4, 599.0, 729.0,
     'Larie — رسومات و ألوان - ارتفاع ٣٠ سم - ملاية مقاس 180×200 سم + ٢ خدادية مقاس 55×75 سم + مخدة مقاس 45×175 سم'),
    (0, 1, 'طقم ملاية قطن مطرز ٤ قطع', 4, 949.0, 1129.0,
     'Vanillia — ألوان - ملاية مقاس 240×260 سم + ٢ خدادية مقاس 55×75 سم + مخدة مقاس 45×155 سم — نفس الاسم والتكوين مطبوع كمان على كارت تاني على نفس الصفحة بسعر ٩٣٩ (قديم ١٠٩٩) — سِبت صف واحد'),
    (1, 1, 'طقم ملاية قطن مطبوع ٤ قطع', 4, 799.0, 949.0,
     'Larie — رسومات و ألوان - ملاية مقاس 240×260 سم + ٢ خدادية مقاس 55×75 سم + مخدة مقاس 45×175 سم — نفس الاسم والتكوين مطبوع كمان على كارت تاني على نفس الصفحة بسعر ٦٤٩ (قديم ٧٩٩) — سِبت صف واحد'),
    (1, 2, 'طقم ملاية قطن مطبوع كرانيش ٤ قطع', 4, 919.0, 1099.0,
     'Larie — رسومات و ألوان - ملاية مقاس 240×260 سم + ٢ خدادية مقاس 55×75 سم + مخدة مقاس 45×175 سم'),
    (2, 0, 'طقم كوفرتة قطن سادة ٣ قطع', 3, 999.0, 1229.0,
     'Tabark — كوفرتة مقاس 240×240 سم + ٢ خدادية مقاس 55×75 سم'),
    (2, 1, 'طقم لحاف مايكروفايبر ٣ قطع', 3, 949.0, 1203.0,
     'Home Collection — لحاف مقاس 230×240 سم + ٢ خدادية مقاس 55×75 سم - رسومات وألوان'),
    (2, 2, 'طقم لحاف مايكروفايبر ٣ قطع', 3, 1579.0, 1795.0,
     'MORANO — رسومات و ألوان - لحاف مقاس 230×250 سم + ٢ خدادية مقاس 50×70 سم - مورانو'),
    (3, 0, 'طقم لحاف فرو سادة حفر ٣ قطع', 3, 1799.0, 2199.0,
     'White Gold — لحاف مقاس 240×240 سم + ٢ خدادية مقاس 60×80 سم'),
    (3, 1, 'طقم لحاف قطيفة سادة حفر ٤ قطع', 4, 2599.0, 3129.0,
     'الأمير — لحاف مقاس 240×250 سم + ٢ خدادية مقاس 55×75 سم + كوشن 45×45 سم'),
    (3, 2, 'طقم لحاف قطيفة ٤ قطع', 4, 2799.0, 3099.0,
     'الأمير — لحاف مقاس 240×260 سم + ٢ خدادية مقاس 55×75 سم + كوشن 45×45 سم'),
]


def rows():
    out = []
    for i, (rw, cl, name, pieces, price, old, note) in enumerate(P58, 1):
        y, h = ROWS[rw]
        out.append({
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': '%d قطع' % pieces, 'alsoAt': [],
            'srcPage': DIR + '/p58', 'flyerFile': DIR + '/p58.jpg',
            'srcBox': [COLS[cl], y, CW, h], 'pageNo': 58, 'srcWeb': WEB,
            'id': 'raneen-cb1-p58-%02d' % i, 'flyer': FLYER,
            'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
            'sizeNote': note, 'packCount': pieces,
            'sizeValue': float(pieces), 'sizeUnit': 'pcs',
            'unitBasis': 'قطعة', 'unitType': 'عدد',
            'unitPrice': round(price / pieces, 2),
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
            print(r['id'], r['name'][:40], '|', r['price'], '/', r['oldPrice'], '| unit', r['unitPrice'])
