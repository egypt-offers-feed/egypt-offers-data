#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: «عرض ٣ أيام» — احتياجات البيت (خضار وفاكهة) — صفحتان.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/weekend-fresh-produce-offers
الغلاف مطبوع: «إبتداءً من الخميس ٢٤ ديسمبر وحتى ٢٦ ديسمبر» + «٣ أيام» → ٢٤–٢٦ ديسمبر ٢٠٢٦.
١٠ أصناف «بالوزن» → الاسم والحجم من الطباعة، ومفيش سعر وحدة محسوب (السعر المطبوع للوزن مش لوحدة معلومة).
الليمون «شبكة ٥٠٠ جم» → سعر الكيلو محسوب.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'bim-egypt/weekend-fresh-produce-offers'
DIR = 'magazines/' + KEY
PAGES = 2
START, END = '2026-12-24', '2026-12-26'
DATE_TEXT = 'من الخميس ٢٤ ديسمبر إلى ٢٦ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/weekend-fresh-produce-offers'
CAT = 'خضار وفاكهة'

BOX = {
    1: [(2, 15, 47, 27), (51, 15, 47, 27), (2, 43, 47, 27), (51, 43, 47, 27), (2, 72, 47, 25), (51, 72, 47, 25)],
    2: [(2, 15, 47, 34), (51, 15, 47, 34), (2, 55, 32, 35), (34, 55, 32, 35), (67, 55, 32, 35)],
}

# p, n, name, price, old, printedDiscount, size, sizeValue(kg), sizeUnit, unitBasis, unitType
R = [
    (1, 1, 'تفاح اصفر مستورد ايطالي اكبر حجم - بالوزن', 72.95, 84.95, 14, 'بالوزن', None, None, None, None),
    (1, 2, 'تفاح أحمر مستورد ايطالي اكبر حجم - بالوزن', 72.95, 89.95, 19, 'بالوزن', None, None, None, None),
    (1, 3, 'برتقال بسره اكبر حجم - بالوزن', 22.95, 24.95, 8, 'بالوزن', None, None, None, None),
    (1, 4, 'يوسفي كلمنتين اكبر حجم - بالوزن', 16.95, 22.95, 26, 'بالوزن', None, None, None, None),
    (1, 5, 'جوافة اكبر حجم - بالوزن', 24.95, 26.95, 7, 'بالوزن', None, None, None, None),
    (1, 6, 'موز بلدي اكبر حجم - بالوزن', 32.95, 37.95, 13, 'بالوزن', None, None, None, None),
    (2, 1, 'بطاطس تحمير اكبر حجم - بالوزن', 29.95, 33.95, 12, 'بالوزن', None, None, None, None),
    (2, 2, 'طماطم اكبر حجم - بالوزن', 18.95, 21.95, 14, 'بالوزن', None, None, None, None),
    (2, 3, 'بطاطا اكبر حجم - بالوزن', 8.50, 12.95, 34, 'بالوزن', None, None, None, None),
    (2, 4, 'خيار اكبر حجم - بالوزن', 27.95, 32.95, 15, 'بالوزن', None, None, None, None),
    (2, 5, 'ليمون شبكة ٥٠٠ جم', 14.95, 17.95, 17, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def store_name():
    idx = json.load(open(os.path.join(HERE, 'magazines/index.json'), encoding='utf-8'))
    for k, v in idx.items():
        if k.startswith('bim-egypt/'):
            return v['store']
    return 'بيم'


def build():
    store, out, seen = store_name(), [], {}
    for p, n, name, pr, op, pd, size, sv, su, ub, ut in R:
        seen[p] = seen.get(p, 0) + 1
        assert seen[p] == n, (p, n)
        out.append({
            'id': 'bim-fp-p%02d-%02d' % (p, n),
            'store': store, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': CAT, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su or '',
            'unitBasis': ub or '', 'unitType': ut or '',
            'unitPrice': round(pr / sv, 2) if sv else None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': list(BOX[p][n - 1]), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': pkey(name), 'availabilityNote': '', 'branchNote': '',
            'packCount': None, 'printedDiscount': pd, 'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
            'sizeNote': '',
        })
    return out


def apply_index():
    p = os.path.join(HERE, 'magazines/index.json')
    idx = json.load(open(p, encoding='utf-8'))
    idx[KEY] = {'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'pages': PAGES,
                'srcWeb': SRC_WEB, 'start': START, 'store': store_name()}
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
            print('%-14s %-46s %8s %8s pd=%-4s up=%s' % (r['id'], r['name'][:44], r['price'], r['oldPrice'], r['printedDiscount'], r['unitPrice']))
        print('total', len(rows))
