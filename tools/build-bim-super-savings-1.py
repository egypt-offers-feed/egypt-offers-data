#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: Super Savings — ٣ صفحات، ٢٨ ← ٣٠ ديسمبر ٢٠٢٦.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/super-savings-1
الهيدر المطبوع: «كل احتياجات البيت تحت البيت — الاتنين ٢٨ ديسمبر حتي الاربعاء ٣٠ ديسمبر»
بادج متكرر على التلات صفحات: «٢ قطعتين فقط لكل عميل» → availabilityNote.
الأسعار بفاصلة عشرية: 49,45 → 49.45.
المقاس اللي مش مقروء من الطباعة (دقة المصدر ١١٢٥×١٤٠٥) بيتساب فاضي ومفيش سعر وحدة ليه.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'bim-egypt/super-savings-1'
DIR = 'magazines/' + KEY
PAGES = 3
START, END = '2026-12-28', '2026-12-30'
DATE_TEXT = 'من الاتنين ٢٨ ديسمبر إلى الاربعاء ٣٠ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/super-savings-1'
QTY_NOTE = '٢ قطعتين فقط لكل عميل'

# بوكسات الكروت (نسبة من الصفحة) — من عرض الصفحة بالشبكة
BOX = {
    1: {1: [3, 10, 29, 41.5], 2: [50, 12, 42, 39], 3: [3, 51.5, 47, 32.5], 4: [50, 51.5, 42, 32.5]},
    2: {1: [3, 10, 28, 50], 2: [31, 10, 32, 50], 3: [63, 10, 34, 50],
        4: [3, 66, 28, 28], 5: [31, 66, 32, 28], 6: [63, 66, 34, 28]},
    3: {1: [3, 10, 28, 50], 2: [31, 10, 32, 50], 3: [63, 10, 34, 50],
        4: [3, 66, 28, 28], 5: [31, 66, 32, 28], 6: [63, 66, 34, 28]},
}

