#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كارفور — عيد ميلاد كارفور ٢٤ سنة · صفحة ١ (٤ أطقم بسعر مطبوع)."""
import json, os, sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'كارفور'
DIR = 'magazines/carrefour/24th-anniversary-home-toys-fashion-offers'
START, END = '2026-12-29', '2027-01-12'
DATETEXT = 'عروض عيد ميلاد كارفور ٢٤ سنة — من ٢٩ ديسمبر ٢٠٢٦ حتى ١٢ يناير ٢٠٢٧'
SRCWEB = 'https://www.wowdeals.me/eg/carrefour/catalogs/24th-anniversary-home-toys-fashion-offers'
FLYER = 'عيد ميلاد كارفور ٢٤ سنة — مستلزمات المنزل والألعاب والأزياء'
CAT = 'مستلزمات المنزل والمطبخ'

BOX = {
    1: [
        [3.0, 48.0, 47.0, 22.0],
        [50.0, 48.0, 47.0, 22.0],
        [3.0, 71.0, 47.0, 22.0],
        [50.0, 71.0, 47.0, 22.0],
    ],
}

# (idx, name, price, old, discount, pack, sizeNote)
CARDS = [
    (1, 'طقم طهي جرانيت ٩ قطع', 3888, 8499, 54, 9, 'الطباعة: 9 Pcs · Topchef'),
    (2, 'طقم طهي ٧ قطع', 888, 2399, 62, 7, 'الطباعة: 7 Pcs · نوفال'),
    (3, 'طقم زجاج حراري مستطيل ٢ قطعة', 299, 599, 50, 2, 'الطباعة: 2 Pcs · 2.2L + 3.2L'),
    (4, 'طقم عشاء ٢٦ قطعة', 999, 2499, 60, 26, 'الطباعة: 26 Pcs · Riena Mora'),
]


def build():
    out = []
    for (idx, name, price, old, disc, pack, note) in CARDS:
        r = OrderedDict()
        r['store'] = STORE
        r['name'] = name
        r['price'] = float(price)
        r['oldPrice'] = float(old)
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATETEXT
        r['endType'] = 'date'; r['category'] = CAT; r['image'] = ''
        r['size'] = ''; r['alsoAt'] = []
        r['srcPage'] = '%s/p01' % DIR
        r['flyerFile'] = '%s/p01.jpg' % DIR
        r['srcBox'] = BOX[1][idx - 1]
        r['pageNo'] = 1; r['srcWeb'] = SRCWEB
        r['id'] = 'carrefour-ahf-p01-%02d' % idx
        r['flyer'] = FLYER; r['namePrinted'] = name
        r['printedDiscount'] = disc; r['printedSavings'] = None
        r['sizeNote'] = note; r['packCount'] = pack
        r['sizeValue'] = None; r['sizeUnit'] = None; r['unitBasis'] = None
        r['unitType'] = None; r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1)
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(ROOT, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = set(str(o.get('id', '')) for o in data)
        add = [r for r in rows if r['id'] not in have]
        data.extend(add)
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('added', len(add), 'total', len(data))
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['printedDiscount'], r['discountCalc'], r['srcBox'])
