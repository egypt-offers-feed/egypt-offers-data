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
BR_A = 'جميع فروع القاهرة وهايبر العبور وشبين الكوم عدا هايبر دلتا لاند مارك'
BR_B = 'فروع التجمع الثالث والخامس وهايبر العبور وشبين الكوم ومدينتي كرافت زون وأكتوبر وميراج وفروع مدينة نصر فقط'
BR_C = 'جميع فروع القاهرة وهايبر العبور وشبين الكوم وهايبر دلتا لاند مارك'
PAGE_BRANCH = {3: BR_A, 4: BR_A, 5: BR_B, 6: BR_B, 7: BR_B, 8: BR_C, 9: BR_C, 10: BR_C}

_L = [6.0, 21.5, 43.0, 21.5]
_R = [51.0, 21.5, 43.0, 21.5]
def box(col, y, h=21.5):
    b = list(_L if col == 'l' else _R); b[1] = y; b[3] = h; return b

def bx7(col, y, h=21.2):
    b = [6.9, y, 41.0, h] if col == 'l' else [52.2, y, 41.5, h]
    return b

_L8, _R8 = [9.8, 0, 37.1, 0], [50.4, 0, 37.0, 0]
_L9, _R9 = [6.9, 0, 41.9, 0], [51.6, 0, 41.6, 0]
_L10, _R10 = [6.6, 0, 42.0, 0], [51.0, 0, 41.4, 0]
def bxg(cols, y, h):
    b = list(cols); b[1] = y; b[3] = h; return b
def wide(x, w, y, h):
    return [x, y, w, h]

