#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٢٩: «كتيلو» (١١ كارت بمقاسات مختلفة).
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
NOSZ = 'الطباعة: وزن — بدون مقاس مطبوع'
DRK = 'مشروبات'

# حدود الكروت على الطبعة (٪ من الصفحة) — الصفحة مش شبكة منتظمة
BOXES = [
    [4.6, 30.6, 22.2, 14.5],
    [26.9, 30.6, 22.2, 14.5],
    [50.5, 30.6, 47.5, 14.5],
    [4.6, 45.4, 44.5, 14.6],
    [50.5, 45.4, 47.5, 14.6],
    [3.9, 60.4, 27.5, 16.8],
    [32.1, 60.4, 32.8, 16.8],
    [65.5, 60.4, 32.5, 16.8],
    [3.9, 77.3, 27.5, 16.2],
    [32.1, 77.3, 32.8, 16.2],
    [65.5, 77.3, 32.5, 16.2],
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
    (1, 'كتيلو جبن إسطنبولي طبيعي بالفلفل ٩٠٠ جرام', 329.99, CHZ, '٩٠٠ جرام', 'الطباعة: سعر واحد للنوعين (إسطنبولي / براميلي)'),
    (2, 'كتيلو جبن براميلي طبيعي بالفلفل ٩٠٠ جرام', 329.99, CHZ, '٩٠٠ جرام', 'الطباعة: سعر واحد للنوعين (إسطنبولي / براميلي)'),
    (3, 'كتيلو جبن ملح خفيف طبيعي ٥٠٠ جرام', 219.99, CHZ, '٥٠٠ جرام', None),
    (4, 'كتيلو جبن فيتا-إسطنبولي-براميلي وزن', 219.99, CHZ, None, NOSZ + ' — سعر واحد للتلاتة'),
    (5, 'كتيلو جبن ملح خفيف طبيعي وزن', 349.99, CHZ, None, NOSZ),
    (6, 'كتيلو جبن رومي كلاسيك شمع وزن', 524.99, CHZ, None, NOSZ),
    (7, 'كتيلو جبن كريمي سوبريم برطمان ٥٠٠ جرام', 189.99, CHZ, '٥٠٠ جرام', None),
    (8, 'كتيلو جبن ملح خفيف وزن', 199.99, CHZ, None, NOSZ),
    (9, 'كتيلو جبن رومي شرائح فاكيوم ٢٠٠ جرام', 134.99, CHZ, '٢٠٠ جرام', None),
    (10, 'كتيلو جبن بيور سيبكة ٣٠٠ جرام', 199.99, CHZ, '٣٠٠ جرام', None),
    (11, 'كتيلو جبن دمياطي علبة ٢٥٠ جرام', 99.99, CHZ, '٢٥٠ جرام', None),
]


def build():
    out = []
    for i, (idx, nm, pr, cat, sz, note) in enumerate(ROWS, 1):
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
        r['srcPage'] = '%s/p29' % DIR
        r['flyerFile'] = '%s/p29.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 29
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p29-%02d' % i
        r['flyer'] = 'new-year-offers-el-mahlawy-mart-ville'
        r['namePrinted'] = ''
        r['printedDiscount'] = None
        r['printedSavings'] = None
        r['sizeNote'] = note
        r['packCount'] = None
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
