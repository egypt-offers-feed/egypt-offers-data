#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٣٣: «كوكي» (لانشون + دواجن مجمدة، ١٩ صف).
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
    [30.0, 2.0, 14.0, 18.0],
    [80.0, 2.0, 14.0, 18.0],
    [17.5, 26.5, 16.0, 17.5],
    [33.5, 26.5, 20.0, 17.5],
    [53.5, 26.5, 20.5, 17.5],
    [4.5, 44.0, 22.5, 17.5],
    [32.0, 44.0, 18.0, 17.5],
    [54.5, 44.0, 18.0, 17.5],
    [76.5, 44.0, 19.5, 17.5],
    [4.5, 61.5, 16.3, 18.0],
    [24.1, 61.5, 16.0, 18.0],
    [45.9, 61.5, 16.9, 18.0],
    [68.7, 61.5, 12.8, 18.0],
    [85.7, 61.5, 10.8, 18.0],
    [2.3, 80.5, 17.7, 17.5],
    [23.8, 80.5, 15.8, 17.5],
    [43.8, 80.5, 14.8, 17.5],
    [63.2, 80.5, 15.3, 17.5],
    [81.4, 80.5, 12.2, 17.5],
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
    (1, 'كوكي لانشون بقري بقطع اللحم', 229.99, LB, None, 'الطباعة: من غير وزن مطبوع — الفلاير فيه كمان لانشون بالزيتون وسادة بدون سعر مطبوع', None),
    (2, 'كوكي لانشون بقري بالتفلفل', 214.99, LB, None, 'الطباعة: من غير وزن مطبوع', None),
    (3, 'كوكي تشيكن ناجتس ٢٠ قطعة', 119.99, CHZ, '٢٠ قطعة', None, 20),
    (4, 'كوكي تشيكن ستريبس ٤٠٠ جرام', 149.99, CHZ, '٤٠٠ جرام', None, None),
    (5, 'كوكي تشيكن برجر ٨ قطع', 134.99, CHZ, '٨ قطع', None, 8),
    (6, 'كوكي أجنحة الدجاج ٧٥٠ جرام عادي أو حار', 129.99, CHZ, '٧٥٠ جرام', None, None),
    (7, 'كوكي تشيكن ستريبس ١ كيلو سوبر توفير عادي أو حار', 279.99, CHZ, '١ كيلو', None, None),
    (8, 'كوكي تشيكن بانيه ٢٠ قطعة عادي و حار', 199.99, CHZ, '٢٠ قطعة', None, 20),
    (9, 'كوكي دجوس الدجاج ٧٥٠ جرام عادي أو حار', 169.99, CHZ, '٧٥٠ جرام', None, None),
    (10, 'كوكي دجاج مقلي ١٢ قطعة مع بطاطس عادي أو حار', 219.99, CHZ, '١٢ قطعة', None, 12),
    (11, 'كوكي تشيكن ناجتس ٦٠ قطعة مع بطاطس', 274.99, CHZ, '٦٠ قطعة', None, 60),
    (12, 'كوكي بيف هوت دوج ٣٠ قطعة', 199.99, CHZ, '٣٠ قطعة', None, 30),
    (13, 'كوكي بيف برجر جامبو ١٥ قطعة', 399.99, CHZ, '١٥ قطعة', None, 15),
    (14, 'كوكي بيف برجر ٢٠ قطعة', 249.99, CHZ, '٢٠ قطعة', None, 20),
    (15, 'كوكي ستريبس التوابل الشرقية ٩٠٠ جرام', 219.99, CHZ, '٩٠٠ جرام', None, None),
    (16, 'كوكي بانيه التوابل الشرقية ٦٠٠ جرام', 139.99, CHZ, '٦٠٠ جرام', None, None),
    (17, 'كوكي برجر التوابل الشرقية ١ كيلو', 154.99, CHZ, '١ كيلو', None, None),
    (18, 'كوكي كفتة التوابل الشرقية ٩٠٠ جرام', 109.99, CHZ, '٩٠٠ جرام', None, None),
    (19, 'كوكي برجر التوابل الشرقية ٤٠ قطعة', 114.99, CHZ, '٤٠ قطعة', 'الطباعة: بادج ٢٠٪ زيادة', 40),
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
        r['srcPage'] = '%s/p33' % DIR
        r['flyerFile'] = '%s/p33.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 33
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p33-%02d' % i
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
