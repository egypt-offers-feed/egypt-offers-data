#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٦١: كلوركس (Clorox) — ٥ كروت، كلها باقات.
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
    [2.0, 29.0, 48.5, 19.5],    # 1 3x700ml
    [51.5, 29.0, 46.5, 19.5],   # 2 kitchen+bathroom sprays
    [2.0, 51.4, 48.5, 18.5],    # 3 2x1kg bleach bags
    [51.5, 51.4, 46.5, 18.5],   # 4 bleach 950 + colors 950
    [2.0, 73.3, 96.0, 19.5],    # 5 powder 450g + 5x30g
]

ROWS = [
    (1, 'كلوركس منظف و مطهر ٥×١×٧٠٠ مل بالروائح المختلفة (٣ عبوات)', 134.99, '٢٫١ لتر',
     'الطباعة: «3 كلوركس منظف و مطهر 5×1×700 مل بالروائح المختلفة» → ٣ عبوات × ٧٠٠ مل = ٢٫١ لتر، packCount ٣ بدون سعر وحدة', 3),
    (2, 'كلوركس منظف للمطابخ بخاخ ٥٠٠ مل + منظف للحمام بخاخ ٥٠٠ مل', 189.99, '٥٠٠ مل + ٥٠٠ مل',
     'الطباعة: «منظف للمطابخ بخاخ 500 مل + منظف للحمام بخاخ 500 مل» → المقاس الإجمالي ١ لتر، عبوتين → packCount ٢ بدون سعر وحدة', 2),
    (3, 'كلوركس مبيض كيس التوفير ١ كجم (عبوتين)', 41.99, '٢ كجم',
     'الطباعة: «2 كلوركس مبيض كيس التوفير 1كجم» → عبوتين × ١ كجم = ٢ كجم، packCount ٢ بدون سعر وحدة', 2),
    (4, 'كلوركس مبيض ٩٥٠ مل + كلوركس ألوان ٩٥٠ مل', 81.99, '١٫٩ لتر',
     'الطباعة: «كلوركس مبيض 950 مل + كلوركس الوان 950 مل» → المقاس الإجمالي ١٫٩ لتر، عبوتين → packCount ٢ بدون سعر وحدة', 2),
    (5, 'كلوركس باودر ٤٥٠ جم + ٥ كلوركس باودر ٣٠ جم', 111.99, '٦٠٠ جم',
     'الطباعة: «كلوركس باودر 450 جم + 5 كلوركس باودر 30 جم» → ٤٥٠ جم + ٥×٣٠ جم = ٦٠٠ جم، packCount ٦ بدون سعر وحدة', 6),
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
        r['srcPage'] = '%s/p61' % DIR
        r['flyerFile'] = '%s/p61.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 61
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p61-%02d' % i
        r['flyer'] = 'new-year-offers-el-mahlawy-mart-ville'
        r['namePrinted'] = ''
        r['printedDiscount'] = None
        r['printedSavings'] = None
        r['sizeNote'] = note
        r['packCount'] = pack
        sv, su, ub, ut, up = unit_calc(sz, pr)
        if idx == 2:
            sv, su = 1000.0, 'ml'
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
