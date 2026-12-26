#!/usr/bin/env python3
"""codes.json entry-count guard.

Owner's order (main, 26 Dec 2026 20:05): the entry count fell 12 -> 7 and nobody recorded why. The cause was a
commit about offers.json productKeys (5a2899d) that carried a stale codes.json with it and silently deleted five
entries that had been added hours earlier. A count is not a good enough record on its own, so this guard works on
the entries themselves: an entry may only leave codes.json on purpose, by naming it under "removals" in
tools/codes-baseline.json with the reason, in the same commit. Adding entries needs no baseline edit.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, 'tools', 'codes-baseline.json')
CODES = os.path.join(ROOT, 'codes.json')


def ident(x):
    store = x.get('store') or (x.get('stores') or [''])[0]
    return '%s|%s|%s|%s' % (x.get('type'), x.get('bank'), x.get('code'), store)


def main():
    entries = json.load(open(CODES, encoding='utf-8'))['entries']
    cur = [ident(x) for x in entries]
    dups = sorted({i for i in cur if cur.count(i) > 1})
    if dups:
        print('codes-guard: REFUSED - two entries share one identity: %s' % ', '.join(dups))
        return 1
    base = json.load(open(BASE, encoding='utf-8'))
    ids = set(base.get('ids', []))
    rem = base.get('removals', {}) or {}
    missing = sorted(ids - set(cur) - set(rem))
    if missing:
        print('codes-guard: REFUSED - %d entr(ies) left codes.json with no recorded reason:' % len(missing))
        for m in missing:
            print('  - %s' % m)
        print('  removing one on purpose? name it under "removals" in tools/codes-baseline.json with the reason, in the same commit')
        return 1
    stale = [k for k in rem if k in set(cur)]
    if stale:
        print('codes-guard: REFUSED - a removal is recorded but the entry is still in codes.json: %s' % ', '.join(stale))
        return 1
    print('codes-guard: %d entries (baseline %d, recorded removals %d)' % (len(cur), len(ids), len(rem)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
