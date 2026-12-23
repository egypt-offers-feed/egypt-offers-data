#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-15-december — صفحات ٦-١٠ (جزارة بلدي · دواجن · دواجن متبلة · بقوليات وأرز · بهارات).

الفترة: من ١٥ إلى ٢٦ ديسمبر ٢٠٢٦.
المقاسات: مفيش مطبوع على اللحوم والدواجن والأرز والبقول. البهارات والسحلب والبصل بودر
عليهم بادج «٥٠ جم»، والفيجيتار والتمر من غير مقاس.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيت الجملة'
SLUG = 'beit-elgomla/winter-offers-15-december'
DIR = 'magazines/' + SLUG
START, END = '2026-12-15', '2026-12-26'
SRC = 'https://www.wowdeals.me/eg/beit-elgomla/catalogs/winter-offers-15-december'
DT = 'من ١٥ إلى ٢٦ ديسمبر ٢٠٢٦'
MEAT, GROC, RICE = 'لحوم ودواجن وأسماك', 'بقالة', 'مكرونة وأرز ودقيق'

# (page, slot, name, price, old, category, size)
CARDS = [
    (6, 1, 'ريش ضاني بلدي', 610.00, 680.00, MEAT, ''),
    (6, 2, 'فخده ضاني بلدي', 590.00, 670.00, MEAT, ''),
    (6, 3, 'كفته بقري', 410.00, 445.95, MEAT, ''),
    (6, 4, 'لحم كباب حله بقري', 530.00, 567.95, MEAT, ''),
    (6, 5, 'فوندو بقري', 540.00, 579.95, MEAT, ''),
    (7, 1, 'بط كامل فريش', 130.00, 160.00, MEAT, ''),
    (7, 2, 'ديك رومي فريش', 260.00, 275.00, MEAT, ''),
    (7, 3, 'رقاب حلقات رومي فريش', 114.00, 120.00, MEAT, ''),
    (7, 4, 'وراك رومي فريش', 160.00, 220.00, MEAT, ''),
    (7, 5, 'دبوس صدر رومي فريش', 184.00, 200.00, MEAT, ''),
    (8, 1, 'دجاج ابيض بالكاري', 125.00, 165.00, MEAT, ''),
    (8, 2, 'صدور دجاج فيليه تتبيله شرقي - تندوري', 230.00, 285.00, MEAT, ''),
    (8, 3, 'شيش طاووق تتبيله امستردام - زيادي بالروزماري', 190.00, 250.00, MEAT, ''),
    (8, 4, 'وراك دجاج بالكاري - تندوري', 107.00, 145.00, MEAT, ''),
    (8, 5, 'شاورما دجاج متبل فريش', 190.00, 240.00, MEAT, ''),
    (9, 1, 'عدس احمر مستورد', 50.00, 56.00, GROC, ''),
    (9, 2, 'ارز بسمتي ذهبي', 89.00, 99.00, RICE, ''),
    (9, 3, 'ذره فشار', 54.00, 60.00, GROC, ''),
    (9, 4, 'ارز طويل الحبه ذهبي', 65.00, 73.00, RICE, ''),
    (9, 5, 'حمص شامي اكسترا جامبو', 110.00, 120.00, GROC, ''),
    (10, 1, 'البهارات السبعه', 65.00, 72.50, GROC, '٥٠ جم'),
    (10, 2, 'فيجيتار', 35.00, 62.00, GROC, ''),
    (10, 3, 'سحلب ساده', 25.00, 32.50, GROC, '٥٠ جم'),
    (10, 4, 'بصل بودر', 21.25, 31.75, GROC, '٥٠ جم'),
    (10, 5, 'تمر الوادي', 60.00, 80.00, GROC, ''),
]

ROW_Y = {1: (21.8, 21.0), 2: (45.5, 21.0), 3: (68.3, 20.5)}
COL_X = {1: 6.9, 2: 50.2}
BOX_W = 41.2


def box(slot):
    if slot == 5:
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
    for page, slot, name, price, old, cat, size in CARDS:
        sv = su = ub = ut = up = None
        if size == '٥٠ جم':
            sv, su, ub, ut = 50.0, 'g', 'كجم', 'وزن'
            up = round(price * 1000.0 / 50.0, 2)
        out.append({
            'id': 'beitelgomla-w15-p%02d-%02d' % (page, slot),
            'store': STORE, 'name': name, 'price': float(price), 'oldPrice': float(old),
            'startDate': START, 'endDate': END, 'dateText': DT, 'endType': 'date',
            'category': cat, 'image': '', 'size': size,
            'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut,
            'unitPrice': up, 'packCount': None, 'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page), 'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page), 'srcBox': box(slot),
            'srcWeb': SRC, 'printedDiscount': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': 'حتى نفاد الكمية', 'productKey': pkey(name, size),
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
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['size'], r['unitPrice'])
