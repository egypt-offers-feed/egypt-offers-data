#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٤٧: مناحل الشمعدان — ٨ عبوات عسل.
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
BQA = 'بقالة'

# حدود الكروت على الطبعة (٪ من الصفحة) — الصفحة مش شبكة منتظمة
BOXES = [
    [3.4, 24.8, 21.2, 29.0],
    [26.5, 24.8, 21.5, 29.0],
    [50.3, 24.8, 21.5, 29.0],
    [75.4, 24.8, 22.3, 29.0],
    [3.4, 56.7, 21.2, 30.5],
    [26.5, 56.7, 21.5, 30.5],
    [50.3, 56.7, 21.5, 30.5],
    [75.4, 56.7, 22.3, 30.5],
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
NOUNIT = {2}

ROWS = [
    (1, 'عسل الفردوس حبة البركة ١ كجم', 54.99, BQA, '١ كجم', 'الطباعة: ١ كيلو و جرام', None),
    (2, 'الواحة عسل أبيض ٢+١ ٧٥٠ جرام', 99.99, BQA, '٧٥٠ جرام', 'الطباعة: ١+٢ الوزن ٧٥٠ جرام — ٣ عبوات؛ الوزن لكل عبوة، سعر الوحدة مش محسوب', 3),
    (3, 'الرايق عسل أسود ٧٥٠ جرام', 59.99, BQA, '٧٥٠ جرام', 'الطباعة: ٧٥٠ جرام عرض', None),
    (4, 'عسل الفردوس صحراوي ١ كجم', 54.99, BQA, '١ كجم', 'الطباعة: ١ كيلو و جرام', None),
    (5, 'نوارة عسل أبيض ٧٥٠ جرام', 69.99, BQA, '٧٥٠ جرام', 'الطباعة: ٧٥٠ جرام', None),
    (6, 'عسل وزارة الزراعة ١ كجم', 54.99, BQA, '١ كجم', 'الطباعة: ١ كيلو جرام', None),
    (7, 'عسل الفردوس نوارة البرسيم ١ كجم', 54.99, BQA, '١ كجم', 'الطباعة: ١ كيلو جرام', None),
    (8, 'حياة عسل أبيض ٧٥٠ جرام', 69.99, BQA, '٧٥٠ جرام', 'الطباعة: ٧٥٠ جرام', None),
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
        r['srcPage'] = '%s/p47' % DIR
        r['flyerFile'] = '%s/p47.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 47
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p47-%02d' % i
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
        if idx in NOUNIT:  # NOUNIT: بادج ١+٢ — الوزن لكل عبوة، مفيش سعر وحدة
            r['sizeValue'] = None; r['sizeUnit'] = None; r['unitBasis'] = None
            r['unitType'] = None; r['unitPrice'] = None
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
