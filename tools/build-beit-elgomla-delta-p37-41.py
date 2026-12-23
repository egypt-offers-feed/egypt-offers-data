#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-delta-landmark — صفحات ٣٧-٤١ (بقالة/حلويات).
بادجات بعبوة حقيقية وسعر (اوريجين ١ ك · رجب العطار ١ ك · الساعه ١ ك · كلاسيك كولكشن ٢١٠ جم) = صفوف مستقلة (قرار main ٢٣ ديسمبر ٢٢:٤٢).
ص٣٩-٠١ وسطر «سعر العرف»/«سعر العرض» في ص٤١: مفيش سعر قديم مطبوع → oldPrice فاضي.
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

# الشبكة القياسية (٣ صفوف × ٢ كارت)
X1, X2 = 7.0, 51.6
W1, W2 = 41.0, 41.3
P3 = [22.5, 45.1, 67.9]
H3 = 21.2
# صفّين عريضين (ص٣٧ وص٣٨)
BX1, BW1 = 5.9, 42.5
BX2, BW2 = 51.6, 42.2
T1, TH1 = 22.4, 31.7
T2, TH2 = 57.6, 30.5
# الصف العريض الأخير (ص٣٧ وص٣٩ وص٤١)
WIDE = [15.1, 67.9, 69.8, 21.2]
WIDE37 = [12.5, 57.6, 74.5, 30.5]


def sz(text, val, unit, basis, utype):
    return (text, val, unit, basis, utype)

G17_7 = sz('١٧٫٧ جم', 17.7, 'g', 'كجم', 'وزن')
G40 = sz('٤٠ جم', 40, 'g', 'كجم', 'وزن')
G80x6 = sz('٨٠ جم × ٦', 80, 'g', 'كجم', 'وزن')
G100x5 = sz('١٠٠ جم × ٥', 100, 'g', 'كجم', 'وزن')
G120 = sz('١٢٠ جم', 120, 'g', 'كجم', 'وزن')
G200 = sz('٢٠٠ جم', 200, 'g', 'كجم', 'وزن')
G210 = sz('٢١٠ جم', 210, 'g', 'كجم', 'وزن')
G250 = sz('٢٥٠ جم', 250, 'g', 'كجم', 'وزن')
G400 = sz('٤٠٠ جم', 400, 'g', 'كجم', 'وزن')
G660 = sz('٦٦٠ جم', 660, 'g', 'كجم', 'وزن')
G900 = sz('٩٠٠ جم', 900, 'g', 'كجم', 'وزن')
G908 = sz('٩٠٨ جم', 908, 'g', 'كجم', 'وزن')
KG1 = sz('١ ك', 1, 'kg', 'كجم', 'وزن')
KG5 = sz('٥ ك', 5, 'kg', 'كجم', 'وزن')

B = {
    'p39-03b': [7.5, 45.8, 9.5, 5.6],
    'p39-04b': [51.8, 45.8, 9.0, 5.6],
    'p39-05b': [16.0, 69.2, 9.5, 6.0],
    'p40-04b': [51.6, 45.2, 9.5, 6.0],
}

