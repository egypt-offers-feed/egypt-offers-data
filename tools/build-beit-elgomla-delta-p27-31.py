#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-delta-landmark — صفحات ٢٧-٣١ (مجمدات + بقالة).
بادجات ص٢٩/ص٣٠ بمقاس حقيقي وسعر حقيقي (٤٠٠ جم / ٣٧٥ جم / ٨٠ جم / ٧٠٠ جم + نكهة شيكولاته بسعر مختلف) = صفوف مستقلة.
بادج «ظرف» على ص٣١ وحدة قياس مش مقاس → مش صف.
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

FROZEN = 'مجمدات'
GROCERY = 'بقالة'

# شبكة الصفحات (من قياس البكسلات على الصفحات)
X1, X2 = 7.0, 51.6
W1, W2 = 41.0, 41.3
P3 = [22.5, 45.1, 67.9]
H3 = 21.2
WIDE3 = [15.1, 67.9, 69.8, 21.2]
# ص٣٠: صفين طوال
BX1, BW1 = 5.5, 42.5
BX2, BW2 = 51.7, 41.2
T1, TH1 = 22.5, 31.8
T2, TH2 = 57.4, 31.8

def sz(text, val, unit, basis, utype):
    return (text, val, unit, basis, utype)

G50 = sz('٥٠ جم', 50, 'g', 'كجم', 'وزن')
G80 = sz('٨٠ جم', 80, 'g', 'كجم', 'وزن')
G350 = sz('٣٥٠ جم', 350, 'g', 'كجم', 'وزن')
G375 = sz('٣٧٥ جم', 375, 'g', 'كجم', 'وزن')
G380 = sz('٣٨٠ جم', 380, 'g', 'كجم', 'وزن')
G400 = sz('٤٠٠ جم', 400, 'g', 'كجم', 'وزن')
G480 = sz('٤٨٠ جم', 480, 'g', 'كجم', 'وزن')
G700 = sz('٧٠٠ جم', 700, 'g', 'كجم', 'وزن')
G800 = sz('٨٠٠ جم', 800, 'g', 'كجم', 'وزن')
G1400 = sz('١٤٠٠ جم', 1400, 'g', 'كجم', 'وزن')
KG1 = sz('١ كيلو', 1, 'kg', 'كجم', 'وزن')
KG147 = sz('١٫٤٧ كيلو', 1.47, 'kg', 'كجم', 'وزن')
KG25 = sz('٢٫٥ كيلو', 2.5, 'kg', 'كجم', 'وزن')
ML230 = sz('٢٣٠ مل', 230, 'ml', 'لتر', 'حجم')
ML330 = sz('٣٣٠ مل', 330, 'ml', 'لتر', 'حجم')
ML700 = sz('٧٠٠ مل', 700, 'ml', 'لتر', 'حجم')
# مقاس مطبوع في الاسم لكنه وزن الظرف مش وزن العلبة → من غير سعر وحدة
G18TXT = sz('١٨ جم', None, '', '', '')
G30TXT = sz('٣٠ جم', None, '', '', '')

B = {}
B['p29-01b'] = [7.8, 22.4, 8.5, 7.3]
B['p29-02b'] = [52.1, 22.4, 8.1, 7.3]
B['p29-04b'] = [52.1, 46.4, 8.1, 6.3]
B['p29-05b'] = [6.8, 67.5, 8.9, 6.9]
B['p30-01b'] = [6.3, 21.9, 9.4, 6.9]
B['p30-02b'] = [52.3, 21.9, 8.6, 6.9]

