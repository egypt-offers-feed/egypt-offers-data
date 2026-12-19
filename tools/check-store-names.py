#!/usr/bin/env python3
"""Every offer row's `store` must be a store the site actually serves.

Why: the site builds its store tabs from the store names inside the offers
(`new Set(offers.map(o => o.store))`, site/js/model.js ~line 632), not from
stores.json. So one misspelled store name becomes a phantom store with no page
and no logo. That happened on 17 Dec 2026: 33 Spinneys rows said "سبينيز" while
stores.json says "سبينس".

Which list counts as known: the repo's stores.json is the data repo's own
directory, but the file the site serves (`/data/stores.json`) can be ahead of it
- on 17 Dec 2026 it had 20 stores including "الراية ماركت", which the repo file
did not have yet. A guard that only read the repo file therefore failed on a
store the site serves fine. So the known set is the union of the repo file and
the served file, and the guard says out loud when the two disagree.

Usage
  python3 tools/check-store-names.py             # repo stores.json + served list
  python3 tools/check-store-names.py --file X    # another offers file
  python3 tools/check-store-names.py --offline   # repo stores.json only
Exit 1 only when a row's store name is in neither list, or is missing.
A store in the served list but not in the repo file is reported as a warning
(the repo directory is behind), not a failure.
"""
import json,sys,os,collections,urllib.request

here=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args=sys.argv[1:]
offers_path=os.path.join(here,'offers.json')
if '--file' in args: offers_path=args[args.index('--file')+1]
offline='--offline' in args

def names(doc):
    st=doc.get('stores',doc) if isinstance(doc,dict) else doc
    if isinstance(st,dict): st=list(st.values())
    out=set()
    for x in st:
        if isinstance(x,dict):
            v=x.get('store') or x.get('name')
            if v: out.add(v.strip())
        elif isinstance(x,str): out.add(x.strip())
    return out

repo_path=os.path.join(here,'stores.json')
repo=names(json.load(open(repo_path,encoding='utf-8')))
served=set()
live_note='not read (--offline)'
if not offline:
    try:
        req=urllib.request.Request('https://awfar.pages.dev/data/stores.json',headers={'User-Agent':'store-name-guard'})
        served=names(json.loads(urllib.request.urlopen(req,timeout=10).read().decode('utf-8')))
        live_note=f'{len(served)} stores'
    except Exception as e:
        live_note=f'unreachable ({type(e).__name__})'

known=repo|served
rows=json.load(open(offers_path,encoding='utf-8'))
bad=collections.Counter()
blank=0
for r in rows:
    s=(r.get('store') or '').strip()
    if not s: blank+=1
    elif s not in known: bad[s]+=1
for k,v in sorted(bad.items(),key=lambda kv:-kv[1]):
    print(f'UNKNOWN STORE {k!r}: {v} rows - not in stores.json nor on the site')
if blank: print(f'MISSING STORE field: {blank} rows')
behind=sorted(served-repo)
ahead=sorted(repo-served)
# A store the site serves but the repo file does not list is the 19 December bug:
# 32 هايبر إيجل rows with no directory row here, so the next deploy of this file
# would drop the store's details. Reported as a failure when those rows exist.
rows_here=collections.Counter((r.get('store') or '').strip() for r in rows)
behind_with_rows={k:rows_here[k] for k in behind if rows_here.get(k)}
if behind_with_rows:
    print(f'STORE IN OFFERS BUT NOT IN REPO stores.json: {behind_with_rows} - add the row here')
if behind and not behind_with_rows:
    print(f'note: served but not in repo stores.json: {behind} (repo directory behind; not a failure)')
if ahead: print(f'note: in repo stores.json but not served yet: {ahead}')
print(f'{len(rows)} rows checked, {sum(bad.values())+blank} with a store name the site does not know, '
      f'{len(known)} known stores (repo {len(repo)}, served {live_note})')
sys.exit(1 if (bad or blank or behind_with_rows) else 0)
