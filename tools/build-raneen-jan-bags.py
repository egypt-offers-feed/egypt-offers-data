#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — «January Bags Offers»: ٤٣ صفحة، ٣١ ديسمبر ٢٠٢٦ ← ٤ يناير ٢٠٢٧.
صفحات بمقاس واحد = صف؛ صفحات ٣ مقاسات = صف لكل مقاس (قاعدة main ٣٠ ديسمبر)."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'january-bags-offers-1'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/january-bags-offers-1'
START, END = '2026-12-31', '2027-01-04'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٤ يناير ٢٠٢٧'
STORE = 'رنين'
BOX = [3, 3, 94, 94]
C = 'عروض متنوعة'

# (page, name, [(size, price, old)], )
R = [
 (2,'شنطة مستلزمات بيبي Lupo bianco كانان',[('٢٠×٣٥×٤٥ سم',399,483)]),
 (3,'شنطة ترولي سيلكون ART ROCK BAG ٢ سوستة قفل رقمي',[('٢٥ بوصة',1599,2320)]),
 (4,'شنطة لاب توب Lupo bianco',[('١٦ بوصة',449,568)]),
 (5,'شنطة ترولي سيلكون ١ سوستة + سوستة توسيع',[('٢٤ بوصة',1875,2120)]),
 (6,'شنطة سفر ترولي ٤ ويليز',[('٢٧ بوصة',2175,2385),('٢٣ بوصة',1575,1750),('١٩ بوصة',1175,1243)]),
 (7,'شنطة سفر ترولي ٤ ويليز',[('٢٠ بوصة',1975,2120)]),
 (8,'شنطة سفر ترولي ٣ مقاسات',[('٢٨ بوصة',1775,2035),('٢٤ بوصة',1699,1945),('٢٠ بوصة',899,1043)]),
 (9,'شنطة سفر ترولي ٣ مقاسات',[('٢٨ بوصة',1775,1975),('٢٤ بوصة',1499,1750),('٢٠ بوصة',649,693)]),
 (10,'شنطة سفر ترولي ٣ مقاسات',[('٢٨ بوصة',1775,2035),('٢٤ بوصة',1699,1945),('٢٠ بوصة',899,1043)]),
 (11,'شنطة سفر ترولي ٣ مقاسات',[('٢٩ بوصة',1699,2420),('٢٥ بوصة',1599,2320),('٢١ بوصة',749,1058)]),
 (12,'شنطة ترولي سيلكون ART ROCK BAG ١ سوستة + سوستة توسيع قفل رقمي',[('٢٤ بوصة',1499,1750)]),
 (13,'شنطة مدرسية + بوك',[('٣١×٢٦ سم',399,498)]),
 (14,'شنطة مدرسية ٢ سوستة + بوك',[('٣٠×٤٠ سم',375,493)]),
 (15,'شنطة حضانة',[('١٢ بوصة',225,292)]),
 (16,'شنطة ظهر مايكروفايبر ٢ سوستة',[('١٦ بوصة',275,372)]),
 (17,'شنطة لاب توب اكس ترافيل Lupo bianco جلد مشحم',[('١٨ بوصة',1349,1760)]),
 (18,'شنطة لاب توب Lupo bianco اكس درجت',[('١٧ بوصة',1275,1605)]),
 (19,'شنطة لاب توب ترافيل Lupo bianco بوليسر ٦ سوستة',[('١٩ بوصة',1049,1338)]),
 (20,'شنطة لاب توب مالتى بوكيت Lupo bianco',[('١٧ بوصة',999,1243)]),
 (21,'شنطة لاب توب أكس جير Lupo bianco',[('١٧ بوصة',999,1293)]),
 (22,'شنطة لاب توب Grand Bange ووتربروف مدخل USB',[('٣٥×٤٧ سم',975,1243)]),
 (23,'شنطة لاب توب كلاس اكسفورد Lupo bianco',[('١٨ بوصة',899,1163)]),
 (24,'شنطة لاب توب Mega Bange',[('٢٩×٤٠ سم',799,1048)]),
 (25,'شنطة لاب توب اسبنشال',[('١٦ بوصة',749,958)]),
 (26,'شنطة لاب توب دريفت Lupo bianco جلد',[('١٨ بوصة',675,878)]),
 (27,'شنطة لاب توب Casual Meinali مدخل USB ووتربروف',[('٢٥×٣٧ سم',675,843)]),
 (28,'شنطة لاب توب دريفت Lupo bianco',[('١٨ بوصة',675,918)]),
 (29,'شنطة لاب توب Multi Meinali مدخل USB',[('١٨ بوصة',649,843)]),
 (30,'شنطة لاب توب بوكيت Lupo bianco',[('١٦ بوصة',499,663)]),
 (31,'شنطة رحالة CAT ART ROCK BAG مطاطة',[('٢٢ بوصة',499,663)]),
 (32,'شنطة لاب توب ووتربروف CAIRO ٣ سوستة',[('١٨ بوصة',299,387)]),
 (33,'شنطة هاند باق كتف Lupo bianco ٥ سوستة',[('٥٦×٢١×٢٥ سم',1049,1328)]),
 (34,'شنطة هاند باق ROVER Lupo bianco جلد',[('٦٠×٢٨×٤٠ سم',775,1008)]),
 (35,'شنطة هاندباج ROVER ١+٢ Lupo bianco ٦ سوستة',[('٣٠×٦٠×٥٠ سم',499,668)]),
 (36,'شنطة Extra Bange ووتربروف مدخل USB',[('٥٠×٤٧ سم',799,1013)]),
 (37,'شنطة يد ال دريفت Lupo bianco جلد محبب ٤ سوستة',[('٧×٢٥ سم',775,1008)]),
 (38,'شنطة يد دريفت Lupo bianco جلد محبب ٣ سوستة',[('١١×٢٢ سم',575,743)]),
 (39,'شنطة رحالة مقاس ٣٤×٥٥ سم',[('٣٤×٥٥ سم',599,768)]),
 (40,'شنطة كروس Kingsun مدخل USB',[('٢٠×٣٣ سم',449,618)]),
 (41,'شنطة كروس Mini Black مدخل USB',[('١٩×٣٠ سم',449,618)]),
 (42,'شنطة وسط حزام CAIRO ووتربروف',[('١٧×٢٧ سم',99,137)]),
 (43,'شنطة تخزين ١ سوستة',[('٥٨×٢٨ سم',225,322)]),
]

def build():
    out = []
    for page, name, variants in R:
        for vi, (size, price, old) in enumerate(variants, 1):
            r = OrderedDict()
            r['store'] = STORE
            r['name'] = name
            r['price'] = float(price)
            r['oldPrice'] = float(old)
            r['startDate'] = START
            r['endDate'] = END
            r['dateText'] = DATE_TEXT
            r['endType'] = 'date'
            r['category'] = C
            r['image'] = ''
            r['size'] = size
            r['alsoAt'] = []
            r['srcPage'] = '%s/p%02d' % (DIR, page)
            r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
            r['srcBox'] = list(BOX)
            r['pageNo'] = page
            r['srcWeb'] = URL
            suf = '' if len(variants) == 1 else '-v%d' % vi
            r['id'] = 'raneen-bg-jan-p%02d%s' % (page, suf)
            r['flyer'] = 'raneen-' + SLUG
            r['printedDiscount'] = None
            r['packCount'] = None
            r['unitPrice'] = None
            r['discountCalc'] = round((old - price) * 100.0 / old, 1)
            out.append(r)
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id','')).startswith('raneen-bg-jan-')] + rows
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
