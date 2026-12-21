#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: «fresh-food-offers» — ٢١ إلى ٢٣ ديسمبر ٢٠٢٦، ١٠ صفحات (ص١ غلاف).

المصدر: https://www.wowdeals.me/eg/beit-elgomla/catalogs/fresh-food-offers

كل كارت مطبوع عليه شارة وحدة: «١ كج» على كل الكروت ما عدا صفحة النعام (ص٤) «٥٠٠ جم».
مفيش مقاسات مكتوبة جوه أسماء المنتجات، فالمقاس جاي من الشارة المطبوعة.

الفوتر المطبوع (ص٢، ص٣، ص٨):
«هذه العروض سارية في جميع فروع القاهرة والهايبر العبور وشبين الكوم عدا هايبر دلتا لاند مارك
من يوم 2026/12/21 و حتى 2026/12/23 أو حتى نفاد الكمية» + 15677.

فوتر صفحات الأسماك (ص٦، ص٧):
«هذه العروض سارية في فروع التجمع الثالث والخامس وهايبر العبور وشبين الكوم ومدينتي وخرايف زون
واطهور وميراج وفرع مدينة نصر فقط ...».

مفيش شارة نسبة خصم مطبوعة على أي كارت → مفيش printedDiscount.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيت الجملة'
SLUG = 'beit-elgomla/fresh-food-offers'
DIR = 'magazines/' + SLUG
START, END = '2026-12-21', '2026-12-23'
DATE_TEXT = 'من ٢١ إلى ٢٣ ديسمبر ٢٠٢٦'
END_TYPE = 'date'
AVAIL = 'أو حتى نفاد الكمية'
SRC_WEB = 'https://www.wowdeals.me/eg/beit-elgomla/catalogs/fresh-food-offers'
BRANCH = 'جميع فروع القاهرة والهايبر العبور وشبين الكوم عدا هايبر دلتا لاند مارك'
BRANCH_FISH = ('فروع التجمع الثالث والخامس وهايبر العبور وشبين الكوم ومدينتي وخرايف زون '
               'واطهور وميراج وفرع مدينة نصر فقط')
FISH_PAGES = (6, 7)

KG = ('١ كجم', 1000.0, 'g', 'كجم', 'وزن')
HALF = ('٥٠٠ جم', 500.0, 'g', 'كجم', 'وزن')

COL = {1: (6.3, 41.7), 2: (52.1, 41.7)}
ROW3 = {1: (22.4, 22.4), 2: (45.8, 20.8), 3: (68.2, 21.4)}
ROW2 = {1: (22.4, 32.3), 2: (57.3, 32.3)}

