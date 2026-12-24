#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: happy-new-year — صفحات ٥-٦.
ص٥ صفحة مورّد أبو عوف (عطارة): كل كارت عليه نسبة خصم مطبوعة، بادج «جرام» مالوش سعر مستقل → جزء من الكارت.
ص٦ جبن وألبان: ٤ أعمدة × ٣ صفوف. كارت ٣ (رويال فلمنك) مطبوع «EGP 145» من غير سعر قديم ونسبة → oldPrice فاضي.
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

X4 = [3.3, 27.0, 50.4, 73.7]
W4 = 23.6
Y4 = [3.3, 30.0, 62.0]
H4 = [27.2, 29.2, 30.5]


def sz(text, val, unit, basis, utype):
    return (text, val, unit, basis, utype)


G100 = sz('١٠٠ جم', 100, 'g', 'كجم', 'وزن')
G250 = sz('٢٥٠ جم', 250, 'g', 'كجم', 'وزن')

ATARA = 'معلبات وعطارة'
ALBAN = 'ألبان وأجبان'


def b3(col, row):
    return [X[col], Y[row], W[col], H[row]]


def b4(col, row):
    return [X4[col], Y4[row], W4, H4[row]]


# (page, idx, name, price, old, box, size, category, printedDiscount)
CARDS = [
    (5, 1, 'ابو عوف ام اند شيكولاتة', 67.5, 87.75, b3(0, 0), G250, ATARA, 23),
    (5, 2, 'ابو عوف تويستينو مقرمشات جبنة - كاتشب - كونو نكهات', 22.5, 30.0, b3(1, 0), G250, ATARA, 25),
    (5, 3, 'ابو عوف جيلي كاندي', 20.0, 25.0, b3(2, 0), G100, ATARA, 20),
    (5, 4, 'ابو عوف فلفل اسود حصى', 55.0, 78.0, b3(0, 1), G100, ATARA, 29),
    (5, 5, 'ابو عوف فلفل اسود ناعم', 55.0, 78.0, b3(1, 1), G100, ATARA, 29),
    (5, 6, 'ابو عوف ذره مشار', 17.5, 20.0, b3(2, 1), G250, ATARA, 13),

    (6, 1, 'جبنة شيدر طبيعي', 115.0, 125.0, b4(0, 0), G250, ALBAN, 8),
    (6, 2, 'جبنة ايمنتال فرنسي', 193.0, 209.25, b4(1, 0), G250, ALBAN, 8),
    (6, 3, 'رويال جبنة فلمنك هولندي', 145.0, None, b4(2, 0), G250, ALBAN, None),
    (6, 4, 'جبنة جودة سادة هولندي', 125.0, 137.5, b4(3, 0), G250, ALBAN, 9),
    (6, 5, 'جبنة بارميزان ايطالي', 250.0, 281.25, b4(0, 1), G250, ALBAN, 11),
    (6, 6, 'جبنة برمجانو ايطالي', 445.0, 470.0, b4(1, 1), G250, ALBAN, 5),
    (6, 7, 'جبنة شيدر (احمر - ابيض) لابت', 175.0, 202.0, b4(2, 1), G250, ALBAN, 13),
    (6, 8, 'جبنة شيدر احمر طبيعي', 110.0, 137.5, b4(3, 1), G250, ALBAN, 20),
    (6, 9, 'ماينز جبنة ريكفورد دنماركي', 150.0, 173.75, b4(0, 2), G250, ALBAN, 14),
    (6, 10, 'يو جبنة موزاريلا طبيعي بلوك', 85.0, 90.75, b4(1, 2), G250, ALBAN, 6),
    (6, 11, 'اهلا جبنة كيري (سادة - بسطرمة - رومي)', 32.0, 36.5, b4(2, 2), G250, ALBAN, 12),
    (6, 12, 'جبنة بيضاء دوبل كريم', 46.0, 48.75, b4(3, 2), G250, ALBAN, 6),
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
