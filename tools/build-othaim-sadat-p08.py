#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""العثيم «الإفتتاح الكبير — مدينة السادات» ص٨ — أجبان ولحوم وأوليفز، ٣ أعمدة × ٤ صفوف. سعر قديم مشطوب بدون بادج نسبي.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'abdullah-alothaim-markets/grand-opening-offers-sadat-city'
WEB = 'https://www.wowdeals.me/eg/abdullah-alothaim-markets/catalogs/grand-opening-offers-sadat-city'
START, END = '2026-12-31', '2027-01-10'
DATETEXT = 'الإفتتاح الكبير — مدينة السادات · ٣١ ديسمبر ٢٠٢٦ — ١٠ يناير ٢٠٢٧'
PAGE = 8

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
    # الصف الأول — ٢٠٠ جم
    row(1, 'جبن مسدام رويال ٢٠٠ جم', 118.95, 176.95, '٢٠٠ جم', 200.0, 'g', 'كجم', 'وزن', 594.75,
        'أجبان', [1, 1, 31, 23]),
    row(2, 'جبن مدخن هولندي مستورد ٢٠٠ جم', 114.95, 164.95, '٢٠٠ جم', 200.0, 'g', 'كجم', 'وزن', 574.75,
        'أجبان', [34, 1, 32, 23]),
    row(3, 'امتال جبن مستورد ٢٠٠ جم', 121.95, 147.95, '٢٠٠ جم', 200.0, 'g', 'كجم', 'وزن', 609.75,
        'أجبان', [67, 1, 32, 23]),
    # الصف الثاني — ٢٥٠ جم
    row(4, 'شيدر احمر مستورد ٢٥٠ جم', 97.75, 125.95, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 391.0,
        'أجبان', [1, 25, 31, 24]),
    row(5, 'ماينز فلامنك ٢٥٠ جم', 139.0, 167.95, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 556.0,
        'أجبان', [34, 25, 32, 24]),
    row(6, 'موبي جبنه ريكفورد ٢٥٠ جم', 107.25, 142.5, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 429.0,
        'أجبان', [67, 25, 32, 24]),
    # الصف الثالث — ٢٥٠ جم
    row(7, 'اطياب لحم رومي جاهز مدخن ٢٥٠ جم', 107.95, 142.95, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 431.8,
        'لحوم', [1, 50, 31, 24]),
    row(8, 'جبن رومي قديم ٢٥٠ جم', 91.95, 104.95, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 367.8,
        'أجبان', [34, 50, 32, 24]),
    row(9, 'جبن دينا فلمنك ٢٥٠ جم', 104.95, 141.0, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 419.8,
        'أجبان', [67, 50, 32, 24]),
    # الصف الرابع — ٢٥٠ جم
    row(10, 'حلواني حلاوه سادة ٢٥٠ جم', 25.95, 33.95, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 103.8,
        'بقالة', [1, 75, 31, 24]),
    row(11, 'زيتون اسباني جامبو ٢٥٠ جم', 46.95, 54.95, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 187.8,
        'بقالة', [34, 75, 32, 24]),
    row(12, 'حلواني لانشون سادة/بهار/زيتون ٢٥٠ جم', 79.95, 104.95, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 319.8,
        'لحوم', [67, 75, 32, 24],
        sizeNote='الأنواع مطبوعة في الاسم بسعر واحد — صف واحد'),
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
