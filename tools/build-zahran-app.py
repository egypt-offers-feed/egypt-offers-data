#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت — عروض التطبيق ٢٨–٣٠ ديسمبر ٢٠٢٦ (١٦ صفحة)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from importlib.machinery import SourceFileLoader
pkey = SourceFileLoader('m', os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                          'build-el-mahlawy-eom.py')).load_module().pkey

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'زهران'
SLUG = 'zahran-market/app-exclusive-offers-1'
START, END = '2026-12-28', '2026-12-30'
DATETEXT = '٢٨–٣٠ ديسمبر ٢٠٢٦'
SRCWEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/app-exclusive-offers-1'
BRANCH = ''

# كارت كبير شمال + كارتين فوق بعض يمين (صفحة 1475x1475)
_L = [11.0, 19.1, 39.0, 74.2]
_RT = [50.4, 19.6, 38.7, 34.2]
_RB = [50.8, 56.0, 38.3, 30.8]
# شبكة 2×2
_TL = [11.0, 19.6, 39.0, 36.4]
_TR = [50.8, 19.6, 38.3, 36.4]
_BL = [11.0, 57.4, 39.0, 35.9]
_BR = [50.8, 57.4, 38.3, 35.9]
# كارت عريض فوق + كارتين تحت
_WT = [11.0, 19.6, 77.6, 34.5]
_BL2 = [11.0, 55.5, 39.0, 37.8]
_BR2 = [50.8, 55.5, 37.8, 37.8]
# كارتين كبار فوق + ٣ صغيرة تحت
_TL2 = [7.0, 19.1, 41.0, 36.9]
_TR2 = [50.8, 19.1, 41.1, 36.9]
_S1 = [7.0, 57.4, 27.0, 35.9]
_S2 = [35.9, 57.4, 27.5, 35.9]
_S3 = [64.8, 57.4, 27.1, 35.9]
_TLW = [7.0, 19.1, 27.5, 36.9]
_TRW = [35.9, 19.1, 56.0, 36.9]

