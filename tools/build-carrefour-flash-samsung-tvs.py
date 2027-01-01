#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كارفور: «فلاش سيل سامسونج — عيد ميلاد كارفور ٢٤ سنة» (anniversary-flash-sale-samsung-tvs)
٤ صفحات، ١–٢ يناير ٢٠٢٧. المصدر: wowdeals. الكارت المطبوع هو مصدر الحقيقة."""
import json, os, sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'كارفور'
DIR = 'magazines/carrefour/anniversary-flash-sale-samsung-tvs'
SRC_WEB = 'https://www.wowdeals.me/eg/carrefour/catalogs/anniversary-flash-sale-samsung-tvs'
START = '2027-01-01'
END = '2027-01-02'
DATE_TEXT = 'من ١ إلى ٢ يناير ٢٠٢٧ (عروض عيد ميلاد كارفور ٢٤ سنة)'
CAT = 'إلكترونيات'

# page, name, namePrinted, size(inch), price, old, printedDiscount, note
ROWS = [
    (2, 'تليفزيون سامسونج 50 بوصة LED Smart Mini LED M60H', 'LED TV 50" M60H', 50, 18499, 25999, 28,
     'الطباعة: 3 HDMI · 2 USB · Full HD · Built in Receiver · Smart · Mini LED — سعر خاص لعملاء مشتريات 17,499 جنيه'),
    (3, 'تليفزيون سامسونج 65 بوصة MINI LED Smart M70H', 'MINI LED TV 65" M70H', 65, 26999, 53999, 50,
     'الطباعة: 3 HDMI · USB · RGB · 4K ULTRA HD · Built in Receiver · Smart · Mini LED — سعر خاص لعملاء مشتريات 25,499 جنيه'),
    (4, 'تليفزيون سامسونج 75 بوصة LED Crystal UHD Smart U8000H', 'LED TV 75" U8000H', 75, 35999, 50999, 29,
     'الطباعة: 3 HDMI · USB · 4K ULTRA HD · Built in Receiver · Smart · Crystal UHD — سعر خاص لعملاء مشتريات 34,499 جنيه'),
]

def build():
    out = []
    for (page, name, printed, inch, price, old, badge, note) in ROWS:
        r = OrderedDict()
        r['store'] = STORE
        r['name'] = name
        r['price'] = float(price)
        r['oldPrice'] = float(old) if old else None
        r['startDate'] = START
        r['endDate'] = END
        r['dateText'] = DATE_TEXT
        r['endType'] = 'date'
        r['category'] = CAT
        r['image'] = ''
        r['size'] = '%d بوصة' % inch
        r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page)
        r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = [3.0, 12.0, 94.0, 80.0]
        r['pageNo'] = page
        r['srcWeb'] = SRC_WEB
        r['id'] = 'carrefour-flash-tv-p%02d' % page
        r['flyer'] = 'carrefour-anniversary-flash-sale-samsung-tvs'
        r['namePrinted'] = printed
        r['printedDiscount'] = badge
        r['packCount'] = None
        r['sizeNote'] = note
        r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        out.append(r)
    return out

def main():
    apply = '--apply' in sys.argv
    rows = build()
    path = os.path.join(ROOT, 'offers.json')
    data = json.load(open(path, encoding='utf-8'))
    ids = set(r['id'] for r in rows)
    before = len(data)
    data = [o for o in data if o.get('id') not in ids]
    data.extend(rows)
    print('rows %d -> %d (catalogue %d)' % (before, len(data), len(rows)))
    if apply:
        json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('applied')

if __name__ == '__main__':
    main()
