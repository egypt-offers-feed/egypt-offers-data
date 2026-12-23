#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-delta-landmark — صفحات ٢٢-٢٦ (عطارة + مجمدات).
ص٢٢-٢٣: كل كارت عليه بادج «١٠٠ جم» (وواحد «١ ك») → المقاس من البادج.
ص٢٤-٢٦: المقاس مطبوع في اسم الكارت (١ ك / ٩٠٠ جم / ٤٠٠ جم / ٣٥٠ جم / ٦٠ ق / ٣٠ ق) — اللي من غير مقاس سايب فاضي.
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

PANTRY = 'معلبات وعطارة'
FROZEN = 'مجمدات'

X1, X2 = 5.7, 52.0
W1, W2 = 42.5, 42.3
R1, R2 = 21.8, 44.6
H = 21.0
WIDE = [15.1, 66.0, 69.8, 20.4]

# مقاسات جاهزة: (size text, sizeValue, sizeUnit, unitBasis, unitType)
G100 = ('١٠٠ جم', 100, 'g', 'كجم', 'وزن')
KG1 = ('١ كيلو', 1, 'kg', 'كجم', 'وزن')
G900 = ('٩٠٠ جم', 900, 'g', 'كجم', 'وزن')
G400 = ('٤٠٠ جم', 400, 'g', 'كجم', 'وزن')
G350 = ('٣٥٠ جم', 350, 'g', 'كجم', 'وزن')
P60 = ('٦٠ قطعة', 60, 'pcs', 'قطعة', 'عدد')
P30 = ('٣٠ قطعة', 30, 'pcs', 'قطعة', 'عدد')


def c(page, idx, name, price, old, box, cat, sz):
    return (page, idx, name, price, old, cat, box, sz)


CARDS = [
    # ص٢٢ — عطارة (بادج ١٠٠ جم على كل كارت)
    c(22, 1, 'فلفل اسود حصى برازيلى', 107.5, 123.75, [X1, R1, W1, H], PANTRY, G100),
    c(22, 2, 'فلفل باقالى مدخن', 100.0, 120.0, [X2, R1, W2, H], PANTRY, G100),
    c(22, 3, 'بهارات كبسه', 60.0, 68.75, [X1, R2, W1, H], PANTRY, G100),
    c(22, 4, 'كركم ناعم', 56.25, 60.0, [X2, R2, W2, H], PANTRY, G100),
    c(22, 5, 'طحينه سايه', 45.0, 52.5, WIDE, PANTRY, G100),
    # ص٢٣ — عطارة/مكسرات
    c(23, 1, 'بي جي زبده فول سودانى', 45.0, 55.0, [X1, R1, W1, H], PANTRY, G100),
    c(23, 2, 'طحوى كاندى انواع', 60.0, 70.0, [X2, R1, W2, H], PANTRY, G100),
    c(23, 3, 'بلح رطب سكرى', 37.5, 45.0, [X1, R2, W1, H], PANTRY, G100),
    c(23, 4, 'تمر الوادى', 60.0, 70.0, [X2, R2, W2, H], PANTRY, KG1),
    c(23, 5, 'سودانى كرسبى نكهات', 40.0, 49.5, WIDE, PANTRY, G100),
    # ص٢٤ — مجمدات
    c(24, 1, 'ابو مسلم بط مجمد', 115.0, 129.0, [X1, R1, W1, H], FROZEN, None),
    c(24, 2, 'كوكى استربس سوير توفير بارد - حار ١ ك', 295.0, 399.0, [X2, R1, W2, H], FROZEN, KG1),
    c(24, 3, 'اطياب استربس دجاج بارد - حار ١ ك', 300.0, 315.0, [X1, R2, W1, H], FROZEN, KG1),
    c(24, 4, 'كوكى ناجتس عبوه التوفير ٦٠ ق + بطاطس', 297.0, 360.0, [X2, R2, W2, H], FROZEN, P60),
    c(24, 5, 'شيكيتتا بانيه كيس بارد - حار ١ ك', 125.0, 170.0, WIDE, FROZEN, KG1),
    # ص٢٥ — مجمدات
    c(25, 1, 'ملوكى بانيه بارد - حار ١ ك', 130.0, 165.0, [X1, R1, W1, H], FROZEN, KG1),
    c(25, 2, 'بريكه استربس بارد - حار ١ ك', 230.0, 395.0, [X2, R1, W2, H], FROZEN, KG1),
    c(25, 3, 'ميزة ستربس فاخر بارد - حار ٩٠٠ جم', 240.0, 265.0, [X1, R2, W1, H], FROZEN, G900),
    c(25, 4, 'بريكه ناجتس ١ ك', 130.0, 260.0, [X2, R2, W2, H], FROZEN, KG1),
    c(25, 5, 'التوابل الشرقيه برجر بقرى ٣٠ ق', 135.0, 199.0, WIDE, FROZEN, P30),
    # ص٢٦ — مجمدات
    c(26, 1, 'شهر زاد ملوخيه ٤٠٠ جم', 14.0, 19.5, [X1, R1, W1, H], FROZEN, G400),
    c(26, 2, 'شهر زاد باميه مجمده ٤٠٠ جم', 24.0, 30.0, [X2, R1, W2, H], FROZEN, G400),
    c(26, 3, 'الجزيره سمك فيليه باسا ابيض ١ ك', 169.0, 210.0, [X1, R2, W1, H], FROZEN, KG1),
    c(26, 4, 'بدوى جلاش ٣٥٠ جم', 14.5, 16.5, [X2, R2, W2, H], FROZEN, G350),
    c(26, 5, 'عشره على عشره جمبرى مميز ٤٠٠ جم', 275.0, 445.0, WIDE, FROZEN, G400),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def unit_price(price, sz):
    if not sz:
        return None
    txt, val, unit, basis, utype = sz
    if unit == 'kg':
        return round(price, 2)
    if unit == 'g':
        return round(price * 1000.0 / val, 2)
    if unit == 'pcs':
        return round(price / val, 2)
    return None


def build():
    out = []
    for page, idx, name, price, old, cat, box, sz in CARDS:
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
            'size': sz[0] if sz else '',
            'sizeValue': sz[1] if sz else None,
            'sizeUnit': sz[2] if sz else '',
            'unitBasis': sz[3] if sz else '',
            'unitType': sz[4] if sz else '',
            'unitPrice': unit_price(float(price), sz),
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
            'productKey': pkey(name, sz[0] if sz else ''),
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
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], '|', r['unitPrice'], '|', r['category'])
