#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٣٥: «دايم» (٥ أعمدة × ٤ صفوف = ٢٠ كارت → ٢٤ صف).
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
    [5.5, 31.6, 16.6, 14.0],
    [23.2, 31.6, 16.6, 14.0],
    [23.2, 31.6, 16.6, 14.0],
    [41.6, 31.6, 16.6, 14.0],
    [60.0, 31.6, 16.6, 14.0],
    [78.4, 31.6, 17.3, 14.0],
    [78.4, 31.6, 17.3, 14.0],
    [78.4, 31.6, 17.3, 14.0],
    [5.5, 45.9, 16.6, 13.8],
    [23.2, 45.9, 16.6, 13.8],
    [41.6, 45.9, 16.6, 13.8],
    [60.0, 45.9, 16.6, 13.8],
    [78.4, 45.9, 17.3, 13.8],
    [5.5, 59.8, 16.6, 13.5],
    [23.2, 59.8, 16.6, 13.5],
    [41.6, 59.8, 16.6, 13.5],
    [60.0, 59.8, 16.6, 13.5],
    [78.4, 59.8, 17.3, 13.5],
    [5.5, 73.3, 16.6, 14.2],
    [23.2, 73.3, 16.6, 14.2],
    [41.6, 73.3, 16.6, 14.2],
    [60.0, 73.3, 16.6, 14.2],
    [78.4, 73.3, 17.3, 14.2],
    [78.4, 73.3, 17.3, 14.2],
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
    (1, 'دايم لحم بقري جاهز', 329.99, CHZ, '', None, None),
    (2, 'الانشون دايم ستار لحمة', 274.99, CHZ, '', 'الطبعة: (الحمة-بسطرمة)', None),
    (3, 'الانشون دايم ستار بسطرمة', 274.99, CHZ, '', 'الطبعة: (الحمة-بسطرمة)', None),
    (4, 'دايم لحم صدور رومي مدخنة', 289.99, CHZ, '', None, None),
    (5, 'دايم بسطرمة فاكيوم', 849.99, CHZ, '', None, None),
    (6, 'اللانشون دايم سادة', 184.99, CHZ, '', 'الطبعة: سادة - فلفل - زيتون', None),
    (7, 'اللانشون دايم فلفل', 184.99, CHZ, '', 'الطبعة: سادة - فلفل - زيتون', None),
    (8, 'اللانشون دايم زيتون', 184.99, CHZ, '', 'الطبعة: سادة - فلفل - زيتون', None),
    (9, 'دايم جولد كوردون بلو', 174.99, CHZ, '', None, None),
    (10, 'دايم جولد برجر بقري بالجبنة', 207.99, CHZ, '', None, None),
    (11, 'دايم لانشون دجاج', 184.99, CHZ, '', None, None),
    (12, 'دايم سلامي بقري مطبوخ', 309.99, CHZ, '', None, None),
    (13, 'دايم قشطة دجاج', 274.99, CHZ, '', None, None),
    (14, 'دايم كفتة بقري ٧٠٠ جم', 139.99, CHZ, '٧٠٠ جم', None, None),
    (15, 'دايم برجر جامبو ١٥٠٠ جم', 274.99, CHZ, '١٥٠٠ جم', None, None),
    (16, 'دايم سجق شرقي ٧٠٠ جم', 174.99, CHZ, '٧٠٠ جم', None, None),
    (17, 'دايم جولد كفتة بقري بالجبنة', 184.99, CHZ, '', None, None),
    (18, 'دايم جولد برجر دجاج بالجبنة', 184.99, CHZ, '', None, None),
    (19, 'دايم برجر ٢٥ قطعة + بطاطس هدية', 179.99, CHZ, '٢٥ قطعة + بطاطس هدية', 'هدية مطبوعة: بطاطس', 25),
    (20, 'دايم بانيه دجاج ١ كيلو + بطاطس هدية', 134.99, CHZ, '١ كيلو + بطاطس هدية', 'هدية مطبوعة: بطاطس', None),
    (21, 'دايم استريبس دجاج ١ كيلو + بطاطس هدية', 229.99, CHZ, '١ كيلو + بطاطس هدية', 'هدية مطبوعة: بطاطس', None),
    (22, 'بيف برجر جنجباري ٢٥ قطعة', 149.99, CHZ, '١ كيلو', 'الطبعة: Beef Burger 1kg', 25),
    (23, 'دايم فرانكفورت بقري ١ كيلو', 154.99, CHZ, '١ كيلو', 'الطبعة: فرانكفورت أو هوت دوج', None),
    (24, 'دايم هوت دوج بقري ١ كيلو', 154.99, CHZ, '١ كيلو', 'الطبعة: فرانكفورت أو هوت دوج', None),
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
        r['srcPage'] = '%s/p35' % DIR
        r['flyerFile'] = '%s/p35.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 35
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p35-%02d' % i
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
