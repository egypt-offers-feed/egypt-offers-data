#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: «عروض يناير وأكثر — الديكور المنزلي» (year-end-home-decor-deals) — ٤٢ صفحة.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/year-end-home-decor-deals
صفحة المصدر: published 2026-12-24، expiration 2026-12-26.
ص١ غلاف، ص٣٨ صفحة «خصم ٢٠٪ على الهدايا» مفيش كارت بسعر، والباقي كارت لكل صفحة.
الكارت المطبوع هو مصدر الحقيقة. مفيش نسب خصم مطبوعة → printedDiscount فاضي،
وdiscountCalc محسوب. مفيش سعر وحدة (مش سلع مقاسة بالوزن).

MERGES: كروت هي نفس المنتج بنفس السعر والمقاس في كتالوج ٢٠ ديسمبر (raneen-hd20-*)
→ مش صف جديد، بنمدد تاريخ الصف القديم لـ ٢٦ ديسمبر.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
KEY = 'raneen/year-end-home-decor-deals'
DIR = 'magazines/raneen/year-end-home-decor-deals'
PAGES = 42
START = '2026-12-24'
END = '2026-12-26'
DATE_TEXT = 'من ٢٤ ديسمبر إلى ٢٦ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/year-end-home-decor-deals'
SRC_JSONL = '/downloads/sb/raneen-hd.jsonl'

MERGES = {
    (9, 0): 'raneen-hd20-p16',
    (25, 0): 'raneen-hd20-p21',
    (26, 0): 'raneen-hd20-p27',
    (39, 0): 'raneen-hd20-p40',
}


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build():
    out, seen, merged = [], {}, []
    for line in open(SRC_JSONL, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        c = json.loads(line)
        p = c['p']
        seen[p] = seen.get(p, 0) + 1
        n = seen[p]
        tgt = MERGES.get((p, n - 1))
        if tgt:
            merged.append((tgt, p, c['n'], c['pr'], c['op']))
            continue
        out.append({
            'id': 'raneen-hd24-p%02d-%02d' % (p, n),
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
            'srcBox': [1.5, 1.5, 97.0, 97.0],
            'srcWeb': SRC_WEB,
            'qtyText': '',
            'qtyBasis': 'name',
            'pricePerPiece': c['pr'],
            'productKey': pkey(c['n']),
            'availabilityNote': '',
            'branchNote': None,
            'printedDiscount': None,
            'printedSavings': None,
            'discountCalc': round((c['op'] - c['pr']) * 100.0 / c['op'], 1) if c.get('op') else None,
        })
    return out, merged


def patch(data, merged):
    by = {r['id']: r for r in data}
    changed = []
    for rid, p, name, pr, op in merged:
        r = by[rid]
        if r['endDate'] < END:
            old = r['endDate']
            r['endDate'] = END
            r['dateText'] = 'من ٢٠ ديسمبر إلى ٢٦ ديسمبر ٢٠٢٦'
            changed.append((rid, old, r['endDate'], name, pr))
    return changed


if __name__ == '__main__':
    rows, merged = build()
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        print('already on main:', len(rows) - len(new), 'new:', len(new))
        data.extend(new)
        changed = patch(data, merged)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(new), len(data)))
        print('merged cards:', len(merged), 'old rows dated:', len(changed))
        for c in changed:
            print('  %s %s -> %s (%s %s)' % c)
    else:
        print('dry run: %d new rows, %d merged' % (len(rows), len(merged)))
        for r in rows:
            print('%-20s p%-3s %-52s %7s %7s' % (r['id'], r['pageNo'], r['name'][:50], r['price'], r['oldPrice']))
        for m in merged:
            print('MERGE %-20s <- p%02d %s %s/%s' % m)
