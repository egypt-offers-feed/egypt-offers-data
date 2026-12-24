#!/usr/bin/env python3
"""
zahran-market / happy-new-year, page 41 (Household) - 12 cards, last page.

Four columns by three bands: Hero Plast and Zahran fridge containers, a Tonkita mop refill,
an Arix floor towel, Migoo wooden hangers and paper straws, then four Nova bathroom and
floor brushes. No card prints a pack size in weight or volume, so no row carries a
sizeValue or a unit price; printedDiscount is the yellow DISCOUNT badge and matches
(old-price)/old within one point for all twelve rows.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p41'
PAGENO = 41
STORE = 'زهران ماركت'
SLUG = 'zahran-market/happy-new-year'
DIR = 'magazines/zahran-market/happy-new-year'
SRC_WEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/happy-new-year'
START, END = '2026-12-24', '2027-01-09'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ - ٩ يناير ٢٠٢٧'
BRANCH = 'الإسكندرية · القاهرة · الدلتا · السكة'
CAT = 'منزل وأجهزة'

# (card, name, price, old, size, sizeValue, sizeUnit, packCount, printedDiscount, sizeNote, box)
# box = [x%, y%, w%, h%] measured on the 1650x1650 page.
CARDS = [
    (1, 'طقم علبة ثلاجة ٥ قطع مستطيل', 250.0, 499.0,
     None, None, None, None, 50, None, [3.4, 4.5, 22.2, 28.5]),
    (2, 'طقم علبة ثلاجة مستدير ٣ قطع', 99.0, 149.0,
     None, None, None, None, 34, None, [26.5, 4.5, 22.6, 28.5]),
    (3, 'علبة ثلاجة مستطيلة ٢.٥ لتر بالمؤشر', 65.0, 99.0,
     None, None, None, None, 34, None, [49.9, 4.5, 22.7, 28.5]),
    (4, 'طقم ثلاجة سليكون ٣ قطع زهران', 199.0, 419.0,
     None, None, None, None, 53, None, [73.2, 4.5, 23.6, 28.5]),
    (5, 'تونكيتا غيار موب قطن', 258.0, 316.0,
     None, None, None, None, 18, None, [3.4, 33.5, 22.2, 28.5]),
    (6, 'اريكس فوطة ارضية قطن', 87.0, 99.0,
     None, None, None, None, 12, None, [26.5, 33.5, 22.6, 28.5]),
    (7, 'ميجو ٣ شماعة خشب', 142.0, 175.0,
     None, None, None, None, 19, None, [49.9, 33.5, 22.7, 28.5]),
    (8, 'ميجو شاليموه ورقى الوان ٦٠ قطعة', 25.0, 36.0,
     None, None, None, None, 31, None, [73.2, 33.5, 23.6, 28.5]),
    (9, 'فرشة تواليت بالقاعدة نوفا مضاد للبكتيريا', 122.0, 205.0,
     None, None, None, None, 40, None, [3.4, 62.5, 22.2, 28.8]),
    (10, 'مساحة نوفا ٤٠ سم مضاد للبكتيريا', 89.0, 149.0,
     None, None, None, None, 40, None, [26.5, 62.5, 22.6, 28.8]),
    (11, 'فرشة بالجاروف صغير نوفا مضاد للبكتيريا', 75.0, 125.0,
     None, None, None, None, 40, None, [49.9, 62.5, 22.7, 28.8]),
    (12, 'فرشة بالجاروف كبير نوفا مضاد للبكتيريا', 85.0, 143.0,
     None, None, None, None, 41, None, [73.2, 62.5, 23.6, 28.8]),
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
