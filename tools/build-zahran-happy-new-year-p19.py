#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: happy-new-year — صفحة ١٩ (المشروبات). ١٢ كارت (٤×٣).
كل كارت عليه بادج DISCOUNT بنسبة مطبوعة + سعر/سعر قديم مشطوب.
كارت ١: ٦ قطع × ٢٠٠ مل (وفر ٦ جنيه) → packCount ٦ وسعر الوحدة على إجمالي ١٫٢ لتر.
كارت ١٢: مقاسين (كوكاكولا ٣٠٠ مل + شويبس ٢٥٠ مل) → مفيش سعر وحدة.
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
PAGE = 'p19'
PAGENO = 19

C = [(0.0, 26.4), (26.4, 23.6), (50.6, 23.6), (74.2, 25.8)]
Y = [9.5, 35.5, 63.5]
H = [25.0, 27.0, 28.0]

def sz(text, val, unit, basis, utype):
    return (text, val, unit, basis, utype)

ML200x6 = sz('٢٠٠ مل × ٦ قطع', 200, 'ml', 'لتر', 'حجم')
ML900 = sz('٩٠٠ مل', 900, 'ml', 'لتر', 'حجم')
L1 = sz('١ لتر', 1, 'l', 'لتر', 'حجم')
ML1400 = sz('١٤٠٠ مل', 1400, 'ml', 'لتر', 'حجم')
L245 = sz('٢٫٤٥ لتر', 2.45, 'l', 'لتر', 'حجم')
L145 = sz('١٫٤٥ لتر', 1.45, 'l', 'لتر', 'حجم')
ML300_330 = sz('٣٠٠ - ٣٣٠ مل', 300, 'ml', 'لتر', 'حجم')
ML320 = sz('٣٢٠ مل', 320, 'ml', 'لتر', 'حجم')
ML300_320 = sz('٣٠٠ - ٣٢٠ مل', 300, 'ml', 'لتر', 'حجم')
ML300 = sz('٣٠٠ مل', 300, 'ml', 'لتر', 'حجم')
MULTI = sz('٣٠٠ مل - ٢٥٠ مل', None, '', '', '')

DRINK = 'مشروبات'

def b(row, col):
    x, w = C[col]
    return [x, Y[row], w, H[row]]

# (idx, name, price, old, pd, box, size, packCount, unitPrice override, category)
CARDS = [
    (1, 'المراعي لبن موز - فراولة - شوكولاتة ٢٠٠ مل × ٦ قطع', 75.0, 85.5, 12, b(0, 0), ML200x6, 6, 62.5, DRINK),
    (2, 'بيتي لبن كامل الدسم - تتراباك ٩٠٠ مل', 45.0, 50.0, 10, b(0, 1), ML900, None, None, DRINK),
    (3, 'المراعي لبن كامل - نصف - خالي الدسم - زيرو فات ١ لتر', 51.75, 56.0, 8, b(0, 2), L1, None, None, DRINK),
    (4, 'المراعي لبن كامل الدسم ١٤٠٠ مل', 76.0, 79.75, 5, b(0, 3), ML1400, None, None, DRINK),
    (5, 'كوكاكولا - سبرايت - فانتا برتقال ٢٫٤٥ لتر', 42.0, 46.0, 9, b(1, 0), L245, None, None, DRINK),
    (6, 'كوكاكولا ١٫٤٥ لتر', 37.0, 41.0, 10, b(1, 1), L145, None, None, DRINK),
    (7, 'في سفن مشروب انواع ٣٠٠ - ٣٣٠ مل', 15.0, 17.0, 12, b(1, 2), ML300_330, None, None, DRINK),
    (8, 'موجو موجو عصير انواع ٣٢٠ مل', 57.0, 67.5, 16, b(1, 3), ML320, None, None, DRINK),
    (9, 'شويبس انواع ٣٠٠ - ٣٢٠ مل', 15.5, 17.0, 9, b(2, 0), ML300_320, None, None, DRINK),
    (10, 'شويبس انواع ٩٠٠ مل', 32.5, 37.5, 13, b(2, 1), ML900, None, None, DRINK),
    (11, 'كوكاكولا - زيرو - سبرايت - فانتا كانز ٣٠٠ مل', 14.0, 16.0, 13, b(2, 2), ML300, None, None, DRINK),
    (12, 'كوكاكولا انواع ٣٠٠ مل - شويبس ٢٥٠ مل (بلاستيك)', 11.75, 13.0, 10, b(2, 3), MULTI, None, None, DRINK),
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
    for idx, name, price, old, pd, bx, s, pack, upo, cat in CARDS:
        out.append({
            'id': 'zahran-hny-%s-%02d' % (PAGE, idx),
            'store': STORE, 'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'until_stock', 'category': cat, 'image': '',
            'size': s[0] if s else '', 'sizeValue': s[1] if s else None,
            'sizeUnit': s[2] if s else '', 'unitBasis': s[3] if s else '',
            'unitType': s[4] if s else '',
            'unitPrice': upo if upo is not None else unit_price(float(price), s),
            'packCount': pack, 'alsoAt': [],
            'srcPage': '%s/%s' % (SLUG, PAGE), 'pageNo': PAGENO,
            'flyerFile': '%s/%s.jpg' % (DIR, PAGE), 'srcBox': bx, 'srcWeb': SRC_WEB,
            'printedDiscount': pd, 'printedSavings': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': 'حتى نفاد الكمية', 'branchNote': BRANCH,
            'sizeNote': None, 'productKey': pkey(name, s[0] if s else ''),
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
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], r['printedDiscount'], '|', r['size'], r['packCount'], r['unitPrice'])
