#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٥٩: سباركل (White Friday) + شيروسا + ساتش — ٩ كروت.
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
PRS = 'العناية الشخصية'
CLN = 'المنظفات'

BOXES = [
    [6.0, 9.5, 64.0, 21.5],     # 1 sparkle shampoo 600 hero
    [2.2, 31.0, 18.8, 19.0],    # 2 sparkle shower gel 300
    [21.3, 31.0, 17.0, 19.0],   # 3 sparkle conditioner 200
    [38.6, 31.0, 17.2, 19.0],   # 4 sparkle hair cream 200
    [56.2, 31.0, 19.0, 19.0],   # 5 sparkle kids shampoo 350
    [75.4, 31.0, 18.0, 19.0],   # 6 sparkle shampoo 350
    [2.0, 60.0, 25.0, 36.0],    # 7 sherosa shampoo 600
    [27.2, 60.0, 22.3, 31.0],   # 8 sherosa 350+170
    [50.5, 58.5, 48.5, 36.0],   # 9 such liquid soap 675
]

# (idx, name, price, cat, size, note, packCount)
ROWS = [
    (1, 'سباركل شامبو (أنواع) ٦٠٠ مل', 89.99, PRS, '٦٠٠ مل',
     'الطباعة: «سباركل شامبو 600 مل انواع»', None),
    (2, 'سباركل شاور جيل (أنواع) ٣٠٠ مل', 49.99, PRS, '٣٠٠ مل',
     'الطباعة: «سباركل شاور جيل انواع 300 مل»', None),
    (3, 'سباركل بلسم للشعر (أنواع) ٢٠٠ مل', 54.99, PRS, '٢٠٠ مل',
     'الطباعة: «سباركل بلسم للشعر 200 مل انواع»', None),
    (4, 'سباركل كريم للشعر ٢٠٠ مل', 54.99, PRS, '٢٠٠ مل',
     'الطباعة: «سباركل كريم للشعر 200 مل»', None),
    (5, 'سباركل شامبو للاطفال خالي من السلفات ٣٥٠ مل', 59.99, PRS, '٣٥٠ مل',
     'الطباعة: «سباركل شامبو للاطفال خالي من السلفات 350 مل»', None),
    (6, 'سباركل شامبو (أنواع) ٣٥٠ مل', 59.99, PRS, '٣٥٠ مل',
     'الطباعة: «سباركل شامبو 350 مل انواع»', None),
    (7, 'شيروسا شامبو (أنواع) ٦٠٠ مل', 94.99, PRS, '٦٠٠ مل',
     'الطباعة: «شيروسا شامبو 600 مل انواع»', None),
    (8, 'شيروسا ٣٥٠ مل + ١٧٠ مل', 69.99, PRS, '٥٢٠ مل',
     'الطباعة: «شيروسا 350 مل + 170 مل» → المقاس الإجمالي ٥٢٠ مل (٣٥٠+١٧٠)، عبوتين → packCount ٢ بدون سعر وحدة', 2),
    (9, 'ساتش صابون سائل (أنواع) ٦٧٥ مل', 29.99, CLN, '٦٧٥ مل',
     'الطباعة: «ساتش صابون سائل 675 مل انواع»', None),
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
        r['srcPage'] = '%s/p59' % DIR
        r['flyerFile'] = '%s/p59.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 59
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p59-%02d' % i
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
