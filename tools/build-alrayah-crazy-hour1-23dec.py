#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الراية ماركت: «crazy-hour-1» — عرض الساعة، الأربعاء ٢٣ ديسمبر ٢٠٢٦، ١٤ صفحة.

المصدر: https://www.wowdeals.me/eg/alrayah-market/catalogs/crazy-hour-1
صفحة الكتالوج نفسها مكتوب فيها: "Crazy Hour offers on Wednesday 23 December 2026
in all AlRayah Market branches, in two windows only" وجدول التواريخ 23 Dec 2026
للبداية والنهاية — يعني العرض ساري يوم ٢٣ ديسمبر فقط.

ص١ غلاف «CRAZY HOUR — عرض الساعة من ٣ الى ٤ مساءً».
ص٨ فاصل «من ٨ الى ٩ مساءً»، وص٩–ص١٤ منتجات الموعد التاني.
كل صفحة منتج واحد كبير بسعره القديم مشطوب (مفيش بادج نسبة مطبوع).
ص٧ «وابت مناديل فليكسى»: الكابشن مطبوع «٣٠٠ منديل ٣ قطع» والباكيت مطبوع عليه 400،
فالرقمين متعارضين → سايب المقاس «٣ قطع» بس ومن غير عدد المنديل.
ص١٣ «أوكسي ٤ + ٢ كجم»: مفيش كلمة «هدية» مطبوعة، فالمقاس سايب «٤ + ٢ كجم» من غير
sizeValue/packCount (نفس معاملة الصفوف اللي بتطبع أكتر من مقاس).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'الراية ماركت'
SLUG = 'alrayah-market/crazy-hour-1'
DIR = 'magazines/' + SLUG
START = END = '2026-12-23'
SRC_WEB = 'https://www.wowdeals.me/eg/alrayah-market/catalogs/crazy-hour-1'
DT = {'s1': 'عرض الساعة ٣ - ٤ مساءً — الأربعاء ٢٣ ديسمبر ٢٠٢٦',
      's2': 'عرض الساعة ٨ - ٩ مساءً — الأربعاء ٢٣ ديسمبر ٢٠٢٦'}
BOX = [2.0, 8.0, 96.0, 86.0]

# page, name, size, price, old, category, section, (sizeValue, sizeUnit, unitBasis, unitType, packCount)
CARDS = [
    (2, 'كبد ضاني مستوردة', '١ كجم', 229.95, 257.50, 'لحوم ودواجن وأسماك', 's1', (1000.0, 'g', 'كجم', 'وزن', None)),
    (3, 'فريكو جبنة فلمنك', '١٠٠٠ جم', 121.95, 156.55, 'ألبان وأجبان', 's1', (1000.0, 'g', 'كجم', 'وزن', None)),
    (4, 'الامدي جبن مطبوخة', '٥٠٠ جم', 59.95, 87.95, 'ألبان وأجبان', 's1', (500.0, 'g', 'كجم', 'وزن', None)),
    (5, 'ميتكو كفتة بقري', '٩٠٠ جم', 202.95, 274.25, 'لحوم ودواجن وأسماك', 's1', (900.0, 'g', 'كجم', 'وزن', None)),
    (6, 'كريستال سمن صفراء / بيضاء', '١٫٥ كجم', 198.95, 206.25, 'زيوت وسمن', 's1', (1500.0, 'g', 'كجم', 'وزن', None)),
    (7, 'وابت مناديل فليكسى ٣ قطع', '٣ قطع', 75.00, 86.50, 'مناديل وورقيات', 's1', (3.0, 'pcs', 'قطعة', 'عدد', 3)),
    (9, 'كبد وقوانص', '١ كجم', 84.95, 109.95, 'لحوم ودواجن وأسماك', 's2', (1000.0, 'g', 'كجم', 'وزن', None)),
    (10, 'فريك بلدي أخضر', '٥٠٠ جم', 20.00, 25.25, 'خضار وفاكهة', 's2', (500.0, 'g', 'كجم', 'وزن', None)),
    (11, 'كفتة بقري التوايل الشرقية', '٩٠٠ جم', 102.95, 119.95, 'لحوم ودواجن وأسماك', 's2', (900.0, 'g', 'كجم', 'وزن', None)),
    (12, 'وادي فود زيت زيتون بكر', '٥٠٠ مل', 199.95, 241.25, 'زيوت وسمن', 's2', (500.0, 'ml', 'لتر', 'حجم', None)),
    (13, 'أوكسي مسحوق اوتوماتيك', '٤ + ٢ كجم', 364.95, 404.00, 'منظفات', 's2', None),
    (14, 'مصفاه ارز سلوب ايليت', '', 65.00, 80.50, 'منزل وأجهزة', 's2', None),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, size, price, old, cat, sec, u in CARDS:
        row = {
            'id': 'alrayah-crazy1-p%02d' % page,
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
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['sizeValue'], r['unitPrice'])
