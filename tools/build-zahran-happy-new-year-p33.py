#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 33 (منتجات ورقية / مناديل سحب) - 5 cards, 5 rows.

Facial-tissue page under the "منتجات ورقية" header: two large cards on top and three
on the bottom. Each card prints a red price, a struck old price and a yellow DISCOUNT %
badge. Multi-pack cards print "N منديل × M قطع"; sizeValue is the total sheet count and
packCount the number of packs, matching the kheir/panda rows.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p33'
PAGENO = 33
STORE = 'زهران ماركت'
SLUG = 'zahran-market/happy-new-year'
DIR = 'magazines/zahran-market/happy-new-year'
SRC_WEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/happy-new-year'
START, END = '2026-12-24', '2027-01-09'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ - ٩ يناير ٢٠٢٧'
BRANCH = 'الإسكندرية · القاهرة · الدلتا · السكة'
CAT = 'مناديل وورقيات'

# (card, name, price, old, size, sizeValue, sizeUnit, packCount, unitPrice, printedDiscount, sizeNote, box)
# box = [x%, y%, w%, h%] measured on the 1650x1650 page.
CARDS = [
    (1, 'فاين مناديل كلافي ٤٨٠ منديل × ٦ قطع', 160.0, 180.0, '٤٨٠ منديل × ٦ قطع', 2880, 'pcs', 6, None, 11, None, [0.5, 12.6, 48.0, 34.2]),
    (2, 'مناديل زينه الترا ٤ طبقات ٤٨٠ منديل × ٦ قطع', 240.0, 297.0, '٤٨٠ منديل × ٦ قطع', 2880, 'pcs', 6, None, 19, None, [49.4, 12.6, 49.8, 34.2]),
    (3, 'فاين مناديل بريستيج ٣ طبقة ٥٠٠ منديل × ٣ قطع', 85.0, 90.0, '٥٠٠ منديل × ٣ قطع', 1500, 'pcs', 3, None, 6, None, [0.5, 53.8, 32.5, 37.6]),
    (4, 'فاين مناديل بريستيج بلس ٤ طبقة ٥٠٠ منديل × ٣ قطع', 95.0, 105.0, '٥٠٠ منديل × ٣ قطع', 1500, 'pcs', 3, None, 10, None, [35.4, 53.8, 29.0, 37.6]),
    (5, 'فاين مناديل كلافي ٤٨٠ منديل × ٣ قطع', 85.0, 99.95, '٤٨٠ منديل × ٣ قطع', 1440, 'pcs', 3, None, 15, None, [65.0, 53.8, 32.5, 37.6]),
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
    if sizeUnit == 'rolls':
        return 'بكرة', 'عدد', round(price / sv, 2)
    return '', '', None


def build():
    out = []
    seq = {}
    for card, name, price, old, size, sv, su, pack, _up, pd, note, bx in CARDS:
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
