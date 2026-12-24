#!/usr/bin/env python3
"""هايبر بنده / weekend-offers-ricon-plaza-mall, pages 7-10 (cleaning, drinks, bakery, frozen).

Offers valid 24 to 26 December 2026 or until stock runs out, Ricon Plaza branch only.
p07 cards print a money saving, not a percentage, so printedDiscount is None there.
p09 card 1 and p10 card 2 print an «اكبر حجم» name plus a 1 kg weight icon; the weight
icon is recorded in sizeNote and not turned into a size, because an icon does not say
whether it is the weight or the price basis.
p08 card 2 prints 320 ml on the card while the can prints 300 ml; the card wins and the
difference is noted.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = 'هايبر بنده'
SLUG = 'hyper-panda/weekend-offers-ricon-plaza-mall'
DIR = 'magazines/hyper-panda/weekend-offers-ricon-plaza-mall'
SRC_WEB = 'https://www.wowdeals.me/eg/hyper-panda/catalogs/weekend-offers-ricon-plaza-mall'
START, END = '2026-12-24', '2026-12-26'
DATETEXT = 'العروض سارية من ٢٤ ديسمبر وحتى ٢٦ ديسمبر ٢٠٢٦ أو حتى نفاد الكمية'
BRANCH = 'فروع مول ريكون بلازا'

# (page, n, name, price, old, size, sv, su, pc, up, cat, box, pdisc, note)
CARDS = [
    (7, 1, 'فيبا سائل تنظيف اطباق ٣ كجم + فيبا بلس ٣ كجم', 279.95, 400.95,
     '٣ كجم + ٣ كجم', 6000, 'g', 2, 46.66, 'منظفات', [4, 25.5, 92, 29], None,
     'الكارت مطبوع «وفر 30%» — نسبة صح (30.2%) · الإجمالي ٦ كجم'),
    (7, 2, 'اوكسي مسحوق للغسالات الاوتوماتيك ٨+١ كجم', 479.95, 532.95,
     '٨+١ كجم', 9000, 'g', 1, 53.33, 'منظفات', [4, 57, 46, 31], 10,
     'الإجمالي ٩ كجم (مطبوع على العبوة)'),
    (7, 3, 'بابيا مناديل وجه ٥٠٠ منديل × ٦ قطع', 169.95, 214.95,
     '٥٠٠ منديل × ٦ قطع', 3000, 'pcs', 6, 0.06, 'مناديل وورقيات', [52, 57, 44, 31], 21,
     'العدد من العلبة: 500×6 = ٣٠٠٠ منديل'),
    (8, 1, 'ابوعوف قهوه محوج ٢٠٠ جم انواع', 224.95, 325.95,
     '٢٠٠ جم', 200, 'g', 1, 1124.75, 'بقالة', [3.5, 25, 45, 26.5], 31, ''),
    (8, 2, 'في كولا مشروب غازي ٣٢٠ مل انواع', 11.95, 14.95,
     '٣٢٠ مل', 320, 'ml', 1, 37.34, 'مشروبات', [50.5, 25, 46, 26.5], 20,
     'العلبة مطبوع عليها ٣٠٠ مل — الكارت هو المرجع'),
    (8, 3, 'المراعي حليب محلي ٢٠٠ مل انواع عدا الدبل شوكولاته', 10.95, 14.95,
     '٢٠٠ مل', 200, 'ml', 1, 54.75, 'ألبان وأجبان', [3.5, 53.5, 45, 26.5], 27, ''),
    (8, 4, 'جوريلا مشروب طاقة ٢٥٠ مل انواع', 12.50, 24.95,
     '٢٥٠ مل', 250, 'ml', 1, 50.0, 'مشروبات', [50.5, 53.5, 46, 26.5], 50, ''),
    (9, 1, 'بسبوسه ساده اكبر حجم', 99.95, 139.95,
     'اكبر حجم', None, None, 1, None, 'مخبوزات', [4, 25.5, 92, 29], 29,
     'شارة الكارت: ١ كجم'),
    (9, 2, 'فطير كبير', 51.95, 61.95,
     'كبير', None, None, 1, None, 'مخبوزات', [4, 57, 46, 31], 16, ''),
    (9, 3, 'فوتوشا بالجبنه القطعة', 24.95, 29.95,
     '', None, None, 1, None, 'مخبوزات', [52, 57, 44, 31], 17, ''),
    (10, 1, 'وادي فود دجاج مجمد ١٠٠٠ جم', 139.95, 174.95,
     '١٠٠٠ جم', 1000, 'g', 1, 139.95, 'لحوم ودواجن وأسماك', [3.5, 25, 45, 26.5], 20, ''),
    (10, 2, 'العابد بط مجمد اكبر حجم', 109.95, 149.95,
     'اكبر حجم', None, None, 1, None, 'لحوم ودواجن وأسماك', [50.5, 25, 46, 26.5], 27,
     'شارة الكارت: ١ كجم'),
    (10, 3, 'مونتانا ملوخية ٤٠٠ جم', 16.95, 20.95,
     '٤٠٠ جم', 400, 'g', 1, 42.38, 'مجمدات', [3.5, 53.5, 45, 26.5], 19, ''),
    (10, 4, 'بنده بطاطس للقلي ٢٫٥ كجم', 149.95, 179.95,
     '٢٫٥ كجم', 2500, 'g', 1, 59.98, 'مجمدات', [50.5, 53.5, 46, 26.5], 17, ''),
]


def build():
    out = []
    for page, n, name, price, old, size, sv, su, pc, up, cat, bx, pdisc, note in CARDS:
        calc = round((old - price) * 100.0 / old, 1) if old else None
        basis = {'g': 'كجم', 'ml': 'لتر', 'pcs': 'قطعة'}.get(su)
        utype = {'g': 'وزن', 'ml': 'حجم', 'pcs': 'عدد'}.get(su)
        out.append({
            'id': 'panda-ricon-p%02d-%02d' % (page, n),
            'store': STORE, 'name': name,
            'price': float(price), 'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'until_stock', 'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': basis, 'unitType': utype, 'unitPrice': up,
            'packCount': pc, 'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page), 'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page), 'srcBox': list(bx), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': float(price),
            'productKey': name.replace(' ', ''),
            'availabilityNote': 'حتى نفاد الكمية', 'branchNote': BRANCH,
            'sizeNote': note,
            'printedDiscount': pdisc,
            'printedSavings': round(old - price, 2) if old else None,
            'discountCalc': calc,
        })
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, '..', 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        ids = {r['id'] for r in data}
        rows = [r for r in rows if r['id'] not in ids]
        data.extend(rows)
        try:
            from fix_printed_discount import normalize
            normalize(data)
        except Exception as e:
            print('fix_printed_discount skipped:', e)
        with open(p, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
        import subprocess
        rc = subprocess.call(['python3', os.path.join(HERE, 'precommit-check.py')])
        if rc:
            print('PRECOMMIT CHECK FAILED - do not commit')
            sys.exit(rc)
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['name'][:44], '|', r['price'], r['oldPrice'], '|', r['size'], r['sizeValue'], r['unitPrice'], '| calc', r['discountCalc'], 'printed', r['printedDiscount'])
