#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر بنده — عروض الموالح (citrus festival) — ١ ← ٧ يناير ٢٠٢٧ أو حتى نفاد الكمية — ٢٢ صفحة.
كل صفحة كارت واحد: صورة + سعر على اليمين. p01 غلاف."""
import json, os, re, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'هايبر بنده'
SLUG = 'hyper-panda/citrus-festival'
DIR = 'magazines/' + SLUG
URL = 'https://www.wowdeals.me/eg/hyper-panda/catalogs/citrus-festival'
START, END = '2027-01-01', '2027-01-07'
DATE_TEXT = '١ يناير ٢٠٢٧ — ٧ يناير ٢٠٢٧ أو حتى نفاد الكمية'
PRODUCE = 'خضار وفاكهة'; DRINKS = 'مشروبات'

# (name, price, oldPrice, category, size, printedDiscount%)
P = {
 (2,1):  ('برتقال بسرة ١ كجم', 13.95, 32.95, PRODUCE, '١ كجم', 58),
 (3,1):  ('برتقال عصير ١ كجم', 14.95, 44.95, PRODUCE, '١ كجم', 67),
 (4,1):  ('برتقال سكرى ١ كجم', 14.95, 29.95, PRODUCE, '١ كجم', 50),
 (5,1):  ('يوسفي ١ كجم', 19.95, 28.95, PRODUCE, '١ كجم', 31),
 (6,1):  ('يوسفي موركيت ١ كجم', 17.95, 34.95, PRODUCE, '١ كجم', 49),
 (7,1):  ('فروتيلا برتقال بلدي ٢ كجم شبكة', 54.95, 62.95, PRODUCE, '٢ كجم شبكة', 13),
 (8,1):  ('فروتيلا جريب فروت احمر ٢ كجم شبكة', 49.95, 69.95, PRODUCE, '٢ كجم شبكة', 29),
 (9,1):  ('فروتيلا يوسفي ميراف ٢ كجم شبكة', 59.95, 84.95, PRODUCE, '٢ كجم شبكة', 29),
 (10,1): ('كلمنتينا ١ كجم', 14.95, 27.95, PRODUCE, '١ كجم', 47),
 (11,1): ('جريب فروت اصفر أو أحمر ١ كجم', 14.95, 24.95, PRODUCE, '١ كجم', 40),
 (12,1): ('فروتيلا ليمون اضاليا ١ كجم شبك', 25.95, 59.95, PRODUCE, '١ كجم شبك', 57),
 (13,1): ('ليمون بلدي ١ كجم', 24.95, 41.95, PRODUCE, '١ كجم', 41),
 (14,1): ('ليمون اضاليا ١ كجم', 14.95, 32.95, PRODUCE, '١ كجم', 55),
 (15,1): ('ديلي عصير برتقال طبيعي ١ لتر', 61.95, 76.95, DRINKS, '١ لتر', 19),
 (16,1): ('ديلي عصير برتقال طبيعي ٢٩٠ مل', 24.95, 30.95, DRINKS, '٢٩٠ مل', 19),
 (17,1): ('ديلي عصير برتقال محلي طبيعي ١ لتر', 61.95, 76.95, DRINKS, '١ لتر', 19),
 (18,1): ('مزارع دينا عصير ليمون نعناع ٨٥٠ مل', 56.95, None, DRINKS, '٨٥٠ مل', None),
 (19,1): ('ديلي عصير برتقال محلي طبيعي ٢٩٠ مل', 24.95, 30.95, DRINKS, '٢٩٠ مل', 19),
 (20,1): ('مزارع دينا عصير ليمون نعناع ٢٥٠ مل', 21.95, None, DRINKS, '٢٥٠ مل', None),
 (21,1): ('مزارع دينا عصير برتقال ٨٥٠ مل', 72.95, None, DRINKS, '٨٥٠ مل', None),
 (22,1): ('مزارع دينا عصير برتقال ٢٥٠ مل', 27.95, None, DRINKS, '٢٥٠ مل', None),
}
# كارت واحد لكل صفحة: [x, y, w, h] بالنسبة المئوية
BOX = [3.0, 15.0, 96.0, 55.0]

def build():
    out = []
    for (page, idx) in sorted(P):
        name, price, old, cat, size, pdisc = P[(page, idx)]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'until_stock'; r['category'] = cat; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = list(BOX); r['pageNo'] = page; r['srcWeb'] = URL
        r['id'] = 'panda-citrus-p%02d-%02d' % (page, idx)
        r['flyer'] = 'citrus-festival'
        r['namePrinted'] = ''
        r['printedDiscount'] = pdisc
        r['printedSavings'] = None
        r['packCount'] = None; r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        r['availabilityNote'] = 'حتى نفاد الكمية'
        compact = size.replace(' ', '').replace('\u00a0', '')
        if compact in ('١كجم', '١كجمشبك'):
            r['unitPrice'] = float(price); r['unitBasis'] = 'كجم'; r['unitType'] = 'وزن'
            r['sizeUnit'] = 'g'; r['sizeValue'] = 1000.0
        elif compact in ('١لتر',):
            r['unitPrice'] = float(price); r['unitBasis'] = 'لتر'; r['unitType'] = 'حجم'
            r['sizeUnit'] = 'ml'; r['sizeValue'] = 1000.0
        out.append(r)
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('panda-citrus-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
        for r in rows[:3] + rows[-2:]:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['size'], r['printedDiscount'], r.get('unitPrice'))
