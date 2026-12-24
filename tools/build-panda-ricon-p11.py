#!/usr/bin/env python3
"""هايبر بنده / weekend-offers-ricon-plaza-mall, pages 12-15 (meat, produce, dairy, pasta/sugar).

Offers valid 24 to 26 December 2026 or until stock runs out, Ricon Plaza branch only.
p12 prints a money saving («وفر 100 EGP»), not a percentage, so printedDiscount is None there.
p13 produce cards and p12 carry a 1 kg weight icon: for produce the icon is the sale basis, so it
becomes the size «١ كجم» exactly as the same store's weekend-offers-3 p13 was built.
p14 card 4 prints «٩+٣ حجم ١٠٥ جم» (Almarai zabadi multipack): 12 cups of 105 g = 1260 g, which is
the total the per-kg unit price is taken from, the same model as the alrayah row for this product.
p15 card 3 prints a «BEST PRICE» badge and no old price, so oldPrice and printedDiscount stay empty.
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
    (12, 1, 'مفروم مجمد ١ كجم', 249.95, 349.95,
     '١ كجم', 1000, 'g', 1, 249.95, 'لحوم ودواجن وأسماك', [4.3, 25.7, 91.7, 62.0], None,
     'شارة الكارت: Frozen + وزن ١ كجم · الكارت مطبوع «وفر 100 EGP» — مبلغ مش نسبة'),
    (13, 1, 'برتقال بسرة اكبر حجم', 13.95, 32.95,
     '١ كجم', 1000, 'g', 1, 13.95, 'خضار وفاكهة', [4.3, 26.0, 45.0, 30.3], 58,
     'شارة الكارت: وزن ١ كجم'),
    (13, 2, 'تفاح احمر اكبر حجم', 59.95, 104.95,
     '١ كجم', 1000, 'g', 1, 59.95, 'خضار وفاكهة', [51.3, 26.0, 44.7, 30.3], 43,
     'شارة الكارت: وزن ١ كجم'),
    (13, 3, 'بطاطس اكبر حجم', 19.95, 36.95,
     '١ كجم', 1000, 'g', 1, 19.95, 'خضار وفاكهة', [4.3, 57.3, 45.0, 30.3], 46,
     'شارة الكارت: وزن ١ كجم'),
    (13, 4, 'يوسفي اكبر حجم', 17.95, 28.95,
     '١ كجم', 1000, 'g', 1, 17.95, 'خضار وفاكهة', [51.3, 57.3, 44.7, 30.3], 38,
     'شارة الكارت: وزن ١ كجم'),
    (14, 1, 'ماينز جبنه جوده ٢٥٠ جم', 102.50, 162.50,
     '٢٥٠ جم', 250, 'g', 1, 410.0, 'ألبان وأجبان', [4.3, 26.0, 29.7, 30.3], 37, ''),
    (14, 2, 'رويال جبنه فلمنك هولندى ٢٥٠ جم', 124.95, 174.95,
     '٢٥٠ جم', 250, 'g', 1, 499.8, 'ألبان وأجبان', [35.3, 26.0, 29.7, 30.3], 29, ''),
    (14, 3, 'جبنه شيدر طبيعى مستوردة ٢٥٠ جم', 87.50, 119.95,
     '٢٥٠ جم', 250, 'g', 1, 350.0, 'ألبان وأجبان', [66.3, 26.0, 29.7, 30.3], 27, ''),
    (14, 4, 'المراعي زيادي طبيعى او لايت ٩+٣ حجم ١٠٥ جم', 84.95, 112.95,
     '١٠٥ جم ٩+٣ قطعة', 1260, 'g', 12, 67.42, 'ألبان وأجبان', [4.3, 57.3, 29.7, 30.3], 25,
     'الإجمالي ١٢ كوب × ١٠٥ جم = ١٢٦٠ جم'),
    (14, 5, 'رودس جبنه فيتا طبيعى جولد ٥٠٠ جم', 89.95, 102.95,
     '٥٠٠ جم', 500, 'g', 1, 179.9, 'ألبان وأجبان', [35.3, 57.3, 29.7, 30.3], 13, ''),
    (14, 6, 'جبنه رومى بطارخ ٢٥٠ جم', 91.25, 109.95,
     '٢٥٠ جم', 250, 'g', 1, 365.0, 'ألبان وأجبان', [66.3, 57.3, 29.7, 30.3], 17, ''),
    (15, 1, 'هنية مكرونة ٤٠٠ جم انواع', 12.50, 14.95,
     '٤٠٠ جم', 400, 'g', 1, 31.25, 'مكرونة وأرز ودقيق', [4.3, 26.0, 91.7, 30.3], 16,
     'شارة الكارت: أنواع · ١ قطعة'),
    (15, 2, 'الساعة أرز مصر فاخر ١ كجم', 33.95, 38.95,
     '١ كجم', 1000, 'g', 1, 33.95, 'مكرونة وأرز ودقيق', [4.3, 57.3, 45.0, 30.3], 13, ''),
    (15, 3, 'أهل زمان سكر ابيض فاخر ١ كجم', 26.95, None,
     '١ كجم', 1000, 'g', 1, 26.95, 'سكر وحلويات', [51.3, 57.3, 44.7, 30.3], None,
     'شارة الكارت: BEST PRICE — بدون سعر قديم'),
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
            print(r['id'], r['name'][:46], '|', r['price'], r['oldPrice'], '|', r['size'], r['sizeValue'], r['unitPrice'], '| calc', r['discountCalc'], 'printed', r['printedDiscount'])
