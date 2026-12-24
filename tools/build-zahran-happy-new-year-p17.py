#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: happy-new-year — صفحة ١٧ (المجمدات). ٣ صفوف (٣-٣-٣) وكارت البط واخد العمود التالت في الصف الأول والتاني.
ص١٧: ٤ أعمدة × ٣ صفوف (١٢ كارت). ماجي مرقة ٤ مكعب ٧٢ جم → packCount ٤ والمقاس الإجمالي. كل الكروت «١ كجم» من بادج مطبوع على الكارت.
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
G45 = sz('٤٥ جم', 45, 'g', 'كجم', 'وزن')
G70 = sz('٧٠ جم', 70, 'g', 'كجم', 'وزن')
G72 = sz('٤ مكعب - ٧٢ جم', 72, 'g', 'كجم', 'وزن')
G90 = sz('٩٠ جم', 90, 'g', 'كجم', 'وزن')
G210 = sz('٢١٠ جم', 210, 'g', 'كجم', 'وزن')
G375 = sz('٣٧٥ جم', 375, 'g', 'كجم', 'وزن')
G80 = sz('٨٠ جم', 80, 'g', 'كجم', 'وزن')
G170 = sz('١٧٠ جم', 170, 'g', 'كجم', 'وزن')
G300 = sz('٣٠٠ جم', 300, 'g', 'كجم', 'وزن')
G340 = sz('٣٤٠ جم', 340, 'g', 'كجم', 'وزن')
G800 = sz('٨٠٠ جم', 800, 'g', 'كجم', 'وزن')
G900 = sz('٩٠٠ جم', 900, 'g', 'كجم', 'وزن')
MLRANGE = sz('٢٥٠ - ٥٠٠ مل', 250, 'ml', 'لتر', 'حجم')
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
    (1, 'فيتنس كورن فليكس سادة ٣٧٥ جم', 195.0, 215.0, 9, [0.0, 3.5, 26.4, 32.5], G375, None, None),
    (2, 'ميجا شوفان اكياس ٥٠٠ جم', 60.0, 73.5, 18, [26.4, 3.5, 22.6, 32.5], G500, None, None),
    (3, 'حلواني طحينة ٤٠٠ جم', 58.0, 80.0, 28, [49.0, 3.5, 22.8, 32.5], G400, None, None),
    (4, 'حدائق كاليفورنيا ذرة حلوة ٣٢٠ جم', 52.0, 55.0, 5, [71.8, 3.5, 28.2, 32.5], G320, None, None),
    (5, 'ماجي خلطة بشاميل بالجبنة ٧٠ جم', 14.0, 16.0, 13, [0.0, 36.0, 26.4, 28.0], G70, None, None),
    (6, 'ماجي خلطة برجر ٤٠ جم', 13.0, 15.5, 16, [26.4, 36.0, 22.6, 28.0], G40, None, None),
    (7, 'ماجي مرقة دجاج ٢١٠ جم', 19.0, 20.0, 5, [49.0, 36.0, 22.8, 28.0], G210, None, None),
    (8, 'ماجي مرقة دجاج ٤ مكعب ٧٢ جم', 14.0, 14.75, 5, [71.8, 36.0, 28.2, 28.0], G72, 4, None),
    (9, 'كنور شوربة كريمة الخضروات ٥٠ جم', 30.0, 33.0, 9, [0.0, 64.0, 26.4, 28.0], G50, None, None),
    (10, 'سبرينكل خلطة توابل بطاطس بالبسطرمة - الشرق الأقصى ٩٠ جم', 50.0, 60.5, 17, [26.4, 64.0, 22.6, 28.0], G90, None, None),
    (11, 'سيابيس خلطة كفتة حاتي ٤٥ جرام', 24.0, 29.0, 17, [49.0, 64.0, 22.8, 28.0], G45, None, None),
    (12, 'سيابيس خلطة شاورمة دجاج و لحم - بيف برجر ٤٥ جرام', 22.0, 26.0, 15, [71.8, 64.0, 28.2, 28.0], G45, None, None),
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

CAT = {1: PANTRY, 2: PANTRY}

def build():
    out = []
    for idx, name, price, old, pd, bx, s, pack, note in CARDS:
        out.append({
            'id': 'zahran-hny-p17-%02d' % idx,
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
            'srcPage': '%s/p17' % SLUG, 'pageNo': 9,
            'flyerFile': '%s/p17.jpg' % DIR, 'srcBox': bx, 'srcWeb': SRC_WEB,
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
