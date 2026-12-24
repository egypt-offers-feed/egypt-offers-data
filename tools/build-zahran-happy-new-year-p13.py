#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: happy-new-year — صفحة ١٣ (المجمدات). ٣ صفوف (٣-٣-٣) وكارت البط واخد العمود التالت في الصف الأول والتاني.
ص١٣ بقالة جافة: ٤ أعمدة × ٣ صفوف (١٢ كارت). كل الكروت «١ كجم» من بادج مطبوع على الكارت.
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
G500 = sz('٥٠٠ جم', 500, 'g', 'كجم', 'وزن')
G320 = sz('٣٢٠ جم', 320, 'g', 'كجم', 'وزن')
MEAT = 'مكرونة وأرز ودقيق'
PANTRY = 'بقالة'
SAUCE = 'معلبات وعطارة'

def b(row, col):
    x, w = C[col]
    return [x, Y[row], w, H[row]]

BATT = [66.7, 3.0, 33.3, 58.5]

# (idx, name, price, old, printed discount, box, size, packCount, sizeNote)
CARDS = [
    (1, 'الضحي فريك ٥٠٠ جم', 69.0, 79.0, 13, b(0, 0), G500, None, None),
    (2, 'الضحي لوبيا ٥٠٠ جم', 104.0, 114.0, 9, b(0, 1), G500, None, None),
    (3, 'الضحي ذرة فيشار ٥٠٠ جم', 83.0, 90.0, 8, b(0, 2), G500, None, None),
    (4, 'دون لوبيز مكرونة الحيية الكاملة - خواتم ٤٠٠ جم', 51.5, 53.5, 4, b(0, 3), G400, None, None),
    (5, 'لمتنا مكرونة انواع ٤٠٠ جم', 14.0, 17.0, 18, b(1, 0), G400, None, None),
    (6, 'الضحي مكرونة انواع ٤٠٠ جم', 25.0, 32.0, 22, b(1, 1), G400, None, None),
    (7, 'الملكة مكرونة انواع ١ كجم', 38.0, 40.0, 5, b(1, 2), KG1, None, None),
    (8, 'ريجينا مكرونة انواع ٤٠٠ جم', 28.0, 31.0, 10, b(1, 3), G400, None, None),
    (9, 'الضحي مكرونة بصوص الالفريدو ١٠٨ جم', 24.0, 29.0, 17, b(2, 0), G108, None, None),
    (10, 'هاينز صلصة طماطم ٣٢٠ جم', 41.0, 43.0, 5, b(2, 1), G320, None, None),
    (11, 'الوصلحة طماطم صفية ٤٠٠ جم', 42.0, 50.0, 16, b(2, 2), G400, None, None),
    (12, 'الوصلحة صلصة طماطم ٣٢٠ جم', 37.0, 46.0, 20, b(2, 3), G320, None, None),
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

CAT = {1: PANTRY, 2: PANTRY, 3: PANTRY, 9: MEAT, 10: SAUCE, 11: SAUCE, 12: SAUCE}

def build():
    out = []
    for idx, name, price, old, pd, bx, s, pack, note in CARDS:
        out.append({
            'id': 'zahran-hny-p13-%02d' % idx,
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
            'srcPage': '%s/p13' % SLUG, 'pageNo': 9,
            'flyerFile': '%s/p13.jpg' % DIR, 'srcBox': bx, 'srcWeb': SRC_WEB,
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
