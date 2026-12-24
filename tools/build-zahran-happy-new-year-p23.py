#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 23 (الحلويات والتسالي) - 12 cards, 13 rows.

Card 9 (رويال اعشاب) carries TWO badges (٢٠ فلتر / ٥٠ فلتر) -> two rows.
Cards 3 and 4 are cartons whose plaque prints several sizes: one row each,
no sizeValue / packCount / unitPrice (same convention as the lulu / hyper-one
ايلانو carton rows). Card 2's third flavour word was unreadable -> dropped,
the readable words kept (parent rule: never invent).
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p23'
PAGENO = 23
STORE = 'زهران ماركت'
SLUG = 'zahran-market/happy-new-year'
DIR = 'magazines/zahran-market/happy-new-year'
SRC_WEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/happy-new-year'
START, END = '2026-12-24', '2027-01-09'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ - ٩ يناير ٢٠٢٧'
BRANCH = 'الإسكندرية · القاهرة · الدلتا · السكة'
CAT = 'سكر وحلويات'

COLS = [(0.0, 24.7), (25.1, 24.7), (50.2, 24.7), (75.3, 24.6)]
ROWS = [(3.0, 34.6), (37.6, 33.9), (71.5, 26.5)]

# (card, name, price, old, size, sizeValue, sizeUnit, packCount, unitPrice, printedDiscount, sizeNote)
CARDS = [
    (1, 'كادبوري شوكولاتة ١٠٥ جم - STICKY TOFFEE / NUTTY CREAM', 110.0, 130.0, '١٠٥ جم', 105, 'g', None, None, 15, 'البارات على الكارت ١٠٢ و ١٠٥ جم'),
    (2, 'كادبوري شوكولاتة ميني ٦٥٥ جم - STICKY TOFFEE / NUTTY CREAM', 242.0, 275.0, '٦٥٥ جم', 655, 'g', None, None, 12, '١٣ ميني'),
    (3, 'كادبوري شوكولاتة - لوز - بندق ١٦٠ جم', 148.75, 175.0, '١٦٠ جم', 160, 'g', None, None, 15, None),
    (4, 'كادبوري شوكولاتة ميني - بندق - بالي - اوريو - فليك ١٥٦ جم', 168.75, 225.0, '١٥٦ جم', 156, 'g', None, None, 25, None),
    (5, 'ماندولين ويفر مغطي بالشوكولاتة ٣٣ جم', 8.75, 10.0, '٣٣ جم', 33, 'g', None, None, 13, None),
    (6, 'كادبوري شوكو رولز محشو كريمة ٢٢ جم', 8.75, 10.0, '٢٢ جم', 22, 'g', None, None, 13, None),
    (7, 'اوريو بسكويت كريمة - محشو شوكولاتة ٨٠٨ جم', 13.0, 15.0, '٨٠٨ جم', 808, 'g', 10, None, 13, '٢+٨ (٢ مجانًا)'),
    (8, 'كادبوري بسكويت فينجرز شوكولاتة - كراميل ١٤١ جم', 90.0, 100.0, '١٤١ جم', 141, 'g', None, None, 10, None),
    (9, 'رولا شوكولاتة دارك - حليب ٨٠ جم', 41.5, 51.5, '٨٠ جم', 80, 'g', None, None, 19, None),
    (10, 'رولا شوكولاتة بندق - لوز ٨٠ جم', 55.0, 68.75, '٨٠ جم', 80, 'g', None, None, 20, None),
    (11, 'كادبوري شوكولاتة مينتشرز ٢٠٠ جم', 300.0, 350.0, '٢٠٠ جم', 200, 'g', None, None, 15, None),
    (11, 'كادبوري شوكولاتة مينتشرز ٤٠٠ جم', 500.0, 600.0, '٤٠٠ جم', 400, 'g', None, None, 15, None),
    (12, 'كادبوري شوكولاتة سليكشن', 622.5, 750.0, 'سليكشن', None, '', None, None, 17, 'الحجم المطبوع غير مقروء بوضوح (١٠٠ أو ١٠٠٠ جم)'),
]


def pkey(name, size):
    return (name.replace(' ', '') + '|' + size.replace(' ', ''))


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
    for card, name, price, old, size, sv, su, pack, _up, pd, note in CARDS:
        seq[card] = seq.get(card, 0) + 1
        idx = ('%02d' % card) if seq[card] == 1 else ('%02db' % card)
        c = (card - 1) % 4
        r = (card - 1) // 4
        bx = [COLS[c][0], ROWS[r][0], COLS[c][1], ROWS[r][1]]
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
            'flyerFile': '%s/%s.jpg' % (DIR, PAGE), 'srcBox': bx, 'srcWeb': SRC_WEB,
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
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('CLASH', clash); sys.exit(1)
        data.extend(rows)
        try:
            import fix_printed_discount
            ch = fix_printed_discount.normalize(data)
            if ch:
                print('printedDiscount dropped:', ch)
        except Exception as e:
            print('normalizer skipped:', e)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], r['sizeValue'], r['unitPrice'], '| pd', r['printedDiscount'], 'calc', r['discountCalc'], '| box', r['srcBox'])
