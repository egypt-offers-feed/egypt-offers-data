#!/usr/bin/env python3
"""لولو — Monday Fresh (٢٨ ديسمبر ٢٠٢٦ فقط): ٤ صفحات، ١٧ صف.

Layout: green header band with «28 DECEMBER 2026», 2x2 white cards on p01-p03;
p04 carries two wide cards on the top row and three on the bottom row. Every
card prints the old price struck above the red selling price and a red «وفر N%»
badge at its right edge.

Two badges disagree with their own prices by more than 1 point and are left off
the row (printedDiscount null, main's rule 26 Dec 12:34):
  p02-04 رنجة: 179.00 → 159.95 is 10.6%, printed 9%.
  p03-02 بسطرمة: 299.95 → 159.00 is 47.0%, printed 20%.
discountCalc keeps the computed figure for both.
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'monday-fresh-1'
DIR = 'magazines/lulu/' + SLUG
KEY = 'lulu/' + SLUG
URL = 'https://www.wowdeals.me/eg/lulu/catalogs/monday-fresh-1'
DAY = '2026-12-28'
DATE_TEXT = '٢٨ ديسمبر ٢٠٢٦ (Lulu Monday Fresh)'
STORE = 'لولو'

TL = [3.0, 39.0, 47.0, 21.0]
TR = [51.0, 39.0, 47.0, 21.0]
BL = [3.0, 61.0, 47.0, 28.5]
BR = [51.0, 61.0, 47.0, 28.5]
BL3 = [3.0, 62.0, 47.0, 30.0]
BR3 = [51.0, 62.0, 47.0, 30.0]
W1L = [1.5, 33.0, 48.5, 28.5]
W1L3 = [0.6, 33.0, 49.4, 28.5]
W1R = [50.5, 33.0, 47.5, 28.5]
T2A = [2.0, 65.0, 31.0, 27.5]
T2B = [34.0, 65.0, 31.0, 27.5]
T2C = [66.0, 65.0, 32.0, 27.5]

# name, printed, price, old, printed %, page, box, category, size,
# sizeValue, sizeUnit, unitBasis, unitType, packCount
ROWS = [
    ('ريد فيلفيت مافن ٦ قطع', 'Red Velvet Muffins 6s',
     69.95, 85.00, 18, 1, TL, 'مخبوزات', '٦ قطع', 6, 'pcs', 'قطعة', 'عدد', 6),
    ('فطيره صغيره', 'Fathiar Small',
     27.95, 35.00, 20, 1, TR, 'مخبوزات', '', None, None, None, None, None),
    ('مكرونه بشاميل ٢٥٠ جم', 'Pasta With White Sauce 250gm',
     32.00, 38.00, 16, 1, BL, 'مأكولات طازجة', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None),
    ('شيش طاووق مشوي ٢٥٠ جم', 'Grilled Sheesh Tawook 250gm',
     95.00, 129.95, 27, 1, BR, 'مأكولات طازجة', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None),

    ('مفروم لحم هندي مجمد ك', 'Indian Frozen Buffalo Mince 1kg',
     279.95, 320.00, 13, 2, TL, 'لحوم ودواجن وأسماك', '١ كجم', 1000, 'g', 'كجم', 'وزن', None),
    ('مكعبات سن هندي مجمد ك', 'Indian Buffalo Chuck Cubes 1kg',
     285.00, 339.95, 16, 2, TR, 'لحوم ودواجن وأسماك', '١ كجم', 1000, 'g', 'كجم', 'وزن', None),
    ('سي فود مجمد', 'Frozen Sea Food Mix 1kg',
     89.95, 125.00, 28, 2, BL, 'أسماك', '١ كجم', 1000, 'g', 'كجم', 'وزن', None),
    ('رنجة مدخنة ك', 'Smoked Herring Fish 1kg',
     159.95, 179.00, None, 2, BR, 'أسماك', '١ كجم', 1000, 'g', 'كجم', 'وزن', None),

    ('جبنة ريكفورد دانماركي ٢٥٠ جرام', 'Danish Blue Cheese 250gm',
     139.95, 173.75, 19, 3, W1L3, 'ألبان وأجبان', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None),
    ('بسطرمة بلدي بقري ٢٥٠ جم محل', 'Local Beef Basturma Block 250 gm',
     159.00, 299.95, None, 3, TR, 'لحوم باردة', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None),
    ('بطاطس تحمير اكيلو', 'Potato for frying 1kg',
     22.95, 29.95, 23, 3, BL3, 'خضار وفاكهة', '١ كجم', 1000, 'g', 'كجم', 'وزن', None),
    ('كابوتشا بالقطعه', 'Iceberg Lettuce Pc',
     9.95, 15.00, 34, 3, BR3, 'خضار وفاكهة', '١ قطعة', 1, 'pcs', 'قطعة', 'عدد', None),

    ('برتقال بسرۃ اكيلو', 'Orange Navel Egypt 1kg',
     18.95, 24.95, 24, 4, W1L, 'خضار وفاكهة', '١ كجم', 1000, 'g', 'كجم', 'وزن', None),
    ('يوسفي ميراف اكيلو', 'Mandarin Egypt 1kg',
     18.95, 24.95, 24, 4, W1R, 'خضار وفاكهة', '١ كجم', 1000, 'g', 'كجم', 'وزن', None),
    ('كابيرو ثري فراوله ٧٥٠ جرام', 'Cairo 3A Strawberry 750gm',
     44.95, 55.95, 20, 4, T2A, 'خضار وفاكهة', '٧٥٠ جم', 750, 'g', 'كجم', 'وزن', None),
    ('تمر القصيم اكيلو', 'Qaseem Dates 1 kg',
     149.95, 190.00, 21, 4, T2B, 'بقالة', '١ كجم', 1000, 'g', 'كجم', 'وزن', None),
    ('بلح مجدول اكيلو', 'Dates Medjool 1kg',
     219.95, 275.00, 20, 4, T2C, 'بقالة', '١ كجم', 1000, 'g', 'كجم', 'وزن', None),
]


def build():
    out = []
    seen = {}
    for (name, printed, price, old, badge, page, box, cat, size,
         sval, sunit, basis, utype, pack) in ROWS:
        seen[page] = seen.get(page, 0) + 1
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
        row['srcBox'] = list(box)
        row['pageNo'] = page
        row['srcWeb'] = URL
        row['id'] = 'lulu-mf28-p%02d-%02d' % (page, seen[page])
        row['flyer'] = 'lulu-' + SLUG
        row['namePrinted'] = printed
        row['printedDiscount'] = badge
        row['packCount'] = pack
        row['sizeValue'] = sval
        row['sizeUnit'] = sunit
        row['unitBasis'] = basis
        row['unitType'] = utype
        row['unitPrice'] = (round(price / sval * (1000.0 if sunit in ('g', 'ml') else 1.0), 2)
                            if sval else None)
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('lulu-mf28-')]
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
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '|', r['size'], '| unit', r['unitPrice'], '| disc', r['printedDiscount'], r['discountCalc'])
        print('rows %d' % len(rows), file=sys.stderr)
