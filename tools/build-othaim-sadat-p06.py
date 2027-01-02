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
PAGE = 6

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
    row(1, 'العابد سمان مجمد ٢ قطعة', 89.95, 102.0, '٢ قطعة', None, None, None, None, None,
        'بقالة', [1, 1, 31, 23], printedDiscount=11, packCount=2, packUnit='قطعة',
        sizeNote='٢ قطعة مطبوعة — الوزن غير مطبوع'),
    row(2, 'وادي فود دجاج مجمد', 118.95, 144.95, '', None, None, None, None, None,
        'بقالة', [34, 1, 32, 23],
        sizeNote='مقاسات متعددة: ٩٠٠ / ١٠٠٠ جم — البادج ١٦٪ والحساب ١٧٫٩٪ فاتشال'),
    row(3, 'العابد صدور بط مجمد', 104.95, 125.95, '', None, None, None, None, None,
        'بقالة', [67, 1, 32, 23], printedDiscount=16, sizeNote='الوزن غير مطبوع على الكارت'),
    # الصف الثاني
    row(4, 'شيكيتا برجر جامبو ١٫٥ كيلو', 224.95, 255.0, '١٫٥ كيلو', 1500.0, 'g', 'كجم', 'وزن', 149.97,
        'بقالة', [1, 25, 31, 24], printedDiscount=11),
    row(5, 'حلواني ناجتس دجاج ١ كجم', 229.95, 290.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 229.95,
        'بقالة', [34, 25, 32, 24], printedDiscount=20,
        sizeNote='الرقم ١ مطبوع في الاسم كألف («اكجم»)'),
    row(6, 'اطياب ستربس دجاج ١ كجم علبة', 304.95, 355.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 304.95,
        'بقالة', [67, 25, 32, 24], printedDiscount=14,
        sizeNote='الرقم ١ مطبوع في الاسم كألف («اكجم»)'),
    # الصف الثالث
    row(7, 'جيفرس كس ملوكية مجمدة ٤٠٠ جم', 17.95, 24.0, '٤٠٠ جم', 400.0, 'g', 'كجم', 'وزن', 44.88,
        'بقالة', [1, 50, 31, 24], printedDiscount=25),
    row(8, 'جيفرس بسلة بالجزر ٤٠٠ جم', 42.95, 53.0, '٤٠٠ جم', 400.0, 'g', 'كجم', 'وزن', 107.38,
        'بقالة', [34, 50, 32, 24], printedDiscount=18),
    row(9, 'فارم فريتس بطاطس بوم فريت ٢٫٥ كجم', 168.95, 190.0, '٢٫٥ كجم', 2500.0, 'g', 'كجم', 'وزن', 67.58,
        'بقالة', [67, 50, 32, 24], printedDiscount=11),
    # الصف الرابع
    row(10, 'يتي ميمر محشي ٧٠٠ جم', 125.95, 145.0, '٧٠٠ جم', 700.0, 'g', 'كجم', 'وزن', 179.93,
        'بقالة', [1, 75, 31, 24], printedDiscount=13),
    row(11, 'يتي سمبوسك جبنة ٤٠٠ جرام', 74.95, 85.0, '٤٠٠ جرام', 400.0, 'g', 'كجم', 'وزن', 187.38,
        'بقالة', [34, 75, 32, 24], printedDiscount=11),
    row(12, 'سكاي فيش جمبري مقشر مجمد', 265.95, 320.0, '', None, None, None, None, None,
        'بقالة', [67, 75, 32, 24],
        sizeNote='الوزن غير مطبوع · البادج ٤١٪ والحساب ١٦٫٩٪ فاتشال'),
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
