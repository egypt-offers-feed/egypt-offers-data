#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة — عروض السنة الجديدة ٢٧ ديسمبر ٢٠٢٦ → ٧ يناير ٢٠٢٧ (٤٥ صفحة)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from importlib.machinery import SourceFileLoader
pkey = SourceFileLoader('m', os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                          'build-el-mahlawy-eom.py')).load_module().pkey

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيت الجملة'
SLUG = 'beit-elgomla/new-year-offers'
START, END = '2026-12-27', '2027-01-07'
DATETEXT = '٢٧ ديسمبر ٢٠٢٦ – ٧ يناير ٢٠٢٧'
SRCWEB = 'https://www.wowdeals.me/eg/beit-elgomla/catalogs/new-year-offers'
BRANCH = 'جميع فروعنا عدا هايبر دلتا لاند مارك'

# p02 = 939x1173: 2×2 + كارت عريض تحت
_L, _R = [8.0, 0, 39.5, 0], [49.6, 0, 38.8, 0]
def g(col, y, h):
    b = list(_L if col == 'l' else _R); b[1] = y; b[3] = h; return b
def wide(x, w, y, h):
    return [x, y, w, h]

PAGES = {
 2: ('أجبان و لحوم باردة', [
   ("جبن بيضاء مخور", 35.00, 46.25, "", None, None, None, None, None, g('l', 22.0, 22.5)),
   ("بسطرمة بلدي", 132.50, 143.75, "", None, None, None, None, None, g('r', 22.0, 22.5)),
   ("المراعي لانشون بقري ساده - زيتون - بهار", 52.00, 60.75, "", None, None, None, None, None, g('l', 45.1, 22.4)),
   ("اللحيمي لانشون بقري ساده - زيتون - بسطار", 60.00, 70.00, "", None, None, None, None, None, g('r', 45.1, 22.4)),
   ("المراعي صدور رومي جاهز مدخن", 92.00, 107.50, "", None, None, None, None, None, wide(14.4, 69.7, 68.3, 20.9)),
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
                'id': f'beit-elgomla-ny-p{p:02d}-{i:02d}', 'store': STORE, 'name': name,
                'price': price, 'oldPrice': old,
                'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
                'category': rowcat, 'image': '', 'size': size,
                'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut,
                'unitPrice': None, 'alsoAt': [],
                'srcPage': f'magazines/{SLUG}/p{p:02d}', 'pageNo': p,
                'flyerFile': f'magazines/{SLUG}/p{p:02d}.jpg', 'srcBox': bx, 'srcWeb': SRCWEB,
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
