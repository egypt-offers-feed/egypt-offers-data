#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: Super Savings on Essentials — ٣ صفحات، ٢ صفوف × ٣ كروت في الصفحة.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/super-savings-on-essentials
الطباعة: «الخميس ٢٤ ديسمبر حتى الأحد ٢٧ ديسمبر» → ٢٤–٢٧ ديسمبر ٢٠٢٦.
الأسعار بفاصلة عشرية عربية («239,95») → 239.95. شارة «وفر X%» → printedDiscount،
وشارة «وفر Y جنيه» → printedSavings (مبلغ، مش نسبة).
الكروت اللي السطر بتاع اسمها/حجمها مش مقروء بدرجة كافية (دقة المصدر ٧٦٨×٩٥٩) مش داخلة هنا.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'bim-egypt/super-savings-on-essentials'
DIR = 'magazines/' + KEY
PAGES = 3
START, END = '2026-12-24', '2026-12-27'
DATE_TEXT = 'من الخميس ٢٤ ديسمبر إلى الأحد ٢٧ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/super-savings-on-essentials'

COL = {1: (1, 34), 2: (34, 32), 3: (66, 33)}
ROW = {1: (30, 28), 2: (66, 28)}


def box(cell):
    r = 1 if cell <= 3 else 2
    c = cell if cell <= 3 else cell - 3
    x, w = COL[c]
    y, h = ROW[r]
    return [x, y, w, h]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def store_name():
    idx = json.load(open(os.path.join(HERE, 'magazines/index.json'), encoding='utf-8'))
    return idx[KEY]['store']


# p, cell, name, price, oldPrice, disc%, savings, category, size, sizeValue, sizeUnit, unitBasis, unitType, sizeNote
CARDS = [
    (1, 1, 'كريستال زيت عباد الشمس ٥ لتر', 563.95, 596.00, 5, 32, 'زيوت وسمن',
     '٥ لتر', 5.0, 'l', 'لتر', 'حجم', ''),
    (1, 2, 'الدمياطي أرز ٥ كجم', 174.95, 192.05, 9, 18, 'مكرونة وأرز ودقيق',
     '٥ كجم', 5.0, 'kg', 'كجم', 'وزن', ''),
    (1, 3, 'كارديلا مكرونة أنواع ٣٥٠ جم', 9.75, 10.50, 7, None, 'مكرونة وأرز ودقيق',
     '٣٥٠ جم', 0.35, 'kg', 'كجم', 'وزن', ''),
    (1, 4, 'مونتانا ورق عنب ٥٠٠ جم', 16.95, 19.95, 15, None, 'معلبات وعطارة',
     '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن', ''),
    (2, 1, 'تايد مسحوق أوتوماتيك ٤ كجم', 239.95, 279.95, 14, 40, 'منظفات',
     '٤ كجم', 4.0, 'kg', 'كجم', 'وزن', ''),
    (2, 5, 'بروتكس أكياس قمامة ٣٠ كيس ٧٠×٩٠ سم', 59.95, 69.95, 14, None, 'منظفات',
     '٣٠ كيس ٧٠×٩٠ سم', 30, 'pcs', 'قطعة', 'عدد', ''),
    (2, 6, 'بروتكس أكياس قمامة ٥ أكياس ١١٠×٨٠ سم', 42.95, 49.95, 14, None, 'منظفات',
     '٥ أكياس ١١٠×٨٠ سم', 5, 'pcs', 'قطعة', 'عدد', ''),
    (3, 3, 'لينو كورن فليكس شوكولاتة ٥٠٠ جم', 49.95, 72.00, 31, 22, 'بقالة',
     '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن', ''),
    (3, 4, 'كادبوري بسكويت مغطى بالشيكولاتة ٥٠ جم', 11.95, 13.95, 14, None, 'سكر وحلويات',
     '٥٠ جم', 0.05, 'kg', 'كجم', 'وزن', ''),
]


def build():
    store = store_name()
    out = []
    for p, cell, name, pr, op, pd, ps, cat, size, sv, su, ub, ut, note in CARDS:
        out.append({
            'id': 'bim-ss-p%02d-%02d' % (p, cell),
            'store': store, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ub, 'unitType': ut,
            'unitPrice': round(pr / sv, 2) if sv else None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': box(cell), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': pkey(name), 'availabilityNote': '', 'branchNote': '',
            'packCount': None, 'printedDiscount': pd, 'printedSavings': ps,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
            'sizeNote': note,
        })
    return out


if __name__ == '__main__':
    rows = build()
    if (sys.argv[1] if len(sys.argv) > 1 else '') == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(new), len(data)))
    else:
        for r in rows:
            print('%-14s %-45s %8s up=%s box=%s' % (r['id'], r['name'][:43], r['price'], r['unitPrice'], r['srcBox']))
        print('total', len(rows))
