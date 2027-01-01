#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٤٤: «الغيث» أرز ودقيق (٩ صفوف).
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
PTA = 'مكرونة وأرز ودقيق'

# حدود الكروت على الطبعة (٪ من الصفحة) — الصفحة مش شبكة منتظمة
BOXES = [
    [1.0, 30.5, 32.1, 21.5],
    [33.2, 30.5, 32.0, 21.5],
    [65.4, 30.5, 34.4, 21.5],
    [1.0, 52.2, 32.1, 21.4],
    [33.2, 52.2, 32.0, 21.4],
    [65.4, 52.2, 34.4, 21.4],
    [1.0, 74.0, 32.1, 21.4],
    [33.2, 74.0, 32.0, 21.4],
    [65.4, 74.0, 34.4, 21.4],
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
    (1, 'الغيث أرز ميسر كريمة ٥ كجم', 169.99, PTA, '٥ كجم', 'الطبعة: ٥ كجم', None),
    (2, 'الغيث أرز ميسر كريمة ١ كجم', 34.99, PTA, '١ كجم', 'الطبعة: ١ كجم', None),
    (3, 'الغيث دقيق ميسر كريمة ١ كجم', 29.99, PTA, '١ كجم', 'الطبعة: ١ كجم', None),
    (4, 'الغيث أرز التكية ٥ كجم', 139.99, PTA, '٥ كجم', 'الطبعة: 5kg', None),
    (5, 'الغيث أرز التكية ١ كجم', 31.99, PTA, '١ كجم', 'الطبعة: 1kg', None),
    (6, 'الغيث دقيق التكية حبة كاملة ١ كجم', 34.99, PTA, '١ كجم', 'الطبعة: 1KG', None),
    (7, 'الغيث أرز على قد الايد ٥ كجم', 139.99, PTA, '٥ كجم', 'الطبعة: ٥ كجم', None),
    (8, 'الغيث أرز على قد الايد ١ كجم', 29.99, PTA, '١ كجم', 'الطبعة: ١ كجم', None),
    (9, 'الغيث أرز الجنوب ٩٠٠ جرام', 29.99, PTA, '٩٠٠ جرام', 'الطبعة: 900 جرام', None),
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
        r['srcPage'] = '%s/p44' % DIR
        r['flyerFile'] = '%s/p44.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 44
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p44-%02d' % i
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
