#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: happy-new-year — صفحة ١٢ (المجمدات). ٣ صفوف (٣-٣-٣) وكارت البط واخد العمود التالت في الصف الأول والتاني.
ص١٢ بقالة جافة: ٤ أعمدة × ٣ صفوف (١٢ كارت) + بادج ٥ كجم بكارت الضحي والمطبخ (صفين زيادة). كل الكروت «١ كجم» من بادج مطبوع على الكارت.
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
MEAT = 'مكرونة وأرز ودقيق'

def b(row, col):
    x, w = C[col]
    return [x, Y[row], w, H[row]]

BATT = [66.7, 3.0, 33.3, 58.5]

# (idx, name, price, old, printed discount, box, size, packCount, sizeNote)
CARDS = [
    (1, 'الضحي ارز مصري ١ كجم', 39.0, 42.0, 7, b(0, 0), KG1, None, None),
    (2, 'المطبخ ارز مصري ١ كجم', 34.0, 37.5, 9, b(0, 1), KG1, None, None),
    (3, 'لمتنا ارز ١ كجم', 33.0, 38.5, 14, b(0, 2), KG1, None, None),
    (4, 'الضحي ارز بسمتي ذهبي تايلاندي ١ كجم', 115.0, 126.0, 9, b(0, 3), KG1, None, None),
    (5, 'التكية دقيق ١ كجم', 25.0, 26.5, 6, b(1, 0), KG1, None, None),
    (6, 'دون لوبيز دقيق الحيية الكاملة ١ كجم', 46.5, 50.0, 7, b(1, 1), KG1, None, None),
    (7, 'علي قد اليد ارز ١ كجم', 27.0, 29.0, 7, b(1, 2), KG1, None, None),
    (8, 'البلدي ارز ١ كجم', 31.0, 39.5, 22, b(1, 3), KG1, None, None),
    (9, 'الضحي سكر ١ كجم', 37.0, 39.0, 5, b(2, 0), KG1, None, None),
    (10, 'البلدي سكر ١ كجم', 31.0, 35.0, 11, b(2, 1), KG1, None, None),
    (11, 'المراد سكر ١ كجم', 31.0, 35.0, 11, b(2, 2), KG1, None, None),
    (12, 'الضحي دقيق ١ كجم', 37.0, 44.0, 16, b(2, 3), KG1, None, None),
    (13, 'الضحي ارز مصري ٥ كجم', 193.0, 202.5, 5, [3.0, 17.0, 12.5, 8.0], KG5, None, None),
    (14, 'المطبخ ارز مصري ٥ كجم', 169.0, 185.0, 9, [27.5, 16.5, 12.5, 8.0], KG5, None, None),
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
            'id': 'zahran-hny-p12-%02d' % idx,
            'store': STORE, 'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'until_stock', 'category': MEAT, 'image': '',
            'size': s[0] if s else '', 'sizeValue': s[1] if s else None,
            'sizeUnit': s[2] if s else '', 'unitBasis': s[3] if s else '',
            'unitType': s[4] if s else '',
            'unitPrice': unit_price(float(price), s),
            'packCount': pack, 'alsoAt': [],
            'srcPage': '%s/p12' % SLUG, 'pageNo': 9,
            'flyerFile': '%s/p12.jpg' % DIR, 'srcBox': bx, 'srcWeb': SRC_WEB,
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
