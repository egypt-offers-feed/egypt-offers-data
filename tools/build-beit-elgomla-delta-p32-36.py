#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-delta-landmark — صفحات ٣٢-٣٦ (بقالة/ألبان).
بادجات بعبوة حقيقية وسعر (مايونيز · مجوز · ناناس-مانجو · نوارة البرسيم · مشمش · برسيم) = صفوف مستقلة (قرار main ٢٣ ديسمبر ٢٢:٤٢).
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
CAT = 'بقالة'

X1, X2 = 7.0, 51.6
W1, W2 = 41.0, 41.3
P3 = [22.5, 45.1, 67.9]
H3 = 21.2
BX1, BW1 = 5.5, 42.5
BX2, BW2 = 51.7, 41.2
T1, TH1 = 22.5, 31.8
T2, TH2 = 57.4, 31.8


def sz(text, val, unit, basis, utype):
    return (text, val, unit, basis, utype)

G35 = sz('٣٥ جم', 35, 'g', 'كجم', 'وزن')
G45 = sz('٤٥ جم', 45, 'g', 'كجم', 'وزن')
G140 = sz('١٤٠ جم', 140, 'g', 'كجم', 'وزن')
G170 = sz('١٧٠ جم', 170, 'g', 'كجم', 'وزن')
G200 = sz('٢٠٠ جم', 200, 'g', 'كجم', 'وزن')
G320 = sz('٣٢٠ جم', 320, 'g', 'كجم', 'وزن')
G350 = sz('٣٥٠ جم', 350, 'g', 'كجم', 'وزن')
G400 = sz('٤٠٠ جم', 400, 'g', 'كجم', 'وزن')
G650 = sz('٦٥٠ جم', 650, 'g', 'كجم', 'وزن')
G800 = sz('٨٠٠ جم', 800, 'g', 'كجم', 'وزن')
G900 = sz('٩٠٠ جم', 900, 'g', 'كجم', 'وزن')
ML200 = sz('٢٠٠ مل', 200, 'ml', 'لتر', 'حجم')
ML235 = sz('٢٣٥ مل', 235, 'ml', 'لتر', 'حجم')
ML260 = sz('٢٦٠ مل', 260, 'ml', 'لتر', 'حجم')
L1 = sz('١ لتر', 1000, 'ml', 'لتر', 'حجم')
L240 = sz('٢٫٤ لتر', 2400, 'ml', 'لتر', 'حجم')
P20 = sz('٢٠ فتله', 20, 'pcs', 'قطعة', 'عدد')
P24 = sz('٢٤ مكعب', 24, 'pcs', 'قطعة', 'عدد')
P25 = sz('٢٥ كيس', 25, 'pcs', 'قطعة', 'عدد')
P50 = sz('٥٠ فلتر', 50, 'pcs', 'قطعة', 'عدد')
P100 = sz('١٠٠ فتله', 100, 'pcs', 'قطعة', 'عدد')
TXT900_970 = sz('٩٠٠ - ٩٧٠ جم', None, '', '', '')
TXT14_15 = sz('١٫٤ - ١٫٥ لتر', None, '', '', '')
TXT15_600 = sz('١٫٥ لتر - ٦٠٠ مل', None, '', '', '')
TXT_CARTON = sz('١٢ × ١٫٥ لتر', None, '', '', '')

B = {
    'p32-04b': [50.8, 46.0, 10.3, 5.6],
    'p33-01b': [7.0, 23.8, 9.6, 5.8],
    'p34-01b': [7.3, 22.1, 9.4, 5.4],
    'p34-06b': [53.2, 68.9, 8.3, 5.8],
    'p35-02b': [52.1, 22.9, 8.5, 5.4],
    'p35-06b': [52.1, 68.9, 8.5, 5.4],
}

