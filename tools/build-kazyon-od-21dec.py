#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كازيون: «عرض اليوم الواحد» — ٢١ ديسمبر ٢٠٢٦، ٣ صفحات.

المصدر: كتالوج wowdeals (‏3 pages، ساري ٢١ ديسمبر فقط).
كل صفحة = كارت منتج واحد كامل (بانر «عرض اليوم الواحد» + شارة السعر + المنتج + الاسم المطبوع).
ص١: شارة «اوفر سعر» بس، مفيش سعر قديم مطبوع → oldPrice = None وprintedDiscount = None.
ص٢: شارة «وفرت 4.00» مبلغ مش نسبة (76.50 − 72.50 = 4.00) → printedDiscount = None.
ص٣: شارة «-21%» + «وفرت 21.00» (99.95 − 78.95 = 21.00؛ النسبة 21.0٪ توافق المطبوع) → printedDiscount = 21.
فوتر كل صفحة: «العرض ساري يوم الاثنين ٢١ ديسمبر فقط وحتى نفاد الكمية "الكمية محدودة"».

ملحوظة: السكريبت القديم build-kazyon-od-20dec.py بتاع ٢٠ ديسمبر ومش بيتشغّل على الكتالوج ده.
"""
import json, os, re, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'كازيون'
KEY = 'kazyon/one-day-offer-21-december'
DIR = 'magazines/kazyon/one-day-offer-21-december'
PAGES = 3
START = END = '2026-12-21'
DATE_TEXT = 'العرض ساري يوم الاثنين ٢١ ديسمبر فقط وحتى نفاد الكمية «الكمية محدودة»'
END_TYPE = 'until_stock'
AVAIL = 'حتى نفاد الكمية'
SRC_WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/one-day-offer'
BOX = [3.0, 1.0, 95.0, 85.5]

# page, printed name, price, old, size text, size value, unit, category, printed discount
CARDS = [
    (1, 'حواء مكرونة قوالب أنواع مختلفة ٤٠٠ جم', 15.50, None, '٤٠٠ جم', 400.0, 'g', 'مكرونة وأرز ودقيق', None),
    (2, 'المراعي حليب كامل الدسم ١٫٥ لتر', 72.50, 76.50, '١٫٥ لتر', 1500.0, 'ml', 'ألبان وأجبان', None),
    (3, 'وابت فليكسي مناديل ٥٠٠ × ٣ ق', 78.95, 99.95, '٥٠٠ × ٣ ق', 1500.0, 'pcs', 'مناديل وورقيات', 21),
]
UNIT = {'g': ('جرام', 'وزن'), 'ml': ('مل', 'حجم'), 'pcs': ('قطعة', 'عدد')}
PACK = {3: 3}


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, price, old, size, sval, unit, cat, pd in CARDS:
        row = {
            'id': 'kazyon-od21-p%02d-01' % page,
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
            'unitBasis': UNIT[unit][0],
            'unitType': UNIT[unit][1],
            'unitPrice': round(price / sval * 1000, 2) if unit != 'pcs' else round(price / sval, 2),
            'packCount': PACK.get(page),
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
        offers = [o for o in offers if not str(o.get('id', '')).startswith('kazyon-od21-')]
        offers.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))

        ip = os.path.join(HERE, 'magazines', 'index.json')
        with open(ip, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=OrderedDict)
        idx[KEY] = OrderedDict([
            ('dir', DIR), ('pages', PAGES), ('start', START), ('end', END),
            ('srcWeb', SRC_WEB), ('store', STORE),
        ])
        with open(ip, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
