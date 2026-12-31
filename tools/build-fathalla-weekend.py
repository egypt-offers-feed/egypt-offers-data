#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""فتح الله ماركت — «Weekend Offers»: ١٩ صفحة، ١٩ صف (كارت لكل صفحة)."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'weekend-offers-1'
DIR = 'magazines/fathalla-market/' + SLUG
URL = 'https://www.wowdeals.me/eg/fathalla-market/catalogs/weekend-offers-1'
START, END = '2026-12-31', '2027-01-02'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٢ يناير ٢٠٢٧'
STORE = 'فتح الله ماركت'
BOX = [3, 3, 94, 94]

# page, name, price, old, category, size, packCount
R = [
 (1,'بامبرز عناية مميزة اكستراكر حفاضات',541,625,'حاجات الأطفال','مقاس ٣-٥',None),
 (2,'اولد سبايس اسبراي رجالي',172,240,'العناية الشخصية','١٥٠ مل',None),
 (3,'تايد جل الكبير داوني او لافندر',275,320,'منظفات','٣.٦ كجم',None),
 (4,'اليامن سوداني كرسبي مقرمش بالونز',175,210,'بقالة','',None),
 (5,'اليامن شوكولون ملون بالونز',140,175,'بقالة','',None),
 (6,'ذرة اسياني محمصة انواع بالونز',190,220,'بقالة','',None),
 (7,'سوداني مغطى بالشيكولاتة بالونز',175,210,'بقالة','',None),
 (8,'لب مغطى بالشيكولاتة بالونز',175,190,'بقالة','',None),
 (9,'مقرمشات مشكلة بالونز',92,110,'بقالة','',None),
 (10,'اريال مسحوق أوتوماتيك داوني او لافندر',485,695,'منظفات','٨ كجم',None),
 (11,'اريال جيل داوني او لافندر',318,390,'منظفات','٣.٦ كجم',None),
 (12,'تايد مسحوق أوتوماتيك داوني او لافندر',448,560,'منظفات','٨ كجم',None),
 (13,'اولد سبايس ستيك',239,295,'العناية الشخصية','٥٠ مل',None),
 (14,'اولويز روكسان لايليا سميكة طويلة جدا',118,160,'العناية الشخصية','٤٠ فوطة',40),
 (15,'اولويز روكسان سميكة طويلة',118,160,'العناية الشخصية','٤٤ فوطة',44),
 (16,'اولويز بروكتس بلس سميكة طويلة',118,160,'العناية الشخصية','٤٤ فوطة',44),
 (17,'اولويز بروكتس بلس سميكة طويلة جدا',118,160,'العناية الشخصية','٤٠ فوطة',40),
 (18,'بامبرز بريميوم حفاضات',439,490,'حاجات الأطفال','مقاس ٣-٦',None),
 (19,'جيليت بلوتو بلاس ماكينة اكياس',260,345,'العناية الشخصية','٢٠ كيس',20),
]

def build():
    out=[]
    for page,name,price,old,cat,size,pack in R:
        r=OrderedDict()
        r['store']=STORE; r['name']=name
        r['price']=float(price); r['oldPrice']=float(old)
        r['startDate']=START; r['endDate']=END; r['dateText']=DATE_TEXT
        r['endType']='date'; r['category']=cat; r['image']=''
        r['size']=size; r['alsoAt']=[]
        r['srcPage']='%s/p%02d'%(DIR,page); r['flyerFile']='%s/p%02d.jpg'%(DIR,page)
        r['srcBox']=list(BOX); r['pageNo']=page; r['srcWeb']=URL
        r['id']='fathalla-wk-p%02d'%page; r['flyer']='fathalla-'+SLUG
        r['printedDiscount']=None; r['packCount']=pack; r['unitPrice']=None
        r['discountCalc']=round((old-price)*100.0/old,1)
        out.append(r)
    return out

if __name__=='__main__':
    rows=build()
    if '--apply' in sys.argv:
        p=os.path.join(HERE,'offers.json'); data=json.load(open(p,encoding='utf-8'))
        data=[o for o in data if not str(o.get('id','')).startswith('fathalla-wk-')]+rows
        open(p,'w',encoding='utf-8').write(json.dumps(data,ensure_ascii=False,separators=(',',':')))
        print('applied',len(rows),'total',len(data))
    else:
        print('rows',len(rows))
