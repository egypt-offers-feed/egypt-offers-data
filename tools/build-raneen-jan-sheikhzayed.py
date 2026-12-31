#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — «January Offers – Sheikh Zayed Branch»: ٣٩ صفحة، ٣٨ صف (ص٢–ص٣٩، كارت لكل صفحة)."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'january-offers-sheikh-zayed-branch'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/january-offers-sheikh-zayed-branch'
START, END = '2026-12-31', '2027-01-02'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٢ يناير ٢٠٢٧'
STORE = 'رنين'
BRANCH = 'فرع الشيخ زايد فقط'
BOX = [3, 3, 94, 94]
A, E, F = 'منزل وأجهزة', 'إلكترونيات', 'مفروشات'

R = [
 (2,'طقم حلل ألومنيوم ٤٠ قطعة - مصبي',8099,10000,A,'٤٠ قطعة'),
 (3,'طقم أواني طهي ٩ قطع لازورد جرانيت أسود',1705,2199,A,'٩ قطع'),
 (4,'طقم أواني طهي لازورد ٧ قطع بمبال أحمر داكن',1222,1799,A,'٧ قطع'),
 (5,'تكييف سبليت Midea 2.25 حصان بارد / ساخن إنفرتر',39525,42000,A,'2.25 حصان'),
 (6,'ديب فريزر نوفروست TOSHIBA رأسي ٧ درج',28739,32149,A,'٧ درج'),
 (7,'غسالة ملابس فول أوتوماتيك LG ٩ كيلو ١٤٠٠ لفة واي فاي',27444,31119,A,'٩ كيلو'),
 (8,'غسالة أطباق BOSCH ١٣ فرد ٦ برامج ٦٠ سم ديجيتال',27102,29808,A,'١٣ فرد'),
 (9,'تكييف سبليت Carrier 1.5 حصان إنفرتر بارد فقط',27049,29550,A,'1.5 حصان'),
 (10,'تلاجة كومبي نو فروست إينوكس BOSCH ٢ باب ٣٣٠ لتر',26549,30050,A,'٣٣٠ لتر'),
 (11,'غسالة ملابس فوق أوتوماتيك LG ١٧ كيلو تحميل علوي',25335,27035,A,'١٧ كيلو'),
 (12,'تلفزيون Haier ٦٥ بوصة سمارت 4K بدون إطار H65K850UX',23074,27025,E,'٦٥ بوصة'),
 (13,'ديب فريزر رأسي FRESH ٦ درج تحكم باللمس',22364,25115,A,'٦ درج'),
 (14,'تلاجة نوفروست BOSCH ٢ باب ٣٦٥ لتر',22249,25193,A,'٣٦٥ لتر'),
 (15,'غسالة ملابس فول أوتوماتيك LG ٧ كيلو ١٤٠٠ لفة واي فاي',19844,22383,A,'٧ كيلو'),
 (16,'تكييف سبليت Midea 1.5 حصان أكسير برو بارد فقط بضمان الوكيل',19550,22106,A,'1.5 حصان'),
 (17,'تلاجة نوفروست FRESH ٢ باب ٣٢٩ لتر ميكانيكال',19099,21385,A,'٣٢٩ لتر'),
 (18,'بوتاجاز غاز BOSCH ٩٠ سم ٥ شعلة',17844,23045,A,'٩٠ سم'),
 (19,'ديب فريزر رأسي unionaire نوفروست ٦ درج ٢٣٠ لتر ديجيتال',17049,19594,A,'٢٣٠ لتر'),
 (20,'بوتاجاز غاز ZANUSSI ٥ شعلة مقاس ٩٠×٦٠ سم',15590,17456,A,'٩٠×٦٠ سم'),
 (21,'تلفزيون LG سمارت ٤٣ بوصة FHD LED مزود بريسيفر داخلي',15549,18025,E,'٤٣ بوصة'),
 (22,'غسالة ملابس فول أوتوماتيك Haier إنفرتر ٨ كيلو',15299,17063,A,'٨ كيلو'),
 (23,'تلاجة ٢ باب unionaire نوفروست ٣٣٠ لتر إنفرتر شاشة ديجيتال باللمس',14200,16009,A,'٣٣٠ لتر'),
 (24,'تلفزيون Haier ٤٣ بوصة سمارت جوجل FHD بدون إطار H43S80GFX',13024,14602,E,'٤٣ بوصة'),
 (25,'مكنسة كهربائية BOSCH لتنظيف الأرض والسجاد ٢٠٠٠ وات',13009,15000,A,'٢٠٠٠ وات'),
 (26,'ميكروويف سولو TORNADO ٢٥ لتر ٩٠٠ وات',7900,8500,A,'٢٥ لتر'),
 (27,'مفرمة طعام بالحجم الكامل BOSCH ٩٠٠ وات',3691,7800,A,'٩٠٠ وات'),
 (28,'دفاية سيراميك TORNADO ٢٠٠٠ وات ١٦ م٣ ريموت',6179,7500,A,'٢٠٠٠ وات'),
 (29,'سخان مياه غاز ARISTON ١٠ لتر',5999,6500,A,'١٠ لتر'),
 (30,'صانع سندوتشات BLACK+DECKER ١٤٠٠ وات',3419,4219,A,'١٤٠٠ وات'),
 (31,'سخان مياه كهربائي ريلاكس FRESH ٥٠ لتر أبيض',3339,3850,A,'٥٠ لتر'),
 (32,'هاند بلندر Mienta ١٠٠٠ وات متعدد الاستخدام مزود بوعاء كبة',1909,2163,A,'١٠٠٠ وات'),
 (33,'شفاط مطبخ TORNADO ٣٠ سم',1819,2000,A,'٣٠ سم'),
 (34,'دفاية مروحة Mienta ٢٠٠٠ وات',999,1235,A,'٢٠٠٠ وات'),
 (35,'مرتبة سرير سامبا الدورا سوست متصلة مقاس ١٢٠×١٩٥ سم ارتفاع ٢٣ سم أزرق',3885,7662,F,'١٢٠×١٩٥ سم'),
 (36,'مرتبة سرير سامبا الدورا سوست متصلة مقاس ١٠٠×١٩٥ سم ارتفاع ٢٣ سم',3729,6398,F,'١٠٠×١٩٥ سم'),
 (37,'مرتبة بيسوت متصلة مقاس ١٠٠×١٩٥ سم ارتفاع ٢٥ سم',2229,4922,F,'١٠٠×١٩٥ سم'),
 (38,'لحاف سرير شتوي مايكروفايبر قابل للغسل مقاس ١٨٠×٢٢٠ سم',839,2231,F,'١٨٠×٢٢٠ سم'),
 (39,'مخدة فايبر مقاس ١٠٠ سم',279,607,F,'١٠٠ سم'),
]


def build():
    out = []
    for page, name, price, old, cat, size in R:
        row = OrderedDict()
        row['store'] = STORE
        row['name'] = name
        row['price'] = float(price)
        row['oldPrice'] = float(old)
        row['startDate'] = START
        row['endDate'] = END
        row['dateText'] = DATE_TEXT
        row['endType'] = 'date'
        row['category'] = cat
        row['image'] = ''
        row['size'] = size
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (DIR, page)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = list(BOX)
        row['pageNo'] = page
        row['srcWeb'] = URL
        row['id'] = 'raneen-sz-jan-p%02d' % page
        row['flyer'] = 'raneen-' + SLUG
        row['branchNote'] = BRANCH
        row['printedDiscount'] = None
        row['packCount'] = None
        row['unitPrice'] = None
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('raneen-sz-jan-')] + rows
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        for r in rows:
            print(r['id'], r['price'], '/', r['oldPrice'], r['name'][:50])
        print('rows', len(rows))
