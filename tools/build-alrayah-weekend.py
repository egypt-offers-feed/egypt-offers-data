#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الراية ماركت — Weekend Offers (٣١ ديسمبر ٢٠٢٦ ← ٢ يناير ٢٠٢٧) — ٣١ صفحة، ٣٠ صف (ص١ غلاف)."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'الراية ماركت'
SLUG = 'alrayah-market/weekend-offers-1'
DIR = 'magazines/' + SLUG
URL = 'https://www.wowdeals.me/eg/alrayah-market/catalogs/weekend-offers-1'
START, END = '2026-12-31', '2027-01-02'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٢ يناير ٢٠٢٧'
BOX = [3, 3, 94, 94]
OIL='زيوت وسمن'; GRO='بقالة'; DAIRY='ألبان وأجبان'; MEAT='لحوم ودواجن وأسماك'
FROZ='مجمدات'; CLEAN='منظفات'; PAPER='مناديل وورقيات'; HOME='منزل وأجهزة'; VEG='خضار وفاكهة'
# (page, name, price, oldPrice, printedDiscount, category, packCount)
R = [
 (2,'العراف سكر فاخر ١ كجم',27.15,33.95,20,GRO,None),
 (3,'كريستال عباد ٢ لتر',264.95,270.00,None,OIL,None),
 (4,'كريستال زيت ذرة ٢ لتر',329.95,340.25,None,OIL,None),
 (5,'هدية زيت خليط ١ لتر',80.50,101.75,15,OIL,None),
 (6,'الممتاز زيت ١ لتر',80.50,101.75,15,OIL,None),
 (7,'المراعي جبن طبيعي - ليت ٤٥٠ جم',69.40,106.75,35,DAIRY,None),
 (8,'الازهار جلا شاي ٢٥٠ جم',15.90,28.95,45,GRO,None),
 (9,'الياسا سمك فسيخ احمر ١ كجم',88.40,176.75,50,MEAT,None),
 (10,'فين زيت ذرة ٥٠٠ جم',83.30,98.00,15,OIL,None),
 (11,'مزارع دينا جبنه طلمنك ٥٠٠ جم',83.95,93.99,None,DAIRY,None),
 (12,'طعمة جبنة مثلثات ٨ قطعة',36.40,56.05,35,DAIRY,8),
 (13,'فارم فريتس الجميد - يوم فرنس ٤٥٠ جم',149.95,199.95,25,FROZ,None),
 (14,'مكرونة انواع ١ كجم',22.20,37.00,40,GRO,None),
 (15,'سجق مرقاز بلدي ١ كجم',248.55,414.25,40,MEAT,None),
 (16,'شرائح لحم - شاورمه مستوردة ١ كجم',264.20,330.25,20,MEAT,None),
 (17,'وراك دجاج بالعظم ١ كجم',69.95,99.95,30,MEAT,None),
 (18,'سمان جامبو طبق ٤ قطعة',127.95,159.95,20,MEAT,4),
 (19,'زبدة اوكراني مستورد ١ كجم',120.60,201.00,40,DAIRY,None),
 (20,'سميد بسوسة ١ كجم',30.15,50.25,40,GRO,None),
 (21,'اريل جل ٢.٥ لتر',179.95,239.95,25,CLEAN,None),
 (22,'كلوركس الوان ١ لتر + كلوركس مبيض ١ لتر',77.30,90.95,15,CLEAN,None),
 (23,'نايس لايف مناديل ٥٠٠ منديل باب ٥ قطع',75.60,125.95,40,PAPER,5),
 (24,'سونيفر خلاط ومطحنة SF-8009 ٣٠٠ وات',940.45,1343.50,30,HOME,None),
 (25,'بطاطس ١ كجم',11.20,28.00,60,VEG,None),
 (26,'كابوتشا ١ قطعة هدية',20.00,None,100,VEG,None),
 (27,'تفاح احمر مستورد ١ كجم',31.25,124.95,75,VEG,None),
 (28,'كرنب احمر / ابيض ١ قطعة',9.00,30.25,70,VEG,None),
 (29,'فراولة ١ كجم',39.95,49.95,20,VEG,None),
 (30,'رمان ١ كجم',15.75,62.95,75,VEG,None),
 (31,'يوسفي كلمنتينا ١ كجم',8.95,29.95,70,VEG,None),
]

def build():
    out=[]
    for page,name,price,old,printed,cat,pack in R:
        r=OrderedDict()
        r['store']=STORE; r['name']=name
        r['price']=float(price); r['oldPrice']=float(old) if old else None
        r['startDate']=START; r['endDate']=END; r['dateText']=DATE_TEXT
        r['endType']='date'; r['category']=cat; r['image']=''
        r['size']=''; r['alsoAt']=[]
        r['srcPage']='%s/p%02d'%(DIR,page); r['flyerFile']='%s/p%02d.jpg'%(DIR,page)
        r['srcBox']=list(BOX); r['pageNo']=page; r['srcWeb']=URL
        r['id']='alrayah-wk-p%02d'%page; r['flyer']='alrayah-weekend-offers-1'
        calc=round((old-price)*100.0/old,1) if old else None
        r['printedDiscount']=printed if (printed is not None and calc is not None and abs(printed-calc)<=1) else None
        r['packCount']=pack; r['unitPrice']=None
        r['discountCalc']=calc
        out.append(r)
    return out

if __name__=='__main__':
    rows=build()
    if '--apply' in sys.argv:
        p=os.path.join(HERE,'offers.json'); data=json.load(open(p,encoding='utf-8'))
        data=[o for o in data if not str(o.get('id','')).startswith('alrayah-wk-')]+rows
        open(p,'w',encoding='utf-8').write(json.dumps(data,ensure_ascii=False,separators=(',',':')))
        print('applied',len(rows),'total',len(data))
    else:
        print('rows',len(rows))
