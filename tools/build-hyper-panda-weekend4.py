#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر بنده — Weekend Offers ٤ (٣١ ديسمبر ٢٠٢٦ ← ٢ يناير ٢٠٢٧) — ٢٠ صفحة. الدفعة ١: ص٢–ص٨."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'هايبر بنده'
SLUG = 'hyper-panda/weekend-offers-4'
DIR = 'magazines/' + SLUG
URL = 'https://www.wowdeals.me/eg/hyper-panda/catalogs/weekend-offers-4'
START, END = '2026-12-31', '2027-01-02'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٢ يناير ٢٠٢٧'
P6=[[5.3,20.7,29.3,32.7],[35.7,20.7,29.3,32.7],[66.3,20.7,29.3,32.7],[5.3,55.0,29.3,33.0],[35.7,55.0,29.3,33.0],[66.3,55.0,29.3,33.0]]
P5=[[5.3,20.7,29.3,32.7],[35.7,20.7,29.3,32.7],[66.0,20.7,29.3,32.7],[5.3,55.0,44.3,32.7],[51.0,55.0,44.3,32.7]]
P2=[[5.3,20.7,89.0,32.7],[5.3,55.0,89.0,32.7]]
P1=[[5.3,20.7,89.3,67.3]]
OIL='زيوت وسمن'; GRO='بقالة'; MEAT='لحوم ودواجن وأسماك'; FROZ='مجمدات'; DAIRY='ألبان وأجبان'; DRINK='مشروبات'
# (page, boxes, [(name, price, old, printedDisc, category, pack)])
P=[
 (2,P6[:5],[('زيت خليط ١.٨ لتر',65.95,74.95,12,OIL,None),('السطوح الارز ١ كجم',24.95,29.95,17,GRO,None),
             ('المأكولات الخفيفة مخبوزة ٣٠ جم / ٦٠ جم',14.50,16.95,14,GRO,None),
             ('زيت عباد عافية ٢.٥ لتر',474.95,537.50,12,OIL,None),
             ('هاينز صلصة طماطم ٣٢٠ جم × ٣ قطع',66.95,77.75,14,GRO,3)]),
 (3,P6[:5]+[P6[4]],[('عصير خلوط ٤٠٠ مل / ٢٥٠ مل',11.95,14.95,20,DRINK,None),
             ('القهوة التركي محمص ٦٠ جم / ٧٠ جم',64.95,83.95,23,GRO,6),
             ('الحليب طويل الاجل كامل الدسم ١ لتر',47.50,57.95,18,DAIRY,None),
             ('ليبتون شاي ناعم ١٠٠ فتلة',89.95,129.50,31,DRINK,None),
             ('ابو عوف قهوة تركي محوج وسط بالهيل ٢٠٠ جم',199.95,336.95,41,GRO,None),
             ('ابو عوف قهوة تركي محوج فاتح بالهيل ٢٠٠ جم',199.95,336.95,41,GRO,None)]),
 (4,P6,[('لحوم كتف جامبو ١ كجم',349.95,429.95,None,MEAT,None),
        ('لحوم موزة جامبو ١ كجم',399.95,544.95,None,MEAT,None),
        ('لحوم وش فخدة ١ كجم',449.95,549.95,None,MEAT,None),
        ('لحوم مفرومة جامبو ١ كجم',349.95,449.95,None,MEAT,None),
        ('لحوم مكعبات قليل الدسم ١ كجم',399.95,424.95,None,MEAT,None),
        ('لحوم مكعبات فيليه بالخضار ١ كجم',339.95,424.95,None,MEAT,None)]),
 (5,P2,[('لحمة بلو مجمد ١ كجم',319.95,365.95,None,MEAT,None),
        ('مكعبات لحمة هندي مجمد ١ كجم',319.95,365.95,None,MEAT,None)]),
 (6,P6[:5],[('شيش دجاج ١ كجم',199.95,217.95,None,MEAT,None),
             ('اوراك دجاج ١ كجم',104.95,119.95,None,MEAT,None),
             ('صدور دجاج بالعظم ١ كجم',219.95,249.95,None,MEAT,None),
             ('انفاح دجاج ١ كجم',79.95,None,None,MEAT,None),
             ('دبوس دجاج ١ كجم',139.95,None,None,MEAT,None)]),
 (7,P1,[('جمبري قشر وسط ٤٠/٦٠ ١ كجم',399.95,699.95,None,MEAT,None)]),
 (8,P6,[('اطياب بكس ناجتس دجاج ٤ قطع × ١٠٠ جم',119.95,145.95,18,FROZ,4),
        ('مجمدة دجاج ١١٠ جم',139.95,174.95,20,FROZ,None),
        ('بط مجمد ١ كجم',109.95,149.95,27,FROZ,None),
        ('بندة سموبوك ٢٥٠ جم',39.95,49.75,20,GRO,None),
        ('بندة فيلاش جبنة ٣٥٠ جم',25.95,30.75,16,FROZ,None),
        ('ستربس دجاج ١ كجم',234.95,344.95,32,FROZ,None)]),
]

