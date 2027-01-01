#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٥٢ (Tank شغيل ستايل — تانكات وبوكسات وزجاجات) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — الأدوات المنزلية — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — أدوات منزلية'
CAT = 'منزل وأجهزة'

CW = 24.5
COLS = [0.5, 25.0, 49.5, 74.5]
ROWS = [(30.5, 13.2), (43.7, 12.6), (56.3, 12.8), (69.1, 12.6), (81.7, 12.6)]

# (row, col, name, size, size_value, size_unit, pack, price, old, note)
P52 = [
    (0, 3, 'أيس تانك ٢٫٥ لتر', '٢٫٥ لتر', 2.5, 'l', 1, 239.0, 277.0,
     'Tank — Ice Tank, 2.5L, Insulated Plastic Cooler, BPA Free, Leakproof - Red · الطبعة مكتوبة أحمر/Red والصورة بلون مختلف — اللون مش متحقق'),
    (0, 2, 'أيس تانك ٦ لتر أحمر', '٦ لتر', 6.0, 'l', 1, 309.0, 382.0,
     'Tank — Ice Tank, 6L, Insulated Plastic Cooler, BPA Free, Leakproof - Red'),
    (0, 1, 'أيس تانك ١٢ لتر', '١٢ لتر', 12.0, 'l', 1, 395.0, 623.0,
     'Tank — Ice Tank, 12L, Insulated Plastic Cooler, BPA Free, Leakproof - Red · الطبعة مكتوبة أحمر/Red والصورة بلون مختلف — اللون مش متحقق'),
    (0, 0, 'أيس تانك ستايل ١٦ لتر أزرق غامق', '١٦ لتر', 16.0, 'l', 1, 485.0, 618.0,
     'Tank — Ice Tank Style, 16L, Insulated Plastic Cooler, BPA Free, Leakproof - Dark Blue'),
    (1, 3, 'أيس تانك سوپر كول ٢٠ لتر أحمر', '٢٠ لتر', 20.0, 'l', 1, 695.0, 878.0,
     'Tank — Ice Tank Super Cool, 20L, Insulated Plastic Cooler, BPA Free, Leakproof - Red'),
    (1, 2, 'أيس تانك سوپر كول ٤٥ لتر بنفسجي', '٤٥ لتر', 45.0, 'l', 1, 1275.0, 1525.0,
     'Tank — Ice Tank Super Cool, 45L, Insulated Plastic Cooler, BPA Free, Leakproof - Purple'),
    (1, 1, 'أيس بوكس ٥ لتر', '٥ لتر', 5.0, 'l', 1, 499.0, 613.0,
     'Tank — Ice Box, 5L, Insulated Plastic Cooler, BPA Free, Leakproof - Red · الطبعة مكتوبة أحمر/Red والصورة بلون مختلف — اللون مش متحقق'),
    (1, 0, 'أيس بوكس ١٠ لتر أحمر', '١٠ لتر', 10.0, 'l', 1, 625.0, 818.0,
     'Tank — Ice Box, 10L, Insulated Plastic Cooler, BPA Free, Leakproof - Red'),
    (2, 3, 'أيس بوكس ٢٣ لتر', '٢٣ لتر', 23.0, 'l', 1, 1035.0, 1358.0,
     'Tank — Ice Box, 23L, Insulated Plastic Cooler, BPA Free, Leakproof - Red · الطبعة مكتوبة أحمر/Red والصورة بلون مختلف — اللون مش متحقق'),
    (2, 2, 'أيس بوكس ٤٥ لتر أحمر', '٤٥ لتر', 45.0, 'l', 1, 1725.0, 2250.0,
     'Tank — Ice Box, 45L, Insulated Plastic Cooler, BPA Free, Leakproof - Red'),
    (2, 1, 'أيس تانك ١٦ لتر + أيس تانك ٢٫٥ لتر + زجاجة سوپر كول ١ لتر', '١٩٫٥ لتر', 19.5, 'l', None, 709.0, 838.0,
     'Tank — باقة (TANK-IT-16L + CRT-MF-IT-2.5L + BTI Super Cool 1L) — المقاس مجموع 16 + 2.5 + 1 لتر · طقم مختلط مش عدد قطع من نفس المنتج'),
    (2, 0, 'أيس بوكس ٢٣ لتر + أيس تانك ٦ لتر', '٢٩ لتر', 29.0, 'l', None, 1149.0, 1505.0,
     'Tank — باقة (Ice Box 23 L + Ice Tank 6 L) — المقاس مجموع 23 + 6 لتر · طقم مختلط مش عدد قطع من نفس المنتج'),
    (3, 3, 'زجاجتين تانك سوپر كول ميني ٦٥٠ مل مطبوعة (تصميم الفضاء + تصميم كورة القدم)', '٢ × ٦٥٠ مل', 1300.0, 'ml', 2, 399.0, 528.0,
     'Tank — Tank Super Cool Mini Bundle, 650ml, Printed - Football Design + Space Design'),
    (3, 2, 'زجاجتين تانك سوپر كول ميني ٦٥٠ مل (موف + فضي)', '٢ × ٦٥٠ مل', 1300.0, 'ml', 2, 349.0, 468.0,
     'Tank — Super Cool Mini Bottle 650ml (Purple + Silver)'),
    (3, 1, 'زجاجة تانك ترايتن ٨٠٠ مل أزرق', '٨٠٠ مل', 800.0, 'ml', 1, 189.0, 232.0,
     'Tank — Tank Tritan, Twist Cap, 800ml, Plastic Bottle, BPA Free, Leakproof - Blue'),
    (3, 0, 'زجاجة تانك ترايتن ٥٥٠ مل أزرق', '٥٥٠ مل', 550.0, 'ml', 1, 139.0, 167.0,
     'Tank — Tank Tritan, Twist Cap, 550ml, Plastic Bottle, BPA Free, Leakproof - Blue'),
    (4, 3, 'تانك جو ٨٠٠ مل أزرق فاتح', '٨٠٠ مل', 800.0, 'ml', 1, 89.0, 112.0,
     'Tank — Tank Go, 800ml, Polypropylene Plastic Bottle, BPA Free, Leakproof - Blue'),
    (4, 2, 'تانك موف ٧٥٠ مل أسود', '٧٥٠ مل', 750.0, 'ml', 1, 799.0, 948.0,
     'Tank — Tank Move, 750ml, Black, Stainless Steel Bottle, BPA Free, Insulated, Leakproof'),
    (4, 1, 'تانك موف ٥٥٠ مل أسود', '٥٥٠ مل', 550.0, 'ml', 1, 699.0, 833.0,
     'Tank — Tank Move, 550ml, Black, Stainless Steel Bottle, BPA Free, Insulated, Leakproof'),
    (4, 0, 'تانك موف ٣٥٠ مل أسود', '٣٥٠ مل', 350.0, 'ml', 1, 599.0, 713.0,
     'Tank — Tank Move, 350ml, Black, Stainless Steel Bottle, BPA Free, Insulated, Leakproof'),
]


def rows():
    out = []
    for i, (rw, cl, name, size, sv, su, pack, price, old, note) in enumerate(P52, 1):
        y, h = ROWS[rw]
        box = [COLS[cl], y, CW, h]
        unit = round(price / pack, 2) if pack else None
        out.append({
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
            'srcPage': DIR + '/p52', 'flyerFile': DIR + '/p52.jpg',
            'srcBox': box, 'pageNo': 52, 'srcWeb': WEB,
            'id': 'raneen-cb1-p52-%02d' % i, 'flyer': FLYER,
            'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
            'sizeNote': note, 'packCount': pack,
            'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': 'قطعة' if pack and pack > 1 else None,
            'unitType': 'عدد' if pack and pack > 1 else None,
            'unitPrice': unit,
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
            print(r['id'], r['name'][:52], '|', r['size'], '|', r['price'], '/', r['oldPrice'], '| unit', r['unitPrice'])
