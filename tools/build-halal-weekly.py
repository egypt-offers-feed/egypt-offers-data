#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""حلال ماركت — عروض الأسبوع ١ – ٤ يناير ٢٠٢٧ (٤ صفحات)."""
import json, os, sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'حلال ماركت'
SLUG = 'halal-market/weekly-grocery-butcher-offers'
DIR = 'magazines/halal-market/weekly-grocery-butcher-offers'
START, END = '2027-01-01', '2027-01-04'
DATETEXT = '١ – ٤ يناير ٢٠٢٧'
SRCWEB = 'https://www.wowdeals.me/eg/halal-market/catalogs/weekly-grocery-butcher-offers'
FLYER = 'weekly-grocery-butcher-offers'
MEAT = 'لحوم ودواجن'
FRUIT = 'خضار وفاكهة'
DAIRY = 'ألبان وأجبان'
FISH = 'أسماك'
COLD = 'لحوم باردة'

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



# ===== ص١: كفر + لحوم بالكيلو =====
_p01 = [
    (1, 'كفتة نص مشوية', 214.99, 230.0, '١ كجم', [3.0, 74.0, 31.0, 16.0]),
    (2, 'لحمة مفرومة بقري', 291.99, 295.0, '١ كجم', [35.0, 74.0, 30.0, 16.0]),
    (3, 'لحمة بقري', 291.99, 295.0, '١ كجم', [66.0, 74.0, 31.0, 16.0]),
]
for (idx, nm, pr, old, sz, box) in _p01:
    P[(1, idx)] = dict(name=nm, price=pr, old=old, cat=MEAT, size=sz, box=box)

# ===== ص٢: بقالة وأطعمة =====
_p02 = [
    (1, 'بريمو جلاش ٥٠٠ جرام', 19.5, 23.0, '٥٠٠ جرام', [2.0, 2.5, 29.0, 22.0], None),
    (2, 'بريمو سمبوسة ٣٥٠ جرام', 20.5, 24.0, '٣٥٠ جرام', [34.0, 2.5, 30.0, 22.0], None),
    (3, 'شكارة ارز الذكي ١ كيلو', 272.99, 288.0, '١ كجم', [66.0, 2.5, 31.0, 22.0], None),
    (4, 'سمن جنة', 196.99, 212.0, '', [2.0, 27.5, 29.0, 22.0], 'الطباعة: سمن جنة/روابي ١٠٠ جرام — المقاس المطبوع غير منطقي مع السعر فسيبته فاضي، والكارت فيه ماركتين بسعر واحد'),
    (5, 'سمن روابي', 196.99, 212.0, '', [2.0, 27.5, 29.0, 22.0], 'الطباعة: سمن جنة/روابي ١٠٠ جرام — المقاس المطبوع غير منطقي مع السعر فسيبته فاضي، والكارت فيه ماركتين بسعر واحد'),
    (6, 'حلوه زيت خليط ٤٫٥ لتر', 414.99, 450.0, '٤٫٥ لتر', [34.0, 27.5, 30.0, 22.0], None),
    (7, 'زيت بيت العيلة ١ لتر', 80.99, 85.0, '١ لتر', [66.0, 27.5, 31.0, 22.0], None),
    (8, 'فاين فودز مرقة دجاج ١ مكعب', 45.99, 52.0, '١ مكعب', [2.0, 52.5, 29.0, 22.0], 'الطباعة: فاين فودز ١ مكعب مرقة دجاج/خضار — نكهتين بسعر واحد'),
    (9, 'فاين فودز مرقة خضار ١ مكعب', 45.99, 52.0, '١ مكعب', [2.0, 52.5, 29.0, 22.0], 'الطباعة: فاين فودز ١ مكعب مرقة دجاج/خضار — نكهتين بسعر واحد'),
    (10, 'تونة توليدو مفتتة ١٤٠ جم', 25.99, 29.0, '١٤٠ جرام', [34.0, 52.5, 30.0, 22.0], None),
    (11, 'نجمة الزيتون خل ابيض ٩٠٠ مل', 19.99, 23.0, '٩٠٠ مل', [66.0, 52.5, 31.0, 22.0], None),
    (12, 'مشروب غازي فيز اطعمة ٢٫٥ لتر', 27.5, 31.0, '٢٫٥ لتر', [2.0, 77.0, 29.0, 22.0], None),
    (13, 'جود فرانس ايلو كاتشب ٤٠٠ جم', 34.99, 40.0, '٤٠٠ جرام', [34.0, 77.0, 30.0, 22.0], None),
    (14, 'شهرزاد بامية ممتازة ٤٠٠ جم', 22.5, 26.0, '٤٠٠ جرام', [66.0, 77.0, 31.0, 22.0], None),
]
for (idx, nm, pr, old, sz, box, note) in _p02:
    d = dict(name=nm, price=pr, old=old, cat='بقالة', box=box, note=note)
    if sz: d['size'] = sz
    if not sz: d['unit_off'] = True
    P[(2, idx)] = d

