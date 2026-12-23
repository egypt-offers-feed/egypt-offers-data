#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر إيجل: christmas-offers — الصفحة ١٩ (مناديل ومنظفات وأجهزة).

قرارات:
- «هدية ... منديل ٣ ق» (r2c3): اسم البراند مش مقروء → مفيش صف.
- عدد المناديل على كروت اي سي وكلاسي مش مقروء → الاسم بالمقاس المطبوع الواضح
  («٣ قطع») بس، مفيش تخمين للعدد.
- «سانيتا هابي دريمز» عدد الحفاضات مش مقروء → المقاس المطبوع (مقاس ٣) بس.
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

CARDS = [
    (19, 'اي سي مناديل ٣ قطع', '٣ قطع', 50.99, 60, 'مناديل وورقيات', (0, 0), (3.0, 'pcs', 'قطعة', 'عدد', 3)),
    (19, 'كلاسي مناديل ٣ قطع', '٣ قطع', 67.50, 75, 'مناديل وورقيات', (1, 0), (3.0, 'pcs', 'قطعة', 'عدد', 3)),
    (19, 'فيلبس بطاريات ريموت/قلم', '', 49.99, 55, 'منزل وأجهزة', (2, 0), None),
    (19, 'فيلبس بطاريات طرش', '', 79.99, 95, 'منزل وأجهزة', (2, 0), None),
    (19, 'ماديرا منظف وملمع الأخشاب', '', 34.99, 40, 'منظفات', (0, 1), None),
    (19, 'ديفو صابون ٣ لتر', '٣ لتر', 64.99, 70, 'منظفات', (1, 1), (3000.0, 'ml', 'لتر', 'حجم', None)),
    (19, 'سانيتا هابي دريمز حفاضات مقاس ٣', 'مقاس ٣', 169.99, 195, 'حاجات الأطفال', (0, 2), None),
    (19, 'سافيو ملمع خشب', '', 34.99, 40, 'منظفات', (1, 2), None),
    (19, 'سافير كلور ١ لتر', '١ لتر', 16.50, 20, 'منظفات', (2, 2), (1000.0, 'ml', 'لتر', 'حجم', None)),
]

GRID = {19: (3, 3)}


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
        out.append({
            'id': 'hyper-eagle-5a81b-p%02d-%02d' % (page, n),
            'store': STORE, 'name': name, 'price': float(price), 'oldPrice': float(old),
            'startDate': START, 'endDate': END, 'dateText': DT, 'endType': 'date',
            'category': cat, 'image': '', 'size': size,
            'sizeValue': u[0] if u else None, 'sizeUnit': u[1] if u else None,
            'unitBasis': u[2] if u else None, 'unitType': u[3] if u else None,
            'unitPrice': (round(price * 1000.0 / u[0], 2) if u and u[1] in ('g', 'ml')
                          else (round(price / u[0], 2) if u else None)),
            'packCount': u[4] if u else None, 'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page), 'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page), 'srcBox': box, 'srcWeb': SRC_WEB,
            'printedDiscount': None,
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
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['srcBox'], r['name'], r['price'], r['size'], r['unitPrice'])
