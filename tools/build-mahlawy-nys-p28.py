#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٢٨: «سيل التوفير دومتي» (٣ أعمدة × ٣ صفوف = ٩ كروت).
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
DRK = 'مشروبات'

# شبكة الصفحة: ٣ أعمدة × ٣ صفوف (حدود الكروت على الطبعة)
CX = [1.5, 34.6, 67.8]
CW = [30.3, 30.3, 30.4]
RY = [30.3, 47.4, 65.1, 82.7]
RH = 16.5

AR_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
AR_OUT = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')


def bx(col, row):
    return [CX[col - 1], RY[row - 1], CW[col - 1], RH]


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


# (col, row, name, price, cat, size, note, pack, nounit)
ROWS = [
    (1, 1, 'دومتي ملح خفيف كيلو طبيعي', 314.99, CHZ, '١ كيلو', None, None, False),
    (2, 1, 'دومتي فيتا-براميلي-اسطنبولي كيلو طبيعي', 309.99, CHZ, '١ كيلو', None, None, False),
    (3, 1, 'دومتي ملح خفيف كيلو', 154.99, CHZ, '١ كيلو', None, None, False),
    (1, 2, 'دومتي ملح خفيف ٨٠٠ جم طبيعي', 219.99, CHZ, '٨٠٠ جم', None, None, False),
    (2, 2, 'دومتي عبوات ٤٥٠ جم طبيعي', 124.99, CHZ, '٤٥٠ جم', None, None, False),
    (3, 2, 'دومتي فيتا-براميلي-اسطنبولي كيلو', 154.99, CHZ, '١ كيلو', None, None, False),
    (1, 3, 'دومتي كريمي ٨٠٠ جم', 154.99, CHZ, '٨٠٠ جم', None, None, False),
    (2, 3, 'دومتي صوص ٢٤٠ جم', 64.99, CHZ, '٢٤٠ جم', None, None, False),
    (3, 3, 'دومتي موزاريلا جولد ٨٠٠ جم طبيعي', 149.99, CHZ, '٨٠٠ جم', None, None, False),
    (1, 4, 'دومتي موزاريلا ٨٠٠ جم', 94.99, CHZ, '٨٠٠ جم', None, None, False),
    (2, 4, 'دومتي موزاريلا ٥٠٠ جم', 189.99, CHZ, '٥٠٠ جم', None, None, False),
    (3, 4, 'دومتي موزاريلا كيلو', 319.99, CHZ, '١ كيلو', None, None, False),
]


def build():
    out = []
    for i, (col, row, nm, pr, cat, sz, note, pack, nounit) in enumerate(ROWS, 1):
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
        r['srcPage'] = '%s/p28' % DIR
        r['flyerFile'] = '%s/p28.jpg' % DIR
        r['srcBox'] = bx(col, row)
        r['pageNo'] = 27
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p28-%02d' % i
        r['flyer'] = 'new-year-offers-el-mahlawy-mart-ville'
        r['namePrinted'] = ''
        r['printedDiscount'] = None
        r['printedSavings'] = None
        r['sizeNote'] = note
        r['packCount'] = pack
        sv, su, ub, ut, up = unit_calc(sz, pr)
        r['sizeValue'] = sv
        r['sizeUnit'] = su
        r['unitBasis'] = ub
        r['unitType'] = ut
        r['unitPrice'] = up
        if nounit:
            r['sizeValue'] = None
            r['sizeUnit'] = None
            r['unitBasis'] = None
            r['unitType'] = None
            r['unitPrice'] = None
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
            print(r['id'], r['name'], r['price'], r['size'], r['unitPrice'], r['srcBox'], r['category'])
