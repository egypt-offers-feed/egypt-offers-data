#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٣٢: «تشيزا» (٣ أعمدة × ٤ صفوف = ١٢ كارت).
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
    [2.6, 15.5, 29.0, 17.2],
    [32.7, 15.5, 33.3, 17.2],
    [67.0, 15.5, 30.4, 17.2],
    [2.6, 34.0, 29.0, 17.2],
    [32.7, 34.0, 33.3, 17.2],
    [67.0, 34.0, 30.4, 17.2],
    [2.6, 53.4, 29.0, 16.8],
    [32.7, 53.4, 33.3, 16.8],
    [67.0, 53.4, 30.4, 16.8],
    [2.6, 71.9, 29.0, 17.6],
    [32.7, 71.9, 33.3, 17.6],
    [67.0, 71.9, 30.4, 17.6],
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
    (1, 'تشيزا جبن شيدر طعوم الكيلو', 239.99, CHZ, '١ كيلو', None),
    (2, 'تشيزا جبن فلمنك الكيلو', 469.99, CHZ, '١ كيلو', None),
    (3, 'تشيزا جبن أبيض طبيعي ٤٥٠ جرام (فيتا، اسطنبولي، براميلي)', 109.99, CHZ, '٤٥٠ جرام', None),
    (4, 'تشيزا جبن أبيض (فيتا، اسطنبولي، براميلي، دمياطي، دويل كريم)', 104.99, CHZ, None, 'الطباعة: من غير وزن مطبوع'),
    (5, 'تشيزا جبن شرائح طعوم ١٥٠ جرام', 69.99, CHZ, '١٥٠ جرام', None),
    (6, 'تشيزا جبن شيدر مبشور ٣٢٥ جرام', 169.99, CHZ, '٣٢٥ جرام', None),
    (7, 'تشيزا بيتزاريلا مبشور ٢٩٠ جرام', 69.99, CHZ, '٢٩٠ جرام', None),
    (8, 'تشيزا بيتزاريلا مبشور ٩٠٠ جرام', 189.99, CHZ, '٩٠٠ جرام', None),
    (9, 'جبن شيدر مطبوخ (سادة) ١٨٠٠ جرام', 134.99, CHZ, '١٨٠٠ جرام', None),
    (10, 'جبن شيدر مطبوخ (سادة) ٤٠٠ جرام', 39.99, CHZ, '٤٠٠ جرام', None),
    (11, 'جبن شرائح للبرجر ٥٠٠ جرام', 94.99, CHZ, '٥٠٠ جرام', None),
    (12, 'جبن شرائح للبرجر ١ كيلو جرام', 184.99, CHZ, '١ كيلو', None),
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
        r['srcPage'] = '%s/p32' % DIR
        r['flyerFile'] = '%s/p32.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 32
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p32-%02d' % i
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
