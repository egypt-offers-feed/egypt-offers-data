#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: «flash-sale-hourly-deals-3» — عرض الساعة، الجمعة ٢٥ ديسمبر ٢٠٢٦، ٤٥ صفحة.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/flash-sale-hourly-deals-3

الكتالوج مقسوم على ٣ نوافذ مطبوعة على هيدر كل صفحة:
  ص١ فاصل، ص٢-ص١٣   «عرض الساعة من ٣ - ٤ مساءً»
  ص١٤ فاصل، ص١٥-ص٣٠ «عرض الساعة من ٦ - ٧ مساءً»
  ص٣١ فاصل، ص٣٢-ص٤٥ «عرض الساعة من ٩ - ١٠ مساءً»
وكلها «الجمعة ٢٥ / ١٢».

معظم الصفحات نسبة خصم أو «التانية بـ…» أو BUY 2 GET 1 (٢٩ صفحة) → مفيش صف ليها.
١٣ صفحة فيها كارت منتج بسعر مفرد. الفوتر المطبوع: «تطبق الشروط والأحكام».
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
SLUG = 'raneen/flash-sale-hourly-deals-3'
DIR = 'magazines/' + SLUG
START = END = '2026-12-25'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/flash-sale-hourly-deals-3'
BRANCH = 'جميع الفروع'

WIN = {'s1': 'عرض الساعة ٣ - ٤ مساءً', 's2': 'عرض الساعة ٦ - ٧ مساءً', 's3': 'عرض الساعة ٩ - ١٠ مساءً'}
DATE_TEXT = {k: v + ' — الجمعة ٢٥ ديسمبر ٢٠٢٦' for k, v in WIN.items()}

# (page, name, size, price, old, category, section, unit, sizeNote)
# unit = (sizeValue, sizeUnit, unitBasis, unitType) أو None
CARDS = [
    (2, 'شيلة بورسلين ميكس', 'ستاند ذهبي أندلسي - ألوان', 399, 658, 'منزل وأجهزة', 's1', None, None),
    (4, 'PLATinum Platinum SUB', '6.5 inch - (AH - 620)', 599, 1199, 'إلكترونيات', 's1', None, 'ضمان ٦ شهور'),
    (15, 'طقم أركوبال لومينارك ٢٤ قطعة',
     'مستدير مكس - إماراتي - ٦ طبق أسود حل و ١٤.٦ سم + ٦ طبق أبيض عميق ١٨ سم + ٦ طبق أسود مسطح ٢٥ سم + ٦ بولة أبيض ١٢ سم',
     1099, 1675, 'منزل وأجهزة', 's2', (24.0, 'pcs', 'قطعة', 'عدد'), None),
    (16, 'فلتر تانك ثلاث مراحل باور (Single)', 'ثلاث مراحل باور (Single)', 930, 1089, 'منزل وأجهزة', 's2', None, 'ضمان سنة'),
    (18, 'أورايمو Earbuds Neo ENC OTW-324', 'Up to 40 Hours', 625, 780, 'إلكترونيات', 's2', None, 'ضمان سنة'),
    (22, 'مرتبة سرير إنجلندر فيكتوريا', 'مقاس ١٦٠ سم × ١٩٥ سم - ارتفاع ٢٥ سم', 11399, 13260, 'منزل وأجهزة', 's2', None, None),
    (26, 'طقم طاجن بورجام ٣ قطع', 'مربع ١٩٥٠ مللي - بيضاوي ٣٢٠٠ مللي - مستطيل ٢٧٥٠ مللي', 499, 735, 'منزل وأجهزة', 's2',
     (3.0, 'pcs', 'قطعة', 'عدد'), None),
    (27, 'Gamma Gt-470 Subwoofer', '4Inch - Usb - Bt - Fm - Metal', 555, 767, 'إلكترونيات', 's2', None, 'ضمان ٦ شهور'),
    (30, 'موتوسيكل شحن ٦ فولت كهرباء MOTO RIDER', 'بلاستيك بيور ألوان - علبة - قطعة واحدة', 4349, 6290, 'حاجات الأطفال', 's2', None, None),
    (33, 'تكييف أريتيفاي ١.٥ حصان', 'إنفرتر - بارد - بلازما - بضمان الوكيل', 18999, 24899, 'منزل وأجهزة', 's3', None,
     'ماركة unionaire - تركيب مجاني - ضمان سنتين - توصيل بأقل تكلفة ١٤٩ جنيه - كابل ومدية هدية'),
    (35, '٣ بوكسر رجالي قطونيل وDICE', 'أشكال و ألوان مختلفة - مقاسات ٤:٧ : M - 3XL', 209, 297, 'ملابس', 's3',
     (3.0, 'pcs', 'قطعة', 'عدد'), None),
    (38, 'مرتبة فرست ريبوند German سيلي', 'مقاس ١٢٠ سم × ١٩٥ سم - ارتفاع ٢٦ سم', 5499, 8036, 'منزل وأجهزة', 's3', None, None),
    (43, 'شاشة سينكس ٣٢ بوصة', 'HD - Frameless - Receiver', 4799, 5224, 'إلكترونيات', 's3', None, 'ماركة Syinix - ضمان سنتين'),
]

# كارت واحد كبير في كل صفحة: من تحت الهيدر لحد فوق باند السعر
BOX = (0.5, 13.0, 99.0, 85.0)


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, size, price, old, cat, sec, unit, note in CARDS:
        row = {
            'id': 'raneen-fsh3-p%02d-01' % page,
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
        if note:
            row['sizeNote'] = note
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
            print(r['id'], '|', r['name'], '|', r['price'], '|', r['unitPrice'], '|', r['dateText'][:24])
