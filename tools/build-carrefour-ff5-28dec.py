#!/usr/bin/env python3
"""كارفور — Fresh Food Offers 5 (٢٨→٣١ ديسمبر ٢٠٢٦): ٧ صفحات.

Built in two passes: this script covers p01, p02, p03, p05, p06, p07 (55 rows).
p04 (the brand grid: Foodina / RICH / Elleheim + تمر سيوة + ديك رومي) is built
separately after the caption zooms, because its cards carry multi-SKU Arabic
lines printed very small.

Layout: dark-blue card panels on a green page. Each card prints a white size
chip top-left, a red «N% Discount» badge at the top-right, the product photo,
and at the bottom the old price struck in a red block over the selling price in
yellow, with the Arabic + English name to the right of the price block.
"""
import json, os, sys, importlib.util
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('nk', os.path.join(HERE, 'tools', 'normalize-keys.py'))
nk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nk)

SLUG = 'fresh-food-offers-5'
DIR = 'magazines/carrefour/' + SLUG
KEY = 'carrefour/' + SLUG
URL = 'https://www.wowdeals.me/eg/carrefour/catalogs/fresh-food-offers-5'
START = '2026-12-28'
END = '2026-12-31'
DATE_TEXT = 'من ٢٨ إلى ٣١ ديسمبر ٢٠٢٦ أو حتى نفاد الكمية (عروض أكثر كل يوم — كارفور)'
STORE = 'كارفور'

MEAT = 'لحوم ودواجن وأسماك'
FISH = 'أسماك'
PROD = 'خضار وفاكهة'
DAIRY = 'ألبان وأجبان'
BAKERY = 'مخبوزات'
FROZEN = 'مجمدات'
GROCERY = 'بقالة'

# grids
P01 = [[3.0, 46.5, 47.0, 21.5], [51.0, 46.5, 47.0, 21.5],
       [3.0, 68.5, 47.0, 24.0], [51.0, 68.5, 47.0, 24.0]]


def grid2(ys, h, x=(2.0, 50.0), w=(47.0, 48.0)):
    out = []
    for y in ys:
        for i in range(2):
            out.append([x[i], y, w[i], h])
    return out


def grid3(ys, h, x=(2.0, 33.0, 65.0), w=(30.0, 31.0, 33.0)):
    out = []
    for y in ys:
        for i in range(3):
            out.append([x[i], y, w[i], h])
    return out


P02 = grid2((6.5, 28.5, 50.5, 72.5), 21.0)[:6] + grid2((72.5,), 20.0)
P05 = grid2((6.5, 28.5, 50.5), 21.0) + grid2((72.5,), 20.0)
P03 = grid3((7.0, 28.0, 50.5), 21.0) + [[2.0, 73.5, 67.0, 19.5], [70.0, 73.5, 28.0, 19.5]]
P06 = grid3((7.0, 27.5, 50.0), 20.0) + grid3((72.0,), 20.5)
P07 = grid3((7.0, 27.5, 50.0), 20.0) + grid3((72.0,), 20.5)

