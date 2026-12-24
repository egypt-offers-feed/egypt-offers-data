#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 35 (Beauty & Personal Care) - 10 cards, 3 bands.

Hair care, oral care, soap and shower gel under the "التحميل والعناية الشخصية" header.
Every card prints a yellow DISCOUNT % badge over a red price tag; printedDiscount comes
from that badge and matches (old-price)/old within one point for all ten rows.
The Pantene card is tall (spans the first two bands) with its badge at the bottom.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p35'
PAGENO = 35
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
    (1, 'دوف شاور التغذية بعمق مرطب ٦٠٠ مل', 105.0, 119.0,
     '٦٠٠ مل', 600, 'ml', 1, 12, None, [1.2, 5.5, 25.4, 27.5]),
    (2, 'شامبو جليس انواع ٤٠٠ مل', 122.0, 150.0,
     '٤٠٠ مل', 400, 'ml', 1, 19, None, [26.7, 5.5, 44.8, 27.5]),
    (3, 'بانتين شامبو ضد التساقط ٢٠٠ مل', 99.0, 114.0,
     '٢٠٠ مل', 200, 'ml', 1, 13, None, [71.5, 9.7, 27.9, 52.4]),
    (4, 'سيجنال معجون أسنان مكافح التسوس نعناع ١٢٠ مل', 45.0, 51.0,
     '١٢٠ مل', 120, 'ml', 1, 12, None, [1.2, 33.9, 25.5, 27.4]),
    (5, 'دوف صابون وجة ورمان ابيض لافندر ٩٠ جم', 44.0, 51.0,
     '٩٠ جم', 90, 'g', 1, 14, None, [26.7, 33.9, 23.4, 27.4]),
    (6, 'لوكس شاور انواع ٥٠٠ مل', 95.0, 105.0,
     '٥٠٠ مل', 500, 'ml', 1, 10, '+ لوفة هدية', [50.1, 33.9, 23.2, 27.4]),
    (7, 'فريدا هاند ووش انواع ٢٥٠ مل', 62.0, 70.0,
     '٢٥٠ مل', 250, 'ml', 1, 11, None, [1.2, 63.2, 25.5, 29.0]),
    (8, 'لوكس هاند ووش انواع ٥٠٠ مل', 85.0, 96.0,
     '٥٠٠ مل', 500, 'ml', 1, 11, None, [26.7, 63.2, 23.4, 29.0]),
    (9, 'ديتول صابون انواع ١١٠ جم ٤ قطع', 147.0, 162.0,
     '١١٠ جم × ٤', 440, 'g', 4, 9, None, [50.1, 63.2, 23.2, 29.0]),
    (10, 'لوكس صابون انواع ١٢٠ جم ٤ قطع عبوة التوفير', 150.0, 168.0,
     '١٢٠ جم × ٤', 480, 'g', 4, 11, None, [73.3, 63.2, 26.1, 29.0]),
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
