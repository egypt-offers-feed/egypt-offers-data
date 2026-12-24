#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: happy-new-year — صفحة ٩ (مبردات: أجبان المراعي/افانتي + زيادي وجهينة).
ص٩: ٣ صفوف (٣-٣-٢). الصف التالت كارتين عراض: الأول بعرض عمودين.
كارت «المراعي زيادي سادة لايت» مطبوع «١٫٥ جم ٣+٩» → المقاس زي المطبوع، والهدية في sizeNote.
كارت «يوجو مشروب»: ٤ عبوات مطبوع على كل واحدة ١٤٠ مل → المقاس ١٤٠ مل × ٤.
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

Y = [2.0, 38.5, 63.0]
H = [36.5, 24.5, 30.5]
C = [(0.0, 34.0), (34.0, 32.5), (66.5, 33.5)]

def sz(text, val, unit, basis, utype):
    return (text, val, unit, basis, utype)

G110 = sz('١١٠ جم', 110, 'g', 'كجم', 'وزن')
G450 = sz('٤٥٠ جم', 450, 'g', 'كجم', 'وزن')
R450_500 = sz('٤٥٠ - ٥٠٠ جم', 500, 'g', 'كجم', 'وزن')
G15 = sz('١٫٥ جم', None, '', '', '')
X140x4 = sz('١٤٠ مل × ٤', 560, 'ml', 'لتر', 'حجم')
L1 = sz('١ لتر', 1, 'l', 'لتر', 'حجم')
ALBAN = 'ألبان وأجبان'

def b(row, col):
    x, w = C[col]
    return [x, Y[row], w, H[row]]

WIDE = [0.0, Y[2], 66.5, H[2]]

# (idx, name, price, old, printed discount, box, size, packCount, sizeNote)
CARDS = [
    (1, 'افانتي جبنة فيتا - بيضاء براميلي بالفلفل - سادة طبيعي ٤٥٠ - ٥٠٠ جم', 199.95, 228.0, 12, b(0, 0), R450_500, None, None),
    (2, 'افانتي جبن طبيعي انواع ٤٥٠ - ٥٠٠ جم', 119.95, 142.0, 16, b(0, 1), R450_500, None, None),
    (3, 'المراعي جبنة بيضاء طبيعي - اسطنبولي - براميلي - ٤٥٠ جم', 114.95, 137.0, 16, b(0, 2), G450, None, None),
    (4, 'المراعي زيادي سادة لايت ١٫٥ جم', 99.95, 120.0, 17, b(1, 0), G15, None, '٣+٩'),
    (5, 'المراعي يوجو مشروب زيادي - رايب انواع', 29.95, 34.0, 12, b(1, 1), X140x4, 4, None),
    (6, 'جهينة كريمة خفق - طهي ١ لتر', 272.95, 310.0, 12, b(1, 2), L1, None, None),
    (7, 'المراعي زيادي يوناني بالفروالة - تارت فروالة - توت - مانجو - كراميل شوفان ١١٠ جم', 39.95, 49.0, 18, WIDE, G110, None, None),
    (8, 'المراعي زيادي يوناني ٥% - ٢% - دسم ١١٠ جم', 37.95, 46.0, 18, b(2, 2), G110, None, None),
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
    for idx, name, price, old, pd, bx, s, pack, note in CARDS:
        out.append({
            'id': 'zahran-hny-p09-%02d' % idx,
            'store': STORE, 'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'until_stock', 'category': ALBAN, 'image': '',
            'size': s[0] if s else '', 'sizeValue': s[1] if s else None,
            'sizeUnit': s[2] if s else '', 'unitBasis': s[3] if s else '',
            'unitType': s[4] if s else '',
            'unitPrice': unit_price(float(price), s),
            'packCount': pack, 'alsoAt': [],
            'srcPage': '%s/p09' % SLUG, 'pageNo': 9,
            'flyerFile': '%s/p09.jpg' % DIR, 'srcBox': bx, 'srcWeb': SRC_WEB,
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