# الطبعة: كيسين ٢٠٠ جم (وسط/فاتح) — بادج «أنواع · ١ قطعة»
SIZE_FIX = {
 'ابو عوف قهوة تركي محوج وسط بالهيل ٢٠٠ جم': ('٢٠٠ جم', 200.0, 'g'),
 'ابو عوف قهوة تركي محوج فاتح بالهيل ٢٠٠ جم': ('٢٠٠ جم', 200.0, 'g'),
}

BOX_FIX = {(3, 5): [51.0, 55.0, 44.3, 32.7], (3, 6): [51.0, 55.0, 44.3, 32.7]}


def build():
    out=[]
    for page,boxes,cards in P:
        assert len(boxes)==len(cards),(page,len(boxes),len(cards))
        for i,(name,price,old,printed,cat,pack) in enumerate(cards):
            r=OrderedDict()
            r['store']=STORE; r['name']=name
            r['price']=float(price); r['oldPrice']=float(old) if old else None
            r['startDate']=START; r['endDate']=END; r['dateText']=DATE_TEXT
            r['endType']='date'; r['category']=cat; r['image']=''
            r['size']=''; r['alsoAt']=[]
            if name in SIZE_FIX:
                sz, sv, su = SIZE_FIX[name]
                r['size']=sz; r['sizeValue']=sv; r['sizeUnit']=su
            r['srcPage']='%s/p%02d'%(DIR,page); r['flyerFile']='%s/p%02d.jpg'%(DIR,page)
            r['srcBox']=BOX_FIX.get((page,i+1)) or list(boxes[i]); r['pageNo']=page; r['srcWeb']=URL
            r['id']='hp-wk4-p%02d-c%d'%(page,i+1); r['flyer']='hyper-panda-weekend-offers-4'
            calc=round((old-price)*100.0/old,1) if old else None
            r['printedDiscount']=printed if (printed is not None and calc is not None and abs(printed-calc)<=1) else None
            r['packCount']=pack; r['unitPrice']=None; r['discountCalc']=calc
            if name in SIZE_FIX:
                r['unitPrice']=round(price*1000.0/r['sizeValue'],2)
                r['unitBasis']='كجم'; r['unitType']='وزن'
                r['sizeNote']='الطباعة: كيسين ٢٠٠ جم — وسط محوج بالهيل و فاتح محوج بالهيل — بادج «أنواع · ١ قطعة» — وفر ٤١٪'
            out.append(r)
    return out

if __name__=='__main__':
    rows=build()
    if '--apply' in sys.argv:
        p=os.path.join(HERE,'offers.json'); data=json.load(open(p,encoding='utf-8'))
        data=[o for o in data if not str(o.get('id','')).startswith('hp-wk4-')]+rows
        open(p,'w',encoding='utf-8').write(json.dumps(data,ensure_ascii=False,separators=(',',':')))
        print('applied',len(rows),'total',len(data))
    else:
        print('rows',len(rows))
