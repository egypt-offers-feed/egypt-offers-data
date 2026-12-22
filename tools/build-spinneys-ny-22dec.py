#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""سبينس: «new-year-offers» — ٢١ ديسمبر ٢٠٢٦ إلى ٥ يناير ٢٠٢٧، ٨٣ صفحة.

المصدر: https://www.wowdeals.me/eg/spinneys-egypt/catalogs/new-year-offers
الصفحة نفسها: published 2026-12-21، expiration_time 2027-01-05،
«available from December 21st to January 5th at 31 of their branches».
الغلاف ص١: «21 December to 5 January | من ٢١ ديسمبر حتى ٥ يناير».

الكروت مقروءة من ملف الاستخراج p01-20.jsonl (كارت لكل سطر).
كل صفحة فيها بوكس برومو أعلى الشمال («توفير فوق التوفير +١٠٪») — مش كارت منتج.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'سبينس'
SLUG = 'spinneys-egypt/new-year-offers'
DIR = 'magazines/' + SLUG
START, END = '2026-12-21', '2027-01-05'
DATE_TEXT = 'من ٢١ ديسمبر إلى ٥ يناير ٢٠٢٧'
AVAIL = ''
SRC_WEB = 'https://www.wowdeals.me/eg/spinneys-egypt/catalogs/new-year-offers'
SRC_JSONL = '/downloads/sb/spinneys/p01-20.jsonl'


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for line in open(SRC_JSONL, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        c = json.loads(line)
        pr, op = c['pr'], c.get('op')
        sv, su = c.get('sv'), c.get('su') or ''
        ub, ut = c.get('ub') or '', c.get('ut') or ''
        up = None
        if sv and not c.get('nup'):
            up = round(pr * 1000.0 / sv, 2) if su in ('g', 'ml') else round(pr / sv, 2)
        row = {
            'id': 'spinneys-ny-p%02d-%02d' % (c['p'], c['i']),
            'store': STORE,
            'name': c['n'],
            'price': pr,
            'oldPrice': op,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': c['c'],
            'image': '',
            'size': c.get('s') or '',
            'sizeValue': sv,
            'sizeUnit': su,
            'unitBasis': ub,
            'unitType': ut,
            'unitPrice': up,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, c['p']),
            'pageNo': c['p'],
            'flyerFile': '%s/p%02d.jpg' % (DIR, c['p']),
            'srcBox': c['box'],
            'srcWeb': SRC_WEB,
            'printedDiscount': None,
            'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
            'availabilityNote': AVAIL,
            'productKey': pkey(c['n'], c.get('s') or ''),
        }
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        print('already on main:', len(rows) - len(new), 'new:', len(new))
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print('%-22s p%-3s %-40s %8s %8s sv=%-6s up=%-8s %s' %
                  (r['id'], r['pageNo'], r['name'][:38], r['price'], r['oldPrice'],
                   r['sizeValue'], r['unitPrice'], r['category']))
