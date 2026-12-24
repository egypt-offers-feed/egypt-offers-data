#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 29 (منظفات) - 5 cards, 5 rows.

Maxell Magic brand page: the top half is a photo ad with no price cards, so the
5 price blocks sit in the lower third (2 + 3). Prices print as Latin "200.00"
with a struck old price and no percentage badge, so printedDiscount is None.
Card 4 prints "1100كجم" - 1100 kg is impossible for a dishwasher powder bottle,
so the number is kept and read as grams.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p29'
PAGENO = 29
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
    (1, 'فيبا صابون سائل ٤ كجم (تفاح - لافندر)', 200.0, 222.0, '٤ كجم', 4, 'kg', None, None, None, None, [21.2, 50.3, 26.7, 24.2]),
    (2, 'فيبا سائل تركيز اقوى ٦٠٠ مل ٤ روائح خاصة', 67.0, 77.0, '٦٠٠ مل', 600, 'ml', None, None, None, None, [50.9, 50.3, 33.9, 24.2]),
    (3, 'فلفيتا جل مركز اوتوماتيك ٣ كجم ٤ انواع', 312.0, 325.0, '٣ كجم', 3, 'kg', None, None, None, None, [5.5, 77.0, 26.1, 19.4]),
    (4, 'فيبا دش مسحوق لغسالات الاطباق ١١٠٠ جم', 245.0, 260.0, '١١٠٠ جم', 1100, 'g', None, None, None, None, [36.4, 77.0, 26.1, 19.4]),
    (5, 'ديفا هاند ووش الترا جارد - ناتشر ٥٠٠ مل', 64.0, 70.0, '٥٠٠ مل', 500, 'ml', None, None, None, None, [63.0, 77.0, 37.0, 19.4]),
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
