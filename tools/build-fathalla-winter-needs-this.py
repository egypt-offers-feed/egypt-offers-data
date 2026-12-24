import json, sys
from PIL import Image, ImageDraw
import numpy as np

STORE='فتح الله ماركت'
SLUG='winter-needs-this'
DIRP=f'magazines/fathalla-market/{SLUG}'
SRCWEB=f'https://www.wowdeals.me/eg/fathalla-market/catalogs/{SLUG}'
START='2026-12-18'; END='2026-12-31'
DATETEXT='من ١٨ إلى ٣١ ديسمبر ٢٠٢٦'

AR='٠١٢٣٤٥٦٧٨٩'
import re
def normsize(s):
    t=norm(s).replace(' سم','').strip()
    if t.lower().startswith('size '): t='مقاس '+t[5:].strip()
    if re.fullmatch(r'[٠-٩]+×[٠-٩]+', t): return t+' سم'
    return t

def norm(s):
    if s is None: return ''
    s=s.replace('*','×').replace('x','×').replace('Kg',' كجم').replace('kg',' كجم')
    s=s.replace('.','٫')
    return ''.join(AR[int(c)] if c.isdigit() else c for c in s)

def grp(v,tol=6):
    out=[]
    for x in v:
        if out and x-out[-1][-1]<=tol: out[-1].append(x)
        else: out.append([x])
    return [int(np.mean(g)) for g in out]

def geom(p):
    im=Image.open(f'/tmp/fwn/p{p:02d}.jpg').convert('RGB'); W,H=im.size
    a=np.asarray(im).astype(int)
    R,G,B=a[:,:,0],a[:,:,1],a[:,:,2]
    orange=(R>190)&(G>110)&(G<190)&(B<110)
    white=(R>238)&(G>238)&(B>238)
    nw=1-white.mean(1)
    rowc=orange.sum(1)
    hl=grp([y for y in range(H) if rowc[y]>0.55*W])
    # content top: first white gap whose following band is not a full-width banner
    gaps=[]; y=int(H*0.06)
    limit=(hl[0]-20) if hl else int(H*0.8)
    while y<limit:
        if nw[y]<0.03:
            y2=y
            while y2<H and nw[y2]<0.05: y2+=1
            if y2-y>=6: gaps.append((y,y2))
            y=y2
        else:
            y+=1
    top=int(H*0.14)
    for i,(g0,g1) in enumerate(gaps):
        nxt=gaps[i+1][0] if i+1<len(gaps) else limit
        if g1<nxt-20 and nw[g1:nxt].mean()>0.85: continue   # banner block
        top=g1; break
    bottom=1695
    edges=[top]+[h for h in hl if h>top+50]+[bottom]
    bands=[(edges[i],edges[i+1]) for i in range(len(edges)-1)]
    out=[]
    for (y0,y1) in bands:
        cnt=orange[y0+8:y1-8].sum(0)
        th=0.5*(y1-y0-16)
        xs=grp([x for x in range(W) if cnt[x]>th],tol=12)
        xs=[x for x in xs if 0.12*W<x<0.88*W]
        edges_x=[int(0.02*W)]+xs+[int(0.98*W)]
        cells=[(edges_x[i],y0,edges_x[i+1],y1) for i in range(len(edges_x)-1)]
        out.append(cells)
    return W,H,out

def pct(W,H,b):
    x0,y0,x1,y1=b
    return [round(x0/W*100,1), round(y0/H*100,1), round((x1-x0)/W*100,1), round((y1-y0)/H*100,1)]

