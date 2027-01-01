#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٣٠: «لافيل» (١٣ كارت — ٥ سائب بالوزن + ٤ + ٤ عبوات).
الكتالوج: ٣١ ديسمبر ٢٠٢٦ ← ٦ يناير ٢٠٢٧. البناء إضافي فقط (لا full replacement)."""
import json, os, sys, re
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'الملاوي ستورز'
DIR = 'magazines/el-mahlawy-stores/new-year-offers-el-mahlawy-mart-ville'
URL = 'https://www.wowdeals.me/eg/el-mahlawy-stores/catalogs/new-year-offers-el-mahlawy-mart-ville'
START, END = '2026-12-31', '2027-01-06'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٦ يناير ٢٠٢٧'
CHZ = 'ألبان وأجبان'
NOSZ = 'الطباعة: وزن — بدون مقاس مطبوع'
DRK = 'مشروبات'

# حدود الكروت على الطبعة (٪ من الصفحة) — الصفحة مش شبكة منتظمة
BOXES = [
    [1.7, 31.8, 18.4, 18.8],
    [21.2, 31.8, 18.4, 18.8],
    [40.7, 31.8, 18.6, 18.8],
    [60.4, 31.8, 18.4, 18.8],
    [80.0, 31.8, 18.4, 18.8],
    [1.7, 54.3, 37.8, 18.9],
    [40.7, 54.3, 18.6, 18.9],
    [60.4, 54.3, 18.4, 18.9],
    [80.0, 54.3, 18.4, 18.9],
    [1.7, 74.2, 23.3, 18.9],
    [26.2, 74.2, 23.3, 18.9],
    [50.6, 74.2, 23.3, 18.9],
    [75.0, 74.2, 23.3, 18.9],
]

AR_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
AR_OUT = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')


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


# (idx, name, price, cat, size, note)
ROWS = [
    (1, 'لافيل جبنة كيري طبيعي وزن', 244.99, CHZ, None, NOSZ),
    (2, 'لافيل جبنة قريش وزن', 144.99, CHZ, None, NOSZ),
    (3, 'لافيل جبنة فيتا فلفل طبيعي وزن', 239.99, CHZ, None, NOSZ),
    (4, 'لافيل جبنة فيتا سادة وزن', 239.99, CHZ, None, NOSZ),
    (5, 'لافيل جبنة ملح خفيف طبيعي وزن', 239.99, CHZ, None, NOSZ),
    (6, 'لافيل كيري برطمان أنواع ٤٥٠ جم', 154.99, CHZ, '٤٥٠ جم', None),
    (7, 'لافيل موتزاريلا طبيعي ٥٠٠ جم', 249.99, CHZ, '٥٠٠ جم', None),
    (8, 'لافيل جبنة تلاجة ملح خفيف طبيعي ٥٠٠ جم', 119.99, CHZ, '٥٠٠ جم', None),
    (9, 'لافيل جبنة فيتا طبيعي علبة ١ كيلو', 229.99, CHZ, '١ كيلو', None),
    (10, 'لافيل سمنة جاموسي ٩٠٠ جم', 554.99, CHZ, '٩٠٠ جم', None),
    (11, 'لافيل سمنة بقري ٩٠٠ جم', 554.99, CHZ, '٩٠٠ جم', None),
    (12, 'لافيل زبدة جاموسي ٩٠٠ جم', 379.99, CHZ, '٩٠٠ جم', None),
    (13, 'لافيل زبدة بقري ٩٠٠ جم', 379.99, CHZ, '٩٠٠ جم', None),
]


def build():
    out = []
    for i, (idx, nm, pr, cat, sz, note) in enumerate(ROWS, 1):
        r = OrderedDict()
        r['store'] = STORE
        r['name'] = nm
        r['price'] = float(pr)
        r['oldPrice'] = None
        r['startDate'] = START
        r['endDate'] = END
        r['dateText'] = DATE_TEXT
        r['endType'] = 'date'
        r['category'] = cat
        r['image'] = ''
        r['size'] = sz
        r['alsoAt'] = []
        r['srcPage'] = '%s/p30' % DIR
        r['flyerFile'] = '%s/p30.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 30
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p30-%02d' % i
        r['flyer'] = 'new-year-offers-el-mahlawy-mart-ville'
        r['namePrinted'] = ''
        r['printedDiscount'] = None
        r['printedSavings'] = None
        r['sizeNote'] = note
        r['packCount'] = None
        sv, su, ub, ut, up = unit_calc(sz, pr)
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
            print(r['id'], r['name'], r['price'], r['size'], r['unitPrice'], r['srcBox'])
