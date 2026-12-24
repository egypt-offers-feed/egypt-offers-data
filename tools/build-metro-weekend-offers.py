#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""مترو ماركت: weekend-offers — ٢٦ صفحة (٢٤–٢٦ ديسمبر ٢٠٢٦)، كارت واحد كبير في الصفحة.

ص١ الغلاف. ص٢–ص٢٦: ٢٥ منتج، كلهم بسعر وبسعر قديم مشطوب، مفيش بادج نسبة.
الأسماء والمقاسات مقروءة من الطباعة بالتكبير (ص١٦ سطرين، ص١٨ «٣٠ كبسول»، ص٢٣ «٥ × ٣٠ كبسول»).
البوكس: البانل الأبيض للكارت [8.3, 12.1, 85.5, 80.1] لكل الصفحات.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'مترو ماركت'
SLUG = 'metro/weekend-offers'
DIR = 'magazines/' + SLUG
START, END = '2026-12-24', '2026-12-26'
SRC_WEB = 'https://www.wowdeals.me/eg/metro-market-egypt/catalogs/weekend-offers'
DATETEXT = 'من ٢٤ إلى ٢٦ ديسمبر ٢٠٢٦'
BOX = [8.3, 12.1, 85.5, 80.1]

CHEESE = 'ألبان وأجبان'
OLIVE = 'معلبات وعطارة'
COFFEE = 'مشروبات'

# (page, name, price, oldPrice, size, sizeValue, sizeUnit, category, packCount)
CARDS = [
    (2, 'لانشون هانا فراخ ساده ٣٤٠ جرام', 64.99, 79.99, '٣٤٠ جم', 340, 'g', 'لحوم باردة', None),
    (3, 'بيراغي جينه ايطالي جرانا بدانو ٢٥٠ جرام', 228.25, 239.65, '٢٥٠ جم', 250, 'g', CHEESE, None),
    (4, 'جرانا بيراغي جينه ايطالي شرائح جرانا بدانو ٨٠ جرام', 69.99, 98.45, '٨٠ جم', 80, 'g', CHEESE, None),
    (5, 'جينه ايطالي جرانابادانو لوسبيشيو ٢٥٠ جرام', 278.25, 292.25, '٢٥٠ جم', 250, 'g', CHEESE, None),
    (6, 'جينه ايطالي جرانابادانو جراتيجيا ٢٠٠ جرام', 236.60, 248.40, '٢٠٠ جم', 200, 'g', CHEESE, None),
    (7, 'جرانا بيراغي جينه ايطالي مبشورة جرانا بدانو ٥٠ جرام', 49.99, 62.60, '٥٠ جم', 50, 'g', CHEESE, None),
    (8, 'جينه ايطالي جرانا بدانو بيراغي سناك ١٠٠ جرام', 118.30, 124.20, '١٠٠ جم', 100, 'g', CHEESE, None),
    (9, 'جينه ايطالي جرانا بدانو بيراغين ٢٥٠ جرام', 285.75, 300.00, '٢٥٠ جم', 250, 'g', CHEESE, None),
    (10, 'بطاطس شنطة مافا ٤ كيلو', 99.99, 114.99, '٤ كيلو', 4, 'kg', 'خضار وفاكهة', None),
    (11, 'زيتون يوناني كلاماتا جامبو ٢٥٠ جرام', 92.50, 118.63, '٢٥٠ جم', 250, 'g', OLIVE, None),
    (12, 'زيتون يوناني كلاماتا مخلل اكسترا جامبو ٢٥٠ جرام', 106.25, 138.88, '٢٥٠ جم', 250, 'g', OLIVE, None),
    (13, 'زيتون كلاماتا اكسترا جامبو يوناني ٢٥٠ جرام', 100.00, 124.44, '٢٥٠ جم', 250, 'g', OLIVE, None),
    (14, 'زيتون كلاماتا جاينت يوناني ٢٥٠ جرام', 100.00, 144.88, '٢٥٠ جم', 250, 'g', OLIVE, None),
    (15, 'زيتون اخضر يوناني محشو حوص فلفل احمر ٢٥٠ جرام', 100.00, 138.88, '٢٥٠ جم', 250, 'g', OLIVE, None),
    (16, 'زيتون اخضر يوناني مخلل اطلس ٢٥٠ جرام', 95.25, 110.00, '٢٥٠ جم', 250, 'g', OLIVE, None),
    (17, 'زيتون يوناني كلاماتا كولسال ٢٥٠ جرام', 107.50, 136.00, '٢٥٠ جم', 250, 'g', OLIVE, None),
    (18, 'نيكولا قهوة بوكاج ٣٠ كبسول', 349.99, 399.99, '٣٠ كبسول', 30, 'pcs', COFFEE, None),
    (19, 'نيكولا قهوة بدون كافين - بيرو ١٠ كبسول', 184.99, 209.99, '١٠ كبسول', 10, 'pcs', COFFEE, None),
    (20, 'نيكولا قهوة روسي - برازيل ١٠ كبسول', 164.99, 175.00, '١٠ كبسول', 10, 'pcs', COFFEE, None),
    (21, 'نيكولا قهوة الو بيرس إنكوربادو - روسي - موندي ٣٠ كبسول', 354.99, 399.99, '٣٠ كبسول', 30, 'pcs', COFFEE, None),
    (22, 'نيكولا قهوة بوكاج ١٠ كبسول توافق نسبرسو', 164.99, 175.00, '١٠ كبسول', 10, 'pcs', COFFEE, None),
    (23, 'نيكولا الو بيرس إنتنسو سي إن بي ٥ × ٣٠ كبسول', 359.99, 449.99, '٥ × ٣٠ كبسول', 150, 'pcs', COFFEE, 5),
    (24, 'نيكولا قهوة موندي ١٠ كبسول توافق نسبرسو', 164.99, 175.00, '١٠ كبسول', 10, 'pcs', COFFEE, None),
    (25, 'نيكولا قهوة روسي - بوكاج - سيلكتو اسبريسو ٢٥٠ جرام', 194.99, 249.99, '٢٥٠ جم', 250, 'g', COFFEE, None),
    (26, 'نيكولا قهوة الو بيرس عربي - انتنسو - انكوربادو - بدون كافين ١٠ كبسول', 159.99, 199.99, '١٠ كبسول', 10, 'pcs', COFFEE, None),
]


