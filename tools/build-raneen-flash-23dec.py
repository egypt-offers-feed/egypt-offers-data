#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: «flash-sale-hourly-deals-1» — عرض الساعة، الأربعاء ٢٣ ديسمبر ٢٠٢٦، ٤٣ صفحة.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/flash-sale-hourly-deals-1

الكتالوج مقسوم على ٣ مواعيد مطبوعة على هيدر كل صفحة:
  ص٢-ص١٧   «عرض الساعة من ٣ - ٤ مساءً»
  ص١٨ فاصل، ص١٩-ص٣٢ «عرض الساعة من ٦ - ٧ مساءً»
  ص٣٣ فاصل، ص٣٤-ص٤٣ «عرض الساعة من ٩ - ١٠ مساءً»
وكلها «الأربعاء ٢٣ / ١٢».

صفحات كتير في الكتالوج ده نسبة خصم بس من غير سعر مفرد (خصم ٢٠٪ على المفروشات،
خصم ٣٥٪ على الشنط، «التانية بـ١٠ جنيه» …) → مفيش صف ليها. الفوتر المطبوع:
«تطبق الشروط والأحكام | الأسعار سارية لمدة ٢٤ ساعة من وقت العرض».

مفيش بادج نسبة مطبوع على كروت المنتجات — السعر القديم مشطوب بس.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
SLUG = 'raneen/flash-sale-hourly-deals-1'
DIR = 'magazines/' + SLUG
START = END = '2026-12-23'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/flash-sale-hourly-deals-1'
BRANCH = 'جميع الفروع'

WIN = {'s1': 'عرض الساعة ٣ - ٤ مساءً', 's2': 'عرض الساعة ٦ - ٧ مساءً', 's3': 'عرض الساعة ٩ - ١٠ مساءً'}
DATE_TEXT = {k: v + ' — الأربعاء ٢٣ ديسمبر ٢٠٢٦' for k, v in WIN.items()}

