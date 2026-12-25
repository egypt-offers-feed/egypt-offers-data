#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: «January Home Decor Offers» (january-home-decor-offers) — ٤١ صفحة.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/january-home-decor-offers
ميتاداتا wowdeals: published 2026-12-27T18:24:38+04:00، expiration
2026-12-30T18:24:38+04:00 (عنوان الصفحة: until 30th December).

ص١ غلاف (كاش باك ١٠٠٠)، ص٣٧ بانر «خصم ٢٠٪ على الهدايا» بدون كارت سعر،
وكل باقي الصفحات كارت واحد في باند الأسفل على ١٨٠٠×١٨٠٠ → ٣٩ صف.
الكارت المطبوع هو مصدر الحقيقة؛ مفيش نسب خصم مطبوعة → printedDiscount فاضي.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
DIR = 'magazines/raneen/january-home-decor-offers'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-home-decor-offers'
START = '2026-12-27'
END = '2026-12-30'
DATE_TEXT = 'ديكور المنزل — من ٢٧ إلى ٣٠ ديسمبر ٢٠٢٦'
BOX = [0.5, 13.0, 99.0, 85.0]
M = 'منزل وأجهزة'

CARDS = [
    (2,  1, 'طقم كوستر خشب 4 قطع', 'رسومات و ألوان', 20, 26, 4, None),
    (3,  1, '3 شماعة بناطيل 5 دور', 'بلاستيك - ألوان', 50, 78, 3, None),
    (4,  1, 'طقم شماعة بلاستيك', 'ألوان - 6 قطع', 50, 75, 6, None),
    (5,  1, 'علبة مناديل خشب حفر ليزر', 'طول 25×14.5 سم - ارتفاع 10 سم', 50, 80, None, None),
    (6,  1, 'علبة مناديل بابلز', 'أكريليك - مقاس 14×20 سم', 100, 177, None, None),
    (7,  1, 'طقم برطمان توابل 6 قطع', 'أكريليك - بغطاء بلاستيك شكل خشبي + ستاند خشبي هدية', 100, 167, 6, None),
    (8,  1, 'طقم علب ثلاجة 4 قطع', 'بلاستيك - بغطاء كليبس شفافة - مقاسات مختلفة', 140, 187, 4, None),
    (9,  1, 'طقم علب ثلاجة بلاستيك', 'بغطاء كليبس شفاف 6 قطع - مقاسات', 200, 284, 6, None),
    (10, 1, 'شمع إنارة', 'فواحة - شكل مستدير معدن - غطاء معدن - مقاس 4.5×6.5 سم', 25, 36, None, None),
    (11, 1, 'طقم صواني بلاستيك 2 قطعة', 'ألوان - مقاس (52×36 - 29×45 سم)', 179, 272, 2, None),
    (12, 1, 'طقم صواني تقديم خشب 2 قطعة', 'أشكال و مقاسات', 350, 443, 2, None),
    (13, 1, 'صينية تقديم طعام خشب', 'مستطيلة بأرجل قابلة للطي مقاس 57×40 سم', 699, 803, None, None),
    (14, 1, 'طقم صواني تقديم ستانلس', 'مستطيل - سيلفر - 2 قطعة مقاس (35×23 سم + 40×28 سم)', 1499, 1755, 2, None),
    (15, 1, 'فازة بلاستيك مربعة', 'بورد - ألوان - مقاس 4×5 سم', 15, 22, None, None),
    (16, 1, 'فازة بلاستيك مستديرة', 'بورد ألوان - مقاس 9 سم×ارتفاع 7 سم', 25, 37, None, None),
    (17, 1, 'فازة بلاستيك', 'ورد ألوان - مقاس 8 سم - ارتفاع 7 سم', 30, 37, None, None),
    (18, 1, 'فازة ديكور خزف', 'أشكال و ألوان', 50, 74, None, None),
    (19, 1, 'فازة خزف مستديرة', 'ألوان زرع صناعي - مقاسات', 100, 167, None, None),
    (20, 1, 'فازة ديكور خزف', 'أشكال و ألوان', 100, 122, None, None),
    (21, 1, 'فازة ديكور خزف', 'أشكال و ألوان - مقاسات', 100, 137, None, None),
    (22, 1, 'طقم فازات خزف مط 2 قطعة', 'مقاس 18-25 سم', 150, 193, 2, None),
    (23, 1, 'طقم فازات خزف مط 3 قطع', 'أشكال و ألوان - مقاس 40 - 31 - 20 سم', 200, 257, 3, None),
    (24, 1, 'طقم فازات خزف 3 قطع', 'أشكال و مقاسات', 200, 288, 3, None),
    (25, 1, 'بونبونيرة زجاج بالغطاء', '', 150, 212, None, None),
    (26, 1, 'طبق فواكه زجاج', 'قاعدة 30 سم', 150, 197, None, None),
    (27, 1, 'طقم أكريليك هدية 3 قطع', 'فازة + بونبونيرة + طبق فواكه', 499, 808, 3, None),
    (28, 1, 'رف حائط ديكوري بلاستيك', 'سداسي الشكل - مقاس 25 سم - ألوان', 20, 31, None, None),
    (29, 1, 'طقم برواز خشب 3 قطع', 'آيات قرآنية مفرغة - ألوان - مقاس 20×15 سم', 25, 38, 3, None),
    (30, 1, 'دلاية خشب إسلامي', 'مقاس 24×32 سم - ألوان - 7 مللي - (4 سطور)', 35, 46, None, None),
    (31, 1, 'دلاية خشبية إسلامية', 'بحلقات معدن - 6 سطور مذهب مقاس 33 سم', 50, 65, None, None),
    (32, 1, 'طقم برواز خشب 3 قطع', 'آيات قرآنية - مفرغ ألوان - مقاس 40×30 سم', 100, 132, 3, None),
    (33, 1, 'تابلوة خشب مودرن', 'أشكال - مقاس 35×50 سم', 100, 142, None, None),
    (34, 1, 'تابلوة خشب مودرن 3 قطع', 'أشكال مقاس 50×60 سم', 119, 157, 3, None),
    (35, 1, 'ساعة حائط بلاستيك', 'مربعة - ألوان - مقاس 28 سم', 100, 152, None, None),
    (36, 1, 'ساعة حائط بلاستيك', 'مستوردة - لوكس - مستديرة شكل مودرن - مقاس 45 سم', 250, 392, None, None),
    (38, 1, 'تابلوة خشب مودرن 3 قطع', 'أشكال - مقاس 73 × 60 سم', 250, 367, 3, None),
    (39, 1, 'طقم صواني تقديم خشب 2 قطعة', 'شكل فراشة - مقاس (40×20 سم + 35×20 سم)', 499, 738, 2, None),
    (40, 1, 'ساعة حائط بلاستيك', 'مستوردة لوكس بزجاج داخلي أشكال و مقاسات', 200, 352, None, None),
    (41, 1, 'طقم فازات خزف 3 قطع', 'شكل دونتس - موديل تركي - ألوان و مقاسات', 185, 230, 3, None),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×&]', '', name)


def build():
    out = []
    for page, seq, name, size, price, old, pack, note in CARDS:
        out.append({
            'id': 'raneen-hd-p%02d-%02d' % (page, seq),
            'store': STORE,
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': M,
            'image': '',
            'size': size,
            'sizeValue': None,
            'sizeUnit': '',
            'unitBasis': '',
            'unitType': '',
            'unitPrice': None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': list(BOX),
            'srcWeb': SRC_WEB,
            'qtyText': None,
            'qtyBasis': 'name' if pack else None,
            'pricePerPiece': None,
            'packCount': pack,
            'productKey': pkey(name),
            'availabilityNote': note,
            'branchNote': None,
            'printedDiscount': None,
            'printedSavings': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
        })
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        print('already on main:', len(rows) - len(new), 'new:', len(new))
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(new), len(data)))
    else:
        for r in rows:
            print('%-18s p%-3s %-40s %8.2f %8s %s' % (r['id'], r['pageNo'], r['name'][:38], r['price'], r['oldPrice'], r['packCount'] or ''))
        print('rows:', len(rows))
