#!/usr/bin/env python3
"""zahran-market / happy-new-year, page 27 (منظفات) - 7 cards, 7 rows.

Comfort / Vanish / Clorox / Frida / Fairy / Sparx / Pril.
The yellow "25% OFF" band on the Vanish bottles and the "4 KG" mark on the Pril
gallon are product claims, not this page's discount or an extra size, so they
add no rows. Vanish "ثنائي" = two 900 ml bottles (packCount 2).
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = 'p27'
PAGENO = 27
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
    (1, 'كمفورت منعم ملابس لافندر - روز - ازرق ١ لتر', 99.0, 106.0, '١ لتر', 1, 'l', None, None, 7, None, [0.0, 13.2, 29.8, 20.9]),
    (2, 'فانيش مزيل بقع سائل وردي ٩٠٠ مل ثنائي', 691.0, 738.0, '٩٠٠ مل × ٢', 1800, 'ml', 2, None, 6, None, [35.6, 7.9, 29.2, 25.8]),
    (3, 'كلوروكس ابيض ٩٥٠ مل + متعدد الاستخدامات بخاخ ٥٠٠ مل', 127.0, 137.0, '٩٥٠ مل + ٥٠٠ مل', 1450, 'ml', None, None, 7, None, [71.0, 12.2, 29.0, 21.5]),
    (4, 'فريدا فابريك منعم للملابس برائحة الانتعاش - نسيم الربيع - جاردينيا ٢ لتر', 125.0, 144.0, '٢ لتر', 2, 'l', None, None, 13, None, [0.0, 36.8, 29.8, 25.5]),
    (5, 'فيري كبسولات غسالات بلاتيني اطباق ٦٠ قطعة', 400.0, 431.0, '٦٠ قطعة', None, None, 60, None, 7, None, [0.0, 66.1, 29.8, 25.0]),
    (6, 'اسبيروكس سباركس كبسولات دايموند بلس ٦٠ كبسولة', 516.0, 697.0, '٦٠ كبسولة', None, None, 60, None, 26, None, [35.6, 45.2, 29.2, 45.8]),
    (7, 'بريل صابون سائل ليمون ٤ لتر', 195.0, 252.0, '٤ لتر', 4, 'l', None, None, 23, None, [71.0, 40.2, 29.0, 50.8]),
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
