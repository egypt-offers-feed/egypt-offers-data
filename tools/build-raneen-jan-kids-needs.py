#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — January Kids Toys & Needs Offers (٤٤ صفحة، حتى ٣٠ ديسمبر ٢٠٢٦)."""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'raneen/january-kids-toys-needs-offers'
DIR = 'magazines/raneen/january-kids-toys-needs-offers'
SRC = 'https://www.wowdeals.me/eg/raneen/catalogs/january-kids-toys-needs-offers'
STORE = 'رنين'
START = '2026-12-29'
END = '2026-12-30'
DATE_TEXT = 'عروض يناير على احتياجات الأطفال — حتى ٣٠ ديسمبر ٢٠٢٦ (رنين)'
CAT = 'عروض متنوعة'

PROMO = {1: 'غلاف: كل احتياجات طفلك بأسعار مميزة — كاش باك وتقسيط تريل زيرو'}

SINGLE = [1.0, 10.0, 98.0, 85.0]
L = [1.0, 74.0, 48.0, 23.0]
R = [51.0, 74.0, 48.0, 23.0]
C3 = [[1.0, 72.0, 32.0, 25.0], [34.0, 72.0, 32.0, 25.0], [66.0, 72.0, 33.0, 25.0]]

# (page, suffix, name, size, price, old, packCount, srcBox)
CARDS = [
    (2, '', 'لعبة عروسة فاشون', 'مفصّلات ٢٩ سم تغني ٦ أغاني مختلفة', 169.0, 285.0, None, SINGLE),
    (3, '', 'سيارة شحن TREX Rider', 'تحكم ريموت USB - ضوء هزاز بالستيك - بطارية', 2499.0, 3399.0, None, SINGLE),
    (4, '', 'لعبة سكويشي شكل قالب زبدة', 'حشو فازلين ٢١٠ جم - سيليكون', 125.0, 206.0, None, SINGLE),
    (5, '', 'لعبة شطرنج عائلية مغناطيسية', 'من ٢-٤ لاعبين - بلاستيك × معدن', 99.0, 307.0, None, SINGLE),
    (6, '', 'مشاية أطفال مودرن', '١×٣ مستويات - ٤ عجلات بلاستيك - ألوان - صوت - علية', 1399.0, 3069.0, None, SINGLE),
    (7, '', 'قاعدة بوتي أطفال بالسلم', 'قاعدة حمام بلاستيك ٢ يد مزدوج - أشكال و ألوان', 339.0, 568.0, None, SINGLE),
    (8, '', 'موتوسيكل شحن 6 فولت كهرباء MOTO RIDER', 'بالستيك ألوان M666-1 - علبة - قطعة واحدة', 4299.0, 6290.0, 1, SINGLE),
    (9, '', 'عجلة بناتي معدن مقاس 20', 'كرسي خلفي و ست أمامي - فرامل أمامي و خلفي', 3299.0, 4520.0, None, SINGLE),
    (10, '', 'عجلة معدن مقاس 16 سم', 'سبت أمامي معدن - كرسي خلفي مبطن - أشكال و ألوان مختلفة', 3399.0, 3999.0, None, SINGLE),
    (11, '', 'سيارة شحن Star Rider صوت و ضوء بلوتوث', 'بالستيك ألوان - بطارية - قطعة واحدة', 1999.0, 3260.0, 1, SINGLE),
    (12, '', 'عجلة تريو تايك بلاستيك', 'صوت و ضوء', 999.0, 1519.0, None, SINGLE),
    (13, '', 'زحافة Star Rider', 'صوت - بالستيك - ألوان', 949.0, 1452.0, None, SINGLE),
    (14, '', 'عجلة Balance', 'بالستيك موسيقية', 749.0, 1167.0, None, SINGLE),
    (15, '', 'سكوتر حلزوني معدن', '٣ عجلات بمساعدين - أشكال و ألوان - قطعة واحدة', 699.0, 1198.0, 1, SINGLE),
    (16, '', 'لعبة عربية زحافة faster', 'موسيقى - بالستيك بيور - أشكال و ألوان', 599.0, 1018.0, None, SINGLE),
    (17, '', 'لعبة عربية زحافة Buggy', 'موسيقى - مضيئة - بالستيك بيور', 399.0, 593.0, None, SINGLE),
    (18, '', 'لعبة زحليقة كبيرة', '٤ درجات - بالستيك - أشكال و ألوان', 699.0, 1107.0, None, SINGLE),
    (19, '', 'لعبة مرجيحة بالستيك', 'أشكال و ألوان', 319.0, 543.0, None, SINGLE),
    (20, '', 'لعبة 2 شخصية أفنجرز', 'بروجيكتور', 289.0, 397.0, None, SINGLE),
    (21, '', 'لعبة حصان هزاز', 'لوكس كبير - بالستيك - ألوان', 269.0, 443.0, None, SINGLE),
    (22, '', 'لعبة عروسة فاشون', 'مفصّلات بالستيك - ٥٧ سم', 249.0, 382.0, None, SINGLE),
    (23, '', 'لعبة عروسة بيبي 4 قطع', 'عروسة + بزونة + علبة مناديل + بوتي - بالستيك - أشكال و ألوان', 239.0, 335.0, 4, SINGLE),
    (24, '', 'لعبة حصان بطوط هزاز بالستيك', 'ألوان - بيد - أشكال - قطعة واحدة', 199.0, 332.0, 1, SINGLE),
    (25, '', 'مسدس أوتوماتيك بابلز', 'كثيف - مضيء - بالستيك - ألوان', 199.0, 261.0, None, SINGLE),
    (26, '', 'لعبة موسيقى باللمس', 'أشكال فواكه - قطن سوفت - ألوان - قطعة واحدة', 199.0, 347.0, 1, SINGLE),
    (27, '', 'كرسي أطفال بالستيك', 'راتان - بمسند و ظهر - ألوان مختلفة - مقاس ٣٨ × ٣٢ × ٥١ سم', 199.0, 332.0, None, SINGLE),
    (28, '', 'مسدس فقاعات صوت وضوء', 'بانوراما - ألوان - بطارية - ١ زجاجة بابلز', 189.0, 297.0, None, SINGLE),
    (29, '', 'بانيو استحمام أطفالي', 'بالستيك - ألوان و أشكال - مقاس ٨٠×٤٥ - ارتفاع ٢٠ سم - قطعة واحدة', 179.0, 312.0, 1, SINGLE),
    (30, '', 'قاعدة بوتي للأطفال', 'بيد بالستيك - درج - أشكال و ألوان', 169.0, 277.0, None, SINGLE),
    (31, '', 'لعبة مثلثات الأساتيك الهندسية', '٢-٤ لاعب - بالستيك - أشكال و ألوان', 149.0, 232.0, None, SINGLE),
    (32, '', 'لعبة أدوات مطبخ 14 قطعة', 'مسطح - ٢ قطعة سوفت بالغطاء - ٢ قطعة طهي - ٣ قطع أدوات مائدة + ٦ قطع أشكال مختلفة', 145.0, 232.0, 14, SINGLE),
    (33, '', 'لعبة أدوات دكتور 11 قطعة', 'بالستيك - أشكال و ألوان (سماعة + نظارة + مقص + ٨ قطع أشكال مختلفة)', 139.0, 232.0, 11, SINGLE),
    (34, '', 'لعبة ساعة رقمية برجيكتور', 'شخصيات مختلفة - قطعة واحدة', 129.0, 207.0, 1, SINGLE),
    (35, '', 'جردل مكعبات تركيب بالستيك', 'مقطار + مجموعة مكعبات - أشكال و ألوان - وزن ٤٥٠ إلى ٥٠٠ جرام تقريبا', 129.0, 197.0, None, SINGLE),
    (36, '', 'لعبة ترتيب بوب إت جلد', 'لتنمية المهارات - صوت وضوء - ألوان - قطعة واحدة', 120.0, 221.0, 1, SINGLE),
    (37, '', 'جهاز كروت تعليم', 'مكبر صوت إنجليزي و عربي - شاحن - بالستيك - ألوان', 99.0, 312.0, None, SINGLE),
    (38, '', 'كرسي بلاستيك', 'أطفال - سمايل - ألوان', 99.0, 177.0, None, SINGLE),
    (39, '', 'مكعبات كبيرة جامبو', 'وزن ٣٠٠ إلى ٣٥٠ جرام تقريبا بقطار بيور لتكوين أشكال - ألوان', 85.0, 142.0, None, SINGLE),
    (40, '', 'لعبة سكويشي شكل بطاطس', 'بوجه ضاحك - ٥١ جم - سيليكون', 79.0, 141.0, None, SINGLE),
    (41, '', 'لعبة مسدس بابلز', 'هاللو كيتي - صابون', 65.0, 107.0, None, SINGLE),
    (42, '', 'لعبة بطة سيليكون ضغط', 'مقاس ١٥ سم - أشكال و ألوان مختلفة', 59.0, 90.0, None, SINGLE),
    (43, '', 'لعبة عروسة عظم مفصّلات', 'فستان سواريه - بالستيك - أشكال و ألوان', 55.0, 95.0, None, SINGLE),
    (44, '', 'لعبة جيم مياه', 'شكل شخصيات - بالستيك - ألوان', 55.0, 85.0, None, SINGLE),
]


SIZEVAL = {35: (450.0, 'جم'), 39: (300.0, 'جم')}


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, suf, name, size, price, old, pack, box in CARDS:
        row = {
            'id': 'raneen-ktnj-p%02d%s' % (page, suf),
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
            'sizeValue': SIZEVAL.get(page, (None, None))[0],
            'sizeUnit': SIZEVAL.get(page, (None, None))[1],
            'unitBasis': None,
            'unitType': None,
            'unitPrice': None,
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
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        data = [r for r in data if not str(r.get('id', '')).startswith('raneen-ktnj-')]
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        idx_path = os.path.join(HERE, 'magazines/index.json')
        idx = json.load(open(idx_path, encoding='utf-8'), object_pairs_hook=dict)
        idx[SLUG] = {'dir': DIR, 'pages': 44, 'start': START, 'end': END, 'srcWeb': SRC, 'store': STORE,
                     'title': 'عروض يناير على احتياجات الأطفال — حتى ٣٠ ديسمبر ٢٠٢٦'}
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('rows %d' % len(rows))
