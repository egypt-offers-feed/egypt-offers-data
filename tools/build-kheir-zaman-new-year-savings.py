#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""خير زمان — عروض رأس السنة (kheir-zaman/new-year-savings) — ١←١٥ يناير ٢٠٢٧ — ٧ صفحات.
فورمات الكارت: دايرة حمرا «وفّر X ج» + صورة + الاسم والمقاس + السعر القديم مشطوب + سعر كبير.
الشارة بالجنيه (مش نسبة) → printedSavings، وprintedDiscount فاضي."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'خير زمان'
DIR = 'magazines/kheir-zaman/new-year-savings'
URL = 'https://www.wowdeals.me/eg/kheir-zaman/catalogs/new-year-savings'
START, END = '2027-01-01', '2027-01-15'
DATE_TEXT = '١ يناير ٢٠٢٧ — ١٥ يناير ٢٠٢٧'
DAIRY = 'ألبان وأجبان'

# (name, price, oldPrice, saveEGP, category, size, sizeValue, sizeUnit, unitPrice)
P = {
 (1,1): ('جبن جوده ماينز ٢٥٠ جرام', 105.00, 138.25, 33.25, DAIRY, '٢٥٠ جرام', 250.0, 'g', 420.00),
 (1,2): ('سمن الأسكندريه ٧٠٠ جرام', 40.99, 640.99, 600.00, DAIRY, '٧٠٠ جرام', 700.0, 'g', 58.56),
 (1,4): ('جبن مطبوخة كاريبي بالشيدر - قشطة - بالرومى كوب ٥٠٠ جرام', 120.00, 154.99, 34.99, DAIRY, '٥٠٠ جرام', 500.0, 'g', 240.00),
 (1,5): ('جبن شيدر أحمر ٢٥٠ جرام', 123.75, 200.00, 76.25, DAIRY, '٢٥٠ جرام', 250.0, 'g', 495.00),
 (1,6): ('جبن شيدر أفانتى أنواع ٢٥٠ جرام', 77.25, 94.50, 17.25, DAIRY, '٢٥٠ جرام', 250.0, 'g', 309.00),
}
COLS = [(1.0, 32.0), (34.0, 32.0), (66.5, 31.5)]
ROWS = [(18.5, 31.0), (51.0, 30.0)]

def box(idx):
    # idx = position on the 3x2 grid (1..6)
    c = (idx - 1) % 3; r = (idx - 1) // 3
    x, w = COLS[c]; y, h = ROWS[r]
    return [x, y, w, h]

def build():
    out = []
    for (page, idx) in sorted(P):
        name, price, old, save, cat, size, sv, su, up = P[(page, idx)]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = cat; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = box(idx); r['pageNo'] = page; r['srcWeb'] = URL
        r['id'] = 'kz-ny-p%02d-%02d' % (page, idx)
        r['flyer'] = 'new-year-savings'
        r['namePrinted'] = ''
        r['printedDiscount'] = None
        r['printedSavings'] = float(save) if save else None
        r['packCount'] = None
        r['unitPrice'] = float(up) if up else None
        if up:
            r['sizeValue'] = sv; r['sizeUnit'] = su; r['unitBasis'] = 'كجم'; r['unitType'] = 'وزن'
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        out.append(r)
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('kz-ny-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        for r in rows: print(r['id'], r['name'], r['price'], r['oldPrice'], r['printedSavings'], r['unitPrice'], r['srcBox'])
