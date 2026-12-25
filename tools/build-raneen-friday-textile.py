#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: «friday-textile-fashion-footwear-deals» — الجمعة ٢٥ ديسمبر ٢٠٢٦، ٢٢ صفحة.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/friday-textile-fashion-footwear-deals
ساري من ٢٥ إلى ٢٥ ديسمبر ٢٠٢٦ — ٤٩ فرع (كل فروع رنين).

الغلاف ص١: «أقوى العروض على المنسوجات والملابس والأحذية» + CASH BACK + تقسيط تريبل زيرو.
صفحات ٢ و٣ و٢٢: قسائم مشتريات هدية بشروط مبلغ (٣٠٠ جنيه على ٦٩٩ / ١٠٠٠ و٢٥٠٠ جنيه على المراتب /
١٢٥٠ جنيه على ٥٠٠٠) → مفيش صف ليها، مش سعر منتج.
صفحات ١٠، ١٢، ١٣، ١٤، ١٥، ٢٠، ٢١: نسبة خصم بس من غير سعر مفرد (٣٠٪ دفايات قطنويل،
٣٠٪ انقطون، ٣٠٪ زيتون، ٥٠٪ شال، ٣٠٪ دفايات، ٦٠٪ ستائر «التانية») → مفيش صف.
١١ صف بسعر مطبوع: ٧ ملابس وأحذية + ٤ مراتب.

الحاجات المهمة:
- مفيش بادج نسبة على الكروت، السعر القديم مشطوب بس.
- ص٤ وص٦ نفس الاسم «سليبر حريمي» بنفس السعر: الكلمة المطبوعة اللي بتفرّقهم (مطاط)
  دخلت الاسم؛ وص٥ وص٧ نفس الكلام (إيفا).
- المراتب: شحن مجاني مطبوع + «التوصيل ضمن النطاق الجغرافي للفرع» → promoNote،
  والماركة المطبوعة (يانسن/هايباتات) → brand. المقاسات بالسنتيمتر مطبوعة، مفيش عدد قطع.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
SLUG = 'raneen/friday-textile-fashion-footwear-deals'
DIR = 'magazines/' + SLUG
START = END = '2026-12-25'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/friday-textile-fashion-footwear-deals'
BRANCH = 'جميع الفروع'
DATE_TEXT = 'العرض ساري يوم الجمعة ٢٥ ديسمبر ٢٠٢٦ فقط'

# (page, name, size, price, old, category, extra)
CARDS = [
    (4, 'سليبر حريمي', 'ألوان - مقاس ٣٧ : ٤١', 99, 199, 'ملابس', {}),
    (5, 'صابوه حريمي', 'أشكال و ألوان - مقاس ٣٧ : ٤١', 99, 199, 'ملابس', {}),
    (6, 'سليبر حريمي مطاط', 'مقاس ٣٧ : ٤٠', 99, 199, 'ملابس', {}),
    (7, 'صابوه حريمي إيفا', 'ألوان - مقاس ٣٧ : ٤٠', 99, 199, 'ملابس', {}),
    (8, 'كوتشي حريمي', 'ألوان - موديلات مختلفة مقاس ٣٧ : ٤١', 199, 399, 'ملابس', {}),
    (9, 'كوتشي رجالي', 'ألوان - مقاس ٤١ : ٤٥', 249, 549, 'ملابس', {}),
    (11, 'بنطلون سوفت رجالي', 'ألوان مختلفة - غاطس - مقاس L : 4XL', 199, 399, 'ملابس', {}),
    (16, 'مرتبة يانسن إكسترا جولد', 'مقاس ١٢٠ سم × ١٩٥ سم - ارتفاع ٢٤ سم', 4899, 5535, 'منزل وأجهزة',
     {'brand': 'JANSSEN', 'promoNote': 'شحن مجاني - التوصيل ضمن النطاق الجغرافي للفرع'}),
    (17, 'مرتبة جولد هايباتات', 'متصلة - مقاس ١٢٠ سم × ١٩٥ سم - ارتفاع ٢٣ سم', 4499, 5470, 'منزل وأجهزة',
     {'brand': 'HABITAT', 'promoNote': 'شحن مجاني - التوصيل ضمن النطاق الجغرافي للفرع'}),
    (18, 'مرتبة جولد هايباتات متصلة', 'مقاس ١٦٠ سم × ١٩٥ سم - ارتفاع ٢٣ سم', 6299, 7347, 'منزل وأجهزة',
     {'brand': 'HABITAT', 'promoNote': 'شحن مجاني - التوصيل ضمن النطاق الجغرافي للفرع'}),
    (19, 'مرتبة يانسن إكسترا جولد', 'مقاس ١٦٠ سم × ١٩٥ سم - ارتفاع ٢٤ سم', 6299, 7355, 'منزل وأجهزة',
     {'brand': 'JANSSEN', 'promoNote': 'شحن مجاني - التوصيل ضمن النطاق الجغرافي للفرع'}),
]

# كارت واحد كبير في كل صفحة: من تحت الهيدر لحد تحت باند السعر والاسم
BOX = (0.5, 13.0, 99.0, 85.0)


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, size, price, old, cat, extra in CARDS:
        row = {
            'id': 'raneen-ftfw-p%02d-01' % page,
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old),
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': None,
            'sizeUnit': '',
            'unitBasis': '',
            'unitType': '',
            'unitPrice': None,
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
        row.update(extra)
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
            print(r['id'], r['name'], '|', r['size'], '|', r['price'], '/', r['oldPrice'])
