#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: «عرض نهاية الأسبوع — ٢ يوم» بيض أبيض بيلي بيلي ٣٠ بيضة — صفحة واحدة.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/two-day-bili-bili-white-eggs-offer
الغلاف مطبوع: «عرض لمدة يومين — الجمعة ٢٥ ديسمبر» + «٢ يوم / ٤٨ ساعة» → ٢٥–٢٦ ديسمبر ٢٠٢٦.
البادج «وفر ١٢٪» مطابق للفرق بين السعرين (١١.٨٪) → printedDiscount = 12.
وزن الطبق «١٨٠٠–٢٠٠٠ جم» مطبوع على العلبة ومش على الكارت → في sizeNote، والحجم المسجل ٣٠ بيضة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'bim-egypt/two-day-bili-bili-white-eggs-offer'
DIR = 'magazines/' + KEY
PAGES = 1
START, END = '2026-12-25', '2026-12-26'
DATE_TEXT = 'من الجمعة ٢٥ ديسمبر إلى ٢٦ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/two-day-bili-bili-white-eggs-offer'
BOX = (8, 8, 84, 74)

R = [
    ('بيلي بيلي بيض ابيض ٣٠ بيضة', 128.95, 146.25, 12, '٣٠ بيضة', 30, 'pcs', 'قطعة', 'عدد',
     'ألبان وأجبان', 'وزن الطبق على العلبة ١٨٠٠–٢٠٠٠ جم (مش مطبوع على الكارت)'),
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
    store, out = store_name(), []
    for i, (name, pr, op, pd, size, sv, su, ub, ut, cat, sn) in enumerate(R, 1):
        out.append({
            'id': 'bim-2dbp-p01-%02d' % i,
            'store': store, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ub, 'unitType': ut,
            'unitPrice': round(pr / sv, 2) if sv else None,
            'alsoAt': [],
            'srcPage': '%s/p01' % DIR, 'pageNo': 1,
            'flyerFile': '%s/p01.jpg' % DIR,
            'srcBox': list(BOX), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': pkey(name), 'availabilityNote': '', 'branchNote': '',
            'packCount': 30, 'printedDiscount': pd, 'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
            'sizeNote': sn,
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
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['printedDiscount'], r['unitPrice'])
