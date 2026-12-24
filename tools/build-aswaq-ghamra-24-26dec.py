#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر أسواق الشرقية — Weekend Deals Ghamra — ١٥ صفحة، صفحة = منتج واحد.

المصدر: https://www.wowdeals.me/eg/hyper-aswaq-el-sharqiya/catalogs/weekend-deals-ghamra
التواريخ من الكتالوج: ٢٤ → ٢٦ ديسمبر ٢٠٢٦ (٣ أيام). كل الصفحات عليها «LIMITED OFFER DISCOUNT» بدون سعر قديم مطبوع.
الأسعار مطبوعة بفاصلة عشرية عربية («٣٩,٩٩») → 39.99.
فرع واحد: غمرة — محطة الشادر، ش بورسعيد، محافظة القاهرة (مطبوع على كل صفحة) → branchNote.
ص٦: الكارت مكتوب «لمار حليب خالي الدسم» والعلبة في الصورة «Full cream» → الاسم زي الكارت، والتناقض مسجل في sizeNote.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'hyper-aswaq-el-sharqiya/weekend-deals-ghamra'
DIR = 'magazines/' + KEY
PAGES = 15
START, END = '2026-12-24', '2026-12-26'
DATE_TEXT = 'من ٢٤ إلى ٢٦ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/hyper-aswaq-el-sharqiya/catalogs/weekend-deals-ghamra'
STORE = 'هايبر أسواق الشرقية'
BRANCH = 'فرع غمرة — محطة الشادر، ش بورسعيد، محافظة القاهرة'
BOX = (3, 28, 94, 48)

R = [
    (1, 'براميلي سادة معتق ٢٥٠ جم', 39.99, 'ألبان وأجبان', '٢٥٠ جم', 0.25, 'kg', 'كجم', 'وزن', ''),
    (2, 'جبنة تلاجة مزبدة ٢٥٠ جم', 39.99, 'ألبان وأجبان', '٢٥٠ جم', 0.25, 'kg', 'كجم', 'وزن', ''),
    (3, 'جبنة براميلي فلفل ٢٥٠ جم', 39.99, 'ألبان وأجبان', '٢٥٠ جم', 0.25, 'kg', 'كجم', 'وزن', ''),
    (4, 'أطياب لانشون سادة ٢٥٠ جم', 68.75, 'لحوم باردة', '٢٥٠ جم', 0.25, 'kg', 'كجم', 'وزن', ''),
    (5, 'جبنة رومي شمعة ٢٥٠ جم', 82.50, 'ألبان وأجبان', '٢٥٠ جم', 0.25, 'kg', 'كجم', 'وزن', ''),
    (6, 'لمار حليب خالي الدسم ١ لتر', 50.99, 'ألبان وأجبان', '١ لتر', 1.0, 'l', 'لتر', 'حجم',
     'الكارت مكتوب «خالي الدسم» والعلبة في الصورة «Full cream» — الاسم اتكتب زي الكارت'),
    (7, 'الحلوة جبنة مثلثات ٨ قطع', 18.50, 'ألبان وأجبان', '٨ قطع', 8, 'pcs', 'قطعة', 'عدد', ''),
    (8, 'ليبتون شاي بلبن ظرف ١٨ جم', 9.50, 'مشروبات', 'ظرف ١٨ جم', None, None, None, None, ''),
    (9, 'عماد أفندي قهوة كلاسيك ظرف', 4.10, 'مشروبات', 'ظرف', None, None, None, None, ''),
    (10, 'غالية مكرونة ٣٥٠ جم', 11.75, 'مكرونة وأرز ودقيق', '٣٥٠ جم', 0.35, 'kg', 'كجم', 'وزن', ''),
    (11, 'فايف منتس كاكاو بالبندق ظرف', 4.50, 'مشروبات', 'ظرف', None, None, None, None, ''),
    (12, 'فايز السوهاجي مكرونة حبة كاملة ٣٥٠ جم', 15.50, 'مكرونة وأرز ودقيق', '٣٥٠ جم', 0.35, 'kg', 'كجم', 'وزن', ''),
    (13, 'فايف مينتس أم علي بالقشطة ١٥٠ جم', 37.99, 'سكر وحلويات', '١٥٠ جم', 0.15, 'kg', 'كجم', 'وزن', ''),
    (14, 'فايف مينتس كيك برتقال ٤٠٠ جم', 40.50, 'سكر وحلويات', '٤٠٠ جم', 0.4, 'kg', 'كجم', 'وزن', ''),
    (15, 'جبنة شيف سالط ٢٥٠ جم', 24.99, 'ألبان وأجبان', '٢٥٠ جم', 0.25, 'kg', 'كجم', 'وزن', ''),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build():
    out = []
    for n, name, pr, cat, size, sv, su, ub, ut, note in R:
        out.append({
            'id': 'aswq-gh-p%02d' % n,
            'store': STORE, 'name': name, 'price': pr, 'oldPrice': None,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su or '',
            'unitBasis': ub or '', 'unitType': ut or '',
            'unitPrice': round(pr / sv, 2) if sv else None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, n), 'pageNo': n,
            'flyerFile': '%s/p%02d.jpg' % (DIR, n),
            'srcBox': list(BOX), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': pkey(name), 'availabilityNote': '', 'branchNote': BRANCH,
            'packCount': None, 'printedDiscount': None, 'printedSavings': None,
            'discountCalc': None, 'sizeNote': note,
        })
    return out


def apply_index():
    p = os.path.join(HERE, 'magazines/index.json')
    idx = json.load(open(p, encoding='utf-8'))
    idx[KEY] = {'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'pages': PAGES,
                'srcWeb': SRC_WEB, 'start': START, 'store': STORE}
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(idx, ensure_ascii=False, indent=1, sort_keys=True)); f.write('\n')
    print('index key added, entries:', len(idx))


if __name__ == '__main__':
    rows = build()
    if (sys.argv[1] if len(sys.argv) > 1 else '') == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(new), len(data)))
        apply_index()
    else:
        for r in rows:
            print('%-12s %-40s %7s up=%s' % (r['id'], r['name'][:38], r['price'], r['unitPrice']))
        print('total', len(rows))
