#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: «عرض لمدة يوم واحد — الثلاثاء ٢٩ ديسمبر» / CHEF MEAT — ٨ صفحات، كارت في كل صفحة.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/chef-meat-one-day-offer
الغلاف مطبوع: «عرض لمدة يوم واحد — الثلاثاء ٢٩ ديسمبر» و«1 DAYS عرض لمدة ٢٤ ساعه» → ٢٩ ديسمبر ٢٠٢٦ بس.
كل كارت شيف ميت ٥٠٠ جم، وعليه شارة نسبة (printedDiscount) وبابل «وفر X جنيه» (printedSavings).

ص٦ (لحمة مفرومة اقتصادي): البطاقة مطبوعة «٥٪» لكن الفرق الحقيقي ٢١٩٫٩٥ → ٢٠٤٫٩٥ = ١٥ جنيه = ٦٫٨٪،
فالنسبة اتسابت فاضية (فرق أكبر من نقطة) والبابل «وفر ١٥ جنيه» متطابق فاتسجل.
الحجم المطبوع «٥٠٠ جم» بنقط مكان جزء من الأرقام زي باقي كتالوجات شيف ميت — مفيش سعر وحدة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = 'magazines/bim-egypt/chef-meat-one-day-offer'
PAGES = 8
START = '2026-12-29'
END = '2026-12-29'
DATE_TEXT = 'الثلاثاء ٢٩ ديسمبر ٢٠٢٦ — عرض لمدة يوم واحد'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/chef-meat-one-day-offer'
CAT = 'لحوم ودواجن وأسماك'

BOX = [10.0, 9.0, 80.0, 74.0]

# p, name, price, oldPrice, printedDiscount, printedSavings
CARDS = [
    (1, 'شيف ميت لحمة موزة ٥٠٠ جم', 279.95, 299.95, 7, 20),
    (2, 'شيف ميت مكعبات لحم خضار - ٥٠٠ جم', 249.95, 269.45, 7, 19.5),
    (3, 'شيف ميت لحم ضلوع بقري - ٥٠٠ جم', 224.95, 244.95, 8, 20),
    (4, 'شيف ميت عجينة كفتة ٥٠٠ جم', 209.95, 224.95, 7, 15),
    (5, 'شيف ميت لحمة حواشي ٥٠٠ جم', 209.95, 224.95, 7, 15),
    (6, 'شيف ميت لحمة مفرومة اقتصادي - ٥٠٠ جم', 204.95, 219.95, None, 15),
    (7, 'شيف ميت لحمة مفرومة بالدسم - ٥٠٠ جم', 224.95, 239.95, 6, 15),
    (8, 'شيف ميت برجر بقري ٥٠٠ جم', 209.95, 224.95, 7, 15),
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
    out = []
    for p, name, pr, op, pd, ps in CARDS:
        out.append({
            'id': 'bim-chef1d-p%02d-01' % p,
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
            'srcBox': list(BOX),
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
    idx['bim-egypt/chef-meat-one-day-offer'] = {
        'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'pages': PAGES,
        'srcWeb': SRC_WEB, 'start': START, 'store': store_name(),
        'title': 'شيف ميت — عرض لمدة يوم واحد ٢٩ ديسمبر',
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
            print('%-20s p%-2s %-44s %8s %8s pd=%s ps=%s' % (r['id'], r['pageNo'], r['name'][:42],
                                                            r['price'], r['oldPrice'],
                                                            r['printedDiscount'], r['printedSavings']))
