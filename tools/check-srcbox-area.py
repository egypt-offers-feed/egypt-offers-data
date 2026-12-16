#!/usr/bin/env python3
"""Reject srcBox values that frame a fragment of the printed card instead of the card.

Rule: a box whose area is under 60% of its page's median card area shows part of the
item only (a bottle with no price, a price tag with no product). The page median is
taken over boxes of area >= 150 on pages that have at least 3 of them.

Rows that were already wrong when the rule was introduced are listed in
tools/srcbox-area-baseline.txt so the build stays green while they are fixed page by
page. The file may only shrink: a row that no longer violates is reported as stale and
should be deleted from it. Any violation not in the baseline fails the check.
"""
import json, statistics, sys
from collections import defaultdict

BASE='tools/srcbox-area-baseline.txt'
RATIO=0.60
MINAREA=150.0

def violations(rows):
    by=defaultdict(list)
    for r in rows:
        b=r.get('srcBox')
        if b and len(b)==4: by[r.get('flyerFile')].append(r)
    out={}
    for page,v in by.items():
        big=[r['srcBox'][2]*r['srcBox'][3] for r in v if r['srcBox'][2]*r['srcBox'][3]>=MINAREA]
        if len(big)<3: continue
        m=statistics.median(big)
        for r in v:
            a=r['srcBox'][2]*r['srcBox'][3]
            if a < RATIO*m: out[r['id']]=(page,round(a,1),round(m,1))
    return out

def main():
    rows=json.load(open('offers.json'))
    bad=violations(rows)
    base=set(l.strip() for l in open(BASE) if l.strip() and not l.startswith('#'))
    new={i:v for i,v in bad.items() if i not in base}
    stale=sorted(base-set(bad))
    print(f'{len(bad)} boxes under 60% of their page median, {len(new)} not in the baseline')
    for i,v in list(new.items())[:20]: print('  NEW',i,v)
    if stale: print(f'  {len(stale)} baseline rows no longer violate (remove them from {BASE})')
    if new: sys.exit(1)

if __name__=='__main__': main()
