#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رويال هاوس: weekend-offers — ١٢ صفحة (٢٤–٢٦ ديسمبر ٢٠٢٦)، كارت واحد كبير في الصفحة.

كل الصفحات كروت منتجات، مفيش غلاف. ص٤ هي الوحيدة اللي فيها سعرين على كارت واحد
(طبق لومينارك: غويط ١٨ سم ٦٢/٧٤ · مسطح ٢٥ سم ٦٥/٧٦)، فبتتسجل صفين بنفس البوكس المنصّف.

كل الصفحات أدوات منزلية → category «منزل وأجهزة»، ومفيش sizeValue ولا سعر وحدة:
مقاسات الأطباق والطقم بالقطعة مش مقاس كمية يتقارن عليها (قاعدة check-printed-size:
bucket الأجهزة يفضل فاضي). المقاس المطبوع بيتسجل نصًّا في size بس.

البوكس: البانل الكريمي للكارت مع بادج السعر [6.3, 11.3, 81.3, 79.7] (x,y,w,h بالنسبة المئوية).
ص٤: نص البانل الشمال [6.3, 11.3, 37.2, 79.7] ونصه اليمين [43.5, 11.3, 49.5, 79.7]
عشان كل صف يحوي بادج سعره هو بس.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رويال هاوس'
SLUG = 'royal-house-supermarket/weekend-offers'
DIR = 'magazines/' + SLUG
START, END = '2026-12-24', '2026-12-26'
SRC_WEB = 'https://www.wowdeals.me/eg/royal-house-supermarket/catalogs/weekend-offers'
DATETEXT = 'من ٢٤ إلى ٢٦ ديسمبر ٢٠٢٦'
BOX = [6.3, 11.3, 81.3, 79.7]
BOX_L = [6.3, 11.3, 37.2, 79.7]
BOX_R = [43.5, 11.3, 49.5, 79.7]
CAT = 'منزل وأجهزة'

# (page, variant, name, price, oldPrice, size, box)
CARDS = [
    (1, '01', 'طقم ٦ قطع خشاف سوليتير رينامورا', 484.00, 975.00, '', BOX),
    (2, '01', 'طقم ٣ قطع علبة كليب ستار أكتيف مقاس ٢ لتر', 320.00, 445.00, '٢ لتر', BOX),
    (3, '01', 'طقم ٣ قطع صينية خشب بني', 225.00, 315.00, '', BOX),
    (4, '01', 'طبق رمادي لومينارك غويط ١٨ سم', 62.00, 74.00, '١٨ سم', BOX_L),
    (4, '02', 'طبق رمادي لومينارك مسطح ٢٥ سم', 65.00, 76.00, '٢٥ سم', BOX_R),
    (5, '01', 'طبق رمادي لومينارك ١٨ سم', 63.00, 76.00, '١٨ سم', BOX),
    (6, '01', 'منشر جيمي جرافيتي ألوان مقاس ٢٠ متر', 1770.00, 2199.00, 'مقاس ٢٠ متر', BOX),
    (7, '01', 'صفاية معالق استانلس مستطيلة ٤ عين', 125.00, 170.00, '٤ عين', BOX),
    (8, '01', 'زجاجة حرارية استانلس بالحامل ٨٠٠ مل', 475.00, 545.00, '٨٠٠ مل', BOX),
    (9, '01', 'طقم ٦ قطع كوب لومينارك', 228.00, 255.00, '', BOX),
    (10, '01', 'مج بالانك باليد (أحجام وأشكال متنوعة)', 28.00, 34.00, '', BOX),
    (11, '01', 'زجاجة مياة Owala', 310.00, 350.00, '', BOX),
    (12, '01', 'ديسبنسر صابون + حامل فرشة', 165.00, 189.00, '', BOX),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%"]', '', name) + '|'


def rows():
    out = []
    for page, var, name, price, old, size, box in CARDS:
        p = 'p%02d' % page
        out.append({
            'id': 'royal-wo-%s-%s' % (p, var),
            'store': STORE, 'name': name,
            'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'date', 'category': CAT, 'image': '',
            'size': size, 'sizeValue': None, 'sizeUnit': None,
            'unitBasis': None, 'unitType': None, 'unitPrice': None,
            'packCount': None, 'alsoAt': [],
            'srcPage': '%s/%s' % (DIR, p), 'pageNo': page,
            'flyerFile': '%s/%s.jpg' % (DIR, p), 'srcBox': box, 'srcWeb': SRC_WEB,
            'printedDiscount': None, 'printedSavings': round(old - price, 2),
            'discountCalc': round((old - price) * 100.0 / old, 1),
            'productKey': pkey(name),
        })
    return out


if __name__ == '__main__':
    rs = rows()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        add = [r for r in rs if r['id'] not in have]
        data.extend(add)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(add), len(data)))
    else:
        print('dry run: %d rows' % len(rs))
        for r in rs:
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], '|', r['srcBox'])
