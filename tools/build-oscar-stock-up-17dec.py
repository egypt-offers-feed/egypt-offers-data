#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""أوسكار جراند: «Stock Up & Save – 17 December» — ١٠ صفحات، منتج واحد في كل صفحة.

المصدر: https://www.wowdeals.me/eg/oscar-grand-stores/catalogs/stock-up-and-save-17-december
مطبوع: من ١٧ ديسمبر ٢٠٢٦ إلى ١٥ يناير ٢٠٢٧ أو حتى نفاد الكمية.
كل صفحة: «اشتري ٢ قطعة أو أكثر واحصل على القطعة بـ X بدل Y» (ص٥: ٣ قطع).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'أوسكار جراند'
DIR = 'magazines/oscar-grand-stores/stock-up-and-save-17-december'
SRC_WEB = 'https://www.wowdeals.me/eg/oscar-grand-stores/catalogs/stock-up-and-save-17-december'
START, END = '2026-12-17', '2027-01-15'
DATE_TEXT = 'من ١٧ ديسمبر ٢٠٢٦ إلى ١٥ يناير ٢٠٢٧ أو حتى نفاد الكمية'
PAGES = 10

BOX = [(2.5, 9.5, 95, 64.5)] * PAGES

# (الاسم المطبوع, السعر, السعر القديم, المقاس, التصنيف, عدد القطع للعرض)
CARDS = [
    ('ابو عوف قهوة سادة انواع ١٠٠ جم', 104.95, 134.95, '١٠٠ جم', 'مشروبات', 2),
    ('ابو عوف قهوة محوج انواع ١٠٠ جم', 134.95, 184.95, '١٠٠ جم', 'مشروبات', 2),
    ('حلو الشام سحلب ١٥٠ جم', 28.45, 33.95, '١٥٠ جم', 'سكر وحلويات', 2),
    ('جاردينو صلصة طماطم ٣٠٠ جم', 34.95, 39.95, '٣٠٠ جم', 'معلبات وعطارة', 2),
    ('توريدو خل ابيض ١ لتر', 12.45, 14.95, '١ لتر', 'بقالة', 3),
    ('اكوا بريميوم ذرة حلوة معلبة ٤٠٠ جم', 40.95, 51.45, '٤٠٠ جم', 'معلبات وعطارة', 2),
    ('ليسترين غسول فم ٢٥٠ مل', 89.95, 122.95, '٢٥٠ مل', 'العناية الشخصية', 2),
    ('كيرفري لارج عطر/خفيف ٤٨ ق', 129.95, 191.95, '٤٨ ق', 'العناية الشخصية', 2),
    ('جونسون شامبو جولد ٥٠٠ مل', 139.95, 177.95, '٥٠٠ مل', 'العناية الشخصية', 2),
    ('حلو الشام ام علي ١٦٠ جم', 47.45, 56.95, '١٦٠ جم', 'سكر وحلويات', 2),
]

AR2LAT = str.maketrans('٠١٢٣٤٥٦٧٨٩٫', '0123456789.')


def units(size, price):
    t = size.translate(AR2LAT).strip()
    m = re.match(r'^([0-9]+(?:[.,][0-9]+)?)\s*(جم|كجم|مل|لتر)$', t)
    if not m:
        return None, '', '', '', None      # عدد قطع: مفيش سعر وحدة
    v = float(m.group(1).replace(',', '.'))
    u = m.group(2)
    if u == 'جم':
        return v, 'g', 'كجم', 'وزن', round(price * 1000.0 / v, 2)
    if u == 'كجم':
        return v * 1000.0, 'g', 'كجم', 'وزن', round(price / v, 2)
    if u == 'مل':
        return v, 'ml', 'لتر', 'حجم', round(price * 1000.0 / v, 2)
    return v * 1000.0, 'ml', 'لتر', 'حجم', round(price / v, 2)


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build():
    out = []
    for i, (name, pr, op, size, cat, qty) in enumerate(CARDS, 1):
        b = BOX[i - 1]
        sv, su, ub, ut, up = units(size, pr)
        if cat in ('العناية الشخصية', 'منظفات', 'حاجات الأطفال') and su in ('g', 'ml') and sv and sv <= 50:
            up, ub = None, ''
        out.append({
            'id': 'oscar-stockup-p%02d' % i,
            'store': STORE,
            'name': name,
            'price': pr,
            'oldPrice': op,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': sv,
            'sizeUnit': su,
            'unitBasis': ub,
            'unitType': ut,
            'unitPrice': up,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, i),
            'pageNo': i,
            'flyerFile': '%s/p%02d.jpg' % (DIR, i),
            'srcBox': [b[0], b[1], b[2], b[3]],
            'srcWeb': SRC_WEB,
            'qtyText': 'اشتري %d قطع أو أكثر' % qty,
            'qtyBasis': 'name',
            'pricePerPiece': pr,
            'productKey': pkey(name),
            'availabilityNote': 'سعر القطعة عند شراء %d قطع أو أكثر — حتى نفاد الكمية' % qty,
            'branchNote': '',
            'packCount': None,
            'printedDiscount': None,
            'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
        })
    return out


if __name__ == '__main__':
    rows = build()
    print(json.dumps(rows, ensure_ascii=False, indent=1)[:400])
    print('rows:', len(rows))
