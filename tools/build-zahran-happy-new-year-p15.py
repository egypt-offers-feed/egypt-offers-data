#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: happy-new-year — صفحة ١٥ (المجمدات). ٣ صفوف (٣-٣-٣) وكارت البط واخد العمود التالت في الصف الأول والتاني.
ص١٥: ٤ أعمدة × ٣ صفوف (٩ كروت). وادي فود ودوبيلا كروت طويلة واخدة العمودين ٣ و٤ في الصفين ١+٢. روابي/جنة واخد العمودين ١+٢ في الصف ٣. كل الكروت «١ كجم» من بادج مطبوع على الكارت.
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
G40 = sz('٤٠ جم', 40, 'g', 'كجم', 'وزن')
G50 = sz('٥٠ جم', 50, 'g', 'كجم', 'وزن')
G250 = sz('٢٥٠ جم', 250, 'g', 'كجم', 'وزن')
ML500 = sz('٥٠٠ مل', 500, 'ml', 'لتر', 'حجم')
KG15 = sz('١٫٥ كجم', 1.5, 'kg', 'كجم', 'وزن')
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
    (1, 'الضحي جبهان زجاجة ٤٠ جم', 150.0, 170.0, 12, [0.0, 3.5, 26.4, 32.5], G40, None, None),
    (2, 'الضحي كمون ملاحة ٥٠ جم', 92.0, 102.0, 10, [26.4, 3.5, 22.6, 32.5], G50, None, None),
    (3, 'وادي فود زيت زيتون بكر ممتاز بلاستيك ١ لتر', 850.0, 1035.0, 18, [49.0, 3.5, 22.8, 56.0], L1, None, None),
    (4, 'دوبيلا زيت زيتون ٥٠٠ مل', 110.0, 137.0, 20, [71.8, 3.5, 28.2, 56.0], ML500, None, None),
    (5, 'الضحي فلفل اسود ملاحة زجاج ٥٠ جم', 96.0, 109.0, 12, [0.0, 36.0, 26.4, 28.0], G50, None, None),
    (6, 'الضحي فلفل اسود ناعم ٢٥٠ جم', 230.0, 254.0, 9, [26.4, 36.0, 22.6, 28.0], G250, None, None),
    (7, 'روابي سمن - بالقشطة / جنة سمن - نيوزلندي ١٫٥ كجم', 199.0, 206.5, 4, [0.0, 64.0, 49.0, 28.0], KG15, None, None),
    (8, 'الواخل زيت ابيض ١ لتر', 17.0, 21.0, 19, [49.0, 64.0, 22.8, 28.0], L1, None, None),
    (9, 'هاينز خل طبيعي ١ لتر', 23.0, 24.0, 4, [71.8, 64.0, 28.2, 28.0], L1, None, None),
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

CAT = {1: SAUCE, 2: SAUCE, 5: SAUCE, 6: SAUCE, 9: SAUCE}

def build():
    out = []
    for idx, name, price, old, pd, bx, s, pack, note in CARDS:
        out.append({
            'id': 'zahran-hny-p15-%02d' % idx,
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
            'srcPage': '%s/p15' % SLUG, 'pageNo': 9,
            'flyerFile': '%s/p15.jpg' % DIR, 'srcBox': bx, 'srcWeb': SRC_WEB,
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
