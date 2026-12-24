#!/usr/bin/env python3
"""printedDiscount is a printed PERCENTAGE. Some stores print the saving as an EGP amount.

Owner's rule, 16 December 2026: `printedDiscount` carries the percentage printed on the
badge and nothing else. A badge that prints an amount ("Discount 40.00 EGP") is a saving,
not a percentage, and writing 40 into printedDiscount makes the site show "40% off" on a
2.6% difference. Such a row must not be pushed.

For every row that carries printedDiscount:

  amount   A = oldPrice - price        (EGP)
  percent  B = (oldPrice - price) / oldPrice * 100

  basket A_amount    printedDiscount == A  and != B   -> ERROR: the badge is an amount
  basket B_percent   printedDiscount == B (integer rounding allowed) -> fine
  basket C_neither   matches neither                 -> WARNING: the badge contradicts the
                                                        two prices; look at the card
  basket ambiguous   matches both (small numbers)     -> WARNING: cannot tell from numbers

Usage:

  python3 tools/check-printed-discount.py                  # offers.json
  python3 tools/check-printed-discount.py path/to/batch.json
  python3 tools/check-printed-discount.py --quiet

Exit status: 1 when any row is in basket A_amount, else 0.
"""
import json
import sys
import collections

AMOUNT_TOL = 0.02      # EGP; the badge is printed to the piastre
PERCENT_TOL = 1.0      # points; the badge is an integer percentage


def rows_of(path):
    doc = json.load(open(path, encoding='utf-8'))
    if isinstance(doc, dict):
        doc = doc.get('offers') or doc.get('rows') or []
    return doc


def classify(row):
    price, old = row.get('price'), row.get('oldPrice')
    if price is None or old in (None, 0):
        return 'no_prices', None, None
    pd = row.get('printedDiscount')
    try:
        pd = float(pd)
    except (TypeError, ValueError):
        return 'not_a_number', None, None
    a = round(old - price, 2)
    b = round((old - price) / old * 100, 2)
    is_amount = abs(pd - a) <= AMOUNT_TOL
    is_percent = abs(pd - b) <= PERCENT_TOL
    if is_amount and is_percent:
        return 'ambiguous', a, b
    if is_amount:
        return 'A_amount', a, b
    if is_percent:
        return 'B_percent', a, b
    return 'C_neither', a, b


def main(argv):
    quiet = '--quiet' in argv
    paths = [a for a in argv[1:] if not a.startswith('-')] or ['offers.json']
    failed = False
    for path in paths:
        rows = rows_of(path)
        with_pd = [r for r in rows if r.get('printedDiscount') not in (None, '')]
        baskets = collections.defaultdict(list)
        for r in with_pd:
            kind, a, b = classify(r)
            baskets[kind].append((r, a, b))
        print('%s: %d rows, %d carry printedDiscount' % (path, len(rows), len(with_pd)))
        for kind in ('A_amount', 'C_neither', 'ambiguous', 'not_a_number', 'no_prices'):
            group = baskets.get(kind) or []
            if not group:
                continue
            stores = collections.Counter(r.get('store') for r, _, _ in group).most_common()
            print('  %-12s %3d  %s' % (kind, len(group), stores))
            if quiet and kind == 'A_amount':
                continue
            for n, (r, a, b) in enumerate(group[:10], 1):
                print('     %d of %d  %-24s price=%-9s oldPrice=%-9s printedDiscount=%-6s amount=%-8s percent=%-6s %s'
                      % (n, len(group), r.get('id'), r.get('price'), r.get('oldPrice'), r.get('printedDiscount'),
                         a, b, (r.get('name') or '')[:34]))
        if baskets.get('A_amount'):
            failed = True
            print('  FAIL: %d row(s) print an EGP amount in printedDiscount' % len(baskets['A_amount']))
        if not baskets.get('C_neither') and not baskets.get('ambiguous'):
            print('  ok: every printedDiscount matches the percentage between the two prices')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
