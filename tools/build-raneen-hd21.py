#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""raneen/hourly-deals-21-december: 15 rows, one printed product per page.

45 صفحة: ص١ غلاف «عرض الساعة من ٣ - ٤ مساءً»، ص١٨ غلاف «من ٦ - ٧ مساءً»، ص٣٣ غلاف «من ٩ - ١٠ مساءً».
باقي الصفحات إما كارت منتج بسعر (١٥) أو صفحة خصم قسم/هدية من غير سعر (٢٧) — التانية مش صفوف.
كل سعر واسم ومقاس من الصفحة نفسها بالحرف؛ مفيش حساب. الكتالوج: 21→21 ديسمبر 2026، ٤٩ فرع، كل الفروع.
"""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'hourly-deals-21-december'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/hourly-deals-21-december'
START = END = '2026-12-21'
BOX = [0.5, 13.0, 99.0, 85.0]
ROWS = json.load(open('/downloads/wd/ext21/rows/raneen_hd21.json', encoding='utf-8'))
UB = {'g': ('جرام', 'وزن'), 'ml': ('مل', 'حجم'), 'pcs': ('عدد', 'عدد')}


def build():
    out = []
    for r in ROWS:
        su = r['su']
        sv = r['sv']
        price = float(r['price'])
        out.append({
            'id': 'raneen-hd21-p%02d' % r['page'],
            'store': 'رنين',
            'name': r['name'],
            'price': price,
            'oldPrice': float(r['old']),
            'startDate': START,
            'endDate': END,
            'dateText': 'عرض الساعة %s — الاثنين ٢١ ديسمبر ٢٠٢٦' % r['w'],
            'endType': 'date',
            'category': r['cat'],
            'image': '',
            'size': r['size'],
            'sizeValue': float(sv) if sv else None,
            'sizeUnit': su,
            'unitBasis': UB[su][0] if su else '',
            'unitType': UB[su][1] if su else '',
            'unitPrice': (round(price / float(sv) * (1000 if su in ('g', 'ml') else 1), 2) if sv else None),
            'packCount': None,
            'alsoAt': [],
            'srcPage': 'raneen/%s/p%02d' % (SLUG, r['page']),
            'pageNo': r['page'],
            'flyerFile': '%s/p%02d.jpg' % (DIR, r['page']),
            'srcBox': list(BOX),
            'srcWeb': URL,
            'spec': r['size'],
            'qtyText': r['size'] if su == 'pcs' else '',
            'qtyBasis': 'name',
            'pricePerPiece': (round(price / float(sv), 2) if su == 'pcs' else price),
            'availabilityNote': 'ساري في الساعة المطبوعة فقط',
            'branchNote': 'جميع الفروع',
            'discountCalc': round((float(r['old']) - price) * 100.0 / float(r['old']), 1),
        })
    return out


def main():
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json')
        offers = json.load(open(p, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('raneen-hd21-')]
        offers.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        ip = os.path.join(HERE, 'magazines', 'index.json')
        raw = open(ip, encoding='utf-8').read()
        key = 'raneen/' + SLUG
        if key not in raw:
            entry = (' "%s": {\n'
                     '  "dir": "%s",\n  "pages": 45,\n  "cover": "p01.jpg",\n'
                     '  "start": "2026-12-21",\n  "end": "2026-12-21",\n'
                     '  "srcWeb": "%s",\n  "store": "رنين"\n },\n') % (key, DIR, URL)
            i = raw.index('{') + 1
            new = raw[:i] + '\n' + entry + raw[i:].lstrip('\n')
            json.loads(new)
            open(ip, 'w', encoding='utf-8').write(new)
        print('applied rows %d total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
