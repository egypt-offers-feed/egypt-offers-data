#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 32 (منتجات ورقية / ورق تواليت) - 9 cards, 9 rows.

Toilet-paper / kitchen-towel page under the "منتجات ورقية" header: a 3x3 grid of
White / Fine / Zeina rolls. Each card prints a red price, a struck old price and a
yellow DISCOUNT % badge. Pack art often prints "5+1 rolls free"; where the card label
prints the free roll separately the paid count goes in size and the gift in sizeNote.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p32'
PAGENO = 32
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
    (1, 'وايت مناديل ميجا رول ٢٥٠ شيت ٦٠ جم', 75.0, 124.0, 'ميجا رول ٢٥٠ شيت ٦٠ جم', None, None, None, None, 40, None, [0.2, 11.6, 34.2, 22.5]),
    (2, 'فاين فوط مطبخ سوبر تاول برو ٥+١ رول', 118.0, 126.0, '٥ رول', 5, 'pcs', 6, None, 6, '+١ رول مجانا', [33.6, 11.6, 32.8, 22.5]),
    (3, 'فاين فوط مطبخ تاتش ٦ رول', 70.0, 91.0, '٦ رول', 6, 'pcs', None, None, 23, None, [66.2, 11.6, 33.6, 22.5]),
    (4, 'زينة فوط مطبخ الترا ٤ طبقة ٤ رول', 125.0, 160.0, '٤ رول', 4, 'pcs', None, None, 22, None, [0.2, 37.2, 34.2, 25.8]),
    (5, 'زينة فوط مطبخ تريو ٦ رول', 155.0, 186.0, '٦ رول', 6, 'pcs', None, None, 17, None, [33.6, 37.2, 32.8, 25.8]),
    (6, 'فاين ورق تواليت سمارت - ديلوكس ٣ طبقة ١٢ بكرة', 115.0, 148.0, '١٢ بكرة', 12, 'pcs', None, None, 22, None, [66.2, 37.2, 33.6, 25.8]),
    (7, 'زينة مناديل تواليت - تريو مضغوط ٣ طبقات ٤ رول', 70.0, 92.0, '٤ رول', 4, 'pcs', None, None, 24, None, [0.2, 67.4, 34.2, 24.2]),
    (8, 'وايت ورق تواليت ماجيك ٦ رول', 68.0, 93.0, '٦ رول', 6, 'pcs', None, None, 27, None, [33.6, 67.4, 32.8, 24.2]),
    (9, 'فاين سمارت ورق تواليت جامبو ٦ بكرة', 65.0, 75.0, '٦ بكرة', 6, 'pcs', None, None, 13, None, [66.2, 67.4, 33.6, 24.2]),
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
    if sizeUnit == 'pcs':
        return 'قطعة', 'قطعة', round(price / sv, 2)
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
