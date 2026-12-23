#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كارفور: «عروض آخر سنة» (year-end-offers) — ٣٥ صفحة.

المصدر: https://www.wowdeals.me/eg/carrefour/catalogs/year-end-offers
من ٢٣ ديسمبر إلى ٣١ ديسمبر ٢٠٢٦ (مطبوع على الغلاف).
الصفحات شبكة كروت ٤ أعمدة؛ srcBox بيتحسب من الشبكة (صف/عمود) لكل كارت.
الكارت المطبوع هو مصدر الحقيقة. مفيش سعر وحدة (سلع معلبة/أجهزة).
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'كارفور'
DIR = 'magazines/carrefour/year-end-offers'
PAGES = 35
START = '2026-12-23'
END = '2026-12-31'
DATE_TEXT = 'من ٢٣ ديسمبر إلى ٣١ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/carrefour/catalogs/year-end-offers'
SRC_JSONL = '/downloads/sb/carrefour-ye.jsonl'
COLS = 4
SINGLE = {1: [[1.5, 55, 32, 97]]}


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build():
    cards = [json.loads(l) for l in open(SRC_JSONL, encoding='utf-8') if l.strip()]
    bypage = {}
    for c in cards:
        bypage.setdefault(c['p'], []).append(c)
    out = []
    for p in sorted(bypage):
        cs = bypage[p]
        n = len(cs)
        if p in SINGLE:
            boxes = SINGLE[p]
        else:
            rows = math.ceil(n / COLS)
            h = (97.0 - 1.5) / rows
            w = (98.0 - 1.5) / COLS
            boxes = []
            for i in range(n):
                rr, cc = divmod(i, COLS)
                boxes.append([round(1.5 + cc * w, 1), round(1.5 + rr * h, 1), round(w - 0.5, 1), round(h - 0.5, 1)])
        for i, c in enumerate(cs):
            x0, y0, w, h = boxes[i]
            out.append({
                'id': 'carrefour-ye23-p%02d-%02d' % (p, i + 1),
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
                'srcBox': [x0, y0, w, h],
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
        print('dry run: %d rows over pages %s' % (len(rows), sorted({r['pageNo'] for r in rows})))
