#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: happy-new-year — صفحة ٨ (صفحة ماركة قطيلو جوّه الفلاير).
ص٨: ٣ صفوف (٣-٣-٤). الاسم بياخد اسم الماركة من هيدر الصفحة.
كارت «جبن فيتا - إسطنبولي - براميلي وزن» مطبوع 58 وفوقيه سعر قديم مشطوب 57 (أقل من السعر) → oldPrice فاضي، مش سعر قديم.
كارت إسطنبولي+براميلي بالفلفل: منتجين في كارت واحد بسعر واحد → صف واحد، المقاس ٢ × ٩٠٠ جم.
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

R1 = [(0.0, 30.8), (30.8, 34.5), (65.3, 34.7)]
R2 = [(0.0, 30.8), (30.8, 34.5), (65.3, 34.7)]
R3 = [(0.0, 24.7), (24.7, 25.2), (49.9, 23.8), (73.7, 26.3)]
Y = [35.0, 52.0, 72.5]
H = [17.5, 20.5, 21.0]

def sz(text, val, unit, basis, utype):
    return (text, val, unit, basis, utype)

G250 = sz('٢٥٠ جم', 250, 'g', 'كجم', 'وزن')
G300 = sz('٣٠٠ جم', 300, 'g', 'كجم', 'وزن')
G200 = sz('٢٠٠ جم', 200, 'g', 'كجم', 'وزن')
G500 = sz('٥٠٠ جم', 500, 'g', 'كجم', 'وزن')
G900 = sz('٩٠٠ جم', 900, 'g', 'كجم', 'وزن')
G2x900 = sz('٢ × ٩٠٠ جم', 1800, 'g', 'كجم', 'وزن')
ALBAN = 'ألبان وأجبان'

def b(row, col, pack=None):
    x, w = (R1, R2, R3)[row][col]
    return [x, Y[row], w, H[row]]

# (idx, name, price, old, box, size, packCount)
CARDS = [
    (1, 'قطيلو جبن إسطنبولي طبيعي بالفلفل علبة ٩٠٠ جرام + جبن براميلي طبيعي بالفلفل علبة ٩٠٠ جرام', 354.0, 394.95, b(0, 0), G2x900, 2),
    (2, 'قطيلو جبن ملح خفيف طبيعي علبة ٥٠٠ جرام', 235.0, 265.95, b(0, 1), G500, None),
    (3, 'قطيلو جبن فيتا - جبن إسطنبولي - جبن براميلي وزن', 58.0, None, b(0, 2), G250, None),
    (4, 'قطيلو جبن ملح خفيف طبيعي وزن', 96.0, None, b(1, 0), G250, None),
    (5, 'قطيلو جبن رومي كلاسيك شمع وزن', 148.0, 175.25, b(1, 1), G250, None),
    (6, 'قطيلو جبن كريمي سبرد برطمان ٥٠٠ جرام', 199.0, 224.95, b(1, 2), G500, None),
    (7, 'قطيلو جبن ملح خفيف وزن', 55.0, 63.75, b(2, 0), G250, None),
    (8, 'قطيلو جبن رومي شرائح فاكيوم ٢٠٠ جرام', 142.0, 159.95, b(2, 1), G200, None),
    (9, 'قطيلو جبن بيور سيبكة ٣٠٠ جرام', 222.0, 248.95, b(2, 2), G300, None),
    (10, 'قطيلو جبن دمياطي علبة ٢٥٠ جرام', 99.0, 112.95, b(2, 3), G250, None),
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
    for idx, name, price, old, bx, s, pack in CARDS:
        out.append({
            'id': 'zahran-hny-p08-%02d' % idx,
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
            'srcPage': '%s/p08' % SLUG, 'pageNo': 8,
            'flyerFile': '%s/p08.jpg' % DIR, 'srcBox': bx, 'srcWeb': SRC_WEB,
            'printedDiscount': None, 'printedSavings': None,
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
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], r['packCount'])
