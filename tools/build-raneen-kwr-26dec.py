#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: «عروض يناير وأكثر — أدوات المطبخ» (year-end-kitchenware-deals) — ٤٥ صفحة.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/year-end-kitchenware-deals
صفحة المصدر: published 2026-12-24، expiration 2026-12-26.
ص١ غلاف (مفيش منتج)، وص٢–ص٤٥ كل صفحة كارت واحد كبير: اسم + تفاصيل،
والسعر القديم مشطوب جنب السعر الجديد في بوكس أحمر (بالجنيه).

الكارت المطبوع هو مصدر الحقيقة. مفيش نسب خصم مطبوعة → printedDiscount فاضي،
وdiscountCalc محسوب من السعرين. الأطقم مش سلعة وحدة مقاسة → مفيش سعر وحدة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
KEY = 'raneen/year-end-kitchenware-deals'
DIR = 'magazines/raneen/year-end-kitchenware-deals'
PAGES = 45
START = '2026-12-24'
END = '2026-12-26'
DATE_TEXT = 'من ٢٤ ديسمبر إلى ٢٦ ديسمبر ٢٠٢٦'
END_TYPE = 'date'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/year-end-kitchenware-deals'
CAT = 'منزل وأجهزة'
SRC_JSONL = '/downloads/sb/raneen-kw.jsonl'
BOX = [2, 6, 96, 90]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)


def build():
    out = []
    for line in open(SRC_JSONL, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        c = json.loads(line)
        out.append({
            'id': 'raneen-kwr-p%02d' % c['p'],
            'store': STORE,
            'name': c['n'],
            'price': c['pr'],
            'oldPrice': c['op'],
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': END_TYPE,
            'category': CAT,
            'image': '',
            'size': c.get('s') or '',
            'sizeValue': None,
            'sizeUnit': '',
            'unitBasis': '',
            'unitType': '',
            'unitPrice': None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, c['p']),
            'pageNo': c['p'],
            'flyerFile': '%s/p%02d.jpg' % (DIR, c['p']),
            'srcBox': BOX,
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
            print('%-16s p%-3s %-42s %8s %8s' % (r['id'], r['pageNo'], r['name'][:40], r['price'], r['oldPrice']))
