#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم — عرض البيض ليومين (two-day-egg-offers) — ١ ← ٢ يناير ٢٠٢٧ — ٤ صفحات.
كل صفحة كارت واحد: سعر كبير + سعر قديم مشطوب + شارة «وفّر ٪NN» + اسم الصنف تحته.
الكروت ٤ كلها بيض ٣٠ بيضة (عبوة ٣٠)."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيم'
DIR = 'magazines/bim-egypt/two-day-egg-offers'
URL = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/two-day-egg-offers'
START, END = '2027-01-01', '2027-01-02'
DATE_TEXT = '١ يناير ٢٠٢٧ — ٢ يناير ٢٠٢٧ (عرض لمدة ٤٨ ساعة)'
GROC = 'بقالة'

# (name, price, oldPrice, category, size, printedDiscount%)
P = {
 (1,1): ('ديريا بيض أبيض ٣٠ بيضة', 118.95, 136.95, GROC, '٣٠ بيضة', 13),
 (2,1): ('ديريا بيض أحمر ٣٠ بيضة', 127.95, 147.95, GROC, '٣٠ بيضة', 14),
 (3,1): ('بيلي بيلي بيض أبيض ٣٠ بيضة', 124.95, 146.50, GROC, '٣٠ بيضة', 15),
 (4,1): ('بيلي بيلي بيض أحمر ٣٠ بيضة', 134.95, 158.95, GROC, '٣٠ بيضة', 15),
}
PACK = {(1,1): 30, (2,1): 30, (3,1): 30, (4,1): 30}
# «وفّر NN جنيه» المطبوعة في شارة الكارت (بالجنيه، مش نسبة)
SAV = {(1,1): 18.00, (2,1): 20.00, (3,1): 21.50, (4,1): 24.00}
# ص٣ وص٤ مطبوع فيهم وزن العبوة ١٨٠-٢٠٠ جم جنب عدد البيض — المقاس مسجّل عدد بيض
SN = {(3,1): 'الطباعة: ٣٠ بيضة ١٨٠-٢٠٠ جم — المقاس مسجّل ٣٠ بيضة', (4,1): 'الطباعة: ٣٠ بيضة ١٨٠-٢٠٠ جم — المقاس مسجّل ٣٠ بيضة'}
# [x, y, w, h] نسب مئوية — كارت واحد في كل صفحة
BOXES = {
 (1,1): [8.0, 12.0, 84.0, 72.0], (2,1): [8.0, 12.0, 84.0, 72.0],
 (3,1): [8.0, 12.0, 84.0, 72.0], (4,1): [8.0, 12.0, 84.0, 72.0],
}

def build():
    out = []
    for (page, idx) in sorted(P):
        name, price, old, cat, size, pdisc = P[(page, idx)]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = cat; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = list(BOXES[(page, idx)]); r['pageNo'] = page; r['srcWeb'] = URL
        r['id'] = 'bim-egg-p%02d-%02d' % (page, idx)
        r['flyer'] = 'two-day-egg-offers'
        r['namePrinted'] = ''
        r['printedDiscount'] = pdisc
        r['printedSavings'] = SAV.get((page, idx))
        r['sizeNote'] = SN.get((page, idx))
        r['packCount'] = PACK.get((page, idx)); r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        out.append(r)
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('bim-egg-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['printedDiscount'], r['discountCalc'], r['packCount'])
