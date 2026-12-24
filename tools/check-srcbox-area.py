#!/usr/bin/env python3
"""Reject srcBox values that frame a fragment of the printed card instead of the card.

Rule: a box whose area is under 60% of its page's median card area shows part of the
item only (a bottle with no price, a price tag with no product). The page median is
taken over boxes of area >= 150 on pages that have at least 3 of them.

tools/srcbox-area-baseline.txt holds two kinds of line:

  <id>                       legacy baseline row, still to be reviewed
  <id>  # مقبول — <reason>   reviewed and accepted, never fails the check

Accepted rows are single small products (one bottle, one carton) on pages whose median
card is a multi-item pack. Widening them to reach the median makes the box hold the
neighbour card's price tag, which is the worse defect, so they are accepted as they are
and reported by count instead of as open. Anything not listed at all fails the check.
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

def read_base(path=BASE):
    legacy, accepted = set(), set()
    for line in open(path, encoding='utf-8'):
        s=line.strip()
        if not s or s.startswith('#'): continue
        if '#' in s:
            ident=s.split('#',1)[0].strip()
            if ident: accepted.add(ident)
        else:
            legacy.add(s)
    return legacy, accepted

def main():
    rows=json.load(open('offers.json'))
    bad=violations(rows)
    legacy, accepted=read_base()
    known=legacy|accepted
    new={i:v for i,v in bad.items() if i not in known}
    stale=sorted(known-set(bad))
    n_acc=len([i for i in bad if i in accepted])
    n_leg=len([i for i in bad if i in legacy])
    print(f'{len(bad)} boxes under 60% of their page median: {n_acc} بوكس صغير مقبول, {n_leg} legacy, {len(new)} open')
    for n,(i,v) in enumerate(list(new.items())[:20],1): print(f'  NEW {n} of {len(new)}',i,v)
    if stale: print(f'  {len(stale)} baseline rows no longer violate (remove them from {BASE})')
    if new: sys.exit(1)

if __name__=='__main__': main()
