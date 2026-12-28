#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رويال هاوس: «عرض اليوم الواحد — فراولة ٥٠٠ جم / كاجو ٢٥٠ جم» — ٢٩ ديسمبر ٢٠٢٦، صفحتين.

المصدر: https://www.wowdeals.me/eg/royal-house-supermarket/catalogs/one-day-strawberry-cashew-offer
كل صفحة كارت واحد كبير على خلفية صورة: اسم الصنف، صورة العبوة، السعر الكبير، والسعر القديم مشطوب تحته.
مفيش شارة نسبة مطبوعة ومفيش بابل «وفرت»، فـprintedDiscount وprintedSavings فاضيين وdiscountCalc محسوب.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رويال هاوس'
SLUG = 'royal-house-supermarket/one-day-strawberry-cashew-offer'
DIR = 'magazines/' + SLUG
START, END = '2026-12-29', '2026-12-29'
DATE_TEXT = 'عرض يوم واحد — ٢٩ ديسمبر ٢٠٢٦'
AVAIL = 'أو حتى نفاد الكمية'
SRC_WEB = 'https://www.wowdeals.me/eg/royal-house-supermarket/catalogs/one-day-strawberry-cashew-offer'
FRUIT = 'خضار وفاكهة'

# (page, n, name, size, price, oldPrice, category, box)
CARDS = [
    (1, 1, 'مافا فراولة ٥٠٠ جم', '٥٠٠ جم', 75.00, 89.25, FRUIT, [30, 26, 42, 64]),
    (2, 1, 'كاجو محمص/ني ٢٥٠ جم', '٢٥٠ جم', 205.00, 245.00, FRUIT, [30, 26, 42, 64]),
]

NONFOOD = set()


def parse_size(size):
    if not size:
        return None, None
    ar = str.maketrans('٠١٢٣٤٥٦٧٨٩٫', '0123456789.')
    s = size.translate(ar)
    m = re.fullmatch(r'([0-9.]+)\s*(جم|جرام|ك|كجم|كيلو|مل|لتر|ل)', s)
    if not m:
        return None, None
    v = float(m.group(1)); u = m.group(2)
    if u in ('جم', 'جرام'):
        return v, 'g'
    if u in ('ك', 'كجم', 'كيلو'):
        return v, 'kg'
    if u == 'مل':
        return v, 'ml'
    if u == 'لتر':
        return v, 'l'
    return None, None


def unit_bits(su, sv, price, cat=None):
    if not su or not sv:
        return None, None, None
    if su == 'g':
        return 'كجم', 'وزن', round(price / (sv / 1000.0), 2)
    if su == 'kg':
        return 'كجم', 'وزن', round(price / sv, 2)
    if su == 'ml':
        return 'لتر', 'حجم', round(price / (sv / 1000.0), 2)
    if su == 'l':
        return 'لتر', 'حجم', round(price / sv, 2)
    return None, None, None


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build():
    out = []
    for p, n, name, size, pr, op, cat, box in CARDS:
        sv, su = parse_size(size)
        basis, utype, uprice = unit_bits(su, sv, pr, cat)
        out.append({
            'id': 'royalhouse-od29-p%02d-%02d' % (p, n),
            'store': STORE,
            'name': name,
            'price': pr,
            'oldPrice': op,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': sv,
            'sizeUnit': su,
            'unitBasis': basis,
            'unitType': utype,
            'unitPrice': uprice,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p),
            'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': box,
            'srcWeb': SRC_WEB,
            'qtyText': '',
            'qtyBasis': 'name',
            'pricePerPiece': pr,
            'productKey': pkey(name) + '|' + re.sub(r'\s', '', size),
            'availabilityNote': AVAIL,
            'branchNote': '',
            'packCount': None,
            'printedDiscount': None,
            'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
        })
    return out


def apply_index():
    p = os.path.join(HERE, 'magazines/index.json')
    idx = json.load(open(p, encoding='utf-8'))
    idx[SLUG] = {
        'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'endDate': END, 'pages': 2,
        'srcWeb': SRC_WEB, 'start': START, 'store': STORE,
        'title': 'عرض يوم واحد فراولة وكاجو ٢٩ ديسمبر',
    }
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(idx, ensure_ascii=False, indent=1, sort_keys=True))
        f.write('\n')
    print('index key ok, entries:', len(idx))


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
        for r in rows:
            print('%-24s p%s %-34s %8s %8s unit=%s dc=%s' % (
                r['id'], r['pageNo'], r['name'], r['price'], r['oldPrice'], r['unitPrice'], r['discountCalc']))
