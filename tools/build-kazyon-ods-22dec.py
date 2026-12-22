#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كازيون: «one-day-savings» — ٢٣ ديسمبر ٢٠٢٦ فقط، ٤ صفحات.

المصدر: https://www.wowdeals.me/eg/kazyon/catalogs/one-day-savings
الصفحة: Start 23 Dec 2026 / End 23 Dec 2026 / Pages 4 / Added On 22 Dec 2026،
«One-day savings on milk, baby diapers and laundry detergent. Offers are valid
while stocks last, with limited quantities.»
فوتر كل صفحة: «العرض ساري يوم الأربعاء ٢٣ ديسمبر فقط وحتى نفاد الكمية "الكمية محدودة"».

كل صفحة = كارت منتج واحد كامل (بانر + شارة السعر + المنتج + الاسم المطبوع).
الشارات: نسبة + «وفرت N» (جنيه) — النسبة تطابق الحساب في الأربعة.
ص٢ حفاضات مقاسين (٤-٥ بعدد ٥٠-٥٨ ق) → مفيش sizeValue، متعدد الخيارات.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'كازيون'
KEY = 'kazyon/one-day-savings'
DIR = 'magazines/' + KEY
PAGES = 4
START = END = '2026-12-23'
DATE_TEXT = 'العرض ساري يوم الأربعاء ٢٣ ديسمبر فقط وحتى نفاد الكمية «الكمية محدودة»'
END_TYPE = 'until_stock'
AVAIL = 'حتى نفاد الكمية'
SRC_WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/one-day-savings'
BOX = [3.0, 1.0, 95.0, 85.5]

# page, name, size, sizeValue, unit, category, price, old, printed%, printedSave
CARDS = [
    (1, 'بيشاير لبن كامل الدسم ١ لتر', '١ لتر', 1000.0, 'ml', 'ألبان وأجبان',
     41.95, 49.95, 16, 8.00),
    (2, 'بيبى جوي حفاضات أطفال كيلوت مقاس ٤-٥ (٥٠-٥٨ ق)', 'مقاس ٤-٥ ٥٠-٥٨ ق', None, '',
     'حاجات الأطفال', 339.95, 389.95, 13, 50.00),
    (3, 'أوكسي جل أنواع مختلفة ٢٫٥ لتر', '٢٫٥ لتر', 2500.0, 'ml', 'منظفات',
     184.95, 219.95, 16, 35.00),
    (4, 'بيبى جوي حفاضات أطفال كيلوت مقاس ٦ (٤٦ ق)', 'مقاس ٦ ٤٦ ق', 46.0, 'pcs',
     'حاجات الأطفال', 349.95, 414.95, 16, 65.00),
]
UNIT = {'g': ('كجم', 'وزن'), 'ml': ('لتر', 'حجم'), 'pcs': ('قطعة', 'عدد')}


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, size, sv, su, cat, price, old, pct, save in CARDS:
        ub, ut = UNIT.get(su, ('', ''))
        up = None
        if sv:
            up = round(price * 1000.0 / sv, 2) if su in ('g', 'ml') else round(price / sv, 2)
        out.append({
            'id': 'kazyon-ods-p%02d' % page,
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
            'sizeValue': sv,
            'sizeUnit': su,
            'unitBasis': ub,
            'unitType': ut,
            'unitPrice': up,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (KEY, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': list(BOX),
            'srcWeb': SRC_WEB,
            'printedDiscount': pct,
            'printedSavings': save,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': AVAIL,
            'productKey': pkey(name, size),
        })
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('CLASH', clash)
            sys.exit(1)
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print('%-14s %-46s %8s %8s sv=%-6s up=%-7s %s' %
                  (r['id'], r['name'][:44], r['price'], r['oldPrice'],
                   r['sizeValue'], r['unitPrice'], r['category']))
