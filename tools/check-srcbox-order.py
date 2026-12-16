#!/usr/bin/env python3
"""Review aid (not a build gate). Flags srcBox rows that are likely pointing at the
wrong printed card - a defect the area guard cannot see, because such a box can be
the right size and still show another item's product and price.

Signals, per page, using the row order in offers.json:
  1. reorder      : y decreases as you go down the row list.
  2. no-top-row   : the first band starts below y=32, i.e. nothing points at the top third
                    of the page (this is what a whole-page one-band-down shift looks like).
  3. footer-band  : the last band starts at y>=85 (phone number / website strip).
  4. x-order      : inside one band the distinct x values are not monotonic.
Multi-variant offers legitimately share a box, so duplicate boxes are not flagged.
Exit code is always 0; this prints a review queue.
"""
import json, sys, collections

TOL_Y = 2.0
BAND = 3.0

def main(path='offers.json'):
    rows = json.load(open(path))
    pages = collections.OrderedDict()
    for r in rows:
        b = r.get('srcBox')
        if not b or len(b) != 4:
            continue
        pages.setdefault(r.get('flyerFile') or r.get('srcPage') or '?', []).append(r)
    flagged_pages = 0
    total = 0
    for pg, rs in pages.items():
        flags = []
        for i in range(1, len(rs)):
            y0, y1 = rs[i-1]['srcBox'][1], rs[i]['srcBox'][1]
            if y1 < y0 - TOL_Y:
                flags.append((rs[i]['id'], 'y goes back %.1f -> %.1f' % (y0, y1)))
        bands = []
        for r in rs:
            y = r['srcBox'][1]
            if bands and abs(y - bands[-1][0]) <= BAND:
                bands[-1][1].append(r)
            else:
                bands.append([y, [r]])
        if bands and bands[0][0] > 32:
            flags.append((bands[0][1][0]['id'], 'first band starts at y=%.1f (nothing in the top third)' % bands[0][0]))
        if bands and bands[-1][0] >= 85:
            flags.append((bands[-1][1][0]['id'], 'last band at y=%.1f looks like the footer strip' % bands[-1][0]))
        for _, grp in bands:
            xs = sorted({round(r['srcBox'][0], 1) for r in grp})
            if len(xs) < 3:
                continue
            diffs = [xs[i]-xs[i-1] for i in range(1, len(xs))]
            if not (all(d > 0 for d in diffs) or all(d < 0 for d in diffs)):
                flags.append((grp[0]['id'], 'x values not monotonic in band: %s' % xs))
        if flags:
            flagged_pages += 1
            total += len(flags)
            print('== %s (%d rows)' % (pg.split('/')[-1], len(rs)))
            for cid, msg in flags:
                print('   %-18s %s' % (cid, msg))
    print('\n%d pages checked, %d pages flagged, %d flags' % (len(pages), flagged_pages, total))

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'offers.json')