# (page, idx, name, price, old, box, size, packCount, category, sizeNote)
CARDS = [
    (37, 1, 'دانون زيادى طبيعى ٨٠ جم ٦ كوب', 49.95, 55.0, [BX1, T1, BW1, TH1], G80x6, 6, 'بقالة', None),
    (37, 2, 'كريستال زبده خليط ١ ك', 145.0, 155.0, [BX2, T1, BW2, TH1], KG1, None, 'بقالة', None),
    (37, 3, 'لينيتا زيادى طبيعى - فراولة ١٠٠ جم ٥ + ١', 45.0, 60.0, WIDE37, G100x5, 5, 'بقالة', '+١ هدية (٥+١)'),

    (38, 1, 'البدر ارز مصرى ١ ك', 245.0, 275.0, [BX1, T1, BW1, TH1], KG1, None, 'بقالة', None),
    (38, 2, 'الملك ارز بسمتى ذهبى ١ ك', 69.0, 97.0, [BX2, T1, BW2, TH1], KG1, None, 'بقالة', None),
    (38, 3, 'اوريجين دقيق ١ ك', 24.0, 27.0, [BX1, T2, BW1, TH2], KG1, None, 'بقالة', None),
    (38, 4, 'مارفل ارز بسمتى كيس ١ ك ابيض - ذهبى', 99.0, 120.0, [BX2, T2, BW2, TH2], KG1, None, 'بقالة', None),

    (39, 1, 'جولدن المقصر - الحمد ارز ١ ك', 25.0, None, [X1, P3[0], W1, H3], KG1, None, 'بقالة', None),
    (39, 2, 'الملك ارز ابيض ١ ك', 29.5, 32.0, [X2, P3[0], W2, H3], KG1, None, 'بقالة', None),
    (39, 3, 'اوريجين ارزه ٥ ك', 155.0, 174.0, [X1, P3[1], W1, H3], KG5, None, 'بقالة', None),
    (39, 4, 'رجب العطار ارزه ٥ ك', 165.0, 190.0, [X2, P3[1], W2, H3], KG5, None, 'بقالة', None),
    (39, 5, 'الساعه ارز مصرى ٥ ك', 177.5, 200.0, WIDE, KG5, None, 'بقالة', None),
    (39, 6, 'اوريجين ارزه ١ ك', 31.5, 35.0, B['p39-03b'], KG1, None, 'بقالة', None),
    (39, 7, 'رجب العطار ارزه ١ ك', 33.5, 38.0, B['p39-04b'], KG1, None, 'بقالة', None),
    (39, 8, 'الساعه ارز مصرى ١ ك', 36.0, 40.0, B['p39-05b'], KG1, None, 'بقالة', None),

    (40, 1, 'كلاسيك بسكويت طحينه ٩٠٠ جم', 400.0, 495.0, [X1, P3[0], W1, H3], G900, None, 'حلويات', None),
    (40, 2, 'كلاسيك بسكويت بالزبده ٤٠٠ جم', 215.0, 255.0, [X2, P3[0], W2, H3], G400, None, 'حلويات', None),
    (40, 3, 'كلاسيك بسكويت مينى ١٢٠ جم أنواع', 22.5, 28.0, [X1, P3[1], W1, H3], G120, None, 'حلويات', None),
    (40, 4, 'كلاسيك كولكشن طحينه ٦٦٠ جم', 260.0, 315.0, [X2, P3[1], W2, H3], G660, None, 'حلويات', None),
    (40, 5, 'كلاسيك بسكويت ١ ك أنواع', 135.0, 155.0, [X1, P3[2], W1, H3], KG1, None, 'حلويات', None),
    (40, 6, 'كلاسيك بسكويت دايچستف ٢٥٠ جم', 45.0, 50.0, [X2, P3[2], W2, H3], G250, None, 'حلويات', None),
    (40, 7, 'كلاسيك كولكشن طحينه ٢١٠ جم', 165.0, 195.0, B['p40-04b'], G210, None, 'حلويات', None),

    (41, 1, 'امريكانا كوكيز بالزبدة ازرق - احمر كبير', 500.0, 702.0, [X1, P3[0], W1, H3], G908, None, 'حلويات', None),
    (41, 2, 'امريكانا كوكيز بالزبدة ازرق - احمر صغير', 230.0, 351.0, [X2, P3[0], W2, H3], G400, None, 'حلويات', None),
    (41, 3, 'كيت كات شيكولاته ٢ حبوب ١٧٫٧ جم', 17.5, None, [X1, P3[1], W1, H3], G17_7, None, 'حلويات', None),
    (41, 4, 'كيت كات شانكى احمر ٤٠ جم', 44.0, None, [X2, P3[1], W2, H3], G40, None, 'حلويات', None),
    (41, 5, 'كيندر جوى شيكولاته ٢٠٠ جم بنين - بنات', 54.0, None, WIDE, G200, None, 'حلويات', None),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def unit_price(price, s, pack):
    if not s or not s[1]:
        return None
    txt, val, unit, basis, utype = s
    n = val * (pack or 1)
    if unit in ('g', 'ml'):
        return round(price * 1000.0 / n, 2)
    return round(price / n, 2)


def build():
    out = []
    for page, idx, name, price, old, box, s, pack, cat, note in CARDS:
        out.append({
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
            'size': s[0] if s else '',
            'sizeValue': s[1] if s else None,
            'sizeUnit': s[2] if s else '',
            'unitBasis': s[3] if s else '',
            'unitType': s[4] if s else '',
            'unitPrice': unit_price(float(price), s, pack),
            'packCount': pack,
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
            'sizeNote': note,
            'productKey': pkey(name, s[0] if s else ''),
        })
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
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], '|', r['unitPrice'])