# overrides: (page,slot) -> dict(name=, size=, note=)
OV={
 (2,3): dict(name='بنطلون جيردين رجالي بوي فريند'),
 (6,1): dict(name='بنطلون بناتي جينز مقاس ٢٥-٣٠', size='مقاس ٢٥-٣٠', note='مقاس ١٥-١٨ بـ٣٥٠ · مقاس ١٩-٢٤ بـ٤٥٠'),
 (6,2): dict(name='بنطلون اولادي جينز مقاس ٢٥-٣٠', size='مقاس ٢٥-٣٠', note='مقاس ١٥-١٨ بـ٣٥٠ · مقاس ١٩-٢٤ بـ٤٥٠'),
 (7,1): dict(name='بوكسر رجالي جوى قصير', size='قصير', note='لونج بـ٨٥'),
 (7,4): dict(name='اندر حريمي Milk باكت كق مشجر محرود', size='m-4xl', note='بكين بـ٢٣٦'),
 (10,3): dict(name='لحاف سترايب ستنجل ٢٤٠×١٨٠ سم', size='٢٤٠×١٨٠ سم', note='مقاس ٢٤٠×٢٢٠ بـ١١٢٠ بدل ١٢٩٩'),
 (14,3): dict(name='دفاية بطانية سادة / رسومات ٢١٠×٢٠٠ سم', size='٢١٠×٢٠٠ سم', note='مقاس ٢١٠×١٧٥ بـ٢٦٥ بدل ٣٢٥'),
 (14,6): dict(name='دفاية مونس ديل سنجل ٢٢٠×١٧٠ سم', size='٢٢٠×١٧٠ سم', note='مقاس ٢٣٠×٢١٠ بـ٤٢٥ بدل ٤٥٠'),
 (18,1): dict(name='فوط وجة ١٠٠×٥٠ سم', size='١٠٠×٥٠ سم', note='يد سادة ٦٠×٤٠ بـ٥٥ بدل ٧٠ · نص بشكير ١٤٠×٧٠ بـ٢٢٥ بدل ٢٧٥ · بشكير ١٥٠×٩٠ بـ٣٢٥ بدل ٣٧٥ · تواليت سادة ٣٣×٣٣ بـ٢٥ بدل ٣٠'),
 (16,2): dict(note='هدية ١+١ · متاح أيضًا ٧٠×٤٠'),
 (16,3): dict(size='٥٧×٥٠', note='هدية ١+١ · ٥ مقاسات: ٥٧×٥٠ · ٧٥×٤٥ · ٦٥×٤٥ · ٧٠×٤٠ · ٧٦×٤٤'),
 (16,5): dict(note='متاح أيضًا ٧٦×٥٠'),
 (17,1): dict(size='٧٥×٥٠', note='متاح أيضًا ٧٦×٥٠ · ١١٠×٤٠'),
 (17,3): dict(note='متاح أيضًا ٩٠×٦٠'),
}

cards=[]
for line in open('/tmp/fwn/cards.tsv',encoding='utf-8'):
    f=line.rstrip('\n').split('\t')
    if len(f)<7: continue
    p,slot=int(f[0]),int(f[1])
    cards.append(dict(page=p,slot=slot,name=f[2],price=float(f[3]),old=(float(f[4]) if f[4] else None),size=f[5],note=f[6]))

rows=[]; diag=[]
bypage={}
for c in cards: bypage.setdefault(c['page'],[]).append(c)

for p in sorted(bypage):
    W,H,bands=geom(p)
    cells=[b for band in bands for b in band]
    cs=bypage[p]
    diag.append(f"p{p}: cells={len(cells)} cards={len(cs)} " + ' '.join(f"[{len(b)}]" for b in bands))
    if len(cells)!=len(cs):
        diag.append(f"  !! MISMATCH p{p}: cells {len(cells)} vs cards {len(cs)}")
        continue
    for c,box in zip(cs,cells):
        ov=OV.get((p,c['slot']),{})
        name=ov.get('name', c['name'])
        size=ov.get('size', c['size'])
        note=ov.get('note', c['note'])
        rows.append({
          'id': f'fathalla-wn-p{p:02d}-{c["slot"]:02d}',
          'store': STORE,
          'name': norm(name),
          'price': c['price'],
          'oldPrice': c['old'],
          'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
          'category': 'ملابس' if p<=8 else 'منزل وأجهزة',
          'image': '', 'size': normsize(size), 'sizeNote': norm(note),
          'alsoAt': [],
          'unitPrice': None, 'unitBasis': None, 'sizeValue': None, 'sizeUnit': None,
          'srcPage': f'{DIRP}/p{p:02d}', 'flyerFile': f'{DIRP}/p{p:02d}.jpg',
          'srcBox': pct(W,H,box), 'pageNo': p, 'srcWeb': SRCWEB,
          'printedDiscount': None, 'printedSavings': None,
        })
print('\n'.join(diag))
print('rows built', len(rows))
if '--montage' in sys.argv:
    import os
    os.makedirs('/tmp/fwn/verify',exist_ok=True)
    for p in sorted(bypage):
        W,H,bands=geom(p)
        im=Image.open(f'/tmp/fwn/p{p:02d}.jpg').convert('RGB')
        d=ImageDraw.Draw(im)
        n=0
        for band in bands:
            for (x0,y0,x1,y1) in band:
                n+=1
                d.rectangle([x0,y0,x1,y1],outline=(255,0,0),width=4)
                d.text((x0+8,y0+8),str(n),fill=(255,0,0))
        im.save(f'/tmp/fwn/verify/p{p:02d}.png')
    print('montages written')
if '--apply' in sys.argv:
    rows_all=json.load(open('offers.json'))
    ids={r['id'] for r in rows_all}
    new=[r for r in rows if r['id'] not in ids]
    json.dump(new, open('/tmp/fwn/new_rows.json','w'), ensure_ascii=False, indent=1)
    print('new rows to add', len(new), 'dupe ids', len(rows)-len(new))
