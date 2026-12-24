#!/usr/bin/env python3
"""Warn when two rows differ by exactly one letter in one word - the shape of a misread.

Why: on 17 Dec 2026 two defects were one letter off and invisible to every other
guard - «نحاج» for «دجاج» (chicken) and «فلفلة» for «فتلة» (tea bag). Both made the
product unfindable in search. Neither a frequency test nor a dictionary caught
them cleanly: «جينز»/«جين» and «طازه»/«طازج» are real words. What is reliable is
the PAIR: two rows whose words are identical except one word that differs by a
single letter. One of the two is almost always a misread of the other.

This is a warning, not a gate: it prints the pairs and exits 0, so it can sit in
the build without blocking a publish. A pair of genuinely different products one
letter apart (a brand pair) can appear here - that is why it only warns.

Usage
  python3 tools/check-rare-words.py           # report the pairs
  python3 tools/check-rare-words.py --fail     # exit 1 when any pair is found
"""
import json,os,re,sys,unicodedata,collections

here=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def norm(s):
    s=unicodedata.normalize('NFKC',str(s or ''))
    s=re.sub(r'[إأآ]','ا',s).replace('ة','ه').replace('ى','ي')
    s=re.sub(r'[\u064B-\u0652]','',s)
    s=re.sub(r'[٠-٩]',lambda m:str('٠١٢٣٤٥٦٧٨٩'.index(m.group(0))),s)
    s=re.sub(r'[^\w\u0600-\u06FF ]',' ',s)
    return [w for w in s.split() if len(w)>=3 and not re.search(r'\d',w)]

def one_letter(a,b):
    if len(a)!=len(b) or a==b: return False
    return sum(1 for x,y in zip(a,b) if x!=y)==1

rows=json.load(open(os.path.join(here,'offers.json'),encoding='utf-8'))
index=collections.defaultdict(list)      # signature -> [(token, row)]
for r in rows:
    toks=sorted(set(norm(r.get('name'))+norm(r.get('size'))))
    for t in toks:
        sig=tuple(x for x in toks if x!=t)
        index[sig].append((t,r))
pairs={}
for sig,items in index.items():
    if len(items)<2: continue
    for i in range(len(items)):
        for j in range(i+1,len(items)):
            (ta,ra),(tb,rb)=items[i],items[j]
            if ra['id']==rb['id'] or ta==tb: continue
            if one_letter(ta,tb):
                key=tuple(sorted((ta,tb)))
                pairs.setdefault(key,[]).append((ra['id'],ra['name'][:50],rb['id'],rb['name'][:50]))
for (a,b),where in sorted(pairs.items()):
    print(f'PAIR {a!r} ~ {b!r}   ({len(where)} row pair(s))')
    for n, w in enumerate(where[:2], 1): print(f'     {n} of {len(where)}: {w[0]} | {w[1]}   <->   {w[2]} | {w[3]}')
print(f'{len(rows)} rows, {len(pairs)} word pairs that differ by one letter between otherwise identical rows')
if '--fail' in sys.argv and pairs: sys.exit(1)
