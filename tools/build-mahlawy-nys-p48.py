#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٤٨: wonderville ايس كريم — ٦ نكهات ٩٤٫٩٩ + مستكة وفستق ١١٤٫٩٩ (بدون حجم مطبوع).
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

# حدود الكروت على الطبعة (٪ من الصفحة) — الصفحة مش شبكة منتظمة
BOXES = [
    [32.5, 48.0, 34.0, 8.0],
    [19.5, 56.2, 31.0, 8.0],
    [48.0, 56.2, 30.0, 8.0],
    [10.0, 64.8, 26.5, 8.5],
    [34.5, 64.8, 26.0, 8.5],
    [59.5, 64.8, 27.5, 8.5],
    [39.5, 78.5, 38.5, 9.0],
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
    (1, 'wonderville ايس كريم فراولة', 94.99, MJD, '', 'الطباعة: بدون حجم مطبوع على العلبة؛ بادج ٩٤٫٩٩ مشترك على ٦ نكهات', None),
    (2, 'wonderville ايس كريم شوكولاتة', 94.99, MJD, '', 'الطباعة: بدون حجم مطبوع على العلبة؛ بادج ٩٤٫٩٩ مشترك على ٦ نكهات', None),
    (3, 'wonderville ايس كريم مانجو مع جوز الهند', 94.99, MJD, '', 'الطباعة: بدون حجم مطبوع على العلبة؛ بادج ٩٤٫٩٩ مشترك على ٦ نكهات', None),
    (4, 'wonderville ايس كريم كوكيز وكريمة', 94.99, MJD, '', 'الطباعة: بدون حجم مطبوع على العلبة؛ بادج ٩٤٫٩٩ مشترك على ٦ نكهات', None),
    (5, 'wonderville ايس كريم فانيليا', 94.99, MJD, '', 'الطباعة: بدون حجم مطبوع على العلبة؛ بادج ٩٤٫٩٩ مشترك على ٦ نكهات', None),
    (6, 'wonderville ايس كريم زبادي توت', 94.99, MJD, '', 'الطباعة: بدون حجم مطبوع على العلبة؛ بادج ٩٤٫٩٩ مشترك على ٦ نكهات', None),
    (7, 'wonderville ايس كريم مستكة وفستق', 114.99, MJD, '', 'الطباعة: بدون حجم مطبوع على العلبة؛ سعر منفصل ١١٤٫٩٩', None),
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
        r['srcPage'] = '%s/p48' % DIR
        r['flyerFile'] = '%s/p48.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 48
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p48-%02d' % i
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
