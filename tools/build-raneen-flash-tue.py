#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — Flash Sale عروض الساعة، الثلاثاء ٢٩ ديسمبر ٢٠٢٦ (٤٤ صفحة)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from importlib.machinery import SourceFileLoader
pkey = SourceFileLoader('m', os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                          'build-el-mahlawy-eom.py')).load_module().pkey

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
SLUG = 'raneen/flash-sale-tuesday-hourly-deals'
START = END = '2026-12-29'
DATETEXT = '٢٩ ديسمبر ٢٠٢٦'
SRCWEB = 'https://www.wowdeals.me/eg/raneen/catalogs/flash-sale-tuesday-hourly-deals'
BOX = [3, 3, 94, 94]

BRANCH = '٤٩ فرع من رنين (مش مسمّيهم على الصفحات)'
W = {'a': 'عرض الساعة ٣–٤ مساءً — الثلاثاء ٢٩ ديسمبر',
     'b': 'عرض الساعة ٦–٧ مساءً — الثلاثاء ٢٩ ديسمبر',
     'c': 'عرض الساعة ٩–١٠ مساءً — الثلاثاء ٢٩ ديسمبر'}

# (page, name, price, old, category, window)
ROWS = [
 (3,  'ساعة ذكية Connect-Me S9 Ultra2 شحن لاسلكي', 649, 1639, 'إلكترونيات', 'a'),
 (4,  'طقم ملاية ٤ قطع ٢٣٥×٢١٥ سم + مخدة ٤٥×١٥٠ سم + ٢ خدادية ٥٠×٧٠ سم', 179, 272, 'مفروشات', 'a'),
 (19, 'طقم تيفلون مشكل ١٢ قطعة Triveal (٤ حلل ١٦-٢٤ سم + ٢ مقلاه + شبكة تحمير + قطعة توزيع)', 1699, 3125, 'مستلزمات منزلية', 'b'),
 (20, 'خلاط يدوي Media Tech ٤٥٠ وات', 499, 699, 'منزل وأجهزة', 'b'),
 (22, 'ريسيفر TigerAG Mini FHD قناة ٨٠٠٠ (GR1-GR2-QR1-QR2)', 649, 868, 'إلكترونيات', 'b'),
 (26, 'مرتبة فرست ريبوند German Sealy مقاس ١٢٠×١٩٥ سم ارتفاع ٢٦ سم', 5599, 8036, 'مفروشات', 'b'),
 (29, 'طقم صواني زجاج حراري ٢ قطعة Borcam تركي مقاسات ٢٦+٣١٫٥ سم', 349, 535, 'مستلزمات منزلية', 'b'),
 (30, 'سبووفر QAMMA Gamma GT-470 ٤ بوصة USB/BT/FM ستانلس', 589, 767, 'إلكترونيات', 'b'),
 (34, 'تكييف 2.5 حصان UniONaire إنفرتر بلازما بارد/ساخن بضمان الوكيل', 28999, 32899, 'منزل وأجهزة', 'c'),
 (36, '٣ بوكسر رجالي Dice / Cottonil مقاسات M-3XL', 209, 297, 'ملابس', 'c'),
 (39, 'مرتبة رست بلس هايباتت Habitat سوست منفصلة مقاس ١٦٠×١٩٥ سم ارتفاع ٢٧ سم', 7299, 10671, 'مفروشات', 'c'),
 (44, 'شاشة 32 بوصة ATA HD', 4777, 5274, 'إلكترونيات', 'c'),
]


def build():
    rows = []
    for page, name, price, old, cat, w in ROWS:
        disc = round((old - price) / old * 100) if old and old > price else None
        rows.append({
            'id': f'raneen-flash-tue-p{page:02d}', 'store': STORE, 'name': name,
            'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': cat, 'image': '', 'size': '',
            'sizeValue': None, 'sizeUnit': None, 'unitBasis': None, 'unitType': None,
            'unitPrice': None, 'alsoAt': [],
            'srcPage': f'magazines/{SLUG}/p{page:02d}', 'pageNo': page,
            'flyerFile': f'magazines/{SLUG}/p{page:02d}.jpg', 'srcBox': BOX, 'srcWeb': SRCWEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': price,
            'productKey': pkey(name, ''), 'availabilityNote': W[w], 'branchNote': BRANCH,
            'packCount': None, 'printedDiscount': None, 'printedSavings': None,
            'discountCalc': disc,
        })
    return rows


def main():
    rows = build()
    for r in rows:
        print(f"{r['id']:26s} {r['price']:>9.2f} old={str(r['oldPrice']):>8s} {r['name'][:46]}")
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
