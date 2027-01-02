#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""العثيم «الإفتتاح الكبير — مدينة السادات» ص٧ — مخبوزات، ٣ أعمدة × ٤ صفوف. أسعار بدون قديم وبدون بادجات.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'abdullah-alothaim-markets/grand-opening-offers-sadat-city'
WEB = 'https://www.wowdeals.me/eg/abdullah-alothaim-markets/catalogs/grand-opening-offers-sadat-city'
START, END = '2026-12-31', '2027-01-10'
DATETEXT = 'الإفتتاح الكبير — مدينة السادات · ٣١ ديسمبر ٢٠٢٦ — ١٠ يناير ٢٠٢٧'
PAGE = 7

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
    row(1, 'كرواسون ساده قطعة', 25.0, None, '', None, None, None, None, None,
        'مخبوزات', [1, 1, 31, 23], sizeNote='سعر القطعة — الوزن غير مطبوع'),
    row(2, 'باتيه جبنه شيدر اسبريد قطعه', 27.0, None, '', None, None, None, None, None,
        'مخبوزات', [34, 1, 32, 23], sizeNote='سعر القطعة — الوزن غير مطبوع'),
    row(3, 'باتيه جبنه بيضاء قطعه', 27.0, None, '', None, None, None, None, None,
        'مخبوزات', [67, 1, 32, 23], sizeNote='سعر القطعة — الوزن غير مطبوع'),
    # الصف الثاني
    row(4, 'دونت أنواع بامبوليني', 50.0, None, '', None, None, None, None, None,
        'مخبوزات', [1, 25, 31, 24], sizeNote='أنواع مطبوعة بدون عدد أو وزن — صف واحد'),
    row(5, 'عيش وسط ٥ قطعه', 20.0, None, '٥ قطع', None, None, None, None, None,
        'مخبوزات', [34, 25, 32, 24], packCount=5, packUnit='قطعة',
        sizeNote='عدد قطع مطبوع — الوزن غير مطبوع'),
    row(6, 'فطير زبده بلدي كبيره', 95.0, None, '', None, None, None, None, None,
        'مخبوزات', [67, 25, 32, 24], sizeNote='الحجم مطبوع «كبيره» بدون وزن'),
    # الصف الثالث
    row(7, 'كيك الذره البسيسته ٢٥٠ جم', 42.5, None, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 170.0,
        'مخبوزات', [1, 50, 31, 24]),
    row(8, 'منين ساده ١٠٠٪ قمح كامل ٢٥٠ جم', 52.5, None, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 210.0,
        'مخبوزات', [34, 50, 32, 24]),
    row(9, 'منين عجوه ١٠٠٪ قمح كامل ٢٥٠ جم', 52.5, None, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 210.0,
        'مخبوزات', [67, 50, 32, 24]),
    # الصف الرابع
    row(10, 'بسكوت نشادر زبده ٢٥٠ جم', 65.0, None, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 260.0,
        'مخبوزات', [1, 75, 31, 24]),
    row(11, 'بيتي فور سابليه تارت اسبشيال ٢٥٠ جم', 80.0, None, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 320.0,
        'مخبوزات', [34, 75, 32, 24]),
    row(12, 'بقسماط شوفان حبه كامله ٢٥٠ جم', 40.0, None, '٢٥٠ جم', 250.0, 'g', 'كجم', 'وزن', 160.0,
        'مخبوزات', [67, 75, 32, 24]),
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
