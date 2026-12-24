#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كارفور — Weekend Offers / عروض آخر السنة (أثاث وأدوات منزلية) — ١٩ صفحة، صفحة = منتج واحد.

المصدر: https://www.wowdeals.me/eg/carrefour/catalogs/weekend-home-furniture-offers
الغلاف مطبوع «٢٤-٢٧ ديسمبر» → ٢٤–٢٧ ديسمبر ٢٠٢٦. مفيش سعر قديم مطبوع على أي صفحة.
كل صفحة: شارة «N Pc» فوق شمال (عدد القطع) + السعر + الاسم عربي/إنجليزي تحت يمين.
اللون اللي في آخر الاسم من صورة الكارت، وبيتكتب بس لما يكون واضح.
ص١٢ الكارت إنجليزيه «HAND GRENADE SPRAY BOTTLE» وص١٣ «SPRAY BOTTLE» — الاتنين «بخاخة» عربي،
فالاتنين اتكتبوا باسم واحد والإنجليزي في sizeNote.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'carrefour/weekend-home-furniture-offers'
DIR = 'magazines/' + KEY
PAGES = 19
START, END = '2026-12-24', '2026-12-27'
DATE_TEXT = 'من ٢٤ إلى ٢٧ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/carrefour/catalogs/weekend-home-furniture-offers'
BOX = [4, 14, 92, 70]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def store_name():
    idx = json.load(open(os.path.join(HERE, 'magazines/index.json'), encoding='utf-8'))
    return idx[KEY]['store']


# p, name, price, pcs, category, sizeNote
ITEMS = [
    (2,  'كرسي ألومنيوم', 3299.00, 1, 'منزل وأجهزة', ''),
    (3,  'طقم طاولات', 4999.00, 3, 'منزل وأجهزة', ''),
    (4,  'طاولات جانبية متداخلة - بني', 2999.00, 3, 'منزل وأجهزة', ''),
    (5,  'طاولات جانبية متداخلة - أبيض', 2999.00, 2, 'منزل وأجهزة', ''),
    (6,  'طاولات جانبية متداخلة - أسود', 2999.00, 3, 'منزل وأجهزة', ''),
    (7,  'طاولة تليفزيون - رمادي', 3500.00, 1, 'منزل وأجهزة', ''),
    (8,  'طاولة تليفزيون - خشبي فاتح', 3500.00, 1, 'منزل وأجهزة', ''),
    (9,  'كنبة سرير متعددة الوظائف - أزرق', 7999.00, 1, 'منزل وأجهزة', 'مقاس الكارت ١٩٥×١٩٠'),
    (10, 'كنبة سرير متعددة الوظائف - بيج', 7999.00, 1, 'منزل وأجهزة', 'مقاس الكارت ١٩٥×١٩١'),
    (11, 'شفرة مساحة زجاج سيارة', 19.95, 1, 'عروض متنوعة', ''),
    (12, 'بخاخة', 25.00, 1, 'منزل وأجهزة', 'الكارت إنجليزيه HAND GRENADE SPRAY BOTTLE — الشكل مختلف عن صفحة ١٣'),
    (13, 'بخاخة', 25.00, 1, 'منزل وأجهزة', 'الكارت إنجليزيه SPRAY BOTTLE — الشكل مختلف عن صفحة ١٢'),
    (14, 'مقص', 35.00, 1, 'منزل وأجهزة', ''),
    (15, 'مبشرة خضروات', 35.00, 1, 'منزل وأجهزة', ''),
    (16, 'مضرب بيض استانليس', 40.00, 1, 'منزل وأجهزة', ''),
    (17, 'مضرب بيض بلاستيك', 40.00, 1, 'منزل وأجهزة', ''),
    (18, 'طبق مسطح - أسود', 50.00, 1, 'منزل وأجهزة', ''),
    (19, 'طبق مسطح - أبيض', 50.00, 1, 'منزل وأجهزة', ''),
]


def build():
    store = store_name()
    out = []
    for p, name, pr, pcs, cat, note in ITEMS:
        out.append({
            'id': 'carrefour-whf-p%02d' % p,
            'store': store, 'name': name, 'price': pr, 'oldPrice': None,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': cat, 'image': '',
            'size': '%d قطعة' % pcs if pcs > 1 else '١ قطعة',
            'sizeValue': pcs, 'sizeUnit': 'pcs',
            'unitBasis': 'قطعة', 'unitType': 'عدد',
            'unitPrice': round(pr / pcs, 2),
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': list(BOX), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': pkey(name), 'availabilityNote': '', 'branchNote': '',
            'packCount': None, 'printedDiscount': None, 'printedSavings': None,
            'discountCalc': None, 'sizeNote': note,
        })
    return out


if __name__ == '__main__':
    rows = build()
    if (sys.argv[1] if len(sys.argv) > 1 else '') == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(new), len(data)))
    else:
        for r in rows:
            print('%-18s %-42s %8s up=%s' % (r['id'], r['name'][:40], r['price'], r['unitPrice']))
        print('total', len(rows))
