#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: happy-new-year — صفحة ١٤ (المجمدات). ٣ صفوف (٣-٣-٣) وكارت البط واخد العمود التالت في الصف الأول والتاني.
ص١٤ زيوت: ٤ أعمدة × ٣ صفوف (١١ كارت) وكارت عافية ذرة ٢ لتر واخد العمود الرابع في الصفين ٢ و٣. كريستال ١٫٦ لتر مش ١ لتر (مقروء ٣×). سلايت مدى ١٫٥-٢٫٥ لتر → من غير سعر وحدة. قلية: المقاس = المدفوع، والهدية في sizeNote. كل الكروت «١ كجم» من بادج مطبوع على الكارت.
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

Y = [3.5, 36.0, 64.0]
H = [32.5, 28.0, 28.0]
C = [(0.0, 26.4), (26.4, 22.6), (49.0, 22.8), (71.8, 28.2)]

def sz(text, val, unit, basis, utype):
    return (text, val, unit, basis, utype)

G600 = sz('٦٠٠ جم', 600, 'g', 'كجم', 'وزن')
G850 = sz('٨٥٠ جم', 850, 'g', 'كجم', 'وزن')
G900 = sz('٩٠٠ جم', 900, 'g', 'كجم', 'وزن')
G1000 = sz('١٠٠٠ جم', 1000, 'g', 'كجم', 'وزن')
G1000_1100 = sz('١٠٠٠ - ١١٠٠ جم', 1000, 'g', 'كجم', 'وزن')
KG1 = sz('١ كجم', 1, 'kg', 'كجم', 'وزن')
G400 = sz('٤٠٠ جم', 400, 'g', 'كجم', 'وزن')
KG5 = sz('٥ كجم', 5, 'kg', 'كجم', 'وزن')
G108 = sz('١٠٨ جم', 108, 'g', 'كجم', 'وزن')
L16 = sz('١٫٦ لتر', 1.6, 'l', 'لتر', 'حجم')
L1 = sz('١ لتر', 1, 'l', 'لتر', 'حجم')
L2 = sz('٢ لتر', 2, 'l', 'لتر', 'حجم')
L45 = sz('٤٫٥ لتر', 4.5, 'l', 'لتر', 'حجم')
L5 = sz('٥ لتر', 5, 'l', 'لتر', 'حجم')
LRANGE = sz('١٫٥ - ٢٫٥ لتر', None, '', '', '')
ML700 = sz('٧٠٠ مل', 700, 'ml', 'لتر', 'حجم')
G500 = sz('٥٠٠ جم', 500, 'g', 'كجم', 'وزن')
G320 = sz('٣٢٠ جم', 320, 'g', 'كجم', 'وزن')
MEAT = 'زيوت وسمن'
PANTRY = 'بقالة'
SAUCE = 'معلبات وعطارة'

def b(row, col):
    x, w = C[col]
    return [x, Y[row], w, H[row]]

BATT = [66.7, 3.0, 33.3, 58.5]
TALL = [71.8, 36.0, 28.2, 56.0]

# (idx, name, price, old, printed discount, box, size, packCount, sizeNote)
CARDS = [
    (1, 'كريستال زيت عباد ١٫٦ لتر', 190.0, 197.0, 4, b(0, 0), L16, None, None),
    (2, 'كريستال زيت ذرة ١٫٦ لتر', 210.0, 236.0, 11, b(0, 1), L16, None, None),
    (3, 'كريستال زيت عباد ٥ لتر', 570.0, 600.0, 5, b(0, 2), L5, None, None),
    (4, 'قلية - هدية زيت ١ لتر', 96.0, 99.0, 3, b(0, 3), L1, 2, '+ ١ لتر هدية'),
    (5, 'سلايت زيت عباد ١٫٥ - ٢٫٥ لتر', 225.0, 252.0, 11, b(1, 0), LRANGE, None, None),
    (6, 'حلوه زيت قلي ٧٠٠ مل', 65.0, 74.25, 12, b(1, 1), ML700, None, None),
    (7, 'حلوه زيت خليط ٤٫٥ لتر', 419.0, 428.5, 2, b(1, 2), L45, None, None),
    (8, 'ممتاز زيت خليط ٧٠٠ مل', 65.0, 75.0, 13, b(2, 0), ML700, None, None),
    (9, 'عافية زيت ذرة بلاس ٧٠٠ مل', 93.0, 109.5, 15, b(2, 1), ML700, None, None),
    (10, 'عافية زيت عباد ٧٠٠ مل', 79.0, 94.0, 16, b(2, 2), ML700, None, None),
    (11, 'عافية زيت ذرة ٢ لتر', 96.0, 114.5, 16, TALL, L2, None, None),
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

CAT = {}

def build():
    out = []
    for idx, name, price, old, pd, bx, s, pack, note in CARDS:
        out.append({
            'id': 'zahran-hny-p14-%02d' % idx,
            'store': STORE, 'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'until_stock', 'category': CAT.get(idx, MEAT), 'image': '',
            'size': s[0] if s else '', 'sizeValue': s[1] if s else None,
            'sizeUnit': s[2] if s else '', 'unitBasis': s[3] if s else '',
            'unitType': s[4] if s else '',
            'unitPrice': unit_price(float(price), s),
            'packCount': pack, 'alsoAt': [],
            'srcPage': '%s/p14' % SLUG, 'pageNo': 9,
            'flyerFile': '%s/p14.jpg' % DIR, 'srcBox': bx, 'srcWeb': SRC_WEB,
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
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], r['packCount'])
