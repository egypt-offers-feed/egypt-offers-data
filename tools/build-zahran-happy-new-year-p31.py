#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 31 (منتجات ورقية / حفاضات وفوط) - 9 cards, 9 rows.

Paper-products page: a 3x3 grid of Pampers / Fine Baby diaper cards and Always /
Cinderella sanitary-pad cards. Every card prints a red price, a struck old price and
a yellow DISCOUNT % badge. Multi-variant cards (three pack sizes on one card) keep
their printed ranges in size and carry sizeValue None so no unit price is invented.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p31'
PAGENO = 31
STORE = 'زهران ماركت'
SLUG = 'zahran-market/happy-new-year'
DIR = 'magazines/zahran-market/happy-new-year'
SRC_WEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/happy-new-year'
START, END = '2026-12-24', '2027-01-09'
DATETEXT = '٢٤ ديسمبر ٢٠٢٦ - ٩ يناير ٢٠٢٧'
BRANCH = 'الإسكندرية · القاهرة · الدلتا · السكة'
CAT = 'حاجات الأطفال'
CATS = {7: 'العناية الشخصية', 8: 'العناية الشخصية', 9: 'العناية الشخصية'}

# (card, name, price, old, size, sizeValue, sizeUnit, packCount, unitPrice, printedDiscount, sizeNote, box)
# box = [x%, y%, w%, h%] measured on the 1650x1650 page.
CARDS = [
    (1, 'بامبرز حفاضات اطفال بانتس مقاس ٦ - ٤٨ حفاضة', 375.0, 415.0, '٤٨ حفاضة', 48, 'pcs', None, None, 10, None, [1.0, 2.4, 33.0, 32.0]),
    (2, 'بامبرز حفاضات اطفال بانتس مقاس ٣/٤/٥ - ٥٨ حفاضة', 380.0, 420.0, '٥٨ حفاضة', 58, 'pcs', None, None, 10, None, [35.0, 2.4, 30.3, 32.0]),
    (3, 'بامبرز عناية مميزة اكسترا كير مقاس ٣-٤ / ٥٨-٦٢ حفاضة', 425.0, 489.0, 'مقاس ٣-٤ / ٥٨-٦٢ حفاضة', None, None, None, None, 13, None, [66.2, 8.0, 33.0, 26.0]),
    (4, 'فاين بيبي حفاضات حماية مزدوجة صغير ٨٤ - وسط ٨٠ - كبير ٨٠ حفاضة', 480.0, 552.0, 'صغير ٨٤ - وسط ٨٠ - كبير ٨٠ حفاضة', None, None, None, None, 13, None, [1.0, 37.1, 33.0, 27.0]),
    (5, 'فاين بيبي حفاضات حماية مزدوجة مزدوجة ماكسى ٥٨ حفاضة', 445.0, 505.0, '٥٨ حفاضة', 58, 'pcs', None, None, 12, None, [35.0, 37.1, 30.3, 27.0]),
    (6, 'فاين بيبي حفاضات حماية مزدوجة مزدوجة وسط - كبير ٥٨ حفاضة', 383.0, 434.0, '٥٨ حفاضة', 58, 'pcs', None, None, 12, None, [66.2, 37.1, 33.0, 27.0]),
    (7, 'الويز نعومة الريش لايت جامبو طويل ٢٨ فوطة', 68.0, 89.0, '٢٨ فوطة', 28, 'pcs', None, None, 24, None, [1.0, 65.9, 33.0, 26.2]),
    (8, 'الويز نعومة الريش لايت دبل طويل - طويل جدا ١٦-٤٠ فوطة', 40.0, 53.0, 'طويل - طويل جدا ١٦-٤٠ فوطة', None, None, None, None, 25, None, [35.0, 65.9, 30.3, 26.2]),
    (9, 'سندريلا فوط صحية ماكس سميكة طويلة ٩ قطع', 24.0, 27.0, '٩ قطع', 9, 'pcs', None, None, 11, None, [66.2, 65.9, 33.0, 26.2]),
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
            'endType': 'until_stock', 'category': CATS.get(card, CAT), 'image': '',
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
