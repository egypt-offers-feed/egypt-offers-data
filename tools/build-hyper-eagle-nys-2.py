#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر إيجل — عروض رأس السنة (٤٧ صفحة، ٣١ ديسمبر ٢٠٢٦ – ٧ يناير ٢٠٢٧). كارت واحد لكل صفحة.
الدفعة ٢: ص١٨–ص٤٧. سعر قديم مطبوع بـ«بدل». الصفحات اللي مطبوع فيها «وزن» بدون رقم = مقاس «وزن» بدون سعر وحدة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'hyper-eagle/new-year-savings'
DIR = 'magazines/hyper-eagle/new-year-savings'
SRC = 'https://www.wowdeals.me/eg/hyper-eagle/catalogs/new-year-savings'
STORE = 'هايبر إيجل'
START = '2026-12-31'
END = '2027-01-07'
DATE_TEXT = 'عروض رأس السنة — ٣١ ديسمبر ٢٠٢٦ حتى ٧ يناير ٢٠٢٧ (هايبر إيجل)'

PROMO = {1: 'غلاف: خصومات ٢٠٢٧٪'}

SINGLE = [1.0, 10.0, 98.0, 85.0]

# (page, suffix, name, size, price, old, packCount, sizeValue, sizeUnit, category, srcBox, sizeNote)
CARDS = [
    (18, '', 'حمص', '', 59.99, 65.00, None, None, None, 'بقالة', SINGLE, 'المقاس المطبوع «10 مل» غير منطقي للحمص — من غير مقاس'),
    (19, '', 'طرب وزن', 'وزن', 234.99, 255.00, None, None, None, 'لحوم ودواجن وأسماك', SINGLE, ''),
    (20, '', 'جولدن شيف سوسيس', '', 114.99, 130.00, None, None, None, 'لحوم ودواجن وأسماك', SINGLE, 'مفيش مقاس مطبوع على الكارت'),
    (21, '', 'لحمة روز بيف', 'وزن', 294.99, None, None, None, None, 'لحوم ودواجن وأسماك', SINGLE, ''),
    (22, '', 'كبدة أمريكي', '١ كجم', 164.99, 185.00, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, 'مطبوع «سعر الكيلو»'),
    (23, '', 'لحمة كباب حلة', 'وزن', 289.99, 330.00, None, None, None, 'لحوم ودواجن وأسماك', SINGLE, ''),
    (24, '', 'مفروم فاخر', '١ كجم', 269.99, 310.00, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, 'مطبوع «سعر الكيلو»'),
    (25, '', 'مفروم عالي الدسم', '١ كجم', 219.99, 250.00, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, 'مطبوع «سعر الكيلو»'),
    (26, '', 'برجر لحمة', 'وزن', 144.99, None, None, None, None, 'لحوم ودواجن وأسماك', SINGLE, ''),
    (27, 'a', 'كفتة مشوية على الفحم ١ كيلو', '١ كيلو', 199.99, None, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, ''),
    (27, 'b', 'كفتة مشوية على الفحم ٥ كيلو', '٥ كيلو', 969.99, None, None, 5.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, ''),
    (28, '', 'برجر فراخ', 'وزن', 154.99, None, None, None, None, 'لحوم ودواجن وأسماك', SINGLE, ''),
    (29, '', 'سجق جولدن شيف', 'وزن', 134.99, 160.00, None, None, None, 'لحوم ودواجن وأسماك', SINGLE, ''),
    (30, '', 'أجنحة دجاج متبلة', '', 60.00, None, None, None, None, 'لحوم ودواجن وأسماك', SINGLE, 'مفيش مقاس مطبوع على الكارت'),
    (31, '', 'شيش متبل مجمد', '', 149.99, 150.00, None, None, None, 'لحوم ودواجن وأسماك', SINGLE, 'مفيش مقاس مطبوع على الكارت'),
    (32, '', 'فيليو متبل مجمد', '', 149.99, 170.00, None, None, None, 'لحوم ودواجن وأسماك', SINGLE, 'مفيش مقاس مطبوع على الكارت'),
    (33, '', 'فيليه متبل مجمد ١ كيلو', '١ كيلو', 174.99, 195.00, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, ''),
    (34, '', 'روفيني ملوخية مجمدة ٤٠٠ جم', '٤٠٠ جم', 12.50, 15.00, None, 400.0, 'g', 'بقالة', SINGLE, ''),
    (35, '', 'جولاشة اللحمة الأصلي', '', 24.99, None, None, None, None, 'سكر وحلويات', SINGLE, 'اسم البراند «سيد الزحل» لوجو مش مطبوع في الاسم'),
    (36, '', 'العابد بط / صدور', '١ كجم', 114.99, 125.00, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, 'مطبوع «سعر الكيلو»'),
    (37, '', 'العابد سمان', '', 94.50, None, None, None, None, 'لحوم ودواجن وأسماك', SINGLE, 'مفيش مقاس مطبوع على الكارت'),
    (38, '', 'العابد ممبار', '', 94.99, 110.00, None, None, None, 'لحوم ودواجن وأسماك', SINGLE, 'مفيش مقاس مطبوع على الكارت'),
    (39, 'a', 'يوردون لانشون دجاج ٣٢٠ جم', '٣٢٠ جم', 29.99, None, None, None, None, 'لحوم ودواجن وأسماك', SINGLE, 'كارت بديلين (دجاج / لحمة) بسعر واحد — من غير سعر وحدة'),
    (39, 'b', 'يوردون لانشون لحمة ٣٢٠ جم', '٣٢٠ جم', 29.99, None, None, None, None, 'لحوم ودواجن وأسماك', SINGLE, 'كارت بديلين (دجاج / لحمة) بسعر واحد — من غير سعر وحدة'),
    (40, '', 'ماليكا شيكولاتة ٨٠٠ جم', '٨٠٠ جم', 59.99, None, None, 800.0, 'g', 'سكر وحلويات', SINGLE, ''),
    (41, '', 'ميكس حلويات العيد ٢٥٠ جم', '٢٥٠ جم - مليس وطوف وبسكوت شيكولاتة', 54.99, 62.00, None, 250.0, 'g', 'سكر وحلويات', SINGLE, ''),
    (42, '', 'ميكس شيكولاتة ٢٥٠ جم', '٢٥٠ جم - تاو تاو ولارش وكمار', 69.99, 79.00, None, 250.0, 'g', 'سكر وحلويات', SINGLE, ''),
    (43, '', 'ميكس كاندي ٢٥٠ جم', '٢٥٠ جم', 44.99, 60.00, None, 250.0, 'g', 'سكر وحلويات', SINGLE, ''),
    (44, '', 'ماكستيلا شيكولاتة خام', '', 24.99, 40.00, None, None, None, 'سكر وحلويات', SINGLE, 'مفيش مقاس مطبوع على الكارت'),
    (45, '', 'اندومي كوري بولداك ساميانج الأصلي تشيز', '٥ × ١٤٠ جم', 60.00, None, 5, None, None, 'بقالة', SINGLE, 'الوزن الصافي المطبوع على العلبة ٧٠٠ جم (١٤٠ جم × ٥)'),
    (46, '', 'إكس ماكس مقرمشات سوبر طرابيشو', '', 14.99, None, None, None, None, 'بقالة', SINGLE, 'مفيش مقاس مطبوع على الكارت'),
    (47, 'a', 'ماندولين ويفر كريمة الكاكاو ١٢ ق', '١٢ ق', 59.99, None, None, None, None, 'سكر وحلويات', SINGLE, 'كارت بديلين (١٢ ق / ٢٤ ق) بسعر واحد — من غير سعر وحدة'),
    (47, 'b', 'ماندولين ويفر كريمة الكاكاو ٢٤ ق', '٢٤ ق', 59.99, None, None, None, None, 'سكر وحلويات', SINGLE, 'كارت بديلين (١٢ ق / ٢٤ ق) بسعر واحد — من غير سعر وحدة'),
]

