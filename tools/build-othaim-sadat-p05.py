#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""العثيم «الإفتتاح الكبير — مدينة السادات» ص٤ — ٣ أعمدة × ٤ صفوف.
كارت السمن فيه براندين مطبوعين (روابي / جنة) → صفين. ريحانة البادج ١٠٪ والحساب ١٢٫٤٪ → البادج اتشال.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'abdullah-alothaim-markets/grand-opening-offers-sadat-city'
WEB = 'https://www.wowdeals.me/eg/abdullah-alothaim-markets/catalogs/grand-opening-offers-sadat-city'
START, END = '2026-12-31', '2027-01-10'
DATETEXT = 'الإفتتاح الكبير — مدينة السادات · ٣١ ديسمبر ٢٠٢٦ — ١٠ يناير ٢٠٢٧'
PAGE = 5

AR = '٠١٢٣٤٥٦٧٨٩'


def nkey(t):
    t = ''.join(str(AR.index(c)) if c in AR else c for c in t)
    for ch in (' ', '\u060c', ',', '\u00d7', '*', '/', '-', '\u0640', ':', '\u061b'):
        t = t.replace(ch, '')
    return t


def row(n, name, price, old, size, sv, su, ub, ut, up, cat, box,
        printedDiscount=None, packCount=None, packSize=None, packUnit=None, sizeNote=None):
    r = {
        'id': 'othaim-sadat-p%02d-%02d' % (PAGE, n),
        'store': 'العثيم',
        'name': name,
        'price': price,
        'oldPrice': old,
        'startDate': START,
        'endDate': END,
        'dateText': DATETEXT,
        'endType': 'date',
        'category': cat,
        'image': '',
        'size': size,
        'alsoAt': [],
        'srcPage': '%s/p%02d' % (SLUG, PAGE),
        'flyerFile': 'magazines/%s/p%02d.jpg' % (SLUG, PAGE),
        'srcBox': box,
        'pageNo': PAGE,
        'srcWeb': WEB,
        'sizeValue': sv,
        'sizeUnit': su,
        'unitBasis': ub,
        'unitType': ut,
        'unitPrice': up,
        'printedDiscount': printedDiscount,
        'packCount': packCount,
        'packSize': packSize,
        'packUnit': packUnit,
        'sizeNote': sizeNote,
        'productKey': nkey(name) + '|' + nkey(size),
    }
    if up is None:
        r['no_unit'] = True
    if old and old > price:
        r['discountCalc'] = round((old - price) * 100.0 / old, 1)
    return r


