#!/usr/bin/env python3
"""كازيون — One Day Offers (٢٨ ديسمبر ٢٠٢٦ فقط): ٤ صفحات، منتج واحد لكل صفحة.

Layout: every page is the same single-card panel — orange left column with the
price badge, product shot right, Arabic caption under the badge, footer strip
«العرض ساري يوم الإثنين ٢٨ ديسمبر فقط».

p03 (أوكسي) prints «-13%» but 519.95 → 439.95 is 15.4% and «وفرت 80.00» matches
the two prices, so the printed percentage is a print error: printedDiscount is
left empty (main's rule, 26 Dec 12:34), printedSavings 80.00 is kept.
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'one-day-offers'
DIR = 'magazines/kazyon/' + SLUG
KEY = 'kazyon/' + SLUG
URL = 'https://www.wowdeals.me/eg/kazyon/catalogs/one-day-offers'
DAY = '2026-12-28'
DATE_TEXT = 'عرض يوم واحد — الإثنين ٢٨ ديسمبر ٢٠٢٦'
STORE = 'كازيون'
BOX = [4.0, 26.0, 74.0, 62.0]

# name, printed, price, old, printed %, savings, page, category, size,
# sizeValue, sizeUnit, unitBasis, unitType
ROWS = [
    ('أريا لبن كامل الدسم ١ لتر', 'Aria Full Fat Milk 1 L',
     45.95, 52.95, 13, 7.00, 1, 'ألبان وأجبان', '١ لتر', 1000, 'ml', 'لتر', 'حجم'),
    ('تمري بانيه ١ ك', 'TEMRY Chicken Pane 1 kg',
     219.95, 289.95, 24, 70.00, 2, 'مجمدات', '١ كجم', 1000, 'g', 'كجم', 'وزن'),
    ('أوكسي مسحوق أوتوماتيك أنواع مختلفة ٨ ك', 'OXI Automatic Powder Assorted 8 kg',
     439.95, 519.95, None, 80.00, 3, 'منظفات', '٨ كجم', 8000, 'g', 'كجم', 'وزن'),
    ('تايد جل أنواع مختلفة ٢٫٣٥ لتر', 'Tide Gel Assorted 2.35 L',
     174.95, 204.50, 14, 29.55, 4, 'منظفات', '٢٫٣٥ لتر', 2350, 'ml', 'لتر', 'حجم'),
]


def build():
    out = []
    for (name, printed, price, old, badge, savings, page, cat, size,
         sval, sunit, basis, utype) in ROWS:
        row = OrderedDict()
        row['store'] = STORE
        row['name'] = name
        row['price'] = price
        row['oldPrice'] = old
        row['startDate'] = DAY
        row['endDate'] = DAY
        row['dateText'] = DATE_TEXT
        row['endType'] = 'date'
        row['category'] = cat
        row['image'] = ''
        row['size'] = size
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (DIR, page)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = list(BOX)
        row['pageNo'] = page
        row['srcWeb'] = URL
        row['id'] = 'kazyon-odo-p%02d-01' % page
        row['flyer'] = 'kazyon-' + SLUG
        row['namePrinted'] = printed
        row['printedDiscount'] = badge
        row['printedSavings'] = savings
        row['sizeValue'] = sval
        row['sizeUnit'] = sunit
        row['unitBasis'] = basis
        row['unitType'] = utype
        row['unitPrice'] = round(price / sval * (1000.0 if sunit in ('g', 'ml') else 1.0), 2)
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('kazyon-odo-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        idx_path = os.path.join(HERE, 'magazines/index.json')
        with open(idx_path, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=OrderedDict)
        idx[KEY] = OrderedDict([
            ('dir', DIR), ('pages', 4), ('start', DAY), ('end', DAY),
            ('srcWeb', URL), ('store', STORE),
        ])
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '|', r['size'], '| unit', r['unitPrice'])
        print('rows %d' % len(rows), file=sys.stderr)