PAGES = {c[0] for c in CARDS}


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for card in CARDS:
        page, suf, name, size, price, old, pack, sval, sunit, cat, box = card[:11]
        note = card[11] if len(card) > 11 else ''
        row = {
            'id': 'he-nys-p%02d%s' % (page, suf),
            'store': STORE,
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': cat,
            'size': size,
            'sizeValue': sval,
            'sizeUnit': sunit,
            'unitBasis': {'g': 'كجم', 'kg': 'كجم', 'ml': 'لتر', 'l': 'لتر', 'pcs': 'قطعة'}.get(sunit) if (sval and sunit) else None,
            'unitType': {'g': 'وزن', 'kg': 'وزن', 'ml': 'حجم', 'l': 'حجم', 'pcs': 'عدد'}.get(sunit) if (sval and sunit) else None,
            'unitPrice': (round(price / ({'g': sval / 1000.0, 'kg': sval, 'ml': sval / 1000.0, 'l': sval}.get(sunit, sval)), 2) if (sval and sunit and sval > 0) else None),
            'packCount': pack,
            'srcPage': '%s/p%02d' % (SLUG, page),
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'pageNo': page,
            'srcBox': box,
            'srcWeb': SRC,
            'image': '',
            'alsoAt': [],
            'spec': size,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'productKey': pkey(name, size),
        }
        if note:
            row['sizeNote'] = note
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        pages = set(PAGES)
        data = [r for r in data if not (str(r.get('id', '')).startswith('he-nys-') and r.get('pageNo') in pages)]
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('rows %d' % len(rows))
