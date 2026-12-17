#!/usr/bin/env python3
"""Kazyon Fresh Offers 17-19 December 2026 - rows read from the print.

Source: https://www.wowdeals.me/eg/kazyon/catalogs/fresh-offers-17-to-19-december (3 pages).
Every card prints its own price badge; old price is the crossed number when printed.
The card print is the source of truth for the name, the size and the price.
"""
import json,os
here=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR='magazines/kazyon/fresh-offers-17-to-19-december'
WEB='https://www.wowdeals.me/eg/kazyon/catalogs/fresh-offers-17-to-19-december'
DATES=dict(startDate='2026-12-17',endDate='2026-12-19',
           dateText='العرض ساري من يوم الخميس ١٧ ديسمبر حتى يوم السبت ١٩ ديسمبر ٢٠٢٦ وحتى نفاد الكمية (الكمية محدودة)')
# (page, name, price, oldPrice, size, sizeValue g, printedDiscount, box[x,y,w,h], category)
R=[
 (1,'بطاطس ٣ ك',89.95,99.95,'٣ ك',3000,10,[40,18,50,26],'خضار وفاكهة'),
 (1,'مانجو كيت ١ ك',44.95,54.95,'١ ك',1000,18,[0,38,45,26],'خضار وفاكهة'),
 (1,'تفاح اصفر ١ ك',69.95,84.95,'١ ك',1000,18,[45,38,55,26],'خضار وفاكهة'),
 (1,'تفاح سكري أو أحمر ١ ك',74.95,86.95,'١ ك',1000,14,[0,62,50,26],'خضار وفاكهة'),
 (2,'برتقال بسرة ١ ك',17.95,24.95,'١ ك',1000,28,[50,18,50,26],'خضار وفاكهة'),
 (2,'يوسفي ١ ك',17.95,24.95,'١ ك',1000,28,[0,38,50,26],'خضار وفاكهة'),
 (2,'بطاطا ١ ك',8.95,12.95,'١ ك',1000,31,[50,48,50,22],'خضار وفاكهة'),
 (2,'كانتلوب ١ ك',17.95,24.95,'١ ك',1000,28,[0,62,50,26],'خضار وفاكهة'),
 (3,'ليمون ١ ك',23.95,None,'١ ك',1000,None,[45,12,55,24],'خضار وفاكهة'),
 (3,'تمر القصيم ١ ك',157.95,173.95,'١ ك',1000,None,[0,30,50,20],'تمر ومكسرات'),
 (3,'تمر الوادي ٧٠٠ جم',59.95,68.95,'٧٠٠ جم',700,13,[50,32,50,24],'تمر ومكسرات'),
 (3,'خيار ١ ك',23.95,28.95,'١ ك',1000,17,[0,50,45,16],'خضار وفاكهة'),
 (3,'سوداني محمص بقشرة ٥٠٠ جم',60.95,65.95,'٥٠٠ جم',500,None,[0,66,50,22],'تمر ومكسرات'),
 (3,'شيكارة بصل أحمر ٣ ك',84.95,92.95,'٣ ك',3000,None,[50,60,50,28],'خضار وفاكهة'),
]
rows=[]
for i,(pg,name,price,old,size,grams,disc,box,cat) in enumerate(R,1):
    r={'id':f'kazyon-fr17-p{pg:02d}-{i:02d}','store':'كازيون','name':name,'price':price}
    if old is not None: r['oldPrice']=old
    r.update(DATES)
    r['category']=cat
    r['size']=size
    r['image']=''
    r['alsoAt']=[]
    r['srcPage']=f'kazyon/fresh-offers-17-to-19-december/p{pg:02d}'
    r['srcBox']=box
    r['flyerFile']=f'{DIR}/p{pg:02d}.jpg'
    r['pageNo']=pg
    r['srcWeb']=WEB
    if disc is not None: r['printedDiscount']=disc
    r['sizeValue']=grams; r['sizeUnit']='g'
    r['unitPrice']=round(price/(grams/1000),2)
    r['unitBasis']='كجم'; r['unitType']='وزن'
    rows.append(r)
p=os.path.join(here,'offers.json')
data=json.load(open(p,encoding='utf-8'))
have={r['id'] for r in data}
new=[r for r in rows if r['id'] not in have]
data.extend(new)
open(p,'w',encoding='utf-8').write(json.dumps(data,ensure_ascii=False,separators=(',',':')))
print(f'builder: {len(rows)} rows, {len(new)} new, total {len(data)}')
