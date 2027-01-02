#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٥٨: CARE & MORE (كير اند مور) + تريو برو + فيبيكس + جليسويد + مان زون + شيف كود — ١٠ كروت Black Friday.
الكتالوج: ٣١ ديسمبر ٢٠٢٦ ← ٦ يناير ٢٠٢٧. البناء إضافي فقط (لا full replacement).
قواعد مطبَّقة: كل كارت فيه عدد عبوات مطبوع (عرض قطعتين/٢ قطعه) = صف واحد بـpackCount وبدون سعر وحدة.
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

# حدود الكروت على الطبعة (٪ من الصفحة)
BOXES = [
    [3.5, 43.0, 26.0, 15.0],    # 1 care&more hand soap pump+refill
    [30.0, 43.0, 21.5, 15.0],   # 2 care&more roll on 2 pcs
    [51.5, 43.0, 21.0, 15.0],   # 3 care&more complete care set
    [73.0, 43.0, 22.0, 15.0],   # 4 care&more body lotion
    [15.0, 60.5, 32.0, 14.0],   # 5 trio pro roll on 2 pcs
    [48.0, 60.5, 31.5, 14.0],   # 6 vibex roll on
    [79.5, 60.5, 19.5, 14.0],   # 7 glysolid cream
    [16.0, 79.5, 31.0, 16.0],   # 8 man zone fiber gel
    [49.5, 79.5, 30.0, 16.0],   # 9 shave code shaving cream 2 pcs
    [81.5, 79.5, 17.5, 16.0],   # 10 trio pro hand soap 2 pcs
]

# (idx, name, price, cat, size, note, packCount)
ROWS = [
    (1, 'كير اند مور صابون سائل للايدي (بامب + غيار) ٣٥٠ مل', 69.99, PRS, '٣٥٠ مل',
     'الطباعة: «كير اند مور صابون سائل للايدي (بامب+غيار) ٣٥٠ مل»؛ عبوتين (بامب + غيار) → packCount ٢ بدون سعر وحدة', 2),
    (2, 'كير اند مور رول اون (أنواع) ٥٠ مل', 79.99, PRS, '٥٠ مل',
     'الطباعة: «كير اند مور رول اون (أنواع) (عرض قطعتين) ٥٠ مل» → packCount ٢ بدون سعر وحدة', 2),
    (3, 'كير اند مور مجموعة العناية المتكاملة (لوشن + مقشر للقدمين + جل)', 174.99, PRS, '',
     'الطباعة: «كير اند مور (لوشن+مقشر للقدمين+جل) العناية المتكاملة»؛ ٣ منتجات بدون مقاس مطبوع → المقاس فاضي وبدون سعر وحدة', 3),
    (4, 'كير اند مور لوشن للجسم (أنواع) ١٠٠ مل', 59.99, PRS, '١٠٠ مل',
     'الطباعة: «كير اند مور لوشن للجسم (أنواع) ١٠٠ مل»', None),
    (5, 'تريو برو رول اون (عرض ٢ قطعه) ٥٠ مل', 59.99, PRS, '٥٠ مل',
     'الطباعة: «تريو برو رول اون (عرض ٢ قطعه) ٥٠ مل» → packCount ٢ بدون سعر وحدة', 2),
    (6, 'فيبيكس رول اون ٤٨ ساعه (هو وهي) ٥٠ مل', 66.99, PRS, '٥٠ مل',
     'الطباعة: «فيبيكس رول اون 48 ساعه (هو وهي) ٥٠ مل»؛ قطعتين (هو وهي) → packCount ٢ بدون سعر وحدة', 2),
    (7, 'جليسويد كريم للبشرة', 61.99, PRS, '',
     'الطباعة: «جليسويد كريم للبشرة ..مل + ١٠٠ مل» — الرقم الأول مقطوع عند حرف الكارت، فالمقاس الإجمالي غير مقروء → المقاس فاضي وبدون سعر وحدة؛ الطباعة بتدي عبوتين', 2),
    (8, 'مان زون فايبر جل (أنواع) ٢٥٠ مل', 41.99, PRS, '٢٥٠ مل',
     'الطباعة: «مان زون فايبر جل (انواع) ٢٥٠ مل»', None),
    (9, 'شيف كود كريم حلاقة (أنواع) (عرض ٢ قطعة)', 77.99, PRS, '',
     'الطباعة: «شيف كود كريم حلاقة (انواع) (عرض ٢ قطعة)»؛ بدون مقاس مطبوع → المقاس فاضي وبدون سعر وحدة', 2),
    (10, 'تريو برو صابون سائل للايدي (عرض ٢ قطعه)', 104.99, PRS, '',
     'الطباعة: «تريو برو صابون سائل للايدي (عرض ٢ قطعه)»؛ بدون مقاس مطبوع → المقاس فاضي وبدون سعر وحدة', 2),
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
        r['srcPage'] = '%s/p58' % DIR
        r['flyerFile'] = '%s/p58.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 58
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p58-%02d' % i
        r['flyer'] = 'new-year-offers-el-mahlawy-mart-ville'
        r['namePrinted'] = ''
        r['printedDiscount'] = None
        r['printedSavings'] = None
        r['sizeNote'] = note
        r['packCount'] = pack
        sv, su, ub, ut, up = unit_calc(sz, pr)
        if pack:
            up = None
            ub = None
            ut = None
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
