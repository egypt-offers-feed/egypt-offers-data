#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-delta-landmark — صفحات ٢-٦ (دلي + جزارة).
ص٢-٤ أجبان ولحوم باردة · ص٥-٦ جزارة. الدلي مفيش عليه مقاس مطبوع → size فاضي ومفيش سعر وحدة.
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

CHEESE = 'ألبان وأجبان'
COLD = 'لحوم باردة'
MEAT = 'لحوم ودواجن وأسماك'
MISC = 'عروض متنوعة'
GROC = 'بقالة'

R1, R2, R3 = 21.8, 44.6, 66.0
X1, X2 = 5.7, 52.0
W1, W2, H = 42.5, 42.3, 21.0
WIDE = [15.1, 66.0, 69.8, 20.4]


def c(page, idx, name, price, old, cat, box):
    return (page, idx, name, price, old, cat, box)


CARDS = [
    c(2, 1, 'جبن بيضاء ثخور', 35.0, 42.75, CHEESE, [X1, R1, W1, H]),
    c(2, 2, 'جبنه رومى قديم', 88.75, None, CHEESE, [X2, R1, W2, H]),
    c(2, 3, 'اطياب لانشون بقرى ساده - زيتون - بهار', 73.75, 88.25, COLD, [X1, R2, W1, H]),
    c(2, 4, 'بسطرمه بلدى', 132.5, 137.5, COLD, [X2, R2, W2, H]),
    c(2, 5, 'فريش فارم لانشون بقرى ساده - زيتون - بهار', 70.0, 81.25, COLD, [X1, R3, W1, H]),
    c(2, 6, 'جبنه قشطه بالزيتون', 28.75, 32.5, CHEESE, [X2, R3, W2, H]),
    c(3, 1, 'كيرى شرائح بسطرمه', 42.5, 50.0, COLD, [X1, R1, W1, H]),
    c(3, 2, 'مايلز جيله شيدر انواع', 93.75, 100.25, CHEESE, [X2, R1, W2, H]),
    c(3, 3, 'رويال جبنه فلمنك هولندى', 135.0, 147.5, CHEESE, [X1, R2, W1, H]),
    c(3, 4, 'رويال جبنه جوده هولندى', 117.5, 123.75, CHEESE, [X2, R2, W2, H]),
    c(3, 5, 'موبى جبنه ريكفورد', 102.5, 119.75, CHEESE, [X1, R3, W1, H]),
    c(3, 6, 'شيدر نيوزيلاندى', 102.5, 111.25, CHEESE, [X2, R3, W2, H]),
    c(4, 1, 'جبنه جوده بالكمون هولندى', 187.5, 197.5, CHEESE, [X1, R1, W1, H]),
    c(4, 2, 'جبنه بارميجانو ريجانو', 450.0, 497.5, CHEESE, [X2, R1, W2, H]),
    c(4, 3, 'ميلكى جبنه موتزاريلا', 41.25, 49.5, CHEESE, [X1, R2, W1, H]),
    c(4, 4, 'مكدوس بعين الجمل', 47.5, 56.25, MISC, [X2, R2, W2, H]),
    c(4, 5, 'زيتون اخضر شرائح ساده لوكس', 36.25, 38.75, GROC, WIDE),
    c(5, 1, 'كبدة بالردة', 250.0, 260.0, MEAT, [X1, R1, W1, H]),
    c(5, 2, 'برجر هيلثي', 260.0, 290.0, MEAT, [X2, R1, W2, H]),
    c(5, 3, 'كفته تورتيال لحم', 260.0, 300.0, MEAT, [X1, R2, W1, H]),
    c(5, 4, 'تورته لحم', 280.0, 300.0, MEAT, [X2, R2, W2, H]),
    c(5, 5, 'كفته باليه', 230.0, 250.0, MEAT, [X1, R3, W1, H]),
    c(5, 6, 'سجق بسطرمه', 260.0, 300.0, MEAT, [X2, R3, W2, H]),
    c(6, 1, 'كبده اسكندرانى - شرائح', 199.0, 210.0, MEAT, [X1, R1, W1, H]),
    c(6, 2, 'لحم مفروم مستورد امامى', 225.0, 265.0, MEAT, [X2, R1, W2, H]),
    c(6, 3, 'لحم برجر سوبر جين', 300.0, 315.0, MEAT, [X1, R2, W1, H]),
    c(6, 4, 'طرب مستورد', 299.0, 320.0, MEAT, [X2, R2, W2, H]),
    c(6, 5, 'سجق مخطوط', 255.0, 295.0, MEAT, WIDE),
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
