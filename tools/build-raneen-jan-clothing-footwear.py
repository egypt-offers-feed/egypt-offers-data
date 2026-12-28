#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — January Clothing & Footwear Offers (٤٥ صفحة، حتى ٣٠ ديسمبر ٢٠٢٦)."""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'raneen/january-clothing-footwear-offers'
DIR = 'magazines/raneen/january-clothing-footwear-offers'
SRC = 'https://www.wowdeals.me/eg/raneen/catalogs/january-clothing-footwear-offers'
STORE = 'رنين'
START = '2026-12-29'
END = '2026-12-30'
DATE_TEXT = 'عروض يناير على الملابس والأحذية — حتى ٣٠ ديسمبر ٢٠٢٦ (رنين)'
CAT = 'ملابس'
BOX = [1.0, 10.0, 98.0, 85.0]

PROMO = {
    1: 'غلاف: هتشتري الجديد بسعر أقل — خصومات على الملابس والأحذية + كاش باك وتقسيط تريل زيرو 0000',
    2: 'خصم ١٠٪ على منتجات شركة دالس (DICE collection)',
    6: 'قسيمة مشتريات هدية ٣٠٠ جنيه على فاتورتك بـ٦٩٩ جنيه من الملابس والأحذية — ساري حتى ٣١ ديسمبر',
    7: 'خصم ٢٠٪ على منتجات شركة زيتون',
    8: 'خصم ٢٠٪ على منتجات شركة انفطون',
    9: 'خصم ٢٠٪ على قسم الطرح الحريمي وشنط الخروج الحريمي',
    10: 'خصم ١٠٪ على منتجات شركة جيل',
    11: 'خصم ١٠٪ على منتجات شركة قطنويل',
}

# (page, name, size, price, old, packCount)
CARDS = [
    (3,  'طقم دفاية حريمي COTTONIL', 'وبرة داخلية - مقاس L : 3XL', 399.0, 495.0, None),
    (4,  'سليبر حريمي', 'ألوان - مقاس 37 : 40', 99.0, 149.0, None),
    (5,  'سليبر رجالي', 'موديل ايفا وش - ألوان - مقاس 42 : 48', 99.0, 149.0, None),
    (12, 'طقم دفاية رجالي COTTONIL', 'وبرة داخلية - مقاس 4 : 7', 499.0, 615.0, None),
    (13, 'قميص رجالي سادة', 'جبردين - ألوان - مقاس S : 2XL', 449.0, 599.0, None),
    (14, 'بنطلون جينز رجالي', 'مقاس 32 : 42', 399.0, 499.0, None),
    (15, 'هودي بيزك أطفال', 'مقاس 4 إلى 10 - ألوان', 349.0, 499.0, None),
    (16, 'طقم دفاية أطفال COTTONIL', 'وبرة داخلية - مقاس 7 : 16', 299.0, 350.0, None),
    (17, 'بنطلون بيزك أطفال', 'قطن باسك - مقاس 4 : 10 - ألوان', 299.0, 449.0, None),
    (18, 'بنطلون رجالي سوفت', 'ألوان - مقاس M : 3XL', 249.0, 449.0, None),
    (19, '2 حمالة رجالي قطن', 'ألوان مختلفة - مقاس 4 : 7', 229.0, 258.0, 2),
    (20, '3 بوكسر رجالي', 'أشكال و ألوان مختلفة - مقاس 4 : 7 - M : 3XL', 229.0, 297.0, 3),
    (21, 'شال موهير', 'عريض ألوان و أشكال', 149.0, 199.0, None),
    (22, 'بدي حريمي بكم 365', 'قطن × ليكرا - ألوان - مقاس M : 4XL', 99.0, 119.0, None),
    (23, 'بنطلون حريمي 365', 'قطن × ليكرا - ألوان - مقاس M : 4XL', 99.0, 129.0, None),
    (24, 'طقم اندر حريمي 2 قطعة 365', 'ليكرا ديربي ألوان - مقاس 3XL : M', 99.0, 129.0, 2),
    (25, 'شورت حريمي 365', 'قطن × ليكرا - مقاسات مختلفة', 79.0, 99.0, None),
    (26, 'طرحة حريمي جيل', 'سادة - ألوان مختلفة - مقاس 50×175 سم - قطعة واحدة', 59.0, 79.0, 1),
    (27, 'صابوة أولادي SHUTA', 'إيفا - موديل تشوتا - مقاس 32 : 35', 199.0, 299.0, None),
    (28, 'سليبر رجالي', 'مقاس 41 : 45', 129.0, 249.0, None),
    (29, 'صابوة حريمي KERO', 'أشكال و ألوان - مقاس 37 : 41', 129.0, 199.0, None),
    (30, 'سليبر حريمي', 'ألوان - مقاس 37 : 41', 129.0, 199.0, None),
    (31, 'سليبر رجالي', 'ألوان - مقاس 42 : 45', 129.0, 199.0, None),
    (32, 'صابوة حريمي', 'إيفا - ألوان - مقاس 37 : 40', 129.0, 199.0, None),
    (33, 'صابوة حريمي', 'إيفا - ألوان - مقاس 37 : 40', 129.0, 199.0, None),
    (34, 'سليبر حريمي', 'ألوان مقاس 37 : 41', 129.0, 179.0, None),
    (35, 'سليبر حريمي KATHY', 'مطاط - مقاس 37 : 40', 129.0, 199.0, None),
    (36, 'حذاء بلارينا حريمي', 'ألوان - مقاس 38 : 41', 129.0, 199.0, None),
    (37, 'صابوة حريمي', 'إيفا - ألوان - مقاس 37 : 40', 129.0, 199.0, None),
    (38, 'سليبر حريمي مطاط', 'ألوان - مقاس 37 : 41', 99.0, 149.0, None),
    (39, 'سليبر رجالي', 'ألوان - مقاس 42 : 45', 99.0, 199.0, None),
    (40, 'صابوة أطفالي', 'إيفا - ألوان - مقاس 27 : 35', 99.0, 149.0, None),
    (41, 'صابوة أطفالي', 'إيفا - موديل لابوبو - مقاس 22 : 30', 99.0, 199.0, None),
    (42, 'سليبر رجالي', 'وش ملون - ألوان - مقاس 41 : 45', 99.0, 179.0, None),
    (43, 'صابوة رجالي', 'ألوان مقاس 42 : 45', 99.0, 199.0, None),
    (44, 'سليبر حريمي', 'موديلات مختلفة - مقاس 37 : 40', 79.0, 99.0, None),
    (45, 'سليبر بناتي ايفا وش', 'ألوان - مقاس 28 : 36', 79.0, 149.0, None),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, size, price, old, pack in CARDS:
        out.append({
            'id': 'raneen-jcf-p%02d' % page,
            'store': STORE,
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': CAT,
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
            'srcBox': BOX,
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
        data = [r for r in data if not str(r.get('id', '')).startswith('raneen-jcf-')]
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        idx_path = os.path.join(HERE, 'magazines/index.json')
        idx = json.load(open(idx_path, encoding='utf-8'), object_pairs_hook=dict)
        idx[SLUG] = {'dir': DIR, 'pages': 45, 'start': START, 'end': END, 'srcWeb': SRC, 'store': STORE,
                     'title': 'عروض يناير على الملابس والأحذية — حتى ٣٠ ديسمبر ٢٠٢٦'}
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('rows %d' % len(rows))
