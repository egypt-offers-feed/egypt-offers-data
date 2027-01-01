#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٥٣ (المفروشات: مفارش ودواسات ومشايات) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — المفروشات — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — مفروشات'
CAT = 'منزل وأجهزة'

CW = 31.0
COLS = [2.5, 35.0, 67.0]
ROWS = [(14.5, 19.0), (35.0, 19.5), (55.5, 19.5), (75.5, 18.5)]

# (row, col, name, size, size_value, size_unit, pack, price, old, note)
P53 = [
    (0, 2, 'طقم مفرش نيش ٦ قطع', '٦ قطع', 6.0, 'pcs', 6, 105.0, 142.0, 'N1 Group — قطيفة - مقاس 30×30 سم'),
    (0, 1, 'مفرش ترابيزة مربع قطيفة', '٩٠×٩٠ سم', 90.0, 'cm', 1, 179.0, 249.0, 'N1 Group — مبطّن مطبوع - مقاس 90×90 سم'),
    (0, 0, 'طقم مفرش تسريحة ٣ قطع', '٣ قطع', 3.0, 'pcs', 3, 349.0, 458.0, 'N1 Group — تل مظلل كتابي - مقاس 40×40 + 80×80 (مفروش 40 سم)'),
    (1, 2, 'مفرش رانر شانتيلية', '٤٠×١٨٠ سم', 40.0, 'cm', 1, 239.0, 312.0, 'N1 Group — أشكال و ألوان - (40×180) سم'),
    (1, 1, 'مفرش سفرة قطيفة', '١٢٥×٢٤٠ سم', 125.0, 'cm', 1, 519.0, 658.0, 'N1 Group — مبطّن مطبوع - مقاس 125×240 سم'),
    (1, 0, 'طقم مفرش تل مطرز ٣ قطع', '٣ قطع', 3.0, 'pcs', 3, 79.0, 107.0, 'N1 Group — أشكال مقاسة - ١ قطعة تسريحة 80×35 سم + ٢ قطعة كومودينو 35×35 سم'),
    (2, 2, 'دواسة حمام فرو قطعة واحدة', '٥٠×٨٠ سم', 50.0, 'cm', 1, 199.0, 252.0, 'N1 Group — بشعر دواس ألوان - مقاس 50×80 سم'),
    (2, 1, 'طقم دواسة حمام فرو ٢ قطعة', '٢ قطع', 2.0, 'pcs', 2, 359.0, 468.0, 'N1 Group — بشعر دواس ألوان - دواسة 50×80 سم - دواسة 55×55 سم'),
    (2, 0, 'طقم دواسة حمام فرو ٢ قطعة', '٢ قطع', 2.0, 'pcs', 2, 299.0, 372.0, 'N1 Group — بشعر دواس ألوان - دواسة 80×50 سم - دواسة 50×40 سم'),
    (3, 2, 'مشاية شانتيلية دابل فيس برشابير', '٧٠×٢٠٠ سم', 70.0, 'cm', 1, 219.0, 287.0,
     'N1 Group — رسومات و ألوان - مقاس 70×200 سم — نفس الاسم والمقاس مطبوع كمان على كارت تاني على نفس الصفحة بسعر 169 — سِبت صف واحد'),
    (3, 0, 'مشاية شانتيلية برشابير', '٧٠×٢٠٠ سم', 70.0, 'cm', 1, 119.0, 152.0, 'N1 Group — أشكال و ألوان - مقاس 70×200 سم'),
]


def rows():
    out = []
    for i, (rw, cl, name, size, sv, su, pack, price, old, note) in enumerate(P53, 1):
        y, h = ROWS[rw]
        box = [COLS[cl], y, CW, h]
        out.append({
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
            'srcPage': DIR + '/p53', 'flyerFile': DIR + '/p53.jpg',
            'srcBox': box, 'pageNo': 53, 'srcWeb': WEB,
            'id': 'raneen-cb1-p53-%02d' % i, 'flyer': FLYER,
            'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
            'sizeNote': note, 'packCount': pack,
            'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': 'قطعة' if pack > 1 else None,
            'unitType': 'عدد' if pack > 1 else None,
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
            print(r['id'], r['name'][:46], '|', r['size'], '|', r['price'], '/', r['oldPrice'], '| unit', r['unitPrice'])
