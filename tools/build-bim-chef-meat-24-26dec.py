#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: «عرض نهاية الأسبوع — ٣ أيام» / CHEF MEAT — ٣ صفحات.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/chef-meat-fresh-beef-offers
الغلاف مطبوع: «إبتداء من الخميس ٢٤ ديسمبر وحتى ٢٦ ديسمبر» و«عرض ٣ أيام» → ٢٤–٢٦ ديسمبر ٢٠٢٦.
كل كارت ٥٠٠ جم من شيف ميت، وعليه شارة «وفر X%» (printedDiscount) وشارة «وفر Y جنيه» (printedSavings).
الكروت اللي عليها «HOT PRICE» بدل شارة النسبة → printedDiscount فاضي.
ص٣ كارت ١: السطر الوسط في الاسم مش مقروء بدرجة كافية → شيلناه، الاسم «مفروم بقري طازج».
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = 'magazines/bim-egypt/chef-meat-fresh-beef-offers'
PAGES = 3
START = '2026-12-24'
END = '2026-12-26'
DATE_TEXT = 'من الخميس ٢٤ ديسمبر إلى ٢٦ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/chef-meat-fresh-beef-offers'
CAT = 'لحوم ودواجن وأسماك'

BOX = {
    1: [(4, 26, 44, 21), (52, 26, 44, 21), (4, 52, 44, 19), (52, 52, 44, 19), (4, 72, 44, 21), (52, 72, 44, 21)],
}
BOX[2] = BOX[3] = BOX[1]

# p, n, name, price, oldPrice, printedDiscount, printedSavings
CARDS = [
    (1, 1, 'شيف ميت لحم ضلوع بقري طازج ٥٠٠ جم', 226.95, 244.95, 7, 18),
    (1, 2, 'شيف ميت لحم مكعبات خضار بقري طازج ٥٠٠ جم', 254.75, 269.45, 5, 15),
    (1, 3, 'شيف ميت لحمة موزة بقري طازج ٥٠٠ جم', 284.75, 299.95, 5, 15),
    (1, 4, 'شيف ميت لحم انتركوته ستيك بقري طازج ٥٠٠ جم', 284.75, 299.95, 5, 15),
    (1, 5, 'شيف ميت لحم عكاوي بقري طازج ٥٠٠ جم', 284.75, 299.95, 5, 15),
    (1, 6, 'شيف ميت لحم بوفتيك بقري طازج ٥٠٠ جم', 284.75, 299.95, 5, 15),
    (2, 1, 'شيف ميت لحم مفروم اقتصادي بقري طازج ٥٠٠ جم', 209.95, 214.95, None, 5),
    (2, 2, 'شيف ميت لحم مفروم بالدسم بقري طازج ٥٠٠ جم', 228.95, 239.95, 5, 11),
    (2, 3, 'شيف ميت سجق بقري طازج بلدي - إيطالي - شرقي - مرقاز ٥٠٠ جم', 213.95, 224.95, 5, 11),
    (2, 4, 'شيف ميت برجر بقري بلدي طازج ٥٠٠ جم', 213.95, 224.95, 5, 11),
    (2, 5, 'شيف ميت لحم حواشي بلدي بقري طازج ٥٠٠ جم', 213.95, 224.95, 5, 11),
    (2, 6, 'شيف ميت عجينة كفتة بلدي بقري طازج ٥٠٠ جم', 213.95, 224.95, 5, 11),
    (3, 1, 'شيف ميت مفروم بقري طازج ٥٠٠ جم', 182.95, 194.95, 6, 12),
    (3, 2, 'شيف ميت لحمة رأس بقري طازجة ٥٠٠ جم', 159.95, 169.95, 6, 10),
    (3, 3, 'شيف ميت كرشة بقري طازج ٥٠٠ جم', 94.95, 99.95, 5, 5),
    (3, 4, 'شيف ميت كوارع بقري طازجة ٥٠٠ جم', 208.95, 219.95, 5, 11),
    (3, 5, 'شيف ميت مشكل كلاوي - قلب - كبدة بقري ٥٠٠ جم', 259.95, 269.95, None, 10),
    (3, 6, 'شيف ميت لسان بقري طازج مقطعة ٥٠٠ جم', 294.95, 316.95, 7, 22),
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
    store = store_name()
    out, seen = [], {}
    for p, n, name, pr, op, pd, ps in CARDS:
        seen[p] = seen.get(p, 0) + 1
        assert seen[p] == n, (p, n)
        b = BOX[p][n - 1]
        out.append({
            'id': 'bim-chef-p%02d-%02d' % (p, n),
            'store': store,
            'name': name,
            'price': pr,
            'oldPrice': op,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': CAT,
            'image': '',
            'size': '٥٠٠ جم',
            'sizeValue': None,
            'sizeUnit': '',
            'unitBasis': '',
            'unitType': '',
            'unitPrice': None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p),
            'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': [b[0], b[1], b[2], b[3]],
            'srcWeb': SRC_WEB,
            'qtyText': '',
            'qtyBasis': 'name',
            'pricePerPiece': pr,
            'productKey': pkey(name),
            'availabilityNote': '',
            'branchNote': '',
            'packCount': None,
            'printedDiscount': pd,
            'printedSavings': ps,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
        })
    return out


def apply_index():
    p = os.path.join(HERE, 'magazines/index.json')
    idx = json.load(open(p, encoding='utf-8'))
    idx['bim-egypt/chef-meat-fresh-beef-offers'] = {
        'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'pages': PAGES,
        'srcWeb': SRC_WEB, 'start': START, 'store': store_name(),
    }
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(idx, ensure_ascii=False, indent=1, sort_keys=True))
        f.write('\n')
    print('index key added, entries:', len(idx))


if __name__ == '__main__':
    rows = build()
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        print('already on main:', len(rows) - len(new), 'new:', len(new))
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(new), len(data)))
        apply_index()
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print('%-18s p%-2s %-46s %8s %8s pd=%s ps=%s' % (r['id'], r['pageNo'], r['name'][:44], r['price'], r['oldPrice'], r['printedDiscount'], r['printedSavings']))
