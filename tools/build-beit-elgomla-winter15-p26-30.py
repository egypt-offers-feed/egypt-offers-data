#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-15-december — صفحات ٢٦-٣٠.

المصدر: https://www.wowdeals.me/eg/beit-elgomla/catalogs/winter-offers-15-december
ص٢٦ بقالة (٢×٢) · ص٢٧ ألبان (٢×٢ + كارت عريض ببادج) · ص٢٨ حلويات (٢×٢ + كارت عريض)
ص٢٩ حلويات (٢×٢ + كارت عريض) · ص٣٠ حلويات (٢×٣ + بادج)

بادج ص٢٧ (٢٥٠ جم / 45.00) وبادج ص٣٠ (١٨٠ جم / 165.00): مقاس حقيقي بسعر حقيقي → صف لوحده (Main 23/12 21:57).
ص٢٧-٠١ «١٠٥ جم (٩+٣ هدية)»: size = المدفوع (١٠٥ جم للكوب)، packCount = ١٢ (٩+٣)، sizeNote = الهدية.
ص٢٩-٠١ «ك * ١٢» و«الشمعدان هيرو» و«بليزو»: مفيش مقاس مقروء على الكارت → size فاضي ومفيش سعر وحدة.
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

CANDY = 'سكر وحلويات'
DAIRY = 'ألبان وأجبان'
MEAT = 'لحوم باردة'
GHEE = 'زيوت وسمن'

