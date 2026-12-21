#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الراية ماركت: «عروض منتصف الأسبوع» — ٢١ إلى ٢٣ ديسمبر ٢٠٢٦، ٤ صفحات.

المصدر: https://www.wowdeals.me/eg/alrayah-market/catalogs/midweek-offers
كل صفحة كارت واحد كبير: سعر قديم مشطوب + سعر جديد + صورة + كابشن مطبوع.
صفحة المتجر: من ٢١ إلى ٢٣ ديسمبر ٢٠٢٦ أو حتى نفاد الكمية (٥ فروع).
مفيش شارة نسبة مطبوعة → مفيش printedDiscount.
"""
import json, os, re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'الراية ماركت'
SRC_DIR = 'alrayah-market/midweek-offers'
DIR = 'magazines/' + SRC_DIR
START, END = '2026-12-21', '2026-12-23'
DATE_TEXT = 'عروض منتصف الأسبوع — من ٢١ إلى ٢٣ ديسمبر ٢٠٢٦'
END_TYPE = 'date'
AVAIL = 'أو حتى نفاد الكمية'
SRC_WEB = 'https://www.wowdeals.me/eg/alrayah-market/catalogs/midweek-offers'
CAT = 'لحوم ودواجن وأسماك'

# page, name, price, oldPrice
CARDS = [
    (1, 'لحم موزة كندوز ١ كجم', 479.95, 569.95),
    (2, 'سجق ايطالي مدخن ١ كجم', 339.95, 416.25),
    (3, 'فيليه دجاج ١ كجم', 189.95, 219.95),
    (4, 'وراك دجاج بالعظم ١ كجم', 74.95, 89.95),
]
BOX = [9.0, 22.0, 82.0, 70.0]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, price, old in CARDS:
        size = '١ كجم'
        out.append({
            'id': 'alrayah-mw21-p%02d-01' % page,
            'store': STORE,
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': END_TYPE,
            'category': CAT,
            'image': '',
            'size': size,
            'sizeValue': 1000.0,
            'sizeUnit': 'g',
            'unitBasis': 'كجم',
            'unitType': 'وزن',
            'unitPrice': price,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SRC_DIR, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': BOX,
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
