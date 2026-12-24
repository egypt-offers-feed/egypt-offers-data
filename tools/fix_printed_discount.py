#!/usr/bin/env python3
"""Drop printedDiscount when the printed % contradicts the two prices by >2 points.

Rule (main, 24 Dec 08:19): tolerance is 1 point, since printed %s are rounded.
Any row whose
printedDiscount differs from (oldPrice-price)/oldPrice*100 by more than 1 point
loses printedDiscount; both prices stay untouched. discountCalc is refreshed too.

Usage:
  python3 tools/fix_printed_discount.py            # dry run
  python3 tools/fix_printed_discount.py --apply    # write offers.json
As a module: normalize(rows) -> list of (id, printed, calc)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 1.0


def normalize(rows):
    changed = []
    for r in rows:
        pd = r.get('printedDiscount')
        p, o = r.get('price'), r.get('oldPrice')
        if pd is None or not o or p is None or o <= p:
            continue
        calc = round((o - p) * 100.0 / o, 1)
        if r.get('discountCalc') != calc:
            r['discountCalc'] = calc
        if abs(pd - calc) > TOL:
            r.pop('printedDiscount')
            changed.append((r.get('id'), pd, calc))
    return changed


if __name__ == '__main__':
    path = os.path.join(HERE, '..', 'offers.json')
    data = json.load(open(path, encoding='utf-8'))
    ch = normalize(data)
    print('rows with printedDiscount removed: %d' % len(ch))
    for c in ch:
        print('  %s printed=%s calc=%s' % c)
    if ch and '--apply' in sys.argv:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('written')
