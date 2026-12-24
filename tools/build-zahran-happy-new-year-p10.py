#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: happy-new-year — صفحة ١٠ (المجمدات). ٣ صفوف (٣-٣-٣) وكارت البط واخد العمود التالت في الصف الأول والتاني.
ص١٠ ناقصة كارتين لورباك (المقاس مشطوب/مش مقروء) — هيتضافوا بعد تكبير البادج.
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

Y = [3.0, 35.5, 62.0]
H = [32.5, 26.5, 30.5]
C = [(0.0, 34.0), (34.0, 32.7), (66.7, 33.3)]

def sz(text, val, unit, basis, utype):
    return (text, val, unit, basis, utype)

G200 = sz('٢٠٠ جم', 200, 'g', 'كجم', 'وزن')
G400 = sz('٤٠٠ جم', 400, 'g', 'كجم', 'وزن')
G600 = sz('٦٠٠ جم', 600, 'g', 'كجم', 'وزن')
G850 = sz('٨٥٠ جم', 850, 'g', 'كجم', 'وزن')
G900 = sz('٩٠٠ جم', 900, 'g', 'كجم', 'وزن')
G1000 = sz('١٠٠٠ جم', 1000, 'g', 'كجم', 'وزن')
G1000_1100 = sz('١٠٠٠ - ١١٠٠ جم', 1000, 'g', 'كجم', 'وزن')
KG1 = sz('١ كجم', 1, 'kg', 'كجم', 'وزن')
MEAT = 'لحوم ودواجن وأسماك'

def b(row, col):
    x, w = C[col]
    return [x, Y[row], w, H[row]]

BATT = [66.7, 3.0, 33.3, 58.5]

# (idx, name, price, old, printed discount, box, size, packCount, sizeNote)
# one card holds two Lurpak offers: 200 g @189.95 (struck 235, 19%) and 400 g @370.95
# (struck 450.50, 18%), both unsalted as printed on the packs; the card carries one caption
# line «لورباك زبدة», so both rows use the whole card box (same-cell pair)
LURPAK = [
    (1, 'لورباك زبدة غير مملحة ٢٠٠ جم', 189.95, 235.0, 19, [0.0, 3.0, 34.0, 32.5], G200, None, None),
    (2, 'لورباك زبدة غير مملحة ٤٠٠ جم', 370.95, 450.5, 18, [0.0, 3.0, 34.0, 32.5], G400, None, None),
]

CARDS = [
    (3, 'شهد فراخ كامل ١٠٠٠ - ١١٠٠ جم', 169.95, 195.95, 13, b(0, 1), G1000_1100, None, None),
    (4, 'إبو مسلم بط وزن ١ كجم', 129.95, 155.0, 16, BATT, KG1, None, None),
    (5, 'ريتش ستيك برجر ٦٠٠ جرام', 254.95, 309.0, 17, b(1, 0), G600, None, None),
    (6, 'ريتش كفتة ٨٥٠ جرام', 239.95, 282.0, 15, b(1, 1), G850, None, None),
    (7, 'ريتش برجر اكيلو ١٠٠٠ جرام', 274.95, 329.0, 16, b(2, 0), G1000, None, None),
    (8, 'كوكي بيف برجر ١ كجم', 259.95, 300.0, 13, b(2, 1), KG1, None, None),
    (9, 'ريتش هوت دوج ٩٠٠ جرام', 204.95, 251.0, 18, b(2, 2), G900, None, None),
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
    for idx, name, price, old, pd, bx, s, pack, note, cat in (
            [c + (MEAT,) for c in CARDS] + [c + ('ألبان وأجبان',) for c in LURPAK]):
        out.append({
            'id': 'zahran-hny-p10-%02d' % idx,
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
            'srcPage': '%s/p10' % SLUG, 'pageNo': 9,
            'flyerFile': '%s/p10.jpg' % DIR, 'srcBox': bx, 'srcWeb': SRC_WEB,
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
