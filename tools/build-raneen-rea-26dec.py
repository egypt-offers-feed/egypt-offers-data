#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: «عروض يناير وأكثر — الأجهزة الكهربائية» (year-end-electrical-appliance-deals) — ٧ صفحات.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/year-end-electrical-appliance-deals
صفحة المصدر: published 2026-12-24، expiration 2026-12-26.
ص١ غلاف + ٤ كروت، وص٢–ص٧ شبكة ٣ كروت في الصف (٣ أو ٤ صفوف).
كل كارت: الاسم والمواصفات، والسعر القديم في بادج أصفر مشطوب جنب السعر الجديد في بادج أحمر.

الكارت المطبوع هو مصدر الحقيقة. مفيش نسب خصم مطبوعة → printedDiscount فاضي،
وdiscountCalc محسوب من السعرين. الأجهزة مش سلعة مقاسة بالوزن → مفيش سعر وحدة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
KEY = 'raneen/year-end-electrical-appliance-deals'
DIR = 'magazines/raneen/year-end-electrical-appliance-deals'
PAGES = 7
START = '2026-12-24'
END = '2026-12-26'
DATE_TEXT = 'من ٢٤ ديسمبر إلى ٢٦ ديسمبر ٢٠٢٦'
END_TYPE = 'date'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/year-end-electrical-appliance-deals'
SRC_JSONL = '/downloads/sb/raneen-ea.jsonl'

# شبكة الصفحة (srcBox = [x, y, w, h] بالنسبة المئوية):
# ص١ أربع كروت في شريط سفلي، ص٢/٣/٥/٦ أربع صفوف، ص٤/٧ ثلاث صفوف
COLS4 = [(5.1, 29.3), (35.6, 29.2), (66.0, 29.2)]
COLS3 = [(4.4, 28.9), (35.5, 28.8), (66.0, 29.3)]
COLS1 = [(4.5, 23.4), (28.5, 23.4), (52.5, 23.4), (76.5, 22.0)]
ROWS4 = [(11.0, 20.0), (31.0, 20.0), (51.0, 20.0), (71.0, 20.0)]
ROWS3 = [(13.7, 26.3), (41.2, 26.3), (68.7, 26.3)]
ROW1 = (62.0, 30.0)


def srcbox(p, idx):
    if p == 1:
        x = COLS1[idx]
        return [x[0], ROW1[0], x[1], ROW1[1]]
    rows = ROWS3 if p in (4, 7) else ROWS4
    cols = COLS3 if p in (4, 7) else COLS4
    y = rows[idx // 3]
    x = cols[idx % 3]
    return [x[0], y[0], x[1], y[1]]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)


def build():
    out = []
    seen = {}
    for line in open(SRC_JSONL, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        c = json.loads(line)
        p = c['p']
        seen[p] = seen.get(p, 0) + 1
        n = seen[p]
        if c.get('skip'):
            continue
        out.append({
            'id': 'raneen-rea-p%02d-%02d' % (p, n),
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
            print('%-18s p%-3s %-58s %8s %8s' % (r['id'], r['pageNo'], r['name'][:56], r['price'], r['oldPrice']))
