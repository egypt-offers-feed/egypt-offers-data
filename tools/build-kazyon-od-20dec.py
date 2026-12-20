#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كازيون: «عرض اليوم الواحد» — ٢٠ ديسمبر ٢٠٢٦، ٣ صفحات.

المصدر: كتالوج wowdeals (Start 20 Dec 2026 / End 20 Dec 2026 / 3 pages / 3 branches / Last Day).
كل صفحة = كارت منتج واحد كامل (بانر «عرض اليوم الواحد» + شارة السعر + المنتج + الاسم المطبوع).
مفيش سعر قديم مطبوع على ص١ (شارة «اوفر سعر» بس)، فـoldPrice = None وprintedDiscount = None.
ص٢: شارة «وفرت 6.00» مبلغ (97.95 − 91.95 = 6.00) — من غير نسبة مطبوعة.
ص٣: شارة «-14%» + «وفرت 71.00» (519.95 − 448.95 = 71.00؛ 13.66% مقابل 14% مطبوعة = داخل ±4).
فوتر كل صفحة: «العرض ساري يوم الأحد ٢٠ ديسمبر فقط وحتى نفاد الكمية "الكمية محدودة"».
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'كازيون'
DIR = 'magazines/kazyon/one-day-offer-20-december'
START = END = '2026-12-20'
DATE_TEXT = 'العرض ساري يوم الأحد ٢٠ ديسمبر فقط وحتى نفاد الكمية «الكمية محدودة»'
END_TYPE = 'until_stock'
AVAIL = 'حتى نفاد الكمية'
SRC_WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/one-day-offer-20-december'
BOX = [3.0, 1.0, 95.0, 85.5]

# page, printed name, price, old, size text, size value, unit, category, printed discount
CARDS = [
    (1, 'صن شاين تونة مفتتة ١٨٥ جم', 41.95, None, '١٨٥ جم', 185.0, 'g', 'معلبات وعطارة', None),
    (2, 'الممتاز أو هديه زيت خليط ا ك', 91.95, 97.95, '١ ك', 1000.0, 'g', 'بقالة', None),
    (3, 'أوكسي مسحوق أوتوماتيك أنواع مختلفة ٨ ك', 448.95, 519.95, '٨ ك', 8000.0, 'g', 'منظفات المنزل', 14),
]
UNIT = {'g': ('جرام', 'وزن'), 'ml': ('مل', 'حجم'), 'pcs': ('عدد', 'عدد')}


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, price, old, size, sval, unit, cat, pd in CARDS:
        row = {
            'id': 'kazyon-od20-p%02d-01' % page,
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
            'unitPrice': round(price / sval * 1000, 2),
            'packCount': None,
            'alsoAt': [],
            'srcPage': 'kazyon/one-day-offer-20-december/p%02d' % page,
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
        offers = [o for o in offers if not str(o.get('id', '')).startswith('kazyon-od20-')]
        offers.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        ip = os.path.join(HERE, 'magazines', 'index.json')
        raw = open(ip, encoding='utf-8').read()
        key = 'kazyon/one-day-offer-20-december'
        if key not in raw:
            entry = (' "%s": {\n'
                     '  "dir": "%s",\n  "pages": 3,\n  "cover": "p01.jpg",\n'
                     '  "start": "2026-12-20",\n  "end": "2026-12-20",\n'
                     '  "srcWeb": "%s",\n  "store": "كازيون"\n },\n') % (key, DIR, SRC_WEB)
            i = raw.index('{') + 1
            new = raw[:i] + '\n' + entry + raw[i:].lstrip('\n')
            json.loads(new)
            open(ip, 'w', encoding='utf-8').write(new)
        print('applied rows %d total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
