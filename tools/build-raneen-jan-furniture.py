#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — «January Furniture Offers»: ٤٥ صفحة، ٥٠ صف (ص٢–ص٤٥؛ ص١ غلاف، وصفحات فيها كارتين)."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'january-furniture-offers'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/january-furniture-offers'
START, END = '2026-12-31', '2027-01-04'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٤ يناير ٢٠٢٧'
STORE = 'رنين'
C = 'مفروشات'
BOX1 = [3, 3, 94, 94]
BOXL = [2, 3, 47, 94]
BOXR = [51, 3, 47, 94]
# (page, card, name, price, oldPrice, size, box)
R = [
 (2,1,'ترابيزة مودرن خشب ٢ دور',799,998,'٤٥×٦٥ سم',BOX1),
 (3,1,'ركنة فيستا ٢ قطعة',12999,14840,'٢٠٠×١٠٠ سم',BOX1),
 (4,1,'سانداس مليفيس ٢ مكون',3199,3930,'',BOXL),
 (4,2,'كرسي معدن منجد جلد',749,930,'',BOXR),
 (5,1,'فلاش معدن خشب ١ × ٣',7999,9825,'',BOX1),
 (6,1,'طقم أنتريه ٣ قطع',38999,44050,'٣ قطع',BOX1),
 (7,1,'ركنة خشب موسكي ٦ قطع',23999,26640,'٦ قطع',BOX1),
 (8,1,'ركنة ٢ قطعة ميامي معدن + خشب',21499,25700,'٢ قطعة',BOX1),
 (9,1,'سفرة مودرن خشب تايلاندي MDF',15999,18770,'',BOX1),
 (10,1,'كرسي ليزي بوي',11999,15100,'',BOX1),
 (11,1,'ركنة خشب موسكي ٢ قطعة',11499,19600,'٢ قطعة',BOX1),
 (12,1,'كنبة دهب معدن خشب ١ × ٣',10999,13500,'',BOX1),
 (13,1,'كنبة نيو ماكس معدن خشب ١ × ٣',8599,10800,'',BOX1),
 (14,1,'كنبة ماس معدن خشب ١ × ٣',8299,10300,'',BOX1),
 (15,1,'كنبة فري جاجوار',7999,9505,'',BOX1),
 (16,1,'سرير خشب زان',6299,7270,'١٢٠×١٩٥ سم',BOX1),
 (17,1,'دولاب خشب شب بورد',6299,7125,'',BOX1),
 (18,1,'جزامة خشب MDF',4699,5000,'',BOX1),
 (19,1,'دولاب خشب شب بورد',4699,5405,'',BOXL),
 (19,2,'ساندل مودرن معدن',499,618,'',BOXR),
 (20,1,'ترابيزة تلفزيون خشب MDF',3899,4650,'',BOX1),
 (21,1,'جزامة خشب MDF',3599,4340,'',BOX1),
 (22,1,'ترابيزة تلفزيون معلقة خشب MDF',3599,4355,'',BOX1),
 (23,1,'سرير معدن مفصلي',3399,4220,'',BOX1),
 (24,1,'جزامة خشبية MDF',3199,3870,'',BOX1),
 (25,1,'طقم ترابيزة ٢ قطعة',2799,2880,'٢ قطعة',BOX1),
 (26,1,'جزامة خشب شب بورد',2175,2595,'',BOX1),
 (27,1,'كرسي بلاستيك',949,1128,'',BOXL),
 (27,2,'جزامة خشب شب بورد',2175,2595,'',BOXR),
 (28,1,'ترابيزة مستطيلة رجل V شكل',1999,2455,'٨٠×٤٩ سم',BOX1),
 (29,1,'ترابيزة تلفزيون خشب شب بورد',1799,2285,'',BOX1),
 (30,1,'جزامة خشب شب بورد',1499,1805,'',BOXL),
 (30,2,'كرسي سلم معدن + بلاستيك',899,1108,'',BOXR),
 (31,1,'جزامة خشب شب بورد',1499,1810,'',BOX1),
 (32,1,'كرسي بقاعدة اكريليك',1349,1705,'',BOX1),
 (33,1,'ترابيزة جانبية معدن مستطيرة',1275,1550,'',BOXL),
 (33,2,'ترابيزة بلاستيك الوطنية',899,1033,'',BOXR),
 (34,1,'بين باج ووتربروف Penguin',1199,1463,'٥٥-٧٠ سم',BOX1),
 (35,1,'كرسي بار معدن قابل للطي',1099,1363,'',BOX1),
 (36,1,'طقم ترابيزات متداخلة ٣ قطع',1049,1328,'٣ قطع',BOX1),
 (37,1,'كرسي بلاستيك + معدن',949,1203,'',BOXL),
 (37,2,'طقم ترابيزات MDF خشب',775,983,'',BOXR),
 (38,1,'الوطنية كرسي بلاستيك',949,1128,'٥٣×٥٦.٥ سم',BOX1),
 (39,1,'الوطنية ترابيزة بلاستيك',899,1033,'٥١×٣٦ سم',BOX1),
 (40,1,'ستاند ملابس معدن',749,958,'١٢٠×١٦٠×٤٠ سم',BOX1),
 (41,1,'كرسي بلاستيك × معدن',549,668,'٣٠×٣٥ سم',BOX1),
 (42,1,'كرسي معدن + بلاستيك قابل للطي بظهر',499,623,'',BOX1),
 (43,1,'كرسي بلاستيك × معدن',399,478,'٣٠×٣٠ سم',BOX1),
 (44,1,'ترابيزة خشب MDF مستديرة',200,322,'٣٥×٥٠ سم',BOX1),
 (45,1,'ترابيزة جانبية خشب + معدن',200,301,'٣٨×٥٩ سم',BOX1),
]

def build():
    out=[]
    for page,card,name,price,old,size,box in R:
        r=OrderedDict()
        r['store']=STORE; r['name']=name
        r['price']=float(price); r['oldPrice']=float(old)
        r['startDate']=START; r['endDate']=END; r['dateText']=DATE_TEXT
        r['endType']='date'; r['category']=C; r['image']=''
        r['size']=size; r['alsoAt']=[]
        r['srcPage']='%s/p%02d'%(DIR,page); r['flyerFile']='%s/p%02d.jpg'%(DIR,page)
        r['srcBox']=list(box); r['pageNo']=page; r['srcWeb']=URL
        r['id']='raneen-fur-jan-p%02d-c%d'%(page,card); r['flyer']='raneen-'+SLUG
        r['printedDiscount']=None; r['packCount']=None; r['unitPrice']=None
        r['discountCalc']=round((old-price)*100.0/old,1)
        out.append(r)
    return out

if __name__=='__main__':
    rows=build()
    if '--apply' in sys.argv:
        p=os.path.join(HERE,'offers.json'); data=json.load(open(p,encoding='utf-8'))
        data=[o for o in data if not str(o.get('id','')).startswith('raneen-fur-jan-')]+rows
        open(p,'w',encoding='utf-8').write(json.dumps(data,ensure_ascii=False,separators=(',',':')))
        print('applied',len(rows),'total',len(data))
    else:
        print('rows',len(rows))
