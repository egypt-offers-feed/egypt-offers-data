#!/usr/bin/env python3
"""كازيون — Fresh Offers (فواكه/خضار/تمر) + Weekend Price Smash (٣١ ديسمبر ← ٢/٤ يناير)."""
import json, re, sys
from PIL import Image

C1 = dict(slug='fresh-offers-fruit-vegetables-dates', start='2026-12-31', end='2027-01-02',
          title='عروض فرش كازيون — فواكه وخضار وتمر', date='من ٣١ ديسمبر ٢٠٢٦ إلى ٢ يناير ٢٠٢٧', pages=2)
C2 = dict(slug='weekend-price-smash-offers', start='2026-12-31', end='2027-01-04',
          title='تحطيم الأسعار — ويك إند', date='من ٣١ ديسمبر ٢٠٢٦ إلى ٤ يناير ٢٠٢٧', pages=3)

# (page, [(name, size, price, oldPrice, printedDiscount, printedSavings, category, box, sv, su)])
ROWS = {
 'fresh-offers-fruit-vegetables-dates': {
  1: [
   ('بطاطا ١ كجم','١ كجم',11.95,14.95,20,3.00,'خضار وفاكهة',[30,12,26,28],1000.0,'g'),
   ('برتقال بسرة ١ كجم','١ كجم',19.95,24.95,20,5.00,'خضار وفاكهة',[62,12,36,27],1000.0,'g'),
   ('يوسفي ١ كجم','١ كجم',19.95,24.95,20,5.00,'خضار وفاكهة',[3,33,29,32],1000.0,'g'),
   ('قرع عسل ١ كجم','١ كجم',23.00,27.95,18,5.00,'خضار وفاكهة',[32,43,31,27],1000.0,'g'),
   ('شيكارة بطاطس ٣ كجم','٣ كجم',74.95,79.95,None,5.00,'خضار وفاكهة',[62,44,35,27],3000.0,'g'),
   ('موز بيكو ١ كجم','١ كجم',35.00,None,None,None,'خضار وفاكهة',[11,67,36,26],1000.0,'g'),
   ('شيكارة بصل أحمر ٣ كجم','٣ كجم',83.00,None,None,None,'خضار وفاكهة',[56,70,37,23],3000.0,'g'),
  ],
  2: [
   ('كانتلوب ١ كجم','١ كجم',20.95,25.95,19,5.00,'خضار وفاكهة',[26,12,32,27],1000.0,'g'),
   ('مانجو كيت ١ كجم','١ كجم',46.95,54.95,15,8.00,'خضار وفاكهة',[65,12,33,27],1000.0,'g'),
   ('سوداني محمص بقشرة ٥٠٠ جم','٥٠٠ جم',60.95,65.95,None,5.00,'بقالة',[9,41,29,27],500.0,'g'),
   ('تمر الوادي ٧٠٠ جم','٧٠٠ جم',59.95,68.95,13,9.00,'بقالة',[47,41,33,25],700.0,'g'),
   ('ليمون ١ كجم','١ كجم',26.95,29.95,10,3.00,'خضار وفاكهة',[9,66,31,28],1000.0,'g'),
   ('تمر القصيم ١ كجم','١ كجم',157.95,173.95,None,16.00,'بقالة',[57,66,38,26],1000.0,'g'),
  ],
 },
 'weekend-price-smash-offers': {
  1: [
   ('شيراتون سمن طبيعي ٧٠٠ جم','٧٠٠ جم',244.95,254.95,None,10.00,'زيوت وسمن',[3,17,32,30],700.0,'g'),
   ('أمريكانا فول مدمس سادة أصلي ٤٠٠ جم','٤٠٠ جم',21.95,None,None,None,'معلبات وعطارة',[65,17,34,29],400.0,'g'),
   ('دريا أرز ذهبي تايلاندي طويل الحبة ١ كجم','١ كجم',89.95,99.95,10,10.00,'مكرونة وأرز ودقيق',[34,30,33,30],1000.0,'g'),
   ('صافي زيت زيتون بكر ممتاز ٢٥٠ مل','٢٥٠ مل',199.95,219.95,None,20.00,'زيوت وسمن',[3,55,32,30],250.0,'ml'),
   ('الميزان طحينة ٢٢٥ جم','٢٢٥ جم',59.95,64.95,None,5.00,'بقالة',[65,55,34,30],225.0,'g'),
  ],
  2: [
   ('الميزان حلاوة سادة ٧٠٠ جم','٧٠٠ جم',124.95,147.50,15,22.55,'سكر وحلويات',[2,10,32,30],700.0,'g'),
   ('باندا جبنة مثلثات ٦ قطع','٦ قطع',49.95,59.95,17,10.00,'ألبان وأجبان',[65,10,34,30],None,None),
   ('فوكس عصير أنواع مختلفة ٢٥٠ مل','٢٥٠ مل',22.00,30.00,27,8.00,'مشروبات',[2,36,32,31],250.0,'ml'),
   ('هاينز كاتشب دوباك ٢٨٥ جم × ٢','٢٨٥ جم × ٢',75.95,None,None,None,'معلبات وعطارة',[34,30,33,33],570.0,'g'),
   ('أوكسي سائل أطباق بالليمون ٢٫٥ لتر','٢٫٥ لتر',106.95,124.95,14,18.00,'منظفات',[65,36,34,31],2500.0,'ml'),
  ],
  3: [
   ('ريكسونا سبراي حريري ١٥٠ مل','١٥٠ مل',144.95,158.95,None,14.00,'العناية الشخصية',[2,15,31,30],150.0,'ml'),
   ('سيگنال معجون أسنان مقاوم للتسوس ١٢٠ مل','١٢٠ مل',44.95,52.95,15,8.00,'العناية الشخصية',[2,38,31,31],120.0,'ml'),
   ('ريفولي أو جوي صابون ١٦٠ جم × ٢','١٦٠ جم × ٢',47.95,None,None,None,'العناية الشخصية',[34,25,33,33],320.0,'g'),
   ('موود صابون سائل للاستحمام أنواع مختلفة ٧٥٠ مل','٧٥٠ مل',79.95,109.95,27,30.00,'العناية الشخصية',[65,37,34,31],750.0,'ml'),
   ('موود صابون سائل لليدين أنواع مختلفة ٥٠٠ مل','٥٠٠ مل',59.95,79.95,25,20.00,'العناية الشخصية',[65,56,34,30],500.0,'ml'),
   ('غارنييه غسول الوجه ١٠٠ مل','١٠٠ مل',94.95,108.95,13,14.00,'العناية الشخصية',[2,66,31,30],100.0,'ml'),
   ('بيور رول أون حريمي أو رجالي ٥٠ مل','٥٠ مل',34.95,43.95,20,9.00,'العناية الشخصية',[34,68,33,29],50.0,'ml'),
  ],
 },
}

