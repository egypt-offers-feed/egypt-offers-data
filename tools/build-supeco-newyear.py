#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""سوپيكو — «New Year Weekend Offers»: ١٩ صفحة، ١٨ صف (كارت لكل صفحة).
٥ صفوف السعر القديم المطبوع فيها اتعارض مع فقاعة «وفر» المطبوعة → oldPrice فاضي."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'new-year-weekend-offers'
DIR = 'magazines/supeco-egypt/' + SLUG
URL = 'https://www.wowdeals.me/eg/supeco-egypt/catalogs/new-year-weekend-offers'
START, END = '2026-12-31', '2027-01-03'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٣ يناير ٢٠٢٧'
STORE = 'سوپيكو'
BOX = [3, 3, 94, 94]

# page, name, price, oldPrice|None, category, size
R = [
 (2,'اللحمة المفرومة بقرى مجمدة',129.99,None,'لحوم ودواجن وأسماك','١ كجم'),
 (3,'ياسمينا زبدة ميزان بيضاء / صفراء',117.99,149.99,'ألبان وأجبان','١ كجم'),
 (4,'سهل زيت خليط',318.99,350.99,'بقالة','٤ لتر'),
 (5,'جواهر مكرونة أنواع',10.99,13.99,'بقالة','٣٥٠ جم'),
 (6,'شاي الربيع الأقوى ناعم',107.99,117.99,'مشروبات','١٠٠ فتلة'),
 (7,'لاتينو قهوة سريعة التحضير جولد',104.99,112.99,'مشروبات','١٠٠ جم'),
 (8,'دانون جبن شوكولاتة / موز',9.99,12.99,'ألبان وأجبان','١٩٠ مللي'),
 (9,'مونتنا ملوخية مجمدة',17.99,None,'مجمدات','٤٠٠ جم'),
 (10,'مونتنا بامية قاين مجمدة',24.99,None,'مجمدات','٤٠٠ جم'),
 (11,'برايفت فوط صحية سوير',68.99,None,'العناية الشخصية','٢٠+١٠'),
 (12,'برايفت فوط صحية ليلي',61.99,79.99,'العناية الشخصية','١٦+٨'),
 (13,'هايبز حفاضات أطفال',249.99,279.99,'حاجات الأطفال','مقاس ١-٥'),
 (14,'هايبز حفاضات أطفال',309.99,None,'حاجات الأطفال','مقاس ٣-٦'),
 (15,'هايبز حفاضات أطفال',364.99,384.99,'حاجات الأطفال','مقاس ٥-٦'),
 (16,'سيتي روز مناديل وجه ميديام',71.99,79.99,'مناديل وورقيات','٣ × ١٠٠ منديل'),
 (17,'برسيل جل غسيل + برسيل ٨٠٠ جم',304.99,344.99,'منظفات','٣.٩ لتر + ٨٠٠ جم'),
 (18,'اريال بودر أوتوماتك',449.99,563.99,'منظفات','٨ كجم'),
 (19,'شايني سائل أطباق',89.99,99.99,'منظفات','٤ لتر'),
]

def build():
    out=[]
    for page,name,price,old,cat,size in R:
        r=OrderedDict()
        r['store']=STORE; r['name']=name
        r['price']=float(price)
        r['oldPrice']=float(old) if old else None
        r['startDate']=START; r['endDate']=END; r['dateText']=DATE_TEXT
        r['endType']='date'; r['category']=cat; r['image']=''
        r['size']=size; r['alsoAt']=[]
        r['srcPage']='%s/p%02d'%(DIR,page); r['flyerFile']='%s/p%02d.jpg'%(DIR,page)
        r['srcBox']=list(BOX); r['pageNo']=page; r['srcWeb']=URL
        r['id']='supeco-ny-p%02d'%page; r['flyer']='supeco-'+SLUG
        r['printedDiscount']=None; r['packCount']=3 if page==16 else None
        r['unitPrice']=float(price) if page in (2,3) else None  # ١ كجم: سعر الكيلو = سعر الوحدة
        if page in (2, 3):  # سعر الكيلو لازم يكون وراه مقاس: ١ كجم
            r['sizeValue'] = 1.0; r['sizeUnit'] = 'kg'; r['unitBasis'] = 'كجم'; r['unitType'] = 'وزن'
        if page in (2,3): r['unitBasis']='كجم'; r['unitType']='وزن'; r['sizeUnit']='kg'
        r['discountCalc']=round((old-price)*100.0/old,1) if old else None
        out.append(r)
    return out

if __name__=='__main__':
    rows=build()
    if '--apply' in sys.argv:
        p=os.path.join(HERE,'offers.json'); data=json.load(open(p,encoding='utf-8'))
        data=[o for o in data if not str(o.get('id','')).startswith('supeco-ny-')]+rows
        open(p,'w',encoding='utf-8').write(json.dumps(data,ensure_ascii=False,separators=(',',':')))
        print('applied',len(rows),'total',len(data))
    else:
        print('rows',len(rows))
