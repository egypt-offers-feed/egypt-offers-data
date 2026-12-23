#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-15-december — صفحات ٢١-٢٥.

المصدر: https://www.wowdeals.me/eg/beit-elgomla/catalogs/winter-offers-15-december
ص٢١ مشروبات (٢×٣) · ص٢٢ بقالة (٢×٣) · ص٢٣ مخبوزات (كارت واحد) · ص٢٤ أرز (٢×٣) · ص٢٥ بقالة (٢+٢+١)

بادجات ص٢١ وص٢٢ مقاس تاني وسعر تاني → صف لوحدها (قرار Main 23/12 21:57)، والبوكس على البادج.
بادجات «ك ٣٣٫٠٠» على ص٢٤ مش صف لوحدها: دي سعر الكيلو للشيكارة ٥ ك (١٦٣÷٥=٣٢٫٦ ≈ ٣٣) — عرض سعر وحدة مطبوع مش منتج تاني.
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

C1 = [6.8, 51.5]
W1 = [40.7, 41.0]
R = [22.4, 45.4, 68.5]
H = 21.0

def card(row, col):
    return [C1[col], R[row], W1[col], H]

# (page, idx, name, size, price, old, category, unit, box)
CARDS = [
    # ---- ص٢١ مشروبات
    (21, 1, 'رويال شاي اخضر - اخضر نعناع', '٢٥ كيس', 24.0, 29.0, 'مشروبات', None, card(0, 0)),
    (21, 2, 'رويال اعشاب', '٥٠ فتله - ينسون - نعناع - كركديه', 49.0, 58.0, 'مشروبات', None, card(0, 1)),
    (21, 3, 'ليبتون شاي', '١٠٠ فتله', 115.0, 139.0, 'مشروبات', None, card(1, 0)),
    (21, 4, 'ايزيس اعشاب', '٢٠ فتله - انواع', 25.0, 31.0, 'مشروبات', None, card(1, 1)),
    (21, 5, 'دامور كابوتشينو علبه', '١٨ جم - انواع', 60.0, 72.0, 'مشروبات', None, card(2, 0)),
    (21, 6, 'دامور هوت شوكليت علبه', '٣٠ جم', 75.0, 85.0, 'مشروبات', None, card(2, 1)),
    (21, 7, 'دامور كابوتشينو ظرف', 'ظرف', 6.75, 7.0, 'مشروبات', None, [7.8, 68.5, 7.2, 5.6]),
    (21, 8, 'دامور هوت شوكليت ظرف', 'ظرف', 8.0, 9.0, 'مشروبات', None, [52.1, 68.5, 6.5, 5.6]),
    # ---- ص٢٢ بقالة
    (22, 1, 'البوادي طحينه', '٤٨٠ جم', 105.0, 127.0, 'بقالة', (480.0, 'g', 'كجم', 'وزن'), card(0, 0)),
    (22, 2, 'النحال عسل نحل', '٩٠٠ جم - برتقان - اعشاب', 144.0, 170.0, 'بقالة', (900.0, 'g', 'كجم', 'وزن'), card(0, 1)),
    (22, 3, 'جاميز مريبي', '٣٥٠ جم - فراولة - جزر - تين - توت - جزر وبرتقال', 50.0, 68.0, 'بقالة', (350.0, 'g', 'كجم', 'وزن'), card(1, 0)),
    (22, 4, 'البوادي حلاوه طحينيه', '٩٠٠ - ٩٧٠ جم', 134.0, 159.0, 'بقالة', (900.0, 'g', 'كجم', 'وزن'), card(1, 1)),
    (22, 5, 'البوادي مربي', '٦٥٠ جم - فراولة - تين', 43.0, 50.0, 'بقالة', (650.0, 'g', 'كجم', 'وزن'), card(2, 0)),
    (22, 6, 'اوه مياه', '١٫٥ لتر - ٦٠٠ مل', 100.0, 107.0, 'مشروبات', None, card(2, 1)),
    (22, 7, 'النحال عسل نحل بريميم', '٩٠٠ جم', 140.0, 175.0, 'بقالة', (900.0, 'g', 'كجم', 'وزن'), [52.6, 22.4, 7.8, 5.2]),
    (22, 8, 'البوادي مربي مشمش', '٦٥٠ جم', 46.0, 55.0, 'بقالة', (650.0, 'g', 'كجم', 'وزن'), [7.8, 68.5, 7.0, 5.0]),
    # ---- ص٢٣ مخبوزات (كارت واحد)
    (23, 1, 'تورتيلا بريدواي', '٢٥٠ جم - طماطم وريحان - أعشاب إيطالية - زبدة و ثوم - فلفل حار',
     39.0, 50.0, 'مخبوزات', (250.0, 'g', 'كجم', 'وزن'), [7.5, 22.0, 85.0, 68.0]),
    # ---- ص٢٤ أرز
    (24, 1, 'الملك ارز', '١ ك', 30.0, 32.0, 'مكرونة وأرز ودقيق', (1000.0, 'g', 'كجم', 'وزن'), card(0, 0)),
    (24, 2, 'اوريجن ارز', '٥ ك', 163.0, 174.0, 'مكرونة وأرز ودقيق', (5000.0, 'g', 'كجم', 'وزن'), card(0, 1)),
    (24, 3, 'السعاده ارز', '٥ ك', 183.0, 200.0, 'مكرونة وأرز ودقيق', (5000.0, 'g', 'كجم', 'وزن'), card(1, 0)),
    (24, 4, 'رجب العطار ارز', '٥ ك', 167.5, 190.0, 'مكرونة وأرز ودقيق', (5000.0, 'g', 'كجم', 'وزن'), card(1, 1)),
    (24, 5, 'البدر ارز مصري', '١٠ ك', 249.0, 275.0, 'مكرونة وأرز ودقيق', (10000.0, 'g', 'كجم', 'وزن'), card(2, 0)),
    (24, 6, 'الملك ارز بسمتي ذهبي', '١ ك', 75.0, 97.0, 'مكرونة وأرز ودقيق', (1000.0, 'g', 'كجم', 'وزن'), card(2, 1)),
    # ---- ص٢٥ بقالة
    (25, 1, 'اوريجن دقيق مطري', '١ ك', 25.0, 27.0, 'مكرونة وأرز ودقيق', (1000.0, 'g', 'كجم', 'وزن'), [7.0, 22.5, 40.5, 21.1]),
    (25, 2, 'رجب العطار عدس اصفر', '٥٠٠ جم', 45.0, 51.5, 'بقالة', (500.0, 'g', 'كجم', 'وزن'), [51.6, 22.5, 40.7, 21.1]),
    (25, 3, 'رجب العطار فول تدميس بلدي', '٥٠٠ جم', 49.0, 58.0, 'بقالة', (500.0, 'g', 'كجم', 'وزن'), [7.0, 45.1, 40.5, 16.4]),
    (25, 4, 'رجب العطار لوبيا', '٥٠٠ جم', 60.0, 82.0, 'بقالة', (500.0, 'g', 'كجم', 'وزن'), [51.6, 45.1, 40.7, 16.4]),
    (25, 5, 'ثمار دبس الرومان', '٣٠٠ جم', 59.0, 68.0, 'بقالة', (300.0, 'g', 'كجم', 'وزن'), [15.0, 67.9, 70.0, 21.1]),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, idx, name, size, price, old, cat, unit, box in CARDS:
        row = {
            'id': 'beitelgomla-w15-p%02d-%02d' % (page, idx),
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old),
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
            'unitPrice': (round(price * 1000.0 / unit[0], 2) if unit and unit[1] in ('g', 'ml')
                          else (round(price / unit[0], 2) if unit else None)),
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
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['unitPrice'], r['size'])
