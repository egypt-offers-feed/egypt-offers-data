#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الراية ماركت: «wholesale-offers-18-december» — عروض الجملة (٦ صفحات: غلاف + ٥ عروض).

المصدر: https://www.wowdeals.me/eg/alrayah-market/catalogs/wholesale-offers-18-december
الفترة: ١٨/١٢/٢٠٢٦ حتى ٢٦/١٢/٢٠٢٦ (تاريخ النهاية من صفحة الكتالوج).
كل صفحة عرض واحد: كرتونة بعدد قطع مطبوع + سعر جملة (والسعر القديم مشطوب).
packCount = عدد القطع في الكرتونة، sizeValue = مقاس الوحدة الواحدة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'الراية ماركت'
SLUG = 'alrayah-market/wholesale-offers-18-december'
DIR = 'magazines/' + SLUG
START = '2026-12-18'
END = '2026-12-26'
SRC_WEB = 'https://www.wowdeals.me/eg/alrayah-market/catalogs/wholesale-offers-18-december'
DT = 'من ١٨ إلى ٢٦ ديسمبر ٢٠٢٦ (عروض الجملة)'

# (page, name, size, price, old, category, unit)
# unit = (sizeValue, sizeUnit, unitBasis, unitType, packCount) or None
CARDS = [
    (2, 'افانتي جبنة فيتا سادة ٥٠٠ جم × ١٢', '٥٠٠ جم × ١٢', 1079.40, 1575.00, 'ألبان وأجبان',
     (500.0, 'g', 'كجم', 'وزن', 12)),
    (3, 'كوكي بيف هوت دوج ٣٠ قطعة × ١٨', '٣٠ قطعة × ١٨', 4139.10, 4419.00, 'مجمدات',
     (30.0, 'pcs', 'قطعة', 'عدد', 18)),
    (4, 'تيميز كورن فليكس ٣٠٠ جم × ٣', '٣٠٠ جم × ٣', 227.85, 269.85, 'بقالة',
     (300.0, 'g', 'كجم', 'وزن', 3)),
    (5, 'المطعم دقيق ١ كجم × ١٠', '١ كجم × ١٠', 269.50, 299.50, 'مكرونة وأرز ودقيق',
     (1000.0, 'g', 'كجم', 'وزن', 10)),
    (6, 'كلوس اب معجون اسنان احمر/اخضر ١٠٠ مل × ١٢', '١٠٠ مل × ١٢', 515.40, 609.00, 'العناية الشخصية',
     (100.0, 'ml', 'لتر', 'حجم', 12)),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out, seen = [], {}
    for page, name, size, price, old, cat, u in CARDS:
        n = seen.get(page, 0) + 1
        seen[page] = n
        out.append({
            'id': 'alrayah-ws18-p%02d-%02d' % (page, n),
            'store': STORE, 'name': name, 'price': float(price), 'oldPrice': float(old),
            'startDate': START, 'endDate': END, 'dateText': DT, 'endType': 'date',
            'category': cat, 'image': '', 'size': size,
            'sizeValue': u[0] if u else None, 'sizeUnit': u[1] if u else None,
            'unitBasis': u[2] if u else None, 'unitType': u[3] if u else None,
            'unitPrice': (round(price * 1000.0 / u[0], 2) if u and u[1] in ('g', 'ml')
                          else (round(price / u[0], 2) if u else None)),
            'packCount': u[4] if u else None, 'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page), 'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page), 'srcBox': [0.0, 0.0, 100.0, 100.0],
            'srcWeb': SRC_WEB, 'printedDiscount': None,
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
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['packCount'], r['unitPrice'], r['discountCalc'])
