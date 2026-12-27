#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — Flash Sale Sunday Hourly (٤٤ صفحة، الأحد ٢٧ ديسمبر ٢٠٢٦).

كل صفحة كارت منتج واحد وعليها بادج «عرض الساعة» بنافذة مطبوعة. النافذة بتتقرا من
الصفحة نفسها (win) مش من ترتيب الصفحات. الأسعار والمقاسات من الطباعة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'raneen/flash-sale-sunday-hourly-deals'
DIR = 'magazines/raneen/flash-sale-sunday-hourly-deals'
SRC = 'https://www.wowdeals.me/eg/raneen/catalogs/flash-sale-sunday-hourly-deals'
STORE = 'رنين'
DAY = '2026-12-27'

PROMO = {
    10: 'اشتري أي قطعة من الستائر واحصل على القطعة الثانية بقيمة ١٠٠ جنيه',
    11: 'BUY 1 GET 1 FREE — اشتري أي قطعة من المشايات والدواسات واحصل على الثانية مجانًا',
    12: 'خصم ٢٥٪ على الدولاب والمطابخ',
    14: 'خصم ٧٠٪ — اشتري أي قطعة من تشكيلة ألعاب الأطفال واحصل على الثانية',
    15: 'خصم ٣٠٪ على الشنط المدرسية والكروس واللابتوب وشنط التخزين',
    16: 'BUY 1 GET 1 FREE — اشتري أي قطعة من الأحذية واحصل على الثانية مجانًا',
    17: 'خصم ٢٥٪ على الملابس الداخلية',
    19: 'غلاف قسم — عرض الساعة من ٦ - ٧ مساءً',
    22: 'خصم ٢٠٪ على المفروشات',
    23: 'خصم ٩٠٪ — اشتري أي قطعة من الستائر واحصل على القطعة الثانية',
    24: 'خصم ٢٥٪ على السفرة والكراسي والإيزي بوي',
}

# (page, name, size, price, old, category, window, pieces)
CARDS = [
    (2, 'طقم أركوبال إماراتي ٢٦ قطعة Luminarc',
     '6 طبق طلو ١٩٫٦ سم + 6 طبق عميق ٢٢٫٥ سم + 6 طبق مسطح ٢٥ سم + 6 بولة صغيرة ١٧ سم + 6 سرڤيس ٣٣ سم + بولة ٢٧ سم',
     1199.0, 1805.0, 'منزل وأجهزة', 'من ٣ - ٤ مساءً', 26),
    (3, 'طقم ملاية ٣ قطع',
     'ملاية مقاس ١٧٠×٢٤٠ سم + مخدة مقاس ٤٠×١٢٠ سم',
     129.0, 229.0, 'منزل وأجهزة', 'من ٣ - ٤ مساءً', 3),
    (4, 'بطانية مورانو كلاود ٢ طبقة',
     'حفر و رسومات - ألوان - مقاس ٢٢٠ × ٢٤٠ سم - وزن ٧ كيلو تقريبًا',
     1699.0, 2320.0, 'منزل وأجهزة', 'من ٣ - ٤ مساءً', None),
    (5, 'لحاف فايبر قطعة واحدة',
     'رسومات و ألوان - مقاس ٢٣٠ × ٢٠٠ سم',
     329.0, 499.0, 'منزل وأجهزة', 'من ٣ - ٤ مساءً', None),
    (6, 'بطانية فرو سادة SARATOGA',
     'ألوان - مقاس ٢١٠ × ٢٤٠ سم - وزن ١٥٠٠ جرام',
     299.0, 449.0, 'منزل وأجهزة', 'من ٣ - ٤ مساءً', None),
    (7, 'طقم ملاية مايكروفايبر ٤ قطع',
     'ملاية ٢٢٠×٢٤٠ سم - مخدة ٤٥×١٦٠ سم - ٢ خدادية ٦٠×٨٠ سم',
     209.0, 322.0, 'منزل وأجهزة', 'من ٣ - ٤ مساءً', 4),
    (8, 'طقم ملاية ٤ قطع',
     'ملاية مقاس ٢٣٥×٢١٥ سم - مخدة مقاس ٤٥×١٥٠ سم - ٢ خدادية ٥٠×٧٠ سم',
     179.0, 279.0, 'منزل وأجهزة', 'من ٣ - ٤ مساءً', 4),
    (9, 'دفاية قطيفة سادة KM', 'ألوان - مقاس ٢٢٠×٢٣٠ سم', 149.0, 247.0, 'منزل وأجهزة', 'من ٣ - ٤ مساءً', None),
    (13, 'مرتبة بيد أند بيد سوبر BED & BED', 'مقاس ١٢٠ × ١٩٥ سم - ارتفاع ٢٣ سم', 4499.0, 5497.0, 'منزل وأجهزة', 'من ٣ - ٤ مساءً', None),
    (18, 'سبيكر Top Speaker T301', 'Top Speaker - T301', 349.0, 517.0, 'إلكترونيات', 'من ٣ - ٤ مساءً', None),
    (20, 'طقم جرانيت ٩ قطع TRUEVAL', 'دايموند برو - ٤ حلل مقاس ١٦-١٨-٢٠-٢٤ سم - مقلاية ٢٠ سم - يد ستانلس', 1999.0, 3435.0, 'منزل وأجهزة', 'من ٦ - ٧ مساءً', 9),
    (21, 'طقم كأس زجاج تركي ١٢ قطعة Pasabahce', 'تيوبليت تويست - ٦ كأس شمعة ٢٠٠ مللي + ٦ كاس عصير ٢٤٠ مللي', 299.0, 440.0, 'منزل وأجهزة', 'من ٦ - ٧ مساءً', 12),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, size, price, old, cat, win, pieces in CARDS:
        unit = None
        if pieces:
            q = round(price / pieces, 2)
            unit = q if abs(q * pieces - price) < 0.005 else None
        out.append({
            'id': 'raneen-fsh-p%02d' % page,
            'store': STORE,
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': DAY,
            'endDate': DAY,
            'dateText': 'عرض الساعة %s — الأحد ٢٧ ديسمبر ٢٠٢٦' % win,
            'endType': 'date',
            'category': cat,
            'size': size,
            'sizeValue': pieces,
            'sizeUnit': 'pcs' if pieces else None,
            'unitBasis': 'قطعة' if pieces else None,
            'unitType': 'عدد' if pieces else None,
            'unitPrice': unit,
            'packCount': pieces,
            'srcPage': '%s/p%02d' % (SLUG, page),
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'pageNo': page,
            'srcBox': [0.5, 13.0, 99.0, 85.0],
            'srcWeb': SRC,
            'image': '',
            'alsoAt': [],
            'spec': size,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'productKey': pkey(name, size),
        })
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        rows = [r for r in rows if r['id'] not in have]
        if not rows:
            print('nothing new'); sys.exit(0)
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('dry run: %d rows' % len(rows))
