#!/usr/bin/env python3
"""Fail when a srcBox cannot be a crop of the page it points at.

srcBox is (x, y, width, height) in percent of the page image, for every row and
every store. The one bug this catches is a row written as (x0, y0, x1, y1):
its third and fourth numbers are page positions, so x+width or y+height runs
past 100 and the crop falls off the page. A box written (x0, y0, x1, y1) that
still fits inside 100 looks exactly like a valid (x, y, w, h) box, so this
check cannot see it; open the crop before trusting such a row.

Usage: python3 tools/check-srcbox.py [offers.json]
Exit 0 clean, 1 on any violation.
"""
import json
import sys

PAGE = 100.0
TOL = 0.5          # rounding slack on the far edge
MIN_SIDE = 0.5     # a box thinner than half a percent crops to nothing


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'offers.json'
    with open(path, encoding='utf-8') as f:
        rows = json.load(f)

    bad = []
    checked = 0
    for r in rows:
        b = r.get('srcBox')
        if b is None:
            continue
        checked += 1
        rid = r.get('id', '?')
        if not isinstance(b, list) or len(b) != 4 or not all(isinstance(n, (int, float)) for n in b):
            bad.append((rid, b, 'not four numbers'))
            continue
        x, y, w, h = b
        if min(x, y, w, h) < 0 or max(x, y, w, h) > PAGE:
            bad.append((rid, b, 'a number outside 0..100'))
        elif w < MIN_SIDE or h < MIN_SIDE:
            bad.append((rid, b, 'width or height too small to crop'))
        elif x + w > PAGE + TOL or y + h > PAGE + TOL:
            bad.append((rid, b, 'x+width or y+height runs past the page: written as x0,y0,x1,y1?'))

    print(f'{checked} rows with srcBox checked, {len(bad)} bad')
    for rid, b, why in bad:
        print(f'  {rid} {b}  {why}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
