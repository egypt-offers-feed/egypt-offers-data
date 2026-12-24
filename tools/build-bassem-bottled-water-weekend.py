#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""باسم ماركت: bottled-water-weekend-deals-mokattam — صفحة واحدة (٢٤–٢٦ ديسمبر ٢٠٢٦)، فرع المقطم فقط.

٥ كروت مياه، سعر واحد لكل كارت، مفيش سعر قديم ولا بادج نسبة.
الأسماء والمقاسات مقروءة من الطباعة بالتكبير ×٣٫٢:
  «اوه مياه 1.5 لتر كرتونة 12 زجاجة» · «بلو مياه جالون 19 لتر» ·
  «نستلة مياه جالون غيار 19 لتر» · «نستلة مياه جالون 6 لتر» ·
  «اكوا فينا مياه 600 ملل كرتونة 20 زجاجة».
البوكسات: ٣ كروت فوق + ٢ تحت، كل بوكس مقصوص ومتأكد إنه مالوش تاج سعر جاره.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'باسم ماركت'
SLUG = 'bassem-market/bottled-water-weekend-deals-mokattam'
DIR = 'magazines/' + SLUG
START, END = '2026-12-24', '2026-12-26'
SRC_WEB = 'https://www.wowdeals.me/eg/bassem-market/catalogs/bottled-water-weekend-deals-mokattam'
DATETEXT = 'من ٢٤ إلى ٢٦ ديسمبر ٢٠٢٦ — بفرع المقطم فقط'
DRINK = 'مشروبات'

BOXES = {
    (1, 1, 1): [1.9, 26.0, 29.8, 37.0],
    (1, 1, 2): [35.8, 26.0, 29.8, 37.0],
    (1, 1, 3): [69.3, 26.0, 29.9, 37.0],
    (1, 2, 1): [16.7, 63.5, 29.3, 34.5],
    (1, 2, 2): [56.7, 63.5, 29.1, 34.5],
}

# (page, row, col, name, price, size, sizeValue, sizeUnit, category, packCount)
CARDS = [
    (1, 1, 1, 'اوه مياه ١.٥ لتر كرتونة ١٢ زجاجة', 84.90, '١.٥ لتر × ١٢ زجاجة', 18000, 'ml', DRINK, 12),
    (1, 1, 2, 'بلو مياه جالون ١٩ لتر', 84.90, '١٩ لتر', 19, 'l', DRINK, None),
    (1, 1, 3, 'نستلة مياه جالون غيار ١٩ لتر', 94.90, '١٩ لتر', 19, 'l', DRINK, None),
    (1, 2, 1, 'نستلة مياه جالون ٦ لتر', 31.90, '٦ لتر', 6, 'l', DRINK, None),
    (1, 2, 2, 'اكوا فينا مياه ٦٠٠ ملل كرتونة ٢٠ زجاجة', 104.90, '٦٠٠ ملل × ٢٠ زجاجة', 12000, 'ml', DRINK, 20),
]


def unit_bits(sizeUnit, sv, price):
    if sizeUnit == 'g':
        return 'كجم', 'وزن', round(price / (sv / 1000.0), 2)
    if sizeUnit == 'kg':
        return 'كجم', 'وزن', round(price / sv, 2)
    if sizeUnit == 'ml':
        return 'لتر', 'حجم', round(price / (sv / 1000.0), 2)
    if sizeUnit == 'l':
        return 'لتر', 'حجم', round(price / sv, 2)
    if sizeUnit == 'pcs':
        return 'قطعة', 'عدد', round(price / sv, 2)
    return None, None, None


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%"]', '', name) + '|'


def rows():
    out = []
    for page, r, c, name, price, size, sv, su, cat, pack in CARDS:
        basis, utype, uprice = unit_bits(su, sv, price)
        p = 'p%02d' % page
        out.append({
            'id': 'bassem-bw-%s-%d%d' % (p, r, c),
            'store': STORE, 'name': name,
            'price': price,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'date', 'category': cat, 'image': '',
            'size': size, 'sizeValue': float(sv) if sv else None, 'sizeUnit': su,
            'unitBasis': basis, 'unitType': utype, 'unitPrice': uprice,
            'packCount': pack, 'alsoAt': [],
            'srcPage': '%s/%s' % (DIR, p), 'pageNo': page,
            'flyerFile': '%s/%s.jpg' % (DIR, p), 'srcBox': BOXES[(page, r, c)],
            'srcWeb': SRC_WEB,
            'printedDiscount': None, 'printedSavings': None,
            'discountCalc': None,
            'productKey': pkey(name),
        })
    return out


if __name__ == '__main__':
    rs = rows()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        add = [r for r in rs if r['id'] not in have]
        data.extend(add)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(add), len(data)))
    else:
        print('dry run: %d rows' % len(rs))
        for r in rs:
            print(r['id'], r['name'], '|', r['price'], '|', r['size'],
                  r['sizeValue'], r['sizeUnit'], '| unit', r['unitPrice'], '|', r['category'],
                  '| pk', r['packCount'])
