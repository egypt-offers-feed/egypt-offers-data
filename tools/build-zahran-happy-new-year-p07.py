#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: happy-new-year — صفحة ٧ (لحوم باردة / أجبان / مخللات وزيتون وزبدة). ٤ أعمدة × ٣ صفوف."""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'زهران ماركت'
SLUG = 'zahran-market/happy-new-year'
DIR = 'magazines/' + SLUG
START, END = '2026-12-24', '2027-01-09'
SRC_WEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/happy-new-year'
BRANCH = 'الإسكندرية · القاهرة · الدلتا · السكة'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ - ٩ يناير ٢٠٢٧'

X = [3.3, 27.0, 50.4, 73.7]
W = 23.6
Y = [3.3, 34.0, 64.0]
H = [30.0, 29.0, 29.0]

def sz(text, val, unit, basis, utype):
    return (text, val, unit, basis, utype)

G250 = sz('٢٥٠ جم', 250, 'g', 'كجم', 'وزن')
LAHOM = 'لحوم باردة'
ALBAN = 'ألبان وأجبان'
MOKHAL = 'مخللات وزيتون'

def b(col, row):
    return [X[col], Y[row], W, H[row]]

# (idx, name, price, old, box, size, category, printedDiscount)
CARDS = [
    (1, 'فريش فارم لانشون بقري', 80.0, 87.0, b(0, 0), G250, LAHOM, 8),
    (2, 'حلواني فصوص رومي مدخن', 245.0, 265.0, b(1, 0), G250, LAHOM, 8),
    (3, 'حلواني صدور رومي مدخن', 170.0, 192.5, b(2, 0), G250, LAHOM, 12),
    (4, 'حلواني لانشون بقري', 85.0, 107.5, b(3, 0), G250, LAHOM, 21),
    (5, 'العجابين حلاوة طحينية (سوداني - شوكولاتة)', 35.0, 38.0, b(0, 1), G250, 'سكر وحلويات', 8),
    (6, 'العجابين حلاوة طحينية سادة', 33.0, 37.0, b(1, 1), G250, 'سكر وحلويات', 11),
    (7, 'ريتش فود صدور رومي مدخن', 120.0, 131.0, b(2, 1), G250, LAHOM, 8),
    (8, 'ريتش فود لانشون بقري', 72.0, 79.0, b(3, 1), G250, LAHOM, 9),
    (9, 'مخلل مشكل بوليفي زيت', 10.0, 12.5, b(0, 2), G250, MOKHAL, 20),
    (10, 'زيتون اسباني طبيعي جامبو', 52.0, 58.75, b(1, 2), G250, MOKHAL, 11),
    (11, 'زيتون كلاماتا يوناني جاين', 145.0, 153.75, b(2, 2), G250, MOKHAL, 6),
    (12, 'زبدة طبيعي نيوزلندي', 140.0, 165.0, b(3, 2), G250, ALBAN, 15),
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
    for idx, name, price, old, bx, s, cat, pd in CARDS:
        out.append({
            'id': 'zahran-hny-p07-%02d' % idx,
            'store': STORE, 'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'until_stock', 'category': cat, 'image': '',
            'size': s[0] if s else '', 'sizeValue': s[1] if s else None,
            'sizeUnit': s[2] if s else '', 'unitBasis': s[3] if s else '',
            'unitType': s[4] if s else '',
            'unitPrice': unit_price(float(price), s),
            'packCount': None, 'alsoAt': [],
            'srcPage': '%s/p07' % SLUG, 'pageNo': 7,
            'flyerFile': '%s/p07.jpg' % DIR, 'srcBox': bx, 'srcWeb': SRC_WEB,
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
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], r['printedDiscount'])
