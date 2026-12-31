#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — «Flash Sale Friday Hourly Deals»: ٤٥ صفحة، ١ يناير ٢٠٢٧، ٣ بلوكات ساعية.
١٣ صف بس؛ الباقي صفحات خصم/هدايا مفيش عليها سعر منتج.
كل صف بياخد endType: datetime + الساعة المطبوعة (قاعدة main ٣١ ديسمبر ١٥:٤٦)."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'flash-sale-friday-hourly-deals'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/flash-sale-friday-hourly-deals'
START = END = '2027-01-01'
DATE_TEXT = '١ يناير ٢٠٢٧'
STORE = 'رنين'
BOX = [3, 3, 94, 94]
B1 = ('15:00', '16:00')   # من ٣ - ٤ مساءً
B2 = ('18:00', '19:00')   # من ٦ - ٧ مساءً
B3 = ('21:00', '22:00')   # من ٩ - ١٠ مساءً

# page, name, price, old, category, size, block
R = [
 (2,'طقم أدوات مائدة ٨٧ قطعة شنطة جلد',899,1483,'منزل وأجهزة','٨٧ قطعة',B1),
 (3,'راديو كهربائي SOKANY جوان',280,385,'إلكترونيات','',B1),
 (14,'طقم طاجن زجاج حرارى ٢ قطعة بركام زكى',399,605,'منزل وأجهزة','٢ قطعة',B2),
 (15,'غلاية ستانلس CBRN',179,269,'منزل وأجهزة','١.٥ لتر',B2),
 (21,'مرتبة سرير إنجلادر فيكتوريا',11399,13260,'مفروشات','١٦٠×١٩٥ سم',B2),
 (26,'فلتر تانك ٥ مراحل باور',1289,1489,'منزل وأجهزة','٥ مراحل',B2),
 (29,'موتوسيكل شحن ٦ فولت كوبرا MOTOR RIDER بلاستيك',4349,6290,'حاجات الأطفال','٦ فولت',B2),
 (34,'٣ بوكسر رجالي DICE أشكال وألوان مختلفة',209,297,'ملابس','M - 3XL',B3),
 (37,'مرتبة فرست ريبوند German',5499,8036,'مفروشات','١٢٠×١٩٥ سم',B3),
 (39,'ركنة جوليت ٣ قطع خشب موسكى تنجيد كتان',14499,22085,'مفروشات','٣ قطع',B3),
 (41,'طقم أركوبال إماراتى ٢٤ قطعة Luminarc',999,1388,'منزل وأجهزة','٢٤ قطعة',B3),
 (42,'بوتاجاز ٤ شعلة NOUR سطح ستانلس',5149,5900,'منزل وأجهزة','٥٥×٥٥ سم',B3),
 (43,'شاشة سينكس ٣٢ بوصة Synix HD Frameless',4555,5074,'إلكترونيات','٣٢ بوصة',B3),
]

def build():
    out=[]
    for page,name,price,old,cat,size,blk in R:
        r=OrderedDict()
        r['store']=STORE; r['name']=name
        r['price']=float(price); r['oldPrice']=float(old)
        r['startDate']=START; r['endDate']=END; r['dateText']=DATE_TEXT
        r['endType']='datetime'
        r['startTime']=blk[0]; r['endTime']=blk[1]
        r['category']=cat; r['image']=''
        r['size']=size; r['alsoAt']=[]
        r['srcPage']='%s/p%02d'%(DIR,page); r['flyerFile']='%s/p%02d.jpg'%(DIR,page)
        r['srcBox']=list(BOX); r['pageNo']=page; r['srcWeb']=URL
        r['id']='raneen-ff-p%02d'%page; r['flyer']='raneen-'+SLUG
        r['printedDiscount']=None; r['packCount']=None; r['unitPrice']=None
        r['discountCalc']=round((old-price)*100.0/old,1)
        out.append(r)
    return out

if __name__=='__main__':
    rows=build()
    if '--apply' in sys.argv:
        p=os.path.join(HERE,'offers.json'); data=json.load(open(p,encoding='utf-8'))
        data=[o for o in data if not str(o.get('id','')).startswith('raneen-ff-')]+rows
        open(p,'w',encoding='utf-8').write(json.dumps(data,ensure_ascii=False,separators=(',',':')))
        print('applied',len(rows),'total',len(data))
    else:
        print('rows',len(rows))
