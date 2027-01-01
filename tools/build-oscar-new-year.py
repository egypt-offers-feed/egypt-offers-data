#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""أوسكار جراند — عروض رأس السنة ٣١ ديسمبر ٢٠٢٦ – ٧ يناير ٢٠٢٧ (٧٢ صفحة)."""
import json, os, sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'أوسكار جراند'
SLUG = 'oscar-grand-stores/new-year-offers'
DIR = 'magazines/oscar-grand-stores/new-year-offers'
START, END = '2026-12-31', '2027-01-07'
DATETEXT = '٣١ ديسمبر ٢٠٢٦ – ٧ يناير ٢٠٢٧'
SRCWEB = 'https://www.wowdeals.me/eg/oscar-grand-stores/catalogs/new-year-offers'
FLYER = 'new-year-offers'
MEAT = 'لحوم ودواجن'
FRUIT = 'خضار وفاكهة'
DAIRY = 'ألبان وأجبان'
FISH = 'أسماك'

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


# ===== ص٥: لحوم مستوردة، كل صنف ١ كجم =====
_p05 = [
    (1, 'استاجنوف بقري برازيلي ١ك', 379.95, None, [58.0, 10.0, 36.0, 20.0]),
    (2, 'مكعبات ستيك بقري برازيلي ١ك', 379.95, None, [8.0, 16.0, 30.0, 21.0]),
    (3, 'مفروم بقري قليل الدسم برازيلي ١ك', 374.95, None, [39.0, 37.0, 27.0, 22.0]),
    (4, 'صوابع بقري برازيلي ١ك', 394.95, None, [10.0, 63.0, 33.0, 23.0]),
    (5, 'كتف بتلو بالعظم استرالي ١ك', 309.95, None, [55.0, 64.0, 37.0, 23.0]),
]
for (idx, nm, pr, old, box) in _p05:
    P[(5, idx)] = dict(name=nm, price=pr, old=old, cat=MEAT, size='١ كجم', box=box)


# ===== ص٦: دواجن طازجة =====
_p06 = [
    (1, 'شهد دجاحة كاملة ١٠٠٠/١١٠٠ ١ك', 194.95, None, '١ كجم', [3.0, 3.0, 38.0, 22.0]),
    (2, 'رومي كامل ١ك', 261.95, None, '١ كجم', [57.0, 8.0, 40.0, 22.0]),
    (3, 'بط البالد فريش ١ك', 121.95, None, '١ كجم', [36.0, 35.0, 27.0, 15.0]),
    (4, 'شهد أوراك دجاج بالعظم ١ك', 139.95, None, '١ كجم', [66.0, 38.0, 31.0, 13.0]),
    (5, 'أوراك دجاج بالعظم ١ك', 92.95, None, '١ كجم', [7.0, 51.0, 32.0, 13.5]),
    (6, 'وردي فيليه دجاج ١ك', 319.95, None, '١ كجم', [37.0, 65.5, 29.0, 13.5]),
    (7, 'شهد كبد وقوانص دجاج ٥٠٠جم', 52.95, None, '٥٠٠ جم', [6.0, 69.5, 28.0, 14.0]),
    (8, 'وردي شيش طاووق ١ك', 282.95, None, '١ كجم', [62.0, 82.0, 34.0, 15.0]),
]
for (idx, nm, pr, old, sz, box) in _p06:
    P[(6, idx)] = dict(name=nm, price=pr, old=old, cat=MEAT, size=sz, box=box)


