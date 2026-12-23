#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر إيجل: christmas-offers — الصفحتان ١٥ و١٦.

قرارات:
- كل الكروت هنا أسعار بالوزن أو مجمدات بلا مقاس مطبوع واضح → المقاس فاضي.
- ص١٥ كارت الجمبرى الهافان (سعرين بمقاسين ٤٠/١٢٠ و٦٠/١٢٠): أرقام المقاس على
  التاج مش موثوقة → مفيش صفوف.
- ص١٥ المراعي بيج ال + لفة جبنة (باكدج بسعر واحد ومقاسات مش مقروءة) وص١٦
  سوجور جوسي استريس وروفتي بامية (اسم البراند مش مقروء) → مفيش صفوف.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'هايبر إيجل'
SLUG = 'hyper-eagle/christmas-offers'
DIR = 'magazines/' + SLUG
START = '2026-12-18'
END = '2026-12-31'
SRC_WEB = 'https://www.wowdeals.me/eg/hyper-eagle/catalogs/christmas-offers'
DT = 'العروض سارية خلال الفترة من ١٨/١٢/٢٠٢٦ حتى ٣١/١٢/٢٠٢٦ أو حتى نفاد الكمية'

# (page, name, size, price, old, category, (col,row), unit)
CARDS = [
    # ---- ص١٥ ----
    (15, 'جولدن شيف سوسيس فاخر', '', 114.99, 130, 'لحوم ودواجن وأسماك', (0, 0), None),
    (15, 'جولدن شيف سجق مخصوص', '', 134.99, 160, 'لحوم ودواجن وأسماك', (1, 0), None),
    (15, 'الأماكن عجينة كفتة', '', 159.99, 200, 'لحوم ودواجن وأسماك', (2, 0), None),
    (15, 'الأماكن عجينة حواوشي', '', 79.99, 100, 'لحوم ودواجن وأسماك', (2, 0), None),
    (15, 'دهب جمبرى بقشرة + شوربة سي فود', '', 319.99, 360, 'لحوم ودواجن وأسماك', (0, 1), None),
    # ---- ص١٦ ----
    (16, 'جولدن شيف بيف', '', 69.99, 95, 'لحوم ودواجن وأسماك', (0, 0), None),
    (16, 'جولدن شيف كفتة', '', 74.99, 95, 'لحوم ودواجن وأسماك', (0, 0), None),
    (16, 'اللحيمي بيف برجر كاتريتنج', '', 109.99, 125, 'لحوم ودواجن وأسماك', (1, 0), None),
    (16, 'سمك باسا أبيض', '', 129.99, 140, 'لحوم ودواجن وأسماك', (1, 1), None),
    (16, 'سمك باسا أحمر', '', 114.99, 125, 'لحوم ودواجن وأسماك', (1, 1), None),
    (16, 'كاليماري فحم', '', 164.99, 175, 'لحوم ودواجن وأسماك', (2, 1), None),
]

GRID = {15: (3, 2), 16: (3, 2)}


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out, seen = [], {}
    for page, name, size, price, old, cat, cell, u in CARDS:
        cols, rows = GRID[page]
        w, h = round(100.0 / cols, 1), round(100.0 / rows, 1)
        box = [round(cell[0] * w, 1), round(cell[1] * h, 1), w, h]
        n = seen.get(page, 0) + 1
        seen[page] = n
        row = {
            'id': 'hyper-eagle-5a81b-p%02d-%02d' % (page, n),
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old),
            'startDate': START,
            'endDate': END,
            'dateText': DT,
            'endType': 'date',
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': u[0] if u else None,
            'sizeUnit': u[1] if u else None,
            'unitBasis': u[2] if u else None,
            'unitType': u[3] if u else None,
            'unitPrice': (round(price * 1000.0 / u[0], 2) if u and u[1] in ('g', 'ml')
                          else (round(price / u[0], 2) if u else None)),
            'packCount': u[4] if u else None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': box,
            'srcWeb': SRC_WEB,
            'printedDiscount': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': 'حتى نفاد الكمية',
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
            print(r['id'], r['srcBox'], r['name'], r['price'], r['oldPrice'], r['sizeValue'], r['unitPrice'])
