#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-15-december — صفحات ٣٦-٣٨ (آخر الكتالوج).
ص٣٦ منظفات · ص٣٧ تجميل · ص٣٨ تجميل. البادجات بمقاس حقيقي وسعر حقيقي = صف لوحده.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيت الجملة'
SLUG = 'beit-elgomla/winter-offers-15-december'
DIR = 'magazines/' + SLUG
START, END = '2026-12-15', '2026-12-26'
SRC_WEB = 'https://www.wowdeals.me/eg/beit-elgomla/catalogs/winter-offers-15-december'
BRANCH = 'جميع الفروع'
DATETEXT = 'عرض الشتاء — من ١٥ إلى ٢٦ ديسمبر ٢٠٢٦'

CLEAN = 'منظفات'
CARE = 'العناية الشخصية'

R1, R2, R3 = 21.8, 44.6, 66.0
X1, X2 = 5.7, 52.0
W1, W2, H = 42.5, 42.3, 21.0
WIDE = [15.1, 66.5, 69.8, 20.0]


def card(page, idx, name, size, price, old, cat, unit, box, pack=None, note=None):
    return (page, idx, name, size, price, old, cat, unit, box, pack, note)


CARDS = [
    # ---- ص٣٦ منظفات
    card(36, 1, 'فيبا سائل اطباق انواع', '٣ لتر', 139.95, 162.0, CLEAN, (3000.0, 'ml', 'لتر', 'حجم'), [X1, R1, W1, H]),
    card(36, 2, 'فلفيتا جيل اوتوماتيك انواع', '٣ لتر', 199.95, 328.0, CLEAN, (3000.0, 'ml', 'لتر', 'حجم'), [X2, R1, W2, H]),
    card(36, 3, 'اوكسي جيل اوتوماتيك انواع', '٢٫٥ لتر', 189.95, 225.0, CLEAN, (2500.0, 'ml', 'لتر', 'حجم'), [X1 + 0.3, R2 - 1.2, 12.0, 6.0]),
    card(36, 4, 'اوكسي جيل اوتوماتيك انواع', '٣ لتر', 219.95, 260.0, CLEAN, (3000.0, 'ml', 'لتر', 'حجم'), [X1 + 12.5, R2, W1 - 12.5, H]),
    card(36, 5, 'دوش طابون بار', '١١٠ جم × ٤', 52.95, 60.0, CLEAN, (110.0, 'g', 'كجم', 'وزن'), [X2, R2, W2, H], 4),
    card(36, 6, 'اسبير وكس سباركس دايموند كبسولات اطباق', '٦٠ ق', 532.95, 685.0, CLEAN, (60.0, 'pcs', 'قطعة', 'عدد'), [X1, R3, W1, H]),
    card(36, 7, 'تايد جيل انواع', '٢٫٣٥ لتر - ٢٫٥ لتر', 205.95, 255.0, CLEAN, None, [X2 + 12.5, R3, W2 - 25.0, H]),
    card(36, 8, 'تايد جيل انواع', '٣ لتر', 240.95, 299.0, CLEAN, (3000.0, 'ml', 'لتر', 'حجم'), [X2 + 0.3, R3 - 1.2, 12.0, 6.0]),
    card(36, 9, 'تايد جيل انواع', '٥٫٥ لتر', 272.95, 355.0, CLEAN, (5500.0, 'ml', 'لتر', 'حجم'), [X2 + W2 - 12.5, R3 - 1.2, 12.0, 6.0]),
    # ---- ص٣٧ تجميل
    card(37, 1, 'دي نايس شاور جيل انواع', '٢٫٥ لتر', 129.95, 155.0, CARE, (2500.0, 'ml', 'لتر', 'حجم'), [X1, R1, W1, H]),
    card(37, 2, 'نيفيا رول اون انواع رجالي - حريمي', '٥٠ مل', 78.95, 99.0, CARE, None, [X2, R1, W2, H]),
    card(37, 3, 'كلوس اب معجون ريد هوت - نعناع اخضر', '١٠٠ مل', 44.95, 49.0, CARE, (100.0, 'ml', 'لتر', 'حجم'), [X1, R2, W1, H]),
    card(37, 4, 'باليت سيمي كيت حجبه انواع', '٥٠ مل', 104.95, 125.0, CARE, None, [X2, R2, W2, H]),
    card(37, 5, 'لوكس هاند ووش انواع', '٥٠٠ مل', 84.95, 89.0, CARE, (500.0, 'ml', 'لتر', 'حجم'), WIDE),
    # ---- ص٣٨ تجميل
    card(38, 1, 'ريفولي شاور جيل انواع', '١ لتر', 89.95, 120.0, CARE, (1000.0, 'ml', 'لتر', 'حجم'), [X1, R1, W1, H]),
    card(38, 2, 'سباركل كريم انواع', '٣٠٠ مل', 58.95, 82.0, CARE, (300.0, 'ml', 'لتر', 'حجم'), [X2, R1, W2, H]),
    card(38, 3, 'سباركل شامبو انواع', '٣٠ جم', 62.95, 85.0, CARE, None, [X2 + 0.3, R2 - 1.2, 12.0, 6.0]),
    card(38, 4, 'سوفيكو كيدز شاور جيل خوخ - لافندر - فراوله وفانيليا', '٣٠٠ مل', 82.95, 110.0, CARE, (300.0, 'ml', 'لتر', 'حجم'), [X1, R2, W1, H]),
    card(38, 5, 'سباركل شامبو انواع', '٦٠٠ مل', 89.95, 125.0, CARE, (600.0, 'ml', 'لتر', 'حجم'), [X2 + 12.5, R2, W2 - 12.5, H]),
    card(38, 6, 'سوفيكو كيدز شامبو - بلسم انواع', '٣٠٠ مل', 112.95, 149.0, CARE, (300.0, 'ml', 'لتر', 'حجم'), WIDE),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, idx, name, size, price, old, cat, unit, box, pack, note in CARDS:
        if unit and unit[1] in ('g', 'ml'):
            up = round(float(price) * 1000.0 / (unit[0] * (pack or 1)), 2)
        elif unit:
            up = round(float(price) / (unit[0] * (pack or 1)), 2)
        else:
            up = None
        row = {
            'id': 'beitelgomla-w15-p%02d-%02d' % (page, idx),
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START,
            'endDate': END,
            'dateText': DATETEXT,
            'endType': 'date',
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': unit[0] if unit else None,
            'sizeUnit': unit[1] if unit else '',
            'unitBasis': unit[2] if unit else '',
            'unitType': unit[3] if unit else '',
            'unitPrice': up,
            'packCount': pack,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': box,
            'srcWeb': SRC_WEB,
            'printedDiscount': None,
            'printedSavings': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': None,
            'branchNote': BRANCH,
            'productKey': pkey(name, size),
        }
        if note:
            row['sizeNote'] = note
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('CLASH', clash)
            sys.exit(1)
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['name'], '|', r['size'], '|', r['price'], r['oldPrice'], '|up', r['unitPrice'])
