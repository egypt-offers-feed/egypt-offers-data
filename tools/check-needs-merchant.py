#!/usr/bin/env python3
"""Keep needs-merchant-check.json honest.

That file is the one number the owner is given: «فيه N صف محتاج تأكيد من المتجر».
A list like that rots in two ways — an entry stays after its row was fixed or
deleted, and an entry arrives with no reason. Both make the number wrong, and a
wrong number is the one thing the list cannot afford.

ERROR   an id in the list is not in offers.json (the row was fixed or removed:
        delete the entry in the same commit)
ERROR   an entry is missing kind / what / reason, or kind or what is not one of
        the allowed values
ERROR   the same id appears twice

Usage: python3 tools/check-needs-merchant.py [offers.json] [needs-merchant-check.json]
"""
import json, sys

KINDS = {'contradiction', 'unreadable'}
WHATS = {'count', 'size', 'weight', 'price', 'name'}


def main():
    args = sys.argv[1:]
    offers_path = args[0] if len(args) > 0 else 'offers.json'
    list_path = args[1] if len(args) > 1 else 'needs-merchant-check.json'
    ids = {r['id'] for r in json.load(open(offers_path, encoding='utf-8'))}
    entries = json.load(open(list_path, encoding='utf-8'))
    errors, seen = [], set()
    for e in entries:
        rid = e.get('id')
        if rid not in ids:
            errors.append((rid, 'not in offers.json any more — remove the entry'))
        if rid in seen:
            errors.append((rid, 'listed twice'))
        seen.add(rid)
        if e.get('kind') not in KINDS:
            errors.append((rid, 'kind must be one of %s' % sorted(KINDS)))
        if e.get('what') not in WHATS:
            errors.append((rid, 'what must be one of %s' % sorted(WHATS)))
        if not (e.get('reason') or '').strip():
            errors.append((rid, 'no reason written'))
    for rid, msg in errors:
        print('ERROR', (rid, msg))
    n = len(entries)
    c = sum(1 for e in entries if e.get('kind') == 'contradiction')
    print('%d rows need merchant confirmation (%d contradiction, %d unreadable), %d errors'
          % (n, c, n - c, len(errors)))
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
