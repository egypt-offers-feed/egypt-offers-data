#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٣٦: «ميتكو» (٣+٣+٢ كروت، ١١ صف).
الكتالوج: ٣١ ديسمبر ٢٠٢٦ ← ٦ يناير ٢٠٢٧. البناء إضافي فقط (لا full replacement)."""
import json, os, sys, re
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'الملاوي ستورز'
DIR = 'magazines/el-mahlawy-stores/new-year-offers-el-mahlawy-mart-ville'
URL = 'https://www.wowdeals.me/eg/el-mahlawy-stores/catalogs/new-year-offers-el-mahlawy-mart-ville'
START, END = '2026-12-31', '2027-01-06'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٦ يناير ٢٠٢٧'
CHZ = 'لحوم ودواجن وأسماك'
LB = 'لحوم باردة'
NOSZ = 'الطباعة: وزن — بدون مقاس مطبوع'
DRK = 'مشروبات'

# حدود الكروت على الطبعة (٪ من الصفحة) — الصفحة مش شبكة منتظمة
BOXES = [
    [11.0, 28.5, 22.5, 23.0],
    [37.5, 28.5, 21.5, 23.0],
    [37.5, 28.5, 21.5, 23.0],
    [65.5, 28.5, 21.0, 23.0],
    [65.5, 28.5, 21.0, 23.0],
    [65.5, 28.5, 21.0, 23.0],
    [11.5, 53.5, 24.5, 15.3],
    [39.0, 53.5, 23.5, 15.3],
    [65.5, 53.5, 23.5, 15.3],
    [23.5, 71.3, 26.0, 15.3],
    [55.5, 71.3, 23.5, 15.3],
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
    (1, 'ميتكو سموك بيف قوالب', 354.99, CHZ, '', None, None),
    (2, 'ميتكو لانشون بسطرمة', 234.99, CHZ, '', 'الطبعة: بسطرمة / قطع لحم', None),
    (3, 'ميتكو لانشون قطع لحم', 234.99, CHZ, '', 'الطبعة: بسطرمة / قطع لحم', None),
    (4, 'ميتكو لانشون سادة', 214.99, CHZ, '', 'الطبعة: سادة-زيتون-بهار', None),
    (5, 'ميتكو لانشون زيتون', 214.99, CHZ, '', 'الطبعة: سادة-زيتون-بهار', None),
    (6, 'ميتكو لانشون بهار', 214.99, CHZ, '', 'الطبعة: سادة-زيتون-بهار', None),
    (7, 'ميتكو هوت دوج ١ كجم', 199.99, CHZ, '١ كجم', None, 12),
    (8, 'ميتكو برجر بقري ٨٠٠ جم', 179.99, CHZ, '٨٠٠ جم', None, 16),
    (9, 'ميتكو برجر جامبو ٦٠٠ جم', 144.99, CHZ, '٦٠٠ جم', None, None),
    (10, 'ميتكو سجق شرقي ٩٠٠ جم', 254.99, CHZ, '٩٠٠ جم', None, None),
    (11, 'ميتكو كفتة بقري ٩٠٠ جم', 204.99, CHZ, '٩٠٠ جم', None, None),
]


def build():
    out = []
    for i, (idx, nm, pr, cat, sz, note, pack) in enumerate(ROWS, 1):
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
        r['srcPage'] = '%s/p36' % DIR
        r['flyerFile'] = '%s/p36.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 36
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p36-%02d' % i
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
