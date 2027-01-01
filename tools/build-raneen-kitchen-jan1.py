#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: «عروض أدوات المطبخ والطهي — يناير» (january-kitchenware-cookware-offers)
٤٥ صفحة، ١–٤ يناير ٢٠٢٧. المصدر: wowdeals. الكارت المطبوع هو مصدر الحقيقة."""
import json, os, sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
DIR = 'magazines/raneen/january-kitchenware-cookware-offers'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-kitchenware-cookware-offers'
START = '2027-01-01'
END = '2027-01-04'
DATE_TEXT = '١ يناير ٢٠٢٧ — ٤ يناير ٢٠٢٧'
CAT = 'منزل وأجهزة'

# page, box(percent), name, size, packCount, price, old, note
ROWS = [
    (2, [4, 12, 92, 80], 'طقم جرانيت مستدير 9 قطع كازان', '', 9, 4999, 6560,
     'الطباعة: موديل كوري - حلل مقاس (18+20+24+32) سم + جريل 30 سم + 2 ماسك هدية — المقاسات مختلفة فمفيش مقاس واحد'),
    (3, [4, 12, 92, 80], 'طقم كارية عصير زجاج تركي 7 قطع باشابجه', '', 7, 399, 560,
     'الطباعة: سادة - دورق 1.8 لتر - 6 كوب 305 مللي — المقاسات مختلفة فمفيش مقاس واحد'),
    (4, [4, 12, 92, 80], 'طقم مشكل جرانيت 8 قطع نوفال', '', 8, 1599, 1820,
     'الطباعة: 3 حلل (16-20-24) سم + مقلايتين (16-24) سم — المقاسات مختلفة فمفيش مقاس واحد'),
    (5, [4, 12, 92, 80], 'طقم ميلامين 38 قطعة مربع ديكاليت وألوان', '', 38, 1999, 2735,
     'الطباعة: مربع - ديكاليت و ألوان'),
    (6, [4, 12, 92, 80], 'طقم جرانيت مشكل 11 قطعة الفا', '', 11, 2999, 4165,
     'الطباعة: داي كاست 4 حلل مقاس (18-20-24-28) سم + مقلاية + ووك 28 سم + 2 قطعة توزيع سيليكون - ألوان'),
    (7, [4, 12, 92, 80], 'طقم حلل ستانلس 10 قطع نوفال', '', 10, 5449, 6200,
     'الطباعة: مقاس (16-18-20-24-28) سم'),
    (8, [4, 12, 92, 80], 'طقم 7 حلل شاورما سوبر ألومنيوم نوفال', '', 7, 2449, 3040,
     'الطباعة: مقاسات (14-18-20-22-26-28-34) سم — سوبر ألومنيوم'),
    (9, [4, 12, 92, 80], 'طقم مشكل تيفلون 20 قطعة تروفال', '', 20, 3799, 5080,
     'الطباعة: 4 حلل (16-18-20-26) سم + 2 مقلاية (16-22) سم + صينية 24 سم + طاجن 25 سم + صينية بيتزا 28 سم + قالب تورتة + بريوش 14 سم + طقم توزيع 5 قطع'),
    (10, [4, 12, 92, 80], 'طقم تيفال مشكل 12 قطعة تروفال', '', 12, 2199, 3125,
     'الطباعة: 4 حلل مقاس (16-18-20-24) سم + 2 مقلاية مقاس 14-20 سم + شبكة تحمير + قطعة توزيع'),
    (11, [4, 12, 92, 80], 'طقم جرانيت 9 قطع تروفال دايموند برو', '', 9, 2799, 3435,
     'الطباعة: 4 حلل 16-18-20-24 سم - مقلاية 20 سم - يد ستانلس'),
    (12, [4, 12, 92, 80], 'طقم ستانلس 10 قطع زينوكس كيرفي', '', 10, 6049, 7225,
     'الطباعة: 5 حلل مقاس (18-20-22-24-30) سم'),
    (13, [4, 12, 92, 80], 'زينوكس طقم ستانلس 16 قطعة رويال', '', 16, 5449, 6950,
     'الطباعة: 4 حلل (18-20-24-28) سم - لبانة 16 سم - طقم كتك 3 قطع + ستاند - مقلاية مقاس 12 سم - شبكة تحمير'),
    (14, [4, 12, 92, 80], 'طقم مشكل جرانيت 10 قطع نوفال', '', 10, 1199, 1468,
     'الطباعة: 4 حلل (16-18-20-24) سم + 2 مقلاية (14-20) سم'),
    (15, [4, 12, 92, 80], 'طقم مشكل ألومنيوم 30 قطعة الأهرام', '', 30, 8999, 12750,
     'الطباعة: 5 حلل (16-18-20-24-28) سم + طقم صينية فرن 3 قطع (24-26-30) سم + طقم طاجن 3 قطع (25+30+35) + مقلاية عميقة 26 + شبكة تحمير + مقلاية 20 سم + طقم مصافي 3 قطع + لبانة بالغطاء 14 + كسرولة 14 + طقم قالب حلو 5 قطع'),
    (16, [4, 12, 92, 80], 'طقم حلل جرانيت بلاس 10 قطع نوفال', '', 10, 4449, 5440,
     'الطباعة: مقاس (16-18-20-24-28) سم'),
    (17, [4, 12, 92, 80], 'طقم جرانيت مشكل 16 قطعة أيديال هوم', '', 16, 8499, 10350,
     'الطباعة: أوكتاجون - 4 حلل (18-20-24-28) سم + صينية فرن 28 سم + شواية 28 سم + لبانة 16 سم + 4 أيادي سيليكون'),
    (18, [4, 12, 92, 80], 'صينية فرن جرانيت مستديرة عادل', '22 سم', None, 200, 337,
     'الطباعة: مقاس 22 سم - ألوان'),
]

def build():
    out = []
    seen = {}
    for (page, box, name, size, pack, price, old, note) in ROWS:
        n = seen.get(page, 0) + 1
        seen[page] = n
        r = OrderedDict()
        r['store'] = STORE
        r['name'] = name
        r['price'] = float(price)
        r['oldPrice'] = float(old) if old else None
        r['startDate'] = START
        r['endDate'] = END
        r['dateText'] = DATE_TEXT
        r['endType'] = 'date'
        r['category'] = CAT
        r['image'] = ''
        r['size'] = size
        r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page)
        r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = box
        r['pageNo'] = page
        r['srcWeb'] = SRC_WEB
        r['id'] = 'raneen-kc-jan-p%02d-%02d' % (page, n)
        r['flyer'] = 'raneen-january-kitchenware-cookware-offers'
        r['namePrinted'] = ''
        r['printedDiscount'] = None
        r['printedSavings'] = None
        r['sizeNote'] = note
        r['packCount'] = pack
        r['sizeValue'] = None
        r['sizeUnit'] = None
        r['unitBasis'] = None
        r['unitType'] = None
        r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        out.append(r)
    return out

def main():
    apply = '--apply' in sys.argv
    rows = build()
    path = os.path.join(ROOT, 'offers.json')
    data = json.load(open(path, encoding='utf-8'))
    ids = set(r['id'] for r in rows)
    before = len(data)
    data = [o for o in data if o.get('id') not in ids]
    data.extend(rows)
    print('rows %d -> %d (catalogue %d)' % (before, len(data), len(rows)))
    if apply:
        json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('applied')

if __name__ == '__main__':
    main()