# ===== ص٨: جاهز للطهي =====
_p08 = [
    (1, 'فاهيتا دجاج ١ك', 279.95, None, '١ كجم', [17.0, 13.0, 27.0, 12.0]),
    (2, 'اوراك دجاج متبل للشوي ١ك', 154.95, None, '١ كجم', [63.0, 9.0, 29.0, 10.0]),
    (3, 'شيش طاووق متبل شرقي ١ك', 279.95, None, '١ كجم', [8.0, 38.0, 27.0, 9.5]),
    (4, 'شاورما لحم متبلة ١ك', 469.95, None, '١ كجم', [65.0, 43.0, 29.0, 9.5]),
    (5, 'كفتة سجق بقري فاخر ١ك', 419.95, None, '١ كجم', [44.0, 59.0, 26.0, 10.0]),
    (6, 'حواشي لحمة', 54.95, None, '١ قطعة', [16.0, 69.0, 26.0, 9.0]),
    (7, 'سجق بقري فاخر ١ك', 414.95, None, '١ كجم', [64.0, 82.0, 29.0, 9.0]),
]
for (idx, nm, pr, old, sz, box) in _p08:
    P[(8, idx)] = dict(name=nm, price=pr, old=old, cat=MEAT, size=sz, box=box)


# ===== ص٤: لحوم طازجة =====
_p04 = [
    (1, 'تي بون استيك بقري ١ك', 524.95, None, '١ كجم', [7.0, 20.0, 28.0, 12.0]),
    (2, 'مكعبات بقري للخضار ١ك', 439.95, None, '١ كجم', [62.0, 22.0, 30.0, 12.0]),
    (3, 'فوندو بقري ١ك', 514.95, None, '١ كجم', [35.0, 40.0, 29.0, 10.0]),
    (4, 'مفروم بقري ١ك', 429.95, None, '١ كجم', [65.0, 44.0, 29.0, 10.0]),
    (5, 'استيك انتركونت بقري ١ك', 514.95, None, '١ كجم', [8.0, 56.0, 30.0, 10.0]),
    (6, 'شورت ريبس بقري ١ك', 384.95, None, '١ كجم', [15.0, 67.0, 30.0, 11.0]),
    (7, 'رقبة وست بقري ١ك', 466.95, None, '١ كجم', [62.0, 67.0, 30.0, 11.0]),
]
for (idx, nm, pr, old, sz, box) in _p04:
    P[(4, idx)] = dict(name=nm, price=pr, old=old, cat=MEAT, size=sz, box=box)


# ===== ص٩: أسماك طازجة =====
_p09 = [
    (1, 'بلطي سوبر كبير ١ك', 85.95, 99.95, '١ كجم', [67.1, 9.8, 27.2, 9.0]),
    (2, 'بوري سوبر كبير ١ك', 234.95, 264.95, '١ كجم', [10.5, 24.3, 28.1, 9.8]),
    (3, 'دنيس ١ك', 674.95, 759.95, '١ كجم', [40.5, 42.0, 28.1, 9.0]),
    (4, 'قاروص ١ك', 664.95, 734.95, '١ كجم', [3.7, 57.3, 29.1, 9.0]),
    (5, 'جمبري اماراتي ٣٠-٢٠ ١ك', 689.95, 769.95, '١ كجم', [68.3, 57.3, 28.3, 9.0]),
    (6, 'فليلة بلطي ١ك', 264.95, 289.95, '١ كجم', [36.6, 70.6, 27.7, 9.0]),
    (7, 'جندوفلي اكسرا ١ك', 134.95, 154.95, '١ كجم', [8.9, 82.0, 27.7, 9.0]),
    (8, 'سبيط كبير ١ك', 569.95, 599.95, '١ كجم', [65.5, 82.4, 29.4, 9.4]),
]
for (idx, nm, pr, old, sz, box) in _p09:
    P[(9, idx)] = dict(name=nm, price=pr, old=old, cat=MEAT, size=sz, box=box)


