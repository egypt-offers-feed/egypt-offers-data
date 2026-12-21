#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كازيون: «فريش كازيون» (Fresh One Day Offer) — ٢١ ديسمبر ٢٠٢٦، صفحتين.

المصدر: https://www.wowdeals.me/eg/kazyon/catalogs/fresh-one-day-offer
كتالوج مختلف عن «عرض اليوم الواحد» (kazyon/one-day-offer) اللي اتسحب قبل كده،
مفيش صف مشترك بينهم. كل الكروت خضار وفاكهة، والبانر على الصفحتين «فريش كازيون».

الكارت المطبوع هو مصدر الحقيقة للاسم والحجم والسعر.
شارتين بس مطبوعين بمبلغ مش بنسبة (سوداني «وفرت 5.00»، تمر القصيم «وفرت 14.00»)
→ printedDiscount فاضي للصفين دول.
"""
import json, os, re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'كازيون'
KEY = 'kazyon/fresh-one-day-offer'
DIR = 'magazines/kazyon/fresh-one-day-offer'
PAGES = 2
START = END = '2026-12-21'
DATE_TEXT = 'العرض ساري يوم الاثنين ٢١ ديسمبر فقط وحتى نفاد الكمية «الكمية محدودة»'
END_TYPE = 'until_stock'
AVAIL = 'حتى نفاد الكمية'
SRC_WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/fresh-one-day-offer'
CAT = 'خضار وفاكهة'

# page, name, price, oldPrice, printedDiscount, size text, sizeValue(g), box[x,y,w,h] %
CARDS = [
    (1, 'بطاطا ١ ك',                 9.95,  14.95,  33, '١ ك',      1000.0, [27, 12, 34, 29]),
    (1, 'برتقال بسرة ١ ك',          19.95,  24.95,  20, '١ ك',      1000.0, [61, 12, 34, 29]),
    (1, 'يوسفي ١ ك',                19.95,  24.95,  20, '١ ك',      1000.0, [ 2, 34, 25, 28]),
    (1, 'شيكارة بصل أحمر ٣ ك',      79.95,  92.95,  14, '٣ ك',      3000.0, [33, 41, 29, 27]),
    (1, 'شيكارة بطاطس ٣ ك',         84.95,  99.95,  15, '٣ ك',      3000.0, [63, 41, 29, 27]),
    (1, 'تفاح أحمر ١ ك',            74.95,  86.95,  14, '١ ك',      1000.0, [ 3, 65, 30, 26]),
    (1, 'تفاح اصفر ١ ك',            69.95,  84.95,  18, '١ ك',      1000.0, [34, 68, 30, 27]),
    (1, 'تفاح سكري ١ ك',            74.95,  86.95,  14, '١ ك',      1000.0, [64, 68, 30, 26]),
    (2, 'كانتالوب ١ ك',             19.95,  25.95,  23, '١ ك',      1000.0, [26, 11, 32, 27]),
    (2, 'مانجو كيت ١ ك',            47.95,  54.95,  13, '١ ك',      1000.0, [60, 11, 34, 27]),
    (2, 'سوداني محمص بقشرة ٥٠٠ جم', 60.95,  65.95,  None, '٥٠٠ جم',  500.0, [ 6, 36, 44, 21]),
    (2, 'تمر الوادي ٧٠٠ جم',        59.95,  68.95,  13, '٧٠٠ جم',   700.0, [57, 43, 35, 21]),
    (2, 'خيار ١ ك',                 27.95,  32.95,  15, '١ ك',      1000.0, [ 7, 57, 43, 19]),
    (2, 'تمر القصيم ١ ك',          159.95, 173.95,  None, '١ ك',      1000.0, [52, 66, 40, 26]),
    (2, 'ليمون ١ ك',                27.95,  33.95,  18, '١ ك',      1000.0, [ 7, 77, 45, 19]),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out, seq = [], {}
    for page, name, price, old, pd, size, sval, box in CARDS:
        seq[page] = seq.get(page, 0) + 1
        row = {
            'id': 'kazyon-fr21-p%02d-%02d' % (page, seq[page]),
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
            'sizeValue': sval,
            'sizeUnit': 'g',
            'unitBasis': 'كجم',
            'unitType': 'وزن',
            'unitPrice': round(price / (sval / 1000.0), 2),
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': box,
            'srcWeb': SRC_WEB,
            'qtyText': '',
            'qtyBasis': 'name',
            'pricePerPiece': price,
            'productKey': pkey(name, size),
            'availabilityNote': AVAIL,
            'branchNote': None,
            'discountCalc': round((old - price) * 100.0 / old, 1),
        }
        if pd is not None:
            row['printedDiscount'] = pd
        out.append(row)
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