# (page, idx, name, size, price, old, category, unit, box, pack, note)
# unit = (sizeValue, sizeUnit, unitBasis, unitType) — unitPrice يتحسب على sizeValue × pack
CARDS = [
    # ---- ص٢٦ بقالة (لحوم باردة / ألبان)
    (26, 1, 'اطياب النشون ساده - زيتون', '٢٥٠ جم', 79.95, 102.0, MEAT, (250.0, 'g', 'كجم', 'وزن'), [5.7, 22.4, 42.7, 31.7], None, None),
    (26, 2, 'اطياب النشون دجاج', '٢٥٠ جم', 69.95, 94.0, MEAT, (250.0, 'g', 'كجم', 'وزن'), [52.1, 22.4, 42.3, 31.7], None, None),
    (26, 3, 'ميلكي حوض شيدر طبيعي', '٥٠٠ جم', 95.0, 110.0, DAIRY, (500.0, 'g', 'كجم', 'وزن'), [5.7, 57.5, 42.7, 31.5], None, None),
    (26, 4, 'ميلكي سمنه بقري طبيعي', '٩٠٠ جم', 450.0, 510.0, GHEE, (900.0, 'g', 'كجم', 'وزن'), [52.1, 57.5, 42.3, 31.5], None, None),
    # ---- ص٢٧ ألبان وأجبان
    (27, 1, 'المراعي زيادي طبيعي - لايت', '١٠٥ جم × ١٢ ق', 89.0, 108.0, DAIRY, (105.0, 'g', 'كجم', 'وزن'), [5.7, 22.4, 42.7, 21.5], 12, '٩+٣ هدية'),
    (27, 2, 'المراعي رايب - مشروب زيادي أنواع', '٣٤٠ مل', 27.95, 32.0, DAIRY, (340.0, 'ml', 'لتر', 'حجم'), [52.0, 22.4, 42.5, 21.5], None, None),
    (27, 3, 'دانجو زيادي فراوله', '٨٥ جم × ٦ ق', 49.95, 55.0, DAIRY, (85.0, 'g', 'كجم', 'وزن'), [5.7, 45.1, 42.7, 21.0], 6, None),
    (27, 4, 'دانون زيادي طبيعي', '٨٥ جم × ١٢ كوب', 85.0, 95.0, DAIRY, (85.0, 'g', 'كجم', 'وزن'), [52.0, 45.1, 42.5, 21.0], 12, None),
    (27, 5, 'عبور لاند جبنه جولد', '٥٠٠ جم', 85.0, 94.0, DAIRY, (500.0, 'g', 'كجم', 'وزن'), [25.0, 68.0, 59.9, 21.0], None, None),
    (27, 6, 'عبور لاند جبنه جولد', '٢٥٠ جم', 45.0, 48.0, DAIRY, (250.0, 'g', 'كجم', 'وزن'), [16.1, 68.5, 8.4, 5.2], None, None),
    # ---- ص٢٨ حلويات
    (28, 1, 'امريكانا كوكيز بالزبدة زرق - أحمر - كبير', '٩٠٨ جم', 500.0, 702.0, CANDY, (908.0, 'g', 'كجم', 'وزن'), [5.7, 22.2, 42.5, 21.5], None, None),
    (28, 2, 'امريكانا كوكيز بالزبدة زرق - أحمر - صغير', '٤٠٣ جم', 230.0, 351.0, CANDY, (403.0, 'g', 'كجم', 'وزن'), [52.0, 22.2, 42.3, 21.5], None, None),
    (28, 3, 'كيت كات شيكولاته ٢ حبوب', '١٧٫٧ جم', 17.5, None, CANDY, (17.7, 'g', 'كجم', 'وزن'), [5.7, 45.0, 42.5, 21.0], None, None),
    (28, 4, 'كيت كات شانكي احمر', '٤٠ جم', 44.0, None, CANDY, (40.0, 'g', 'كجم', 'وزن'), [52.0, 45.0, 42.3, 21.0], None, None),
    (28, 5, 'كيندر جوي شيكولاته بنين - بنات', '٢٠ جم', 54.0, None, CANDY, (20.0, 'g', 'كجم', 'وزن'), [15.1, 68.0, 69.8, 21.0], None, None),
    # ---- ص٢٩ حلويات
    (29, 1, 'بسكو مطر بسكويت لوكس سوير', '', 38.0, 49.0, CANDY, None, [5.7, 22.2, 42.5, 21.5], None, None),
    (29, 2, 'الشمعدان هيرو شيكولاته مقضض', '', 55.0, 66.0, CANDY, None, [52.0, 22.2, 42.3, 21.5], None, None),
    (29, 3, 'اولكر بسكويت محشو تمر', '٦ ق', 37.0, 40.0, CANDY, (6.0, 'pcs', 'قطعة', 'عدد'), [5.7, 45.0, 42.5, 21.0], None, None),
    (29, 4, 'اولكر بسكويت فينجر', '٣٤ جم', 55.0, 60.0, CANDY, (34.0, 'g', 'كجم', 'وزن'), [52.0, 45.0, 42.3, 21.0], None, None),
    (29, 5, 'بليزو ويفر رول محشو أنواع', '', 47.0, 54.0, CANDY, None, [15.1, 68.0, 69.8, 21.0], None, None),
    # ---- ص٣٠ حلويات
    (30, 1, 'كلاسيك بسكويت طفيف', '٩٠٨ جم', 400.0, 495.0, CANDY, (908.0, 'g', 'كجم', 'وزن'), [5.7, 22.2, 42.5, 21.5], None, None),
    (30, 2, 'كلاسيك بسكويت بالزبدة', '٤٠٣ جم', 215.0, 255.0, CANDY, (403.0, 'g', 'كجم', 'وزن'), [52.0, 22.2, 42.3, 21.5], None, None),
    (30, 3, 'كلاسيك بسكويت ميني أنواع', '١٢٠ جم', 22.5, 26.0, CANDY, (120.0, 'g', 'كجم', 'وزن'), [5.7, 45.0, 42.5, 21.0], None, None),
    (30, 4, 'كلاسيك كولكشن طفيف', '١٢٠ جم', 260.0, 315.0, CANDY, (120.0, 'g', 'كجم', 'وزن'), [61.5, 45.0, 32.8, 21.0], None, None),
    (30, 5, 'كلاسيك كولكشن طفيف', '١٨٠ جم', 165.0, 195.0, CANDY, (180.0, 'g', 'كجم', 'وزن'), [52.6, 46.4, 8.4, 5.2], None, None),
    (30, 6, 'كلاسيك بسكويت أنواع', '١ ك', 135.0, 155.0, CANDY, (1000.0, 'g', 'كجم', 'وزن'), [5.7, 67.7, 42.5, 21.3], None, None),
    (30, 7, 'كلاسيك بسكويت دايجستف', '٢٥٠ جم', 45.0, 50.0, CANDY, (250.0, 'g', 'كجم', 'وزن'), [52.0, 67.7, 42.3, 21.3], None, None),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, idx, name, size, price, old, cat, unit, box, pack, note in CARDS:
        if unit and unit[1] in ('g', 'ml'):
            base = unit[0] * (pack or 1)
            up = round(float(price) * 1000.0 / base, 2)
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
            'sizeNote': note,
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
        if row['sizeNote'] is None:
            del row['sizeNote']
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
            print(r['id'], r['name'], '|', r['size'], '|', r['price'], r['oldPrice'], '|up', r['unitPrice'], '|pc', r['packCount'])
