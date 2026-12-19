#!/usr/bin/env python3
"""Review aid (not a build gate): two rows whose srcBoxes overlap by >=20% of the
smaller box cannot both be right - at least one is pointing at another item's card.
This is the hard signal for the "box on the wrong product" defect; the order heuristic
in check-srcbox-order.py is the soft one.

The threshold is 20% of the smaller box, the same as the site build's box-overlap-guard.
It was 35% until 19 December 2026, and at 35% it missed a real 21% pair on
supeco p03 (p03-05 / p03-06): the guard was not broken, its line was drawn too low.

Exact duplicate boxes are skipped (multi-variant offers legitimately share one cell),
so the pairs printed are containment/partial overlaps only.
Usage: python3 tools/check-srcbox-overlap.py [offers.json] [min_fraction]
"""
import json, sys, collections, os

def overlap(a, b):
    dx = min(a[0]+a[2], b[0]+b[2]) - max(a[0], b[0])
    dy = min(a[1]+a[3], b[1]+b[3]) - max(a[1], b[1])
    return max(0.0, dx) * max(0.0, dy)

def main(path='offers.json', minfrac=0.20):
    rows = json.load(open(path))
    pages = collections.defaultdict(list)
    for r in rows:
        b = r.get('srcBox')
        if b and len(b) == 4:
            pages[r.get('flyerFile') or r.get('srcPage') or '?'].append(r)
    base = set()
    # two files: our own list, and the build's list once it is handed over
    for bp in (os.path.join(os.path.dirname(__file__), 'srcbox-overlap-baseline.json'),
               os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                            'data', 'box-overlap-baseline.json')):
        if not os.path.exists(bp):
            continue
        doc = json.load(open(bp))
        if isinstance(doc, dict):
            doc = doc.get('pairs') or []
        for line in doc:
            if isinstance(line, str):
                if '|' not in line:
                    continue
                a, b = line.split('|')
            elif isinstance(line, dict):
                a, b = line['a'], line['b']
            else:
                a, b = line[0], line[1]
            base.add((a, b)); base.add((b, a))
    out = []
    samecell = 0
    for pg, rs in pages.items():
        for i in range(len(rs)):
            for j in range(i+1, len(rs)):
                a, b = rs[i]['srcBox'], rs[j]['srcBox']
                if a == b:
                    continue
                small = min(a[2]*a[3], b[2]*b[3])
                if small <= 0:
                    continue
                f = overlap(a, b) / small
                # two rows sharing one printed cell are one card, not a box on the
                # wrong card: the build's guard skips these the same way
                if f >= 0.98:
                    samecell += 1
                    continue
                if f >= minfrac:
                    out.append((f, pg, rs[i]['id'], rs[j]['id']))
    out.sort(reverse=True)
    ids = set()
    new = []
    for f, pg, a, b in out:
        ids.add(a); ids.add(b)
        known = (a, b) in base
        if not known:
            new.append((f, pg, a, b))
        print('%s %.2f  %-58s %s  %s' % ('KNOWN' if known else 'NEW  ', f, pg, a, b))
    print('\n%d pairs on %d pages, %d distinct rows (%d known, %d new), %d same-cell pairs skipped'
          % (len(out), len({o[1] for o in out}), len(ids), len(out) - len(new), len(new), samecell))
    return 1 if new else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else 'offers.json',
                  float(sys.argv[2]) if len(sys.argv) > 2 else 0.20))
