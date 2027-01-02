#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""العثيم «الإفتتاح الكبير — مدينة السادات» ص٩ — لحوم ودواجن بالكيلو، ٣ أعمدة × ٤ صفوف. العمود الأول في الصف الرابع فيه كارتين (رومي + دجاج).
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'abdullah-alothaim-markets/grand-opening-offers-sadat-city'
WEB = 'https://www.wowdeals.me/eg/abdullah-alothaim-markets/catalogs/grand-opening-offers-sadat-city'
START, END = '2026-12-31', '2027-01-10'
DATETEXT = 'الإفتتاح الكبير — مدينة السادات · ٣١ ديسمبر ٢٠٢٦ — ١٠ يناير ٢٠٢٧'
PAGE = 9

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
    # الصف الأول — بالكيلو
    row(1, 'سجق/برجر/كفته كندوز فريش', 374.95, 445.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 374.95,
        'لحوم', [1, 1, 31, 23], sizeNote='سعر الكيلو — الأنواع مطبوعة بسعر واحد'),
    row(2, 'اسكالوب كندوز', 494.95, 535.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 494.95,
        'لحوم', [34, 1, 32, 23], sizeNote='سعر الكيلو'),
    row(3, 'كباب طلة كندوز', 484.95, 525.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 484.95,
        'لحوم', [67, 1, 32, 23], sizeNote='سعر الكيلو'),
    # الصف الثاني
    row(4, 'انتركوت كندوز', 494.95, 530.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 494.95,
        'لحوم', [1, 25, 31, 24], sizeNote='سعر الكيلو'),
    row(5, 'مكعبات خضار كندوز', 424.95, 466.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 424.95,
        'لحوم', [34, 25, 32, 24], sizeNote='سعر الكيلو'),
    row(6, 'مفروم كندوز اقتصادي', 414.95, 450.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 414.95,
        'لحوم', [67, 25, 32, 24], sizeNote='سعر الكيلو'),
    # الصف الثالث
    row(7, 'استربس دجاج بارد/طار', 214.95, 265.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 214.95,
        'دواجن', [1, 50, 31, 24], sizeNote='سعر الكيلو — بارد أو طازج بنفس السعر'),
    row(8, 'فخدة ضاني', 526.95, 550.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 526.95,
        'لحوم', [34, 50, 32, 24], sizeNote='سعر الكيلو'),
    row(9, 'رقبة / كتف ضاني', 514.95, 545.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 514.95,
        'لحوم', [67, 50, 32, 24], sizeNote='سعر الكيلو — القطعتين بسعر واحد'),
    # الصف الرابع — العمود الأول فيه كارتين
    row(10, 'وراك رومي طازج', 154.95, 175.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 154.95,
        'دواجن', [1, 75, 31, 10], sizeNote='سعر الكيلو'),
    row(11, 'وراك دجاج طازج', 99.95, 120.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 99.95,
        'دواجن', [1, 86, 31, 13], sizeNote='سعر الكيلو'),
    row(12, 'فيليه دجاج مقرمش بارد/حار', 159.95, 340.95, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 159.95,
        'دواجن', [34, 75, 32, 24], sizeNote='سعر الكيلو — بارد أو حار بنفس السعر'),
    row(13, 'بط طازج', 121.95, 145.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 121.95,
        'دواجن', [67, 75, 32, 24], sizeNote='سعر الكيلو'),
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
