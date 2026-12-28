#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: «50 & 100 EGP Home Offers» (50-100-egp-home-offers) — ٤٥ صفحة.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/50-100-egp-home-offers

ص١ غلاف، ص٢–ص٤٥ كارت لكل صفحة (كارت واحد في كل صفحة). الأسماء والأسعار مقروءة
من باند الأسفل في كل صفحة. الكارت المطبوع هو مصدر الحقيقة؛ مفيش أسعار قديمة
مطبوعة ولا نسب خصم → oldPrice و printedDiscount فاضيين.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
DIR = 'magazines/raneen/50-100-egp-home-offers'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/50-100-egp-home-offers'
START = '2026-12-29'
END = '2026-12-30'
DATE_TEXT = 'كل اللي بيتك محتاجه من ٥٠ إلى ١٠٠ جنيه — من ٢٩ إلى ٣٠ ديسمبر ٢٠٢٦'
BOX = [0.5, 13.0, 99.0, 85.0]
M = 'منزل وأجهزة'

# (صفحة, مفتاح الصفحة, الاسم المطبوع, الوصف المطبوع تحت الاسم, السعر, السعر القديم, عدد القطع, ملاحظة توافر)
CARDS = [
    (2,  1, 'طقم زجاجة مياه زجاج ١ لتر', 'بكوب مستدير زجاج ٣٤٠ مللي', 50, None, None, None),
    (3,  1, 'طقم مج زجاج جامبو ٢ قطعة', '٣٧٠ مللي', 50, None, 2, None),
    (4,  1, 'طقم مج شاي زجاج ١٢ قطعة', '(٦ مج ١٩٠ مللي + ٦ طبق)', 100, None, 12, None),
    (5,  1, 'طقم علب ثلاجة ١٤ قطعة', 'بلاستيك - شفاف - غطاء - مربع - مقاسات مختلفة', 100, None, 14, None),
    (6,  1, 'طقم كأس زجاج ٦ قطع', 'أشكال و مقاسات', 100, None, 6, None),
    (7,  1, 'طقم مج زجاج ١٢ قطعة', 'نوفا - ٦ مج شاي ٢٤٠ مللي + ٦ مج قهوة ١٨٠ مللي', 100, None, 12, None),
    (8,  1, 'طقم بولة خشّاف زجاج ٦ قطع', 'سعة ٣٠٠ مللي', 100, None, 6, None),
    (9,  1, 'طقم مج زجاج ٦ قطع', 'سعة ٢٤٠ مللي', 100, None, 6, None),
    (10, 1, 'طقم كاسات زجاج ٦ قطع', '٣٦٥ مللي', 100, None, 6, None),
    (11, 1, 'طقم بولة جيلي زجاج ٦ قطع', '٣٠٠ مللي', 100, None, 6, None),
    (12, 1, 'طقم علب حفظ طعام ٤ قطع', 'بلاستيك شفاف غطاء كليبس - سعة (٣٠٠٠ - ٢٠٠٠ - ١٢٠٠ - ٦٠٠) مللي', 100, None, 4, None),
    (13, 1, 'طقم صواني ٣ قطع', 'بلاستيك مقاس (٥٤ - ٤٤ - ٣٦) سم - ألوان', 100, None, 3, None),
    (14, 1, 'طقم أطباق غويطة بلاستيك', '٤ قطع - ألوان - مربع - مقاسات مختلفة', 100, None, 4, None),
    (15, 1, 'طقم مج زجاج ٦ قطع', 'فريسيا - سعة ٢٨٠ مللي', 100, None, 6, None),
    (16, 1, 'طقم كوب زجاج ٦ قطع', 'تيوليب - سعة ٢٩٥ مللي', 100, None, 6, None),
    (17, 1, 'صينية عشاء ستانلس', 'مقاس ٥٠ سم', 100, None, None, None),
    (18, 1, 'قالب كب كيك تيفلون ١٢ عين', '+ ١٢ قطعة سيليكون', 100, None, None, None),
    (19, 1, 'منخل شكل مج ستانلس', 'يد ستانلس × سيليكون - مقاس ١٠×١٢.٥ سم', 100, None, None, None),
    (20, 1, 'طقم براد تقديم زجاج حراري ٥ قطع', 'براد ١٠٠٠:١٢٥٠ مللي بمصفاة + ٤ فنجان زجاج ١٥٠:١٠٠ مللي', 100, None, 5, None),
    (21, 1, 'مج حراري بشاشة ديجيتال', '٥٠٠ مللي - ستانلس من الداخل - أشكال و ألوان', 100, None, None, None),
    (22, 1, 'زجاجة مياه ستانلس من الداخل', '٥٥٠ مللي - ألوان - غطاء برباط ماسك - قطعة واحدة', 100, None, 1, None),
    (23, 1, 'طقم كوب زجاج ٦ قطع', 'جلالسيا - مقاس ٢٢٠ مللي', 100, None, 6, None),
    (24, 1, 'طقم علب ثلاجة ٥ قطع', 'بلاستيك شفاف - مستدير - غطاء كليبس مقاسات ٣٠٠ مللي + ٦٠٠ مللي + ١٫٢ لتر + ٢٫١ لتر + ٣٫٤ لتر', 100, None, 5, None),
    (25, 1, 'طقم صواني ٣ قطع', 'مستديرة - معدن حفر ليزر - مقاسات', 100, None, 3, None),
    (26, 1, 'طقم صواني فخار ٣ قطع', 'مقاسات', 50, None, 3, None),
    (27, 1, 'طقم برام فخار ٨ قطع', 'مقاس ١٠ سم ارتفاع ٤ سم', 50, None, 8, None),
    (28, 1, '٣ شماعة بناطيل ٥ دور', 'بلاستيك - ألوان', 50, None, 3, None),
    (29, 1, 'بلانشة تقطيع بلاستيك', 'مقاس ٣٥×٢٥ سم', 50, None, None, None),
    (30, 1, '٢ شوب زجاج كولسيام', 'ألوان - سعة ٣٦٠ مللي', 50, None, 2, None),
    (31, 1, 'طقم أطباق زجاج ٦ قطع', 'مستدير - مقاس ١٢ سم', 50, None, 6, None),
    (32, 1, 'طقم مج زجاج ٦ قطع', 'سعة ٨٥ مللي', 50, None, 6, None),
    (33, 1, 'طقم مج زجاج ٦ قطع', 'لوتس ٩٠ مللي', 50, None, 6, None),
    (34, 1, 'طقم مج زجاج ٦ قطع', 'فيروز ١٠٠ مللي', 50, None, 6, None),
    (35, 1, 'بولة ميلامين شكل خشبي', 'مقاس ٢٢ سم عمق ٦ سم سمك ٥ مللي', 50, None, None, None),
    (36, 1, 'مفرش تحضير بيتزا و فطائر', 'سيليكون - مقاس ٣٦×٤٣ سم', 50, None, None, None),
    (37, 1, 'منفضة زجاج مستديرة', 'غويطة - مقاس ٢٠ سم - ألوان - قطعة واحدة', 50, None, 1, None),
    (38, 1, 'رول ستيكر حائطي لاصق', 'مقاس ٤٥٠ × ٦٠ سم - أشكال و ألوان - قطعة واحدة', 50, None, 1, None),
    (39, 1, 'طقم توابل زجاج ٤ قطع', 'بغطاء - ستانلس - مقاس ١٢٠ مللي + ستاند معدن', 50, None, 4, None),
    (40, 1, 'معطر ملابس جل', '٣٠ كبسولة', 50, None, None, None),
    (41, 1, 'سبت غسيل بلاستيك', 'ألوان - مستدير - ٤٥ × ٣٠ سم - ٢ يد', 50, None, None, None),
    (42, 1, 'طقم شماعة ملابس ١٢ قطعة', 'ألوان - مقاس ٣٨ سم', 50, None, 12, None),
    (43, 1, 'طقم أطباق ٣ قطع', 'غويطة - بلاستيك - ألوان - مقاسات مختلفة', 50, None, 3, None),
    (44, 1, 'طقم علب ثلاجة ٦ قطع', 'مقاسات - بلاستيك - شفاف - غطاء ألوان', 50, None, 6, None),
    (45, 1, 'جردل بلاستيك', 'بالعصارة - ٢٠ لتر', 50, None, None, None),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×&]', '', name)


def build():
    out = []
    for page, seq, name, size, price, old, pack, note in CARDS:
        out.append({
            'id': 'raneen-h100-p%02d-%02d' % (page, seq),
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
