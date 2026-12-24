#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: happy-new-year — صفحة ٢٠ (مشروبات: قهوة وشاي). ١٢ كارت.
الكروت ١،٢،٥،١١،١٢ عليها بادجين: «سعر الظرف» + بادج العلبة → كل بادج بمقاس حقيقي وسعره = صف.
الكارت ١٠ عليه بادجين مقاسين (٩٠ جم / ١٩٠ جم) → صفين.
كارت ١١: البادج بيقول «علبة ٤ ظرف» والعلبة مطبوع عليها 24×10g → سعر الوحدة null.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'زهران ماركت'
SLUG = 'zahran-market/happy-new-year'
DIR = 'magazines/' + SLUG
START, END = '2026-12-24', '2027-01-09'
SRC_WEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/happy-new-year'
BRANCH = 'الإسكندرية · القاهرة · الدلتا · السكة'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ - ٩ يناير ٢٠٢٧'
PAGE = 'p20'
PAGENO = 20

C = [(0.0, 25.6), (25.6, 23.8), (49.4, 22.9), (72.3, 27.7)]
Y = [6.0, 34.8, 63.6]
H = [28.0, 28.0, 28.5]

def sz(text, val, unit, basis, utype):
    return (text, val, unit, basis, utype)

G10 = sz('١٠ جم', 10, 'g', 'كجم', 'وزن')
G66 = sz('٦٦ جم', 66, 'g', 'كجم', 'وزن')
G90 = sz('٩٠ جم', 90, 'g', 'كجم', 'وزن')
G100 = sz('١٠٠ جم', 100, 'g', 'كجم', 'وزن')
G110 = sz('١١٠ جم', 110, 'g', 'كجم', 'وزن')
G180 = sz('١٨٠ جم', 180, 'g', 'كجم', 'وزن')
G190 = sz('١٩٠ جم', 190, 'g', 'كجم', 'وزن')
G200 = sz('٢٠٠ جم', 200, 'g', 'كجم', 'وزن')
SACHET = sz('ظرف', None, '', '', '')
FILTERS = sz('١٠٠ فلتز', None, '', '', '')

DRINK = 'مشروبات'

def b(row, col):
    x, w = C[col]
    return [x, Y[row], w, H[row]]

# (idx, name, price, old, pd, box, size, unitPrice override, sizeNote)
CARDS = [
    (1, 'نستلة نسكافيه جولد ٣ إن ١ - ظرف', 13.0, 13.75, 5, b(0, 0), SACHET, None, 'سعر الظرف'),
    (2, 'نستلة نسكافيه جولد ١١٠ جم - علبة ٦ ظرف', 154.0, 159.0, 3, b(0, 0), G110, None, 'علبة ٦ ظرف'),
    (3, 'كادبوري مشروب شوكولاتة ٣ إن ١ - ظرف', 12.5, 15.0, 17, b(0, 1), SACHET, None, 'سعر الظرف'),
    (4, 'كادبوري مشروب شوكولاتة ٣ إن ١ ٢٠٠ جم - علبة ٦ ظرف', 123.0, 145.0, 15, b(0, 1), G200, None, 'علبة ٦ ظرف'),
    (5, 'كادبوري مشروب شوكولاتة ٣ إن ١ ٢٠٠ جم', 105.0, 120.0, 13, b(0, 2), G200, None, None),
    (6, 'ليبتون شاي توليفة جديدة مميزة ١٠٠ فلتز', 120.0, 136.5, 12, b(0, 3), FILTERS, None, None),
    (7, 'نستلة نسكافية ٣×١ ريتش - ظرف', 11.0, 12.5, 12, b(1, 0), SACHET, None, 'سعر الظرف'),
    (8, 'نستلة نسكافية ٣×١ ريتش ٦٦ جم - علبة ٤ ظرف', 130.0, 145.0, 10, b(1, 0), G66, None, 'علبة ٤ ظرف'),
    (9, 'ابو عوف بن محوج وسط/غامق - فاتح ٢٠٠ جم', 235.0, 265.0, 11, b(1, 1), G200, None, None),
    (10, 'ابو عوف بن سادة وسط/غامق - فاتح ٢٠٠ جم', 188.0, 240.0, 22, b(1, 2), G200, None, None),
    (11, 'جزيرة العرب بن سادة فاتح - وسط ١٠٠ جم', 59.0, 83.0, 29, b(1, 3), G100, None, None),
    (12, 'نستلة نسكافية كلاسيك باوتش ٩٠ جم', 148.0, 162.5, 9, b(2, 0), G90, None, None),
    (13, 'نسكافية جولد باوتش ٩٠ جم', 230.0, 256.0, 10, b(2, 1), G90, None, None),
    (14, 'نسكافية جولد باوتش ١٩٠ جم', 420.0, 456.5, 8, b(2, 1), G190, None, None),
    (15, 'نستلة نسكافية ٢×١ ١٠ جم - ظرف', 6.0, 8.0, 25, b(2, 2), SACHET, None, 'سعر الظرف'),
    (16, 'نستلة نسكافية ٢×١ ١٠ جم - علبة', 143.0, 160.0, 11, b(2, 2), G10, None, 'علبة ٤ ظرف - العلبة مطبوع عليها ٢٤ × ١٠ جم'),
    (17, 'نستلة كابوتشينو جولد فانيليا - كراميل - ظرف', 13.0, 14.5, 10, b(2, 3), SACHET, None, 'سعر الظرف'),
    (18, 'نستلة كابوتشينو جولد فانيليا - كراميل ١٨٠ جم', 155.0, 169.0, 8, b(2, 3), G180, None, 'علبة ٤ ظرف'),
]

def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')

def unit_price(price, s):
    if not s or not s[1]:
        return None
    txt, val, unit, basis, utype = s
    if unit in ('g', 'ml'):
        return round(price * 1000.0 / val, 2)
    return round(price / val, 2)

def build():
    out = []
    for idx, name, price, old, pd, bx, s, upo, note in CARDS:
        up = upo if upo is not None else unit_price(float(price), s)
        if idx == 16:
            up = None
        out.append({
            'id': 'zahran-hny-%s-%02d' % (PAGE, idx),
            'store': STORE, 'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'until_stock', 'category': DRINK, 'image': '',
            'size': s[0] if s else '', 'sizeValue': s[1] if s else None,
            'sizeUnit': s[2] if s else '', 'unitBasis': s[3] if s else '',
            'unitType': s[4] if s else '',
            'unitPrice': up,
            'packCount': None, 'alsoAt': [],
            'srcPage': '%s/%s' % (SLUG, PAGE), 'pageNo': PAGENO,
            'flyerFile': '%s/%s.jpg' % (DIR, PAGE), 'srcBox': bx, 'srcWeb': SRC_WEB,
            'printedDiscount': pd, 'printedSavings': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': 'حتى نفاد الكمية', 'branchNote': BRANCH,
            'sizeNote': note, 'productKey': pkey(name, s[0] if s else ''),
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
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], r['printedDiscount'], '|', r['size'], r['unitPrice'])
