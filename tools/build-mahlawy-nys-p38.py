#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٣٨: «ريتش» + «الحميمي» (٤+٣ و ٤+٦+٣ كروت، ٢٤ صف).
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
    [2.0, 12.0, 27.5, 16.5],
    [30.0, 12.0, 27.0, 16.5],
    [57.5, 12.0, 26.0, 16.5],
    [84.0, 11.0, 15.5, 17.5],
    [84.0, 11.0, 15.5, 17.5],
    [84.0, 11.0, 15.5, 17.5],
    [11.0, 30.0, 33.0, 12.5],
    [44.0, 30.0, 29.5, 12.5],
    [74.5, 30.0, 24.5, 12.5],
    [2.0, 55.0, 31.0, 14.0],
    [34.0, 55.0, 24.0, 14.0],
    [62.5, 55.0, 16.0, 14.5],
    [79.0, 55.0, 19.5, 14.5],
    [79.0, 55.0, 19.5, 14.5],
    [79.0, 55.0, 19.5, 14.5],
    [2.0, 70.0, 19.5, 13.0],
    [22.0, 70.0, 22.0, 13.0],
    [44.5, 70.0, 13.0, 13.0],
    [62.5, 70.0, 12.5, 13.0],
    [75.5, 70.0, 11.0, 13.0],
    [87.0, 70.0, 12.5, 13.0],
    [7.0, 83.0, 21.0, 13.5],
    [31.5, 83.0, 23.0, 13.5],
    [63.0, 83.0, 28.0, 13.5],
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
    (1, 'ريتش صدور دجاج مدخن', 414.99, LB, '', 'الطبعة: بدون وزن مطبوع', None),
    (2, 'ريتش سلامي مدخن', 374.99, LB, '', 'الطبعة: بدون وزن مطبوع', None),
    (3, 'ريتش لحم بقري مدخن', 439.99, LB, '', 'الطبعة: بدون وزن مطبوع', None),
    (4, 'ريتش لانشون بقري سادة', 244.99, LB, '', 'الطبعة: لانشون بقري سادة/فلفل أسود + لانشون دجاج سادة', None),
    (5, 'ريتش لانشون بقري فلفل أسود', 244.99, LB, '', 'الطبعة: لانشون بقري سادة/فلفل أسود + لانشون دجاج سادة', None),
    (6, 'ريتش لانشون دجاج سادة', 244.99, LB, '', 'الطبعة: لانشون بقري سادة/فلفل أسود + لانشون دجاج سادة', None),
    (7, 'ريتش بسطرمة فاكيوم', 849.99, LB, '', 'الطبعة: بدون وزن مطبوع', None),
    (8, 'ريتش بيف بيكون', 749.99, LB, '', 'الطبعة: بدون وزن مطبوع', None),
    (9, 'ريتش صدور رومي مدخن', 439.99, LB, '', 'الطبعة: بدون وزن مطبوع', None),
    (10, 'الحميمي لحم بقري مدخن', 424.99, LB, '', 'الطبعة: بدون وزن مطبوع', None),
    (11, 'الحميمي صدور دجاج مدخن', 399.99, LB, '', 'الطبعة: بدون وزن مطبوع', None),
    (12, 'الحميمي لانشون بقري قطعة لحم وقطعة بسطرمة', 264.99, LB, '', 'الطبعة: قطعة لحم وقطعة بسطرمة', None),
    (13, 'الحميمي لانشون بقري سادة', 234.99, LB, '', 'الطبعة: لانشون بقري سادة/فلفل أسود + لانشون دجاج سادة', None),
    (14, 'الحميمي لانشون بقري فلفل أسود', 234.99, LB, '', 'الطبعة: لانشون بقري سادة/فلفل أسود + لانشون دجاج سادة', None),
    (15, 'الحميمي لانشون دجاج سادة', 234.99, LB, '', 'الطبعة: لانشون بقري سادة/فلفل أسود + لانشون دجاج سادة', None),
    (16, 'الحميمي لانشون بيفي فاخر', 169.99, LB, '', 'الطبعة: بدون وزن مطبوع', None),
    (17, 'الحميمي سلامي مدخن', 349.99, LB, '', 'الطبعة: بدون وزن مطبوع', None),
    (18, 'الحميمي صدور رومي مدخن', 424.99, LB, '', 'الطبعة: بدون وزن مطبوع', None),
    (19, 'الحميمي دجاج بانيه', 164.99, LB, '', 'الطبعة: بدون وزن مطبوع', None),
    (20, 'الحميمي دجاج ستريبس', 279.99, LB, '', 'الطبعة: بدون وزن مطبوع', None),
    (21, 'الحميمي دجاج ناتشس', 164.99, LB, '', 'الطبعة: بدون وزن مطبوع', None),
    (22, 'الحميمي كاترينة برجر بقري ٢٥ قطعة', 129.99, LB, '٢٥ قطعة', 'الطبعة: ٢٥ قطعة', 25),
    (23, 'الحميمي كفتة سجق ٤٠٠ جرام', 169.99, LB, '٤٠٠ جرام', None, None),
    (24, 'الحميمي لحمة مفرومة ٤٠٠ جرام', 114.99, LB, '٤٠٠ جرام', None, None),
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
        r['srcPage'] = '%s/p38' % DIR
        r['flyerFile'] = '%s/p38.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 38
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p38-%02d' % i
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
