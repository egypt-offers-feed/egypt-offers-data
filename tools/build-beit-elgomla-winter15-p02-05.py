#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-15-december — صفحات ٢-٥ (أجبان ولحوم باردة · جزارة · جزارة بلدي).

المصدر: https://www.wowdeals.me/eg/beit-elgomla/catalogs/winter-offers-15-december
الفترة من صفحة الكتالوج: حتى ٢٦/١٢/٢٠٢٦ (الفوتر: «حتى يوم 2026/12/26 أو حتى نفاد الكمية»).
مفيش مقاسات مطبوعة على الكروت (أجبان ولحوم بالوزن) فالمقاس فاضي.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيت الجملة'
SLUG = 'beit-elgomla/winter-offers-15-december'
DIR = 'magazines/' + SLUG
START, END = '2026-12-15', '2026-12-26'
SRC = 'https://www.wowdeals.me/eg/beit-elgomla/catalogs/winter-offers-15-december'
DT = 'من ١٥ إلى ٢٦ ديسمبر ٢٠٢٦'
DAIRY, MEAT, GROC = 'ألبان وأجبان', 'لحوم ودواجن وأسماك', 'بقالة'

CARDS = [
    (2, 1, 'ميليكي جبنة موتزاريلا', 40.00, 49.50, DAIRY),
    (2, 2, 'جبن دوبل كريم يوناني', 32.50, 40.00, DAIRY),
    (2, 3, 'كوكي لانشون بقري ساده - زيتون - بهار', 58.50, 74.50, MEAT),
    (2, 4, 'تيست لانشون دجاج ساده - زيتون / بقري ساده - زيتون - بهار', 65.00, 72.00, MEAT),
    (2, 5, 'جبنة كيري سوسيس', 50.00, 57.50, DAIRY),
    (2, 6, 'ميليكي حوض شيدر طبيعي', 50.00, 61.00, DAIRY),
    (3, 1, 'ميليكي كيري طبيعي بالقشطة', 45.00, 49.75, DAIRY),
    (3, 2, 'فريكو جبنه فلمنك', 157.50, 170.00, DAIRY),
    (3, 3, 'جبنه كيري - بالقشطه', 20.50, 23.50, DAIRY),
    (3, 4, 'زبده نيوزيلاندي', 137.50, 145.00, DAIRY),
    (3, 5, 'جبنه قريش', 22.50, 26.25, DAIRY),
    (3, 6, 'زيتون دولسي وسط', 60.00, 80.00, GROC),
    (4, 1, 'برجر لحم سويز', 240.00, 280.00, MEAT),
    (4, 2, 'كفته لحم مخطوط', 240.00, 280.00, MEAT),
    (4, 3, 'لحم انتركوت مستورد', 310.00, 360.00, MEAT),
    (4, 4, 'سجق مخطوط', 255.00, 290.00, MEAT),
    (4, 5, 'لحم مفروم - مكعبات كتف مستورد', 295.00, 330.00, MEAT),
    (4, 6, 'كفته ارز مستورد', 185.00, 210.00, MEAT),
    (5, 1, 'سجق شرقي', 410.00, 449.95, MEAT),
    (5, 2, 'برجر بقري', 410.00, 479.95, MEAT),
    (5, 3, 'شاورما لحم بقري متبله', 410.00, 509.95, MEAT),
    (5, 4, 'رغيف حواوشي لحم بلدي وسط', 56.00, 85.00, MEAT),
    (5, 5, 'مكعبات لحم رقبة بقري', 515.00, 541.95, MEAT),
]

ROW_Y = {1: (21.8, 21.0), 2: (45.5, 21.0), 3: (68.3, 20.5)}
COL_X = {1: 6.9, 2: 50.2}
BOX_W = 41.2


def box(page, slot):
    if page == 5 and slot == 5:
        return [14.0, 68.3, 72.0, 20.5]
    row = (slot + 1) // 2
    col = 1 if slot % 2 else 2
    y, h = ROW_Y[row]
    return [COL_X[col], y, BOX_W, h]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, slot, name, price, old, cat in CARDS:
        out.append({
            'id': 'beitelgomla-w15-p%02d-%02d' % (page, slot),
            'store': STORE, 'name': name, 'price': float(price), 'oldPrice': float(old),
            'startDate': START, 'endDate': END, 'dateText': DT, 'endType': 'date',
            'category': cat, 'image': '', 'size': '',
            'sizeValue': None, 'sizeUnit': None, 'unitBasis': None, 'unitType': None,
            'unitPrice': None, 'packCount': None, 'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page), 'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page), 'srcBox': box(page, slot),
            'srcWeb': SRC, 'printedDiscount': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': 'حتى نفاد الكمية', 'productKey': pkey(name, ''),
        })
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('CLASH', clash); sys.exit(1)
        data.extend(rows)
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d -> %d' % (len(rows), len(data)))
    else:
        print('dry %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['srcBox'])
