#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٥٦: OPAL للعناية الشخصية والمنزلية — ١٣ كارت.
الكتالوج: ٣١ ديسمبر ٢٠٢٦ ← ٦ يناير ٢٠٢٧. البناء إضافي فقط (لا full replacement).
ملاحظات القراءة:
- كارت ١ (ماجيكال نايتس ١٤٩٫٩٩): البادج المطبوع «٤٠٠ لتر» — الوحدة غير منطقية مع الرقم (٤٠٠ لتر شاور جل)،
  فالمقاس اتساب فاضي بدون سعر وحدة (قاعدة «ما تخترعش مقاس»).
- كارت ٢ (مورنينج جلو ٨٩٫٩٩): رقم البادج مختفي ورا صورة العبوة — المقاس فاضي.
- كارت ٥ (مطهر عام ١٣٩٫٩٩): بادج «١+١ عبوة» + «احجام مختلفة» بدون مقاس مطبوع — المقاس فاضي، packCount ٢.
- كارت ٣ (هاند سوب ٦٩٫٩٩) وكارت ٨ (منظف زجاج ٦٩٫٩٩): العدد غير مطبوع صريح → بدون سعر وحدة.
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
MON = 'منظفات'

# حدود الكروت على الطبعة (٪ من الصفحة)
BOXES = [
    [6.7, 14.9, 21.0, 26.7],    # 1 MAGICAL NIGHTS
    [27.7, 15.7, 22.2, 25.9],   # 2 MORNING GLOW
    [4.4, 50.2, 22.2, 19.6],    # 3 hand soap offer
    [27.7, 47.1, 22.2, 22.7],   # 4 FLORIA
    [53.3, 14.9, 15.5, 18.8],   # 5 general disinfectant 1+1
    [72.1, 14.9, 23.3, 18.8],   # 6 fabric softener
    [72.1, 34.5, 23.3, 18.1],   # 7 5-in-1 cleaner
    [53.3, 34.5, 15.5, 18.1],   # 8 glass cleaner + 2 refills
    [71.0, 54.1, 25.5, 16.5],   # 9 fresh time dish liquid
    [2.2, 80.0, 20.0, 14.9],    # 10 hair gel
    [25.5, 79.2, 22.2, 15.7],   # 11 keratin hair mask
    [53.3, 79.2, 15.5, 15.7],   # 12 balsam 700 ml
    [73.2, 78.4, 22.2, 16.4],   # 13 shampoo 700 ml
]

# (idx, name, price, cat, size, note, packCount)
ROWS = [
    (1, 'أوبال شاور سموز كريمي ماجيكال نايتس', 149.99, PRS, '',
     'الطباعة: البادج «٤٠٠ لتر» — الوحدة غير منطقية مع الرقم (شاور جل ٤٠٠ لتر)، فالمقاس اتساب فاضي بدون سعر وحدة؛ روائح متعددة', None),
    (2, 'أوبال شاور سموز كريمي مورنينج جلو', 89.99, PRS, '',
     'الطباعة: رقم بادج المقاس مختفي ورا صورة العبوة — المقاس فاضي بدون سعر وحدة؛ روائح متعددة', None),
    (3, 'أوبال عرض هاند سوب ٥٠٠ مل', 69.99, PRS, '٥٠٠ مل',
     'الطباعة: بادج «٥٠٠ مل»؛ العرض عبوتين لكن العدد مش مطبوع صريح → packCount ٢ بدون سعر وحدة؛ روائح متعددة', 2),
    (4, 'أوبال شاور سموز كريمي فلوريا', 199.99, PRS, '٢٫٥ لتر',
     'الطباعة: بادج «٢٫٥ لتر»؛ روائح متعددة', None),
    (5, 'أوبال مطهر عام ١+١ عبوة', 139.99, MON, '',
     'الطباعة: بادج «١+١ عبوة» + «احجام مختلفة» — مفيش مقاس مطبوع، فالمقاس فاضي بدون سعر وحدة', 2),
    (6, 'أوبال منعم الملابس ورد ونسيم البحر', 159.99, MON, '٤ لتر',
     'الطباعة: بادج «٤ لتر»', None),
    (7, 'أوبال منظف ومطهر ٥ في ١', 149.99, MON, '٤ لتر',
     'الطباعة: بادج «٤ لتر»', None),
    (8, 'أوبال منظف زجاج بخاخ + ٢ غيار ٥٠٠ مل', 69.99, MON, '٥٠٠ مل',
     'الطباعة: بادج «٥٠٠ مل»؛ بخاخ + ٢ غيار (٣ عبوات) — العدد مش مطبوع صريح → packCount ٣ بدون سعر وحدة', 3),
    (9, 'فريش تايم سائل تنظيف أطباق', 134.99, MON, '٤ لتر',
     'الطباعة: بادج «٤ لتر»؛ روائح متعددة', None),
    (10, 'أوبال جل الشعر', 39.99, PRS, '٤٠٠ جم',
     'الطباعة: بادج «٤٠٠ جم»؛ مظهر مثالي سود، تثبيت شفاف', None),
    (11, 'أوبال حمام كريم كيراتين', 79.99, PRS, '١ كيلو',
     'الطباعة: بادج «اكيلو»؛ انواع الشعر المختلفة', None),
    (12, 'أوبال بلسام كيراتين ٧٠٠ مل', 79.99, PRS, '٧٠٠ مل',
     'الطباعة: بادج «٧٠٠ مل»؛ انواع الشعر المختلفة', None),
    (13, 'أوبال شامبو كيراتين ٧٠٠ مل', 74.99, PRS, '٧٠٠ مل',
     'الطباعة: بادج «٧٠٠ مل»؛ انواع الشعر المختلفة', None),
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
        r['srcPage'] = '%s/p56' % DIR
        r['flyerFile'] = '%s/p56.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 56
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p56-%02d' % i
        r['flyer'] = 'new-year-offers-el-mahlawy-mart-ville'
        r['namePrinted'] = ''
        r['printedDiscount'] = None
        r['printedSavings'] = None
        r['sizeNote'] = note
        r['packCount'] = pack
        sv, su, ub, ut, up = unit_calc(sz, pr)
        if pack:
            up = None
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
