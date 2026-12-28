#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة — Fresh Food Offers ٢٨→٣٠ ديسمبر ٢٠٢٦ (١٠ صفحات)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from importlib.machinery import SourceFileLoader
pkey = SourceFileLoader('m', os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                          'build-el-mahlawy-eom.py')).load_module().pkey

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيت الجملة'
SLUG = 'beit-elgomla/fresh-food-offers-1'
START, END = '2026-12-28', '2026-12-30'
DATETEXT = '٢٨–٣٠ ديسمبر ٢٠٢٦'
SRCWEB = 'https://www.wowdeals.me/eg/beit-elgomla/catalogs/fresh-food-offers-1'
BRANCH = 'فروع القاهرة وهايبر العبور وشبين الكوم — عدا هايبر دلتا لاند ماركت'

_L = [6.0, 21.5, 43.0, 21.5]
_R = [51.0, 21.5, 43.0, 21.5]
def box(col, y, h=21.5):
    b = list(_L if col == 'l' else _R); b[1] = y; b[3] = h; return b

PAGES = {
 2: ('لحوم ودواجن وأسماك', [
   ('كفتة بقري', 410.00, 445.95, '', None, None, None, None, None, box('l', 21.5)),
   ('سجق شرقي', 410.00, 449.95, '', None, None, None, None, None, box('r', 21.5)),
   ('مكعبات لحم رقبة بقري', 510.00, 541.95, '', None, None, None, None, None, box('l', 45.0)),
   ('برجر بقري', 410.00, 479.95, '', None, None, None, None, None, box('r', 45.0)),
   ('مكعبات سن بقري', 475.00, 552.95, '', None, None, None, None, None, box('l', 67.5)),
   ('شاورما لحم بقري متبلة', 410.00, 500.95, '', None, None, None, None, None, box('r', 67.5)),
 ]),
}


def build(pages=None):
    rows = []
    for p in sorted(PAGES):
        if pages and p not in pages:
            continue
        cat, cards = PAGES[p]
        for i, t in enumerate(cards, 1):
            name, price, old, size, sv, su, ub, ut, pc, bx = t[:10]
            rowcat = t[10] if len(t) == 11 else cat
            disc = round((old - price) / old * 100) if old and old > price else None
            rows.append({
                'id': f'beit-elgomla-ff-p{p:02d}-{i:02d}', 'store': STORE, 'name': name,
                'price': price, 'oldPrice': old,
                'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
                'category': rowcat, 'image': '', 'size': size,
                'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut,
                'unitPrice': None, 'alsoAt': [],
                'srcPage': f'{SLUG}/p{p:02d}', 'pageNo': p,
                'flyerFile': f'{SLUG}/p{p:02d}.jpg', 'srcBox': bx, 'srcWeb': SRCWEB,
                'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': price,
                'productKey': pkey(name, size), 'availabilityNote': '', 'branchNote': BRANCH,
                'packCount': pc, 'printedDiscount': None, 'printedSavings': None,
                'discountCalc': disc,
            })
    return rows


def main():
    pages = None
    if '--pages' in sys.argv:
        pages = {int(x) for x in sys.argv[sys.argv.index('--pages') + 1].split(',')}
    rows = build(pages)
    for r in rows:
        print(f"{r['id']:24s} {r['price']:>8.2f} old={str(r['oldPrice']):>8s} {r['name'][:40]} box={r['srcBox']}")
    print('total', len(rows))
    if '--apply' in sys.argv:
        path = os.path.join(ROOT, 'offers.json')
        data = json.load(open(path, encoding='utf-8'))
        ids = {r['id'] for r in rows}
        data = [r for r in data if r['id'] not in ids] + rows
        json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print('applied ->', len(data))


if __name__ == '__main__':
    main()
