#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — عروض يناير موبايلات وإكسسوارات (٥ صفحات، ٣–٦ يناير ٢٠٢٧).

raneen/january-mobiles-accessories-offers — الطباعة: «العروض سارية من ٣ حتى ٦ يناير».
ص١: غلاف + شريط ٣ كروت أسفل الصفحة. ص٢: «عروض يناير — الموبايلات» ٣×٤.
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
SRCWEB = 'https://www.wowdeals.com/eg/raneen/catalogs/january-mobiles-accessories-offers'.replace('wowdeals.com', 'wowdeals.me')
FLYER = 'عروض يناير — موبايلات وإكسسوارات'
CAT = 'إلكترونيات'

W1 = 'الطباعة: ضمان سنة من الوكيل'
W2 = 'الطباعة: ضمان ٢ سنة من الوكيل'
W1Y = 'الطباعة: ١ سنة ضمان'
W2Y = 'الطباعة: ٢ سنة ضمان'
W6M = 'الطباعة: ٦ شهور ضمان'

# (page, idx, name, price, old, sizeNote, packCount)
ROWS = [
    # ص١ — شريط ٣ كروت تحت الغلاف
    (1, 1, 'إنفينكس Infinix Hot 60 Pro Plus 8+8 / 256GB', 16199, 17349, W1, None),
    (1, 2, 'ميدياديك سبووفر MT-322', 2499, 4554, W1Y, None),
    (1, 3, 'اوريمو إيربودز FreePods Neo ENC OTW-324 — حتى ٤٠ ساعة', 675, 780, W1Y, None),
    # ص٢ — الموبايلات (٣×٤) — كارت Hot 60 pro plus مكرر حرفيًا من ص١ → صف واحد
    (2, 1, 'فيفو V80 FE 5G 8GB / 256GB', 36999, 38938, W1, None),
    (2, 2, 'تكنو CN5c Camon 50 Pro 8GB / 256GB + هدية إيربودز', 21999, 23625, W1, None),
    (2, 3, 'سامسونج Galaxy A18 4G 6GB / 128GB', 16099, 17249, W1, None),
    (2, 4, 'إنفينكس NOTE Edge 8GB / 256GB', 17499, 18549, W2, None),
    (2, 6, 'إنفينكس Hot 60i 6GB / 128GB', 11499, 12399, W2, None),
    (2, 7, 'إنفينكس Hot 70 4GB / 128GB', 11199, 12569, W2, None),
    (2, 8, 'آيتل itel A200 Plus 3GB / 128GB', 7599, 8299, W1, None),
    (2, 9, 'ألكول AllCall Reno Note70 3GB / 64GB', 6499, 7248, W1, None),
    (2, 10, 'أكشن ACTION F150 A7 Pro 4GB / 64GB', 6449, 7248, W1, None),
    (2, 11, 'أكشن ACTION F150 A7 3GB / 32GB', 4799, 5382, W1, None),
    (2, 12, 'ديجيت DIGIT Air 4G Feature Phone 2GB RAM / 16GB', 2699, 3029, W1, None),
    # ص٣ — الإكسسوارات (٣×٣) — كارت OTW-324 مكرر حرفيًا من ص١ (نفس الموديل ونفس السعر) → صف واحد
    (3, 1, 'اوريمو سمارت ووتش OSW-814S', 2699, 3269, W1Y, None),
    (3, 2, 'اوريمو سمارت ووتش OSW-8033', 1299, 1619, W1Y, None),
    (3, 3, 'اوريمو إيربودز SpaceBuds2 OTW-631', 2149, 2638, W1Y, None),
    (3, 4, 'اوريمو إيربودز لاسلكي OTW-325', 1199, 1519, W1Y, None),
    (3, 5, 'اوريمو إيربودز SpaceBuds OTW-323SP', 1125, 1206, W1Y, None),
    (3, 7, 'إنفينكس سمارت ووتش Xwatch 3 GT XW3GT', 1899, 2139, W1Y, None),
    (3, 8, 'إنفينكس إيربودز Buds NC TWS XE28', 1349, 1619, W1Y, None),
    (3, 9, 'ماجنتيك باور بانك MJ-04 10000 mAh', 375, 517, W1Y, None),
    # ص٤ — الصوتيات (٣×٣) — كارت MT-322 مكرر من ص١ (نفس الموديل ونفس السعر) → صف واحد
    (4, 1, 'ميدياديك سبووفر MT-5019B', 3499, 4459, W1Y, None),
    (4, 3, 'تايجر سبووفر RC-8200 ٨ بوصة', 5499, 6385, W2Y, None),
    (4, 4, 'بلاتينيوم سبيكر ترولي AH-8050', 4199, 4540, W1Y, None),
    (4, 5, 'بلاتينيوم سبووفر 2.1 AH-6060', 3449, 4159, W1Y, None),
    (4, 6, 'بلاتينيوم سبووفر 2.1 AH-4004', 2699, 2839, W1Y, None),
    (4, 7, 'بلاتينيوم سبيكر AH-620', 799, 1199, W1Y, None),
    (4, 8, 'هامر سبووفر ٥ بوصة H-5000', 999, 1246, W1Y, None),
    (4, 9, 'إرما سبووفر CE-4000', 749, 895, W1Y, None),
    # ص٥ — إكسسوارات (٣×٣)
    (5, 1, 'إرما سبيكر لاسلكي GT-716', 975, 1127, W6M, None),
    (5, 2, 'إرما سبيكر لاسلكي GT-715', 925, 1067, W6M, None),
    (5, 3, 'إرما سبيكر لاسلكي GT-710', 625, 740, W6M, None),
    (5, 4, 'استرا ريسيفر Astra Magic Pro', 899, 1028, W1Y, None),
    (5, 5, 'بنجامين ريسيفر FHD USB - 9000U GOLD', 575, 682, W1Y, None),
    (5, 6, 'ترومان ريسيفر TM-AN38', 675, 790, W1Y, None),
    (5, 7, 'هايبر ريسيفر X4 Receiver Full HD', 799, 926, W1Y, None),
    (5, 8, 'هايفر ستاند متحرك فراشة (P5) 32:75 / 32:60', 899, 1252, W1Y, None),
    (5, 9, 'هايفر ستاند حائط فورا متحرك (AM-10A) 32:65', 799, 1152, W1Y, None),
]

GRID = {
    1: ([4.0, 38.5, 67.0], [34.5, 28.5, 29.0], [74.2], [20.8]),
    2: ([0.5, 33.7, 66.9], [33.0, 33.0, 33.0], [11.4, 32.6, 53.2, 73.8], [20.6, 20.2, 20.2, 19.7]),
    3: ([0.5, 33.7, 66.9], [33.0, 33.0, 33.0], [11.8, 40.4, 67.6], [28.0, 26.6, 26.6]),
    4: ([0.5, 33.7, 66.9], [33.0, 33.0, 33.0], [11.8, 40.4, 67.6], [28.0, 26.6, 26.6]),
    5: ([0.5, 33.7, 66.9], [33.0, 33.0, 33.0], [11.8, 40.4, 67.6], [28.0, 26.6, 26.6]),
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
        new = {r['id']: r for r in rows}
        out, seen = [], set()
        for r in data:
            if str(r.get('id')) in new:
                out.append(new[str(r['id'])]); seen.add(str(r['id']))
            else:
                out.append(r)
        added = [r for k, r in new.items() if k not in seen]
        data = out + added
        with open(path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('updated', len(seen), 'added', len(added), 'total', len(data))


if __name__ == '__main__':
    main()
