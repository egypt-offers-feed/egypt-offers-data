#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الراية ماركت: «crazy-hour» — عرض الساعة، الثلاثاء ٢٢ ديسمبر ٢٠٢٦، ١٤ صفحة.

المصدر: https://www.wowdeals.me/eg/alrayah-market/catalogs/crazy-hour

ص١ غلاف «CRAZY HOUR — عرض الساعة من ٣ الى ٤ مساءً».
ص٨ فاصل «من ٨ الى ٩ مساءً»، وص٩–ص١٤ منتجات الموعد التاني.
كل صفحة منتج واحد كبير بسعره القديم مشطوب (مفيش بادج نسبة مطبوع).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'الراية ماركت'
SLUG = 'alrayah-market/crazy-hour'
DIR = 'magazines/' + SLUG
START = END = '2026-12-22'
SRC_WEB = 'https://www.wowdeals.me/eg/alrayah-market/catalogs/crazy-hour'
DT = {'s1': 'عرض الساعة ٣ - ٤ مساءً — الثلاثاء ٢٢ ديسمبر ٢٠٢٦',
      's2': 'عرض الساعة ٨ - ٩ مساءً — الثلاثاء ٢٢ ديسمبر ٢٠٢٦'}
BOX = [2.0, 8.0, 96.0, 86.0]

# page, name, size, price, old, category, section, (sizeValue, sizeUnit, unitBasis, unitType, packCount)
CARDS = [
    (2, 'الراية بيض أبيض مغلف ٣٠ بيضة', '٣٠ بيضة', 134.95, 156.95, 'بقالة', 's1', (30.0, 'pcs', 'قطعة', 'عدد', None)),
    (3, 'كبد مستوردة', '١ كجم', 179.95, 219.95, 'لحوم ودواجن', 's1', (1000.0, 'g', 'كجم', 'وزن', None)),
    # ص٤ «الوطنية دجاج مجمد ١٠٠٠ جم» ١٤٤٫٩٥ = نفس سعر الصف الساري
    # alrayah-w16-p15-17 «الوطنية دجاج ٩٥٠ - ١٠٠٠ جم» (حتى ٢٦/١٢) → صف واحد، مش بنضيف.
    (5, 'جبنة تلاجة دوبل', '٥٠٠ جم', 34.95, 38.99, 'ألبان وأجبان', 's1', (500.0, 'g', 'كجم', 'وزن', None)),
    (6, 'كريستال زيت ذرة', '٧٠٠ مل', 109.95, 112.00, 'زيوت وسمن', 's1', (700.0, 'ml', 'لتر', 'حجم', None)),
    (7, 'ريفولي بادي سبلاش Passionate Charm', '٢٥٠ مل', 149.95, 182.00, 'عناية شخصية', 's1', (250.0, 'ml', 'لتر', 'حجم', None)),
    (9, 'دجاج كامل', '١ كجم', 104.95, 134.95, 'لحوم ودواجن', 's2', (1000.0, 'g', 'كجم', 'وزن', None)),
    (10, 'فستق حصى امريكان', '١٠٠ جم', 110.00, 127.00, 'معلبات وعطارة', 's2', (100.0, 'g', 'كجم', 'وزن', None)),
    (11, 'فرانكس بانية دجاج بريميوم بارد / حار', '٩٠٠ جم', 64.95, 101.00, 'لحوم ودواجن', 's2', (900.0, 'g', 'كجم', 'وزن', None)),
    (12, 'الضحى ارز كيس', '٥ كجم', 189.95, 215.25, 'مكرونة وأرز ودقيق', 's2', (5000.0, 'g', 'كجم', 'وزن', None)),
    (13, 'لوكس صابون ١٧٠ جم ٤ قطع', '١٧٠ جم × ٤ قطع', 139.95, 169.00, 'عناية شخصية', 's2', (680.0, 'g', 'كجم', 'وزن', 4)),
    (14, 'سونيفير خلاط ومطحنة ٣٠٠ وات SF-8009', '', 1150.00, 1343.50, 'منزل وأجهزة', 's2', None),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, size, price, old, cat, sec, u in CARDS:
        row = {
            'id': 'alrayah-crazy-p%02d' % page,
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old),
            'startDate': START,
            'endDate': END,
            'dateText': DT[sec],
            'endType': 'date',
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': u[0] if u else None,
            'sizeUnit': u[1] if u else '',
            'unitBasis': u[2] if u else '',
            'unitType': u[3] if u else '',
            'unitPrice': (round(price * 1000.0 / u[0], 2) if u and u[1] in ('g', 'ml')
                          else (round(price / u[0], 2) if u else None)),
            'packCount': u[4] if u else None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': list(BOX),
            'srcWeb': SRC_WEB,
            'printedDiscount': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'branchNote': 'جميع الفروع',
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
            print(r['id'], r['name'], r['price'], r['sizeValue'], r['unitPrice'])
