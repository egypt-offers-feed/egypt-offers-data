#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""سعودي ماركت — عروض رأس السنة (New Year) — ٢٨ ديسمبر ٢٠٢٦ ← ٩ يناير ٢٠٢٧ — ٧٧ صفحة."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'سعودي ماركت'
SLUG = 'seoudi-supermarket/new-year-offers'
DIR = 'magazines/' + SLUG
URL = 'https://www.wowdeals.me/eg/seoudi-supermarket'
START, END = '2026-12-28', '2027-01-09'
DATE_TEXT = '٢٨ ديسمبر ٢٠٢٦ — ٩ يناير ٢٠٢٧'
MEAT = 'لحوم باردة'; DAIRY = 'ألبان وأجبان'; OLIVE = 'معلبات وعطارة'; FISH = 'أسماك'

# (name, price, oldPrice, category, size)
P = {
 (3,1):  ('جبنة مدخنة هولندي ٢٥٠ جم', 154.95, 171.25, DAIRY, '٢٥٠ جم'),
 (3,2):  ('جبنة اسطنبولي ٢٥٠ جم', 48.75, None, DAIRY, '٢٥٠ جم'),
 (3,3):  ('جبنة شيدر بسطرمة ٢٥٠ جم', 102.95, None, DAIRY, '٢٥٠ جم'),
 (3,4):  ('جبنة شيدر افانتي انواع ٢٥٠ جم', 87.45, 97.49, DAIRY, '٢٥٠ جم'),
 (3,5):  ('ريتش صدور رومي مدخن ٢٥٠ جم', 111.95, 127.49, MEAT, '٢٥٠ جم'),
 (3,6):  ('ريتش بسطرمة فاخر ٢٥٠ جم', 219.95, 248.24, MEAT, '٢٥٠ جم'),
 (3,7):  ('بوشكان لبنة تركي ٢٥٠ جم', 84.95, 124.75, DAIRY, '٢٥٠ جم'),
 (3,8):  ('زيتون كالاماتا يوناني مخلي ٢٥٠ جم', 154.95, None, OLIVE, '٢٥٠ جم'),
 (3,9):  ('زيتون كالاماتا سوبر وادي فود ٢٥٠ جم', 67.95, None, OLIVE, '٢٥٠ جم'),
 (3,10): ('المتحدة بسطرمة بلدي بدون توم ٢٥٠ جم', 174.95, 199.99, MEAT, '٢٥٠ جم'),
 (3,11): ('سجق اسكندراني ٢٥٠ جم', 122.25, None, MEAT, '٢٥٠ جم'),
 (3,12): ('كابوريا رول احمر ٢٥٠ جم', 147.45, None, FISH, '٢٥٠ جم'),
 (3,13): ('فسيخ فيليه ٢٥٠ جم', 262.45, None, FISH, '٢٥٠ جم'),
 (3,14): ('زبدة صفراء سوسيسري ٢٥٠ جم', 106.25, None, DAIRY, '٢٥٠ جم'),
 (8,1):  ('برايد جبنة شيدر شرائح اق', 149.95, 200.00, DAIRY, ''),
 (8,2):  ('فرسانا جبنة شرائح اق انواع', 149.95, 200.00, DAIRY, ''),
 (8,3):  ('كرافت جبنة شيدر صفائح ٢٠٠ جم', 170.00, 220.00, DAIRY, '٢٠٠ جم'),
 (8,4):  ('بوك جبنة مثلثات ٤٠ اق', 429.95, 550.00, DAIRY, ''),
 (8,5):  ('بوك جبنة مثلثات ٨ اق', 89.95, 110.95, DAIRY, ''),
 (8,6):  ('بوك جبنة بالقشطة مربعات ١٢ اق', 234.95, 300.00, DAIRY, ''),
 (8,7):  ('بينار لبنة تركي ٣٧٠ جم', 174.95, 220.00, DAIRY, '٣٧٠ جم'),
 (8,8):  ('نادك جبنة كريمي زجاج ٥٠٠ جم', 420.00, 500.00, DAIRY, '٥٠٠ جم'),
 (8,9):  ('بوك جبنة كريمي / كرافت جبنة شيدر سكويز ٤٠٠ جم', 429.95, 500.00, DAIRY, '٤٠٠ جم'),
 (8,10): ('افانتي جبنة انواع ٤٠٠ جم', 127.00, 143.75, DAIRY, '٤٠٠ جم'),
 (8,11): ('لافاش جبنة كريمي انواع ٤٠٠ جم', 109.95, 130.00, DAIRY, '٤٠٠ جم'),
 (8,12): ('بوشكان لبنة تركي ٥٠٠ جم', 215.95, 280.95, DAIRY, '٥٠٠ جم'),
}

C1 = [0.050, 0.275]; C2 = [0.362, 0.278]; C3 = [0.665, 0.275]
R = {1: [0.242, 0.167], 2: [0.440, 0.145], 3: [0.602, 0.133], 4: [0.758, 0.139]}

BOXES = {
 (3,1): C1 + R[1], (3,2): C2 + R[1], (3,3): C3 + R[1], (3,4): C3 + R[1],
 (3,5): C1 + R[2], (3,6): C2 + R[2], (3,7): C3 + R[2],
 (3,8): C1 + R[3], (3,9): C2 + R[3], (3,10): C3 + R[3], (3,11): C3 + R[3],
 (3,12): C1 + R[4], (3,13): C2 + R[4], (3,14): C3 + R[4],
}
GRID = {8: ([0.050, 0.362, 0.665], [0.275, 0.278, 0.275],
            [0.236, 0.420, 0.602, 0.780], [0.168, 0.168, 0.133, 0.140])}

def box(idx, page=None):
    if (page, idx) in BOXES:
        b = BOXES[(page, idx)]   # [x, w, y, h]
        return [round(b[0]*100, 1), round(b[2]*100, 1), round(b[1]*100, 1), round(b[3]*100, 1)]
    xs, ws, ys, hs = GRID.get(page, GRID[8])
    r, c = divmod(idx - 1, 3)
    return [round(xs[c]*100, 1), round(ys[r]*100, 1), round(ws[c]*100, 1), round(hs[r]*100, 1)]

def build():
    out = []
    for (page, idx) in sorted(P):
        name, price, old, cat, size = P[(page, idx)]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = cat; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = box(idx, page); r['pageNo'] = page; r['srcWeb'] = URL
        r['id'] = 'seoudi-ny-p%02d-%02d' % (page, idx)
        r['flyer'] = 'seoudi-new-year-offers'
        r['namePrinted'] = ''
        r['printedDiscount'] = None
        r['packCount'] = None; r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        out.append(r)
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('seoudi-ny-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
