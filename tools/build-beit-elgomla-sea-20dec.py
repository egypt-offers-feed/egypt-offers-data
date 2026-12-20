#!/usr/bin/env python3
"""beit-elgomla/seafood-meals-delta-landmark: 6 rows over p02-p04 (4 pages).

Prepared seafood meals (وجبات الأسماك). No net weight is printed for the meals, so size/sizeValue/
unitPrice stay empty; the printed contents line is kept in spec. p01 is the cover.

Footer on every page: «هذه العروض سارية في هايبر دلتا لاند ماركت فقط حتى يوم ٢٠٢٦/١٢/٢٨ أو حتى نفاد
الكمية» -> branchNote «هايبر دلتا لاند ماركت فقط», endDate 2026-12-28, availabilityNote «حتى نفاد الكمية».

Both cards sit in the same place on every page: card 1 y 22-53, card 2 y 57-89, x 12-88.
"""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'seafood-meals-delta-landmark'
DIR = 'magazines/beit-elgomla/' + SLUG
URL = 'https://www.wowdeals.me/eg/beit-elgomla/catalogs/seafood-meals-delta-landmark'
START, END = '2026-12-20', '2026-12-28'
DATE_TEXT = 'حتى ٢٨ ديسمبر ٢٠٢٦ أو حتى نفاد الكمية'
CATEGORY = 'لحوم ودواجن وأسماك'
BRANCH = 'هايبر دلتا لاند ماركت فقط'
AVAIL = 'حتى نفاد الكمية'
BOX_TOP = [12.0, 22.0, 76.0, 31.0]
BOX_BOTTOM = [12.0, 57.0, 76.0, 32.0]

ROWS = [
    dict(page=2, pos='top', name='صينية هاتريك BG', price=399.0, old=455.0,
         spec='٢ سمكة بلطي + نص كيلو كابوريا + ربع كيلو فيليه + ٢ أرز + ٢ سلطة + ٢ طحينة + ٢ شوربة جمبري + كوب شوربة سي فود هدية'),
    dict(page=2, pos='bottom', name='وجبة ١ سمكة بلطي + ١ سمكة بوري + أرز', price=150.0, old=200.0,
         spec='١ سمكة بلطي + ١ سمكة بوري + ٢ أرز + ١ سلطة + طحينة + شوربة سي فود هدية'),
    dict(page=3, pos='top', name='وجبة سردين نص كيلو', price=70.0, old=130.0,
         spec='نص كيلو سردين + أرز + سلطة + طحينة + شوربة سي فود هدية'),
    dict(page=3, pos='bottom', name='صينية ميكس', price=190.0, old=230.0,
         spec='جمبري + كابوريا + سمك فيليه + أرز + سلطة + طحينة + كوب شوربة جمبري + شوربة سي فود هدية'),
    dict(page=4, pos='top', name='وجبة سمك بلطي', price=67.0, old=95.0,
         spec='١ سمكة بلطي + أرز + سلطة + طحينة + شوربة سي فود هدية'),
    dict(page=4, pos='bottom', name='وجبة سمك بوري', price=100.0, old=130.0,
         spec='١ سمكة بوري + أرز + سلطة + طحينة + شوربة سي فود هدية'),
]


def build():
    out = []
    seen = {}
    for r in ROWS:
        seen[r['page']] = seen.get(r['page'], 0) + 1
        seq = seen[r['page']]
        rid = 'beitelgomla-sea-p%02d-%02d' % (r['page'], seq)
        row = {
            'id': rid,
            'store': 'بيت الجملة',
            'name': r['name'],
            'price': r['price'],
            'oldPrice': r['old'],
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': CATEGORY,
            'size': '',
            'sizeValue': None,
            'sizeUnit': None,
            'unitBasis': None,
            'unitType': None,
            'unitPrice': None,
            'packCount': None,
            'srcPage': 'beit-elgomla/%s/p%02d' % (SLUG, r['page']),
            'flyerFile': '%s/p%02d.jpg' % (DIR, r['page']),
            'pageNo': r['page'],
            'srcBox': list(BOX_TOP if r['pos'] == 'top' else BOX_BOTTOM),
            'srcWeb': URL,
            'image': '',
            'alsoAt': [],
            'spec': r['spec'],
            'qtyText': '',
            'qtyBasis': 'name',
            'pricePerPiece': r['price'],
            'productKey': (r['name'] + '|').replace(' ', ''),
            'availabilityNote': AVAIL,
            'branchNote': BRANCH,
            'discountCalc': round((r['old'] - r['price']) * 100.0 / r['old'], 1),
        }
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('beitelgomla-sea-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))

        idx_path = os.path.join(HERE, 'magazines/index.json')
        idx = json.load(open(idx_path, encoding='utf-8'))
        idx['beit-elgomla/' + SLUG] = {
            'dir': DIR,
            'pages': 4,
            'cover': 'p01.jpg',
            'start': START,
            'end': END,
            'srcWeb': URL,
            'store': 'بيت الجملة',
        }
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2, sort_keys=True))
        print('applied rows', len(rows), 'total offers', len(offers), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
        print('rows', len(rows), file=sys.stderr)
