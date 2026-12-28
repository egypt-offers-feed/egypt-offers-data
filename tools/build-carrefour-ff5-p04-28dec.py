#!/usr/bin/env python3
"""كارفور Fresh Food Offers 5 — ص٤ (براندات: فودينا / ريتش / الحميمي + تمر + ديك رومي)."""
import json, os, sys, importlib.util
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('nk', os.path.join(HERE, 'tools', 'normalize-keys.py'))
nk = importlib.util.module_from_spec(spec); spec.loader.exec_module(nk)

SLUG = 'fresh-food-offers-5'; DIR = 'magazines/carrefour/' + SLUG; KEY = 'carrefour/' + SLUG
URL = 'https://www.wowdeals.me/eg/carrefour/catalogs/fresh-food-offers-5'
START, END = '2026-12-28', '2026-12-31'
DATE_TEXT = 'من ٢٨ إلى ٣١ ديسمبر ٢٠٢٦ أو حتى نفاد الكمية (عروض أكثر كل يوم — كارفور)'
STORE = 'كارفور'; MEAT = 'لحوم ودواجن وأسماك'; GROCERY = 'بقالة'
BRANCHES = ('متوفر بفروع: المعادي، الاسكندرية، مول مصر، الماظة، كايرو فستيفال، العبور، '
            'مدينتي، الشروق، كليوباترا (مطبوع على الكارت)')

# name, printed, price, old, badge, box, category, size, sizeValue, sizeUnit,
# packCount, sizeNote, unitPriceOverride, availabilityNote, branchNote
ROWS = [
    ('لانشون بيف بقطع اللحم فودينا ٢٥٠ جم',
     'FOODINA BEEF LUNCHEON W PASTRAMI PIECES', 71.99, 82.99, 13, [4.0, 18.0, 23.0, 19.0],
     MEAT, '٢٥٠ جم', 250, 'g', None, None, None, None, None),
    ('لانشون بيف / فراخ (سادة / زيتون / فلفل أسود) فودينا ٢٥٠ جم',
     'Beef Luncheon Plain/Olive/Black Pepper', 62.99, 74.99, 16, [26.0, 18.0, 25.0, 19.0],
     MEAT, '٢٥٠ جم', 250, 'g', None, 'الكارت بيطبع تلات اختيارات: سادة / زيتون / فلفل أسود', None, None, None),
    ('بسطرمة فاكيوم فودينا ٢٥٠ جم', 'FOODINA VACUUM PASTRAMI', 221.99, 249.99, 11,
     [5.0, 39.0, 22.0, 13.0], MEAT, '٢٥٠ جم', 250, 'g', None, None, None, None, None),
    ('فودينا لانشون تركي / فراخ مدخن ٢٥٠ جم', 'FOODINA SMOKED TURKEY \\ Chicken BREAST',
     105.99, 199.99, 47, [27.0, 39.0, 21.0, 13.0], MEAT, '٢٥٠ جم', 250, 'g', None, None, None, None, None),
    ('قشطة رومي ريتش ٢٥٠ جم', 'RICH COOKED Turkey', 104.99, 128.99, 18,
     [51.0, 18.0, 19.0, 16.0], MEAT, '٢٥٠ جم', 250, 'g', None, None, None, None, None),
    ('ريتش بتش لانشون دجاج / بقري (سادة / زيتون / فلفل أسود)',
     'Rich Beef/Chicken Luncheon Plain Olives Pepper', 59.99, 73.95, 18,
     [69.0, 18.0, 24.0, 16.0], MEAT, '٢٥٠ جم', 250, 'g', None, 'الكارت بيطبع تلات اختيارات: سادة / زيتون / فلفل أسود', None, None, None),
    ('الحميمي صدور رومي مدخن ٢٥٠ جم', 'Smoked Turkey', 99.99, 119.95, 16,
     [50.0, 39.0, 20.0, 13.0], MEAT, '٢٥٠ جم', 250, 'g', None, None, None, None, None),
    ('الحميمي لانشون دجاج / بقري (سادة / زيتون / فلفل أسود)',
     'Beef/Chicken Luncheon Plain / Olives/Pepper', 56.95, 69.95, 18,
     [69.0, 39.0, 24.0, 14.0], MEAT, '٢٥٠ جم', 250, 'g', None, 'الكارت بيطبع تلات اختيارات: سادة / زيتون / فلفل أسود', None, None, None),
    ('الطحان تمر سيوي ٧٠٠ جم ١+١', 'Tahan Siwe Dates 700 Gm 1+1', 149.99, 221.00, 32,
     [3.0, 55.0, 40.0, 38.0], GROCERY, '٧٠٠ جم', 700, 'g', 2,
     'عرض ١+١: عبوتين ٧٠٠ جم — السعر للاتنين، فمفيش سعر وحدة', 1, None, None),
    ('ديك رومي جاهز للأكل ٦-٧ كجم مع أرز بالخلطة',
     'Ready-to-Eat Turkey (6-7 kg) with Mixed Rice', 1999.99, None, None,
     [45.0, 54.0, 52.0, 39.0], MEAT, '٦-٧ كجم', 6000, 'g', None,
     'السعر يشمل أرز بالخلطة، فمفيش سعر وحدة للكيلو', 1, None, BRANCHES),
]


def build():
    out = []
    for i, (name, printed, price, old, badge, box, cat, size, sval, sunit,
            pack, sizenote, uover, avail, branch) in enumerate(ROWS, 1):
        r = OrderedDict()
        r['store'] = STORE
        r['name'] = name
        r['price'] = price
        r['oldPrice'] = old
        r['startDate'] = START
        r['endDate'] = END
        r['dateText'] = DATE_TEXT
        r['endType'] = 'date'
        r['category'] = cat
        r['image'] = ''
        r['size'] = size
        r['alsoAt'] = []
        r['srcPage'] = DIR + '/p04'
        r['flyerFile'] = DIR + '/p04.jpg'
        r['srcBox'] = list(box)
        r['pageNo'] = 4
        r['srcWeb'] = URL
        r['id'] = 'carrefour-ff5-p04-%02d' % i
        r['flyer'] = 'carrefour-' + SLUG
        r['namePrinted'] = printed
        r['printedDiscount'] = badge
        r['packCount'] = pack
        r['sizeValue'] = sval
        r['sizeUnit'] = sunit
        r['unitBasis'] = 'كجم' if sunit == 'g' else None
        r['unitType'] = 'وزن' if sunit == 'g' else None
        r['unitPrice'] = (round(price / sval * 1000.0, 2) if (sval and not uover) else None)
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        if sizenote:
            r['sizeNote'] = sizenote
        r['availabilityNote'] = avail or 'حتى نفاد الكمية'
        if branch:
            r['branchNote'] = branch
        r['productKey'] = nk.key_for(r)
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('carrefour-ff5-p04-')]
        offers.extend(rows)
        open(off, 'w', encoding='utf-8').write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows, total %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], r['printedDiscount'], r['discountCalc'], r['unitPrice'])
