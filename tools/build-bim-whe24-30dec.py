#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: «عرض الأسبوع — احتياجات البيت» (weekly-home-essentials) — ٣ صفحات.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/weekly-home-essentials
الغلاف مكتوب «الخميس ٢٤ ديسمبر» و«عرض الأسبوع» → البداية ٢٤ ديسمبر والنهاية ٣٠ ديسمبر.
الكارت المطبوع هو مصدر الحقيقة. مفيش سعر قديم مطبوع على الكروت → oldPrice فاضي،
وprintedDiscount وdiscountCalc فاضيين. مفيش سعر وحدة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيم'
DIR = 'magazines/bim/weekly-home-essentials'
PAGES = 3
START = '2026-12-24'
END = '2026-12-30'
DATE_TEXT = 'من ٢٤ ديسمبر إلى ٣٠ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/weekly-home-essentials'
SRC_JSONL = '/downloads/sb/bim-whe.jsonl'
BOX = {
    1: [[1.5,1.5,49,28],[50,1.5,98,28],[1.5,29,33,62],[34,29,65,62],[1.5,63,33,97],[34,63,65,97],[66,29,98,97]],
    2: [[1.5,1.5,20,30],[21,1.5,40,30],[41,1.5,60,30],[61,1.5,80,30],[81,1.5,98,30],[1.5,31,33,62],[34,31,65,62],[1.5,63,33,97],[34,63,65,97],[66,31,98,97]],
    3: [[1.5,1.5,33,25],[34,1.5,65,25],[66,1.5,98,25],[1.5,26,33,45],[34,26,65,45],[66,26,98,45],[34,46,65,75],[66,46,98,75],[1.5,76,33,97],[34,76,65,97],[66,76,98,97]],
}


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
        x0, y0, x1, y1 = BOX[p][n-1]
        out.append({
            'id': 'bim-whe24-p%02d-%02d' % (p, n),
            'store': STORE,
            'name': c['n'],
            'price': c['pr'],
            'oldPrice': c.get('op'),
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
            'srcBox': [x0, y0, round(x1-x0, 1), round(y1-y0, 1)],
            'srcWeb': SRC_WEB,
            'qtyText': '',
            'qtyBasis': 'name',
            'pricePerPiece': c['pr'],
            'productKey': pkey(c['n']),
            'availabilityNote': '',
            'branchNote': None,
            'packCount': None,
            'printedDiscount': None,
            'printedSavings': None,
            'discountCalc': None,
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
            print('%-20s p%-3s %-46s %7s' % (r['id'], r['pageNo'], r['name'][:44], r['price']))
