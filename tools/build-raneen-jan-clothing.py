#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — «January Clothing & Footwear Offers»: ٣٧ صفحة، ٢٩ صف (ص٣–ص٣١؛ ص٢ غلاف وص٣٢–ص٣٧ صفحات خصم علامات مفيش فيها سعر)."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'january-clothing-footwear-offers-1'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/january-clothing-footwear-offers-1'
START, END = '2026-12-31', '2027-01-02'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٢ يناير ٢٠٢٧'
STORE = 'رنين'
BOX = [3, 3, 94, 94]
C = 'ملابس'

R = [
 (3,'كوتشي رجالي جلد شبك',249,449,'٤١-٤٥'),
 (4,'بادي دريمي بكم قطن ليكرا ألوان',99,119,'M - 4XL'),
 (5,'طقم دفاية رجالي ورة داخلية',499,615,'٤-٧'),
 (6,'كوتشي دريمي جلد رباط ألوان',499,799,'٣٧-٤١'),
 (7,'كوتشي دريمي رباط نعل إيفا',399,499,'٣٧-٤١'),
 (8,'كوتشي دريمي نعل إيفا',399,499,'٣٧-٤١'),
 (9,'كوتشي دريمي تريكو رباط سادة نعل إيفا',399,599,'٣٧-٤١'),
 (10,'كوتشي دريمي جلد شبك أسود مطبوع زوك',249,449,'٣٧-٤١'),
 (11,'سكتشر بنص رجالي إيفا تريكو ألوان',399,699,'٤١-٤٥'),
 (12,'حذاء بنص رجالي كاجوال جلد أسود نعل بونان أشكال',349,599,'٤١-٤٦'),
 (13,'حذاء جلد رجالي ألوان نعل بونان',349,599,'٤١-٤٦'),
 (14,'سليبر رجالي ووش خياطة',299,399,'٤١-٤٦'),
 (15,'كوتشي رجالي تريكو ألوان',249,399,'٤١-٤٥'),
 (16,'سليبر رجالي جلد ووش بني',199,299,'٤١-٤٦'),
 (17,'كوتشي أطفال تريكو نعل إيفا',249,349,'٢٨-٣١'),
 (18,'قميص رجالي سادة جردن ألوان',449,599,'S - 2XL'),
 (19,'طقم دفاية دريمي ورة داخلية',399,495,'L - 3XL'),
 (20,'بنطلون جينز رجالي',399,499,'٣٢-٤٢'),
 (21,'هودي بزك أطفال ألوان',349,499,'٤ إلى ١٠'),
 (22,'طقم دفاية أطفال ورة داخلية',299,350,'٧-١٦'),
 (23,'بنطلون بزك أطفال قطن باستك ألوان',299,449,'٤-١٠'),
 (24,'بنطلون رجالي سوفت ألوان',249,449,'M - 3XL'),
 (25,'٣ بوكسر رجالي DICE أشكال وألوان مختلفة',229,297,'M - 3XL'),
 (26,'٢ ملابس رجالي DICE سبور',229,258,''),
 (27,'شال موهير عريض ألوان وأشكال',149,199,''),
 (28,'بنطلون دريمي قطن ليكرا ألوان',99,129,'M - 4XL'),
 (29,'طقم اندر دريمي ٢ قطعة ليكرا جيرسي ألوان',99,129,'M - 3XL'),
 (30,'شورت دريمي قطن ليكرا مقاسات مختلفة',79,99,''),
 (31,'طرحة دريمي جيل سادة ألوان مختلفة',59,79,'١٧٥-٥٠ سم'),
]

def build():
    out=[]
    for page,name,price,old,size in R:
        r=OrderedDict()
        r['store']=STORE; r['name']=name
        r['price']=float(price); r['oldPrice']=float(old)
        r['startDate']=START; r['endDate']=END; r['dateText']=DATE_TEXT
        r['endType']='date'; r['category']=C; r['image']=''
        r['size']=size; r['alsoAt']=[]
        r['srcPage']='%s/p%02d'%(DIR,page); r['flyerFile']='%s/p%02d.jpg'%(DIR,page)
        r['srcBox']=list(BOX); r['pageNo']=page; r['srcWeb']=URL
        r['id']='raneen-cl-jan-p%02d'%page; r['flyer']='raneen-'+SLUG
        r['printedDiscount']=None; r['packCount']=None; r['unitPrice']=None
        r['discountCalc']=round((old-price)*100.0/old,1)
        out.append(r)
    return out

if __name__=='__main__':
    rows=build()
    if '--apply' in sys.argv:
        p=os.path.join(HERE,'offers.json'); data=json.load(open(p,encoding='utf-8'))
        data=[o for o in data if not str(o.get('id','')).startswith('raneen-cl-jan-')]+rows
        open(p,'w',encoding='utf-8').write(json.dumps(data,ensure_ascii=False,separators=(',',':')))
        print('applied',len(rows),'total',len(data))
    else:
        print('rows',len(rows))
