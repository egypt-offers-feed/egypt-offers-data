#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-delta-landmark — صفحات ١٧-٢١ (فواكه + وجبات أسماك + عطارة).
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

VEG = 'خضار وفاكهة'
READY = 'مأكولات طازجة'
PANTRY = 'معلبات وعطارة'

X1, X2 = 5.7, 52.0
W1, W2 = 42.5, 42.3

# تلات صفوف (ص١٧-١٨ وص٢١)
P3 = [22.0, 45.0, 68.0]
H3 = 21.8
WIDE3 = [15.1, 68.0, 69.8, 21.8]

# صف كبير + عريض (ص١٩)
C1, CH1 = 22.0, 32.2
BIGW = [12.5, 57.5, 75.6, 30.5]

# ص٢٠: كارتين عريضين فوق بعض
W1A = [12.5, 22.0, 75.6, 32.2]
W1B = [12.5, 57.5, 75.6, 30.5]


def c(page, idx, name, price, old, box, cat):
    return (page, idx, name, price, old, cat, box)


CARDS = [
    # ص١٧ — فواكه
    c(17, 1, 'برقوق مستورد', 95.0, 160.0, [X1, P3[0], W1, H3], VEG),
    c(17, 2, 'كنتالوب سوير', 16.5, 29.0, [X2, P3[0], W2, H3], VEG),
    c(17, 3, 'يوسفي سوير', 19.95, 25.0, [X1, P3[1], W1, H3], VEG),
    c(17, 4, 'يوسفي كلمنتينا سوير', 16.5, 25.0, [X2, P3[1], W2, H3], VEG),
    c(17, 5, 'برتقال بذره سوير', 16.5, 25.0, WIDE3, VEG),
    # ص١٨ — فواكه
    c(18, 1, 'تفاح اخضر', 86.5, 97.0, [X1, P3[0], W1, H3], VEG),
    c(18, 2, 'تفاح سكري', 75.5, 90.0, [X2, P3[0], W2, H3], VEG),
    c(18, 3, 'موز مستورد سوير', 86.5, 135.0, [X1, P3[1], W1, H3], VEG),
    c(18, 4, 'تفاح احمر', 86.5, 100.0, [X2, P3[1], W2, H3], VEG),
    c(18, 5, 'الانانس جولد اى', 199.0, 350.0, [X1, P3[2], W1, H3], VEG),
    c(18, 6, 'كيوي', 139.0, 320.0, [X2, P3[2], W2, H3], VEG),
    # ص١٩ — وجبات الأسماك
    c(19, 1, 'وجبة سمك بلطي - 1 سمكة بلطي + أرز صيادية + سلطة خضراء + طحينة', 67.0, 95.0, [X1, C1, W1, CH1], READY),
    c(19, 2, 'وجبة سمك بوري - 1 سمكة بوري + أرز صيادية + سلطة خضراء + طحينة', 100.0, 130.0, [X2, C1, W2, CH1], READY),
    c(19, 3, 'وجبة سردين (نصف كيلو) - نصف كيلو سردين + أرز صيادية + سلطة خضراء + طحينة', 70.0, 130.0, BIGW, READY),
    # ص٢٠ — وجبات الأسماك
    c(20, 1, 'صينية ميكس - جمبري + كابوريا + سمك فليه + أرز + سلطة + طحينة + كوب شوربة جمبري', 190.0, 230.0, W1A, READY),
    c(20, 2, 'هاتريك BG - 2 سمكة بلطي + نص كيلو فليه + ربع كابوريا + 2 أرز + 2 طحينة + 2 سلطة + 2 كوب شوربة جمبري', 399.0, 455.0, W1B, READY),
    # ص٢١ — عطارة
    c(21, 1, 'عدس اظفر مستورد', 50.0, 54.0, [X1, P3[0], W1, H3], PANTRY),
    c(21, 2, 'ذره فشار', 52.0, 59.0, [X2, P3[0], W2, H3], PANTRY),
    c(21, 3, 'حمص شامى اكسترا جامبو', 110.0, 120.0, [X1, P3[1], W1, H3], PANTRY),
    c(21, 4, 'عدس بجبه', 44.0, 50.0, [X2, P3[1], W2, H3], PANTRY),
    c(21, 5, 'بقسماط مطحون', 30.0, 54.0, [X1, P3[2], W1, H3], PANTRY),
    c(21, 6, 'فيجيتار حار', 30.0, 58.0, [X2, P3[2], W2, H3], PANTRY),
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
