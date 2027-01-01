#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كل صف لازم يكون اسم متجره منسوخ من stores.json بالحرف.
main, ١ يناير ٧:٤٠ ص: «اسم المتجر في أي صف جديد ياخده من stores.json بالنسخ مش من الفلاير.»
"""
import json, os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(p):
    with open(p, encoding='utf-8') as f: return json.load(f)
offers_path = os.path.join(HERE, 'build', 'data', 'offers.json')
if not os.path.exists(offers_path): offers_path = os.path.join(HERE, 'offers.json')
offers = load(offers_path); stores = load(os.path.join(HERE, 'stores.json'))['stores']
names = {s['store'] for s in stores}
bad = {}
for o in offers:
    st = o.get('store')
    if st not in names: bad[st] = bad.get(st, 0) + 1
if bad:
    print('store-name-guard: REFUSED — أسماء متاجر مش في stores.json')
    for st, n in sorted(bad.items(), key=lambda kv: -kv[1]):
        print('  %s — %d صف' % (st, n))
    sys.exit(1)
print('store-name-guard: ok — %d صف · %d متجر كلهم منسوخين من stores.json' % (len(offers), len({o.get('store') for o in offers})))
