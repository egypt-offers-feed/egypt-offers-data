#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 21 (المشروبات) - 12 cards, 13 rows.

Card 9 (رويال اعشاب) carries TWO badges (٢٠ فلتر / ٥٠ فلتر) -> two rows.
Cards 3 and 4 are cartons whose plaque prints several sizes: one row each,
no sizeValue / packCount / unitPrice (same convention as the lulu / hyper-one
ايلانو carton rows). Card 2's third flavour word was unreadable -> dropped,
the readable words kept (parent rule: never invent).
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p21'
PAGENO = 21
STORE = 'زهران ماركت'
SLUG = 'zahran-market/happy-new-year'
DIR = 'magazines/zahran-market/happy-new-year'
SRC_WEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/happy-new-year'
START, END = '2026-12-24', '2027-01-09'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ - ٩ يناير ٢٠٢٧'
BRANCH = 'الإسكندرية · القاهرة · الدلتا · السكة'
CAT = 'مشروبات'

COLS = [(0.0, 24.6), (25.2, 24.6), (50.4, 24.6), (75.6, 24.4)]
ROWS = [(3.6, 30.0), (33.9, 30.0), (64.2, 30.0)]

# (card, name, price, old, size, sizeValue, sizeUnit, packCount, unitPrice, printedDiscount, sizeNote)
CARDS = [
    (1, 'نسكافية ايس كوفي انواع ٢٢٠ مل', 39.0, 44.0, '٢٢٠ مل', 220, 'ml', None, None, 11, None),
    (2, 'ليبتون ايس تي بالخوخ - أخضر بالليمون والتوت ٣٠ جم', 18.0, 20.0, '٣٠ جم', 30, 'g', None, None, 10, None),
    (3, 'ايلانو مياه ٦٠٠ مل - ١٫٥ لتر كرتونة', 115.0, 127.0, '٦٠٠ مل - ١٫٥ لتر كرتونة', None, '', None, None, 9, 'كرتونة ٢٤ × ٦٠٠ مل أو ١٢ × ١٫٥ لتر'),
    (4, 'ايزيس مياه ٦٠٠ مل كرتونة', 95.0, 115.0, '٦٠٠ مل كرتونة', None, '', None, None, 17, 'العلبة مطبوع عليها ٤٠ عبوة × ٦٠٠ مل'),
    (5, 'ابو عوف مسحوق شوكولاتة ١٠٠ جم', 89.0, 97.0, '١٠٠ جم', 100, 'g', None, None, 8, None),
    (6, 'ابو عوف سحلب بالمكسرات ٢٠٠ جم', 65.0, 72.0, '٢٠٠ جم', 200, 'g', None, None, 10, None),
    (7, 'ابو عوف كاكاو خام ١٠٠ جم', 125.0, 139.0, '١٠٠ جم', 100, 'g', None, None, 10, None),
    (8, 'موسي مشروب شعير انواع ٢٧٠ مل', 22.0, 25.0, '٢٧٠ مل', 270, 'ml', None, None, 12, None),
    (9, 'رويال اعشاب ينسون - نعناع - كركدية ٢٠ فلتر', 27.0, 31.5, '٢٠ فلتر', 20, '', None, None, None, 'المطبوع ٥٪ والسعرين ١٤٫٣٪'),
    (9, 'رويال اعشاب ينسون - نعناع - كركدية ٥٠ فلتر', 59.0, 65.0, '٥٠ فلتر', 50, '', None, None, None, 'المطبوع ٣٪ والسعرين ٩٫٢٪'),
    (10, 'ايزيس اعشاب كركدية - ينسون ٢٠ فلتر', 29.0, 32.5, '٢٠ فلتر', 20, '', None, None, 11, None),
    (11, 'ايزيس كرفس وبقدونس ٢٠ فلتر', 37.0, 42.0, '٢٠ فلتر', 20, '', None, None, 12, None),
    (12, 'نسكويك مشروب شوكولاتة ٢٧٠ جم', 129.0, 143.0, '٢٧٠ جم', 270, 'g', None, None, 10, None),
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
