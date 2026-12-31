#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: «عرض نهاية الأسبوع» — ألبان وأجبان — صفحة واحدة، ٨ صف.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/weekend-dairy-cheese-offers
الغلاف مطبوع: «عرض نهاية الأسبوع — من الخميس ٣١ ديسمبر حتى ٢ يناير».
كروت كتير مطبوع عليها «اكبر حجم» بدل الوزن → المقاس فاضي ومفيش سعر وحدة."""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'bim-egypt/weekend-dairy-cheese-offers'
DIR = 'magazines/' + KEY
PAGES = 1
START, END = '2026-12-31', '2027-01-02'
DATE_TEXT = 'من الخميس ٣١ ديسمبر حتى ٢ يناير'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/weekend-dairy-cheese-offers'
CAT = 'ألبان وأجبان'
TITLE = 'عرض نهاية الأسبوع — ألبان وأجبان'

BOX = {
    1: [(2, 12.5, 29, 29), (32, 12.5, 34, 29), (66.5, 12.5, 31.5, 29), (2, 41.5, 40, 20.5), (43, 41.5, 42, 20.5), (2, 62, 40, 16), (43, 62, 42, 16), (2, 78, 62, 17.5)],
}

# p, n, name, price, old, printedDiscount, printedSavings, size, sizeValue, sizeUnit, unitBasis, unitType
R = [
    (1, 1, 'دومتي كلاسيك جبنة فيتا انواع - اكبر حجم', 90.95, 106.45, 15, None, '', None, None, None, None),
    (1, 2, 'دومتي بلس جبنة فيتا انواع - اكبر حجم', 105.95, 109.95, None, None, '', None, None, None, None),
    (1, 3, 'جبنيتي جبنة فيتا', 38.95, 45.95, 15, 7, '', None, None, None, None),
    (1, 4, 'رويال اس سمن طبيعي جاموسي / بقري اكبر حجم', 419.95, 444.95, 6, 25, '', None, None, None, None),
    (1, 5, 'جهينة حليب كامل الدسم ١ لتر', 41.95, 47.95, 13, 6, '١ لتر', 1000, 'ml', 'لتر', 'حجم'),
    (1, 6, 'دانجو حليب انواع كامل', 10.95, 12.5, 13, 2, '', None, None, None, None),
    (1, 7, 'دانون زبادي طبيعي ١٠٥ جم - ٤ علب', 46.95, 49.95, 6, None, '١٠٥ جم - ٤ علب', None, None, None, None),
    (1, 8, 'نيدو حليب مجفف كامل الدسم ٥٠٠ جم', 221.95, 224.95, None, None, '٥٠٠ جم', 0.5, 'kg', 'كجم', 'وزن'),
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
            'id': 'bim-wdc' + '-p%02d-%02d' % (p, n),
            'store': store, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': CAT, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su or '',
            'unitBasis': ub or '', 'unitType': ut or '',
            'unitPrice': (round(pr / (sv / 1000.0), 2) if su == 'ml' else round(pr / sv, 2)) if sv else None,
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