# (page, idx, name, price, old, box, size, packCount)
CARDS = [
    (32, 1, 'توناتو تونه مفتته زيت هويا ١٤٠ جم', 34.0, 45.0, [X1, P3[0], W1, H3], G140, None),
    (32, 2, 'توليدو تونه مفتته حلو ١٤٠ جم', 34.0, 39.5, [X2, P3[0], W2, H3], G140, None),
    (32, 3, 'كنور مرقه دجاج ٢٤ مكعب', 30.0, 33.0, [X1, P3[1], W1, H3], P24, None),
    (32, 4, 'جاردينو كاتشب عادى - حار ٣٢٠ جم', 33.0, 44.0, [X2, P3[1], W2, H3], G320, None),
    (32, 5, 'كنور خليط كفته السيخ ٣٥ جم', 12.0, 13.5, [X1, P3[2], W1, H3], G35, None),
    (32, 6, 'كوكاكولا - سبرايت - فانتا برتقال ٢٫٤٠ لتر', 40.0, 44.5, [X2, P3[2], W2, H3], L240, None),
    (32, 7, 'جاردينو مايونيز', 53.0, 60.0, B['p32-04b'], None, None),
    (33, 1, 'بن السلطان شرقى ساده ٢٠٠ جم فاتح - وسط', 119.0, 135.0, [X1, P3[0], W1, H3], G200, None),
    (33, 2, 'لمار حليب ١ لتر كامل - نصف - خالى ٠٪ الدسم', 49.0, 53.0, [X2, P3[0], W2, H3], L1, None),
    (33, 3, 'ايزيس ٥٠ فلتر ينسون - نعناع - كركديه', 54.0, 67.0, [X1, P3[1], W1, H3], P50, None),
    (33, 4, 'ايلانو مياه ٦٠٠ مل - ١٫٥ لتر', 105.0, 130.0, [X2, P3[1], W2, H3], TXT_CARTON, 12),
    (33, 5, 'جهينه ميكس ٢٠٠ مل انواع', 12.5, 15.0, [X1, P3[2], W1, H3], ML200, None),
    (33, 6, 'المراعى حليب كامل - خالى الدسم بالاستيك ١٫٤ - ١٫٥ لتر', 75.0, 83.0, [X2, P3[2], W2, H3], TXT14_15, None),
    (33, 7, 'بن السلطان شرقى ساده ٢٠٠ جم مجوز', 134.0, 149.0, B['p33-01b'], G200, None),
    (34, 1, 'بيتى مشروب ٢٣٥ مل برتقال - تفاح - جوافه - كوكتيل', 8.75, 11.75, [X1, P3[0], W1, H3], ML235, None),
    (34, 2, 'اوه مياه ١٫٥ لتر - ٦٠٠ مل', 100.0, 103.0, [X2, P3[0], W2, H3], TXT15_600, None),
    (34, 3, 'رويال ٢٠ فتله ينسون - نعناع - كركديه', 19.0, 26.0, [X1, P3[1], W1, H3], P20, None),
    (34, 4, 'ليبتون شاى ١٠٠ فتله', 115.0, 139.0, [X2, P3[1], W2, H3], P100, None),
    (34, 5, 'رويال شاى اخضر - اخضر نعناع ٢٥ كيس', 24.0, 29.0, [X1, P3[2], W1, H3], P25, None),
    (34, 6, 'رويال عسل موالح - برقدوش ٤٥ جم', 70.0, 112.0, [X2, P3[2], W2, H3], G45, None),
    (34, 7, 'بيتى مشروب ٢٣٥ مل اناناس - مانجو', 9.5, 11.75, B['p34-01b'], ML235, None),
    (34, 8, 'رويال عسل نوارة البرسيم ٤٥ جم', 65.0, 102.0, B['p34-06b'], G45, None),
    (35, 1, 'البوادى حلاوه طحينيه ٩٠٠ - ٩٧٠ جم', 134.0, 150.0, [X1, P3[0], W1, H3], TXT900_970, None),
    (35, 2, 'البوادى مربى ٦٥٠ جم فراوله - تين', 42.0, 50.0, [X2, P3[0], W2, H3], G650, None),
    (35, 3, 'توليدو خل ابيض ١ لتر', 12.0, 15.0, [X1, P3[1], W1, H3], L1, None),
    (35, 4, 'امتنان عسل نحل ٨٠٠ جم برسيم - زهور الربيع', 225.0, 242.0, [X2, P3[1], W2, H3], G800, None),
    (35, 5, 'جاميز مربى ٣٥٠ جم فراوله - جزر - تين - توت - جزر وبرتقال', 49.0, 58.5, [X1, P3[2], W1, H3], G350, None),
    (35, 6, 'النحال عسل نحل ٩٠٠ جم برتقال - اعشاب', 140.0, 170.0, [X2, P3[2], W2, H3], G900, None),
    (35, 7, 'البوادى مربى ٦٥٠ جم مشمش', 46.0, 55.0, B['p35-02b'], G650, None),
    (35, 8, 'النحال عسل نحل ٩٠٠ جم برسيم', 135.0, 175.0, B['p35-06b'], G900, None),
    (36, 1, 'ميلكى سمنه بقرى طبيعى ٤٠٠ جم', 225.0, 235.0, [BX1, T1, BW1, TH1], G400, None),
    (36, 2, 'المراعى زيادى يونانى طبيعى ١٧٠ جم انواع', 35.0, 41.0, [BX2, T1, BW2, TH1], G170, None),
    (36, 3, 'المراعى زيادى يونانى فواكه ١٧٠ جم انواع', 37.95, 44.0, [BX1, T2, BW1, TH2], G170, None),
    (36, 4, 'هاى برو مشروب زيادى ٢٦٠ مل انواع', 59.95, 70.0, [BX2, T2, BW2, TH2], ML260, None),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def unit_price(price, s):
    if not s or not s[1]:
        return None
    txt, val, unit, basis, utype = s
    if unit == 'g':
        return round(price * 1000.0 / val, 2)
    if unit == 'ml':
        return round(price * 1000.0 / val, 2)
    if unit == 'pcs':
        return round(price / val, 2)
    if unit == 'kg':
        return round(price / val, 2)
    return None


def build():
    out = []
    for page, idx, name, price, old, box, s, pack in CARDS:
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
            'category': CAT,
            'image': '',
            'size': s[0] if s else '',
            'sizeValue': s[1] if s else None,
            'sizeUnit': s[2] if s else '',
            'unitBasis': s[3] if s else '',
            'unitType': s[4] if s else '',
            'unitPrice': unit_price(float(price), s),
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
