#!/usr/bin/env python3
"""Guard: a mixed package (two different products, one price) carries no unit
price and says so in sizeNote. Rule from main, 25 Dec 2026."""
import json, os, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = json.load(open(os.path.join(root, 'offers.json'), encoding='utf-8'))
rows = rows if isinstance(rows, list) else rows['offers']
by = {r['id']: r for r in rows}
ids = [l.strip() for l in open(os.path.join(root, 'tools', 'mixed-packages.txt'), encoding='utf-8')
       if l.strip() and not l.startswith('#')]
bad = []
for i in ids:
    r = by.get(i)
    if not r:
        continue
    if r.get('unitPrice') is not None or r.get('unitBasis'):
        bad.append((i, 'unit price %s / basis %s' % (r.get('unitPrice'), r.get('unitBasis'))))
    if not str(r.get('sizeNote') or '').startswith('باكدج'):
        bad.append((i, 'sizeNote does not start with باكدج: %r' % (r.get('sizeNote'),)))
print('%d mixed packages checked, %d problems' % (len(ids), len(bad)))
for i, why in bad:
    print('  %-24s %s' % (i, why))
sys.exit(1 if bad else 0)