# ===== ص١٠: فواكه طازجة =====
_p10 = [
    (1, 'ابو فروة ١ك', 159.95, 179.95, '١ كجم', [9.0, 18.0, 28.0, 10.0]),
    (2, 'موز بلدي ١ك', 34.95, 39.95, '١ كجم', [60.0, 9.0, 29.0, 10.0]),
    (3, 'ماما برتقال بصر ٢ك', 59.95, 69.95, '٢ كجم', [60.0, 30.0, 29.0, 9.5]),
    (4, 'بيكو فراولة البنا ٧٥٠ جم', 49.95, 59.95, '٧٥٠ جم', [13.0, 41.0, 28.0, 9.5]),
    (5, 'يوسفي بلدي ١ك', 34.95, 44.95, '١ كجم', [40.0, 62.0, 25.0, 9.5]),
    (6, 'الانانس سكرى ١ك', 239.95, 284.95, '١ كجم', [12.0, 82.0, 26.0, 10.0]),
    (7, 'تفاح ايطالي احمر ١ك', 89.95, 99.95, '١ كجم', [62.0, 82.0, 29.0, 10.0]),
]
for (idx, nm, pr, old, sz, box) in _p10:
    P[(10, idx)] = dict(name=nm, price=pr, old=old, cat=FRUIT, size=sz, box=box)


# ===== ص١١: خضار طازجة =====
_p11 = [
    (1, 'بسلة خضراء ١ك', 53.95, 67.45, '١ كجم', [7.0, 15.5, 39.0, 17.0]),
    (2, 'جزر أصفر ١ك', 27.95, 33.45, '١ كجم', [59.0, 14.0, 30.5, 18.0]),
    (3, 'طيبة محشي مشكل ٦٠٠ جم', 57.95, 84.95, '٦٠٠ جم', [28.0, 38.0, 46.0, 19.0]),
    (4, 'لينا تمر مجدول مطوق ١ك', 339.95, 398.95, '١ كجم', [10.0, 61.5, 34.0, 18.5]),
    (5, 'افوكادو مستورد ١ك', 209.95, 234.95, '١ كجم', [60.0, 64.0, 30.0, 19.0]),
]
for (idx, nm, pr, old, sz, box) in _p11:
    P[(11, idx)] = dict(name=nm, price=pr, old=old, cat=FRUIT, size=sz, box=box)


# ===== ص١٢: ديليكاتيسن — أجبان ٢٥٠ جم =====
_p12 = [
    (1, 'اوسكار جبنة هانفيا قريش فاخرة ٢٥٠جم', 29.95, 34.95, '٢٥٠ جم', DAIRY, [10.0, 13.5, 27.0, 16.5]),
    (2, 'ماچ ديري ملح خفيف طبيعي ٢٥٠جم', 67.45, 74.95, '٢٥٠ جم', DAIRY, [66.0, 12.0, 28.0, 18.0]),
    (3, 'جبنه جوده هولندي ٢٥٠جم', 119.95, 126.45, '٢٥٠ جم', DAIRY, [37.0, 30.5, 32.0, 18.5]),
    (4, 'جبنة ريكفور دنماركي ٢٥٠جم', 142.45, 149.95, '٢٥٠ جم', DAIRY, [9.0, 45.0, 27.0, 16.0]),
    (5, 'جبنة امتثال فرنسي ٢٥٠جم', 174.95, 196.25, '٢٥٠ جم', DAIRY, [65.0, 45.0, 29.0, 16.0]),
    (6, 'شيدر ابيض ايرلندي ٢٥٠جم', 92.45, 102.45, '٢٥٠ جم', DAIRY, [37.0, 58.0, 27.0, 17.0]),
    (7, 'جبنه مطبوخ مدخنه ٢٥٠جم', 154.95, 181.25, '٢٥٠ جم', DAIRY, [10.0, 73.0, 27.0, 17.0]),
    (8, 'لحم كابوريا ٢٥٠جم', 129.95, 147.45, '٢٥٠ جم', FISH, [65.0, 72.0, 29.0, 17.0]),
]
for (idx, nm, pr, old, sz, cat, box) in _p12:
    P[(12, idx)] = dict(name=nm, price=pr, old=old, cat=cat, size=sz, box=box)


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
        r['id'] = 'oscar-ny-p%02d-%02d' % (page, idx)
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
        data = [o for o in data if not str(o.get('id', '')).startswith('oscar-ny-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['size'], r['unitPrice'])
