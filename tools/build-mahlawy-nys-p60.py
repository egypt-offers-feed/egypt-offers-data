#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٦٠: باهي (Bahi) منظفات — ٦ كروت، كلها باقات (كيلو + جم).
الكتالوج: ٣١ ديسمبر ٢٠٢٦ ← ٦ يناير ٢٠٢٧. البناء إضافي فقط (لا full replacement).
"""
import json, os, sys, re
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'الملاوي ستورز'
DIR = 'magazines/el-mahlawy-stores/new-year-offers-el-mahlawy-mart-ville'
URL = 'https://www.wowdeals.me/eg/el-mahlawy-stores/catalogs/new-year-offers-el-mahlawy-mart-ville'
START, END = '2026-12-31', '2027-01-06'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٦ يناير ٢٠٢٧'
CLN = 'المنظفات'

BOXES = [
    [4.0, 50.0, 27.0, 15.0],    # 1 8kg+1kg
    [38.0, 50.0, 27.5, 15.0],   # 2 4kg+500g
    [70.5, 50.0, 27.5, 15.0],   # 3 2.5kg+300g
    [4.0, 75.0, 27.0, 15.0],    # 4 2kg+300g
    [38.0, 75.0, 27.5, 15.0],   # 5 1.5kg+200g
    [70.5, 75.0, 27.5, 15.0],   # 6 1kg+115g
]

ROWS = [
    (1, 'باهي أوتوماتيك ٨ كيلو + ١ كيلو', 436.99, '٩ كجم',
     'الطباعة: «باهي أوتوماتيك ٨ كيلو + ١ كيلو» → المقاس الإجمالي ٩ كجم، عبوتين → packCount ٢ بدون سعر وحدة', 2),
    (2, 'باهي أوتوماتيك ٤ كيلو + ٥٠٠ جم', 239.99, '٤٫٥ كجم',
     'الطباعة: «باهي أوتوماتيك ٤ كيلو + ٥٠٠ جم» → المقاس الإجمالي ٤٫٥ كجم، عبوتين → packCount ٢ بدون سعر وحدة', 2),
    (3, 'باهي أوتوماتيك ٢٫٥ كيلو + ٣٠٠ جم', 154.99, '٢٫٨ كجم',
     'الطباعة: «باهي أوتوماتيك ٢٫٥ كيلو + ٣٠٠ جم» → المقاس الإجمالي ٢٫٨ كجم، عبوتين → packCount ٢ بدون سعر وحدة', 2),
    (4, 'باهي مسحوق يدوي ٢ كيلو + ٣٠٠ جم', 139.99, '٢٫٣ كجم',
     'الطباعة: «باهي مسحوق يدوي ٢ كيلو + ٣٠٠ جم» → المقاس الإجمالي ٢٫٣ كجم، عبوتين → packCount ٢ بدون سعر وحدة', 2),
    (5, 'باهي مسحوق يدوي ١٫٥ كيلو + ٢٠٠ جم', 106.99, '١٫٧ كجم',
     'الطباعة: «باهي مسحوق يدوي ١٫٥ كيلو + ٢٠٠ جم» → المقاس الإجمالي ١٫٧ كجم، عبوتين → packCount ٢ بدون سعر وحدة', 2),
    (6, 'باهي مسحوق يدوي ١ كيلو + ١١٥ جم', 71.99, '١٫١١٥ كجم',
     'الطباعة: «باهي مسحوق يدوي ١ كيلو + ١١٥ جم» → المقاس الإجمالي ١٫١١٥ كجم، عبوتين → packCount ٢ بدون سعر وحدة', 2),
]


AR_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')


def unit_calc(size, price):
    if not size:
        return None, None, None, None, None
    t = size.translate(AR_DIGITS).replace('٫', '.').strip()
    m = re.match(r'^([0-9.]+)\s*(كجم|كيلو|جرام|جم|لتر|مل)$', t)
    if not m:
        return None, None, None, None, None
    v = float(m.group(1)); u = m.group(2)
    if u in ('كجم', 'كيلو'):
        val, su, basis, ut = v, 'kg', 'كجم', 'وزن'
    elif u in ('جم', 'جرام'):
        val, su, basis, ut = v, 'g', 'كجم', 'وزن'
    elif u == 'لتر':
        val, su, basis, ut = v, 'l', 'لتر', 'حجم'
    else:
        val, su, basis, ut = v, 'ml', 'لتر', 'حجم'
    base = val / 1000.0 if su in ('g', 'ml') else val
    return v, su, basis, ut, round(price / base, 2)


def build():
    out = []
    for i, (idx, nm, pr, sz, note, pack) in enumerate(ROWS, 1):
        r = OrderedDict()
        r['store'] = STORE
        r['name'] = nm
        r['price'] = float(pr)
        r['oldPrice'] = None
        r['startDate'] = START
        r['endDate'] = END
        r['dateText'] = DATE_TEXT
        r['endType'] = 'date'
        r['category'] = CLN
        r['image'] = ''
        r['size'] = sz
        r['alsoAt'] = []
        r['srcPage'] = '%s/p60' % DIR
        r['flyerFile'] = '%s/p60.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 60
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p60-%02d' % i
        r['flyer'] = 'new-year-offers-el-mahlawy-mart-ville'
        r['namePrinted'] = ''
        r['printedDiscount'] = None
        r['printedSavings'] = None
        r['sizeNote'] = note
        r['packCount'] = pack
        sv, su, ub, ut, up = unit_calc(sz, pr)
        if pack:
            up = None
            ub = None
            ut = None
        r['sizeValue'] = sv
        r['sizeUnit'] = su
        r['unitBasis'] = ub
        r['unitType'] = ut
        r['unitPrice'] = up
        r['discountCalc'] = None
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    p = os.path.join(HERE, 'offers.json')
    if '--apply' in sys.argv:
        data = json.load(open(p, encoding='utf-8'))
        offers = data['offers'] if isinstance(data, dict) else data
        have = {str(o.get('id', '')) for o in offers}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            sys.exit('refused: ids already present %s' % clash)
        offers.extend(rows)
        if isinstance(data, dict):
            data['offers'] = offers
            payload = data
        else:
            payload = offers
        open(p, 'w', encoding='utf-8').write(json.dumps(payload, ensure_ascii=False, separators=(',', ':')))
        print('appended', len(rows), 'total', len(offers))
    else:
        print('rows', len(rows))
        for r in rows:
            print(r['id'], r['name'], r['price'], r['size'], r['unitPrice'], r['packCount'], r['srcBox'])
