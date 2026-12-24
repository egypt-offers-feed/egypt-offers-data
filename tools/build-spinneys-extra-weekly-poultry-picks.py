#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""سبينس: extra-weekly-poultry-picks — صفحة واحدة (٢٣–٢٩ ديسمبر ٢٠٢٦)، ٤ كروت دواجن.
مول العرب · مول طنطا · إنوالكس مول. خصم إضافي ١٠٪ لأعضاء برنامج مكافآت سبينس فوق سعر العرض.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'سبينس'
SLUG = 'spinneys/extra-weekly-poultry-picks'
DIR = 'magazines/' + SLUG
START, END = '2026-12-23', '2026-12-29'
SRC_WEB = 'https://www.wowdeals.me/eg/spinneys-egypt/catalogs/extra-weekly-poultry-picks'
BRANCH = 'مول العرب · مول طنطا · إنوالكس مول'
DATETEXT = 'ساري من ٢٣ ديسمبر حتى ٢٩ ديسمبر ٢٠٢٦'
LOYALTY = 'خصم إضافي ١٠٪ لأعضاء برنامج مكافآت سبينس فوق سعر العرض (ما عدا الأجهزة الكهربائية)'
CAT = 'لحوم ودواجن وأسماك'

KG1 = ('١ كيلو', 1000, 'g', 'كجم', 'وزن')
NONE = ('', None, '', '', '')

# (idx, name, price, oldPrice, printed discount, srcBox, size)
CARDS = [
    (1, 'دجاجة كاملة وزن', 109.95, 139.95, 21, [2.5, 42.0, 42.6, 24.7], NONE),
    (2, 'صدور دجاج مخلية ١ كيلو', 214.95, 276.95, 22, [49.3, 42.0, 42.4, 24.7], KG1),
    (3, 'أوراك دجاج بالعظم ١ كيلو', 74.95, 119.95, 38, [2.5, 67.8, 42.6, 25.5], KG1),
    (4, 'وراك دجاج مخلية ١ كيلو', 169.95, 219.95, 23, [49.3, 67.8, 42.4, 25.5], KG1),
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
    for idx, name, price, old, pd, bx, s in CARDS:
        out.append({
            'id': 'spn-ewpp-p01-%02d' % idx,
            'store': STORE, 'name': name,
            'price': float(price), 'oldPrice': float(old),
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'date', 'category': CAT, 'image': '',
            'size': s[0], 'sizeValue': s[1], 'sizeUnit': s[2],
            'unitBasis': s[3], 'unitType': s[4],
            'unitPrice': unit_price(float(price), s),
            'packCount': None, 'alsoAt': [],
            'srcPage': '%s/p01' % DIR, 'pageNo': 1,
            'flyerFile': '%s/p01.jpg' % DIR, 'srcBox': bx, 'srcWeb': SRC_WEB,
            'printedDiscount': pd, 'discountCalc': round((old - price) * 100.0 / old, 1),
            'branchNote': BRANCH, 'promoNote': LOYALTY,
            'productKey': pkey(name, s[0]),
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
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], r['printedDiscount'], '|', r['size'], r['unitPrice'])