PAGES = {
 2: ('لحوم ودواجن وأسماك', [
   ("كفتة بقري", 410.00, 445.95, "", None, None, None, None, None, box('l', 21.5)),
   ("سجق شرقي", 410.00, 449.95, "", None, None, None, None, None, box('r', 21.5)),
   ("مكعبات لحم رقبة بقري", 510.00, 541.95, "", None, None, None, None, None, box('l', 45.0)),
   ("برجر بقري", 410.00, 479.95, "", None, None, None, None, None, box('r', 45.0)),
   ("مكعبات سن بقري", 475.00, 552.95, "", None, None, None, None, None, box('l', 67.5)),
   ("شاورما لحم بقري متبلة", 410.00, 500.95, "", None, None, None, None, None, box('r', 67.5)),
 ]),
 3: ('جزارة بلدي', [
   ("مفروم بقري", 470.00, 540.95, "", None, None, None, None, None, [6.0, 21.5, 43.0, 21.5]),
   ("اسكالوب بقري", 555.00, 590.95, "", None, None, None, None, None, [51.0, 21.5, 43.0, 21.5]),
   ("سمانة بقري", 555.00, 590.95, "", None, None, None, None, None, [6.0, 45.0, 43.0, 21.5]),
   ("موزة بقري", 525.00, 544.95, "", None, None, None, None, None, [51.0, 45.0, 43.0, 21.5]),
   ("كفتة از بقري", 340.00, 404.95, "", None, None, None, None, None, [6.0, 67.5, 43.0, 21.5]),
   ("عرق روستو بقري", 560.00, 610.00, "", None, None, None, None, None, [51.0, 67.5, 43.0, 21.5]),
 ]),
 4: ('دواجن', [
   ("وراك رومي فريش", 144.95, 225.00, "", None, None, None, None, None, [6.0, 21.5, 43.0, 21.5]),
   ("وراك فراخ فريش", 97.95, 120.00, "", None, None, None, None, None, [51.0, 21.5, 43.0, 21.5]),
   ("صدور دجاج فيليه متبلة شرقي - تندوري", 229.95, 295.00, "", None, None, None, None, None, [6.0, 45.0, 43.0, 21.5]),
   ("دجاج ابيض بالكاري", 124.95, 165.00, "", None, None, None, None, None, [51.0, 45.0, 43.0, 21.5]),
   ("بانيه متبلة فريش", 229.95, 295.00, "", None, None, None, None, None, [6.0, 67.5, 43.0, 21.5]),
   ("شيش طاووق متبلة امستردام - زيادي بالروزماري", 189.95, 250.00, "", None, None, None, None, None, [51.0, 67.5, 43.0, 21.5]),
 ]),
 5: ('أسماك', [
   ("سمك بلطي كبير فريش", 79.00, 95.00, "", None, None, None, None, None, [6.0, 21.5, 43.0, 21.5]),
   ("سمك بوري فريش", 190.00, 240.00, "", None, None, None, None, None, [51.0, 21.5, 43.0, 21.5]),
   ("فيليه قشر بياض فريش", 399.00, 470.00, "", None, None, None, None, None, [6.0, 45.0, 43.0, 21.5]),
   ("فيليه بلطي فريش", 225.00, 265.00, "", None, None, None, None, None, [51.0, 45.0, 43.0, 21.5]),
   ("جمبري وسط فريش", 399.00, 470.00, "", None, None, None, None, None, [6.0, 67.5, 43.0, 21.5]),
   ("كابوريا ذكر فريش", 150.00, 190.00, "", None, None, None, None, None, [51.0, 67.5, 43.0, 21.5]),
 ]),
 6: ('أسماك', [
   ("سمك لوت فريش", 290.00, 325.00, "", None, None, None, None, None, [6.0, 21.5, 43.0, 21.5]),
   ("سمك بغبغان فريش", 195.00, 215.00, "", None, None, None, None, None, [51.0, 21.5, 43.0, 21.5]),
   ("سمك مرجان سوبسي فريش", 160.00, 200.00, "", None, None, None, None, None, [6.0, 45.0, 43.0, 21.5]),
   ("سردين", 60.00, 75.00, "", None, None, None, None, None, [51.0, 45.0, 43.0, 21.5]),
   ("سمك تونة فريش", 95.00, 150.00, "", None, None, None, None, None, [6.0, 67.5, 43.0, 21.5]),
   ("سمك بوري مبطرة فريش", 240.00, 290.00, "", None, None, None, None, None, [51.0, 67.5, 43.0, 21.5]),
 ]),
 7: ('أسماك', [
   ("كابوريا تلى فريش", 250.00, 320.00, "", None, None, None, None, None, [6.9, 22.3, 41.0, 21.2]),
   ("جندوفلي عرايس فريش", 60.00, 85.00, "", None, None, None, None, None, [52.2, 22.3, 41.5, 21.2]),
   ("بطارخ بوري فريش", 725.00, 850.00, "", None, None, None, None, None, [6.9, 45.6, 41.0, 21.2]),
   ("بلح بحر فريش", 80.00, 95.00, "", None, None, None, None, None, [52.2, 45.6, 41.5, 21.2]),
   ("شرائح سلمون نرويجي", 650.00, 750.00, "", None, None, None, None, None, [6.9, 68.2, 41.0, 21.2]),
   ("سمك ماكريل مجمد", 135.00, 150.00, "", None, None, None, None, None, [52.2, 68.2, 41.5, 21.2]),
 ]),
 8: ('فواكه', [
   ("برتقال سوبر", 17.95, 25.00, "", None, None, None, None, None, [9.8, 22.1, 37.1, 20.0]),
   ("يوسفي سوبر", 19.95, 25.00, "", None, None, None, None, None, [50.4, 22.1, 37.0, 20.0]),
   ("كتالوب سوبر", 18.95, 30.00, "", None, None, None, None, None, [9.8, 44.2, 37.1, 19.2]),
   ("يوسفي كلمنتينا سوبر", 18.95, 25.00, "", None, None, None, None, None, [50.4, 44.2, 37.0, 19.2]),
   ("موز مستورد سوبر", 95.00, 135.00, "", None, None, None, None, None, [9.8, 66.1, 77.6, 26.3]),
 ]),
 9: ('فواكه', [
   ("تفاح اصفر", 79.95, 92.00, "", None, None, None, None, None, [6.9, 21.9, 41.9, 21.8]),
   ("تفاح احمر", 79.95, 100.00, "", None, None, None, None, None, [51.6, 21.9, 41.6, 21.8]),
   ("الانانس جولدن", 179.00, 350.00, "", None, None, None, None, None, [6.9, 45.0, 41.9, 21.2]),
   ("تفاح سكرى", 69.95, 99.00, "", None, None, None, None, None, [51.6, 45.0, 41.6, 21.2]),
   ("ابو فروة سوبر", 149.00, 180.00, "", None, None, None, None, None, [14.0, 67.5, 72.0, 22.5]),
 ]),
 10: ('خضروات', [
   ("بصل احمر سوبر", 24.00, 30.00, "", None, None, None, None, None, [6.6, 21.9, 42.0, 21.8]),
   ("بصل ذهبى سوبر", 26.00, 34.00, "", None, None, None, None, None, [51.0, 21.9, 41.4, 21.8]),
   ("جزر سوبر", 16.00, 20.00, "", None, None, None, None, None, [6.6, 45.0, 42.0, 21.2]),
   ("ليمون بلدى سوبر", 34.00, 44.00, "", None, None, None, None, None, [51.0, 45.0, 41.4, 21.2]),
   ("توم مستورد شبكة", 26.00, 35.00, "", None, None, None, None, None, [12.6, 67.5, 71.4, 22.5]),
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
                'srcPage': f'magazines/{SLUG}/p{p:02d}', 'pageNo': p,
                'flyerFile': f'magazines/{SLUG}/p{p:02d}.jpg', 'srcBox': bx, 'srcWeb': SRCWEB,
                'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': price,
                'productKey': pkey(name, size), 'availabilityNote': '', 'branchNote': PAGE_BRANCH.get(p, BRANCH),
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
