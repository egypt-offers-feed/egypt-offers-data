#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""باسم ماركت: new-year-offers-cairo-branches — ٧٩ صفحة (٢٤ ديسمبر ٢٠٢٦ → ١٠ يناير ٢٠٢٧).

ص١ غلاف. من ص٢: شبكة ٣×٣، كل خلية كارت — السعر في تاج أزرق فوق شمال الخلية والاسم
في شريط أحمر تحت الخلية. الخلايا اللي فيها شعار BM مش منتجات (بتتسجل LOGO).

الدفعة الأولى: ص٢–ص٤ (شيكولاتة) = ٢٤ كارت. باقي الصفحات تتضاف في CARDS بنفس الشكل.

srcBox: خلية الكارت بالشبكة (x,y,w,h بالنسبة المئوية). الخلايا مش متداخلة، فمفيش
بوكس بيحوي تاج سعر صف تاني.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'باسم ماركت'
SLUG = 'bassem-market/new-year-offers-cairo-branches'
DIR = 'magazines/' + SLUG
START, END = '2026-12-24', '2027-01-10'
SRC_WEB = 'https://www.wowdeals.me/eg/bassem-market/catalogs/new-year-offers-cairo-branches'
DATETEXT = 'من ٢٤ ديسمبر ٢٠٢٦ إلى ١٠ يناير ٢٠٢٧'

# شبكة الصفحة: ٣ أعمدة × ٣ صفوف، (x1, x2) و (y1, y2) بالنسبة المئوية
COL = [(1.0, 31.0), (33.0, 63.5), (65.5, 96.5)]
ROW = [(22.5, 48.0), (49.0, 74.0), (75.0, 99.5)]


def box(row, col):
    x1, x2 = COL[col - 1]
    y1, y2 = ROW[row - 1]
    return [x1, y1, round(x2 - x1, 1), round(y2 - y1, 1)]


SWEET = 'سكر وحلويات'

# (page, row, col, name, price, size, sizeValue, sizeUnit, category, packCount)
CARDS = [
    # ص٢ — شيكولاتة
    (2, 1, 1, 'كيت كات ٢ أصابع عرض ٤ ق', 64.90, '٢ × ١٧٫٧ جم', 35.4, 'g', SWEET, 2),
    (2, 1, 2, 'كادبوري شيكولاتة ميني ١٥٦ جم', 169.90, '١٥٦ جم', 156, 'g', SWEET, None),
    (2, 1, 3, 'ريتر سبورت شيكولاتة ١٠٠ جم', 161.90, '١٠٠ جم', 100, 'g', SWEET, None),
    (2, 2, 1, 'كيت كات ٤ أصابع عرض ٤ ق', 124.90, '', None, None, SWEET, None),
    (2, 2, 3, 'نستلة داماك شيكولاتة فستق ٦٠ جم', 164.90, '٦٠ جم', 60, 'g', SWEET, None),
    (2, 3, 1, 'كيت كات شيكولاتة دارك ٢ × ١٧٫٧ جم', 21.90, '٢ × ١٧٫٧ جم', 35.4, 'g', SWEET, 2),
    (2, 3, 2, 'كيت كات شانكي ٤٠ جم', 44.90, '٤٠ جم', 40, 'g', SWEET, None),
    (2, 3, 3, 'سويس فرو شيكولاتة دبي ٢٠٠ جم', 289.90, '٢٠٠ جم', 200, 'g', SWEET, None),
    # ص٣ — شيكولاتة
    (3, 1, 1, 'توبكس توين شيكولاتة ٥٠ جم', 39.90, '٥٠ جم', 50, 'g', SWEET, None),
    (3, 1, 2, 'ام اند ام ٤٥ جم', 41.90, '٤٥ جم', 45, 'g', SWEET, None),
    (3, 1, 3, 'توبكس شيكولاتة اكسترا ٧٥ جم', 69.90, '٧٥ جم', 75, 'g', SWEET, None),
    (3, 2, 1, 'مارس سنجل شيكولاتة ٤٠ جم', 44.90, '٤٠ جم', 40, 'g', SWEET, None),
    (3, 2, 2, 'جالكسي شيكولاتة ٣٦ جم', 38.90, '٣٦ جم', 36, 'g', SWEET, None),
    (3, 2, 3, 'سنيكرز شيكولاتة ٤٠ جم', 44.90, '٤٠ جم', 40, 'g', SWEET, None),
    (3, 3, 1, 'كادبوري شيكولاتة ٨٥ جم', 89.90, '٨٥ جم', 85, 'g', SWEET, None),
    (3, 3, 2, 'توبليرون باللوز دارك شيكولاتة ١٠٠ جم', 109.90, '١٠٠ جم', 100, 'g', SWEET, None),
    (3, 3, 3, 'كادبوري ديليت', 14.90, '', None, None, SWEET, None),
    # ص٤ — شيكولاتة
    (4, 1, 1, 'رفايللو ٣ قطعة', 49.90, '٣ قطع', 3, 'pcs', SWEET, None),
    (4, 1, 2, 'توبكس شيكولاتة تيراميسو ٤٦ جم', 39.90, '٤٦ جم', 46, 'g', SWEET, None),
    (4, 1, 3, 'كوكيز كلاسيك كوليكشن ٦٢٠ جم', 294.90, '٦٢٠ جم', 620, 'g', SWEET, None),
    (4, 2, 2, 'كيندر ترونكي ١٨ جم', 23.90, '١٨ جم', 18, 'g', SWEET, None),
    (4, 3, 1, 'نيوتيلا ١٨٠ جم', 149.90, '١٨٠ جم', 180, 'g', SWEET, None),
    (4, 3, 2, 'كيندر بوينو ١ قطعة', 46.90, '١ قطعة', 1, 'pcs', SWEET, None),
    (4, 3, 3, 'ناسو سبرد شيكولاتة ٣٧٥ جم', 184.90, '٣٧٥ جم', 375, 'g', SWEET, None),
]


def unit_bits(sizeUnit, sv, price):
    if not sizeUnit or not sv:
        return None, None, None
    if sizeUnit == 'g':
        return 'كجم', 'وزن', round(price / (sv / 1000.0), 2)
    if sizeUnit == 'pcs':
        return 'قطعة', 'عدد', round(price / sv, 2)
    return None, None, None


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%"]', '', name) + '|'


def rows():
    out = []
    for page, r, c, name, price, size, sv, su, cat, pack in CARDS:
        basis, utype, uprice = unit_bits(su, sv, price)
        p = 'p%02d' % page
        out.append({
            'id': 'bassem-ny-%s-%d%d' % (p, r, c),
            'store': STORE, 'name': name,
            'price': price,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'date', 'category': cat, 'image': '',
            'size': size, 'sizeValue': float(sv) if sv else None, 'sizeUnit': su,
            'unitBasis': basis, 'unitType': utype, 'unitPrice': uprice,
            'packCount': pack, 'alsoAt': [],
            'srcPage': '%s/%s' % (DIR, p), 'pageNo': page,
            'flyerFile': '%s/%s.jpg' % (DIR, p), 'srcBox': box(r, c), 'srcWeb': SRC_WEB,
            'printedDiscount': None, 'printedSavings': None,
            'discountCalc': None,
            'productKey': pkey(name),
        })
    return out


if __name__ == '__main__':
    rs = rows()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        add = [r for r in rs if r['id'] not in have]
        data.extend(add)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(add), len(data)))
    else:
        print('dry run: %d rows' % len(rs))
        for r in rs:
            print(r['id'], r['name'], '|', r['price'], '|', r['size'], '| unit', r['unitPrice'], '|', r['srcBox'])
