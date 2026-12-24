#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: «عرض نهاية الأسبوع — ٢ يوم» احتياجات البيت (زيوت · سمن · مكرونة · أرز) — صفحة واحدة.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/two-day-pantry-essentials
الغلاف مطبوع: «إبتداءً من الجمعة ٢٥ ديسمبر وحتى ٢٦ ديسمبر» + «٢ يوم» → ٢٥–٢٦ ديسمبر ٢٠٢٦.
البادج اللي بيخالف السعرين (صولي ٥٪ مقابل ٤٪ فعلي، الضحى ١٥٪ مقابل ١٣٪) مش مسجل كـprintedDiscount
— السعرين هما اللي بيتحفظوا والبادج في sizeNote.
«هندي زيت خليط الذرة» مفيش حجم مطبوع → الحجم فاضي.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'bim-egypt/two-day-pantry-essentials'
DIR = 'magazines/' + KEY
PAGES = 1
START, END = '2026-12-25', '2026-12-26'
DATE_TEXT = 'من الجمعة ٢٥ ديسمبر إلى ٢٦ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/two-day-pantry-essentials'

BOX = [(2, 12, 47, 34), (51, 12, 47, 34),
       (2, 47, 23, 23), (25, 47, 24, 23), (49, 47, 24, 23), (73, 47, 24, 23),
       (2, 70, 42, 24), (45, 70, 33, 24)]

R = [
    ('حلوة زيت خليط ٤,٥ لتر', 406.95, 428.50, 5, '٤,٥ لتر', 4500, 'ml', 'لتر', 'حجم', 'زيوت وسمن', ''),
    ('روابي سمن نباتي ١,٥ كجم', 189.95, 201.46, 6, '١,٥ كجم', 1500, 'g', 'كجم', 'وزن', 'زيوت وسمن', ''),
    ('صولي زيت دوار الشمس ٧٠٠ مل', 69.75, 72.75, None, '٧٠٠ مل', 700, 'ml', 'لتر', 'حجم', 'زيوت وسمن',
     'البادج مطبوع «وفر ٥٪ ٣ ج.م» والفرق بين السعرين ٤٪ — السعرين هما المعتمدين'),
    ('هندي زيت خليط الذرة', 89.95, 97.45, 8, '', None, '', '', '', 'زيوت وسمن',
     'الحجم مش مطبوع على الكارت — سايب فاضي'),
    ('حلوة زيت خليط ١ لتر', 66.95, 73.50, 9, '١ لتر', 1000, 'ml', 'لتر', 'حجم', 'زيوت وسمن', ''),
    ('حلوة زيت خليط ٢,٥ لتر', 206.95, 215.95, 4, '٢,٥ لتر', 2500, 'ml', 'لتر', 'حجم', 'زيوت وسمن', ''),
    ('كارفيلا مكرونة انواع ١ كجم', 28.95, 31.25, 7, '١ كجم', 1000, 'g', 'كجم', 'وزن', 'مكرونة وأرز ودقيق', ''),
    ('الضحى ارز ١ كجم', 34.95, 40.50, None, '١ كجم', 1000, 'g', 'كجم', 'وزن', 'مكرونة وأرز ودقيق',
     'البادج مطبوع «وفر ١٥٪ ٥,٥٥ ج.م» والفرق بين السعرين ١٣٪ — السعرين هما المعتمدين'),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def store_name():
    idx = json.load(open(os.path.join(HERE, 'magazines/index.json'), encoding='utf-8'))
    for k, v in idx.items():
        if k.startswith('bim-egypt/'):
            return v['store']
    return 'بيم'


def unit_price(pr, sv, ub):
    if not sv:
        return None
    if ub in ('لتر', 'كجم'):
        return round(pr / (sv / 1000.0), 2)
    return round(pr / sv, 2)


def build():
    store, out = store_name(), []
    for i, (name, pr, op, pd, size, sv, su, ub, ut, cat, sn) in enumerate(R, 1):
        out.append({
            'id': 'bim-2dpe-p01-%02d' % i,
            'store': store, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su or '',
            'unitBasis': ub or '', 'unitType': ut or '',
            'unitPrice': unit_price(pr, sv, ub),
            'alsoAt': [],
            'srcPage': '%s/p01' % DIR, 'pageNo': 1,
            'flyerFile': '%s/p01.jpg' % DIR,
            'srcBox': list(BOX[i - 1]), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': pkey(name), 'availabilityNote': '', 'branchNote': '',
            'packCount': None, 'printedDiscount': pd, 'printedSavings': None,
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
            print('%-16s %-40s %8s %8s pd=%-4s up=%s' % (r['id'], r['name'][:38], r['price'], r['oldPrice'], r['printedDiscount'], r['unitPrice']))
        print('total', len(rows))
