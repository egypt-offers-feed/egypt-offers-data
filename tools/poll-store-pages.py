#!/usr/bin/env python3
"""Hourly eye on the wowdeals store pages: alert on a catalogue we have no key for.

What it does
  Reads the 17 store pages on wowdeals (/eg/<store>), collects the catalogue
  slugs each page lists, and compares them with the keys in magazines/index.json.
  Anything listed on a store page that has no index key is reported as NEW, except a
  slug whose printed date is more than 3 days old (an edition we knowingly skipped).
  It only looks: it never adds a key, never touches offers.json, never writes
  into the repo.

  State and log live outside the repo (default /downloads/sb/store-poll/):
    seen.json  - slugs already alerted, so the same slug is not re-alerted hourly
                 (seeded on 17 Dec 2026 with the 47 unindexed slugs listed then, mostly
                 expired November and early-December editions: that run is the baseline)
    log.jsonl  - one line per alert, kept so a pattern is visible after a week

Stop rule
  A 429 or 503 from wowdeals stops the run immediately (exit 2) with no retry.
  A blocked account costs far more than a late edition.

Usage
  python3 tools/poll-store-pages.py                 # alert only on unseen slugs
  python3 tools/poll-store-pages.py --all           # list every unindexed slug
  python3 tools/poll-store-pages.py --state DIR     # other state directory
"""
import glob,json,os,re,sys,time,urllib.request,urllib.error,datetime as dt

here=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args=sys.argv[1:]
show_all='--all' in args
state_dir='/downloads/sb/store-poll'
if '--state' in args: state_dir=args[args.index('--state')+1]
os.makedirs(state_dir,exist_ok=True)
seen_path=os.path.join(state_dir,'seen.json')
log_path=os.path.join(state_dir,'log.jsonl')
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36'
TZ=dt.timezone(dt.timedelta(hours=2))

offers=json.load(open(os.path.join(here,'offers.json'),encoding='utf-8'))
index=json.load(open(os.path.join(here,'magazines/index.json'),encoding='utf-8'))

# store families: arabic store name -> wowdeals slug (from the rows' srcWeb)
family={}
for r in offers:
    m=re.match(r'https://www\.wowdeals\.me/eg/([a-z0-9-]+)/catalogs/',r.get('srcWeb') or '')
    if m and r.get('store'): family.setdefault(r['store'],m.group(1))
wow_slugs=sorted(set(family.values()))

# Main, 26 Dec: a store that reaches zero rows drops out of the row-derived list and is
# never checked again, so a new catalogue goes unnoticed. The polled list is the union of
# (a) the stores the rows name and (b) the stores magazines/index.json still names, read
# from each entry's srcWeb. No store outside those two lists is invented.
index_only=[]
for _k,_v in index.items():
    _v=_v or {}
    _m=re.match(r'https://www\.wowdeals\.me/eg/([a-z0-9-]+)/catalogs/',_v.get('srcWeb') or '')
    if not _m: continue
    _w=_m.group(1)
    if _w not in wow_slugs and _w not in index_only:
        index_only.append(_w)
        family.setdefault(_v.get('store') or _w,_w)
wow_slugs=sorted(set(wow_slugs)|set(index_only))

# A store with no rows and no index entry is in neither source above, so it would stay
# unwatched forever. stores.json is our own registry of the stores this feed covers, so a
# store listed there that has neither rows nor an index entry is polled too (Main, 26 Dec:
# «عشان يرجع للفحص»). Nothing outside that registry is added.
sleeping=[]
try:
    _st=json.load(open(os.path.join(here,'stores.json'),encoding='utf-8'))
    _items=_st['stores'] if isinstance(_st,dict) and 'stores' in _st else _st
except Exception:
    _items=[]
for _s in _items:
    if not isinstance(_s,dict): continue
    _slug=_s.get('slug'); _name=_s.get('store')
    if not _slug or _slug in wow_slugs: continue
    if _name in family: continue
    if any(_name==(v or {}).get('store') for v in index.values()): continue
    sleeping.append(_slug)
    family.setdefault(_name or _slug,_slug)
wow_slugs=sorted(set(wow_slugs)|set(sleeping))

