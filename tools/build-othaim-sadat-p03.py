#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""العثيم «الإفتتاح الكبير — مدينة السادات» ص٣ — ٣ أعمدة × ٤ صفوف، ١٢ كارت.
كروت فيها أكتر من نكهة بالاسم (فيتراك فراولة/تين · ايزيس ٣ نكهات · سي دي ام بندق/سادة) = صف لكل واحد.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'abdullah-alothaim-markets/grand-opening-offers-sadat-city'
WEB = 'https://www.wowdeals.me/eg/abdullah-alothaim-markets/catalogs/grand-opening-offers-sadat-city'
START, END = '2026-12-31', '2027-01-10'
DATETEXT = 'الإفتتاح الكبير — مدينة السادات · ٣١ ديسمبر ٢٠٢٦ — ١٠ يناير ٢٠٢٧'
PAGE = 3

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
    row(1, 'ليبتون شاي ناعم ٢٥٠ جم', 56.95, 66.0, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 227.80,
        'بقالة', [1, 1, 31, 23], printedDiscount=13),
    row(2, 'نسكافيه ٣×١ ظرف ٨ جم علبة ٢٤ ظرف', 125.95, 144.0, '٢٤ ظرف × ٨ جم', 192.0, 'g', 'كجم', 'وزن', 655.99,
        'بقالة', [34, 1, 32, 23], packCount=24, packSize=8, packUnit='جم',
        sizeNote='البادج المطبوع ١١٪ والحساب ١٢٫٥٪ — البادج اتشال'),
    row(3, 'نسكافيه كلاسيك ٢٠٠ جم كيس', 239.95, 275.0, '٢٠٠ جم', 200.0, 'g', 'كجم', 'وزن', 1199.75,
        'بقالة', [67, 1, 32, 23], printedDiscount=12),
    # الصف الثاني
    row(4, 'نسكافيه كلاسيك ظرف ١٫٨ جم علبة ٢٠ ظرف', 99.95, 125.0, '٢٠ ظرف × ١٫٨ جم', 36.0, 'g', None, None, None,
        'بقالة', [1, 25, 31, 24], printedDiscount=20, packCount=20, packSize=1.8, packUnit='جم'),
    row(5, 'فيتراك مربي ٤٣٠ جم فراولة', 39.95, 52.0, '٤٣٠ جم', 430.0, 'g', 'كجم', 'وزن', 92.91,
        'بقالة', [34, 25, 16, 24], printedDiscount=23),
    row(6, 'فيتراك مربي ٤٣٠ جم تين', 39.95, 52.0, '٤٣٠ جم', 430.0, 'g', 'كجم', 'وزن', 92.91,
        'بقالة', [50, 25, 16, 24], printedDiscount=23),
    row(7, 'ايزيس ٥٠ فلتر كركديه', 55.95, 65.0, '', None, None, None, None, None,
        'بقالة', [67, 25, 11, 24], printedDiscount=13, packCount=50, packUnit='فلتر',
        sizeNote='٥٠ فلتر مطبوع — الوزن غير مطبوع'),
    row(8, 'ايزيس ٥٠ فلتر نعناع', 55.95, 65.0, '', None, None, None, None, None,
        'بقالة', [78, 25, 11, 24], printedDiscount=13, packCount=50, packUnit='فلتر',
        sizeNote='٥٠ فلتر مطبوع — الوزن غير مطبوع'),
    row(9, 'ايزيس ٥٠ فلتر ينسون', 55.95, 65.0, '', None, None, None, None, None,
        'بقالة', [89, 25, 11, 24], printedDiscount=13, packCount=50, packUnit='فلتر',
        sizeNote='٥٠ فلتر مطبوع — الوزن غير مطبوع'),
    # الصف الثالث
    row(10, 'هوهوز / تونيكيز شوكولاتة ١٠ جنيه', 8.45, 10.0, '', None, None, None, None, None,
        'بقالة', [1, 50, 31, 24], printedDiscount=15,
        sizeNote='كارت فيه منتجين مختلفين بسعر ١٠ جنيه مطبوع'),
    row(11, 'سي دي ام شوكولاتة بندق ٣٠ جرام', 32.95, 40.0, '٣٠ جرام', 30.0, 'g', None, None, None,
        'بقالة', [34, 50, 16, 24], printedDiscount=17),
    row(12, 'سي دي ام شوكولاتة سادة ٣٠ جرام', 32.95, 40.0, '٣٠ جرام', 30.0, 'g', None, None, None,
        'بقالة', [50, 50, 16, 24], printedDiscount=17),
    row(13, 'كتاكيتو ويفر شيكولاتة ٣٠ جم', 19.95, 25.0, '٣٠ جم', 30.0, 'g', None, None, None,
        'بقالة', [67, 50, 32, 24], printedDiscount=20),
    # الصف الرابع
    row(14, 'شيبسي بطاطس انواع ١٠ جنيه', 12.95, 15.0, '', None, None, None, None, None,
        'بقالة', [1, 75, 31, 24], printedDiscount=13,
        sizeNote='سعر ١٠ جنيه مطبوع على الكيس؛ كلمة في الاسم المطبوع غير مقروءة — اتشالت'),
    row(15, 'الشمعدان ويفر شيكولاتة انواع ميجا علبة', 26.95, 36.0, '', None, None, None, None, None,
        'بقالة', [34, 75, 32, 24], printedDiscount=26, sizeNote='ميجا علبة — الوزن غير مطبوع'),
    row(16, 'اولكر فينجر علبة', 50.95, 60.0, '', None, None, None, None, None,
        'بقالة', [67, 75, 32, 24], printedDiscount=15,
        sizeNote='المقاس المطبوع غير واضح (٩٦ / ٣٦ جم) — مقاس فاضي'),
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