def unit_bits(sizeUnit, sv, price):
    if sizeUnit == 'g':
        return 'كجم', 'وزن', round(price / (sv / 1000.0), 2)
    if sizeUnit == 'kg':
        return 'كجم', 'وزن', round(price / sv, 2)
    if sizeUnit == 'ml':
        return 'لتر', 'حجم', round(price / (sv / 1000.0), 2)
    if sizeUnit == 'l':
        return 'لتر', 'حجم', round(price / sv, 2)
    if sizeUnit == 'pcs':
        return 'قطعة', 'عدد', round(price / sv, 2)
    return None, None, None


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%"]', '', name) + '|'


def rows():
    out = []
    for page, name, price, old, size, sv, su, cat, pack in CARDS:
        basis, utype, uprice = unit_bits(su, sv, price)
        p = 'p%02d' % page
        out.append({
            'id': 'metro-wo-%s-01' % p,
            'store': STORE, 'name': name,
            'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'date', 'category': cat, 'image': '',
            'size': size, 'sizeValue': float(sv), 'sizeUnit': su,
            'unitBasis': basis, 'unitType': utype, 'unitPrice': uprice,
            'packCount': pack, 'alsoAt': [],
            'srcPage': '%s/%s' % (DIR, p), 'pageNo': page,
            'flyerFile': '%s/%s.jpg' % (DIR, p), 'srcBox': BOX, 'srcWeb': SRC_WEB,
            'printedDiscount': None, 'printedSavings': round(old - price, 2),
            'discountCalc': round((old - price) * 100.0 / old, 1),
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
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'],
                  r['sizeValue'], r['sizeUnit'], '| unit', r['unitPrice'], '|', r['category'])
