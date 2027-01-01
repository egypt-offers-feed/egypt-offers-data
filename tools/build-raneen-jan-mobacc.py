#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — عروض يناير موبايلات وإكسسوارات (٥ صفحات، ٣–٦ يناير ٢٠٢٧).

الكتالوج: raneen/january-mobiles-accessories-offers — طباعة: «العروض سارية من ٣ يوم
حتى ٦ يناير». ص١: غلاف + شريط ٣ كروت في الأسفل.
"""
import json, os, sys
from importlib.machinery import SourceFileLoader
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
pkey = SourceFileLoader('m', os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                          'build-el-mahlawy-eom.py')).load_module().pkey

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
SLUG = 'raneen/january-mobiles-accessories-offers'
START, END = '2027-01-03', '2027-01-06'
DATETEXT = 'عروض يناير — الموبايلات والإكسسوارات · ٣–٦ يناير ٢٠٢٧'
SRCWEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-mobiles-accessories-offers'
FLYER = 'عروض يناير — موبايلات وإكسسوارات'
CAT = 'إلكترونيات'

# (page, idx, name, price, old, sizeNote, packCount)
ROWS = [
    # ص١ — شريط ٣ كروت تحت الغلاف
    (1, 1, 'إنفينكس Infinix Hot 60 Pro Plus 8+8 / 256GB', 16199, 17349, 'الطباعة: متاح التقسيط', None),
    (1, 2, 'ميدياديك سبووفر MR-322', 2499, 4554, None, 1),
    (1, 3, 'اوريمو إيربودز FreePods Neo ENC OTW-324 — حتى ٤٠ ساعة', 675, 780, None, 1),
]

# شبكة ص١: شريط أبيض أسفل الصفحة، ٣ كروت
GRID = {
    1: ([4.0, 38.5, 67.0], [34.5, 28.5, 29.0], [74.2], [20.8]),
}


def box(page, idx):
    xs, ws, ys, hs = GRID[page]
    r, c = divmod(idx - 1, len(xs))
    return [xs[c], ys[r], ws[c], hs[r]]


def build():
    out = []
    for page, idx, name, price, old, note, pc in ROWS:
        disc = round((old - price) / old * 100, 1) if old and old > price else None
        row = {
            'store': STORE, 'name': name, 'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': '', 'alsoAt': [],
            'srcPage': f'magazines/{SLUG}/p{page:02d}',
            'flyerFile': f'magazines/{SLUG}/p{page:02d}.jpg',
            'srcBox': box(page, idx), 'pageNo': page, 'srcWeb': SRCWEB,
            'id': f'raneen-jma-p{page:02d}-{idx:02d}', 'flyer': FLYER,
            'printedDiscount': None, 'unitPrice': None, 'discountCalc': disc,
            'sizeNote': note, 'packCount': pc,
        }
        row['productKey'] = pkey(name, '')
        out.append(row)
    return out


def main():
    rows = build()
    for r in rows:
        print(f"{r['id']:18s} {r['price']:>9.2f} old={str(r['oldPrice']):>9s} disc={str(r['discountCalc']):>5s} {r['name'][:56]}")
    print('total', len(rows))
    if '--apply' in sys.argv:
        path = os.path.join(ROOT, 'offers.json')
        data = json.load(open(path, encoding='utf-8'))
        have = {str(r.get('id')) for r in data}
        add = [r for r in rows if r['id'] not in have]
        data = data + add
        with open(path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('appended', len(add), 'total', len(data))


if __name__ == '__main__':
    main()
