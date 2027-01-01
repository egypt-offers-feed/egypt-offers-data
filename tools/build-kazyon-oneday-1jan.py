#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كازيون: «عرض اليوم الواحد» — ١ يناير ٢٠٢٧، ٣ صفحات.

المصدر: كتالوج wowdeals `kazyon/one-day-offers-1` (٣ صفحات، ١٢٠٠×١٦٠٠).
كل صفحة = كارت منتج واحد (بانر «عرض اليوم الواحد» + شارة السعر + المنتج + الاسم المطبوع).
فوتر كل صفحة: «العرض ساري يوم الجمعة ١ يناير فقط وحتى نفاد الكمية "الكمية محدودة"».

ص١: برسيل (٢٫٧ لتر + ٨٨٠ مل) — شارة «-13%» + «وفرت 50.00»؛ 399.95 − 349.95 = 50.00 والنسبة 12.5٪ → المطبوع 13 يوافق بفرق نص نقطة.
ص٢: ريدبول أنواع مختلفة ٢٥٠ مل — «وفرت 5.05» مبلغ مش نسبة → printedDiscount = None.
     «أنواع مختلفة» = بدائل → مفيش سعر وحدة.
ص٣: لحمة بقري مكعبات أو مفروم ٩٠٠ جم — «وفرت 25.00» → printedDiscount = None.
"""
import json, os, re, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'كازيون'
KEY = 'kazyon/one-day-offers-1'
DIR = 'magazines/kazyon/one-day-offers-1'
PAGES = 3
START = END = '2027-01-01'
DATE_TEXT = 'العرض ساري يوم الجمعة ١ يناير فقط وحتى نفاد الكمية «الكمية محدودة»'
END_TYPE = 'until_stock'
AVAIL = 'حتى نفاد الكمية'
SRC_WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/one-day-offers-1'
BOX = [3.0, 1.0, 95.0, 85.5]

# page, printed name, price, old, size text, size value, unit, category, printed discount
CARDS = [
    (1, 'برسيل جل لافندر ٢٫٧ لتر + جل أسود ٨٨٠ مل', 349.95, 399.95, '٢٫٧ لتر + ٨٨٠ مل', None, 'ml', 'منظفات', 13),
    (2, 'ريدبول مشروب طاقة أنواع مختلفة ٢٥٠ مل', 54.95, 60.00, '٢٥٠ مل', 250.0, 'ml', 'مشروبات', None),
    (3, 'لحمة بقري مجمدة مكعبات أو مفروم ٩٠٠ جم', 294.95, 319.95, '٩٠٠ جم', 900.0, 'g', 'لحوم ودواجن وأسماك', None),
]
UNIT = {'g': ('كجم', 'وزن'), 'ml': ('لتر', 'حجم'), 'pcs': ('قطعة', 'عدد')}


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, price, old, size, sval, unit, cat, pd in CARDS:
        unit_price = None
        if sval:
            unit_price = round(price / sval * 1000, 2) if unit != 'pcs' else round(price / sval, 2)
        row = {
            'id': 'kazyon-od1jan-p%02d-01' % page,
            'store': STORE,
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': END_TYPE,
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': sval,
            'sizeUnit': unit,
            'unitBasis': UNIT[unit][0] if sval else '',
            'unitType': UNIT[unit][1] if sval else '',
            'unitPrice': unit_price,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': list(BOX),
            'srcWeb': SRC_WEB,
            'qtyText': '',
            'qtyBasis': 'name',
            'pricePerPiece': price,
            'productKey': pkey(name, size),
            'availabilityNote': AVAIL,
            'branchNote': None,
            'printedDiscount': pd,
            'discountCalc': (round((old - price) * 100.0 / old, 1) if old else None),
        }
        out.append(row)
    return out


def main():
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json')
        offers = json.load(open(p, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('kazyon-od1jan-')]
        offers.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))

        ip = os.path.join(HERE, 'magazines', 'index.json')
        with open(ip, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=OrderedDict)
        idx[KEY] = OrderedDict([
            ('dir', DIR), ('pages', PAGES), ('start', START), ('end', END),
            ('srcWeb', SRC_WEB), ('store', STORE), ('title', 'عروض اليوم الواحد'),
            ('cover', 'p01.jpg'),
        ])
        with open(ip, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
