#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-delta-landmark — صفحات ٤٢-٤٦ (حلويات/مخبوزات/تجميل).
ص٤٦ صفحة مورّد (سيكرتس أوف ناتشر) جوّه الفلاير: الاسم بياخد اسم الماركة من هيدر الصفحة، ومفيش مقاس مطبوع → مقاس فاضي.
ص٤٢ كارت ١ مطبوع تحته «١٢ * ك» (تعبير وحدة مش عبوة) → مقاس فاضي. كارت ٣ الكلمة الأخيرة غير واضحة → اتشالت.
ص٤٤ بادج «٣٠٠ جم انواع» بعبوة حقيقية وسعره = صف مستقل (قرار main ٢٢:٤٢).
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

X1, X2 = 7.0, 51.6
W1, W2 = 41.0, 41.3
P3 = [22.5, 45.1, 67.9]
H3 = 21.2
WIDE = [15.1, 67.9, 69.8, 21.2]
P43 = [8.9, 21.3, 82.9, 67.6]
B44 = [51.6, 22.1, 8.9, 7.5]
X46 = [4.4, 37.2, 65.5]
W46 = [32.2, 27.2, 29.9]
Y46 = [23.9, 48.2, 72.2]
H46 = 22.4


def sz(text, val, unit, basis, utype):
    return (text, val, unit, basis, utype)

G34 = sz('٣٤ جم', 34, 'g', 'كجم', 'وزن')
G250 = sz('٢٥٠ جم', 250, 'g', 'كجم', 'وزن')
G300 = sz('٣٠٠ جم', 300, 'g', 'كجم', 'وزن')
ML50 = sz('٥٠ مل', 50, 'ml', 'لتر', 'حجم')
ML100 = sz('١٠٠ مل', 100, 'ml', 'لتر', 'حجم')
ML300 = sz('٣٠٠ مل', 300, 'ml', 'لتر', 'حجم')
ML500 = sz('٥٠٠ مل', 500, 'ml', 'لتر', 'حجم')
ML600 = sz('٦٠٠ مل', 600, 'ml', 'لتر', 'حجم')
ML900 = sz('٩٠٠ مل', 900, 'ml', 'لتر', 'حجم')
L1 = sz('١ لتر', 1, 'l', 'لتر', 'حجم')
L2_2 = sz('٢٫٢ لتر', 2.2, 'l', 'لتر', 'حجم')

HLW = 'حلويات'
KHBZ = 'مخبوزات'
CARE = 'العناية الشخصية'

# (page, idx, name, price, old, box, size, category)
CARDS = [
    (42, 1, 'بسكو مطر بسكويت لوكس سوير', 38.0, 49.0, [X1, P3[0], W1, H3], None, HLW),
    (42, 2, 'الشمعدان هيرو شيكولاته مغطس', 55.0, 66.0, [X2, P3[0], W2, H3], None, HLW),
    (42, 3, 'اولكر بسكويت محشو تمر', 37.0, 40.0, [X1, P3[1], W1, H3], None, HLW),
    (42, 4, 'اولكر بسكويت فينجر ٣٤ جم', 55.0, 60.0, [X2, P3[1], W2, H3], G34, HLW),
    (42, 5, 'بليزو ويفر رول محشو انواع', 47.0, 54.0, WIDE, None, HLW),

    (43, 1, 'تورتيلا بريدواي ٢٥٠ جم - طماطم و ريحان - أعشاب إيطالية - زبدة و ثوم - فلفل حار', 39.0, 50.0, P43, G250, KHBZ),

    (44, 1, 'ريفولي شاور جيل ١ لتر انواع', 89.95, 120.0, [X1, P3[0], W1, H3], L1, CARE),
    (44, 2, 'شيروسا شامبو ٦٠٠ مل انواع', 95.95, 120.0, [X2, P3[0], W2, H3], ML600, CARE),
    (44, 3, 'شيروسا شامبو ٣٠٠ جم انواع', 64.95, 92.0, B44, G300, CARE),
    (44, 4, 'سكاي هاند ووش ١ لتر انواع', 84.95, 99.0, [X1, P3[1], W1, H3], L1, CARE),
    (44, 5, 'سوفيجو كيدز شاور جيل ٣٠٠ مل خوخ - لافندر - فراولة وفانيليا', 82.95, 110.0, [X2, P3[1], W2, H3], ML300, CARE),
    (44, 6, 'سكاي شامبو - بلسم ٩٠٠ مل انواع', 89.95, 95.0, WIDE, ML900, CARE),

    (45, 1, 'دي نايس شاور جيل ٢٫٢ لتر انواع', 129.95, 155.0, [X1, P3[0], W1, H3], L2_2, CARE),
    (45, 2, 'فا رول اون رجالي - دريمي ٥٠ مل انواع', 49.95, 52.0, [X2, P3[0], W2, H3], ML50, CARE),
    (45, 3, 'كلوس اب معجون ١٠٠ مل ريد هوت - نعناع اخضر', 44.95, 49.0, [X1, P3[1], W1, H3], ML100, CARE),
    (45, 4, 'باليت سيمي كيت ٥٠ مل انواع', 104.95, 135.0, [X2, P3[1], W2, H3], ML50, CARE),
    (45, 5, 'لوكس هاند ووش ٥٠٠ مل انواع', 84.95, 89.0, WIDE, ML500, CARE),

    (46, 1, 'سيكرتس أوف ناتشر مرطب للجسم', 290.0, 360.0, [X46[0], Y46[0], W46[0], H46], None, CARE),
    (46, 2, 'سيكرتس أوف ناتشر بخور', 55.0, 80.0, [X46[1], Y46[0], W46[1], H46], None, CARE),
    (46, 3, 'سيكرتس أوف ناتشر معطر جو', 140.0, 280.0, [X46[2], Y46[0], W46[2], H46], None, CARE),
    (46, 4, 'سيكرتس أوف ناتشر مقشر للجسم', 330.0, 430.0, [X46[0], Y46[1], W46[0], H46], None, CARE),
    (46, 5, 'سيكرتس أوف ناتشر بادي سبلاش', 150.0, 195.0, [X46[1], Y46[1], W46[1], H46], None, CARE),
    (46, 6, 'سيكرتس أوف ناتشر حمام كريم', 240.0, 300.0, [X46[2], Y46[1], W46[2], H46], None, CARE),
    (46, 7, 'سيكرتس أوف ناتشر شامبو', 180.0, 280.0, [X46[0], Y46[2], W46[0], H46], None, CARE),
    (46, 8, 'سيكرتس أوف ناتشر ملمع شفاه', 250.0, 350.0, [X46[1], Y46[2], W46[1], H46], None, CARE),
    (46, 9, 'سيكرتس أوف ناتشر لوشن مرطب للجسم', 290.0, 360.0, [X46[2], Y46[2], W46[2], H46], None, CARE),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def unit_price(price, s):
    if not s or not s[1]:
        return None
    txt, val, unit, basis, utype = s
    if unit in ('g', 'ml'):
        return round(price * 1000.0 / val, 2)
    return round(price / val, 2)


def build():
    out = []
    for page, idx, name, price, old, box, s, cat in CARDS:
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
            'unitPrice': unit_price(float(price), s),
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
            'sizeNote': None,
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
