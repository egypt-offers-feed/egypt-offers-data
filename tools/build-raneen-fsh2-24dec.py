#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: «flash-sale-hourly-deals-2» — عرض الساعة، الخميس ٢٤ ديسمبر ٢٠٢٦، ٤٤ صفحة.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/flash-sale-hourly-deals-2

الكتالوج مقسوم على ٣ مواعيد مطبوعة على هيدر كل صفحة (كلها «الخميس 24/12»):
  ص٢-ص١٦  «عرض الساعة من ٣ - ٤ مساءً»   (ص٨ فاصل مطبوع بنفس النافذة)
  ص١٧ فاصل «من ٦ - ٧ مساءً»، ص١٨-ص٣٢ «من ٦ - ٧ مساءً»
  ص٣٣ فاصل «من ٩ - ١٠ مساءً»، ص٣٤-ص٤٤ «من ٩ - ١٠ مساءً»

صفحات كتير نسبة خصم أو «التانية بـ/مجانًا» من غير سعر مفرد → مفيش صف ليها.
كارت واحد كبير في كل صفحة فيها سعر (الصور فوق، الاسم والمقاس تحت يمين، السعر في
مستطيل أحمر تحت شمال) — والفحص الآلي للمستطيلات الحمراء أكد نفس الـ١٩ صفحة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
SLUG = 'raneen/flash-sale-hourly-deals-2'
DIR = 'magazines/' + SLUG
START = END = '2026-12-24'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/flash-sale-hourly-deals-2'
BRANCH = 'جميع الفروع'
DAY = 'الخميس ٢٤ ديسمبر ٢٠٢٦'

SEC = {
    's1': ('عرض الساعة ٣ - ٤ مساءً', '15:00', '16:00'),
    's2': ('عرض الساعة ٦ - ٧ مساءً', '18:00', '19:00'),
    's3': ('عرض الساعة ٩ - ١٠ مساءً', '21:00', '22:00'),
}

# (page, name, size, price, old, category, section, unit)
# unit = (sizeValue, sizeUnit, unitBasis, unitType) أو None
CARDS = [
    (2, 'طقم توابل بورسلين ٦ قطع', 'مقاس ٣٥٠ مللي - ألوان علي ستاند خشب', 499, 718, 'منزل وأجهزة', 's1', (6.0, 'pcs', 'قطعة', 'عدد')),
    (3, 'كنكة قهوة بلاستيك CEAN POWER', '٦٠٠ وات', 115, 179, 'منزل وأجهزة', 's1', None),
    (4, 'لحاف فايبر قطعة واحدة', 'مقاس ٢٣٠×٢٠٠ سم - ٢ كيلو تقريبًا', 329, 529, 'منزل وأجهزة', 's1', (2000.0, 'g', 'كجم', 'وزن')),
    (11, 'بطانية مورانو كلاود طبقتين', 'حفر ورسومات - ألوان - مقاس ٢٢٠×٢٤٠ سم - وزن ٧ كيلو تقريبًا', 1699, 2320, 'منزل وأجهزة', 's1', None),
    (12, 'بطانية فرو ألوان سادة / مقلم SARATOGA', 'مقاس ٢١٠×٢٤٠ سم - بوزن ١٥٠٠ جرام تقريبًا', 299, 449, 'منزل وأجهزة', 's1', (1500.0, 'g', 'كجم', 'وزن')),
    (13, 'طقم ملاية مايكروفايبر ٤ قطع', 'رسومات وألوان - ملاية مقاس ٢٢٠×٢٤٠ سم + مخدة مقاس ٤٥×١٦٠ سم + ٢ خدادية مقاس ٦٠×٨٠ سم', 209, 322, 'منزل وأجهزة', 's1', (4.0, 'pcs', 'قطعة', 'عدد')),
    (14, 'دفاية قطيفة سادة', 'ألوان - مقاس ٢١٠×٢١٠ سم - قطعة واحدة', 179, 277, 'منزل وأجهزة', 's1', None),
    (15, 'طقم ملاية ٤ قطع', 'ملاية مقاس ٢٣٥×٢١٥ سم + مخدة مقاس ٤٥×١٥٠ سم + ٢ خدادية مقاس ٥٠×٧٠ سم', 179, 279, 'منزل وأجهزة', 's1', (4.0, 'pcs', 'قطعة', 'عدد')),
    (16, 'طقم ملاية ٣ قطع', 'ملاية مقاس ١٧٠×٢٤٠ سم + مخدة مقاس ٤٠×١٢٠ سم + خدادية مقاس ٥٠×٧٠ سم', 129, 229, 'منزل وأجهزة', 's1', (3.0, 'pcs', 'قطعة', 'عدد')),
    (18, 'طقم زجاج تركي ٣٠ قطعة', '٦ كأس شمعة + ٦ كأس عصير + ٦ شوب + ٦ إستكانة + ٦ طبق إستكانة - مذهب', 1199, 1990, 'منزل وأجهزة', 's2', (30.0, 'pcs', 'قطعة', 'عدد')),
    (19, 'TIGER radio fm/am', 'rx-606ac-rx-607ac-rx608acw', 449, 558, 'إلكترونيات', 's2', None),
    (21, 'Itel A200 Plus', '3GB / 128GB', 6999, 8299, 'إلكترونيات', 's2', None),
    (25, 'مرتبة جولد هايباتات habitat', 'متصلة - مقاس ١٢٠×١٩٥ سم - ارتفاع ٢٣ سم', 4599, 5470, 'منزل وأجهزة', 's2', None),
    (30, 'معطر ملابس جل', '٣٠ كبسولة', 39, 75, 'منظفات', 's2', (30.0, 'pcs', 'قطعة', 'عدد')),
    (31, 'Subwoofer GAMMA TECH GT-8010', '', 499, 707, 'إلكترونيات', 's2', None),
    (32, 'سكوتر جامبو معدني بفرامل قدم', 'مسند جانبي - أشكال ألوان مختلفة - قطعة واحدة', 1299, 1919, 'حاجات الأطفال', 's2', None),
    (35, 'تكييف ١.٢٥ حصان FRESH', 'بارد - تربو بدون بلازما - بضمان الوكيل', 16799, 19049, 'منزل وأجهزة', 's3', None),
    (37, '٣ بوكسر رجالي COTTONIL', 'أشكال وألوان مختلفة - مقاسات ٤:٧ - M : 3XL', 209, 297, 'ملابس', 's3', (3.0, 'pcs', 'قطعة', 'عدد')),
    (40, 'مرتبة انجلندر كلاسيك ENGLANDER', 'متصلة - مقاس ١٢٠×١٩٥ سم - ارتفاع ٢٤ سم', 5099, 5765, 'منزل وأجهزة', 's3', None),
]

BOX = (5.0, 12.0, 90.0, 84.0)


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, size, price, old, cat, sec, unit in CARDS:
        win, st, en = SEC[sec]
        row = {
            'id': 'raneen-fsh2-p%02d-01' % page,
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old),
            'startDate': START,
            'endDate': END,
            'dateText': win + ' — ' + DAY,
            'endType': 'datetime',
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
            'startTime': st,
            'endTime': en,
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
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['unitPrice'], r['dateText'])
