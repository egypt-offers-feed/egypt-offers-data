#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 36 (Beauty & Personal Care) - 11 cards.

Toothbrushes, deodorant sprays, a Garnier cream, a Gillette razor and Migo grooming
tools under the "Beauty & Personal Care" header. Every card prints a yellow DISCOUNT %
badge over a red price tag; printedDiscount is that badge and matches (old-price)/old
within one point for all eleven rows.
The left column is one tall card (three Migo toothbrushes) whose price tag sits level
with the second band; the header strip sits above the Dove card only.
Two printed savings claims were dropped from names because they contradict the prices:
Rexona "خصم ٢٥ جنيه" (168-150 = 18) and Axe "خصم ١٥٪" (179-158 = 11.7%).
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p36'
PAGENO = 36
STORE = 'زهران ماركت'
SLUG = 'zahran-market/happy-new-year'
DIR = 'magazines/zahran-market/happy-new-year'
SRC_WEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/happy-new-year'
START, END = '2026-12-24', '2027-01-09'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ - ٩ يناير ٢٠٢٧'
BRANCH = 'الإسكندرية · القاهرة · الدلتا · السكة'
CAT = 'العناية الشخصية'

# (card, name, price, old, size, sizeValue, sizeUnit, packCount, printedDiscount, sizeNote, box)
# box = [x%, y%, w%, h%] measured on the 1650x1650 page.
CARDS = [
    (1, 'ميجو فرشاة اسنان التي بكتيريا ميديوم - سوفت - هارد', 30.0, 46.0,
     None, None, None, None, 35, None, [0.8, 9.0, 24.8, 52.5]),
    (2, 'ريكسونا انواع ١٦٠ مل', 150.0, 168.0,
     '١٦٠ مل', 160, 'ml', 1, 11, None, [25.6, 9.0, 25.0, 24.5]),
    (3, 'اكس اسبراي انواع ١٦٠ مل', 158.0, 179.0,
     '١٦٠ مل', 160, 'ml', 1, 12, None, [51.0, 9.0, 23.0, 24.5]),
    (4, 'دوف اسبراي انواع ١٦٠ مل', 185.0, 210.0,
     '١٦٠ مل', 160, 'ml', 1, 12, None, [74.2, 9.0, 24.8, 24.5]),
    (5, 'سيجنال فرشاة اسنان ابيض لامع متوسط - عميق - ناعمة', 95.0, 106.0,
     None, None, None, None, 10, None, [25.6, 35.2, 25.0, 29.0]),
    (6, 'جلو اند لفي كريم ملتي فيتامين متطور ١٨ جم', 17.0, 19.0,
     '١٨ جم', 18, 'g', 1, 11, None, [51.0, 35.2, 23.0, 29.0]),
    (7, 'جيليت ماكينة حلاقة بلو تو بلاس حريمي ٥ قطع', 75.0, 85.0,
     '٥ قطع', 5, 'pcs', 5, 12, None, [74.2, 35.2, 24.8, 29.0]),
    (8, 'ميجو مشط شعر ساطور اكريلك', 20.0, 34.0,
     None, None, None, None, 41, None, [0.8, 65.4, 24.8, 26.5]),
    (9, 'ميجو فرشاة شعر فك تشابك سيليكون', 45.0, 75.5,
     None, None, None, None, 40, None, [25.6, 65.4, 25.0, 26.5]),
    (10, 'ميجو لوفة حمام صغير سبا', 57.0, 88.5,
     None, None, None, None, 36, None, [51.0, 65.4, 23.0, 26.5]),
    (11, 'ميجو قطن ٤٠٠ عود مستطيل', 33.0, 51.5,
     '٤٠٠ عود', 400, 'pcs', 1, 36, None, [74.2, 65.4, 24.8, 26.5]),
]

def pkey(name, size):
    return (name.replace(' ', '') + '|' + (size or '').replace(' ', ''))


def unit_bits(sizeUnit, sv, price):
    if not sizeUnit or not sv:
        return '', '', None
    if sizeUnit == 'kg':
        return 'كجم', 'وزن', round(price / sv, 2)
    if sizeUnit == 'g':
        return 'كجم', 'وزن', round(price / (sv / 1000.0), 2)
    if sizeUnit == 'l':
        return 'لتر', 'حجم', round(price / sv, 2)
    if sizeUnit == 'ml':
        return 'لتر', 'حجم', round(price / (sv / 1000.0), 2)
    if sizeUnit == 'pcs':
        return 'قطعة', 'قطعة', round(price / sv, 2)
    return '', '', None


def build():
    out = []
    seq = {}
    for card, name, price, old, size, sv, su, pack, pd, note, bx in CARDS:
        seq[card] = seq.get(card, 0) + 1
        idx = ('%02d' % card) if seq[card] == 1 else ('%02d%s' % (card, chr(96 + seq[card])))
        ub, ut, up = unit_bits(su, sv, price)
        if su in ('g', 'ml') and sv and sv <= 50:   # non-food at <=50 g/ml: no unit price
            ub, ut, up = '', '', None
        calc = round((old - price) * 100.0 / old, 1) if old else None
        if pd is not None and calc is not None and abs(pd - calc) > 1:
            pd = None
        out.append({
            'id': 'zahran-hny-%s-%s' % (PAGE, idx),
            'store': STORE, 'name': name,
            'price': float(price),
            'oldPrice': float(old) if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'until_stock', 'category': CAT, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ub, 'unitType': ut, 'unitPrice': up,
            'packCount': pack, 'alsoAt': [],
            'srcPage': '%s/%s' % (SLUG, PAGE), 'pageNo': PAGENO,
            'flyerFile': '%s/%s.jpg' % (DIR, PAGE), 'srcBox': list(bx), 'srcWeb': SRC_WEB,
            'printedDiscount': pd, 'printedSavings': None,
            'discountCalc': calc,
            'availabilityNote': 'حتى نفاد الكمية', 'branchNote': BRANCH,
            'sizeNote': note, 'productKey': pkey(name, size),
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
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], r['sizeValue'], r['unitPrice'], '| pd', r['printedDiscount'], 'calc', r['discountCalc'], '| box', r['srcBox'])
