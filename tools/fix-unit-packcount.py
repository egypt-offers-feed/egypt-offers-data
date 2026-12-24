#!/usr/bin/env python3
"""Recompute unitPrice on the pack total for rows whose sizeValue is per-pack."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_total import classify, expected_unit_price

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'offers.json')
rows = json.load(open(p, encoding='utf-8'))
changed = []
for r in rows:
    pc = r.get('packCount') or 1
    if pc <= 1 or not r.get('unitPrice') or not r.get('sizeValue'):
        continue
    if classify(r) != 'per-pack':
        continue
    exp = expected_unit_price(r)
    if exp is None or abs(r['unitPrice'] - exp) < 0.01:
        continue
    changed.append((r['id'], r['name'], r['unitPrice'], exp))
    r['unitPrice'] = exp
print('rows to fix:', len(changed))
for i, n, old, new in changed:
    print('  %-24s %-46s %s -> %s' % (i, n[:46], old, new))
if len(sys.argv) > 1 and sys.argv[1] == '--apply':
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(rows, f, ensure_ascii=False, separators=(',', ':'))
    print('written')
