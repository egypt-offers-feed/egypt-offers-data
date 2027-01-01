#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: «January Home Decor Offers» (january-home-decor-offers-1) — ٣٧ صفحة.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/january-home-decor-offers-1
صفحة واحدة = كارت واحد: السعر في بوكس أحمر أسفل الشمال، الاسم والوصف أسفل اليمين.
ص١ غلاف (كاش باك + تقسيط). الكارت المطبوع هو مصدر الحقيقة.
"""
import json, os, sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
DIR = 'magazines/raneen/january-home-decor-offers-1'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-home-decor-offers-1'
START = '2027-01-03'
END = '2027-01-06'
DATE_TEXT = 'ديكور المنزل — من ٣ إلى ٦ يناير ٢٠٢٧'
BOX = [1.0, 12.0, 98.0, 86.0]
CAT = 'منزل وأجهزة'

# (page, name, price, old, note, pack)
CARDS = [
    (2,  'طقم صواني تقديم خشب 3 قطع', 350, 400, 'الطباعة: PVC مقاسات واشكال مختلفة', 3),
    (3,  'طقم أكريليك هدية 3 قطع', 499, 808, 'الطباعة: فازة + بونبونيرة + طبق فواكه', 3),
    (4,  'طقم فازات خزف مط 3 قطع', 200, 257, 'الطباعة: أشكال و ألوان - مقاس 40 - 31 - 20 سم', 3),
    (5,  'ستاند ديكور بلاستيك مضيء', 55, 85, 'الطباعة: شكل زيرو - مقاس 7.5×17 سم - 3 مستويات إضاءة', None),
    (6,  'تابلوه خشب مودرن 3 قطع', 119, 157, 'الطباعة: أشكال مقاس 50×60 سم', 3),
    (7,  'تابلوه خشب مودرن', 20, 31, 'الطباعة: أشكال - مقاس 15×20 سم', None),
    (8,  'تابلوه خشب مودرن', 100, 142, 'الطباعة: أشكال - مقاس 35×50 سم', None),
    (9,  'تابلوه خشب مودرن 3 قطع', 250, 367, 'الطباعة: أشكال - مقاس 73×60 سم', 3),
    (10, 'دلاية خشب إسلامي', 35, 46, 'الطباعة: مقاس 24×32 سم - ألوان - 7 ملي - (4 سطور)', None),
    (11, 'ساعة حائط بلاستيك', 250, 392, 'الطباعة: مستوردة - لوكس - مستديرة - شكل مودرن - مقاس 45 سم', None),
    (12, 'ساعة حائط بلاستيك', 200, 352, 'الطباعة: مستوردة لوكس بزجاج داخلي - أشكال و مقاسات', None),
    (13, 'طقم ديكور خزف 3 قطع', 200, 288, 'الطباعة: 2 فازة + طبق - أشكال و مقاسات', 3),
    (14, 'فازة ديكور خزف', 50, 74, 'الطباعة: أشكال و ألوان', None),
    (15, 'طقم فازات خزف 3 قطع', 185, 230, 'الطباعة: شكل دونتس - موديل تركي - ألوان و مقاسات', 3),
    (16, 'طبق فواكه زجاج', 150, 197, 'الطباعة: قاعدة 30 سم', None),
    (17, 'بونبونيرة زجاج بالغطاء', 150, 212, '', None),
    (18, 'فازة خزف مستديرة', 100, 167, 'الطباعة: ألوان - زرع صناعي - ألوان ومقاسات', None),
    (19, 'شمع إنارة مضيء يعمل بالبطارية', 30, 47, 'الطباعة: شكل وردة - مقاس 4×5 سم', None),
    (20, 'شمع إنارة مضيء يعمل بالبطارية', 30, 47, 'الطباعة: شكل قلب - مقاس 4×5 سم', None),
    (21, 'ستاند ديكور بلاستيك مضيء', 55, 85, 'الطباعة: شكل نجمة - مقاس 10×17 سم - 3 مستويات إضاءة', None),
    (22, 'رف حائط ديكوري بلاستيك', 20, 31, 'الطباعة: سداسي الشكل - مقاس 25 سم - ألوان', None),
    (23, 'علبة مناديل بلاستيك بغطاء بلاستيك', 125, 142, 'الطباعة: ألوان - مقاس 9×13×21 سم', None),
    (24, 'علبة مناديل بابلز', 100, 177, 'الطباعة: أكريليك - مقاس 14×20 سم', None),
    (25, 'طقم صواني تقديم خشب 2 قطعة', 350, 443, 'الطباعة: أشكال و مقاسات', 2),
    (26, 'طقم صواني تقديم خشب 2 قطعة', 499, 738, 'الطباعة: شكل فراشة - مقاس (40×20 سم + 35×20 سم)', 2),
    (27, 'طقم صواني تقديم 2 قطعة', 1499, 1755, 'الطباعة: ستانلس - مقاس (35×23 سم + 40×28 سم)', 2),
    (28, 'صينية تقديم طعام خشب', 699, 803, 'الطباعة: مستطيلة بأرجل قابلة للطي مقاس 57×40 سم', None),
    (29, 'صينية تقديم خشب PVC مستديرة', 350, 448, 'الطباعة: مقاس 50 سم', None),
    (30, 'طقم صواني بلاستيك 2 قطعة', 179, 272, 'الطباعة: ألوان - مقاس (52×36 - 29×45 سم)', 2),
    (31, 'طقم صواني بلاستيك 3 قطع', 250, 291, 'الطباعة: رسومات - مقاسات مختلفة - طقم واحد', 3),
]


def build():
    out = []
    for (page, name, price, old, note, pack) in CARDS:
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = CAT; r['image'] = ''
        r['size'] = ''; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = BOX; r['pageNo'] = page; r['srcWeb'] = SRC_WEB
        r['id'] = 'raneen-hd1-p%02d' % page
        r['flyer'] = 'عروض يناير ديكور المنزل'; r['namePrinted'] = ''
        r['printedDiscount'] = None; r['printedSavings'] = None
        r['sizeNote'] = note; r['packCount'] = pack
        r['sizeValue'] = None; r['sizeUnit'] = None; r['unitBasis'] = None
        r['unitType'] = None; r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(ROOT, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('raneen-hd1-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['packCount'])
