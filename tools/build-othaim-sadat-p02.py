#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""العثيم «الإفتتاح الكبير — مدينة السادات» ص٢ — شبكة ٣ أعمدة × ٤ صفوف = ١٢ كارت بسعر مطبوع.
كل كارت = صف. «تمارا» العدد المطبوع وسط الاسم غير مقروء → اتشال. «ريڤولي» الوزن المطبوع مستحيل → مقاس فاضي.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'abdullah-alothaim-markets/grand-opening-offers-sadat-city'
WEB = 'https://www.wowdeals.me/eg/abdullah-alothaim-markets/catalogs/grand-opening-offers-sadat-city'
START, END = '2026-12-31', '2027-01-10'
DATETEXT = 'الإفتتاح الكبير — مدينة السادات · ٣١ ديسمبر ٢٠٢٦ — ١٠ يناير ٢٠٢٧'
PAGE = 2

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


C1, C2, C3 = [1, 1, 31, 23], [34, 1, 32, 23], [67, 1, 32, 23]

ROWS = [
    # الصف الأول
    row(1, 'كلوريل مجموعة ٤ قطع', 124.95, 137.0, '٤ قطع', None, None, None, None, None,
        'منظفات', C1, packCount=4, sizeNote='بادج BEST PRICE بدون نسبة'),
    row(2, 'برسيل جل اتوماتيك ٣ لتر', 245.95, 301.0, '٣ لتر', 3000.0, 'ml', 'لتر', 'حجم', 81.98,
        'منظفات', C2, printedDiscount=18),
    row(3, 'اوكسي اوتوماتيك ٦ كجم', 358.95, 397.0, '٦ كجم', 6000.0, 'g', 'كجم', 'وزن', 59.83,
        'منظفات', C3, printedDiscount=10, sizeNote='Family size'),
    # الصف الثاني
    row(4, 'تمارا مناديل وجه ٣ قطع', 49.95, 86.0, '٣ قطع', None, None, None, None, None,
        'مناديل وورقيات', [1, 25, 31, 24], printedDiscount=41, packCount=3,
        sizeNote='العدد المطبوع وسط الاسم غير مقروء — اتشال'),
    row(5, 'بريل سائل منظف أطباق ٤ لتر', 190.95, 211.0, '٤ لتر', 4000.0, 'ml', 'لتر', 'حجم', 47.74,
        'منظفات', [34, 25, 32, 24], sizeNote='بادج BEST PRICE بدون نسبة'),
    row(6, 'باهي مسحوق غسيل يدوي ٢ كجم', 145.95, 161.0, '٢ كجم', 2000.0, 'g', 'كجم', 'وزن', 72.98,
        'منظفات', [67, 25, 32, 24], sizeNote='بادج BEST PRICE بدون نسبة'),
    # الصف الثالث
    row(7, 'ديفا شاور جل فخامة ٣ لتر', 214.95, 250.0, '٣ لتر', 3000.0, 'ml', 'لتر', 'حجم', 71.65,
        'العناية الشخصية', [1, 50, 31, 24], printedDiscount=15),
    row(8, 'لوكس هاندواش الياسمين ٥٠٠ مل', 79.95, 96.0, '٥٠٠ مل', 500.0, 'ml', 'لتر', 'حجم', 159.90,
        'العناية الشخصية', [34, 50, 32, 24], sizeNote='بادج BEST PRICE بدون نسبة'),
    row(9, 'ريڤولي جوى صابون ٤ قطع', 58.95, 67.0, '', None, None, None, None, None,
        'العناية الشخصية', [67, 50, 32, 24], printedDiscount=12, packCount=4,
        sizeNote='الوزن المطبوع غير واضح (١٠ جم) — مقاس فاضي'),
    # الصف الرابع
    row(10, 'شير مناديل وجه ٦٠٠ منديل + ٣ قطع', 69.95, 85.0, '٣ قطع × ٦٠٠ منديل', 1800.0, 'pcs', None, None, None,
        'مناديل وورقيات', [1, 75, 31, 24], printedDiscount=17, packCount=3, packSize=600, packUnit='منديل'),
    row(11, 'شير صابون سائل ليمون ٨ كيلو', 239.95, 290.0, '٨ كجم', 8000.0, 'g', 'كجم', 'وزن', 29.99,
        'منظفات', [34, 75, 32, 24], printedDiscount=17),
    row(12, 'شير هاندووش انواع ٥٠٠ مل', 39.95, 47.0, '٥٠٠ مل', 500.0, 'ml', 'لتر', 'حجم', 79.90,
        'العناية الشخصية', [67, 75, 32, 24], printedDiscount=15),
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
