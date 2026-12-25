#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: january-electrical-appliance-offers — ٧ صفحات، ٥٤ صف."""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
SLUG = 'raneen/january-electrical-appliance-offers'
DIR = 'magazines/' + SLUG
START = '2026-12-27'
END = '2026-12-31'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-electrical-appliance-offers'
BRANCH = 'جميع الفروع'
DATE_TEXT = 'من ٢٧ حتى ٣١ ديسمبر ٢٠٢٦ — في جميع فروع رنين'
CAT = 'منزل وأجهزة'

CARDS = [
 (2,1,'LG شاشة ٤٣ بوصة RECEIVER - SMART - UHD','٤٣ بوصة',15999,17449),
 (2,2,'LG شاشة ٥٠ بوصة RECEIVER - SMART - UHD','٥٠ بوصة',21299,22749),
 (2,3,'LG شاشة ٦٥ بوصة RECEIVER - SMART - UHD','٦٥ بوصة',27499,29299),
 (2,4,'FRESH شاشة ٣٢ بوصة FRAMELESS - HD - HDMI','٣٢ بوصة',5999,6174),
 (2,5,'FRESH شاشة ٤٠ بوصة SMART GOOGLE - FHD','٤٠ بوصة',11499,12029),
 (2,6,'FRESH شاشة ٥٥ بوصة SMART - FRAMELESS - UHD','٥٥ بوصة',20499,21649),
 (2,7,'ARMADILLO شاشة ٣٢ بوصة HD','٣٢ بوصة',5199,5674),
 (2,8,'Haier شاشة ٤٣ بوصة QLED - GOOGLE - FRAMELESS REMOTE VOICE CONTROL','٤٣ بوصة',12799,13229),
 (2,9,'VIEW شاشة ٥٠ بوصة SMART - FHD - ANDROID','٥٠ بوصة',12888,14529),
 (3,1,'FRESH ثلاجة ٢ باب ٥٧٠ لتر - نوفروست','٥٧٠ لتر',37499,39599),
 (3,2,'KIRIAZI ثلاجة ٢ باب ٤٥٠ لتر - نوفروست','٤٥٠ لتر',31499,32445),
 (3,3,'FRESH ثلاجة ٢ باب ٤٧١ لتر','٤٧١ لتر',27899,29299),
 (3,4,'FRESH ديب فريزر رأسي ٧ درج','٧ درج',23799,25099),
 (3,5,'unionaire ثلاجة ٢ باب ٣٧٠ لتر - نوفروست','٣٧٠ لتر',19099,20299),
 (3,6,'unionaire ديب فريزر رأسي ٦ درج - نوفروست','٦ درج',18699,19389),
 (3,7,'beko ثلاجة ٢ باب ٣٥٠ لتر - نوفروست','٣٥٠ لتر',17999,18349),
 (3,8,'beko ديب فريزر أفقي ٢٠٥ لتر','٢٠٥ لتر',16599,16949),
 (3,9,'unionaire ثلاجة ١ باب ٢٨٠ لتر ديفروست','٢٨٠ لتر',10899,11629),
 (4,1,'Haier غسالة أوتوماتيك ٩ كيلو - إنفرتر - دفع مباشر - ١٤٠٠ لفة','٩ كيلو',27599,29099),
 (4,2,'Haier غسالة أوتوماتيك ٨ كيلو - إنفرتر - ١٤٠٠ لفة','٨ كيلو',18449,19549),
 (4,3,'OCEAN غسالة أوتوماتيك ٨ كيلو','٨ كيلو',18399,19739),
 (4,4,'SONAI غسالة فوق أوتوماتيك ١٢ كيلو','١٢ كيلو',11799,12529),
 (4,5,'CASTLE غسالة هاف أوتوماتيك ١٤ كيلو','١٤ كيلو',9099,9354),
 (4,6,'FRESH غسالة هاف أوتوماتيك ٨ كيلو','٨ كيلو',7699,7974),
 (5,1,'ZANUSSI بوتاجاز ٥ شعلة','مقاس ٦٠×٩٠ سم',29199,30099),
 (5,2,'beko بوتاجاز ٥ شعلة','مقاس ٦٠×٩٠ سم',18499,18549),
 (5,3,'Midea بوتاجاز ٥ شعلة','مقاس ٦٠×٩٠ سم',17849,18049),
 (5,4,'FRESH بوتاجاز ٥ شعلة','مقاس ٦٠×٩٠ سم',17499,18049),
 (5,5,'White Point بوتاجاز ٥ شعلة','مقاس ٦٠×٩٠ سم',15199,15899),
 (5,6,'unionaire بوتاجاز ٥ شعلة','مقاس ٦٠×٩٠ سم',12199,12530),
 (5,7,'unionaire بوتاجاز ٥ شعلة','مقاس ٦٠×٩٠ سم',11899,12429),
 (5,8,'IMPERIAL بوتاجاز ٥ شعلة','مقاس ٨٥×٦٠ سم',10999,11900),
 (5,9,'SWISS PRO بوتاجاز ٥ شعلة','مقاس ٦٠×٩٠ سم',8999,9874),
 (6,1,'SHARP قلاية بدون زيت ٨ لتر - ٢ درج','٨ لتر',10699,12089),
 (6,2,'ICO فرن كهربائي ٤٥ لتر - شواية - لمبة ١٨٠٠ وات','٤٥ لتر',3299,3529),
 (6,3,'CASTLE ميكروويف كهربائي ٢٠ لتر','٢٠ لتر',5149,5459),
 (6,4,'SWISS PRO كبة ٢ لتر - ٦ شفرات - ٧٠٠ وات','٢ لتر',1399,1619),
 (6,5,'ICO مضرب خفق ٥ سرعات - ٥٠٠ وات','٥ سرعات',1449,1499),
 (6,6,'ONE LIFE خلاط ٥٠٠ وات - دورق ١.٥ لتر + مطحنة','١.٥ لتر',1699,1799),
 (6,7,'BISSELL مكنسة كروس ويف ٣٤٠ وات','٣٤٠ وات',18499,20049),
 (6,8,'SARY مكواة بخار قاعدة سيراميك - ٢٢٠٠ وات','٢٢٠٠ وات',949,1309),
 (6,9,'ARION غلاية يبركس ٢.٢ لتر - ١٥٠٠ وات','٢.٢ لتر',599,717),
 (6,10,'CASTLE شفاط حائط ٣٠ سم شفط وطرد','٣٠ سم',1399,1499),
 (6,11,'ARION صاعق ناموس ٢ لمبة - ١٨ وات','٢ لمبة',909,987),
 (6,12,'MEDIATECH مبرد مياه ٣ حنفية','٣ حنفية',5199,5549),
 (7,1,'Haier تكييف ١.٥ حصان بارد - إنفرتر','١.٥ حصان',21999,24449),
 (7,2,'beko تكييف ١.٥ حصان بارد / ساخن - إنفرتر','١.٥ حصان',20499,26999),
 (7,3,'Hisense تكييف ١.٥ حصان بارد / ساخن - إنفرتر','١.٥ حصان',24999,27599),
 (7,4,'SHARP تكييف ٢.٢٥ حصان بارد / ساخن - إنفرتر','٢.٢٥ حصان',50999,53499),
 (7,5,'beko تكييف ٢.٢٥ حصان بارد / ساخن - إنفرتر','٢.٢٥ حصان',40999,41999),
 (7,6,'unionaire تكييف ١.٧٥ حصان بارد - إنفرتر','١.٧٥ حصان',20999,26599),
 (7,7,'Haier تكييف ٣ حصان بارد - إنفرتر','٣ حصان',44999,46599),
 (7,8,'Hisense تكييف ٣ حصان بارد / ساخن - إنفرتر','٣ حصان',42999,44599),
 (7,9,'unionaire تكييف ٣ حصان بارد / ساخن - إنفرتر','٣ حصان',40499,41599),
]

def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')

def build():
    out = []
    for page, seq, name, size, price, old in CARDS:
        out.append({
            'id': 'raneen-jae-p%02d-%02d' % (page, seq),
            'store': STORE, 'name': name,
            'price': float(price), 'oldPrice': float(old),
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size,
            'sizeValue': None, 'sizeUnit': None, 'unitBasis': None, 'unitType': None, 'unitPrice': None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page), 'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcWeb': SRC_WEB, 'printedDiscount': None, 'printedSavings': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': None, 'branchNote': BRANCH,
            'productKey': pkey(name, size),
        })
    return out

if __name__ == '__main__':
    rows = build()
    print('rows:', len(rows))
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('CLASH', clash); sys.exit(1)
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
