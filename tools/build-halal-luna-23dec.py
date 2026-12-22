#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""حلال ماركت: «عرض يوم واحد — مجموعة لونا للعناية الشخصية» — صفحة واحدة.

المصدر: https://www.wowdeals.me/eg/halal-market/catalogs/one-day-luna-personal-care-offer
صفحة المصدر: published 2026-12-22، expiration 2026-12-23.
صفحة واحدة، كارت واحد: «مجموعة لونا ٤ قطع للعناية الشخصية» — سعر ١٦٥ جنيه
والسعر القديم ١٨٠ مشطوب. مفيش مقاسات مطبوعة مقروءة للعبوات (المصدر ٧٢٠×٧٢٠)
فالمقاس نص «مجموعة ٤ قطع» بس، ومفيش سعر وحدة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'حلال ماركت'
KEY = 'halal/one-day-luna-personal-care-offer'
DIR = 'magazines/halal/one-day-luna-personal-care-offer'
SRC_WEB = 'https://www.wowdeals.me/eg/halal-market/catalogs/one-day-luna-personal-care-offer'
NAME = 'مجموعة لونا ٤ قطع للعناية الشخصية'
SIZE = 'مجموعة ٤ قطع للعناية الشخصية'
PRICE = 165
OLD = 180
START = '2026-12-22'
END = '2026-12-23'
DATE_TEXT = 'من ٢٢ إلى ٢٣ ديسمبر ٢٠٢٦'


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build():
    return [{
        'id': 'halal-luna-p01-01',
        'store': STORE,
        'name': NAME,
        'price': PRICE,
        'oldPrice': OLD,
        'startDate': START,
        'endDate': END,
        'dateText': DATE_TEXT,
        'endType': 'date',
        'category': 'العناية الشخصية',
        'image': '',
        'size': SIZE,
        'sizeValue': None,
        'sizeUnit': '',
        'unitBasis': '',
        'unitType': '',
        'unitPrice': None,
        'alsoAt': [],
        'srcPage': '%s/p01' % DIR,
        'pageNo': 1,
        'flyerFile': '%s/p01.jpg' % DIR,
        'srcBox': [1.5, 1.5, 97.0, 97.0],
        'srcWeb': SRC_WEB,
        'qtyText': '٤ قطع',
        'qtyBasis': 'name',
        'pricePerPiece': PRICE,
        'productKey': pkey(NAME),
        'availabilityNote': 'حتى نفاد الكمية',
        'branchNote': None,
        'printedDiscount': None,
        'printedSavings': None,
        'discountCalc': round((OLD - PRICE) * 100.0 / OLD, 1),
    }]


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        print('already on main:', len(rows) - len(new), 'new:', len(new))
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(new), len(data)))
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['size'])
