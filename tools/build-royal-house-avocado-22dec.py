#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رويال هاوس: «عرض اليوم الواحد — افوكادو» — ٢٢ ديسمبر ٢٠٢٦، صفحة واحدة.

المصدر: https://www.wowdeals.me/eg/royal-house-supermarket/catalogs/one-day-avocado-offer
الكتالوج صفحة واحدة بصورة واحدة (720×900) على رابط مش من نمط pages/N-N.jpg،
علشان كده tools/fetch-catalog-pages.py مالاقاش قائمة صفحات واتحمّلت بالرابط
المباشر من نفس الصفحة.

المطبوع: «عرض اليوم الواحد — افوكادو ١ كجم» 134.00 جنيه، والسعر القديم
المشطوب 165.00. صفحة المتجر بتقول 185، والمطبوع هو المصدر.
"""
import json, os, re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رويال هاوس'
SRC_DIR = 'royal-house-supermarket/one-day-avocado-offer'
DIR = 'magazines/' + SRC_DIR
DAY = '2026-12-22'
DATE_TEXT = 'عرض اليوم الواحد — ٢٢ ديسمبر ٢٠٢٦'
END_TYPE = 'date'
AVAIL = 'أو حتى نفاد الكمية'
SRC_WEB = 'https://www.wowdeals.me/eg/royal-house-supermarket/catalogs/one-day-avocado-offer'

CARDS = [
    ('افوكادو ١ كجم', 134.00, 165.00, '١ كجم', 1000.0, 'خضار وفاكهة', [3.0, 10.0, 94.0, 80.0]),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for i, (name, price, old, size, sval, cat, box) in enumerate(CARDS, 1):
        out.append({
            'id': 'royalhouse-av22-p01-%02d' % i,
            'store': STORE,
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': DAY,
            'endDate': DAY,
            'dateText': DATE_TEXT,
            'endType': END_TYPE,
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': sval,
            'sizeUnit': 'g',
            'unitBasis': 'كجم',
            'unitType': 'وزن',
            'unitPrice': price,
            'alsoAt': [],
            'srcPage': '%s/p01' % SRC_DIR,
            'pageNo': 1,
            'flyerFile': '%s/p01.jpg' % DIR,
            'srcBox': box,
            'srcWeb': SRC_WEB,
            'availabilityNote': AVAIL,
            'productKey': pkey(name, size),
            'discountCalc': round((old - price) * 100.0 / old, 1),
        })
    return out


def main():
    rows = build()
    p = os.path.join(HERE, 'offers.json')
    data = json.load(open(p, encoding='utf-8'))
    have = {r['id'] for r in data}
    new = [r for r in rows if r['id'] not in have]
    data.extend(new)
    open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    print('builder: %d rows, %d new, total %d' % (len(rows), len(new), len(data)))


if __name__ == '__main__':
    main()
