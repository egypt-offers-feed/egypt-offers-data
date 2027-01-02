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
PAGE = 4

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
    row(1, 'حلوة زيت خليط ٢٫٢٥ لتر', 189.95, 217.0, '٢٫٢٥ لتر', 2250.0, 'ml', 'لتر', 'حجم', 84.42,
        'بقالة', [1, 1, 31, 23], printedDiscount=12, sizeNote='البراند على الزجاجة حلوة · قطعة لكل عميل'),
    row(2, 'سلايت عباد ١٫٢ لتر', 226.95, 252.0, '١٫٢ لتر', 1200.0, 'ml', 'لتر', 'حجم', 189.13,
        'بقالة', [34, 1, 32, 23], printedDiscount=10),
    row(3, 'سهر زيت خليط ١ لتر', 69.95, 85.0, '١ لتر', 1000.0, 'ml', 'لتر', 'حجم', 69.95,
        'بقالة', [67, 1, 32, 23], printedDiscount=17, sizeNote='٢ قطعة لكل عميل'),
    # الصف الثاني
    row(4, 'توليدو تونة مفتتة ٤٠ جم ٤ قطعة', 99.95, 126.0, '٤ قطع × ٤٠ جم', 160.0, 'g', 'كجم', 'وزن', 624.69,
        'بقالة', [1, 25, 31, 24], printedDiscount=21, packCount=4, packSize=40, packUnit='جم',
        sizeNote='٢ عرض لكل عميل'),
    row(5, 'توليدو خل ابيض ١ لتر', 9.95, 16.0, '١ لتر', 1000.0, 'ml', 'لتر', 'حجم', 9.95,
        'بقالة', [34, 25, 32, 24], printedDiscount=37),
    row(6, 'روابي سمن نباتي ١٫٥ كجم', 179.95, 203.0, '١٫٥ كجم', 1500.0, 'g', 'كجم', 'وزن', 119.97,
        'بقالة', [67, 25, 16, 24], printedDiscount=11,
        sizeNote='الكارت مطبوع فيه روابي / جنة وقشطة / نيوزيلاندي — صف لكل براند'),
    row(7, 'جنة سمن نباتي ١٫٥ كجم', 179.95, 203.0, '١٫٥ كجم', 1500.0, 'g', 'كجم', 'وزن', 119.97,
        'بقالة', [83, 25, 16, 24], printedDiscount=11,
        sizeNote='الكارت مطبوع فيه روابي / جنة وقشطة / نيوزيلاندي — صف لكل براند'),
    # الصف الثالث
    row(8, 'الملكة مكرونة جامبو انواع ١ كجم', 34.95, 40.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 34.95,
        'بقالة', [1, 50, 31, 24], printedDiscount=12),
    row(9, 'ريحانة أرز فاخر ٥ كجم', 168.95, 193.0, '٥ كجم', 5000.0, 'g', 'كجم', 'وزن', 33.79,
        'بقالة', [34, 50, 32, 24],
        sizeNote='البادج المطبوع ١٠٪ والحساب ١٢٫٤٪ — البادج اتشال'),
    row(10, 'هالي أرز أبيض مصري ٥ كجم', 125.95, 135.5, '٥ كجم', 5000.0, 'g', 'كجم', 'وزن', 25.19,
        'بقالة', [67, 50, 32, 24], sizeNote='بادج BEST PRICE بدون نسبة'),
    # الصف الرابع
    row(11, 'ميرو لين بودر ٥٠٠ جم كاش باك', 499.95, 575.0, '٥٠٠ جم', 500.0, 'g', None, None, None,
        'بقالة', [1, 75, 31, 24], printedDiscount=13,
        sizeNote='كاش باك مطبوع · العبوة مكتوب عليها ١٥٠٠ مل والاسم ٥٠٠ جم — من غير سعر وحدة'),
    row(12, 'الاصيل دقيق ١ كجم', 23.95, 27.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 23.95,
        'بقالة', [34, 75, 32, 24], printedDiscount=11),
    row(13, 'هالي سكر ١ كيلو', 28.95, 32.0, '١ كيلو', 1000.0, 'g', 'كجم', 'وزن', 28.95,
        'بقالة', [67, 75, 32, 24], printedDiscount=10),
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