def pkey(name, size):
    return re.sub(r'[^0-9a-z\u0600-\u06ff]+','',name.lower())+'|'+re.sub(r'[^0-9a-z\u0600-\u06ff]+','',size.lower())

def unit(size, sv, su, price):
    if sv is None: return (None,None,None,None)
    if su=='g':
        return ('كجم','وزن',round(price*1000.0/sv,2),'كجم')
    if su=='ml':
        if sv<=50: return (None,None,None,None)   # non-food at <=50 ml: no unit price
        return ('لتر','حجم',round(price*1000.0/sv,2),'لتر')
    return (None,None,None,None)

def build():
    out=[]
    for cat in (C1,C2):
        pages=ROWS[cat['slug']]
        for page,rows in pages.items():
            for i,(name,size,price,old,pd_,ps,cat_,box,sv,su) in enumerate(rows,1):
                ub,ut,up,_=unit(size,sv,su,price)
                rec={'id':'kazyon-%s-p%02d-%02d'%('frs' if cat is C1 else 'wps',page,i),
                 'store':'كازيون','name':name,'price':price,'oldPrice':old,
                 'startDate':cat['start'],'endDate':cat['end'],'dateText':cat['date'],'endType':'date',
                 'category':cat_,'image':'','size':size,'sizeValue':sv,'sizeUnit':su or '',
                 'unitBasis':ub or '','unitType':ut or '','unitPrice':up,'alsoAt':[],
                 'srcPage':'kazyon/%s/p%02d'%(cat['slug'],page),'pageNo':page,
                 'flyerFile':'magazines/kazyon/%s/p%02d.jpg'%(cat['slug'],page),
                 'srcBox':box,'srcWeb':'https://www.wowdeals.me/eg/kazyon/catalogs/'+cat['slug'],
                 'printedDiscount':pd_,'printedSavings':ps,
                 'discountCalc':(round((old-price)/old*100,1) if old and old>price else None),
                 'availabilityNote':'حتى نفاد الكمية','branchNote':'٣ فروع',
                 'productKey':pkey(name,size)}
                out.append(rec)
    return out

if __name__=='__main__':
    rows=build()
    if '--apply' in sys.argv:
        d=json.load(open('offers.json',encoding='utf-8'))
        have={r['id'] for r in d}
        add=[r for r in rows if r['id'] not in have]
        d.extend(add)
        json.dump(d,open('offers.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
        print('added',len(add),'total',len(d))
    else:
        print('rows',len(rows))