# p, cell, name, price, oldPrice, disc%, savings, category, size, sizeValue, sizeUnit, unitBasis, unitType, packCount, note
CARDS = [
    (1, 1, 'لبنيتا زبادي طبيعي ١٠٥ جم × ٦', 45.45, 49.45, 8, None, 'ألبان وأجبان',
     '١٠٥ جم × ٦', 0.63, 'kg', 'كجم', 'وزن', 6, 'الباكيت مطبوع عليه 6 علبة×105 جم + 5+1 مجانا'),
    (1, 2, 'ديلس جبنة فيتا طبيعي ٥٠٠ جم', 74.95, 89.95, 17, 10, 'ألبان وأجبان',
     '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن', None, ''),
    (1, 3, 'لينو شوفان ٥٠٠ جم', 74.95, 79.95, 6, 5, 'بقالة',
     '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن', None, ''),
    (1, 4, 'جريت فود برجر بقري ٢٥ قطعة', 124.95, 149.95, 17, 25, 'مجمدات',
     '', None, None, None, None, 25, 'وزن القطعة مش مقروء من الطباعة'),
    (2, 1, 'تايجر بطاطس كباب ٣٦-٧٣ جم', 8.95, 9.95, 10, None, 'بقالة',
     '٣٦-٧٣ جم', 36.0, 'g', None, None, None, 'الوزن مطبوع كمدى ٣٦-٧٣ جم'),
    (2, 2, 'سنترو ويفر محشي كريمة بندق ٢٤٠ جم', 44.95, 59.95, 25, 15, 'بسكويت وشيكولاتة',
     '٢٤٠ جم', 0.24, 'kg', 'كجم', 'وزن', None, 'منتج متوفر في بيم وسبينس'),
    (2, 3, 'شاتو بسكويت محشو شيكولاتة ٤٠ جم', 19.95, 24.95, 20, 5, 'بسكويت وشيكولاتة',
     '٤٠ جم', 0.04, 'kg', 'كجم', 'وزن', None, ''),
    (2, 4, 'سن توب مشروب أنواع ٢٥٠ مل', 13.45, 15.95, 16, None, 'مشروبات',
     '٢٥٠ مل', 0.25, 'l', 'لتر', 'حجم', None, ''),
    (2, 5, 'بيتي عصير أنواع ٢٣٥ مل', 8.95, 9.45, 5, None, 'مشروبات',
     '٢٣٥ مل', 0.235, 'l', 'لتر', 'حجم', None, ''),
    (2, 6, 'فوري مشروب طاقة ٢٥٠ مل', 16.95, 18.95, None, None, 'مشروبات',
     '٢٥٠ مل', 0.25, 'l', 'لتر', 'حجم', None, 'الخصم المطبوع ١٣٪ مش مطابق للسعرين (الحقيقي ١٠.٦٪) → من غير printedDiscount'),
    (3, 1, 'بامبرز كلوتس حفاضات اطفال مقاس ٥ - ٥٨ حفاضة', 429.95, 474.95, 10, 45, 'حاجات الأطفال',
     '٥٨ حفاضة', 58, 'pcs', 'قطعة', 'عدد', 58, ''),
    (3, 2, 'تايد مسحوق أوتوماتيك ٨ كجم', 434.95, 489.00, 11, 55, 'منظفات',
     '٨ كجم', 8.0, 'kg', 'كجم', 'وزن', None, ''),
    (3, 3, 'فاين مناديل وجه برستيج', 155.50, 168.95, 7, 13.5, 'مناديل وورقيات',
     '', None, None, None, None, None, 'عدد المنديل مش مقروء من الطباعة'),
    (3, 4, 'داوني منعم ملابس ١ لتر', 94.95, 118.45, 20, 24, 'منظفات',
     '١ لتر', 1.0, 'l', 'لتر', 'حجم', None, ''),
    (3, 5, 'جونسون زيت اطفال ٢٠٠ مل', 99.95, 112.95, 12, 13, 'العناية الشخصية',
     '٢٠٠ مل', 0.2, 'l', 'لتر', 'حجم', None, ''),
    (3, 6, 'ليسترين غسول للفم ٢٥٠ مل', 104.95, 121.95, 14, 17, 'العناية الشخصية',
     '٢٥٠ مل', 0.25, 'l', 'لتر', 'حجم', None, ''),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def store_name():
    idx = json.load(open(os.path.join(HERE, 'magazines/index.json'), encoding='utf-8'))
    return idx.get(KEY, {}).get('store', 'بيم')


def build():
    store = store_name()
    out = []
    for p, cell, name, pr, op, pd, ps, cat, size, sv, su, ub, ut, pc, note in CARDS:
        out.append({
            'id': 'bim-ss1-p%02d-%02d' % (p, cell),
            'store': store, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ub, 'unitType': ut,
            'unitPrice': round(pr / sv, 2) if sv else None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': BOX[p][cell], 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': pkey(name), 'availabilityNote': QTY_NOTE, 'branchNote': '',
            'packCount': pc, 'printedDiscount': pd, 'printedSavings': ps,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
            'sizeNote': note,
        })
    return out


def register():
    p = os.path.join(HERE, 'magazines/index.json')
    idx = json.load(open(p, encoding='utf-8'))
    idx[KEY] = {
        'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'endDate': END, 'pages': PAGES,
        'srcWeb': SRC_WEB, 'start': START, 'store': 'بيم',
        'title': 'عروض احتياجات البيت — سوبر سيفينج',
    }
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(idx, ensure_ascii=False, indent=1, sort_keys=True))


if __name__ == '__main__':
    rows = build()
    arg = sys.argv[1] if len(sys.argv) > 1 else ''
    if arg == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        register()
        print('applied %d rows -> total %d' % (len(new), len(data)))
    else:
        for r in rows:
            print('%-16s %-42s %8s old=%8s up=%8s box=%s' % (
                r['id'], r['name'][:40], r['price'], r['oldPrice'], r['unitPrice'], r['srcBox']))
        print('total', len(rows))
