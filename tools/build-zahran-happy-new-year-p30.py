#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 30 (منظفات) - 17 cards, 17 rows.

Pledge / Raid / Glade page on a dark wood background: a 4x4 grid of tiles plus
a Pledge Shine & Clean hero bottle at the top right with its own 70.00 tag.
All prices print in Latin digits with a struck old price and no percentage
badge, so printedDiscount is None. The red "20%" mark near the Raid crawling
insect tile contradicts its 105/210 prices and is not used.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p30'
PAGENO = 30
STORE = 'زهران ماركت'
SLUG = 'zahran-market/happy-new-year'
DIR = 'magazines/zahran-market/happy-new-year'
SRC_WEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/happy-new-year'
START, END = '2026-12-24', '2027-01-09'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ - ٩ يناير ٢٠٢٧'
BRANCH = 'الإسكندرية · القاهرة · الدلتا · السكة'
CAT = 'منظفات'

# (card, name, price, old, size, sizeValue, sizeUnit, packCount, unitPrice, printedDiscount, sizeNote, box)
# box = [x%, y%, w%, h%] measured on the 1650x1650 page.
CARDS = [
    (1, 'جليد سبراي ٣٠٠ مل', 70.0, 94.0, '٣٠٠ مل', 300, 'ml', None, None, None, None, [13.0, 45.0, 15.0, 14.0]),
    (2, 'جليد مركز ٤٨٠ مل', 43.0, 49.0, '٤٨٠ مل', 480, 'ml', None, None, None, None, [32.6, 45.0, 15.0, 14.0]),
    (3, 'جليد مالتي سبراي ٤١٠ مل', 60.0, 72.0, '٤١٠ مل', 410, 'ml', None, None, None, None, [50.4, 45.0, 14.9, 14.0]),
    (4, 'ريد سوبر ميد للحشرات الطائرة ٢٩٠ مل', 59.0, 72.0, '٢٩٠ مل', 290, 'ml', None, None, None, None, [68.5, 45.0, 14.5, 14.0]),
    (5, 'ريد اكوا للحشرات الطائرة ٣٠٠ مل', 85.0, 99.0, '٣٠٠ مل', 300, 'ml', None, None, None, None, [13.0, 58.2, 15.0, 14.0]),
    (6, 'ريد اكوا للحشرات الطائرة ٤٠٠ مل', 105.0, 121.0, '٤٠٠ مل', 400, 'ml', None, None, None, None, [32.6, 58.2, 15.0, 14.0]),
    (7, 'ريد للحشرات الزاحفة ٣٠٠ مل', 105.0, 110.0, '٣٠٠ مل', 300, 'ml', None, None, None, None, [50.4, 58.2, 14.9, 14.0]),
    (8, 'ريد غيار ٢ قطعة', 111.0, 122.0, '٢ قطعة', None, None, 2, None, None, None, [68.5, 58.2, 14.5, 14.0]),
    (9, 'ريد اقراص', 96.0, 107.0, None, None, None, None, None, None, None, [13.0, 71.3, 15.0, 14.0]),
    (10, 'ويندكس ملمع زجاج رشاش ٥٠٠ مل', 72.0, 83.0, '٥٠٠ مل', 500, 'ml', None, None, None, None, [32.6, 71.3, 15.0, 14.0]),
    (11, 'ويندكس ملمع زجاج غيار ٥٠٠ مل', 60.0, 67.0, '٥٠٠ مل', 500, 'ml', None, None, None, None, [50.4, 71.3, 14.9, 14.0]),
    (12, 'بليدج ملمع اسطح خشبية ٥٠٠ مل', 232.0, 245.0, '٥٠٠ مل', 500, 'ml', None, None, None, None, [68.5, 71.3, 14.5, 14.0]),
    (13, 'بليدج ملمع موبيليا ٤٠٠ مل', 75.0, 96.0, '٤٠٠ مل', 400, 'ml', None, None, None, None, [13.0, 84.1, 15.0, 12.5]),
    (14, 'بليدج ملمع موبيليا ٣٠٠ مل', 75.0, 85.0, '٣٠٠ مل', 300, 'ml', None, None, None, None, [32.6, 84.1, 15.0, 12.5]),
    (15, 'اوف سبراي ١٨٠ مل', 196.0, 222.0, '١٨٠ مل', 180, 'ml', None, None, None, None, [50.4, 84.1, 14.9, 12.5]),
    (16, 'بطة منظف تواليت سائل ٥٠٠ مل', 116.0, 122.0, '٥٠٠ مل', 500, 'ml', None, None, None, None, [68.5, 84.1, 14.5, 12.5]),
    (17, 'بليدج شاين اند كلين سبراي - ينعم وينظف', 70.0, 79.0, None, None, None, None, None, None, None, [67.2, 14.8, 17.0, 27.6]),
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
    return '', '', None


def build():
    out = []
    seq = {}
    for card, name, price, old, size, sv, su, pack, _up, pd, note, bx in CARDS:
        seq[card] = seq.get(card, 0) + 1
        idx = ('%02d' % card) if seq[card] == 1 else ('%02d%s' % (card, chr(96 + seq[card])))
        ub, ut, up = unit_bits(su, sv, price)
        calc = round((old - price) * 100.0 / old, 1) if old else None
        if pd is not None and calc is not None and abs(pd - calc) > 2:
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
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], r['sizeValue'], r['unitPrice'], '| pd', r['printedDiscount'], 'calc', r['discountCalc'], '| box', r['srcBox'])
