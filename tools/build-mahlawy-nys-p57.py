#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٥٧: Rivoli Beauty (ريشولي) — ٦ كروت.
الكتالوج: ٣١ ديسمبر ٢٠٢٦ ← ٦ يناير ٢٠٢٧. البناء إضافي فقط (لا full replacement).
ملاحظات القراءة:
- كل كارت فيه أكتر من عبوة في الصورة وعدد العبوات مش مطبوع صريح → المقاس المطبوع بس (قاعدة «المقاس يبقى الإجمالي»)، وسعر الوحدة محسوب على المقاس المطبوع، والعدد مذكور في sizeNote.
- كارت ٢ (بادي سبلاش ٦٦٫٩٩): المقاس المطبوع ٢٥٠ مل (اتقرأ بمقارنة مباشرة مع كارت ٣ اللي مطبوع ٢٦٠ مل).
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
    [5.0, 48.6, 28.3, 14.5],    # 1 hand soap 450 ml
    [37.2, 48.6, 26.1, 14.5],   # 2 body splash 66.99
    [68.8, 48.6, 27.7, 14.5],   # 3 body splash 149.99
    [4.4, 72.9, 28.9, 14.5],    # 4 shower gel 3 L
    [37.2, 72.9, 26.1, 14.5],   # 5 shower gel 2 L
    [68.8, 72.9, 27.7, 14.5],   # 6 shower gel 1 L
]

# (idx, name, price, cat, size, note)
ROWS = [
    (1, 'ريشولي صابون سائل تنظيف اليدين ٤٥٠ مل', 51.99, PRS, '٤٥٠ مل',
     'الطباعة: «ريشولي صابون سائل تنظيف اليدين ٤٥٠ مل»؛ عبوتين في الصورة بدون عدد مطبوع صريح → سعر الوحدة على المقاس المطبوع'),
    (2, 'ريشولي بادي سبلاش ٢٥٠ مل (أنواع)', 66.99, PRS, '٢٥٠ مل',
     'الطباعة: «ريشولي بادي سبلاش ٢٥٠ مل (أنواع)»؛ ٣ عبوات بدون عدد مطبوع صريح → سعر الوحدة على المقاس المطبوع'),
    (3, 'ريشولي بادي سبلاش ٢٦٠ مل (أنواع)', 149.99, PRS, '٢٦٠ مل',
     'الطباعة: «ريشولي بادي سبلاش ٢٦٠ مل (أنواع)»؛ ٣ عبوات (ميدنايت أوبسيشن / باشونيت شارم / ليت نايت شيمر) بدون عدد مطبوع صريح → بدون سعر وحدة'),
    (4, 'ريشولي صابون سائل للاستحمام ٣ لتر (أنواع)', 216.99, PRS, '٣ لتر',
     'الطباعة: «ريشولي صابون سائل للاستحمام ٣ لتر (أنواع)»؛ عبوتين في الصورة بدون عدد مطبوع صريح → سعر الوحدة على المقاس المطبوع'),
    (5, 'ريشولي صابون سائل للاستحمام ٢ لتر (أنواع)', 164.99, PRS, '٢ لتر',
     'الطباعة: «ريشولي صابون سائل للاستحمام ٢ لتر (أنواع)»؛ عبوتين في الصورة بدون عدد مطبوع صريح → سعر الوحدة على المقاس المطبوع'),
    (6, 'ريشولي صابون سائل للاستحمام ١ لتر (أنواع)', 91.99, PRS, '١ لتر',
     'الطباعة: «ريشولي صابون سائل للاستحمام ١ لتر (أنواع)»؛ عبوتين في الصورة بدون عدد مطبوع صريح → سعر الوحدة على المقاس المطبوع'),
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
        r['srcPage'] = '%s/p57' % DIR
        r['flyerFile'] = '%s/p57.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 57
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p57-%02d' % i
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
            print(r['id'], r['name'], r['price'], r['size'], r['srcBox'])
