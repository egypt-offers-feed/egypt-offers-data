#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: happy-new-year — صفحات ٢-٤.
ص٢ لحوم طازجة (كل الكروت «١ كجم»)، ص٣ خضار وفاكهة (كوبتان «١ قطعة»)، ص٤ صفحة مورّد أبو عوف (عطارة ومكسرات).
ص٤: كل كارت عليه نسبة خصم مطبوعة، والمقاس على بادج «جرام» ومالوش سعر مستقل → جزء من الكارت مش صف.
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

X = [4.0, 36.4, 66.2]
W = [32.4, 29.8, 30.8]
Y = [4.0, 49.4]
H = [45.4, 40.5]


def sz(text, val, unit, basis, utype):
    return (text, val, unit, basis, utype)


KG1 = sz('١ كجم', 1, 'kg', 'كجم', 'وزن')
PC1 = sz('١ قطعة', 1, 'pcs', 'قطعة', 'عدد')
G75 = sz('٧٥ جم', 75, 'g', 'كجم', 'وزن')
G250 = sz('٢٥٠ جم', 250, 'g', 'كجم', 'وزن')

LHOM = 'لحوم ودواجن وأسماك'
KHDAR = 'خضار وفاكهة'
ATARA = 'معلبات وعطارة'


def box(col, row):
    return [X[col], Y[row], W[col], H[row]]


# (page, idx, name, price, old, box, size, category, printedDiscount)
CARDS = [
    (2, 1, 'سجق', 430.0, None, box(0, 0), KG1, LHOM, None),
    (2, 2, 'كفتة بلدي', 400.0, None, box(1, 0), KG1, LHOM, None),
    (2, 3, 'لحم مفروم بلدي بالدسم', 470.0, None, box(2, 0), KG1, LHOM, None),
    (2, 4, 'دوش كندوز بلدي بقري', 460.0, None, box(0, 1), KG1, LHOM, None),
    (2, 5, 'لحم مكعبات للخضار ملبسة', 470.0, None, box(1, 1), KG1, LHOM, None),
    (2, 6, 'برجر بقري', 470.0, None, box(2, 1), KG1, LHOM, None),

    (3, 1, 'برتقال بصره', 29.95, None, box(0, 0), KG1, KHDAR, None),
    (3, 2, 'برتقال بلدي', 29.95, None, box(1, 0), KG1, KHDAR, None),
    (3, 3, 'تفاح سكري صغير', 98.95, None, box(2, 0), KG1, KHDAR, None),
    (3, 4, 'كرنب ابيض', 29.95, None, box(0, 1), PC1, KHDAR, None),
    (3, 5, 'كابوتشا', 14.0, None, box(1, 1), PC1, KHDAR, None),
    (3, 6, 'بطاطا', 22.95, None, box(2, 1), KG1, KHDAR, None),

    (4, 1, 'ابو عوف مكسرات ميكس (فستق - لوز - كاجو)', 275.0, 375.0, box(0, 0), G250, ATARA, 27),
    (4, 2, 'ابو عوف كاجو ٧٥ جرام', 280.0, 320.0, box(1, 0), G75, ATARA, 13),
    (4, 3, 'ابو عوف مشكله مكسرات ٧٥ جرام', 280.0, 365.0, box(2, 0), G75, ATARA, 23),
    (4, 4, 'ابو عوف سوداني شيكولاتة', 67.5, 88.75, box(0, 1), G250, ATARA, 24),
    (4, 5, 'ابو عوف لوز نيء كبير 18/20', 249.75, 355.0, box(1, 1), G250, ATARA, 30),
    (4, 6, 'ابو عوف كاجو محمص مملح مقاس ١٨٠', 300.0, 400.0, box(2, 1), G250, ATARA, 25),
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
    for page, idx, name, price, old, bx, s, cat, pd in CARDS:
        out.append({
            'id': 'zahran-hny-p%02d-%02d' % (page, idx),
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START,
            'endDate': END,
            'dateText': DATETEXT,
            'endType': 'until_stock',
            'category': cat,
            'image': '',
            'size': s[0] if s else '',
            'sizeValue': s[1] if s else None,
            'sizeUnit': s[2] if s else '',
            'unitBasis': s[3] if s else '',
            'unitType': s[4] if s else '',
            'unitPrice': unit_price(float(price), s),
            'packCount': None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': bx,
            'srcWeb': SRC_WEB,
            'printedDiscount': pd,
            'printedSavings': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': 'حتى نفاد الكمية',
            'branchNote': BRANCH,
            'sizeNote': None,
            'productKey': pkey(name, s[0] if s else ''),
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
            print('CLASH', clash)
            sys.exit(1)
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], '|', r['unitPrice'], r['printedDiscount'])
