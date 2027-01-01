#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٥٧ (أطقم ملايات سرير) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — المفروشات — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — مفروشات'
CAT = 'منزل وأجهزة'

CW = 31.0
COLS = [2.5, 35.0, 67.0]
ROWS = [(14.5, 19.5), (35.0, 21.5), (57.5, 19.0), (76.5, 18.5)]

# (row, col, name, size, size_value, size_unit, pack, price, old, note)
P57 = [
    (0, 2, 'طقم ملاية قطن أطفال ٦ قطع', '٦ قطع', 6.0, 'pcs', 6, 1199.0, 1529.0,
     'Embroidery House — مطبوع - كرانيش - رسومات و ألوان - ٢ ملاية مقاس 200×240 سم + ٢ خدادية مقاس 55×70 سم + ٢ مخدة مقاس 45×120 سم'),
    (0, 1, 'طقم ملاية قطن مطبوع ٤ قطع', '٤ قطع', 4.0, 'pcs', 4, 649.0, 799.0,
     'Home Collection — ملاية مقاس 160×200 سم + مخدة مقاس 45×160 سم + ٢ خدادية مقاس 55×75 سم - رسومات و ألوان'),
    (0, 0, 'طقم ملاية مايكروفايبر ٤ قطع', '٤ قطع', 4.0, 'pcs', 4, 599.0, 799.0,
     'White Gold — 5D - ملاية 240×250 سم + ٢ خدادية 60×80 سم - رسومات و ألوان + مخدة 45×160 سم'),
    (1, 0, 'طقم ملاية قطن ٦ قطع', '٦ قطع', 6.0, 'pcs', 6, 759.0, 929.0,
     'Larie — ٢ ملاية مقاس 200×240 سم + ٢ خدادية مقاس 50×70 سم + ٢ مخدة مقاس 45×120 سم - مطبوع - رسومات و ألوان'),
    (1, 1, 'طقم ملاية شبابي مطبوع ٦ قطع', '٦ قطع', 6.0, 'pcs', 6, 799.0, 988.0,
     'Lily — ٢ ملاية مقاس 180×240 سم + ٢ خدادية مقاس 55×75 سم + ٢ مخدة مقاس 45×120 سم - رسومات و ألوان'),
    (1, 2, 'طقم ملاية شبابي ٦ قطع', '٦ قطع', 6.0, 'pcs', 6, 999.0, 1238.0,
     'Lily — ٢ ملاية مقاس 180×240 سم + ٢ خدادية مقاس 55×70 سم + ٢ مخدة مقاس 45×120 سم - رسومات و ألوان'),
    (2, 2, 'طقم ملاية قطن مطرز ٤ قطع', '٤ قطع', 4.0, 'pcs', 4, 899.0, 1049.0,
     'Vanillia — ملاية 240×260 سم + ٢ خدادية 55×75 سم + مخدة 45×155 سم — نفس الاسم والتكوين مطبوع كمان على كرتين تانيين على نفس الصفحة بسعر ٧٩٩ و٦٩٩ — سِبت صف واحد'),
    (2, 1, 'طقم ملاية قطن مطرز ٤ قطع', '٤ قطع', 4.0, 'pcs', 4, 1399.0, 1669.0,
     'Embroidery House — ١ ملاية 240×280 سم + ٢ خدادية 60×75 سم + ١ مخدة 45×175 سم'),
    (2, 0, 'طقم ملاية قطن مطبوع ٤ قطع', '٤ قطع', 4.0, 'pcs', 4, 499.0, 629.0,
     'Lily — ملاية مقاس 240×240 سم + مخدة مقاس 45×160 سم + ٢ خدادية مقاس 55×75 سم - رسومات و ألوان'),
    (3, 1, 'طقم ملاية قطن مطرز ٤ قطع', '٤ قطع', 4.0, 'pcs', 4, 849.0, 999.0,
     'Vanillia — ملاية 240×260 سم + ٢ خدادية 60×70 سم + مخدة 45×160 سم'),
]


def rows():
    out = []
    for i, (rw, cl, name, size, sv, su, pack, price, old, note) in enumerate(P57, 1):
        y, h = ROWS[rw]
        out.append({
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
            'srcPage': DIR + '/p57', 'flyerFile': DIR + '/p57.jpg',
            'srcBox': [COLS[cl], y, CW, h], 'pageNo': 57, 'srcWeb': WEB,
            'id': 'raneen-cb1-p57-%02d' % i, 'flyer': FLYER,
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
            print(r['id'], r['name'][:40], '|', r['price'], '/', r['oldPrice'], '| unit', r['unitPrice'])
