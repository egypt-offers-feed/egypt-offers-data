#!/usr/bin/env python3
"""Every offer row's `store` must be a store that exists in stores.json.

Why: the Spinneys extra-weekly rows (17 Dec 2026) were written with store
"سبينيز" while stores.json calls the store "سبينس". The site builds one tab per
store name it sees, so the 33 rows would have produced a phantom store with no
page and no logo. Cheap check, run before every upload.

Usage
  python3 tools/check-store-names.py            # repo offers.json
  python3 tools/check-store-names.py --file X   # another offers file
Exit 1 and name the offending stores when any row uses a name stores.json does not have.
"""
import json,sys,os,collections
here=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path=os.path.join(here,'offers.json')
a=sys.argv[1:]
if '--file' in a: path=a[a.index('--file')+1]
known={s['store'] for s in json.load(open(os.path.join(here,'stores.json'),encoding='utf-8'))['stores']}
rows=json.load(open(path,encoding='utf-8'))
bad=collections.Counter(r.get('store') for r in rows if r.get('store') not in known)
missing=collections.Counter(r.get('store') for r in rows if not r.get('store'))
for k,v in bad.items(): print(f'UNKNOWN STORE {k!r}: {v} rows (not in stores.json)')
for k,v in missing.items(): print(f'MISSING STORE field: {v} rows')
print(f'{len(rows)} rows checked, {sum(bad.values())+sum(missing.values())} with a store name stores.json does not have, {len(known)} known stores')
sys.exit(1 if (bad or missing) else 0)