ROWS = [
    # الصف الأول
    row(1, 'جبنه رودس فيتا طبيعي جولد ٢٥٠ جم ٢ قطعة', 79.95, 102.0, '٢ قطع × ٢٥٠ جم', 500.0, 'g', 'كجم', 'وزن', 159.90,
        'بقالة', [1, 1, 31, 23], printedDiscount=21, packCount=2, packSize=250, packUnit='جم'),
    row(2, 'لبنيتا جبن مثلثات ٢٤ قطعة', 129.95, 148.0, '٢٤ قطعة', None, None, None, None, None,
        'بقالة', [34, 1, 32, 23], printedDiscount=12, packCount=24, packUnit='قطعة',
        sizeNote='٢٤ قطعة مطبوعة — الوزن غير مطبوع'),
    row(3, 'المراعي حليب كامل الدسم ١ لتر', 50.95, 57.0, '١ لتر', 1000.0, 'ml', 'لتر', 'حجم', 50.95,
        'بقالة', [67, 1, 32, 23], printedDiscount=10),
    # الصف الثاني
    row(4, 'المراعي زبادي طبيعي ١+٠', 49.95, 69.0, '', None, None, None, None, None,
        'بقالة', [1, 25, 15, 24],
        sizeNote='المقاس المطبوع غير واضح (٥٠ جم + ٥٠) — مقاس فاضي · البادج ٢٩٪ والحساب ٢٧٫٦٪ فاتشال'),
    row(5, 'المراعي زبادي لايت ١+٠', 49.95, 69.0, '', None, None, None, None, None,
        'بقالة', [16, 25, 15, 24],
        sizeNote='المقاس المطبوع غير واضح (٥٠ جم + ٥٠) — مقاس فاضي · البادج ٢٩٪ والحساب ٢٧٫٦٪ فاتشال'),
    row(6, 'دومتي موزاريلا مبشور ٨٠٠ جم', 89.95, 99.0, '٨٠٠ جم', 800.0, 'g', 'كجم', 'وزن', 112.44,
        'بقالة', [34, 25, 32, 24], sizeNote='بادج BEST PRICE بدون نسبة'),
    row(7, 'دومتي جبنة فيتا ٥٠٠ جم', 42.95, 59.0, '٥٠٠ جم', 500.0, 'g', 'كجم', 'وزن', 85.90,
        'بقالة', [67, 25, 11, 24], printedDiscount=27),
    row(8, 'دومتي جبنة اسطنبولي ٥٠٠ جم', 42.95, 59.0, '٥٠٠ جم', 500.0, 'g', 'كجم', 'وزن', 85.90,
        'بقالة', [78, 25, 11, 24], printedDiscount=27),
    row(9, 'دومتي جبنة زيتون ٥٠٠ جم', 42.95, 59.0, '٥٠٠ جم', 500.0, 'g', 'كجم', 'وزن', 85.90,
        'بقالة', [89, 25, 11, 24], printedDiscount=27),
    # الصف الثالث
    row(10, 'ريدبل مشروب طاقة ٤ قطع ٢٥٠ مل', 206.95, 220.95, '٤ قطع × ٢٥٠ مل', 1000.0, 'ml', 'لتر', 'حجم', 206.95,
        'بقالة', [1, 50, 31, 24], packCount=4, packSize=250, packUnit='مل',
        sizeNote='بادج BEST PRICE بدون نسبة'),
    row(11, 'كوكاكولا مشروب غازى ١٫٤٥ لتر', 36.95, 40.0, '١٫٤٥ لتر', 1450.0, 'ml', 'لتر', 'حجم', 25.48,
        'بقالة', [34, 50, 32, 24], sizeNote='بادج BEST PRICE بدون نسبة'),
    row(12, 'المراعي زبدة طبيعي غير مملحة ٢٠٠ جم', 194.95, 262.0, '٢٠٠ جم', 200.0, 'g', 'كجم', 'وزن', 974.75,
        'بقالة', [67, 50, 32, 24], printedDiscount=25),
    # الصف الرابع
    row(13, 'أكوا دلتا مياه', 94.95, 130.0, '', None, None, None, None, None,
        'بقالة', [1, 75, 31, 24], printedDiscount=27,
        sizeNote='مقاسات متعددة: ٦٠٠ مل / ١٫٥ لتر — العدد غير محدد'),
    row(14, 'المراعي عصير طبيعي انواع ٢٣٢ مل ٢ قطعة', 28.95, 34.0, '٢ قطع × ٢٣٢ مل', 464.0, 'ml', 'لتر', 'حجم', 62.39,
        'بقالة', [34, 75, 32, 24], packCount=2, packSize=232, packUnit='مل',
        sizeNote='البادج ٢٠٪ والحساب ١٤٫٩٪ — البادج اتشال'),
    row(15, 'بيبسي / سفن اب / ميرندا مشروب غازى ٣٣٠ مل ٢ قطعة', 26.95, 30.0, '٢ قطع × ٣٣٠ مل', 660.0, 'ml', 'لتر', 'حجم', 40.83,
        'بقالة', [67, 75, 32, 24], printedDiscount=10, packCount=2, packSize=330, packUnit='مل'),
]

if __name__ == '__main__':
    if '--apply' in sys.argv:
        p = os.path.join(ROOT, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {o.get('id') for o in data}
        added = 0
        for r in ROWS:
            if r['id'] in have:
                continue
            data.append(r)
            added += 1
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('added', added, 'total', len(data))
    else:
        for r in ROWS:
            print(json.dumps(r, ensure_ascii=False))
