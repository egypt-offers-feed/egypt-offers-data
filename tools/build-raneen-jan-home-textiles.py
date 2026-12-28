#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — January Home Textiles, Clothing & Footwear Offers (٢٦ صفحة، ٢٩ ديسمبر ٢٠٢٦).

كل صفحة كارت منتج واحد (أو صفحة عرض ترويجي مش منتج). الصفحات الترويجية في PROMO.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'raneen/january-home-textiles-clothing-footwear-offers'
DIR = 'magazines/raneen/january-home-textiles-clothing-footwear-offers'
SRC = 'https://www.wowdeals.me/eg/raneen/catalogs/january-home-textiles-clothing-footwear-offers'
STORE = 'رنين'
START = '2026-12-29'
END = '2026-12-29'
DATE_TEXT = 'عرض يوم ٢٩ ديسمبر ٢٠٢٦ (أقوى العروض على المنسوجات والملابس والأحذية — رنين)'

PROMO = {
    1: 'غلاف: عروض يناير عندنا وأكتر — كاش باك وتقسيط تريل زيرو 0000',
    3: 'اشتري أي قطعة من الستائر واحصل على القطعة التانية بخصم ٦٠٪',
    4: 'اشتري أي قطعة من الستائر واحصل على القطعة التانية بخصم ٦٠٪',
    26: 'خصم ٢٥٪ على المراتب والهابيتات (habitat)',
}

# (page, name, size, price, old, category, packCount, note)
CARDS = [
    (2,  'غطاء مرتبة قطن بأستك', 'مقاس ١٢٠ × ١٩٥ سم - ألوان', 199.0, 302.0, 'منزل وأجهزة', None, None),
    (5,  'مرتبة فيسكو بيدك سوست منفصلة ENGLANDER', 'مقاس ١٦٠ × ١٩٥ سم - ارتفاع ٢٧ سم', 16099.0, 19050.0, 'منزل وأجهزة', None, 'شحن مجاني — التوصيل ضمن النطاق الجغرافي للفرع'),
    (6,  'مرتبة انجلندر فيكتوريا', 'مقاس ١٢٠ × ١٩٥ سم - ارتفاع ٢٥ سم', 8399.0, 9935.0, 'منزل وأجهزة', None, 'شحن مجاني — التوصيل ضمن النطاق الجغرافي للفرع'),
    (7,  'مرتبة سرير فرست ريبوند German', 'مقاس ١٦٠ × ١٩٥ سم - ارتفاع ٢٦ سم', 7099.0, 10730.0, 'منزل وأجهزة', None, 'شحن مجاني — التوصيل ضمن النطاق الجغرافي للفرع'),
    (8,  'مرتبة سرير سامبا', 'مقاس ١٢٠ × ١٩٥ سم - ارتفاع ٢٣ سم', 3599.0, 3990.0, 'منزل وأجهزة', None, 'شحن مجاني — التوصيل ضمن النطاق الجغرافي للفرع'),
    (9,  'مرتبة تطريز فايبر قماش', 'مقاس ١٦٠ × ١٩٥ سم - ارتفاع ٨ سم - وزن ٤ كيلو تقريبًا - ألوان - سادة', 799.0, 1218.0, 'منزل وأجهزة', None, None),
    (10, 'مرتبة تطريز فايبر قماش', 'مقاس ١٢٠ × ١٩٥ سم - ارتفاع ٨ سم - وزن ٣ كيلو تقريبًا - ألوان - سادة', 549.0, 968.0, 'منزل وأجهزة', None, None),
    (11, 'مخدة فايبر فوربد', 'مقاس ١٦٠ × ٤٥ سم', 549.0, 733.0, 'منزل وأجهزة', None, None),
    (12, 'خدادية فايبر كومفي', 'مقاس ٥٠ × ٧٠ سم - وزن ١١٠٠ جرام تقريبًا', 299.0, 377.0, 'منزل وأجهزة', None, None),
    (13, 'خدادية طيبة المأمون', 'مقاس ٥٠ × ٧٠ سم', 299.0, 367.0, 'منزل وأجهزة', None, None),
    (14, 'مخدة فايبر BED & BED', 'مقاس ٤٥ × ١٠٠ سم', 259.0, 342.0, 'منزل وأجهزة', None, None),
    (15, 'خدادية فايبر سوفت', 'مقاس ٥٠ × ٧٠ سم - وزن ١١٠٠ جرام تقريبًا', 99.0, 167.0, 'منزل وأجهزة', None, None),
    (16, '٣ بوكسر رجالي قطن JIL', 'ألوان - مقاسات M : 3XL', 259.0, 279.0, 'ملابس', 3, 'العبوة ٣ قطع'),
    (17, '2 سويت شيرت أطفالي', 'مقاسات ٤ : ١٢', 99.0, 298.0, 'ملابس', 2, 'العبوة قطعتين'),
    (18, '2 سويت شيرت أطفالي', 'مقاسات ٤ : ١٢', 99.0, 298.0, 'ملابس', 2, 'العبوة قطعتين'),
    (19, '2 سويت شيرت أطفالي', 'مقاسات ٤ : ١٢', 99.0, 298.0, 'ملابس', 2, 'العبوة قطعتين'),
    (20, 'بوكسر رجالي ٣ قطع DICE', 'سادة - ليكرا - أشكال و ألوان - مقاس L : 3XL', 299.0, 359.0, 'ملابس', 3, 'العبوة ٣ قطع'),
    (21, 'حذاء جلد رجالي', 'ألوان - نعل بروتان - مقاس ٤١ : ٤٦', 349.0, 599.0, 'ملابس', None, None),
    (22, 'كوتشي دريمي', 'ألوان و موديلات مختلفة - مقاس ٣٧ : ٤١', 199.0, 499.0, 'ملابس', None, None),
    (23, 'كوتشي دريمي', 'ألوان - موديلات مختلفة - مقاس ٣٧ : ٤١', 199.0, 399.0, 'ملابس', None, None),
    (24, 'كوتشي دريمي', 'ربط - جلد - ألوان - موديلات مختلفة - مقاس ٣٧ : ٤١', 199.0, 399.0, 'ملابس', None, None),
    (25, 'كوتشي دريمي جلد', 'ربط - ألوان - مقاس ٣٧ : ٤١', 199.0, 399.0, 'ملابس', None, None),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, size, price, old, cat, pack, note in CARDS:
        row = {
            'id': 'raneen-jht-p%02d' % page,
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
            'packCount': pack,
            'srcPage': '%s/p%02d' % (SLUG, page),
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'pageNo': page,
            'srcBox': [1.0, 12.0, 98.0, 84.0],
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
        data = [r for r in data if not str(r.get('id', '')).startswith('raneen-jht-')]
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        idx_path = os.path.join(HERE, 'magazines/index.json')
        with open(idx_path, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=dict)
        idx[SLUG] = {'dir': DIR, 'pages': 26, 'start': START, 'end': END, 'srcWeb': SRC, 'store': STORE}
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        for r in rows:
            print(r['id'], r['name'], '|', r['size'], '|', r['price'], '/', r['oldPrice'])
        print('rows %d' % len(rows))