# magazines folder -> wowdeals slug, learned from the slugs the two share
by_folder={}
for k,v in index.items():
    d=(v or {}).get('dir') or ''
    p=d.split('/')
    if len(p)>=3: by_folder.setdefault(p[1],set()).add(p[2])
folder_slugs={f:s for f,s in by_folder.items()}
mapping={}
for w in wow_slugs:
    best,score=None,0
    for f,s in folder_slugs.items():
        n=len(s)
        # overlap is checked after the pages are read; fall back to name similarity
        if w.replace('-egypt','')==f.replace('-market','').replace('-egypt',''): best,score=f,999
    if best: mapping[w]=best

def get(url,retry=True):
    req=urllib.request.Request(url,headers={'User-Agent':UA})
    try:
        return urllib.request.urlopen(req,timeout=25).read().decode('utf-8','replace')
    except urllib.error.HTTPError:
        raise
    except Exception:
        if not retry: raise
        time.sleep(4)          # one retry on a timeout/connection error, never on 429/503
        return get(url,retry=False)

# read every store page once, collecting slugs; learn folder mapping from real overlaps
pages={}
for w in wow_slugs:
    try:
        h=get(f'https://www.wowdeals.me/eg/{w}')
    except urllib.error.HTTPError as e:
        if e.code in (429,503):
            print(f'STOP {e.code} from wowdeals on /eg/{w} - no retry, stopping the poll')
            sys.exit(2)
        print(f'warn: {w} -> HTTP {e.code}')
        continue
    except Exception as e:
        print(f'warn: {w} -> {type(e).__name__}')
        continue
    pages[w]=sorted(set(re.findall(r'/eg/%s/catalogs/([a-z0-9-]+)'%re.escape(w),h)))

# learn folder mapping by overlap (folder slugs vs store page slugs)
for w,slugs in pages.items():
    if w in mapping: continue
    best,score=None,0
    for f,s in folder_slugs.items():
        n=len(s&set(slugs))
        if n>score: best,score=f,n
    if best and score>0: mapping[w]=best

def has_key(w,slug):
    f=mapping.get(w)
    if f and f'{f}/{slug}' in index: return True
    return any(k.endswith('/'+slug) for k in index)

seen=set()
if os.path.exists(seen_path):
    try: seen=set(json.load(open(seen_path,encoding='utf-8')))
    except Exception: seen=set()

# A live catalogue Main has looked at and said to leave is not proposed again every
# hour: declined.json holds those slugs ({"slug": "why"}). Deleting an entry puts the
# catalogue back in the alerts.
declined_path=os.path.join(state_dir,'declined.json')
declined={}
if os.path.exists(declined_path):
    try: declined=json.load(open(declined_path,encoding='utf-8'))
    except Exception: declined={}
if not isinstance(declined,dict): declined={}

now_dt=dt.datetime.now(TZ)
now=now_dt.isoformat(timespec='seconds')
MONTHS={'january':1,'february':2,'march':3,'april':4,'may':5,'june':6,'july':7,'august':8,
        'september':9,'october':10,'november':11,'december':12,
        'jan':1,'feb':2,'mar':3,'apr':4,'jun':6,'jul':7,'aug':8,'sep':9,'sept':9,'oct':10,'nov':11,'dec':12}
def slug_start(slug):
    m=re.search(r'(\d{1,2})-(?:to-\d{1,2}-)?([a-z]+)',slug)
    if not m: return None
    mon=MONTHS.get(m.group(2))
    if not mon: return None
    try: return dt.date(now_dt.year,mon,int(m.group(1)))
    except ValueError: return None

new=[]
for w,slugs in sorted(pages.items()):
    for slug in slugs:
        if has_key(w,slug): continue
        if slug in declined or f'{w}/{slug}' in declined: continue
        st=slug_start(slug)
        # a slug dated more than 3 days back is an old edition we knowingly skipped
        if st and (now_dt.date()-st).days>3: continue
        new.append({'at':now,'wowStore':w,'folder':mapping.get(w),'slug':slug,
                    'url':f'https://www.wowdeals.me/eg/{w}/catalogs/{slug}'})

