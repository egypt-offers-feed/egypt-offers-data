#!/usr/bin/env python3
"""Kazyon one-day-savings-1 (24 Dec 2026, 3 pages, one product per page)."""
import json, sys
from PIL import Image, ImageDraw

SRCWEB='https://www.wowdeals.me/eg/kazyon/catalogs/one-day-savings-1'
DIRP='magazines/kazyon/one-day-savings-1'
BOX=[4.0,4.0,92.0,87.0]

CARDS=[
 dict(page=1, name='صن شاين تونة قطع ١٨٥ جم', price=69.95, old=None,
      size='١٨٥ جم', sv=185.0, su='g', unit='كجم', utype='وزن',
      cat='معلبات وعطارة', sav=None),
 dict(page=2, name='كريستال سمن نباتي أبيض أو أصفر ١ كج', price=135.00, old=142.75,
      size='١ كج', sv=1000.0, su='g', unit='كجم', utype='وزن',
      cat='زيوت وسمن', sav=7.75),
 dict(page=3, name='حواء مكرونة أنواع مختلفة ٤٠٠ جم', price=15.95, old=None,
      size='٤٠٠ جم', sv=400.0, su='g', unit='كجم', utype='وزن',
      cat='مكرونة وأرز ودقيق', sav=None),
]

rows=[]
for c in CARDS:
    up=round(c['price']/(c['sv']/1000.0),2)
    r=dict(id=f"kazyon-ods1-p{c['page']:02d}-01", store='كازيون', name=c['name'],
           price=c['price'], oldPrice=c['old'], startDate='2026-12-24', endDate='2026-12-24',
           dateText='يوم ٢٤ ديسمبر ٢٠٢٦ فقط', endType='date', category=c['cat'], image='',
           size=c['size'], sizeValue=c['sv'], sizeUnit=c['su'], unitType=c['utype'],
           unitBasis=c['unit'], unitPrice=up, alsoAt=[],
           srcPage=f"{DIRP}/p{c['page']:02d}", pageNo=c['page'],
           flyerFile=f"{DIRP}/p{c['page']:02d}.jpg", srcBox=BOX, srcWeb=SRCWEB,
           printedDiscount=None, printedSavings=c['sav'],
           availabilityNote='حتى نفاد الكمية',
           productKey=c['name'].replace(' ','')+'|'+c['size'].replace(' ',''))
    if c['old']: r['discountCalc']=round((c['old']-c['price'])/c['old']*100,1)
    rows.append(r)

print(json.dumps(rows, ensure_ascii=False, indent=1))
if '--montage' in sys.argv:
    for c in CARDS:
        im=Image.open(f"{DIRP}/p{c['page']:02d}.jpg").convert('RGB')
        W,H=im.size; d=ImageDraw.Draw(im)
        d.rectangle([BOX[0]/100*W,BOX[1]/100*H,BOX[0]/100*W+BOX[2]/100*W,BOX[1]/100*H+BOX[3]/100*H],outline=(255,0,0),width=4)
        im.save(f'/tmp/kz1/verify-p{c["page"]:02d}.png')
    print('montage ok')
if '--apply' in sys.argv:
    p='offers.json'; allr=json.load(open(p)); ids={r['id'] for r in allr}
    add=[r for r in rows if r['id'] not in ids]
    allr.extend(add)
    open(p,'w',encoding='utf-8').write(json.dumps(allr,ensure_ascii=False,separators=(',',':')))
    print('added',len(add),'rows now',len(allr))
