#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: عروض احتياجات البيت (٢٤–٢٧ ديسمبر) — إكمال ٧ بانلات مسعّرة مالهاش صف،
+ تصحيح تايد (oldPrice/printedSavings من الطباعة) + تصحيح صندوقين في ص٣.

الجرد من الطباعة (٣ صفحات، ٦+٥+٥ = ١٦ بانل مسعّر) — main، ٢٦ ديسمبر ٢٠٢٦.
كل صندوق اتفحص بالعين: مفيش صندوق فيه سعر صف تاني.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'bim-egypt/super-savings-on-essentials'
DIR = 'magazines/' + KEY
START, END = '2026-12-24', '2026-12-27'
DATE_TEXT = 'من الخميس ٢٤ ديسمبر إلى الأحد ٢٧ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/super-savings-on-essentials'


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


# id, name, price, oldPrice, disc%, savings, category, size, sizeValue, sizeUnit,
# unitBasis, unitType, unitPrice, packCount, sizeNote, srcBox
CARDS = [
    ('bim-ss-p01-05', 'كوكي وجبة دجاج مقلي عادي/حار ١٢ ق', 269.95, 274.95, None, 5, 'مجمدات',
     '١٢ ق', 12, 'pcs', 'قطعة', 'عدد', round(269.95 / 12, 2), None, '', [34, 66, 32, 28]),
    ('bim-ss-p01-06', 'المراعي زبادي طبيعي ١٠٥ جم، ٦ ق', 63.95, 66.75, 5, None, 'ألبان وأجبان',
     '١٠٥ جم، ٦ ق', 630, 'g', 'كجم', 'وزن', round(63.95 / 0.63, 2), 6, '٦+٦ مجانًا', [66, 66, 33, 28]),
    ('bim-ss-p02-02', 'اريل جل أوتوماتيك غسيل ٣.٦ كجم', 314.95, 339.95, 7, 25, 'منظفات',
     '٣.٦ كجم', 3.6, 'kg', 'كجم', 'وزن', round(314.95 / 3.6, 2), None, '', [41, 30, 43, 30]),
    ('bim-ss-p02-04', 'موليد فوط نسائية ضد بكتيريا ١٨ ق - ٨ ق', 60.95, 74.95, 19, 14, 'العناية الشخصية',
     '١٨ ق - ٨ ق', None, '', '', '', None, None, '', [1, 66, 34, 28]),
    # البادج المطبوع %25 والسعرين بيدّوا ٢٦.٠١٪ — main وافق (٢٦ ديسمبر) إن الفلاير هو المرجع،
    # والصف متسجل في cache/quantity-guard-baseline.json باستثناء للصف ده بس
    ('bim-ss-p03-01', 'حياة مياه طبيعية ١.٥ لتر × ٦', 59.75, 80.75, 25, 21, 'مشروبات',
     '١.٥ لتر × ٦', 9000, 'ml', 'لتر', 'حجم', round(59.75 / 9, 2), 6, '', [1, 12, 48, 46]),
    ('bim-ss-p03-02', 'حياة مياه طبيعية ٦٠٠ مل × ٩', 51.75, 71.50, 27, 19.75, 'مشروبات',
     '٦٠٠ مل × ٩', 5400, 'ml', 'لتر', 'حجم', round(51.75 / 5.4, 2), 9, '', [50, 12, 49, 46]),
    ('bim-ss-p03-06', 'كورونا شيكولاتة أنواع ١ ق', 19.95, 23.95, 17, None, 'بسكويت وشيكولاتة',
     '١ ق', 1, 'pcs', 'قطعة', 'عدد', 19.95, None, '', [68, 60, 31, 34]),
]

# تصحيحات على صفوف موجودة: id -> الحقول
FIXES = {
    'bim-ss-p02-01': {'oldPrice': 279.45, 'printedSavings': 39.50, 'discountCalc': 14.1},
    'bim-ss-p03-03': {'srcBox': [1, 60, 34, 34]},    # لينو: كان صندوقه على بانل حياة ٦٠٠ مل
    'bim-ss-p03-04': {'srcBox': [37, 60, 31, 34]},   # كادبوري: كان صندوقه على بانل لينو
}


def row(c, store):
    (rid, name, pr, op, pd, ps, cat, size, sv, su, ub, ut, up, pc, note, box) = c
    page = int(rid.split('-')[2][1:])
    return {
        'id': rid, 'store': store, 'name': name, 'price': pr, 'oldPrice': op,
        'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
        'category': cat, 'image': '',
        'size': size, 'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut,
        'unitPrice': up, 'alsoAt': [],
        'srcPage': '%s/p%02d' % (DIR, page), 'pageNo': page,
        'flyerFile': '%s/p%02d.jpg' % (DIR, page),
        'srcBox': box, 'srcWeb': SRC_WEB,
        'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
        'productKey': pkey(name), 'availabilityNote': '', 'branchNote': '',
        'packCount': pc, 'printedDiscount': pd, 'printedSavings': ps,
        'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
        'sizeNote': note,
    }


def main():
    apply = '--apply' in sys.argv
    p = os.path.join(HERE, 'offers.json')
    data = json.load(open(p, encoding='utf-8'))
    store = json.load(open(os.path.join(HERE, 'magazines/index.json'), encoding='utf-8'))[KEY]['store']
    by = {r['id']: r for r in data}
    added = 0
    for c in CARDS:
        r = row(c, store)
        if r['id'] in by:
            print('SKIP exists', r['id'])
            continue
        print('ADD %-14s %-42s %8s up=%s box=%s' % (r['id'], r['name'][:40], r['price'], r['unitPrice'], r['srcBox']))
        data.append(r)
        added += 1
    fixed = 0
    for rid, fields in FIXES.items():
        r = by.get(rid)
        if not r:
            print('MISSING fix target', rid)
            continue
        for k, v in fields.items():
            print('FIX %-14s %s: %r -> %r' % (rid, k, r.get(k), v))
            r[k] = v
        fixed += 1
    if apply:
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied: +%d rows, %d fixed -> total %d' % (added, fixed, len(data)))
    else:
        print('dry run: +%d rows, %d fixes' % (added, fixed))


if __name__ == '__main__':
    main()