# (page, idx, name, size, price, old, category, section, unit)
# unit = (sizeValue, sizeUnit, unitBasis, unitType) أو None
CARDS = [
    (2, 1, 'طقم عشاء أركوبال ١٨ قطعة', 'مستدير', 299, 533, 'منزل وأجهزة', 's1', (18.0, 'pcs', 'قطعة', 'عدد')),
    (3, 1, 'مكواة شعر SOKANY ٥٠ وات', '٥٠ وات', 309, 417, 'منزل وأجهزة', 's1', None),
    (4, 1, 'طقم ملاية ٤ قطع', 'ألوان - ملاية مقاس ٢١٥ سم × ٢٣٥ سم + مخدة مقاس ٤٥ سم × ١٥٠ سم + ٢ خدادية مقاس ٥٠ سم × ٧٠ سم',
     179, 279, 'منزل وأجهزة', 's1', (4.0, 'pcs', 'قطعة', 'عدد')),
    (5, 1, '٣ بوكسر رجالي DICE وقطونيل', 'أشكال و ألوان مختلفة - مقاسات M : 3XL', 209, 298, 'ملابس', 's1', (3.0, 'pcs', 'قطعة', 'عدد')),
    (12, 1, 'لحاف فايبر قطعة واحدة', 'مقاس ٢٣٠ سم × ٢٠٠ سم - ٢ كيلو تقريبًا', 329, 529, 'منزل وأجهزة', 's1', (2000.0, 'g', 'كجم', 'وزن')),
    (13, 1, 'طقم ملاية مطرزة ٤ قطع', 'ألوان - ملاية مقاس ٢٤٠ سم × ٢٣٠ سم + ٢ خدادية مقاس ٦٠ سم × ٧٥ سم + مخدة مقاس ٤٥ سم × ١٥٠ سم',
     309, 478, 'منزل وأجهزة', 's1', (4.0, 'pcs', 'قطعة', 'عدد')),
    (14, 1, 'بطانية فرو ألوان سادة / مقلم SARATOGA', 'مقاس ٢١٠ سم × ٢٤٠ سم - بوزن ١٥٠٠ جرام تقريبًا',
     299, 449, 'منزل وأجهزة', 's1', (1500.0, 'g', 'كجم', 'وزن')),
    (15, 1, 'طقم ملاية مايكروفايبر ٤ قطع', 'ملاية ٢٤٠ سم × ٢٢٠ سم + مخدة ٤٥ سم × ١٦٠ سم + ٢ خدادية ٦٠ سم × ٨٠ سم',
     209, 322, 'منزل وأجهزة', 's1', (4.0, 'pcs', 'قطعة', 'عدد')),
    (16, 1, 'دفاية قطيفة سادة', 'ألوان - مقاس ٢١٠ سم × ٢١٠ سم - قطعة واحدة', 179, 277, 'منزل وأجهزة', 's1', None),
    (17, 1, 'طقم ملاية ٣ قطع', 'ملاية مقاس ٢٤٠ سم × ١٧٠ سم + مخدة مقاس ٤٠ سم × ١٢٠ سم + خدادية مقاس ٥٠ سم × ٧٠ سم',
     129, 229, 'منزل وأجهزة', 's1', (3.0, 'pcs', 'قطعة', 'عدد')),
    (19, 1, 'طقم جرانيت ٩ قطع TRUEVAL دايموند برو', '٤ حلل مقاس ١٦-١٨-٢٠-٢٤ سم + مقلاة ٢٠ سم - يد ستانلس',
     1999, 3435, 'منزل وأجهزة', 's2', (9.0, 'pcs', 'قطعة', 'عدد')),
    (20, 1, 'Subwoofer Goldey GX-605 6Inch 2Pc', '٢ قطعة', 1099, 1317, 'إلكترونيات', 's2', None),
    (30, 1, 'طقم أدوات مائدة ٨٧ قطعة', 'شنطة جلد', 849, 1483, 'منزل وأجهزة', 's2', (87.0, 'pcs', 'قطعة', 'عدد')),
    (31, 1, 'Infinix Smart watch XW4L', '', 999, 1399, 'إلكترونيات', 's2', None),
    (32, 1, 'سكوتر حلزوني معدني ٣ عجلات بمساعدين', 'أشكال و ألوان - قطعة واحدة', 769, 1198, 'حاجات الأطفال', 's2', None),
    (35, 1, 'تكييف ٣ حصان Carrier أوبتيماكس بارد / ساخن', '٣ حصان - بضمان الوكيل', 46999, 51699, 'منزل وأجهزة', 's3', None),
    (40, 1, 'مرتبة سرير روز جولد German', 'مقاس ١٦٠ سم × ١٩٥ سم - ارتفاع ٣٠ سم', 5999, 9025, 'منزل وأجهزة', 's3', None),
]

# كارت واحد كبير في كل صفحة: من تحت الهيدر لحد فوق باند السعر
BOX = (6.0, 14.0, 88.0, 60.0)


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, idx, name, size, price, old, cat, sec, unit in CARDS:
        row = {
            'id': 'raneen-fsh1-p%02d-%02d' % (page, idx),
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old),
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT[sec],
            'endType': 'date',
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': unit[0] if unit else None,
            'sizeUnit': unit[1] if unit else '',
            'unitBasis': unit[2] if unit else '',
            'unitType': unit[3] if unit else '',
            'unitPrice': (round(price * 1000.0 / unit[0], 2) if unit and unit[1] in ('g', 'ml')
                          else (round(price / unit[0], 2) if unit else None)),
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': list(BOX),
            'srcWeb': SRC_WEB,
            'printedDiscount': None,
            'printedSavings': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': None,
            'branchNote': BRANCH,
            'productKey': pkey(name, size),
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
            print(r['id'], r['name'], r['price'], r['unitPrice'])
