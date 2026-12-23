#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-delta-landmark — صفحات ١٢-١٦ (دواجن + أسماك + خضروات).
الكروت مطبوع عليها السعر بس من غير وزن → size فاضي ومفيش سعر وحدة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيت الجملة'
SLUG = 'beit-elgomla/winter-offers-delta-landmark'
DIR = 'magazines/' + SLUG
START, END = '2026-12-15', '2026-12-26'
SRC_WEB = 'https://www.wowdeals.me/eg/beit-elgomla/catalogs/winter-offers-delta-landmark'
BRANCH = 'هايبر دلتا لاند مارك فقط'
DATETEXT = 'عرض الشتاء — من ١٥ إلى ٢٦ ديسمبر ٢٠٢٦'

MEAT = 'لحوم ودواجن وأسماك'
VEG = 'خضار وفاكهة'

X1, X2 = 5.7, 52.0
W1, W2 = 42.5, 42.3

# ص١٢: صفين + كارت عريض تحت (زي ص٧-٨)
R1, R2 = 21.8, 44.6
H = 21.0
WIDE = [15.1, 66.0, 69.8, 20.4]

# ص١٣: صفين كبار (زي ص٩-١٠)
B1, BH1 = 22.0, 32.2
B2, BH2 = 57.5, 29.2

# ص١٤: صف واحد كبير + عريض تحته
C1, CH1 = 22.0, 32.2
WIDE2 = [15.1, 57.5, 69.8, 30.5]

# ص١٥-١٦: تلات صفوف، التالت عريض
P3 = [22.0, 45.0, 68.0]
H3 = 21.8
WIDE3 = [15.1, 68.0, 69.8, 21.8]


def c(page, idx, name, price, old, box, cat):
    return (page, idx, name, price, old, cat, box)


CARDS = [
    # ص١٢ — دواجن
    c(12, 1, 'استربس الدجاج حار فريش', 200.0, 290.0, [X1, R1, W1, H], MEAT),
    c(12, 2, 'بانيه كرسبي', 200.0, 290.0, [X2, R1, W2, H], MEAT),
    c(12, 3, 'شاورما دجاج متبل فريش', 180.0, 240.0, [X1, R2, W1, H], MEAT),
    c(12, 4, 'شيش طاووق دجاج بالكاري - تندوري', 165.0, 230.0, [X2, R2, W2, H], MEAT),
    c(12, 5, 'بانيه متبله فريش', 200.0, 285.0, WIDE, MEAT),
    # ص١٣ — أسماك
    c(13, 1, 'سمك بلطي كبير فريش', 69.0, 90.0, [X1, B1, W1, BH1], MEAT),
    c(13, 2, 'سمك بوري فريش', 170.0, 265.0, [X2, B1, W2, BH1], MEAT),
    c(13, 3, 'جمبري وسط فريش', 370.0, 470.0, [X1, B2, W1, BH2], MEAT),
    c(13, 4, 'شرائح سالمون نرويجي', 630.0, 800.0, [X2, B2, W2, BH2], MEAT),
    # ص١٤ — أسماك
    c(14, 1, 'سمك ماكريل مجمد', 130.0, 160.0, [X1, C1, W1, CH1], MEAT),
    c(14, 2, 'سمك مكرونه سويسى فريش', 210.0, 250.0, [X2, C1, W2, CH1], MEAT),
    c(14, 3, 'سردين', 70.0, 95.0, WIDE2, MEAT),
    # ص١٥ — خضروات
    c(15, 1, 'فلفل بلدي سوير', 24.95, 30.0, [X1, P3[0], W1, H3], VEG),
    c(15, 2, 'فلفل رومي احمر - اصفر سوير', 47.5, 60.0, [X2, P3[0], W2, H3], VEG),
    c(15, 3, 'ثوم مستورد شبكة', 25.5, 34.0, [X1, P3[1], W1, H3], VEG),
    c(15, 4, 'جزر سوير', 24.5, 29.0, [X2, P3[1], W2, H3], VEG),
    c(15, 5, 'باذنجان رومي سوير', 11.95, 16.0, WIDE3, VEG),
    # ص١٦ — خضروات
    c(16, 1, 'خيار سوير', 27.95, 34.0, [X1, P3[0], W1, H3], VEG),
    c(16, 2, 'ليمون بلدي سوير', 29.5, 40.0, [X2, P3[0], W2, H3], VEG),
    c(16, 3, 'بصل ذهبي سوير', 27.95, 32.0, [X1, P3[1], W1, H3], VEG),
    c(16, 4, 'بصل احمر سوير', 26.95, 30.0, [X2, P3[1], W2, H3], VEG),
    c(16, 5, 'طماطم سوير', 19.5, 24.0, WIDE3, VEG),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, idx, name, price, old, cat, box in CARDS:
        row = {
            'id': 'beitelgomla-dl-p%02d-%02d' % (page, idx),
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START,
            'endDate': END,
            'dateText': DATETEXT,
            'endType': 'until_stock',
            'category': cat,
            'image': '',
            'size': '',
            'sizeValue': None,
            'sizeUnit': '',
            'unitBasis': '',
            'unitType': '',
            'unitPrice': None,
            'packCount': None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': box,
            'srcWeb': SRC_WEB,
            'printedDiscount': None,
            'printedSavings': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': 'حتى نفاد الكمية',
            'branchNote': BRANCH,
            'productKey': pkey(name, ''),
        }
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('CLASH', clash)
            sys.exit(1)
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['category'])
