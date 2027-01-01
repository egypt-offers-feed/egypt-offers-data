#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٤٠: «جريت فودز» ١٦ كارت → ٢١ صف (بدائل مطبوعة).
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
    [11.0, 28.0, 21.0, 16.8],
    [33.0, 28.0, 17.0, 16.8],
    [50.5, 28.0, 19.0, 16.8],
    [50.5, 28.0, 19.0, 16.8],
    [70.7, 28.0, 25.3, 16.8],
    [70.7, 28.0, 25.3, 16.8],
    [70.7, 28.0, 25.3, 16.8],
    [70.7, 28.0, 25.3, 16.8],
    [4.4, 45.0, 34.0, 16.6],
    [4.4, 45.0, 34.0, 16.6],
    [38.6, 45.0, 20.9, 16.6],
    [59.8, 45.0, 27.0, 16.6],
    [87.0, 45.0, 12.5, 16.6],
    [6.5, 63.3, 21.5, 16.0],
    [28.3, 63.3, 25.0, 16.0],
    [54.4, 63.3, 22.0, 16.0],
    [76.6, 63.3, 23.3, 16.0],
    [8.9, 81.5, 23.5, 16.0],
    [33.3, 81.5, 22.5, 16.0],
    [56.7, 81.5, 21.0, 16.0],
    [78.0, 81.5, 21.4, 16.0],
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
    (1, 'جريت فودز بسطرمة فاكيوم ١ كجم', 899.99, LB, '١ كجم', 'الطبعة: ١ كجم', None),
    (2, 'جريت فودز لانشون بيفي ١ كجم', 169.99, LB, '١ كجم', 'الطبعة: ١ كجم', None),
    (3, 'جريت فودز لانشون بقري قطع اللحم ١ كجم', 229.99, LB, '١ كجم', 'الطبعة: سعر واحد على لانشون بقري قطع اللحم والبسطرمة', None),
    (4, 'جريت فودز لانشون بقري قطع البسطرمة ١ كجم', 229.99, LB, '١ كجم', 'الطبعة: سعر واحد على لانشون بقري قطع اللحم والبسطرمة', None),
    (5, 'جريت فودز لانشون ساده ١ كجم', 199.99, LB, '١ كجم', 'الطبعة: سعر واحد على ٤ نكهات (ساده/زيتون/بهارات/فراخ)', None),
    (6, 'جريت فودز لانشون زيتون ١ كجم', 199.99, LB, '١ كجم', 'الطبعة: سعر واحد على ٤ نكهات (ساده/زيتون/بهارات/فراخ)', None),
    (7, 'جريت فودز لانشون بهارات ١ كجم', 199.99, LB, '١ كجم', 'الطبعة: سعر واحد على ٤ نكهات (ساده/زيتون/بهارات/فراخ)', None),
    (8, 'جريت فودز لانشون فراخ ١ كجم', 199.99, LB, '١ كجم', 'الطبعة: سعر واحد على ٤ نكهات (ساده/زيتون/بهارات/فراخ)', None),
    (9, 'جريت فودز فرانكفورت بقري ٢٥ قطعة', 174.99, CHZ, '', 'الطبعة: بديلين — ٢٥ قطعة أو ١٢ قطعة', 25),
    (10, 'جريت فودز هوت دوج بقري ١٢ قطعة', 174.99, CHZ, '', 'الطبعة: بديلين — ٢٥ قطعة أو ١٢ قطعة', 12),
    (11, 'جريت فودز روستو رومي ١ كجم', 399.99, LB, '١ كجم', 'الطبعة: ١ كجم', None),
    (12, 'جريت فودز قشطة صدور دجاج ١ كجم', 319.99, LB, '١ كجم', 'الطبعة: ١ كجم', None),
    (13, 'جريت فودز صدور تركي مدخن ١ كجم', 329.99, LB, '١ كجم', 'الطبعة: ١ كجم', None),
    (14, 'جريت فودز بيف برجر ٢٥ قطعة', 129.99, CHZ, '', 'الطبعة: ٢٥ قطعة', 25),
    (15, 'جريت فودز كفتة بقري ٢٥ قطعة', 164.99, CHZ, '', 'الطبعة: ٢٥ قطعة', 25),
    (16, 'جريت فودز مفروم ٧٠٠ جم', 214.99, CHZ, '٧٠٠ جم', 'الطبعة: ٧٠٠ جم', None),
    (17, 'جريت فودز سجق شرقي ٣٠٠ جم', 99.99, CHZ, '٣٠٠ جم', 'الطبعة: ٣٠٠ جم', None),
    (18, 'جريت فودز فرانكفورت بقري ١+٢ مجانًا', 119.99, CHZ, '', 'الطبعة: ١+٢ مجانًا (٣ عبوات)', 3),
    (19, 'جريت فودز هوت دوج بقري ١+٢ مجانًا', 169.99, CHZ, '', 'الطبعة: ١+٢ مجانًا (٣ عبوات)', 3),
    (20, 'جريت فودز كفتة ٨ قطع', 54.99, CHZ, '', 'الطبعة: ٨ قطع', 8),
    (21, 'جريت فودز بيف برجر ٨ قطع', 54.99, CHZ, '', 'الطبعة: ٨ قطع', 8),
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
        r['srcPage'] = '%s/p40' % DIR
        r['flyerFile'] = '%s/p40.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 40
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p40-%02d' % i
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
