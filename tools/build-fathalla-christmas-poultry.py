#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""فتح الله ماركت — عروض الكريسماس للدواجن — ٣١ ديسمبر ٢٠٢٦ ← ٨ يناير ٢٠٢٧ — ٦ صفحات.

كل صفحة كارت واحد: صورة المنتج + السعر الجديد (أحمر) + السعر القديم مشطوب + اسم المنتج.
ص١–ص٤ السعر «سعر الكيلو» مطبوع → الحجم ١ كجم وسعر الوحدة = السعر المطبوع.
ص٥–ص٦ السعر «سعر القطعتين» (سمان) → مفيش وزن مطبوع، فالحجم فاضي و packCount=2 وبلا سعر وحدة.
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'فتح الله ماركت'
SLUG = 'fathalla-market/christmas-poultry-offers'
DIR = 'magazines/' + SLUG
URL = 'https://www.wowdeals.me/eg/fathalla-market/catalogs/christmas-poultry-offers'
START, END = '2026-12-31', '2027-01-08'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٨ يناير ٢٠٢٧'
CAT = 'لحوم ودواجن وأسماك'

# page: (name, price, oldPrice, size, packCount)
P = {
 1: ('رومي كامل ١ كجم', 265.0, 282.0, '١ كجم', None),
 2: ('وراك رومي ١ كجم', 199.0, 220.0, '١ كجم', None),
 3: ('صدور رومي فريش ١ كجم', 580.0, 630.0, '١ كجم', None),
 4: ('بط العابد ١ كجم', 135.0, 145.0, '١ كجم', None),
 5: ('سمان العابد (٢ قطعة)', 115.0, 125.0, '', 2),
 6: ('سمان بيت السعد (٢ قطعة)', 115.0, 125.0, '', 2),
}

BOX = [4.0, 8.0, 92.0, 88.0]   # srcBox بالنسب المئوية [x, y, w, h] — كارت الصفحة كله


def build():
    out = []
    for page in sorted(P):
        name, price, old, size, pack = P[page]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = price; r['oldPrice'] = old
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = CAT; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = list(BOX); r['pageNo'] = page; r['srcWeb'] = URL
        r['id'] = 'fathalla-xmas-poultry-p%02d' % page
        r['flyer'] = 'christmas-poultry-offers'
        r['namePrinted'] = ''
        r['printedDiscount'] = None
        r['packCount'] = pack; r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        if size == '١ كجم':
            r['unitPrice'] = price; r['unitBasis'] = 'كجم'; r['unitType'] = 'وزن'
            r['sizeUnit'] = 'g'; r['sizeValue'] = 1000.0
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('fathalla-xmas-poultry-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
