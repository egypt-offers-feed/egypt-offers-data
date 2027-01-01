#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كارفور — عروض عيد ميلاد كارفور ٢٤ سنة / Weekend Offers أزياء (١→٣ يناير ٢٠٢٧): ٩ صفحات.

Layout: خلفية زرقا، شيب أبيض فوق شمال فيه عدد القطع (1 Pc / 3 Pcs / 6 Pairs)،
شارة «N% Discount» حمرا فوق يمين، صورة المنتج في النص، وتحت السعر القديم
مشطوب في مستطيل أحمر فوق سعر البيع في مستطيل أصفر، والاسم العربي + الإنجليزي يمين السعر.
"""
import json, os, sys, importlib.util
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('nk', os.path.join(HERE, 'tools', 'normalize-keys.py'))
nk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nk)

SLUG = 'anniversary-weekend-fashion-offers'
DIR = 'magazines/carrefour/' + SLUG
URL = 'https://www.wowdeals.me/eg/carrefour/catalogs/anniversary-weekend-fashion-offers'
START = '2027-01-01'
END = '2027-01-03'
DATE_TEXT = 'من ١ إلى ٣ يناير ٢٠٢٧ أو حتى نفاد الكمية (عروض عيد ميلاد كارفور ٢٤ سنة)'
STORE = 'كارفور'
CLOTHES = 'ملابس'

# كارت واحد لكل صفحة: الشيب + الصورة + السعر + الاسم
BOX = [3.0, 19.0, 94.0, 72.0]

# (name, namePrinted, price, old, badge, page, box, cat, pack, sizeNote)
ROWS = [
    ('بالطو رجالي', 'بالطو رجالي / Men Coat', 999.00, 1999.00, 50, 2, BOX, CLOTHES, 1, None),
    ('جاكيت رجالي', 'جاكيت رجالي / Men Jacket', 999.00, 1999.00, 50, 3, BOX, CLOTHES, 1, None),
    ('بوكسر رجالي', 'بوكسر رجالي / Men Boxer', 54.95, 99.95, 45, 4, BOX, CLOTHES, 1, None),
    ('بوكسر رجالي ٣ قطع', 'بوكسر رجالي ٣ قطع / Men Boxer 3 pcs', 229.00, 299.00, 23, 5, BOX, CLOTHES, 3,
     'الطباعة: 3 Pcs — الباك ٣ قطع، مفيش سعر وحدة لأن القطعة مفردة مش وزن'),
    ('شراب رجالي باك ٦', 'شراب رجالي باك ٦ / Men Socks 6 Pack', 99.95, 399.00, 74, 6, BOX, CLOTHES, 6,
     'الطباعة: 6 Pairs — الباك ٦ أزواج، مفيش سعر وحدة'),
    ('بنطلون بيجامة رجالي', 'بنطلون بيجامة رجالي / Men Pajama Pant', 299.00, 699.00, 57, 7, BOX, CLOTHES, 1, None),
    ('روب رجالي', 'روب رجالي / Men ROBE', 299.00, 899.00, 66, 8, BOX, CLOTHES, 1, None),
    ('بلوفر رجالي', 'بلوفر رجالي / Men Pullover', 299.00, 499.00, 40, 9, BOX, CLOTHES, 1, None),
]


def build():
    out = []
    seen = {}
    for (name, printed, price, old, badge, page, box, cat, pack, sizenote) in ROWS:
        seen[page] = seen.get(page, 0) + 1
        row = OrderedDict()
        row['store'] = STORE
        row['name'] = name
        row['price'] = price
        row['oldPrice'] = old
        row['startDate'] = START
        row['endDate'] = END
        row['dateText'] = DATE_TEXT
        row['endType'] = 'date'
        row['category'] = cat
        row['image'] = ''
        row['size'] = ''
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (DIR, page)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = list(box)
        row['pageNo'] = page
        row['srcWeb'] = URL
        row['id'] = 'carrefour-awfashion-p%02d-%02d' % (page, seen[page])
        row['flyer'] = 'carrefour-' + SLUG
        row['namePrinted'] = printed
        row['printedDiscount'] = badge
        row['packCount'] = pack
        row['sizeValue'] = None
        row['sizeUnit'] = None
        row['unitBasis'] = None
        row['unitType'] = None
        row['unitPrice'] = None
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        if sizenote:
            row['sizeNote'] = sizenote
        row['availabilityNote'] = 'حتى نفاد الكمية'
        row['productKey'] = nk.key_for(row)
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('carrefour-awfashion-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '|', r['printedDiscount'], r['discountCalc'])
        print('rows %d' % len(rows), file=sys.stderr)
