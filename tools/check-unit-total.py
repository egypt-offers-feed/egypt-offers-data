#!/usr/bin/env python3
"""Guard: a row whose sizeValue is the PER-PACK size must price the unit on the
pack total (sizeValue x packCount), never on one pack alone.

Only rows where the print itself shows 'size x count' are judged, so rows that
already store the pack total (e.g. "100 ml x 2" with sizeValue 200) pass.
Exit 1 when any row fails.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_total import classify, expected_unit_price, near

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'offers.json')
rows = json.load(open(p, encoding='utf-8'))
rows = rows if isinstance(rows, list) else rows['offers']
bad = []
for r in rows:
    pc = r.get('packCount') or 1
    if pc <= 1 or not r.get('unitPrice') or not r.get('sizeValue'):
        continue
    if classify(r) != 'per-pack':
        continue
    exp = expected_unit_price(r)
    if exp is None or not near(r['unitPrice'], exp):
        bad.append((r, exp))
print('%d rows checked, %d with a per-pack sizeValue priced on one pack only' % (len(rows), len(bad)))
for r, exp in bad:
    print('  %-24s %-50s price %s pc %s sv %s%s unitPrice %s should be %s'
          % (r['id'], r['name'][:50], r['price'], r.get('packCount'), r.get('sizeValue'),
             r.get('sizeUnit'), r['unitPrice'], exp))
sys.exit(1 if bad else 0)
