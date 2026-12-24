#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 28 (منظفات) - 9 cards, 9 rows.

Fairy / Frida / Ditol / Tonkita / Sparx / General, 3x3 grid.
Card 1 prints a second size after "٤ لتر" that is not readable, so only the
readable ٤ لتر is kept. Card 2 prints "خصم ٢٥٪" on its pack art only; that is not the page badge and it
contradicts 105/133 (21%), so neither the name nor sizeNote carries it (main, 24 Dec 08:33).
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p28'
PAGENO = 28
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
    (1, 'فيري صابون سائل الترا ليمون ٤ لتر', 280.0, 336.0, '٤ لتر', 4, 'l', None, None, 17, None, [0.0, 2.4, 33.0, 31.7]),
    (2, 'فيري صابون سائل الترا ليمون ٤٢٠ جم', 105.0, 133.0, '٤٢٠ جم', 420, 'g', None, None, 21, None, [33.0, 2.4, 32.8, 31.7]),
    (3, 'فريدا مزيل دهون ومعقم بالبرتقال ٥٠٠ مل', 69.0, 80.0, '٥٠٠ مل', 500, 'ml', None, None, 14, None, [65.8, 8.0, 34.2, 26.1]),
    (4, 'فريدا هوم منظف و معطر انواع ٨٤٠ مل', 57.0, 66.0, '٨٤٠ مل', 840, 'ml', None, None, 14, None, [0.0, 37.3, 33.0, 25.1]),
    (5, 'فريدا دش منظف الصحون انواع ١٠٠٠ مل', 50.0, 67.0, '١٠٠٠ مل', 1000, 'ml', None, None, 25, None, [33.0, 37.3, 32.8, 25.1]),
    (6, 'ديتول مطهر ٤٧٥ مل', 375.0, 404.0, '٤٧٥ مل', 475, 'ml', None, None, 7, None, [65.8, 37.3, 34.2, 25.1]),
    (7, 'جوانتي توكيتا صغير - وسط - كبير', 99.0, 114.0, None, None, None, None, None, 13, None, [0.0, 64.7, 33.0, 26.4]),
    (8, 'اسبيروكس ماجيك بلو متعدد للحمامات ١ لتر', 123.0, 204.0, '١ لتر', 1, 'l', None, None, 40, None, [33.0, 64.7, 32.8, 26.4]),
    (9, 'جينرال منظف ارضيات ٣ × ٧٣٠ مل', 127.0, 142.0, '٣ × ٧٣٠ مل', 730, 'ml', 3, None, 11, None, [65.8, 64.7, 34.2, 26.4]),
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
