#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: عروض احتياجات البيت (weekly-household-essentials) — ١٠ صفحات، ٢٨ ديسمبر ٢٠٢٦.
المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/weekly-household-essentials
الأسعار بفاصلة عشرية: 94,95 → 94.95. sizeValue بالكيلو/اللتر (تقليد بيم).
المقاس اللي مش مقروء بيتساب فاضي ومفيش سعر وحدة ليه.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'bim-egypt/weekly-household-essentials'
DIR = 'magazines/' + KEY
PAGES = 10
START, END = '2026-12-28', '2026-12-28'
DATE_TEXT = 'الاتنين ٢٨ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/weekly-household-essentials'

BOX = {
    1: {1: [22.4, 15.4, 26.6, 32.6], 2: [51.6, 13.4, 46.4, 35.1],
        3: [9.9, 57.6, 38.6, 39.6], 4: [54.2, 62.6, 40.1, 33.8]},
    2: {1: [9.9, 12.5, 30.8, 29.2], 2: [52, 12.5, 42, 25], 3: [3.1, 44.2, 37.5, 19.2],
        4: [53, 43, 42, 21], 5: [3, 64.5, 32, 30], 6: [35.5, 64.5, 27, 30],
        7: [64.5, 64.5, 27, 30]},
    3: {1: [3, 9.5, 46, 26], 2: [52, 8.8, 40, 24], 3: [9.4, 40, 29, 25],
        4: [55.3, 39.2, 31, 24.5], 5: [6.8, 65.9, 27.6, 27.6], 6: [36.5, 64.3, 20, 30],
        7: [68, 65.5, 16, 29]},
}

# p, cell, name, price, oldPrice, disc%, savings, category, size, sizeValue, sizeUnit, packCount, note
CARDS = [
    (1, 1, 'درة صلصة طماطم ٨٠٠ جم', 94.95, 105.95, 10, 11.0, 'بقالة', '٨٠٠ جم', 0.8, 'kg', None, ''),
    (1, 2, 'أكلة هنية مكرونة أنواع ١ كجم', 28.95, 31.95, None, 3.0, 'بقالة', '١ كجم', 1.0, 'kg', None,
     'البادج ٨٪ والحقيقي ٩.٤٪ → من غير printedDiscount'),
    (1, 3, 'عافية زيت دوار الشمس ٥,٤ لتر', 514.95, 535.95, None, 21.0, 'بقالة', '٥,٤ لتر', 5.4, 'l', None,
     'البادج ٥٪ والحقيقي ٣.٩٪ → من غير printedDiscount'),
    (1, 4, 'قلية زيت خليط ١ لتر', 92.95, 97.95, 5, 5.0, 'بقالة', '١ لتر', 1.0, 'l', None, ''),

    (2, 1, 'روتانا زبدة طبيعي ٥٠٠ جم', 139.95, 179.95, 22, 40.0, 'ألبان وأجبان', '٥٠٠ جم', 0.5, 'kg', None, ''),
    (2, 2, 'عبور لاند جولد جبنة فيتا طبيعي ٥٠٠ جم', 47.95, 51.95, 8, 4.0, 'ألبان وأجبان', '٥٠٠ جم', 0.5, 'kg', None, ''),
    (2, 3, 'الحلوب زبدة خليط ٥٠٠ جم', 84.95, 89.95, 6, 5.0, 'ألبان وأجبان', '٥٠٠ جم', 0.5, 'kg', None, ''),
    (2, 4, 'دومتي بلس جبنة أبيض أنواع ٥٠٠ جم', 27.95, 31.95, 13, 4.0, 'ألبان وأجبان', '٥٠٠ جم', 0.5, 'kg', None, ''),
    (2, 5, 'لبنيتا جبنة مثلثات طبيعي', 138.95, 144.95, 5, 6.0, 'ألبان وأجبان', '', None, None, None,
     'وزن العلبة مش مقروء من الطباعة → من غير مقاس ولا سعر وحدة'),
    (2, 6, 'جهينه زبادي طبيعي ٩+٣ مجانا', 89.95, 99.95, 10, 10.0, 'ألبان وأجبان', '', None, None, None,
     'وزن الباكيت مش مقروء من الطباعة (الباكيت مطبوع ٩+٣ مجانا)'),
    (2, 7, 'ايطاليانو جبن موتزاريلا مبشورة ٤٠٠ جم', 74.95, 89.95, 17, 15.0, 'ألبان وأجبان', '٤٠٠ جم', 0.4, 'kg', None, ''),

    (3, 1, 'ابو عوف قهوة سادة وسط/فاتح ٢٠٠ جم', 159.95, 235.95, 32, 76.0, 'بقالة', '٢٠٠ جم', 0.2, 'kg', None, ''),
    (3, 2, 'الحموي قهوة محوج وسط/فاتح ٩٠٠ جم', 99.95, 129.95, 23, 30.0, 'بقالة', '٩٠٠ جم', 0.9, 'kg', None, ''),
    (3, 3, 'ستيتي كافيه كابوتشينو أنواع ١٨ جم', 10.95, 12.95, None, 2.0, 'مشروبات', '١٨ جم', 0.018, 'kg', None,
     'البادج ٩٪ والحقيقي ١٥.٤٪ → من غير printedDiscount'),
    (3, 4, 'ابو عوف قهوة محوج وسط/فاتح ٢٠٠ جم', 254.95, 304.95, 16, 50.0, 'بقالة', '٢٠٠ جم', 0.2, 'kg', None, ''),
    (3, 5, 'سن توب عصير أناناس / كوكتيل ٢٤٠ مل', 13.45, 14.50, 7, 1.0, 'مشروبات', '٢٤٠ مل', 0.24, 'l', None, ''),
    (3, 6, 'أصلان عصير منجا ٢٤٠ مل', 9.95, 11.00, 10, 1.0, 'مشروبات', '٢٤٠ مل', 0.24, 'l', None, ''),
    (3, 7, 'شويبس فراولة ٣٢٠ مل', 12.95, 14.50, 11, 1.5, 'مشروبات', '٣٢٠ مل', 0.32, 'l', None, ''),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build():
    out = []
    for p, cell, name, pr, op, pd, ps, cat, size, sv, su, pc, note in CARDS:
        ub, ut = ('كجم', 'وزن') if su == 'kg' else (('لتر', 'حجم') if su == 'l' else (None, None))
        out.append({
            'id': 'bim-whe-p%02d-%02d' % (p, cell),
            'store': 'بيم', 'name': name, 'price': pr, 'oldPrice': op,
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
            'productKey': pkey(name), 'availabilityNote': '', 'branchNote': '',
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
        'title': 'عروض احتياجات البيت — عرض الاسبوع',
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
            print('%-16s %-44s %8s old=%8s up=%8s box=%s' % (
                r['id'], r['name'][:42], r['price'], r['oldPrice'], r['unitPrice'], r['srcBox']))
        print('total', len(rows))
