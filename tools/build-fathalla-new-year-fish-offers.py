#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""فتح الله ماركت: «New Year Fish Offers» — ٢٢ صفحة، كل صفحة منتج واحد.

المصدر: https://www.wowdeals.me/eg/fathalla-market/catalogs/new-year-fish-offers
ميتاداتا wowdeals: ٢٥ ديسمبر ٢٠٢٦ → ٧ يناير ٢٠٢٧ (عنوان الصفحة: until 7th January).

الطبعة نفسها مفيهاش أي تاريخ مطبوع: كل الصفحات قالب واحد — «NEW YEAR'S OFFERS»
فوق، صورة المنتج، سعر في بادج، اسم المنتج، ولوجو فتح الله + الخط الساخن ١٥٢٦٠.
اتأكدت من ص١ وص٢ وص١٩ وص٢٢ (أول/آخر/وسط) ومفيش شريط تواريخ ولا شروط مطبوعة،
فالميتاداتا هي المرجع هنا ومفيش فرق أبلّغ عنه.

ولا صفحة فيها وزن أو وحدة مطبوعة (لا كيلو ولا قطعة) → size فاضي وunitPrice فاضي
لكل الصفوف، ومحطّيتش «١ كجم» من عندي.

مفيش سعر قديم مشطوب على أي كارت → oldPrice فاضي. مفيش «حتى نفاد الكمية» مطبوعة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'فتح الله ماركت'
KEY = 'fathalla-market/new-year-fish-offers'
DIR = 'magazines/fathalla-market/new-year-fish-offers'
SRC_WEB = 'https://www.wowdeals.me/eg/fathalla-market/catalogs/new-year-fish-offers'
START = '2026-12-25'
END = '2027-01-07'
DATE_TEXT = 'من ٢٥ ديسمبر ٢٠٢٦ إلى ٧ يناير ٢٠٢٧'
BOX = [6.0, 19.5, 87.5, 65.0]      # (x, y, w, h) بالمئة — كارت الصفحة الواحد

# (page, name, price) — الاسم والسعر مطبوعين على الكارت زي ما هما
PAGES = [
    (1, 'بلطي كبير', 79.95),
    (2, 'بلطي وسط', 75),
    (3, 'قاروص وسط', 400),
    (4, 'دينس وسط', 470),
    (5, 'لوت', 290),
    (6, 'مرجان', 160),
    (7, 'كابوريا نتي كبير', 270),
    (8, 'كابوريا نتي وسط', 160),
    (9, 'جندوفلي', 60),
    (10, 'فليلة قشر بياض', 399.95),
    (11, 'فليلة بلطي', 230),
    (12, 'حريد', 195),
    (13, 'سردين مجمد', 60),
    (14, 'تونة', 95),
    (15, 'جمبري كبير', 450),
    (16, 'سالمون كامل', 590),
    (17, 'سالمون جزل', 650),
    (18, 'سبيط', 380),
    (19, 'ماكريل مجمد', 135),
    (20, 'بوري وسط', 160),
    (21, 'بوري بطارخ', 240),
    (22, 'بطارخ فريش', 925),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build():
    out = []
    for page, name, price in PAGES:
        out.append({
            'id': 'fathalla-nyf-p%02d-01' % page,
            'store': STORE,
            'name': name,
            'price': price,
            'oldPrice': None,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': 'أسماك',
            'image': '',
            'size': '',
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
            'qtyBasis': None,
            'pricePerPiece': None,
            'packCount': None,
            'productKey': pkey(name),
            'availabilityNote': None,
            'branchNote': None,
            'printedDiscount': None,
            'printedSavings': None,
            'discountCalc': None,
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
            print('%-22s p%-3s %-22s %8.2f' % (r['id'], r['pageNo'], r['name'], r['price']))
        print('rows:', len(rows))
