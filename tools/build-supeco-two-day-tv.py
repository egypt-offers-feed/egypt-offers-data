#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""سوپيكو — «عرض يخفض» تليفزيونات سامسونج — يوم ١ و٢ يناير ٢٠٢٧ — ٤ صفحات.
كل صفحة منتج واحد: صورة الشاشة + بادج كاش باك + بلوك «قبل الخصم / بعد الخصم» + الاسم تحته.
الصفحة ١ غلاف بس (٣ شاشات من غير سعر) → مفيش صف.
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'سوپيكو'
DIR = 'magazines/supeco-egypt/two-day-tv-cashback-offers'
SRC_WEB = 'https://www.wowdeals.me/eg/supeco-egypt/catalogs/two-day-tv-cashback-offers'
START, END = '2027-01-01', '2027-01-02'
DATE_TEXT = 'يوم ١ و٢ يناير ٢٠٢٧'
CAT = 'إلكترونيات'
FLYER = 'عرض يخفض — يوم ١ و٢ يناير'
# (page, name, size, price, old, cashback, box)
CARDS = [
    (2, 'تليفزيون سامسونج 50 بوصة Mini LED Full HD Smart M60H', '٥٠ بوصة', 18499, 25999, 1000,
     [7.0, 22.0, 86.0, 74.0]),
    (3, 'تليفزيون سامسونج 75 بوصة Crystal UHD 4K Smart U8000H', '٧٥ بوصة', 35999, 42999, 1500,
     [7.0, 22.0, 86.0, 74.0]),
    (4, 'تليفزيون سامسونج 65 بوصة RGB Mini LED 4K Smart M70H', '٦٥ بوصة', 26999, 37999, 1500,
     [7.0, 22.0, 86.0, 74.0]),
]


def build():
    out = []
    for i, (page, name, size, price, old, cash, box) in enumerate(CARDS, 1):
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old)
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = CAT; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = box; r['pageNo'] = page; r['srcWeb'] = SRC_WEB
        r['id'] = 'supeco-2dtv-p%02d-01' % page
        r['flyer'] = FLYER; r['namePrinted'] = ''
        r['printedDiscount'] = None; r['printedSavings'] = None
        r['sizeNote'] = None; r['packCount'] = None
        r['sizeValue'] = None; r['sizeUnit'] = None; r['unitBasis'] = None
        r['unitType'] = None; r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1)
        r['promoNote'] = 'كاش باك %d جنيه مطبوع على الكارت' % cash
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('supeco-2dtv-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['discountCalc'])