def catalogue_ends(url):
    """Last printed date on the catalogue page, as yyyy-mm-dd, or None.

    The page prints the end in a table row ("| End Date | 16 Dec 2026 |"); that row
    is read first because it is the printed end band. Only when the row is missing
    does the page's newest yyyy-mm-dd stand in.
    """
    try:
        h=get(url,retry=False)
    except Exception:
        return None
    m=re.search(r'End Date[^|]{0,40}\|\s*(\d{1,2})\s+([A-Za-z]{3,9})\s+(20\d\d)',h)
    if m:
        mon=MONTHS.get(m.group(2).lower()[:3]+'' ) or MONTHS.get(m.group(2).lower())
        if mon:
            try: return dt.date(int(m.group(3)),mon,int(m.group(1))).isoformat()
            except ValueError: pass
    ds=re.findall(r'20\d\d-\d\d-\d\d',h)
    return max(ds) if ds else None

# Main, 23 Dec: a catalogue whose printed end date has passed is not proposed at all.
# Its end is read from its own page, and the slug is marked seen so the hourly run
# does not fetch it again.
alert=[]; expired=0
today=now_dt.date().isoformat()
for n in new:
    ends=catalogue_ends(n['url'])
    n['ends']=ends
    if ends and ends < today:
        seen.add(n['slug']); expired+=1; continue
    # A catalogue that is still live must be alerted on every run until it is built
    # or indexed, even if it was alerted before: seen only silences non-live slugs.
    if ends and ends >= today:
        alert.append(n); continue
    if not show_all and n['slug'] in seen: continue
    alert.append(n)
if expired:
    json.dump(sorted(seen),open(seen_path,'w',encoding='utf-8'),ensure_ascii=False)
for n in alert:
    with open(log_path,'a',encoding='utf-8') as f: f.write(json.dumps(n,ensure_ascii=False)+'\n')
still_live={n['slug'] for n in alert if n.get('ends') and n['ends']>=today}
if alert:
    json.dump(sorted(seen|{n['slug'] for n in alert}-still_live),open(seen_path,'w',encoding='utf-8'),ensure_ascii=False)

BUILDS={}
for bp in glob.glob(os.path.join(here,'tools','build-*.py')):
    try: BUILDS[os.path.basename(bp)]=open(bp,encoding='utf-8',errors='replace').read()
    except Exception: pass

def build_script(folder,slug):
    """Name of the build script that turns this catalogue into rows, or None."""
    needle=f'magazines/{folder}/{slug}'
    for name,txt in BUILDS.items():
        if needle in txt or (slug in txt and folder in txt): return name
    return None

ROWS={}
for r in offers:
    m=re.search(r'/catalogs/([a-z0-9-]+)\s*$',str(r.get('srcWeb') or ''))
    if m: ROWS[m.group(1)]=ROWS.get(m.group(1),0)+1

def rows_from(slug):
    """Offers already built from this catalogue slug (0 when it never became rows)."""
    return ROWS.get(slug,0)

# one line per poll in the log, so the index-only share of the list is visible if it moves
with open(log_path,'a',encoding='utf-8') as f:
    f.write(json.dumps({'at':now,'kind':'poll','storesInList':len(wow_slugs),'storesPolled':len(pages),
                        'fromIndexOnly':sorted(index_only),'fromStoresJsonOnly':sorted(sleeping),'cataloguesListed':sum(len(v) for v in pages.values())},
                       ensure_ascii=False)+'\n')

print(f'poll {now}: {len(pages)} store pages read ({len(index_only)} from the index only, {len(sleeping)} from stores.json only), {sum(len(s) for s in pages.values())} catalogues listed, '
      f'{len(new)} without an index key, {len(alert)} new since last alert, {expired} skipped as expired')
for n in alert:
    ends=n.get('ends')
    script=build_script(n.get('folder') or n['wowStore'],n['slug'])
    n['buildScript']=script
    with open(log_path,'a',encoding='utf-8') as f: f.write(json.dumps(n,ensure_ascii=False)+'\n')
    n['rows']=rows_from(n['slug'])
    print(f"NEW {n['wowStore']}/{n['slug']}  ends {ends or '?'}  rows: {n['rows']}  script: {script or 'NO'}  {n['url']}")
