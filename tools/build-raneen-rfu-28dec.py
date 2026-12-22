#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: «عروض يناير وأكثر — الأثاث» (year-end-furniture-deals) — ٤٥ صفحة.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/year-end-furniture-deals
صفحة المصدر: published 2026-12-24، expiration 2026-12-28.
ص١ غلاف، وص٢–ص٤٥ كارت لكل صفحة (وص٣/٤/٦/٨/١٣/١٨ كارتين في الصفحة).
الكارت المطبوع هو مصدر الحقيقة. مفيش نسب خصم مطبوعة → printedDiscount فاضي،
وdiscountCalc محسوب من السعرين. الأثاث مش سلعة مقاسة بالوزن → مفيش سعر وحدة.

MERGES: كروت هي نفس المنتج بنفس السعر والمقاس في صف موجود بالفعل (كتالوجات
٢٠ و٢٢ ديسمبر) → مش صف جديد، بنمدد تاريخ الصف القديم لـ ٢٨ ديسمبر.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
KEY = 'raneen/year-end-furniture-deals'
DIR = 'magazines/raneen/year-end-furniture-deals'
PAGES = 45
START = '2026-12-24'
END = '2026-12-28'
DATE_TEXT = 'من ٢٤ ديسمبر إلى ٢٨ ديسمبر ٢٠٢٦'
END_TYPE = 'date'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/year-end-furniture-deals'
SRC_JSONL = '/downloads/sb/raneen-fu.jsonl'

SINGLE = [1.5, 1.5, 97.0, 97.0]
LEFT = [1.0, 7.0, 47.5, 40.0]
RIGHT = [50.5, 7.0, 47.5, 40.0]
TWO_CARD_PAGES = (3, 4, 6, 8, 13, 18)

# (صفحة, ترتيب الكارت في الصفحة) -> id الصف القديم
MERGES = {
    (2, 0): 'raneen-furn-p39-01',
    (4, 0): 'raneen-frm20-p18b',
    (5, 0): 'raneen-furn-p41-01',
    (6, 0): 'raneen-frm20-p21',
    (6, 1): 'raneen-frm20-p18a',
    (7, 0): 'raneen-frm20-p17',
    (9, 0): 'raneen-furn-p35-01',
    (12, 0): 'raneen-frm20-p12a',
    (13, 0): 'raneen-frm20-p16a',
    (18, 0): 'raneen-furn-p27-01',
    (22, 0): 'raneen-furn-p23-01',
    (27, 0): 'raneen-furn-p02-01',
    (36, 0): 'raneen-frm20-p07',
}


def srcbox(p, idx):
    if p in TWO_CARD_PAGES:
        return list(LEFT if idx == 0 else RIGHT)
    return list(SINGLE)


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
            'id': 'raneen-rfu-p%02d-%02d' % (p, n),
            'store': STORE,
            'name': c['n'],
            'price': c['pr'],
            'oldPrice': c['op'],
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': END_TYPE,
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
            'srcBox': srcbox(p, n - 1),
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


def patch(rows_data, merged):
    by = {r['id']: r for r in rows_data}
    changed = []
    for rid, p, name, pr, op in merged:
        r = by[rid]
        if r['endDate'] < END:
            old = r['endDate']
            r['endDate'] = END
            if r.get('startDate') == '2026-12-22':
                r['dateText'] = 'من ٢٢ ديسمبر إلى ٢٨ ديسمبر ٢٠٢٦'
            else:
                r['dateText'] = 'من ٢٠ ديسمبر إلى ٢٨ ديسمبر ٢٠٢٦'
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
            print('  %s %s -> %s  (%s %s)' % c)
    else:
        print('dry run: %d new rows, %d merged into old rows' % (len(rows), len(merged)))
        for r in rows:
            print('%-18s p%-3s %-56s %7s %7s' % (r['id'], r['pageNo'], r['name'][:54], r['price'], r['oldPrice']))
        for m in merged:
            print('MERGE %-20s <- p%02d %s %s/%s' % m)
