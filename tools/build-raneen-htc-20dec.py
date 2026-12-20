#!/usr/bin/env python3
"""raneen/home-textiles-curtains-discounts-20-december: 39 rows over p03-p44 (44 pages); 2 rows held.

Held rows (kept in the rows file, skipped here):
  p11 «بطانية طبقة واحدة» 849/968 and p18 «دفاية مورانو قطيفة سادة» 549/723 are already published
  from the same store's live edition winter-home-savings-17-to-23-december (raneen-28272-p02-05 and
  raneen-28272-p02-02) at the same printed name, price, size 220×240 and weight (3000 / 1500 g).
  check-duplicates.py flags both as new duplicates, so the two rows wait on main's call: keep the
  older edition's rows (their window runs to 23 Dec) or move the offer here with keptAs on them.

Dimension text on piece-count rows is written «٥٠ سم × ٩٠ سم», the form the home-decor and
furniture editions of this store use, so check-quantity.py does not read a towel size as a pack.

No-row pages: p01 cover («خصومات قوية على المفروشات و الستائر»), p02 voucher banner
(«اشتري بقيمة 5000 جنيه … قسيمة مشتريات بقيمة 1250 جنيه» -> backlog, no product price),
p05 curtain banner («خصم ٢٥٪ على جميع أنواع الستائر» -> backlog).

Same printed name, different price (kept apart by price, not by name):
  p14 «دفاية مورانو قطيفة سادة» 749/893 (موديل كلود لاش) against p18 same name 549/723
  (موديل فيلفيت) — two different models, both printed.
  p16 «طقم ملاية قطن مطبوع ٤ قطع» 659/863 against p21 same name 419/629.
  p25 / p29 / p30 «دفاية قطيفة سادة» at 279/349, 209/302 and 179/247 with three printed sizes
  (٢٢٠×٢٤٠، ٢١٠×٢١٠، ٢٢٠×٢٣٠).
  p43 «ستارة شانيليا رمش سادة» 299/538 at ١٣٥×٢٥٠ سم against p44 «ستارة شانيليا سادة» 299/518 at
  ١٣٠×٢٥٠ سم — same price, different printed name, different printed size.

Category: منزل وأجهزة, matching the furniture-rugs and home-decor editions of the same store.
"""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'home-textiles-curtains-discounts-20-december'
DIR = 'magazines/raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/home-textiles-curtains-discounts-20-december'
START, END = '2026-12-20', '2026-12-21'
DATE_TEXT = 'العروض سارية من ٢٠ إلى ٢١ ديسمبر ٢٠٢٦'
BOX = [0.5, 13.0, 99.0, 85.0]
SKIP = {11, 18}
NAMES = {}
ROWS = json.load(open('/downloads/wd/ext20/rows/raneen_htc.json', encoding='utf-8'))


def build():
    out = []
    for r in ROWS:
        if r['page'] in SKIP:
            continue
        rid = 'raneen-htc20-' + (r.get('rid') or 'p%02d' % r['page'])
        row = {
            'id': rid,
            'store': 'رنين',
            'name': NAMES.get(r['page'], r['name']),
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
        offers = [o for o in offers if not str(o.get('id', '')).startswith('raneen-htc20-')]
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
