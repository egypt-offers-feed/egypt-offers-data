#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٥٤ (المفروشات: كفرات أنترية ومفارش سرير) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — المفروشات — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — مفروشات'
CAT = 'منزل وأجهزة'

CW = 31.0
COLS = [2.5, 35.0, 67.0]
ROWS = [(14.0, 19.5), (34.8, 19.5), (55.0, 20.0), (75.2, 19.5)]

# (row, col, name, size, size_value, size_unit, pack, price, old, note)
P54 = [
    (0, 0, 'طقم كفر ركنة ٢ قطعة', '٢ قطع', 2.0, 'pcs', 2, 699.0, 868.0,
     'The New — ألوان - قطيفة - (كفر كنب صغيرة + كفر كنب كبيرة) — نفس الاسم والوصف مطبوع كمان على كارت تاني على نفس الصفحة بسعر 549 — سِبت صف واحد'),
    (0, 2, 'كفر كرسي سفرة', '', None, None, 1, 49.0, 65.0, 'The New — قطيفة - ليكرا - ألوان'),
    (1, 0, 'طقم كفر أنتريه قطيفة ٤ قطع', '٤ قطع', 4.0, 'pcs', 4, 1999.0, 2520.0,
     'The New — كفر كنب ثلاثية + كفر كنب ثنائية + ٢ كفر كرسي'),
    (1, 1, 'طقم كفر أنتريه جاكار ٤ قطع', '٤ قطع', 4.0, 'pcs', 4, 1399.0, 1745.0,
     'The New — كفر كنب ثلاثية + كفر كنب ثنائية + ٢ كفر كرسي'),
    (1, 2, 'طقم غطاء أنتريه قطيفة ٤ قطع', '٤ قطع', 4.0, 'pcs', 4, 799.0, 1003.0,
     'The New — غطاء كنب صغير + غطاء كنب كبيرة + ٢ غطاء كرسي'),
    (2, 2, 'طقم مفرش سوفت شانتيليا ٤ قطع', '٤ قطع', 4.0, 'pcs', 4, 949.0, 1218.0,
     'FLRANCE — مفرش مقاس 225×240 سم + ٢ خدادية مقاس 50×70 سم + تكاية مقاس 35×35 سم (عدد التكاية غير واضح على الطبعة)'),
    (2, 1, 'طقم مفرش سوفت ٦ قطع', '٦ قطع', 6.0, 'pcs', 6, 1349.0, 1665.0,
     'FLRANCE — مفرش مقاس 220×240 سم + ملاية مقاس 220×240 سم + ٤ خدادية مقاس 50×70 سم'),
    (2, 0, 'طقم مفرش سوفت شانتيليا ٦ قطع', '٦ قطع', 6.0, 'pcs', 6, 1649.0, 2040.0,
     'FLRANCE — مفرش مقاس 240×260 سم + ملاية مقاس 220×240 سم + ٤ خدادية مقاس 50×70 سم'),
    (3, 2, 'طقم مفرش سوفت شانتيليا ٣ قطع', '٣ قطع', 3.0, 'pcs', 3, 349.0, 503.0,
     'Gemza Concept — مفرش مقاس 210×225 سم + ٢ خدادية مقاس 55×70 سم'),
    (3, 1, 'طقم مفرش سوفت شبابي ٤ قطع', '٤ قطع', 4.0, 'pcs', 4, 549.0, 743.0,
     'Gemza Concept — ٢ مفرش مقاس 180×225 سم + ٢ خدادية مقاس 55×70 سم'),
    (3, 0, 'طقم مفرش قطيفة سادة ٤ قطع', '٤ قطع', 4.0, 'pcs', 4, 1449.0, 1720.0,
     'Gemza Concept — مفرش مقاس 220×240 سم + ٢ خدادية مقاس 60×75 سم + مخطدة مقاس 45×160 سم - حفر ليزر - كثار شراشيب'),
]


def rows():
    out = []
    for i, (rw, cl, name, size, sv, su, pack, price, old, note) in enumerate(P54, 1):
        y, h = ROWS[rw]
        box = [COLS[cl], y, CW, h]
        out.append({
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
            'srcPage': DIR + '/p54', 'flyerFile': DIR + '/p54.jpg',
            'srcBox': box, 'pageNo': 54, 'srcWeb': WEB,
            'id': 'raneen-cb1-p54-%02d' % i, 'flyer': FLYER,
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
            print(r['id'], r['name'][:44], '|', r['size'], '|', r['price'], '/', r['oldPrice'], '| unit', r['unitPrice'])
