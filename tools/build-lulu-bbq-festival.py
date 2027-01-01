#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""لولو — «BBQ Festival / مهرجان المشويات»: ٥ صفحات، ٢١ صف.

من ٢ حتى ٩ يناير ٢٠٢٧. كل صفحة شبكة كروت: ص١–ص٤ كارتين في الصف (٢×٢)،
وص٥ فيها كارتين فوق و٣ تحت. الكارت المطبوع هو مصدر الحقيقة.

ملاحظات الحساب:
- ص٢ «أوراك دجاج متبلة» البادج المطبوع ١٩٪ والحساب من السعرين ١٤٫٨٪ (فرق ٤ نقاط)
  → printedDiscount فاضي.
- ص٥ «شيش طاووق مشوي ٢٥٠ جم» البادج المطبوع ٣٢٪ والحساب ٢٩٫٣٪ (فرق ٢٫٧ نقطة)
  → printedDiscount فاضي.
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'bbq-festival'
DIR = 'magazines/lulu/' + SLUG
KEY = 'lulu/' + SLUG
URL = 'https://www.wowdeals.me/eg/lulu/catalogs/bbq-festival'
START, END = '2027-01-02', '2027-01-09'
DATE_TEXT = 'مهرجان المشويات — من ٢ حتى ٩ يناير ٢٠٢٧'
STORE = 'لولو'


def g2(col, row, bottom=93.0, top=35.0, mid=64.3):
    xs = [(4.2, 47.4), (50.0, 96.0)]
    ys = [(top, mid), (mid, bottom)]
    x0, x1 = xs[col]
    y0, y1 = ys[row]
    return [round(x0, 1), round(y0, 1), round(x1 - x0, 1), round(y1 - y0, 1)]


def p5row2(col):
    xs = [(4.2, 34.5), (35.5, 66.0), (67.0, 96.0)]
    x0, x1 = xs[col]
    return [round(x0, 1), 64.3, round(x1 - x0, 1), round(94.5 - 64.3, 1)]


# name, printed, price, old, badge, page, box, category, size, sizeValue, sizeUnit, unitBasis, unitType, packCount, note
ROWS = [
    ('لحمة بقري ستيك بلدي للشواء ١ كجم', 'Local Beef Steak BBQ 1kg', 499.00, 589.00, 15, 1, g2(0, 0), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('شاورما لحم بقري بلدي للشواء ١ كجم', 'Local Beef Shawarma BBQ 1kg', 499.00, 585.00, 15, 1, g2(1, 0), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('شيش كباب لحم بقري بلدي للشواء ١ كجم', 'Local Beef Shish Kebab BBQ 1kg', 499.00, 589.00, 15, 1, g2(0, 1), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('إسكالوب لحم بقري بلدي للشواء ١ كجم', 'Local Beef Escalope BBQ 1kg', 520.00, 589.00, 12, 1, g2(1, 1), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),

    ('أضلاع لحم بقري بلدي للشواء ١ كجم', 'Local Beef Beef Ribs BBQ 1kg', 520.00, 589.00, 12, 2, g2(0, 0), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('برجر أو كفتة بلدي ١ كجم', 'Baladi Beef Burger /Kofta 1kg', 399.95, 449.00, 11, 2, g2(1, 0), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('أوراك دجاج متبلة ١ كجم', 'Marinated Chicken Leg 1kg', 115.00, 135.00, None, 2, g2(0, 1), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None,
     'البادج المطبوع ١٩٪ والحساب من السعرين ١٤٫٨٪ → النسبة مش مطبوعة على الصف'),
    ('شاورما دجاج متبلة ١ كجم', 'Chicken Shawarma 1kg', 259.00, 320.00, 19, 2, g2(1, 1), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),

    ('شيش طاووق متبل ١ كجم', 'Marinated Chicken Shish Tawook 1kg', 199.95, 279.00, 28, 3, g2(0, 0), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('برجر دجاج ١ كجم', 'Chicken Burger 1 kg', 245.00, None, None, 3, g2(1, 0), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('كفتة دجاج ١ كجم', 'Chicken Kofta 1 kg', 245.00, None, None, 3, g2(0, 1), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('سجق دجاج ١ كجم', 'Chicken Sausage 1 kg', 245.00, None, None, 3, g2(1, 1), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),

    ('سجق دجاج حار ١ كجم', 'Chicken Spicy Sausage 1 kg', 245.00, None, None, 4, g2(0, 0, 94.5, mid=66.0), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('أجنحة دجاج متبلة ١ كجم', 'Chicken Marinated Wings 1 kg', 115.00, None, None, 4, g2(1, 0, 94.5, mid=66.0), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('دجاج بالبقسمات بدون عظم ١ كجم', 'Chicken Breaded Boneless 1kg', 249.00, None, None, 4, g2(0, 1, 94.0), 'لحوم ودواجن', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('سمك بلطي متبل ١ كجم', 'Tilapia Fish Marinated (Arabic) 1k', 95.00, None, None, 4, g2(1, 1, 94.0), 'أسماك', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),

    ('سمك بوري متبل ١ كجم', 'Mullet Fish Marinated (Arabic) 1k', 180.00, None, None, 5, g2(0, 0, mid=66.0), 'أسماك', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, ''),
    ('سلمون ستيك ٢٥٠ جم', 'Salmon Steak 250 gm', 179.95, 210.00, 14, 5, g2(1, 0, mid=66.0), 'أسماك', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, ''),
    ('كفتة مشوية ٢٥٠ جم', 'Grilled Beef Kofta 250gm', 110.00, 145.00, 24, 5, p5row2(0), 'مأكولات طازجة', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None, ''),
    ('فراخ مشوية توم و ليمون و أعشاب', 'Grilled Chicken Garlic, Lemon&Herbs', 229.95, 299.00, 23, 5, p5row2(1), 'مأكولات طازجة', '', None, None, None, None, None,
     'الكارت من غير وزن مطبوع → المقاس فاضي'),
    ('شيش طاووق مشوي ٢٥٠ جم', 'Grilled Sheesh Tawook 250gm', 99.00, 140.00, None, 5, p5row2(2), 'مأكولات طازجة', '٢٥٠ جم', 250, 'g', 'كجم', 'وزن', None,
     'البادج المطبوع ٣٢٪ والحساب من السعرين ٢٩٫٣٪ → النسبة مش مطبوعة على الصف'),
]


def build():
    out, seen = [], {}
    for (name, printed, price, old, badge, page, box, cat, size,
         sval, sunit, basis, utype, pack, note) in ROWS:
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
        row['id'] = 'lulu-bbq-p%02d-%02d' % (page, seen[page])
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
        row['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        if note:
            row['sizeNote'] = note
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('lulu-bbq-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)))
    else:
        for r in rows:
            print('%s %-44s %8.2f / %-9s %-10s unit=%-8s disc=%s' % (
                r['id'], r['name'][:42], r['price'], r['oldPrice'], r['size'],
                r['unitPrice'], r['printedDiscount']))
        print('rows', len(rows))
