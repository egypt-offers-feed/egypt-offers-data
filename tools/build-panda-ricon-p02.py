#!/usr/bin/env python3
"""هايبر بنده / weekend-offers-ricon-plaza-mall, pages 2-6 (appliances, home).

Offers valid 24 to 26 December 2026 or until stock runs out, Ricon Plaza branch only.
Every card on these pages prints a MONEY saving («وفر 750 EGP»), not a percentage,
so printedDiscount is None and the amount is recorded in sizeNote.
p06 card 1 prints a secondary «متوفر أيضًا فانله حمله ٣ قطع بسعر 189.95» tag inside
the card's own price area; it is noted, not built as a row, because a separate row
there would put another row's price tag inside card 1's box.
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
    (2, 1, 'تورنيدو محضرة طعام 1000SG', 3849, 4599, '', None, None, None, None,
     'منزل وأجهزة', [4.5, 25.5, 91, 61], None,
     'الكارت مطبوع «وفر 750 EGP» — مبلغ مش نسبة · ١٠٠٠ وات · وعاء ٤ لتر · دورق ١٫٥ لتر · ضمان سنة'),
    (3, 1, 'ال جي شاشة ٥٠ بوصة سمارت 4K NU850B', 18899, 22999, '٥٠ بوصة', None, None, None, None,
     'منزل وأجهزة', [4, 25, 92, 61], None,
     'الكارت مطبوع «وفر 4100 EGP» — مبلغ مش نسبة · ضمان سنتين'),
    (4, 1, 'فريش سخان ٥٠ لتر ريبلكس أبيض', 3399, 3999, '٥٠ لتر', None, None, None, None,
     'منزل وأجهزة', [4, 25, 92, 61], None,
     'الكارت مطبوع «وفر 600 EGP» — مبلغ مش نسبة · ضمان ٣ سنين'),
    (5, 1, 'التا شاشة ٤٣ بوصة HD بدون فريم ALTA', 7699, 8999, '٤٣ بوصة', None, None, None, None,
     'منزل وأجهزة', [4, 25, 92, 61], None,
     'الكارت مطبوع «وفر 1300 EGP» — مبلغ مش نسبة · RF · 2HDMI · 2USB · ضمان سنتين'),
    (6, 1, 'الامبراطور فانله نصف كم رجالي (٣ قطع)', 199.95, 419.95, '٣ قطع', 3, 'pcs', None, 66.65,
     'ملابس', [3.4, 25.0, 32.2, 31.7], 52,
     'الكارت مطبوع «متوفر أيضًا فانله حمله ٣ قطع بسعر 189.95» — مش صف لوحده'),
    (6, 2, 'البتال بطانية ساده دبل كبير', 849.95, 1399.95, 'دبل كبير', None, None, None, None,
     'منزل وأجهزة', [36.2, 25.0, 31.6, 31.7], 39, ''),
    (6, 3, 'النساجون سجاده مقاس ١٢٠×١٨٠ سم أشكال', 279.95, 599.95, '١٢٠×١٨٠ سم', None, None, None, None,
     'منزل وأجهزة', [68.5, 25.0, 29.1, 31.7], 53, ''),
    (6, 4, 'سيتي جلاس بوله لوسي كبيرة', 24.95, 59.95, 'كبيرة', None, None, None, None,
     'منزل وأجهزة', [3.4, 58.3, 32.2, 30.1], 58, ''),
    (6, 5, 'جراندي طقم طهي تيتانيوم مشكل ٩ قطع', 1499.95, 1999, '٩ قطع', 9, 'pcs', None, 166.66,
     'منزل وأجهزة', [36.2, 58.3, 31.6, 30.1], 25, ''),
    (6, 6, 'زجاجه مياه رياضيه حافظه الوان', 179.95, 379.95, '', None, None, None, None,
     'منزل وأجهزة', [68.5, 58.3, 29.1, 30.1], 53, ''),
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
