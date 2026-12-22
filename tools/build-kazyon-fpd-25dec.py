#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كازيون: «فريش كازيون» (Fresh Produce Dates Deals) — ٢٣ إلى ٢٥ ديسمبر ٢٠٢٦، صفحتين.

المصدر: https://www.wowdeals.me/eg/kazyon/catalogs/fresh-produce-dates-deals
الفوتر على الصفحتين: «العرض ساري من يوم الأربعاء ٢٣ ديسمبر حتى يوم الجمعة ٢٥ ديسمبر
وحتى نفاد الكمية (الكمية محدودة)».

كل الكروت خضار وفاكهة. الكارت المطبوع هو مصدر الحقيقة.
شارتين مطبوعين بمبلغ مش بنسبة (سوداني «وفرت 5.00»، تمر القصيم «وفرت 14.00»)
→ printedDiscount فاضي للصفين دول، والمبلغ في printedSavings.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'كازيون'
KEY = 'kazyon/fresh-produce-dates-deals'
DIR = 'magazines/kazyon/fresh-produce-dates-deals'
PAGES = 2
START = '2026-12-23'
END = '2026-12-25'
DATE_TEXT = 'العرض ساري من الأربعاء ٢٣ ديسمبر حتى الجمعة ٢٥ ديسمبر ٢٠٢٦'
END_TYPE = 'date'
AVAIL = 'حتى نفاد الكمية (الكمية محدودة)'
SRC_WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/fresh-produce-dates-deals'
CAT = 'خضار وفاكهة'

# page, name, price, oldPrice, printedDiscount %, printedSavings, size text, sizeValue(g), box[x,y,w,h] %
CARDS = [
    (1, 'بطاطا ١ ك',                 9.95,  14.95, 33, 5.00,  '١ ك',      1000.0, [27, 12, 34, 29]),
    (1, 'برتقال بسرة ١ ك',          19.95,  24.95, 20, 5.00,  '١ ك',      1000.0, [61, 12, 34, 29]),
    (1, 'يوسفي ١ ك',                19.95,  24.95, 20, 5.00,  '١ ك',      1000.0, [ 2, 34, 25, 28]),
    (1, 'شيكارة بصل أحمر ٣ ك',      79.95,  92.95, 14, 13.00, '٣ ك',      3000.0, [33, 41, 29, 27]),
    (1, 'شيكارة بطاطس ٣ ك',         72.95,  89.95, 19, 17.00, '٣ ك',      3000.0, [63, 41, 29, 27]),
    (1, 'تفاح أحمر ١ ك',            59.95,  86.95, 31, 27.00, '١ ك',      1000.0, [ 3, 65, 30, 26]),
    (1, 'تفاح اصفر ١ ك',            59.95,  84.95, 29, 25.00, '١ ك',      1000.0, [34, 68, 30, 27]),
    (1, 'تفاح سكري ١ ك',            59.95,  86.95, 31, 27.00, '١ ك',      1000.0, [64, 68, 30, 26]),
    (2, 'كانتالوب ١ ك',             19.95,  25.95, 23, 6.00,  '١ ك',      1000.0, [26, 11, 32, 27]),
    (2, 'مانجو كيت ١ ك',            47.95,  54.95, 13, 7.00,  '١ ك',      1000.0, [60, 11, 34, 27]),
    (2, 'سوداني محمص بقشرة ٥٠٠ جم', 60.95,  65.95, None, 5.00, '٥٠٠ جم',  500.0, [ 6, 36, 44, 21]),
    (2, 'تمر الوادي ٧٠٠ جم',        59.95,  68.95, 13, 9.00,  '٧٠٠ جم',   700.0, [57, 43, 35, 21]),
    (2, 'خيار ١ ك',                 27.95,  32.95, 15, 5.00,  '١ ك',      1000.0, [ 7, 57, 43, 19]),
    (2, 'تمر القصيم ١ ك',          159.95, 173.95, None, 14.00, '١ ك',    1000.0, [52, 66, 40, 26]),
    (2, 'ليمون ١ ك',                27.95,  33.95, 18, 6.00,  '١ ك',      1000.0, [ 7, 77, 45, 19]),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out, seq = [], {}
    for page, name, price, old, pd, ps, size, sval, box in CARDS:
        seq[page] = seq.get(page, 0) + 1
        out.append({
            'id': 'kazyon-fpd-p%02d-%02d' % (page, seq[page]),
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
            'printedDiscount': pd,
            'printedSavings': ps,
            'discountCalc': round((old - price) * 100.0 / old, 1),
        })
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        print('already on main:', len(rows) - len(new), 'new:', len(new))
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print('%-18s p%-2s %-30s %8s %8s sv=%-7s up=%-8s pd=%s ps=%s' %
                  (r['id'], r['pageNo'], r['name'][:28], r['price'], r['oldPrice'],
                   r['sizeValue'], r['unitPrice'], r['printedDiscount'], r['printedSavings']))