# page, row, col, name, price, old, (size, sizeValue, sizeUnit, unitBasis, unitType)
CARDS = [
    # ص٢: مصنعات لحوم
    (2, 1, 1, 'مفروم بقري', 485.00, 510.95, KG),
    (2, 1, 2, 'كفتة ارز بقري', 330.00, 404.95, KG),
    (2, 2, 1, 'اسكالوب بقري', 555.00, 590.95, KG),
    (2, 2, 2, 'كفتة داوود باشا', 395.00, 434.95, KG),
    (2, 3, 1, 'مكعبات سن بقري', 500.00, 552.95, KG),
    # ص٣: ضاني وسجق وبرجر وموزه
    (3, 1, 1, 'كتف ضاني بلدي', 590.00, 665.00, KG),
    (3, 1, 2, 'لحم رقبة ضاني بلدي', 580.00, 660.00, KG),
    (3, 2, 1, 'سجق ايطالي مدخن', 399.00, 490.00, KG),
    (3, 2, 2, 'تشيز برجر مكسيكي', 410.00, 464.95, KG),
    (3, 3, 1, 'موزه بقري', 525.00, 544.95, KG),
    # ص٤: نعام — شارة ٥٠٠ جم
    (4, 1, 1, 'ستيك نعام فريش', 250.00, 265.00, HALF),
    (4, 1, 2, 'بفتيك نعام فريش', 250.00, 265.00, HALF),
    (4, 2, 1, 'كباب حلة نعام فريش', 247.50, 260.00, HALF),
    (4, 2, 2, 'موزه نعام فريش', 247.50, 260.00, HALF),
    # ص٥: دواجن
    (5, 1, 1, 'دجاج ابيض بتتبيله شرقي', 125.00, 150.00, KG),
    (5, 1, 2, 'شيش طاووق بتتبيله شرقي - تندوري', 185.00, 230.00, KG),
    (5, 2, 1, 'كوردن بلو فريش', 235.00, 305.00, KG),
    (5, 2, 2, 'دبوس دجاج بتتبيله شرقي', 120.00, 155.00, KG),
    (5, 3, 1, 'صدور دجاج فيليه بتتبيله شرقي - امستردام', 230.00, 285.00, KG),
    (5, 3, 2, 'وراك دجاج تندوري', 107.00, 145.00, KG),
    # ص٦: أسماك ومأكولات بحرية
    (6, 1, 1, 'كابوريا نتي فريش', 299.00, 325.00, KG),
    (6, 1, 2, 'كاليماري حشو فريش', 365.00, 390.00, KG),
    (6, 2, 1, 'سمك تونه فريش', 125.00, 150.00, KG),
    (6, 2, 2, 'سمك مكرونه سويسي فريش', 265.00, 280.00, KG),
    # ص٧: أسماك
    (7, 1, 1, 'سمك بلطي كبير فريش', 79.00, 90.00, KG),
    (7, 1, 2, 'سمك بوري فريش', 199.00, 240.00, KG),
    (7, 2, 1, 'جمبري وسط فريش', 399.00, 470.00, KG),
    (7, 2, 2, 'فيليه بلطي فريش', 245.00, 265.00, KG),
    # ص٨: خضروات
    (8, 1, 1, 'طماطم سوبر', 19.95, 24.00, KG),
    (8, 1, 2, 'خيار سوبر', 28.95, 35.00, KG),
    (8, 2, 1, 'بصل ذهبي سوبر', 26.95, 32.00, KG),
    (8, 2, 2, 'بصل احمر سوبر', 25.95, 28.00, KG),
    (8, 3, 1, 'بطاطس سوبر', 24.95, 32.00, KG),
    (8, 3, 2, 'ثوم مستورد شبكه', 28.00, 35.00, KG),
    # ص٩: فواكه
    (9, 1, 1, 'برتقال بحري سوبر', 21.00, 25.00, KG),
    (9, 1, 2, 'يوسفي سوبر', 23.00, 35.00, KG),
    (9, 2, 1, 'كتالوب سوبر', 21.00, 28.00, KG),
    (9, 2, 2, 'يوسفي كلمنتينا سوبر', 21.00, 25.00, KG),
    (9, 3, 1, 'برقوق مستورد', 93.00, 160.00, KG),
    # ص١٠: فواكه
    (10, 1, 1, 'موز مستورد سوبر', 86.00, 135.00, KG),
    (10, 1, 2, 'تفاح اصفر', 86.00, 97.00, KG),
    (10, 2, 1, 'تفاح سكري', 75.00, 90.00, KG),
    (10, 2, 2, 'تفاح احمر', 86.00, 100.00, KG),
    (10, 3, 1, 'كيوي', 136.00, 320.00, KG),
    (10, 3, 2, 'اناناس جولد', 199.00, 350.00, KG),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def unit_price(price, sval, sunit, ubasis):
    if not sval or not ubasis:
        return None
    if sunit in ('g', 'ml'):
        return round(price / (sval / 1000.0), 2)
    if sunit == 'piece':
        return round(price / sval, 2)
    return None


def build():
    out = []
    seq = {}
    for page, row, col, name, price, old, pack in CARDS:
        size, sval, sunit, ubasis, utype = pack
        seq[page] = seq.get(page, 0) + 1
        rows = ROW2 if (page in (4, 6, 7)) else ROW3
        x, w = COL[col]
        y, h = rows[row]
        full_name = '%s %s' % (name, size)
        r = {
            'id': 'beitelgomla-fresh-p%02d-%02d' % (page, seq[page]),
            'store': STORE,
            'name': full_name,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': END_TYPE,
            'category': 'خضار وفاكهة' if page >= 8 else 'لحوم ودواجن وأسماك',
            'image': '',
            'size': size,
            'sizeValue': sval,
            'sizeUnit': sunit,
            'unitBasis': ubasis,
            'unitType': utype,
            'unitPrice': unit_price(price, sval, sunit, ubasis),
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': [x, y, w, h],
            'srcWeb': SRC_WEB,
            'availabilityNote': AVAIL,
            'branchNote': BRANCH_FISH if page in FISH_PAGES else BRANCH,
            'productKey': pkey(full_name, size),
            'discountCalc': round((old - price) * 100.0 / old, 1),
        }
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('REFUSED: ids already in offers.json: %s' % clash[:5], file=sys.stderr)
            sys.exit(1)
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('builder: %d rows, %d new, total %d' % (len(rows), len(rows), len(data)), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
        print('rows', len(rows), file=sys.stderr)
