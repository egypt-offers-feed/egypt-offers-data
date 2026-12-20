#!/usr/bin/env python3
"""raneen/home-decor-discounts-20-december: 43 rows, one printed product per page (p02-p44).

Full-page single-product edition like year-end-offers-sheikh-zayed: the page is the
card, box runs under the header band (logo top-right) down to the bottom edge and
holds the product, the Arabic caption with its size line and the price badge with the
struck old price. p01 is the cover, p45 the closing banner (خصم 20% على الهدايا), so
neither has a row. No branch marker is printed anywhere in this edition.

Every price, size and name is read off the tile at full resolution; nothing computed.
"""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'home-decor-discounts-20-december'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/home-decor-discounts-20-december'
START, END = '2026-12-20', '2026-12-23'
DATE_TEXT = 'العروض سارية من ٢٠ إلى ٢٣ ديسمبر ٢٠٢٦'
BOX = [0.5, 13.0, 99.0, 85.0]
ROWS = json.load(open('/downloads/wd/ext20/rows/raneen_hd.json', encoding='utf-8'))


def build():
    out = []
    for r in ROWS:
        out.append({
            'id': 'raneen-hd20-p%02d' % r['page'],
            'store': 'رنين',
            'name': r['name'],
            'price': float(r['price']),
            'oldPrice': float(r['old']),
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': r['cat'],
            'size': r['size'],
            'sizeValue': float(r['sv']) if r['sv'] else None,
            'sizeUnit': r['su'] or None,
            'unitBasis': r['basis'] or None,
            'unitType': r['utype'] or None,
            'unitPrice': (round(float(r['price']) / float(r['sv']) * (1000 if r['su'] in ('g', 'ml') else 1), 2) if r['sv'] else None),
            'packCount': None,
            'srcPage': 'raneen/%s/p%02d' % (SLUG, r['page']),
            'flyerFile': '%s/p%02d.jpg' % (DIR, r['page']),
            'pageNo': r['page'],
            'srcBox': list(BOX),
            'srcWeb': URL,
            'image': '',
            'alsoAt': [],
            'spec': r['size'],
            'discountCalc': round((float(r['old']) - float(r['price'])) * 100.0 / float(r['old']), 1),
        })
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('raneen-hd20-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))

        idx_path = os.path.join(HERE, 'magazines/index.json')
        idx = json.load(open(idx_path, encoding='utf-8'))
        idx['raneen/' + SLUG] = {
            'dir': DIR,
            'pages': 45,
            'cover': 'p01.jpg',
            'start': START,
            'end': END,
            'srcWeb': URL,
            'store': 'رنين',
        }
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows', len(rows), 'total offers', len(offers), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
        print('rows', len(rows), file=sys.stderr)
