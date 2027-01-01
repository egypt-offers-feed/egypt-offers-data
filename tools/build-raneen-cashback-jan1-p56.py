#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٥٦ (برنس وكوفرتات وملايات أستك) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — المفروشات — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — مفروشات'
CAT = 'منزل وأجهزة'

CW = 31.0
COLS = [2.5, 35.0, 67.0]
ROWS = [(14.0, 19.5), (35.0, 20.0), (55.5, 20.0), (75.5, 19.0)]

# (row, col, name, size, size_value, size_unit, pack, price, old, note)
P56 = [
    (0, 0, 'طقم برنس قطن ٦ قطع', '٦ قطع', 6.0, 'pcs', 6, 1499.0, 1899.0,
     'EL FAYROUZ — ألوان - ٢ برنس + ٢ فوطة مقاس 90×60 سم + ٢ حزام'),
    (0, 1, 'طقم برنس قطن ٦ قطع', '٦ قطع', 6.0, 'pcs', 6, 1149.0, 1379.0,
     'EL FAYROUZ — ألوان - ٢ برنس + ٢ فوطة مقاس 90×50 سم + ٢ حزام'),
    (0, 2, 'طقم برنس قطن ٦ قطع', '٦ قطع', 6.0, 'pcs', 6, 899.0, 1099.0,
     'EL FAYROUZ — موديل ملك - ٢ برنس + ٢ فوطة مقاس 65×45 سم + ٢ حزام'),
    (1, 0, 'طقم كوفرتة شبابي ٨ قطع', '٨ قطع', 8.0, 'pcs', 8, 2599.0, 3170.0,
     'WHITE GOLD — ٢ كوفرتة 200×240 سم + ٢ ملاية 200×240 سم + ٢ خدادية 80×60 سم + ٢ مخدة 45×120 سم'),
    (1, 1, 'طقم كوفرتة بالملاية قطن ٥ قطع', '٥ قطع', 5.0, 'pcs', 5, 2499.0, 3119.0,
     'WHITE GOLD — بيكا - ١ ملاية 260×240 سم + ١ كوفرتة 260×240 سم + ٢ خدادية 80×60 سم + ١ كيس مخدة 45×165 سم'),
    (1, 2, 'طقم كوفرتة جاكار ٥ قطع', '٥ قطع', 5.0, 'pcs', 5, 1799.0, 2229.0,
     'Home Collection — ١ ملاية 260×240 سم + ١ كوفرتة جاكار 230×245 سم + ٢ خدادية 55×70 سم + ١ مخدة 45×175 سم - ألوان'),
    (2, 0, 'كوفرتة قطن بيكا', '٢٤٠×٢٢٠ سم', 240.0, 'cm', 1, 629.0, 779.0,
     'Larie — رسومات و ألوان - مقاس (240×220) سم'),
    (2, 1, 'كوفرتة قطن بيكا مطبوع', '٢١٠×٢٤٠ سم', 210.0, 'cm', 1, 399.0, 479.0,
     'WHITE GOLD — رسومات و ألوان - مقاس 210×240 سم - قطعة واحدة'),
    (2, 2, 'طقم كوفرتة قطن مطبوع ٤ قطع', '٤ قطع', 4.0, 'pcs', 4, 1579.0, 1960.0,
     'Home Collection — ٢ كوفرتة 180×240 سم + ٢ خدادية 50×70 سم'),
    (3, 1, 'طقم ملاية أستك ٣ قطع', 'مقاس ١٦٠ سم', 160.0, 'cm', 3, 399.0, 545.0,
     'NICE HOME — مقاس 160 سم'),
    (3, 0, 'طقم ملاية أستك ٣ قطع', 'مقاس ١٢٠ سم', 120.0, 'cm', 3, 399.0, 550.0,
     'NICE HOME — 120 سم (ملاية أستك - كيس خدادية + كيس مخدة) — نفس الاسم والمقاس مطبوع كمان على كارت تاني على نفس الصفحة بسعر 359 — سِبت صف واحد'),
]


def rows():
    out = []
    for i, (rw, cl, name, size, sv, su, pack, price, old, note) in enumerate(P56, 1):
        y, h = ROWS[rw]
        out.append({
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
            'srcPage': DIR + '/p56', 'flyerFile': DIR + '/p56.jpg',
            'srcBox': [COLS[cl], y, CW, h], 'pageNo': 56, 'srcWeb': WEB,
            'id': 'raneen-cb1-p56-%02d' % i, 'flyer': FLYER,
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
