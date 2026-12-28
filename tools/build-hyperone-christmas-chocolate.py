#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر وان: عروض الشوكولاتة — الكريسماس (christmas-chocolate-offers) — ٧ صفحات، ٢٨ ديسمبر ٢٠٢٦ إلى ٧ يناير ٢٠٢٧.
المصدر: https://www.wowdeals.me/eg/hyper-one/catalogs/christmas-chocolate-offers
صفحة لكل كارت (ص٢-ص٧)، والكارت الواحد فيه أكتر من نوع بنفس السعر → صف واحد بالأسماء المطبوعة.
"""
import importlib.util, json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'hyper-one/christmas-chocolate-offers'
DIR = 'magazines/' + KEY
PAGES = 7
START, END = '2026-12-28', '2027-01-07'
DATE_TEXT = '٢٨ ديسمبر ٢٠٢٦ إلى ٧ يناير ٢٠٢٧'
SRC_WEB = 'https://www.wowdeals.me/eg/hyper-one/catalogs/christmas-chocolate-offers'
STORE = 'هايبر وان'

_spec = importlib.util.spec_from_file_location(
    'bimb', os.path.join(HERE, 'tools', 'build-bim-weekly-household.py'))
pkey = importlib.util.module_from_spec(_spec).__loader__.load_module('bimb').pkey if False else None
_mod = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_mod); pkey = _mod.pkey

BOX = {
    2: [3, 29, 79, 55],
    3: [3, 28, 80, 56],
    4: [3, 29, 79, 55],
    5: [3, 33, 79, 52],
    6: [3, 29, 79, 55],
    7: [3, 27, 70, 58],
}

# (page, name, price, oldPrice, size, sizeValue, sizeUnit, packCount, note)
CARDS = [
    (2, 'كادبوري ديري ميلك شوكولاتة مبنى نوتي كريم / ستيکي توفي ١٣٦٫٥ جم', 180.00, 244.95,
     '١٣٦.٥ جم', 0.1365, 'kg', None, 'الكيس ١٣ قطعة، النوعين بنفس السعر'),
    (3, 'ميرسي شوكولاتة فينست سيليكشن ٤٠٠ جم', 615.00, 800.00, '٤٠٠ جم', 0.4, 'kg', None, ''),
    (4, 'روشن شوكولاتة بابل بالحليب / دارك ٨٠ جم', 93.95, 134.45, '٨٠ جم', 0.08, 'kg', None,
     'النوعين بنفس السعر'),
    (5, 'لارش ميلت كيك كاكاو بصوص الشيكولاتة ٦ قطع', 45.00, 59.95, '٦ قطع', 6.0, 'pcs', 6, ''),
    (6, 'سويس فرو شوكولاتة بريميوم ٩٠ جم (أنواع)', 105.00, 125.00, '٩٠ جم', 0.09, 'kg', None,
     'دارك ألموند / ميلك ستروبيري بنفس السعر'),
    (7, 'مشروب ٥ دقائق بالشيكولاتة ٦٠ جم', 19.95, 35.95, '٦٠ جم', 0.06, 'kg', None, ''),
]


def build():
    out = []
    for p, name, pr, op, size, sv, su, pc, note in CARDS:
        ub, ut = {'kg': ('كجم', 'وزن'), 'l': ('لتر', 'حجم'), 'g': ('كجم', 'وزن'),
                  'pcs': ('قطعة', 'عدد')}[su]
        out.append({
            'id': 'hyper-one-xmas-choc-p%02d-01' % p,
            'store': STORE, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': 'شوكولاتة وحلويات', 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ub, 'unitType': ut,
            'unitPrice': round(pr / sv, 2) if sv else None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': BOX[p], 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': pkey(name), 'availabilityNote': '',
            'branchNote': '٤ فروع من هايبر وان (المتجر مش مسمّيهم)',
            'packCount': pc, 'printedDiscount': None, 'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
            'sizeNote': note,
        })
    return out


def register():
    p = os.path.join(HERE, 'magazines/index.json')
    idx = json.load(open(p, encoding='utf-8'))
    idx[KEY] = {'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'endDate': END,
                'issue': '358/278911', 'pages': PAGES, 'srcWeb': SRC_WEB,
                'start': START, 'store': STORE, 'title': 'عروض الشوكولاتة — الكريسماس'}
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(idx, ensure_ascii=False, indent=1, sort_keys=True))


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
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
            print('%-24s %-46s %8s old=%8s up=%8s box=%s' % (
                r['id'], r['name'][:44], r['price'], r['oldPrice'], r['unitPrice'], r['srcBox']))
        print('total', len(rows))
