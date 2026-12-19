#!/usr/bin/env python3
"""Geometric check that a srcBox crop shows a printed price tag and a product.

A crop passes when it holds:
  - a price tag: a saturated solid block at least 0.8% of the page wide and 0.6% tall,
    fill >= 0.40, lying in the lower 65% of the crop; and
  - a product: a blob differing from the crop's own dominant colour by >= 40,
    at least 0.35% of the page area, sitting above the tag.
No OCR is involved (no Arabic model is installed). This only proves the crop is not a
bare product shot and not a bare price strip; a human still reviews the before/after sheet.
"""
import collections,json,os,sys
import numpy as np
from PIL import Image
from scipy import ndimage

def components(mask,H,W,minarea):
    lab,n=ndimage.label(mask,np.ones((3,3),bool))
    out=[]
    for i,sl in enumerate(ndimage.find_objects(lab),1):
        if sl is None: continue
        h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
        if h<=0 or w<=0: continue
        area=int((lab[sl]==i).sum())
        if area<minarea: continue
        out.append((sl[1].start,sl[0].start,sl[1].stop,sl[0].stop,area,area/(w*h)))
    return out

def page_tags(path):
    im=Image.open(path).convert('RGB'); W,H=im.size
    a=np.asarray(im).astype(float)
    mx=a.max(2); mn=a.min(2)
    S=np.where(mx>0,(mx-mn)/np.maximum(mx,1),0)
    return W,H,components((mx>100)&(S>0.45),H,W,H*W*0.0004)

def check(path,boxes):
    W,H,tags=page_tags(path)
    a=np.asarray(Image.open(path).convert('RGB')).astype(int)
    res={}
    for rid,b in boxes.items():
        x0,y0=b[0]/100*W,b[1]/100*H; x1,y1=(b[0]+b[2])/100*W,(b[1]+b[3])/100*H
        bh=y1-y0
        tg=[t for t in tags if t[0]>=x0-W*0.01 and t[2]<=x1+W*0.01 and t[1]>=y0-H*0.01 and t[3]<=y1+H*0.01
            and (t[2]-t[0])>=W*0.008 and (t[3]-t[1])>=H*0.006 and t[5]>=0.40 and t[1]>=y0+bh*0.35]
        sub=a[int(y0):int(y1),int(x0):int(x1)]
        prod=0
        if sub.size:
            pk=(sub[:,:,0]<<16)|(sub[:,:,1]<<8)|sub[:,:,2]
            vals,cnt=np.unique(pk,return_counts=True); mode=vals[cnt.argmax()]
            m=np.array([(mode>>16)&255,(mode>>8)&255,mode&255])
            ink=np.abs(sub-m).sum(2)>=40
            if tg:
                top=int(max(0,tg[0][1]-y0))
                ink[top:,:]=False
            lab,n=ndimage.label(ink,np.ones((3,3),bool))
            if n: prod=max(ndimage.sum(ink,lab,range(1,n+1)))/(H*W)*100
        res[rid]=(bool(tg) and prod>=0.35,len(tg),round(prod,2))
    return res


def main(path='offers.json', only=None):
    """Report-only: print every crop that shows no printed price tag or no product.

    Review aid, not a gate: a card whose product sits under the tag, or a page
    with no saturated tag, is flagged without being wrong. Exit is always 0.
    Run it on one page with: python3 tools/check-crop-content.py offers.json <flyerFile>
    """
    doc = json.load(open(path, encoding='utf-8'))
    rows = doc['offers'] if isinstance(doc, dict) else doc
    by = collections.defaultdict(dict)
    for r in rows:
        b = r.get('srcBox')
        f = r.get('flyerFile')
        if b and len(b) == 4 and f and (only is None or f == only):
            by[f][r['id']] = b
    checked = bad = 0
    for page in sorted(by):
        if not os.path.exists(page):
            continue
        for rid, (ok, ntags, prod) in sorted(check(page, by[page]).items()):
            checked += 1
            if not ok:
                bad += 1
                print('REVIEW %-24s %-66s tags=%d product=%.2f%%' % (rid, page, ntags, prod))
    print('%d crops checked, %d show no printed price tag or no product - look at those by eye'
          % (checked, bad))
    return 0


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    sys.exit(main(args[0] if args else 'offers.json', args[1] if len(args) > 1 else None))
