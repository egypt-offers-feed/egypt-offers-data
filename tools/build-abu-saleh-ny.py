#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""أبو صالح ماركت — عروض رأس السنة ٢٤ ديسمبر ٢٠٢٦ – ٧ يناير ٢٠٢٧ · صفحة ٢٣ (Star food)."""
import json, os, sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'أبو صالح ماركت'
DIR = 'magazines/abu-saleh-market/happy-new-year-offers'
START, END = '2026-12-24', '2027-01-07'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ إلى ٧ يناير ٢٠٢٧'
SRCWEB = 'https://www.wowdeals.me/eg/abu-saleh-market/catalogs/happy-new-year-offers'
FLYER = 'happy-new-year-offers'
SIZENOTE = 'المقاس غير مقروء على الطبعة'

BOX = {
    23: [
        [6.0, 16.5, 21.5, 22.0],    # 1 Startella
        [28.0, 16.5, 21.5, 22.0],   # 2 Chocolate spread
        [50.0, 16.5, 22.0, 22.0],   # 3 Chocolate spread with coconut
        [6.0, 40.0, 40.0, 25.0],    # 4 Strawberry topping
        [47.0, 40.0, 48.0, 25.0],   # 5 Peanut butter
        [13.0, 66.0, 21.0, 22.0],   # 6 Breadcrumbs
        [37.0, 66.0, 12.0, 22.0],   # 7 Rose water
        [77.0, 66.0, 17.0, 22.0],   # 8 Olive oil
    ],
}

# (page, idx, name as printed, price, oldPrice, category)
CARDS = [
    (23, 1, 'Star Startella شوكولاتة', 134.95, 154.95, 'بقالة'),
    (23, 2, 'Star Chocolate Spread', 134.95, 154.95, 'بقالة'),
    (23, 3, 'Star Chocolate Spread جوز هند', 134.95, 154.95, 'بقالة'),
    (23, 4, 'Star Strawberry Topping', 29.95, 36.95, 'بقالة'),
    (23, 5, 'Star Natural Peanut Butter', 77.95, 94.95, 'بقالة'),
    (23, 6, 'Star Golden Breadcrumbs', 17.95, 20.95, 'بقالة'),
    (23, 7, 'Star ماء ورد', 21.95, None, 'بقالة'),
    (23, 8, 'Star زيت زيتون', 69.95, 88.95, 'زيوت وسمن'),
]


def build():
    out = []
    for (page, idx, name, price, old, cat) in CARDS:
        r = OrderedDict()
        r['store'] = STORE
        r['name'] = name
        r['price'] = float(price)
        r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATETEXT
        r['endType'] = 'date'; r['category'] = cat; r['image'] = ''
        r['size'] = ''; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page)
        r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = BOX[page][idx - 1]
        r['pageNo'] = page; r['srcWeb'] = SRCWEB
        r['id'] = 'abu-saleh-ny-p%02d-%02d' % (page, idx)
        r['flyer'] = FLYER; r['namePrinted'] = name
        r['printedDiscount'] = None; r['printedSavings'] = None
        r['sizeNote'] = SIZENOTE; r['packCount'] = None
        r['sizeValue'] = None; r['sizeUnit'] = None; r['unitBasis'] = None
        r['unitType'] = None; r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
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
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['srcBox'])
