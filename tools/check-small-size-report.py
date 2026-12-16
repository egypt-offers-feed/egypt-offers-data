#!/usr/bin/env python3
"""Report-only: small packs (under 100 g/ml) that carry a very high per-unit price.

Why: the ٥/٠ digit family does not only produce absurd numbers, it produces them in
one place - small packs. On 16 Dec 2026 fourteen Fathalla rows were misread
(٩٠->٥٠, ٢٠٠->٢٠, ٢٥٠->٥٠, ٢٥٠->٦٥) and every one of them sat under 100 g/ml with a
per-kilo price in the thousands. check-size-ranges catches the row only once the
number looks impossible; this list reviews the zone where the misread is born.

It never fails a build: exit code is always 0. It prints the rows a human should
look at, smallest packs first, so the review is five minutes not an hour.

Usage: python3 tools/check-small-size-report.py [offers.json] [--limit N]
"""
import json
import sys

SMALL = 100.0     # g or ml
HIGH = 2500.0     # per kg or per litre


def main(path='offers.json', *rest):
    limit = 30
    if '--limit' in rest:
        limit = int(rest[list(rest).index('--limit') + 1])
    with open(path, encoding='utf-8') as fh:
        doc = json.load(fh)
    rows = doc if isinstance(doc, list) else doc.get('offers', doc.get('rows', []))
    hits = []
    small = 0
    for r in rows:
        sv, su = r.get('sizeValue'), str(r.get('sizeUnit') or '')
        up = r.get('unitPrice')
        if not sv or su not in ('g', 'ml') or float(sv) >= SMALL:
            continue
        small += 1
        if up is not None and float(up) > HIGH:
            hits.append(r)
    hits.sort(key=lambda r: -float(r['unitPrice']))
    print('%d rows under %g g/ml; %d of them above %g per unit - review these by eye'
          % (small, SMALL, len(hits), HIGH))
    for r in hits[:limit]:
        print('  %-28s %-14s %-52s size=%-12s unitPrice=%-9.2f price=%s  page=%s'
              % (r.get('id'), str(r.get('store'))[:14], str(r.get('name'))[:52],
                 str(r.get('size')), float(r['unitPrice']), r.get('price'), r.get('srcPage')))
    if len(hits) > limit:
        print('  ... %d more' % (len(hits) - limit))
    return 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:]))
