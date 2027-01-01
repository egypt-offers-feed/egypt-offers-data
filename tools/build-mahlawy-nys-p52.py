#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٥٢: صفحة سولا/ايليت — ١٩ كارت بسكويت وويفر بعدد قطع مطبوع على كل كارت.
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
MJD = 'مجمدات'
SHK = 'سكر وحلويات'

# حدود الكروت على الطبعة (٪ من الصفحة) — الصفحة مش شبكة منتظمة
BOXES = [
    [4.0, 33.0, 18.6, 16.0],
    [21.7, 33.0, 19.6, 16.0],
    [40.2, 33.0, 19.7, 16.0],
    [59.0, 33.0, 19.1, 16.0],
    [77.2, 33.0, 18.7, 16.0],
    [4.0, 49.6, 18.6, 15.2],
    [21.7, 49.6, 19.6, 15.2],
    [40.2, 49.6, 19.7, 15.2],
    [59.0, 49.6, 19.1, 15.2],
    [77.2, 49.6, 18.7, 15.2],
    [4.0, 65.5, 18.6, 15.2],
    [21.7, 65.5, 19.6, 15.2],
    [40.2, 65.5, 19.7, 15.2],
    [59.0, 65.5, 19.1, 15.2],
    [77.2, 65.5, 18.7, 15.2],
    [5.2, 81.3, 16.0, 12.7],
    [28.6, 81.3, 15.7, 12.7],
    [51.2, 81.3, 16.0, 12.7],
    [73.9, 81.3, 19.5, 12.7],
]

SZ = ''
NS = 'الطباعة: بدون وزن/مقاس مطبوع'

# (idx, name, price, cat, size, note)
ROWS = [
    (1, 'سولا اكليرز ١٠٠ قطعة', 119.99, SHK, '١٠٠ قطعة', 'الطباعة: 100pcs', 100),
    (2, 'سولا قهوة ١٢٠ قطعة', 109.99, SHK, '١٢٠ قطعة', 'الطباعة: 120pcs', 120),
    (3, 'سولا زبدة سكوتش شيكولاتة ١٢٠ قطعة', 109.99, SHK, '١٢٠ قطعة', 'الطباعة: 120pcs', 120),
    (4, 'سولا زبدة سكوتش ١٢٠ قطعة', 109.99, SHK, '١٢٠ قطعة', 'الطباعة: 120pcs', 120),
    (5, 'سولا باراديس ١٠٠ قطعة', 52.99, SHK, '١٠٠ قطعة', 'الطباعة: 100pcs', 100),
    (6, 'سولا اكليرز ٤٥ قطعة', 52.99, SHK, '٤٥ قطعة', 'الطباعة: 45pcs', 45),
    (7, 'سولا قهوة ٥٥ قطعة', 52.99, SHK, '٥٥ قطعة', 'الطباعة: 55pcs', 55),
    (8, 'سولا زبدة سكوتش شيكولاتة ٥٥ قطعة', 52.99, SHK, '٥٥ قطعة', 'الطباعة: 55pcs', 55),
    (9, 'سولا زبدة سكوتش ٥٥ قطعة', 52.99, SHK, '٥٥ قطعة', 'الطباعة: 55pcs', 55),
    (10, 'سولا باراديس ٢٨ قطعة', 16.99, SHK, '٢٨ قطعة', 'الطباعة: 28pcs', 28),
    (11, 'سولا فواكه ١٠٠ قطعة', 52.99, SHK, '١٠٠ قطعة', 'الطباعة: 100pcs', 100),
    (12, 'سولا فواكه ٢٨ قطعة', 16.99, SHK, '٢٨ قطعة', 'الطباعة: 28pcs', 28),
    (13, 'جوز هند شيكوهند ٢٨ قطعة', 52.99, SHK, '٢٨ قطعة', 'الطباعة: chicóhend pack 28 pcs', 28),
    (14, 'سولا نعناع ٢٨ قطعة', 16.99, SHK, '٢٨ قطعة', 'الطباعة: 28pcs', 28),
    (15, 'سولا نعناع ١٠٠ قطعة', 52.99, SHK, '١٠٠ قطعة', 'الطباعة: 100pcs', 100),
    (16, 'ويفر ايليت دبل شيكولاتة ٧ قطع', 84.99, SHK, '٧ قطع', 'الطباعة: Elite wafer double chocolate 7pcs', 7),
    (17, 'ويفر ايليت شيكولاتة ٧ قطع', 84.99, SHK, '٧ قطع', 'الطباعة: Elite wafer chocolate 7pcs', 7),
    (18, 'ويفر ايليت فانيليا ٧ قطع', 84.99, SHK, '٧ قطع', 'الطباعة: Elite wafer vanilla 7pcs', 7),
    (19, 'بار ايليت ويفر شيكولاتة ٣٥ جم', 46.99, SHK, '٣٥ جم', 'الطباعة: Elite bar wafer chocolate 35 gm', None),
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
        r['srcPage'] = '%s/p52' % DIR
        r['flyerFile'] = '%s/p52.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 52
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p52-%02d' % i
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
