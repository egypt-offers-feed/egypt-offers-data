#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — Top Deals on Textiles, Clothing & Footwear (٢٦ صفحة، آخر يوم ٢٧ ديسمبر ٢٠٢٦).

الصفحات كلها كارت منتج واحد (أو صفحة عرض ترويجي مش منتج). كل صف مقروء من صورة الصفحة.
الصفحات الترويجية (٦، ٧ …) مش منتجات ومش بتتحول لصفوف — بتتسجل في PROMO.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'raneen/top-deals-on-textiles-clothing-footwear'
DIR = 'magazines/raneen/top-deals-on-textiles-clothing-footwear'
SRC = 'https://www.wowdeals.me/eg/raneen/catalogs/top-deals-on-textiles-clothing-footwear'
STORE = 'رنين'
START = '2026-12-27'
END = '2026-12-27'
DATE_TEXT = 'عرض يوم ٢٧ ديسمبر ٢٠٢٦'

# صفحات عرض ترويجي (مش منتجات)
PROMO = {
    6: 'اشتري بقيمة 5000 جنيه من المفروشات والستائر والملابس واحصل على قسيمة مشتريات بقيمة 1250 جنيه',
    20: 'قسيمة مشتريات 300 جنيه هدية على فاتورتك بـ 699 جنيه من الملابس والأحذية - ساري حتى 31 ديسمبر',
    7: 'قسيمة مشتريات هدية: 1000 جنيه مع شراء من المارات 5000–9999، و2500 جنيه مع شراء 10000 وأكثر',
}

# (page, name, size, price, old, category)
CARDS = [
    (2,  'مرتبة سرير سامبا', 'مقاس ١٢٠ × ١٩٥ سم - ارتفاع ٢٣ سم', 3499.0, 3990.0, 'منزل وأجهزة'),
    (3,  'خدادية فايبر سوفت', 'مقاس ٥٠ × ٧٠ سم - وزن ١١٠٠ جرام تقريبًا', 99.0, 167.0, 'منزل وأجهزة'),
    (4,  'ستارة قطيفة سادة مقلم حلقات', 'مقاس ١٣٥ × ٢٥٠ سم', 149.0, 282.0, 'منزل وأجهزة'),
    (5,  'سويت شيرت أطفال شرايط ليكرا', 'ألوان - مقاسات ٤ : ١٢', 59.0, 149.0, 'ملابس'),
    (8,  'مرتبة انجلندر فيكتوريا', 'مقاس ١٢٠ × ١٩٥ سم - ارتفاع ٢٥ سم', 8299.0, 9935.0, 'منزل وأجهزة'),
    (9,  'مرتبة سرير فرست ريبوند German', 'مقاس ١٦٠ × ١٩٥ سم - ارتفاع ٢٦ سم', 6999.0, 10730.0, 'منزل وأجهزة'),
    (10, 'مرتبة تطريفية فايبر قماش', 'مقاس ١٦٠ × ١٩٥ سم - ارتفاع ٨ سم - وزن ٤ كيلو تقريبًا - ألوان', 799.0, 1218.0, 'منزل وأجهزة'),
    (11, 'مخدة فايبر فوربد', 'مقاس ١٦٠ × ٤٥ سم', 549.0, 733.0, 'منزل وأجهزة'),
    (12, 'مخده فايبر', 'مقاس ٤٥ × ١٢٠ سم', 399.0, 543.0, 'منزل وأجهزة'),
    (13, 'خدادية طيبة المأمون', 'مقاس ٥٠ × ٧٠ سم - وزن ١٠٠٠ جرام تقريبًا', 299.0, 367.0, 'منزل وأجهزة'),
    (14, 'خدادية فايبر كومفي فوربد', 'مقاس ٥٠ × ٧٠ سم - وزن ١١٠٠ جرام تقريبًا', 299.0, 377.0, 'منزل وأجهزة'),
    (15, 'مخدة فايبر BED & BED', 'مقاس ٤٥ × ١٠٠ سم', 259.0, 342.0, 'منزل وأجهزة'),
    (16, 'خدادية رقبة فايبر قماش', 'قطيفة سادة / رسومات و ألوان - وزن ٢٠٠ جرام تقريبًا', 79.0, 107.0, 'منزل وأجهزة'),
    (17, 'ستارة بلكونة دبل مقلم', '16 حلقة - مقاس ٢٦٠ × ٢٤٠ سم - ألوان', 239.0, 488.0, 'منزل وأجهزة'),
    (18, 'ستارة حمام فستون ووتربروف', 'مقاس ٢٠٠ × ٢٠٠ سم - رسومات و ألوان', 199.0, 342.0, 'منزل وأجهزة'),
    (19, 'ستارة كتان سادة حلقات', 'مقاس ١٣٥ × ٢٥٠ سم', 169.0, 342.0, 'منزل وأجهزة'),
    (21, 'كوتشي رجالي تريكو', 'موديلات مختلفة - ألوان - مقاس ٤١ : ٤٥', 249.0, 499.0, 'ملابس'),
    (22, 'كوتشي رجالي جلد', 'مقاس ٤١ : ٤٥', 249.0, 549.0, 'ملابس'),
    (23, 'بوكسر رجالي ٣ قطع DICE', 'سادة - ليكرا - أشكال و ألوان - مقاس L : 3XL', 299.0, 359.0, 'ملابس'),
    (24, 'باك بوكسر رجالي ٣ قطع جيل', 'أشكال و ألوان مختلفة - مقاس S : 3XL', 259.0, 279.0, 'ملابس'),
    (25, 'شال صوف جاكار', 'ألوان و موديلات - مستطيل', 149.0, 207.0, 'ملابس'),
    (26, 'شال موهير', 'عريض ألوان و أشكال', 149.0, 199.0, 'ملابس'),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, size, price, old, cat in CARDS:
        row = {
            'id': 'raneen-tdt-p%02d' % page,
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
            'sizeValue': None,
            'sizeUnit': None,
            'unitBasis': None,
            'unitType': None,
            'unitPrice': None,
            'packCount': None,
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
        }
        out.append(row)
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
