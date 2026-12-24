#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fix: bassem-ny-p58-13 / -23 stored the PER-PACK size (١٤٠ جم) with packCount null,
so the unit price was computed on one pack (٧١٣٫٥٧/كجم) instead of the two packs the
card prints («140 جم X 2»).

Print checked on p58 by zoom: both cards print 140 جم X 2 at 99.90.
Fix: sizeValue 280 (2 x 140), packCount 2, unitPrice 99.90 / 0.28 = 356.79.
The size text stays as printed: «١٤٠ جم × ٢».
"""
import json, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(HERE, 'offers.json')
TARGETS = {'bassem-ny-p58-13', 'bassem-ny-p58-23'}

data = json.load(open(P, encoding='utf-8'))
fixed = []
for r in data:
    if r['id'] not in TARGETS:
        continue
    assert r['sizeUnit'] == 'g', r['id']
    assert r['sizeValue'] == 140.0, (r['id'], r['sizeValue'])
    assert r['packCount'] in (None, 1), (r['id'], r['packCount'])
    r['sizeValue'] = 280.0
    r['packCount'] = 2
    r['unitPrice'] = round(r['price'] / 0.28, 2)
    fixed.append((r['id'], r['price'], r['sizeValue'], r['packCount'], r['unitPrice']))

assert len(fixed) == len(TARGETS), fixed
with open(P, 'w', encoding='utf-8') as f:
    f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
print('rows', len(data))
for f_ in fixed:
    print('fixed', f_)
