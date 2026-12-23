#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-delta-landmark — صفحات ٧-١١ (جزارة بلدي بقري + جاموسي + دواجن).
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

X1, X2 = 5.7, 52.0
W1, W2 = 42.5, 42.3

# ص٧-٨: صفين + كارت عريض تحت
R1, R2 = 21.8, 44.6
H = 21.0
WIDE = [15.1, 66.0, 69.8, 20.4]

# ص٩-١٠: صفين كبار
B1, BH1 = 22.0, 32.2
B2, BH2 = 57.5, 29.2

# ص١١: تلات صفوف
P3 = [22.0, 45.0, 68.0]
H3 = 21.8


def c(page, idx, name, price, old, box, cat=MEAT):
    return (page, idx, name, price, old, cat, box)


CARDS = [
    # ص٧ — جزارة بلدي بقري
    c(7, 1, 'كتف خالي بلدي', 580.0, 665.0, [X1, R1, W1, H]),
    c(7, 2, 'لحم رقبه خالي بلدي', 570.0, 669.0, [X2, R1, W2, H]),
    c(7, 3, 'كفته بقري', 400.0, 445.95, [X1, R2, W1, H]),
    c(7, 4, 'مفروم بقري', 475.0, 519.95, [X2, R2, W2, H]),
    c(7, 5, 'سجق شرقي', 400.0, 449.95, WIDE),
    # ص٨ — جزارة بلدي بقري
    c(8, 1, 'برجر بقري', 400.0, 479.95, [X1, R1, W1, H]),
    c(8, 2, 'موزه بقري', 515.0, 544.95, [X2, R1, W2, H]),
    c(8, 3, 'كفته از بقري', 335.0, 404.95, [X1, R2, W1, H]),
    c(8, 4, 'مكعبات سن بقري', 490.0, 552.95, [X2, R2, W2, H]),
    c(8, 5, 'كفته طرب ضاني للشوي', 420.0, 470.0, WIDE),
    # ص٩ — جزارة بلدي جاموسي
    c(9, 1, 'لحم مفروم جاموسي', 385.0, 425.0, [X1, B1, W1, BH1]),
    c(9, 2, 'مكعبات لحم رقبه جاموسي', 405.0, 450.0, [X2, B1, W2, BH1]),
    c(9, 3, 'لحم كباب حله جاموسي', 420.0, 465.0, [X1, B2, W1, BH2]),
    c(9, 4, 'برجر جاموسي', 330.0, 375.0, [X2, B2, W2, BH2]),
    # ص١٠ — جزارة بلدي جاموسي
    c(10, 1, 'كفته جاموسي', 330.0, 375.0, [X1, B1, W1, BH1]),
    c(10, 2, 'اتربكوت لحم جاموسي', 430.0, 480.0, [X2, B1, W2, BH1]),
    c(10, 3, 'لحم كولاته جاموسي', 420.0, 470.0, [X1, B2, W1, BH2]),
    c(10, 4, 'مكعبات دوش جاموسي', 390.0, 435.0, [X2, B2, W2, BH2]),
    # ص١١ — دواجن
    c(11, 1, 'بط كامل فريش', 125.0, 160.0, [X1, P3[0], W1, H3]),
    c(11, 2, 'ديك رومي فريش', 255.0, 275.0, [X2, P3[0], W2, H3]),
    c(11, 3, 'رقاب طقات رومي فريش', 110.0, 120.0, [X1, P3[1], W1, H3]),
    c(11, 4, 'وراك رومي فريش', 155.0, 220.0, [X2, P3[1], W2, H3]),
    c(11, 5, 'دجاج بتتبيله شرقي', 120.0, 150.0, [X1, P3[2], W1, H3]),
    c(11, 6, 'كوردن بلو فريش', 220.0, 305.0, [X2, P3[2], W2, H3]),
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