# ===== ص٣: لحوم وألبان وبقالة =====
_p03 = [
    (1, 'باسا فيلية احمر ١ كيلو', 112.99, 125.0, '١ كجم', [2, 1.5, 29, 23], None),
    (2, 'برجر بقري', 199.99, 216.0, '١ كجم', [34, 1.5, 30, 23], 'الطباعة: برجر بقري سعر الكيلو'),
    (3, 'بط العابد مجمد', 114.99, 124.0, '١ كجم', [66, 1.5, 31, 23], 'الطباعة: بط العابد مجمد سعر الكيلو'),
    (4, 'عبور لاند جبنة بيضاء طبيعي ٥٠٠ جم', 78.99, 85.0, '٥٠٠ جرام', [2, 27, 29, 23], 'الطباعة: عبور لاند جبن تتراباك طبيعين ٥٠٠ جم'),
    (5, 'براميلي جبنة سادة', 217.99, 232.0, '١ كجم', [34, 27, 30, 23], 'الطباعة: براميلي سادة/فلفل سعر الكيلو — نوعين بسعر واحد'),
    (6, 'براميلي جبنة فلفل', 217.99, 232.0, '١ كجم', [34, 27, 30, 23], 'الطباعة: براميلي سادة/فلفل سعر الكيلو — نوعين بسعر واحد'),
    (7, 'سي فود ذهب ٨٠٠ جرام', 104.99, 120.0, '٨٠٠ جرام', [66, 27, 31, 23], None),
    (8, 'عدس اصفر', 50.99, 60.0, '١ كجم', [2, 52, 29, 23], 'الطباعة: عدس اصفر سعر الكيلو'),
    (9, 'كمون ناعم ١٢٥ جم', 40.99, 47.5, '١٢٥ جرام', [34, 52, 30, 23], 'الطباعة: كمون ناعم او حصي ١٢٥ جم — شكلين بسعر واحد'),
    (10, 'كمون حصي ١٢٥ جم', 40.99, 47.5, '١٢٥ جرام', [34, 52, 30, 23], 'الطباعة: كمون ناعم او حصي ١٢٥ جم — شكلين بسعر واحد'),
    (11, 'فلفل اسود ناعم ٥٠ جم', 54.99, 62.0, '٥٠ جرام', [66, 52, 31, 23], 'الطباعة: فلفل اسود ناعم او حصي ٥٠ جم — شكلين بسعر واحد'),
    (12, 'فلفل اسود حصي ٥٠ جم', 54.99, 62.0, '٥٠ جرام', [66, 52, 31, 23], 'الطباعة: فلفل اسود ناعم او حصي ٥٠ جم — شكلين بسعر واحد'),
    (13, 'مخلل بلدي', 24.99, 32.0, '١ كجم', [2, 77, 29, 22], 'الطباعة: مخلل بلدي سعر الكيلو'),
    (14, 'مكرونة لمتنا انواع ١ كيلو', 28.75, 35.0, '١ كجم', [34, 77, 30, 22], None),
    (15, 'فول تدميس', 51.99, 60.0, '١ كجم', [66, 77, 31, 22], 'الطباعة: فول تدميس سعر الكيلو'),
]
for (idx, nm, pr, old, sz, box, note) in _p03:
    P[(3, idx)] = dict(name=nm, price=pr, old=old, cat='بقالة', size=sz, box=box, note=note)

# ===== ص٤: ألبان ومخبوزات ومناديل =====
_p04 = [
    (1, 'جبنة ميكس الاسراء ٥٠٠ جرام', 70.99, 82.0, '٥٠٠ جرام', [2, 1.5, 29, 22], None, False),
    (2, 'موزاريلا الاسراء مبشورة ٢٠٠ جم', 31.99, 37.0, '٢٠٠ جرام', [34, 1.5, 30, 22], None, False),
    (3, 'موزاريلا الاسراء مبشورة ١ كيلو', 131.99, 147.0, '١ كجم', [66, 1.5, 31, 22], None, False),
    (4, 'موزاريلا الاسراء طبيعي ١ كيلو', 158.99, 180.0, '١ كجم', [2.0, 27.5, 94.0, 20.0], None, False),
    (5, 'ماركيز بسبوسة ٤٥٠ جم', 23.75, 26.0, '٤٥٠ جرام', [2, 51, 29, 23], None, False),
    (6, 'ماندولين ويفر', 64.99, 120.0, '', [34, 51, 30, 23], None, True),
    (7, 'لبن بخيره ١ كيلو', 41.5, 44.0, '١ كجم', [66, 51, 31, 23], None, False),
    (8, 'اوكسجين اوتوماتيك ٩ كيلو', 494.99, 560.0, '٩ كجم', [2, 76, 29, 23], None, False),
    (9, 'مناديل سحب برستيج ٤٨٠ منديل ٣ قطع', 79.99, 93.0, '٤٨٠ منديل', [34, 76, 30, 23], 3, False),
    (10, 'مناديل فاين للمطبخ ٦ رول ٤ طبقات', 64.99, 75.0, '٦ رول', [66, 76, 31, 23], 6, False),
]
for (idx, nm, pr, old, sz, box, pk, uoff) in _p04:
    d = dict(name=nm, price=pr, old=old, cat='بقالة', box=box)
    if sz: d['size'] = sz
    if pk: d['pack'] = pk
    if uoff: d['unit_off'] = True
    P[(4, idx)] = d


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
        r['id'] = 'halal-wk-p%02d-%02d' % (page, idx)
        r['flyer'] = FLYER; r['namePrinted'] = ''
        r['printedDiscount'] = None; r['printedSavings'] = None
        r['sizeNote'] = d.get('note'); r['packCount'] = d.get('pack')
        sv, su, ub, ut, up = unit_calc(d.get('size', ''), d['price'])
        if d.get('unit_off'):
            sv = su = ub = ut = up = None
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
        data = [o for o in data if not str(o.get('id', '')).startswith('halal-wk-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['size'], r['unitPrice'])