# name, printed(EN), price, old, badge, page, box, category, size, sizeValue,
# sizeUnit, unitBasis, unitType, packCount, sizeNote
ROWS = [
    # ---- p01
    ('تفاح أحمر ١ كجم', 'Apple Red (Small)', 74.99, 97.99, 23, 1, P01[0], PROD, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('أرز بسمتي ١ كجم', 'Basmati Rice', 64.99, 75.99, 14, 1, P01[1], GROCERY, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('جمبري جامبو ٥٠٠ جم', 'Jumbo Shrimp (20-30 pcs/kg)', 299.99, 399.99, 25, 1, P01[2], FISH, '٥٠٠ جم', 500, 'g', 'كجم', 'وزن', None, '٢٠-٣٠ حبة/كجم'),
    ('جمبري صغير ٥٠٠ جم', 'Small Shrimp (50-60 pcs/kg)', 234.99, 299.99, 21, 1, P01[3], FISH, '٥٠٠ جم', 500, 'g', 'كجم', 'وزن', None, '٥٠-٦٠ حبة/كجم'),
    # ---- p02
    ('بلطي وسط ١ كجم', 'Medium Tilapia', 79.99, 89.95, 11, 2, P02[0], FISH, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('سمك بوري كبير ١ كجم', 'Big Mullet', 219.99, 249.99, 12, 2, P02[1], FISH, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('رنجة سوير جامبو ١ كجم', 'Herring Super Jumbo', 184.99, 209.99, 11, 2, P02[2], FISH, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('فيليه بلطي ١ كجم', 'Tilapia Fillet', 289.99, 324.99, 10, 2, P02[3], FISH, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('شرائح سلمون ٥٠٠ جم', 'Salmon Steak', 399.99, 499.99, 20, 2, P02[4], FISH, '٥٠٠ جم', 500, 'g', 'كجم', 'وزن', None, None),
    ('سمك لوت ١ كجم', 'Medium Lott', 319.99, 399.99, 20, 2, P02[5], FISH, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('فيليه سلمون ٢ قطعة', 'Frz Fillet Salmon 2Pc', 469.99, 529.99, 11, 2, P02[6], FISH, '٢ قطعة', 2, 'pcs', 'قطعة', 'عدد', 2, None),
    ('سمك فيليه أبيض محمد ١ كجم', 'Frz White Fish Fillet 1Kg', 174.99, 219.99, 20, 2, P02[7], FISH, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    # ---- p03
    ('مافا فراولة ٥٠٠ جم', 'Mafa Strawberry Punnet 500 Gm', 94.99, 110.99, 14, 3, P03[0], PROD, '٥٠٠ جم', 500, 'g', 'كجم', 'وزن', None, None),
    ('فراولة ٢٥٠ جم', 'Strawberry 250Gm', 24.99, 32.99, 24, 3, P03[1], PROD, '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, None),
    ('فراولة ٧٥٠ جم', 'Strawberry Pack 750 Gm', 59.99, 74.99, 20, 3, P03[2], PROD, '٧٥٠ جم', 750, 'g', 'كجم', 'وزن', None, None),
    ('جريب فروت أحمر ١ كجم', 'Grapefruit Pink', 19.99, 25.99, 23, 3, P03[3], PROD, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('افوكادو ١ كجم', 'Avocado', 154.99, 178.99, 13, 3, P03[4], PROD, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('برتقال بلدي عصير ١ كجم', 'Orange Balady For Juice', 26.99, 31.99, 15, 3, P03[5], PROD, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('كابوتشا بالقفطة', 'Iceberg Pc', 9.99, 17.99, 44, 3, P03[6], PROD, '١ قطعة', 1, 'pcs', 'قطعة', 'عدد', None, None),
    ('جزر ١ كجم', 'Carrot', 19.99, 23.99, 16, 3, P03[7], PROD, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('تفاح رويال جالا ١ كجم', 'Apple Royal Gala', 84.99, 120.99, 29, 3, P03[8], PROD, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('كزبرة/شبت/بقدونس/جرجير ٥٠ جم', 'Coriander/Dill/Parsley/Watercress 50Gr', 2.99, 4.99, 40, 3, P03[9], PROD, '٥٠ جم', 50, 'g', 'كجم', 'وزن', None, 'الكارت بيطبع «OR» — أي واحد من الأربعة'),
    ('بصل أخضر ١٢٥ جم', 'Spring Onion 125Gm', 4.99, 7.99, 37, 3, P03[10], PROD, '١٢٥ جم', 125, 'g', 'كجم', 'وزن', None, None),
    # ---- p05
    ('جبنة قريش ٢٥٠ جم', 'Karish Cheese', 32.99, 37.99, 13, 5, P05[0], DAIRY, '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, None),
    ('جبنة فيتا / اسطنبولي / براميلي / دوبل كريم ٢٥٠ جم', 'Cheese Feta - Istanbully - Bramily - Dobel cream', 32.99, 38.99, 15, 5, P05[1], DAIRY, '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, None),
    ('زبدة طبيعي بولندي ملكوفيتا ٢٥٠ جم', 'Polish Pure Butter Miekowita', 109.99, 125.99, 12, 5, P05[2], DAIRY, '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, None),
    ('جبنة قلمنك مستورد ملكوفيتا ٢٥٠ جم', 'Miekowita Edam Cheese', 104.99, 128.99, 18, 5, P05[3], DAIRY, '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, None),
    ('خبز كايزر سادة 5X', 'Kayser Plain X5', 19.99, 24.99, 20, 5, P05[4], BAKERY, '٥ قطع', 5, 'pcs', 'قطعة', 'عدد', 5, 'العبوة ٥ قطع'),
    ('باتيه جبنة 5X', 'Cheese Pate X5', 99.99, 119.99, 16, 5, P05[5], BAKERY, '٥ قطع', 5, 'pcs', 'قطعة', 'عدد', 5, 'العبوة ٥ قطع'),
    ('خبز كايزر بني 5X', 'Kayser Brown X5', 24.99, 27.99, 10, 5, P05[6], BAKERY, '٥ قطع', 5, 'pcs', 'قطعة', 'عدد', 5, 'العبوة ٥ قطع'),
    ('دانش فواكه 5X', 'Danish Fruit X5', 99.99, 114.99, 13, 5, P05[7], BAKERY, '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', 5, '٥ قطع في العبوة'),
    # ---- p06
    ('روستو بقري بلدي ١ كجم', 'Balady Beef Roast', 599.99, 679.99, 11, 6, P06[0], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('كتف ضاني ١ كجم', 'Balady Lamb Shoulder', 529.99, 599.99, 11, 6, P06[1], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('رقبة ضاني ١ كجم', 'Balady Lamb Neck', 519.99, 584.99, 11, 6, P06[2], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('ريب اي او انتركوته بقري بلدي ١ كجم', 'Balady Beef Ribeye or Entrecote', 539.99, 599.99, 10, 6, P06[3], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('رقبة او سن بقري بلدي ١ كجم', 'Balady Beef Neck Or Chuck', 489.99, 579.99, 15, 6, P06[4], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('برجر او كفتة او سجق بقري بلدي ١ كجم', 'Balady Beef Burger, Kofta, Sausage', 429.99, 479.99, 10, 6, P06[5], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('موزة بقري بلدي ١ كجم', 'Balady Beef Shank', 529.99, 599.99, 11, 6, P06[6], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('مكعبات بقري بلدي ١ كجم', 'Balady Beef Cubes', 429.99, 569.99, 24, 6, P06[7], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('مفروم بقري بلدي ١ كجم', 'Balady Beef Mince', 429.99, 489.99, 12, 6, P06[8], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('مفروم مجمد ٨٥٠ جم', 'Minced Beef', 329.99, 374.99, 12, 6, P06[9], FROZEN, '٨٥٠ جم', 850, 'g', 'كجم', 'وزن', None, None),
    ('كبدة مجمدة شرائح ٨٥٠ جم', 'Sliced Liver', 264.99, 299.99, 11, 6, P06[10], FROZEN, '٨٥٠ جم', 850, 'g', 'كجم', 'وزن', None, None),
    ('كفتة ضاني / بقري / او سجق ٨٥٠ جم', 'Beef / Lamb Kofta or Sausage', 289.99, 340.99, 14, 6, P06[11], FROZEN, '٨٥٠ جم', 850, 'g', 'كجم', 'وزن', None, None),
    # ---- p07
    ('رومي كامل ١ كجم', 'Whole Turkey', 259.99, 299.99, 13, 7, P07[0], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('أوراك رومي ١ كجم', 'Turkey Legs', 169.99, 199.99, 15, 7, P07[1], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('رقبة ديك رومي ١ كجم', 'Turkey Neck', 89.99, 104.99, 14, 7, P07[2], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('بط قريش ١ كجم', 'Fresh Duck', 134.99, 149.99, 10, 7, P07[3], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('وردي دجاجة كاملة ١١٠٠-١٢٠٠ جم', 'WARDY Whole Chicken 1200/1100', 199.99, 244.99, 18, 7, P07[4], MEAT, '١١٠٠-١٢٠٠ جم', 1100, 'g', 'كجم', 'وزن', None, 'المقاس مطبوع كمدى؛ sizeValue على الحد الأدنى'),
    ('وردي أوراك دجاج ١ كجم', 'WARDY Chicken Legs 1 Kg', 119.99, 144.99, 17, 7, P07[5], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('دجاجتين كاملة ٨٠٠-٨٥٠ جم', 'FRESH WHOLE CHICKEN (800-850) X 2', 289.99, 359.99, 19, 7, P07[6], MEAT, '٨٠٠-٨٥٠ جم × ٢', None, None, None, None, 2, 'دجاجتين، كل واحدة ٨٠٠-٨٥٠ جم'),
    ('شهد دجاجة كاملة ١٠٠٠-١١٠٠ جم', 'Shahd Whole Chicken 1000-1100 G', 199.99, 264.99, 24, 7, P07[7], MEAT, '١٠٠٠-١١٠٠ جم', 1000, 'g', 'كجم', 'وزن', None, 'المقاس مطبوع كمدى؛ sizeValue على الحد الأدنى'),
    ('وجبة دجاج طراز ٤ قطع او اوراك دجاج ٨٠٠ جم', 'Fresh Meal Chicken 4 Pcs or Chicken Legs 800G', 112.99, 144.99, 22, 7, P07[8], MEAT, '٤ قطع / ٨٠٠ جم', None, None, None, None, None, 'الكارت بيطبع اختيارين: ٤ قطع أو أوراك دجاج ٨٠٠ جم'),
    ('تشيكن فريش فيليه ١ كجم', 'Chicken Fresh Fillet 1Kg', 299.99, 339.99, 11, 7, P07[9], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('تشيكن فريش شيش ١ كجم', 'Chicken Fresh Shish 1Kg', 284.99, 324.99, 12, 7, P07[10], MEAT, '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None),
    ('شهد كبد وقوانص ٥٠٠ جم', 'Shahd Liver & Gizzard 500G', 49.99, 66.99, 25, 7, P07[11], MEAT, '٥٠٠ جم', 500, 'g', 'كجم', 'وزن', None, None),
]


def build():
    out = []
    seen = {}
    for (name, printed, price, old, badge, page, box, cat, size, sval, sunit,
         basis, utype, pack, sizenote) in ROWS:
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
        row['id'] = 'carrefour-ff5-p%02d-%02d' % (page, seen[page])
        row['flyer'] = 'carrefour-' + SLUG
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
        offers = [o for o in offers if not str(o.get('id', '')).startswith('carrefour-ff5-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        idx_path = os.path.join(HERE, 'magazines/index.json')
        with open(idx_path, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=OrderedDict)
        idx[KEY] = OrderedDict([
            ('dir', DIR), ('pages', 7), ('start', START), ('end', END),
            ('srcWeb', URL), ('store', STORE),
        ])
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '|', r['size'], '|', r['printedDiscount'], r['discountCalc'])
        print('rows %d' % len(rows), file=sys.stderr)