PAGES = {
 2: ('أجبان ولحوم باردة', [
   ("ماينز شيدر طبيعي", 100.00, 118.75, "٢٥٠ جرام", 250, "g", "كجم", "وزن", None, _L, 16, 18.75),
   ("حلواني لانشون بقري - دجاج اطعم", 75.00, 107.50, "٢٥٠ جرام", 250, "g", "كجم", "وزن", None, _RT, 30, 32.50),
   ("فريكو جبنة ايدام هولندي سادة", 150.00, 181.25, "٢٥٠ جرام", 250, "g", "كجم", "وزن", None, _RB, 17, 31.25),
 ]),
 3: ('لحوم مجمدة', [
   ("ريتش هوت دوج ٩٠٠ جرام", 165.00, 251.00, "٩٠٠ جرام", 900, "g", "كجم", "وزن", None, _TL, 34, 86.00),
   ("ريتش برجر كيلو", 220.00, 329.00, "١ كجم", 1000, "g", "كجم", "وزن", None, _TR, 33, 109.00),
   ("ريتش كفتة ٨٥٠ جرام", 190.00, 282.00, "٨٥٠ جرام", 850, "g", "كجم", "وزن", None, _BL, 33, 92.00),
   ("ريتش ستيك برجر ٦٠٠ جرام", 205.00, 309.00, "٦٠٠ جرام", 600, "g", "كجم", "وزن", None, _BR, 34, 104.00),
 ]),
 4: ('أرز ودقيق', [
   ("العاصم ارز ٥ كجم", 170.00, 191.00, "٥ كجم", 5, "kg", "كجم", "وزن", None, _TL, 11, 21.00),
   ("العاصم ارز ١ كجم", 35.00, 40.00, "١ كجم", 1, "kg", "كجم", "وزن", None, _TR, 13, 5.00),
   ("الضحى دقيق ١ كجم", 30.00, 44.00, "١ كجم", 1, "kg", "كجم", "وزن", None, _BL, 32, 14.00),
   ("البلدى أرز ١ كجم", 29.00, 39.50, "١ كجم", 1, "kg", "كجم", "وزن", None, _BR, 27, 10.50),
 ]),
 5: ('بقالة', [
   ("الوزا صلصه طماطم ٣٨٠ جم", 30.95, 46.00, "٣٨٠ جم", 380, "g", "كجم", "وزن", None, _TL, 33, 15.00),
   ("الضحى مكرونة انواع ٤٠٠ جم", 22.95, 32.00, "٤٠٠ جم", 400, "g", "كجم", "وزن", None, _TR, 28, 9.00),
   ("المراد / البلدى سكر ١ كجم", 29.00, 35.00, "١ كجم", 1, "kg", "كجم", "وزن", None, _BL, 17, 6.00),
   ("قلية / هدية زيت", 94.00, 101.00, "", None, None, None, None, None, _BR, 7, 7.00),
 ]),
 6: ('بقالة', [
   ("جزيرة العرب بن سادة فاتح - وسط ١٠٠ جم", 50.00, 83.00, "١٠٠ جم", 100, "g", "كجم", "وزن", None, _TL, 40, 33.00),
   ("ليبتون شاى توليفة جديدة مميزة ١٠٠ فلتر", 110.00, 129.95, "١٠٠ فلتر", 100, "pcs", "قطعة", "عدد", 100, _TR, 15, 19.95),
   ("رويال اعشاب ينسون - نعناع - كركدية ٥٠ فلتر", 53.50, 65.00, "٥٠ فلتر", 50, "pcs", "قطعة", "عدد", 50, _BL, 18, 11.50),
   ("رويال اعشاب ينسون - نعناع - كركدية ٢٠ فلتر", 24.25, 31.50, "٢٠ فلتر", 20, "pcs", "قطعة", "عدد", 20, _BR, 23, 7.25),
 ]),
 7: ('ألبان ومشروبات', [
   ("لامار لبن كامل - نصف - خالى الدسم - زيرو فات ١ لتر", 49.95, 56.00, "١ لتر", 1, "l", "لتر", "حجم", None, _WT, 11, 6.00),
   ("كوكاكولا - سبرايت - زيرو - فانتا برتقال - تفاح احمر كاز ٣٢٠ مل", 13.95, 16.00, "٣٢٠ مل", 320, "ml", "لتر", "حجم", None, _BL2, 13, 2.00),
   ("المراعي لبن موز - فراولة - شوكولاتة ٢٢٠ مل * ٦ قطع وفر ٦ جنيه", 70.00, 85.50, "٢٢٠ مل * ٦ قطع", 1320, "ml", "لتر", "حجم", 6, _BR2, 18, 15.50),
 ]),
 8: ('حلويات وشوكولاتة', [
   ("سليبريشن شوكولاتة 163g", 199.00, 250.00, "163 جم", 163, "g", "كجم", "وزن", None, _TL2, 20, 51.00),
   ("سليبريشن شوكولاتة 550g", 699.00, 850.00, "550 جم", 550, "g", "كجم", "وزن", None, _TR2, 18, 151.00),
   ("ميلكا شوكولاتة مصرى انواع ٩٠ جم", 80.00, 110.00, "٩٠ جم", 90, "g", "كجم", "وزن", None, _S1, 27, 30.00),
   ("ام&امز شوكولاتة مالتي باك ٣ قطع ٤٥ جم", 120.00, 150.00, "٣ قطع ٤٥ جم", 135, "g", "كجم", "وزن", 3, _S2, 20, 30.00),
   ("سنيكرز شوكولاتة ٢٣ جم ٥ قطع فايو اوفر", 99.00, 105.00, "٥ قطع ٢٣ جم", 115, "g", "كجم", "وزن", 5, _S3, 6, 6.00),
 ]),
 9: ('حلويات وشوكولاتة', [
   ("باونتى شوكولاتة ٣٠ جم ٣ قطع فايو اوفر", 110.00, 120.00, "٣ قطع ٣٠ جم", 90, "g", "كجم", "وزن", 3, _TLW, 8, 10.00),
   ("ام اند امز شوكولاتة - سودانى ١٥٠ جم", 169.00, 200.00, "١٥٠ جم", 150, "g", "كجم", "وزن", None, _TRW, 16, 31.00),
   ("سنيكرز شوكولاتة ٤٥ جم ٣ قطع فايو اوفر", 99.00, 108.00, "٣ قطع ٤٥ جم", 135, "g", "كجم", "وزن", 3, _S1, 8, 9.00),
   ("ام اند امز شوكولاتة - سودانى ١٠٠ جم", 99.00, 125.00, "١٠٠ جم", 100, "g", "كجم", "وزن", None, _S2, 21, 26.00),
   ("جالاكسى شوكولاتة ٣٦٫٤٠ جم ٤+١ قطعة", 150.00, 160.00, "٣٦٫٤٠ جم ٤+١ قطعة", None, None, None, None, None, _S3, 6, 10.00),
 ]),
}


def build(pages=None):
    rows = []
    for p in sorted(PAGES):
        if pages and p not in pages:
            continue
        cat, cards = PAGES[p]
        for i, t in enumerate(cards, 1):
            (name, price, old, size, sv, su, ub, ut, pc, bx, pdisc, psav) = t[:12]
            rowcat = t[12] if len(t) == 13 else cat
            up = None
            if sv and su in ('g', 'ml'):
                up = round(price / (sv / 1000.0), 2)
            elif sv and su in ('kg', 'l', 'pcs'):
                up = round(price / sv, 2)
            rows.append({
                'id': f'zahran-app-p{p:02d}-{i:02d}', 'store': STORE, 'name': name,
                'price': price, 'oldPrice': old,
                'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
                'category': rowcat, 'image': '', 'size': size,
                'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut,
                'unitPrice': up, 'alsoAt': [],
                'srcPage': f'magazines/{SLUG}/p{p:02d}', 'pageNo': p,
                'flyerFile': f'magazines/{SLUG}/p{p:02d}.jpg', 'srcBox': list(bx), 'srcWeb': SRCWEB,
                'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': price,
                'productKey': pkey(name, size), 'availabilityNote': '', 'branchNote': BRANCH,
                'packCount': pc, 'printedDiscount': pdisc, 'printedSavings': psav,
                'discountCalc': round((old - price) / old * 100) if old and old > price else None,
            })
    return rows


def main():
    pages = None
    if '--pages' in sys.argv:
        pages = {int(x) for x in sys.argv[sys.argv.index('--pages') + 1].split(',')}
    rows = build(pages)
    for r in rows:
        print(f"{r['id']:22s} {r['price']:>8.2f} old={str(r['oldPrice']):>8s} up={str(r['unitPrice']):>8s} {r['name'][:38]}")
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
