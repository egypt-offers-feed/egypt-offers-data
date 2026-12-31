#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — عروض يناير موبايلات وإلكترونيات (٥ صفحات، حتى ٢ يناير ٢٠٢٧).

ص١ غلاف: كل اللي عليه (S26 Ultra / MT-330 / OSW-809) متكرر جوه الكتالوج
→ صفر صف. ص٢ موبايلات ٦، ص٣ إلكترونيات ٤، ص٤ إلكترونيات ٩، ص٥ سبووفرات ١٢.
"""
import json, os, sys
from importlib.machinery import SourceFileLoader
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
pkey = SourceFileLoader('m', os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                          'build-el-mahlawy-eom.py')).load_module().pkey

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
SLUG = 'raneen/january-mobiles-electronics-offers'
START, END = '2027-01-01', '2027-01-02'
DATETEXT = '١ يناير ٢٠٢٧ — ٢ يناير ٢٠٢٧'
SRCWEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-mobiles-electronics-offers'
FLYER = 'january-mobiles-electronics-offers'
CAT = 'إلكترونيات'
NOTE_PHONE = 'ضمان سنة من الوكيل'
NOTE_YEAR = 'ضمان سنة'
NOTE_6M = 'ضمان ٦ شهور'
NOTE_2Y = 'ضمان سنتين'

GRID = {
    2: ([1.0, 35.0, 68.0], [33.0, 33.0, 31.5], [12.8, 54.5], [41.5, 43.5]),
    3: ([1.0, 50.0], [48.0, 49.0], [12.6, 56.5], [43.3, 41.5]),
    4: ([1.0, 35.0, 68.0], [33.0, 33.0, 31.5], [12.6, 42.0, 70.0], [29.0, 27.6, 28.0]),
    5: ([1.0, 35.0, 68.0], [33.0, 33.0, 31.5], [12.3, 35.0, 56.5, 78.0], [22.7, 21.5, 21.5, 20.5]),
}

# (page, idx, name, price, old, note)
ROWS = [
    # ص٢ — موبايلات (٣×٢)
    (2, 1, 'سامسونج Galaxy S26 Ultra 12GB / 512GB', 81999, 95599, NOTE_PHONE),
    (2, 2, 'سامسونج Galaxy A18 4G 8GB / 256GB', 20499, 23949, NOTE_PHONE),
    (2, 3, 'سامسونج Galaxy A08 4GB / 128GB', 11499, 13199, NOTE_PHONE),
    (2, 4, 'هونر Honor 600 8GB / 256GB', 29499, 33549, NOTE_PHONE),
    (2, 5, 'هونر Honor X6E 4GB / 128GB', 10999, 12599, NOTE_PHONE),
    (2, 6, 'تكنو Tecno Spark Go 3 4GB / 64GB', 7299, 8100, NOTE_PHONE),
    # ص٣ — إلكترونيات (٢×٢)
    (3, 1, 'اوريمو سمارت ووتش OSW-809', 799, 924, NOTE_YEAR),
    (3, 2, 'اوريمو إيربودز OTW-325', 899, 1217, NOTE_YEAR),
    (3, 3, 'اوريمو إيربودز OTW-324', 699, 843, NOTE_YEAR),
    (3, 4, 'إنفينكس إيربودز XE04C', 1499, 1901, NOTE_YEAR),
    # ص٤ — إلكترونيات (٣×٣)
    (4, 1, 'استرا سيستم دش — طبق ٧٠ سم + عدسة LNB + ريسيفر MUTECH1900U 6000 فلاش FHD', 1075, 1639, NOTE_YEAR),
    (4, 2, 'استرا ريسيفر MINI FHD USB — ريموت بلوتوث + Converter Premium UI', 899, 1132, NOTE_YEAR),
    (4, 3, 'استرا ريسيفر G3 HD Mini Magic — USB / FHD', 799, 993, NOTE_YEAR),
    (4, 4, 'تايجر ريسيفر 8000 ميني FHD — CRI-CR2-QRI-QR2', 699, 868, NOTE_YEAR),
    (4, 5, 'استرا ريسيفر Super Gold — USB + FHD', 699, 863, NOTE_YEAR),
    (4, 6, 'سبيكر ERMMA CT-886', 899, 1117, NOTE_6M),
    (4, 7, 'سبيكر ERMMA CT-713', 359, 456, NOTE_6M),
    (4, 8, 'سبيكر SOKANY LP-V101', 349, 463, ''),
    (4, 9, 'سبيكر / راديو ZERO Z160', 299, 383, ''),
    # ص٥ — سبووفرات (٣×٤)
    (5, 1, 'ميدياديك سبووفر MT-3533', 4999, 5744, NOTE_YEAR),
    (5, 2, 'ميدياديك سبووفر MT-330', 1999, 2455, NOTE_YEAR),
    (5, 3, 'تايجر سبووفر TG8500', 3599, 4534, NOTE_2Y),
    (5, 4, 'فانتوم سبووفر PH-8100 / PH-8200', 2399, 3155, NOTE_YEAR),
    (5, 5, 'فانتوم سبووفر PH-620', 1299, 1695, NOTE_YEAR),
    (5, 6, 'هامر سبووفر H-6800', 1499, 2195, NOTE_YEAR),
    (5, 7, 'هامر سبووفر H-5800', 999, 1298, NOTE_YEAR),
    (5, 8, 'جولدي سبووفر GX-605', 1099, 1317, NOTE_YEAR),
    (5, 9, 'جولدي سبووفر Gc-541', 599, 767, NOTE_YEAR),
    (5, 10, 'ERMMA سبووفر Ct-470', 615, 767, NOTE_6M),
    (5, 11, 'ERMMA سبووفر CT-410', 575, 727, NOTE_6M),
    (5, 12, 'ERMMA سبووفر CT 8010', 569, 707, NOTE_6M),
]


def box(page, idx):
    xs, ws, ys, hs = GRID[page]
    r, c = divmod(idx - 1, len(xs))
    return [xs[c], ys[r], ws[c], hs[r]]


def build():
    out = []
    for page, idx, name, price, old, note in ROWS:
        disc = round((old - price) / old * 100, 1) if old and old > price else None
        row = {
            'store': STORE, 'name': name, 'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': '', 'alsoAt': [],
            'srcPage': f'magazines/{SLUG}/p{page:02d}',
            'flyerFile': f'magazines/{SLUG}/p{page:02d}.jpg',
            'srcBox': box(page, idx), 'pageNo': page, 'srcWeb': SRCWEB,
            'id': f'raneen-jm-p{page:02d}-{idx:02d}', 'flyer': FLYER,
            'printedDiscount': None, 'unitPrice': None, 'discountCalc': disc,
        }
        if note:
            row['availabilityNote'] = note
        row['productKey'] = pkey(name, '')
        out.append(row)
    return out


def main():
    rows = build()
    for r in rows:
        print(f"{r['id']:18s} {r['price']:>9.2f} old={str(r['oldPrice']):>9s} disc={str(r['discountCalc']):>5s} {r['name'][:52]}")
    print('total', len(rows))
    if '--apply' in sys.argv:
        path = os.path.join(ROOT, 'offers.json')
        data = json.load(open(path, encoding='utf-8'))
        data = [r for r in data if not str(r.get('id', '')).startswith('raneen-jm-')] + rows
        with open(path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied -> total', len(data))


if __name__ == '__main__':
    main()
