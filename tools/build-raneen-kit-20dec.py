#!/usr/bin/env python3
"""raneen/kitchen-products-discounts-20-december: 40 rows over p02-p44 (44 pages); 3 rows held.

Held rows (kept in the rows file, skipped here):
  p30 بونبونيرة زجاج بالغطاء 150/212 — the identical offer is already live from
      home-decor-discounts-20-december p17 (same name, price, struck price, no size).
  p22 طقم عشاء بورسلين ٢٤ قطعة 1999/2735 — identical offer already live from
      year-end-offers-sheikh-zayed p15, which carries branchNote «فرع الشيخ زايد فقط»;
      the general edition prints the same product at the same price. Which copy should
      stand is main's call.
  p37 طقم شوب زجاج ٦ قطع 200/270 — duplicate guard reads it as the same offer as p35
      (same printed name and price); the struck prices differ (250 vs 270) and the size
      text differs (فيروز vs سعة ٣١٠ مللي), so these are two products. Held until main rules.

Mixed layout: most pages carry one printed product (full-page card), but p09, p12, p15,
p16, p18 and p19 print TWO products side by side in two rounded cards. Those rows carry
their own 'box' (x, y, w, h in percent) taken from the printed card edges; every other row
uses the shared full-page BOX. p01 is the cover with no price, so it has no row.
No branch marker is printed anywhere in this edition, so no branchNote.
Every price, size and name is read off the tile at full resolution; nothing computed.
"""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'kitchen-products-discounts-20-december'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/furniture-rugs-mattress-discounts-20-december'
START, END = '2026-12-20', '2026-12-23'
DATE_TEXT = 'العروض سارية من ٢٠ إلى ٢٣ ديسمبر ٢٠٢٦'
BOX = [0.5, 13.0, 99.0, 85.0]
SKIP = {30, 22, 37}
ROWS = json.load(open('/downloads/wd/ext20/rows/raneen_kit.json', encoding='utf-8'))


def build():
    out = []
    for r in ROWS:
        if r['page'] in SKIP:
            continue
        rid = 'raneen-kit20-' + (r.get('rid') or 'p%02d' % r['page'])
        row = {
            'id': rid,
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
            'srcBox': list(r['box']) if r.get('box') else list(BOX),
            'srcWeb': URL,
            'image': '',
            'alsoAt': [],
            'spec': r['size'],
            'discountCalc': round((float(r['old']) - float(r['price'])) * 100.0 / float(r['old']), 1),
        }
        if r.get('brand'):
            row['brand'] = r['brand']
        if r.get('promoNote'):
            row['promoNote'] = r['promoNote']
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('raneen-kit20-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))

        idx_path = os.path.join(HERE, 'magazines/index.json')
        idx = json.load(open(idx_path, encoding='utf-8'))
        idx['raneen/' + SLUG] = {
            'dir': DIR,
            'pages': 44,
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
