#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""لولو: «عيد ميلاد لولو — Anniversary Offers 2» — ١٢ صفحة.

المصدر: https://www.wowdeals.me/eg/lulu/catalogs/anniversary-offers-2
ص١ غلاف، والباقي كروت. الكارت المطبوع هو مصدر الحقيقة.
كل الصفحات عليها شريط «عروض حصرية للثلاثة فروع فقط» (لولو امريال بلازا ١١،
لولو بارك مول ٥، لولو التجمع الخامس ١) → branchNote على كل صف.
مفيش نسب خصم مطبوعة محسوبة هنا (الكارت بيطبع «وفر X%») → printedDiscount فاضي،
وdiscountCalc محسوب. مفيش سعر وحدة (مش سلع مقاسة بالوزن في السعر).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'لولو'
DIR = 'magazines/lulu/anniversary-offers-2'
PAGES = 12
START = '2026-12-23'
END = '2026-12-29'
DATE_TEXT = 'من ٢٣ ديسمبر إلى ٢٩ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/lulu/catalogs/anniversary-offers-2'
SRC_JSONL = '/downloads/sb/lulu-ann.jsonl'
BOX = {2: [[1.5, 1.5, 49, 57], [50, 1.5, 98, 57], [1.5, 58, 33, 97], [34, 58, 65, 97], [66, 58, 98, 97]], 3: [[1.5, 1.5, 49, 56], [50, 1.5, 98, 56], [1.5, 57, 33, 97], [34, 57, 65, 97], [66, 57, 98, 97]], 4: [[1.5, 1.5, 49, 56], [50, 1.5, 98, 56], [1.5, 57, 49, 97], [50, 57, 71, 97], [72, 57, 98, 97]], 5: [[1.5, 1.5, 33, 48], [34, 1.5, 65, 48], [66, 1.5, 98, 48], [1.5, 49, 33, 97], [34, 49, 65, 97], [66, 49, 98, 97]], 6: [[1.5, 1.5, 49, 48], [50, 1.5, 98, 48], [1.5, 49, 33, 97], [34, 49, 65, 97], [66, 49, 98, 97]], 7: [[1.5, 1.5, 49, 48], [50, 1.5, 98, 48], [1.5, 49, 49, 97], [50, 49, 98, 97]], 8: [[1.5, 1.5, 49, 48], [50, 1.5, 98, 48], [50, 49, 98, 97]], 9: [[1.5, 1.5, 33, 48], [34, 1.5, 65, 48], [66, 1.5, 98, 48], [1.5, 49, 21, 97], [22, 49, 41, 97], [42, 49, 61, 97], [62, 49, 79, 97], [80, 49, 98, 97]], 10: [[1.5, 1.5, 49, 48], [50, 1.5, 98, 48], [50, 49, 98, 97]], 11: [[1.5, 1.5, 17, 48], [18, 1.5, 33, 48], [34, 1.5, 49, 48], [50, 1.5, 65, 48], [66, 1.5, 81, 48], [82, 1.5, 98, 48], [1.5, 49, 33, 97], [34, 49, 65, 97], [66, 49, 81, 97]], 12: [[1.5, 1.5, 49, 48], [50, 1.5, 98, 48], [50, 49, 98, 97]]}
BRANCH = 'عرض حصري للثلاثة فروع فقط (لولو امريال بلازا · لولو بارك مول · لولو التجمع الخامس)'


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build():
    out, seen = [], {}
    for line in open(SRC_JSONL, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        c = json.loads(line)
        p = c['p']
        seen[p] = seen.get(p, 0) + 1
        n = seen[p]
        out.append({
            'id': 'lulu-ann23-p%02d-%02d' % (p, n),
            'store': STORE,
            'name': c['n'],
            'price': c['pr'],
            'oldPrice': c['op'],
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': c['cat'],
            'image': '',
            'size': c.get('s') or '',
            'sizeValue': None,
            'sizeUnit': '',
            'unitBasis': '',
            'unitType': '',
            'unitPrice': None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p),
            'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': [BOX[p][n-1][0], BOX[p][n-1][1], round(BOX[p][n-1][2]-BOX[p][n-1][0],1), round(BOX[p][n-1][3]-BOX[p][n-1][1],1)],
            'srcWeb': SRC_WEB,
            'qtyText': '',
            'qtyBasis': 'name',
            'pricePerPiece': c['pr'],
            'productKey': pkey(c['n']),
            'availabilityNote': c.get('note') or '',
            'branchNote': BRANCH,
            'packCount': None,
            'printedDiscount': None,
            'printedSavings': None,
            'discountCalc': round((c['op'] - c['pr']) * 100.0 / c['op'], 1) if c.get('op') else None,
        })
    return out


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
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print('%-20s p%-3s %-46s %9s %9s' % (r['id'], r['pageNo'], r['name'][:44], r['price'], r['oldPrice']))
