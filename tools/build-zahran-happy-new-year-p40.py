#!/usr/bin/env python3
"""
zahran-market / happy-new-year, page 40 (Household) - 9 cards.

Kitchen appliances: Moulinex choppers, a kneader and a hand blender, Tefal air fryers,
a Tefal stick vacuum and two Tefal steam irons. Four columns; the air fryer in column three
and the vacuum in column four are tall and span two bands, as is the kneader in column one.
No card prints a pack size in weight or volume, so no row carries a sizeValue or a unit
price; printedDiscount is the yellow DISCOUNT badge and matches (old-price)/old within one
point for all nine rows.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p40'
PAGENO = 40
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
    (1, 'قطاعة ايزي بريس ٥٠٠ واط مولينكس ٤ شفرات', 1899.0, 2199.0,
     None, None, None, None, 14, None, [2.6, 4.5, 23.4, 28.5]),
    (2, 'قلاية تحمير ايزي فراى ماكس ديجيتال ٥ لتر - تيفال', 6699.0, 8999.0,
     None, None, None, None, 26, None, [26.4, 4.5, 23.0, 28.5]),
    (3, 'قلاية تحمير ايزي فراى ماكس ٥ لتر تيفال', 5499.0, 7999.0,
     None, None, None, None, 31, None, [49.6, 4.5, 23.2, 57.3]),
    (4, 'مكنسة تيفال اكسبيرت', 7999.0, 8999.0,
     None, None, None, None, 11, None, [73.0, 4.5, 24.3, 57.3]),
    (5, 'كبة ماستر شوب ١٠٠٠ واط مولينكس', 2549.0, 3299.0,
     None, None, None, None, 23, None, [2.6, 33.0, 23.4, 58.5]),
    (6, 'مولينكس قطاعة بصل وثوم + مولونخية بونتو ٥٠٠ واط ابيض', 1599.0, 1999.0,
     None, None, None, None, 20, None, [26.4, 33.0, 23.0, 28.8]),
    (7, 'قطاعة بصل وثوم ٥٠٠ واط مولينكس ابيض', 1399.0, 1799.0,
     None, None, None, None, 22, None, [26.4, 62.0, 23.0, 29.5]),
    (8, 'مكواة تيفال ستيم ٢٥٠٠ واط أزرق/رمادي', 1899.0, 2299.0,
     None, None, None, None, 17, None, [49.6, 62.0, 23.2, 29.5]),
    (9, 'مكواة تيفال ستيم ٢٦٠٠ واط أزرق/ابيض', 1699.0, 1999.0,
     None, None, None, None, 15, None, [73.0, 62.0, 24.3, 29.5]),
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
