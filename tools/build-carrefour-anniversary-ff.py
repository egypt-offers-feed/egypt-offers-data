#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كارفور — عروض عيد ميلاد كارفور ٢٤ سنة / Fresh Food (١→٣ يناير ٢٠٢٧): ١٠ صفحات.

Layout: صفحات زرقاء على خلفية خضرا. كل كارت فيه شيب مقاس أبيض فوق شمال،
شارة «N% Discount» حمرا فوق يمين، صورة المنتج، وتحت السعر القديم مشطوب في
مستطيل أحمر فوق سعر البيع في مستطيل أصفر، والاسم العربي + الإنجليزي يمين السعر.
"""
import json, os, sys, importlib.util
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('nk', os.path.join(HERE, 'tools', 'normalize-keys.py'))
nk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nk)

SLUG = 'anniversary-fresh-food-offers'
DIR = 'magazines/carrefour/' + SLUG
KEY = 'carrefour/' + SLUG
URL = 'https://www.wowdeals.me/eg/carrefour/catalogs/anniversary-fresh-food-offers'
START = '2027-01-01'
END = '2027-01-03'
DATE_TEXT = 'من ١ إلى ٣ يناير ٢٠٢٧ أو حتى نفاد الكمية (عروض عيد ميلاد كارفور ٢٤ سنة)'
STORE = 'كارفور'

MEAT = 'لحوم ودواجن وأسماك'
FISH = 'أسماك'
PROD = 'خضار وفاكهة'
DAIRY = 'ألبان وأجبان'
BAKERY = 'مخبوزات'
FROZEN = 'مجمدات'
GROCERY = 'بقالة'
DELI = 'لحوم باردة'

# ---- ص١ (الغلاف): ٤ كروت في الشريط الأزرق تحت
P01 = [[5.0, 48.2, 43.8, 18.0], [51.6, 48.2, 43.8, 18.0],
       [5.0, 67.5, 43.8, 21.6], [51.6, 67.5, 43.8, 21.6]]


def grid3(ys, hs, x=(2.0, 33.5, 65.0), w=(30.5, 31.0, 33.0)):
    out = []
    for y, h in zip(ys, hs):
        for i in range(3):
            out.append([x[i], y, w[i], h])
    return out


# ---- ص٢: أسماك وجمبري، ٣×٤
P02 = grid3((7.8, 29.4, 52.2, 73.7), (19.5, 22.5, 21.0, 20.0))

# ---- ص٣: فراولة وكريزيات، كارت عريض فوق + ٢×٣
P03 = [[2.0, 7.0, 96.0, 22.0],
       [2.0, 30.0, 46.0, 21.5], [49.0, 30.0, 49.0, 21.5],
       [2.0, 53.0, 46.0, 20.0], [49.0, 53.0, 49.0, 20.0],
       [2.0, 73.5, 46.0, 20.5], [49.0, 73.5, 49.0, 20.5]]

# ---- ص٤: خضار، عمودين + كارت بطاطس طويل
P04 = [[2.0, 7.0, 46.0, 22.0], [49.0, 7.0, 49.0, 22.0],
       [2.0, 29.5, 46.0, 22.0], [49.0, 29.5, 49.0, 22.0],
       [2.0, 52.0, 46.0, 20.5], [49.0, 52.0, 49.0, 42.5],
       [2.0, 73.0, 46.0, 21.5]]

# name, printed, price, old, badge, page, box, category, size, sizeValue,
# sizeUnit, packCount, sizeNote
ROWS = [
    # ---- ص١ (الغلاف)
    ('جبنة رومي بطارخ ٢٥٠ جم', 'Romy Batarekh Cheese', 74.99, 92.99, 19, 1, P01[0], DAIRY, '٢٥٠ جم', 250, 'g', None, None),
    ('أرز بسمتي ١ كجم', 'Basmati Rice', 64.99, 75.99, 14, 1, P01[1], GROCERY, '١ كجم', 1000, 'g', None, None),
    ('جمبري مجمد مقشر ١ كجم', 'Frz Peeled Shrimp Size 80/120 1Kg', 589.99, 854.99, 30, 1, P01[2], FISH, '١ كجم', 1000, 'g', None, 'مقاس ٨٠/١٢٠ حبة/كجم'),
    ('مكعبات بقري بلدي ١ كجم', 'Balady Beef Cubes', 408.99, 509.99, 19, 1, P01[3], MEAT, '١ كجم', 1000, 'g', None, None),
    # ---- ص٢
    ('سمك لوت ١ كجم', 'Medium Lott', 319.99, 399.99, 20, 2, P02[0], FISH, '١ كجم', 1000, 'g', None, None),
    ('سمك بوري كبير ١ كجم', 'Big Mullet', 219.99, 249.99, 12, 2, P02[1], FISH, '١ كجم', 1000, 'g', None, None),
    ('بلطي وسط ١ كجم', 'Medium Tilapia', 84.99, 99.99, 15, 2, P02[2], FISH, '١ كجم', 1000, 'g', None, None),
    ('رنجة سوير جامبو ١ كجم', 'Herring Super Jumbo', 184.99, 209.99, 11, 2, P02[3], FISH, '١ كجم', 1000, 'g', None, None),
    ('سمك فيليه أبيض محمد ١ كجم', 'Frz White Fish Fillet 1Kg', 174.99, 219.99, 20, 2, P02[4], FISH, '١ كجم', 1000, 'g', None, None),
    ('كابوريا ستيك ٢٥٠ جم', 'Frz Crab Steak 250G', 49.99, 79.99, 37, 2, P02[5], FISH, '٢٥٠ جم', 250, 'g', None, None),
    ('جمبري جامبو كامل ٥٠٠ جم', 'Jumbo Whole Shrimp (10-20 Pcs/Kg)', 449.99, 509.99, 11, 2, P02[6], FISH, '٥٠٠ جم', 500, 'g', None, 'مقاس ١٠-٢٠ حبة/كجم'),
    ('جمبري جامبو كامل ٥٠٠ جم', 'Jumbo Whole Shrimp (20-30 Pcs/Kg)', 299.99, 399.99, 25, 2, P02[7], FISH, '٥٠٠ جم', 500, 'g', None, 'مقاس ٢٠-٣٠ حبة/كجم'),
    ('جمبري صغير كامل ٥٠٠ جم', 'Small Whole Shrimp (50-60 Pcs/Kg)', 234.99, 299.99, 21, 2, P02[8], FISH, '٥٠٠ جم', 500, 'g', None, 'مقاس ٥٠-٦٠ حبة/كجم'),
    ('جمبري مجمد مقشر ١ كجم', 'Frz Peeled Shrimp Size 16/20 1Kg', 949.99, 1199.99, 20, 2, P02[9], FISH, '١ كجم', 1000, 'g', None, 'مقاس ١٦/٢٠ حبة/كجم'),
    ('جمبري مجمد مقشر ١ كجم', 'Frz Peeled Shrimp Size 20/40 1Kg', 849.99, 1049.99, 19, 2, P02[10], FISH, '١ كجم', 1000, 'g', None, 'مقاس ٢٠/٤٠ حبة/كجم'),
    ('شرائح سلمون ٥٠٠ جم', 'Salmon Steak', 399.99, 499.99, 20, 2, P02[11], FISH, '٥٠٠ جم', 500, 'g', None, None),
    # ---- ص٣
    ('فراولة ١ كجم', 'Strawberry', 39.99, 59.99, 33, 3, P03[0], PROD, '١ كجم', 1000, 'g', None, None),
    ('بيكو فراولة بابت ٣٠٠ جم', 'Pico Strawberry 300Gm', 56.99, 93.99, 39, 3, P03[1], PROD, '٣٠٠ جم', 300, 'g', None, 'الكارت بيطبع كمان: فراولة ٢٥٠ جم متاحة بخصم ٢٤٪'),
    ('فراولة ٧٥٠ جم', 'Strawberry Pack 750Gm', 66.99, 75.99, 11, 3, P03[2], PROD, '٧٥٠ جم', 750, 'g', None, None),
    ('ليتشي ٢٥٠ جم', 'Lýchee', 44.99, 95.99, 53, 3, P03[3], PROD, '٢٥٠ جم', 250, 'g', None, None),
    ('توت راسبيري بريميوم ١٢٥ جم', 'Raspberry Premium 125Gm', 99.99, 145.99, 31, 3, P03[4], PROD, '١٢٥ جم', 125, 'g', None, None),
    ('تفاح أحمر ١ كجم', 'Apple Red (Small)', 79.99, 94.99, 15, 3, P03[5], PROD, '١ كجم', 1000, 'g', None, None),
    ('تفاح سكري ١ كجم', 'Apple Royal Gala', 84.99, 123.99, 31, 3, P03[6], PROD, '١ كجم', 1000, 'g', None, None),
    # ---- ص٤
    ('جزر ١ كجم', 'Carrots', 19.99, 31.99, 37, 4, P04[0], PROD, '١ كجم', 1000, 'g', None, None),
    ('جريب فروت أحمر ١ كجم', 'Grapefruit Pink', 19.99, 35.99, 44, 4, P04[1], PROD, '١ كجم', 1000, 'g', None, None),
    ('افوكادو ١ كجم', 'Avocado', 154.99, 175.99, 11, 4, P04[2], PROD, '١ كجم', 1000, 'g', None, None),
    ('شمام أصفر ١ كجم', 'Yellow Melon', 39.99, 48.99, 18, 4, P04[3], PROD, '١ كجم', 1000, 'g', None, None),
    ('بصل أخضر ١٢٥ جم', 'Spring Onion 125 Gm', 4.99, 7.99, 37, 4, P04[4], PROD, '١٢٥ جم', 125, 'g', None, 'الكارت بيطبع كمان: بصل أخضر جامبو متاح بخصم ٤٪'),
    ('بطاطس للطهي ١ كجم', 'Potato For Cooking', 19.99, 29.99, 33, 4, P04[5], PROD, '١ كجم', 1000, 'g', None, 'الكارت بيطبع كمان: بطاطس للتحمير متاحة بخصم ٢٦٪'),
    ('كزبرة/شبت/بقدونس/جرجير ٥٠ جم', 'Coriander/Dill/Parsley/Watercress 50Gr', 2.99, 4.99, 40, 4, P04[6], PROD, '٥٠ جم', 50, 'g', None, 'الكارت بيطبع «OR» — أي واحد من الأربعة'),
]


def build():
    out = []
    seen = {}
    for (name, printed, price, old, badge, page, box, cat, size, sval,
         sunit, pack, sizenote) in ROWS:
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
        row['size'] = size
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (DIR, page)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = list(box)
        row['pageNo'] = page
        row['srcWeb'] = URL
        row['id'] = 'carrefour-anniv-ff-p%02d-%02d' % (page, seen[page])
        row['flyer'] = 'carrefour-' + SLUG
        row['namePrinted'] = printed
        row['printedDiscount'] = badge
        row['packCount'] = pack
        row['sizeValue'] = sval
        row['sizeUnit'] = sunit
        row['unitBasis'] = 'كجم' if sunit == 'g' else None
        row['unitType'] = 'وزن' if sunit == 'g' else None
        row['unitPrice'] = (round(price / sval * 1000.0, 2) if sval and sunit == 'g' else None)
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
        offers = [o for o in offers if not str(o.get('id', '')).startswith('carrefour-anniv-ff-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '|', r['size'], '|', r['printedDiscount'], r['discountCalc'])
        print('rows %d' % len(rows), file=sys.stderr)
