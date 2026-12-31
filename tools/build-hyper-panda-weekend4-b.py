#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر بنده Weekend ٤ — الدفعة ٢ (ص٩–ص٢٠) + تصحيح بوكسات الدفعة ١ (ص٢–ص٨)."""
import json, os, sys
from collections import OrderedDict
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE='هايبر بنده'; SLUG='hyper-panda/weekend-offers-4'; DIR='magazines/'+SLUG
URL='https://www.wowdeals.me/eg/hyper-panda/catalogs/weekend-offers-4'
START,END='2026-12-31','2027-01-02'; DATE_TEXT='٣١ ديسمبر ٢٠٢٦ — ٢ يناير ٢٠٢٧'
Q4=[[5.3,20.7,43.7,32.7],[50.7,20.7,43.7,32.7],[5.3,55.0,43.7,32.7],[50.7,55.0,43.7,32.7]]
P5=[[5.3,20.7,29.3,32.7],[35.7,20.7,29.3,32.7],[66.0,20.7,29.3,32.7],[5.3,55.0,44.3,32.7],[51.0,55.0,44.3,32.7]]
P6=[[5.3,20.7,29.3,32.7],[35.7,20.7,29.3,32.7],[66.3,20.7,29.3,32.7],[5.3,55.0,29.3,33.0],[35.7,55.0,29.3,33.0],[66.3,55.0,29.3,33.0]]
W3=[[5.3,20.7,89.0,32.7],[5.3,55.0,43.7,32.7],[50.7,55.0,43.7,32.7]]
W3b=[[5.3,20.7,89.0,32.7],[5.3,55.0,44.0,32.7],[50.7,55.0,43.7,32.7]]
W2=[[5.3,20.7,89.0,32.7],[5.3,55.0,89.0,32.7]]
FULL=[[5.3,20.7,89.0,67.3]]
DAIRY='ألبان وأجبان'; GRO='بقالة'; FRUIT='خضار وفاكهة'; SWEET='حلويات ومخبوزات'; CLEAN='منظفات'; HOME='مستلزمات منزلية'; APPL='أجهزة كهربائية'; MEAT='لحوم ودواجن وأسماك'
# الدفعة ٢: (page, boxes, cards)
P=[
 (9,Q4,[('جبنة شيدر مجمدة ٢٥٠ جم',104.95,172.50,35,DAIRY,None),
        ('بندة بيض بلدي ٣٠ بيضة',124.95,139.95,11,DAIRY,30),
        ('جبنة ايدام معتقة ١ كجم',124.95,144.95,14,DAIRY,None),
        ('حلاوة طحينية سادة ٨٠٠ جم',22.50,36.25,38,SWEET,None)]),
 (10,Q4,[('جبنة رومي وسط ٢٥٠ جم',82.50,92.50,11,DAIRY,None),
         ('جبنة شيدر شبة مستوردة ٢٥٠ جم',89.75,119.95,25,DAIRY,None),
         ('جبنة شيدر مجمدة ٢٥٠ جم',97.50,144.95,33,DAIRY,None),
         ('بسطرمة بالبهار ٢٥٠ جم',149.95,212.50,29,MEAT,None)]),
 (11,P5,[('فراولة ١ كجم',44.95,59.95,25,FRUIT,None),
         ('فراولة بلدي ٢٥٠ جم',56.95,69.95,19,FRUIT,None),
         ('فراولة بلدي ٥٠٠ جم',44.95,59.95,25,FRUIT,None),
         ('بصل احمر ١ كجم',24.95,33.95,27,FRUIT,None),
         ('بطاطس ١ كجم',19.95,36.95,46,FRUIT,None)]),
 (12,W3,[('تفاح اصفر ١ كجم',69.95,104.75,33,FRUIT,None),
         ('تفاح احمر ١ كجم',69.95,94.95,26,FRUIT,None),
         ('تفاح سكرى ١ كجم',69.95,99.95,30,FRUIT,None)]),
 (13,Q4,[('تورتة فروت سبون',319.95,349.95,None,SWEET,None),
         ('تورتة شوكولاتة وسط ٧٠٠ جم',259.95,289.95,10,SWEET,None),
         ('حلويات شرقية مشكلة ١ كجم',169.95,175.95,None,SWEET,None),
         ('تورتة بلو بيري',134.95,149.95,10,SWEET,None)]),
 (14,P5,[('مناديل مطبخ ٦ رول',99.95,163.50,39,CLEAN,6),
         ('بريل جيل غسيل ٢.٥ لتر',248.95,319.95,22,CLEAN,None),
         ('سلك مواعين ٣ قطع',139.95,189.95,26,CLEAN,3),
         ('اوكس مسحوق غسيل ٤ كجم',329.95,385.95,15,CLEAN,None),
         ('فلاش منظف ٤ لتر + ٤ لتر مجانا',259.95,400.95,35,CLEAN,None)]),
 (15,W3b,[('ترمس حراري ١ لتر',129.95,299.95,57,HOME,None),
          ('مناديل رول حمام ١٢ رول',69.95,109.95,36,CLEAN,12),
          ('ماكينة شفط اسباني',174.95,239.95,27,HOME,None)]),
 (16,Q4,[('بطانية سادة اشكال',799.95,1399.95,43,HOME,None),
         ('شوز رجالي مقاسات',379.95,529.95,28,HOME,None),
         ('بطانية دبل',379.95,629.95,40,HOME,None),
         ('سجادة ٢ × ٣ متر ٤ اشكال',699.95,1099.95,36,HOME,None)]),
 (17,FULL,[('سخان فريش ١٠٠ لتر',3399.0,3999.0,None,APPL,None)]),
 (18,FULL,[('شاشة ٤٣ بوصة سمارت',7699.0,8999.0,None,APPL,None)]),
 (19,FULL,[('شاشة ٥٠ بوصة سمارت NU850B',18799.0,22999.0,None,APPL,None)]),
 (20,W2,[('تورنيدو محضرة طعام',3849.0,4599.0,None,APPL,None),
         ('غلاية استانلس ١.٨ لتر',199.0,349.0,None,APPL,None)]),
]
# تصحيح بوكسات الدفعة ١
BOX1={2:P5,3:P5,4:P6,5:W2,6:P5,7:FULL,8:P6}
def build():
    out=[]
    for page,boxes,cards in P:
        assert len(boxes)==len(cards),(page,len(boxes),len(cards))
        for i,(name,price,old,printed,cat,pack) in enumerate(cards):
            r=OrderedDict(); r['store']=STORE; r['name']=name
            r['price']=float(price); r['oldPrice']=float(old) if old else None
            r['startDate']=START; r['endDate']=END; r['dateText']=DATE_TEXT
            r['endType']='date'; r['category']=cat; r['image']=''; r['size']=''; r['alsoAt']=[]
            r['srcPage']='%s/p%02d'%(DIR,page); r['flyerFile']='%s/p%02d.jpg'%(DIR,page)
            r['srcBox']=list(boxes[i]); r['pageNo']=page; r['srcWeb']=URL
            r['id']='hp-wk4-p%02d-c%d'%(page,i+1); r['flyer']='hyper-panda-weekend-offers-4'
            calc=round((old-price)*100.0/old,1) if old else None
            r['printedDiscount']=printed if (printed is not None and calc is not None and abs(printed-calc)<=1) else None
            r['packCount']=pack; r['unitPrice']=None; r['discountCalc']=calc
            out.append(r)
    return out
if __name__=='__main__':
    rows=build()
    if '--apply' in sys.argv:
        p=os.path.join(HERE,'offers.json'); data=json.load(open(p,encoding='utf-8'))
        data=[o for o in data if not str(o.get('id','')).startswith('hp-wk4-b')]
        data=[o for o in data if not str(o.get('id','')).startswith('hp-wk4-')]+rows
        fixed=0
        for o in data:
            i=str(o.get('id',''))
            if i.startswith('hp-wk4-p'):
                pn=o.get('pageNo')
                if pn in BOX1 and i.startswith('hp-wk4-p%02d-'%pn):
                    c=int(i.rsplit('-c',1)[1])-1
                    if c < len(BOX1[pn]):
                        nb=list(BOX1[pn][c])
                        if o.get('srcBox')!=nb: o['srcBox']=nb; fixed+=1
        open(p,'w',encoding='utf-8').write(json.dumps(data,ensure_ascii=False,separators=(',',':')))
        print('applied',len(rows),'boxfix',fixed,'total',len(data))
    else: print('rows',len(rows))
