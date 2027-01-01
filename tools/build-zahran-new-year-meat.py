#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت — عروض اللحوم لرأس السنة ١–٩ يناير ٢٠٢٧ (٦ صفحات)."""
import json, os, sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'زهران ماركت'
SLUG = 'zahran-market/new-year-meat-offers'
DIR = 'magazines/zahran-market/new-year-meat-offers'
START, END = '2027-01-01', '2027-01-09'
DATETEXT = '١–٩ يناير ٢٠٢٧'
SRCWEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/new-year-meat-offers'
FLYER = 'new-year-meat-offers'
MEAT = 'لحوم ودواجن'

P = {}


def unit_calc(size, price):
    if not size:
        return None, None, None, None, None
    t = str(size).translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')).replace('٫', '.').strip()
    import re
    m = re.match(r'^([0-9.]+)\s*(كجم|كيلو|جرام|جم|لتر|مل)$', t)
    if not m:
        return None, None, None, None, None
    v = float(m.group(1)); u = m.group(2)
    if u in ('كجم', 'كيلو'): val, su, basis, ut = v, 'kg', 'كجم', 'وزن'
    elif u in ('جم', 'جرام'): val, su, basis, ut = v, 'g', 'كجم', 'وزن'
    elif u == 'لتر': val, su, basis, ut = v, 'l', 'لتر', 'حجم'
    else: val, su, basis, ut = v, 'ml', 'لتر', 'حجم'
    base = val / 1000.0 if su in ('g', 'ml') else val
    return v, su, basis, ut, round(price / base, 2)


# ===== ص٣: ديك رومي وبط، السعر مطبوع «سعر الكيلو» =====
_p03 = [
    (1, 'ابو مسلم ديك رومي مجمد', 270.0, 293.0, [3.0, 9.0, 94.0, 42.0]),
    (2, 'ابو مسلم بط', 129.95, 155.0, [3.0, 51.5, 94.0, 37.0]),
]
for (idx, nm, pr, old, box) in _p03:
    P[(3, idx)] = dict(name=nm, price=pr, old=old, cat=MEAT, size='١ كجم', box=box)


# ===== ص٤: لحوم بلدي، السعر «سعر الكيلو» =====
_p04 = [
    (1, 'لحمة مكعبات للخضار ملبسة', 470.0, 490.0, [3.0, 9.0, 94.0, 42.0]),
    (2, 'دوش كندوز بلدي بقري', 460.0, 470.0, [3.0, 51.5, 94.0, 37.0]),
]
for (idx, nm, pr, old, box) in _p04:
    P[(4, idx)] = dict(name=nm, price=pr, old=old, cat=MEAT, size='١ كجم', box=box)


# ===== ص٥: مفروم وكفتة، السعر «سعر الكيلو» =====
_p05 = [
    (1, 'لحمة مفروم بقري بالدسم', 470.0, 520.0, [3.0, 9.0, 94.0, 42.0]),
    (2, 'كفتة بلدي', 400.0, 478.0, [3.0, 51.5, 94.0, 37.0]),
]
for (idx, nm, pr, old, box) in _p05:
    P[(5, idx)] = dict(name=nm, price=pr, old=old, cat=MEAT, size='١ كجم', box=box)


# ===== ص٦: سجق وبرجر، السعر «سعر الكيلو» =====
_p06 = [
    (1, 'سجق مخصوص', 430.0, 495.0, [3.0, 9.0, 94.0, 42.0]),
    (2, 'برجر بقري', 430.0, 499.0, [3.0, 51.5, 94.0, 37.0]),
]
for (idx, nm, pr, old, box) in _p06:
    P[(6, idx)] = dict(name=nm, price=pr, old=old, cat=MEAT, size='١ كجم', box=box)


def build():
    out = []
    for (page, idx) in sorted(P):
        d = P[(page, idx)]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = d['name']
        r['price'] = float(d['price']); r['oldPrice'] = float(d['old']) if d.get('old') else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATETEXT
        r['endType'] = 'date'; r['category'] = d['cat']; r['image'] = ''
        r['size'] = d.get('size', ''); r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = d['box']; r['pageNo'] = page; r['srcWeb'] = SRCWEB
        r['id'] = 'zahran-nym-p%02d-%02d' % (page, idx)
        r['flyer'] = FLYER; r['namePrinted'] = ''
        r['printedDiscount'] = None; r['printedSavings'] = None
        r['sizeNote'] = d.get('note'); r['packCount'] = d.get('pack')
        sv, su, ub, ut, up = unit_calc(d.get('size', ''), d['price'])
        r['sizeValue'] = sv; r['sizeUnit'] = su; r['unitBasis'] = ub; r['unitType'] = ut
        r['unitPrice'] = up
        r['discountCalc'] = round((d['old'] - d['price']) * 100.0 / d['old'], 1) if d.get('old') else None
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(ROOT, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('zahran-nym-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['size'], r['unitPrice'])