CARDS = [
    # ص٢٧ — مجمدات، كل كارتها عليه بادج «١ ك»
    (27, 1, 'بريكا الاستربس دجاج بارد - حار', 199.95, 260.0, [X1, P3[0], W1, H3], FROZEN, KG1),
    (27, 2, 'هوت دوج توابل شرقيه', 159.95, 215.0, [X2, P3[0], W2, H3], FROZEN, KG1),
    (27, 3, 'بريكا برجر بارد - حار', 110.0, 135.0, [X1, P3[1], W1, H3], FROZEN, KG1),
    (27, 4, 'بانيه دجاج توابل شرقيه بارد - حار', 144.95, 190.0, [X2, P3[1], W2, H3], FROZEN, KG1),
    (27, 5, 'بريكا ناجتس', 110.0, 135.0, WIDE3, FROZEN, KG1),
    # ص٢٨ — مجمدات
    (28, 1, 'عشره على عشره سبيط ٤٠٠ جم', 118.0, 155.0, [X1, P3[0], W1, H3], FROZEN, G400),
    (28, 2, 'عشره على عشره كاليمارى ٤٠٠ جم', 118.0, 155.0, [X2, P3[0], W2, H3], FROZEN, G400),
    (28, 3, 'اشهى جلاش ٣٥٠ جم', 15.95, 18.0, [X1, P3[1], W1, H3], FROZEN, G350),
    (28, 4, 'عشره على عشره جمبرى سكاى صغير ٤٠٠ جم', 250.0, 395.0, [X2, P3[1], W2, H3], FROZEN, G400),
    (28, 5, 'هيلموند بطاطس بوم فريت - الويميت ٢٫٥ ك', 137.5, 155.0, WIDE3, FROZEN, KG25),
    # ص٢٩ — بقالة (٦ كروت + ٤ بادجات)
    (29, 1, 'ستار مكرونه ١ ك انواع', 35.5, 41.0, [X1, P3[0], W1, H3], GROCERY, KG1),
    (29, 2, 'ايطاليانو مكرونه ١ ك انواع', 55.0, 60.0, [X2, P3[0], W2, H3], GROCERY, KG1),
    (29, 3, 'فايف مينتس بيسوسه كيس ٣٥٠ جم', 18.0, 31.0, [X1, P3[1], W1, H3], GROCERY, G350),
    (29, 4, 'فايف مينتس كيك ٣٨٠ جم فانيليا - فراوله - برتقال', 37.0, 50.0, [X2, P3[1], W2, H3], GROCERY, G380),
    (29, 5, 'هارفست صلصه طماطم مطحون ٨٠٠ جم', 64.0, 77.0, [X1, P3[2], W1, H3], GROCERY, G800),
    (29, 6, 'البوادى طحينه ٤٨٠ جم', 104.0, 127.0, [X2, P3[2], W2, H3], GROCERY, G480),
    (29, 7, 'ستار مكرونه ٤٠٠ جم انواع', 15.0, 16.0, B['p29-01b'], GROCERY, G400),
    (29, 8, 'ايطاليانو مكرونه ٤٠٠ جم انواع', 25.5, 27.0, B['p29-02b'], GROCERY, G400),
    (29, 9, 'فايف مينتس كيك ٣٨٠ جم شيكولاته', 46.0, 52.0, B['p29-04b'], GROCERY, G380),
    (29, 10, 'هارفست صلصه طماطم مطحون ٣٧٥ جم', 35.0, 42.0, B['p29-05b'], GROCERY, G375),
    # ص٣٠ — بقالة (٤ كروت + ٢ بادجات)
    (30, 1, 'جولدن ميكس سمن خليط ١٫٤٧ ك', 229.0, 250.0, [BX1, T1, BW1, TH1], GROCERY, KG147),
    (30, 2, 'فيرن سمن طبيعى ١٤٠٠ جم', 755.0, 840.0, [BX2, T1, BW2, TH1], GROCERY, G1400),
    (30, 3, 'حنى سمن بطعم وريحة الزبدة الصفراء ٤٠٠ جم', 155.0, 162.0, [BX1, T2, BW1, TH2], GROCERY, G400),
    (30, 4, 'مرزوقه زيت خليط ٧٠٠ مل', 55.0, 62.0, [BX2, T2, BW2, TH2], GROCERY, ML700),
    (30, 5, 'جولدن ميكس سمن خليط ٨٠ جم', 120.0, 132.0, B['p30-01b'], GROCERY, G80),
    (30, 6, 'فيرن سمن طبيعى ٧٠٠ جم', 389.0, 429.5, B['p30-02b'], GROCERY, G700),
    # ص٣١ — بقالة
    (31, 1, 'ابوعوف قهوه سريعه التحضير كلاسيك ٥٠ جم (برطمان)', 85.0, 108.0, [X1, P3[0], W1, H3], GROCERY, G50),
    (31, 2, 'فييز مشروب غازى ٣٣٠ مل بالاستيك توت - اناناس - بطيخ - خوخ', 12.0, 15.0, [X2, P3[0], W2, H3], GROCERY, ML330),
    (31, 3, 'رانى عصير جيبات ٢٣٠ مل انواع', 17.5, 20.5, [X1, P3[1], W1, H3], GROCERY, ML230),
    (31, 4, 'بريكان مشروب شعير ٣٣٠ مل زجاج انواع', 27.0, 30.75, [X2, P3[1], W2, H3], GROCERY, ML330),
    (31, 5, 'دامور كابتشينو ١٨ جم علبه انواع', 59.0, 72.0, [X1, P3[2], W1, H3], GROCERY, G18TXT),
    (31, 6, 'دامور هوت شوكليت ٣٠ جم علبه', 72.0, 85.0, [X2, P3[2], W2, H3], GROCERY, G30TXT),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def unit_price(price, s):
    if not s:
        return None
    txt, val, unit, basis, utype = s
    if not val:
        return None
    if unit == 'kg':
        return round(price / val, 2)
    if unit == 'g':
        return round(price * 1000.0 / val, 2)
    if unit == 'ml':
        return round(price * 1000.0 / val, 2)
    if unit == 'pcs':
        return round(price / val, 2)
    return None


def build():
    out = []
    for page, idx, name, price, old, box, cat, s in CARDS:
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
