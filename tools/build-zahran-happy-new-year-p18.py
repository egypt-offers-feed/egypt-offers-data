#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: happy-new-year — صفحة ١٨ (عسل شانه). ٨ كروت (٤×٢) في النص التاني من الصفحة.
الأسعار من بادج EGP على كل كارت (سعر / سعر قديم مشطوب). مفيش نسبة خصم مطبوعة على الصفحة → printedDiscount = null.
الكارت ٨ عرض مجمّع: زبدة فول سوداني ٣٥٠ جم + عسل نحل ٢٥٠ مللي → packCount ٢ ومفيش سعر وحدة.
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

C = [(0.0, 26.4), (26.4, 22.6), (49.0, 22.8), (71.8, 28.2)]
Y = [51.5, 75.5]
H = 23.5

def sz(text, val, unit, basis, utype):
    return (text, val, unit, basis, utype)

G125 = sz('١٢٥ جم', 125, 'g', 'كجم', 'وزن')
G250 = sz('٢٥٠ جم', 250, 'g', 'كجم', 'وزن')
G360 = sz('٣٦٠ جم', 360, 'g', 'كجم', 'وزن')
G400 = sz('٤٠٠ جم', 400, 'g', 'كجم', 'وزن')
G500 = sz('٥٠٠ جم', 500, 'g', 'كجم', 'وزن')
ML250 = sz('٢٥٠ مل', 250, 'ml', 'لتر', 'حجم')
COMBO = sz('زبدة فول سوداني ٣٥٠ جم + عسل نحل ٢٥٠ مللي', None, '', '', '')

PANTRY = 'بقالة'
OIL = 'زيوت وسمن'

def b(row, col):
    x, w = C[col]
    return [x, Y[row], w, H]

# (idx, name, price, old, box, size, packCount, sizeNote, category)
CARDS = [
    (1, 'عسل نحل نوارة دبدهروب ٥٠٠ جم', 117.0, 134.0, b(0, 0), G500, None, None, PANTRY),
    (2, 'عسل نحل بغذاء الملكات ٤٠٠ جم', 228.0, 253.0, b(0, 1), G400, None, None, PANTRY),
    (3, 'زيت زيتون ٢٥٠ مللي', 199.0, 242.5, b(0, 2), ML250, None, None, OIL),
    (4, 'رقائق شوفان ٥٠٠ جم', 59.0, 75.5, b(0, 3), G500, None, None, PANTRY),
    (5, 'عسل نحل بالكافيار ٢٥٠ جم', 80.0, 95.0, b(1, 0), G250, None, None, PANTRY),
    (6, 'شاي كرك ١٢٥ جم', 41.0, 51.0, b(1, 1), G125, None, None, PANTRY),
    (7, 'زبدة فول سوداني كريمي ٣٦٠ جم', 98.0, 121.5, b(1, 2), G360, None, None, PANTRY),
    (8, 'عرض من العروضات زبدة فول سوداني ٣٥٠ جم + عسل نحل ٢٥٠ مللي', 68.0, 79.0, b(1, 3), COMBO, 2, None, PANTRY),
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
    for idx, name, price, old, bx, s, pack, note, cat in CARDS:
        out.append({
            'id': 'zahran-hny-p18-%02d' % idx,
            'store': STORE, 'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'until_stock', 'category': cat, 'image': '',
            'size': s[0] if s else '', 'sizeValue': s[1] if s else None,
            'sizeUnit': s[2] if s else '', 'unitBasis': s[3] if s else '',
            'unitType': s[4] if s else '',
            'unitPrice': unit_price(float(price), s),
            'packCount': pack, 'alsoAt': [],
            'srcPage': '%s/p18' % SLUG, 'pageNo': 10,
            'flyerFile': '%s/p18.jpg' % DIR, 'srcBox': bx, 'srcWeb': SRC_WEB,
            'printedDiscount': None, 'printedSavings': None,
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
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], r['packCount'], r['unitPrice'])
