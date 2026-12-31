#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: «عرض نهاية الأسبوع» — شيف ميت لحوم بلدي — صفحتان، ١٨ صف.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/chef-meat-weekend-fresh-beef-offers
الغلاف مطبوع: «عرض نهاية الأسبوع — من الخميس ٣١ ديسمبر حتى ٢ يناير» → ٣١ ديسمبر ٢٠٢٦ – ٢ يناير ٢٠٢٧.
كل الكروت مطبوع عليها ٥٠٠ جم ما عدا «لسان بقري اقطعه» (مفيش مقاس مطبوع)."""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'bim-egypt/chef-meat-weekend-fresh-beef-offers'
DIR = 'magazines/' + KEY
PAGES = 2
START, END = '2026-12-31', '2027-01-02'
DATE_TEXT = 'من الخميس ٣١ ديسمبر حتى ٢ يناير'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/chef-meat-weekend-fresh-beef-offers'
CAT = 'لحوم ودواجن وأسماك'
TITLE = 'عرض نهاية الأسبوع — شيف ميت لحوم بلدي'

BOX = {
    1: [(2, 16.5, 30, 25.5), (34, 16.5, 30, 25.5), (66, 16.5, 31, 25.5), (2, 43, 47, 16.5), (51, 43, 47, 16.5), (2, 59.5, 47, 21.5), (51, 59.5, 47, 21.5), (2, 81, 47, 16.5), (51, 81, 47, 16.5)],
    2: [(2, 16.5, 30, 25.5), (34, 16.5, 30, 25.5), (66, 16.5, 31, 25.5), (2, 43, 47, 16.5), (51, 43, 47, 16.5), (2, 59.5, 47, 21.5), (51, 59.5, 47, 21.5), (2, 81, 47, 16.5), (51, 81, 47, 16.5)],
}

# p, n, name, price, old, printedDiscount, printedSavings, size, sizeValue, sizeUnit, unitBasis, unitType
R = [
    (1, 1, 'شيف ميت لحم ضلوع بقري طازج ٥٠٠ جم', 226.95, 244.95, 7, 18, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (1, 2, 'شيف ميت لحم مكعبات خضار بقري طازج ٥٠٠ جم', 254.25, 269.45, 6, 15, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (1, 3, 'شيف ميت لسان بقري طازج اقطعه', 294.95, 316.95, 7, 22, '', None, None, None, None),
    (1, 4, 'شيف ميت لحم مفروم بالدسم بقري طازج ٥٠٠ جم', 228.95, 239.95, 5, 11, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (1, 5, 'شيف ميت لحم مفروم اقتصادي بقري طازج ٥٠٠ جم', 209.95, 214.95, None, 5, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (1, 6, 'شيف ميت لحم موزة بقري طازج ٥٠٠ جم', 284.5, 299.95, 6, None, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (1, 7, 'شيف ميت لحم انتركوته ستيك بقري طازج ٥٠٠ جم', 284.5, 299.95, 6, None, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (1, 8, 'شيف ميت لحم عكاوي بقري طازج ٥٠٠ جم', 284.5, 299.95, 6, None, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (1, 9, 'شيف ميت لحم بوفتيك بقري طازج ٥٠٠ جم', 284.5, 299.95, 6, None, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (2, 1, 'شيف ميت لحم راس بقري طازج ٥٠٠ جم', 159.5, 169.95, 6, 10.5, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (2, 2, 'شيف ميت كوارع بقري طازجة ٥٠٠ جم', 208.95, 219.95, 5, 11, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (2, 3, 'شيف ميت لحم مشكل كبدة - قلب - كلاوي بقري ٥٠٠ جم', 259.95, 269.95, None, 10, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (2, 4, 'شيف ميت سجق بقري بلدي طازج شرقي - ايطالي - مرقاز ٥٠٠ جم', 213.95, 224.95, 5, 11, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (2, 5, 'شيف ميت برجر بقري بلدي طازج ٥٠٠ جم', 213.95, 224.95, 5, 11, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (2, 6, 'شيف ميت لحم حواشي بلدي بقري طازج ٥٠٠ جم', 213.95, 224.95, 5, 11, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (2, 7, 'شيف ميت كفتة بلدي بقري طازج ٥٠٠ جم', 213.95, 224.95, 5, 11, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (2, 8, 'شيف ميت كرشة بقري طازج ٥٠٠ جم', 94.95, 99.95, 5, 5, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
    (2, 9, 'شيف ميت ممبار بقري طازج منظف ٥٠٠ جم', 182.95, 194.95, 6, 12, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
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
    for p, n, name, pr, op, pd, ps, size, sv, su, ub, ut in R:
        seen[p] = seen.get(p, 0) + 1
        assert seen[p] == n, (p, n)
        out.append({
            'id': 'bim-cmw' + '-p%02d-%02d' % (p, n),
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
            'packCount': None, 'printedDiscount': pd, 'printedSavings': ps,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
            'sizeNote': '',
        })
    return out


def apply_index():
    p = os.path.join(HERE, 'magazines/index.json')
    idx = json.load(open(p, encoding='utf-8'))
    idx[KEY] = {'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'endDate': END, 'pages': PAGES,
                 'srcWeb': SRC_WEB, 'start': START, 'store': store_name(), 'title': TITLE}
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
            d = r['discountCalc']
            flag = ''
            if r['printedDiscount'] is not None and d is not None and abs(r['printedDiscount'] - d) > 1:
                flag += ' PD_MISMATCH'
            if r['printedSavings'] is not None and r['oldPrice'] and abs(r['printedSavings'] - (r['oldPrice'] - r['price'])) > 0.5:
                flag += ' PS_MISMATCH'
            print('%-14s %-52s %8s %8s pd=%-4s ps=%-5s up=%s%s' % (r['id'], r['name'][:50], r['price'], r['oldPrice'], r['printedDiscount'], r['printedSavings'], r['unitPrice'], flag))
        print('total', len(rows))
