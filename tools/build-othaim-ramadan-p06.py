#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""العثيم — رمضان كريم (٢٧ صفحة، ٣ يناير – ١٣ يناير ٢٠٢٧).
الدفعة ٤: ص٦ — أجبان ومقبلات (لانشون ورنجة وزيتون وحلاوة). التسميات مطبوعة فوق كل كارت، والعمود الأول تحت الكارت.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'abdullah-alothaim-markets/ramadan-kareem'
DIR = 'magazines/abdullah-alothaim-markets/ramadan-kareem'
SRC = 'https://www.wowdeals.me/eg/abdullah-alothaim-markets/catalogs/ramadan-kareem'
STORE = 'العثيم'
START = '2027-01-03'
END = '2027-01-13'
DATE_TEXT = 'عروض رمضان كريم — ٣ يناير حتى ١٣ يناير ٢٠٢٧ (العثيم)'

PROMO = {}

P6C1A = [1.0, 8.0, 30.0, 32.0]
P6C1B = [1.0, 42.0, 30.0, 30.0]
P6C1C = [1.0, 73.0, 30.0, 25.0]
P6C2A = [32.0, 12.0, 32.0, 17.0]
P6C2B = [32.0, 34.0, 32.0, 16.0]
P6C2C = [32.0, 52.0, 32.0, 13.0]
P6C2D = [32.0, 66.0, 32.0, 13.0]
P6C2E = [32.0, 80.0, 32.0, 16.0]
P6C3A = [66.0, 12.0, 32.0, 17.0]
P6C3B = [66.0, 34.0, 32.0, 16.0]
P6C3C = [66.0, 52.0, 32.0, 13.0]
P6C3D = [66.0, 66.0, 32.0, 13.0]
P6C3E = [66.0, 80.0, 32.0, 16.0]

DELI = 'لحوم باردة'
FISH = 'أسماك'
PICK = 'مخللات وزيتون'
SWEET = 'سكر وحلويات'
SPLIT = 'الكارت مطبوع بأكتر من نوع بالاسم — صف لكل نوع'

# (page, suffix, name, size, price, old, packCount, sizeValue, sizeUnit, category, srcBox, sizeNote, printedDiscount)
CARDS = [
    (6, 'a', 'اطياب اللانشون سادة ٢٥٠ جم', '٢٥٠ جم', 71.95, 83.95, None, 250.0, 'g', DELI, P6C1A, SPLIT, None),
    (6, 'b', 'اطياب اللانشون بهار ٢٥٠ جم', '٢٥٠ جم', 71.95, 83.95, None, 250.0, 'g', DELI, P6C1A, SPLIT, None),
    (6, 'c', 'اطياب اللانشون زيتون ٢٥٠ جم', '٢٥٠ جم', 71.95, 83.95, None, 250.0, 'g', DELI, P6C1A, SPLIT, None),
    (6, 'd', 'اللحيمي صدور رومي حبش ٢٥٠ جم', '٢٥٠ جم', 99.95, 120.95, None, 250.0, 'g', DELI, P6C1B, '', None),
    (6, 'e', 'الفتح حلاوة سادة ٢٥٠ جم', '٢٥٠ جم', 29.95, 37.95, None, 250.0, 'g', SWEET, P6C1C, SPLIT, None),
    (6, 'f', 'الفتح حلاوة شيكولاتة ٢٥٠ جم', '٢٥٠ جم', 29.95, 37.95, None, 250.0, 'g', SWEET, P6C1C, SPLIT, None),
    (6, 'g', 'الفتح حلاوة سوداني ٢٥٠ جم', '٢٥٠ جم', 29.95, 37.95, None, 250.0, 'g', SWEET, P6C1C, SPLIT, None),
    (6, 'h', 'سمر مون رنجة مغلف', '١ كجم', 289.95, 310.00, None, 1.0, 'kg', FISH, P6C2A, '', None),
    (6, 'i', 'اللحيمي لحم بقري جاهز مدخن ٢٥٠ جم', '٢٥٠ جم', 109.95, 119.95, None, 250.0, 'g', DELI, P6C2B, '', None),
    (6, 'j', 'اللحيمي لانشون بقرى سادة ٢٥٠ جم', '٢٥٠ جم', 57.95, 65.00, None, 250.0, 'g', DELI, P6C2C, '', None),
    (6, 'k', 'حلواني سلامي بقرى جاف ٢٥٠ جم', '٢٥٠ جم', 111.95, 125.00, None, 250.0, 'g', DELI, P6C2D, '', None),
    (6, 'l', 'بصل بالخلطة مخلل ٢٥٠ جم', '٢٥٠ جم', 24.95, 31.95, None, 250.0, 'g', PICK, P6C2E, '', None),
    (6, 'm', 'سيد البلد رنجة سمك مدخن سوير', '١ كجم', 179.95, 210.00, None, 1.0, 'kg', FISH, P6C3A, '', None),
    (6, 'n', 'المراعي حبش ٢٥٠ جم', '٢٥٠ جم', 92.95, 107.95, None, 250.0, 'g', DELI, P6C3B, '', None),
    (6, 'o', 'المتحدة بسطرمة بلدي مقشر ٢٥٠ جم', '٢٥٠ جم', 153.95, 175.00, None, 250.0, 'g', DELI, P6C3C, '', None),
    (6, 'p', 'فريش فارم قشطة دجاج ٢٥٠ جم', '٢٥٠ جم', 109.95, 121.00, None, 250.0, 'g', DELI, P6C3D, '', None),
    (6, 'q', 'زيتون اخضر شرائح سادة ٢٥٠ جم', '٢٥٠ جم', 47.95, 53.00, None, 250.0, 'g', PICK, P6C3E, SPLIT, None),
    (6, 'r', 'زيتون اسمر شرائح سادة ٢٥٠ جم', '٢٥٠ جم', 47.95, 53.00, None, 250.0, 'g', PICK, P6C3E, SPLIT, None),
]

PAGES = {c[0] for c in CARDS}


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for card in CARDS:
        page, suf, name, size, price, old, pack, sval, sunit, cat, box = card[:11]
        note = card[11] if len(card) > 11 else ''
        pdisc = card[12] if len(card) > 12 else None
        row = {
            'id': 'oth-rk-p%02d%s' % (page, suf),
            'store': STORE,
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': cat,
            'size': size,
            'sizeValue': sval,
            'sizeUnit': sunit,
            'unitBasis': {'g': 'كجم', 'kg': 'كجم', 'ml': 'لتر', 'l': 'لتر', 'pcs': 'قطعة'}.get(sunit) if (sval and sunit) else None,
            'unitType': {'g': 'وزن', 'kg': 'وزن', 'ml': 'حجم', 'l': 'حجم', 'pcs': 'عدد'}.get(sunit) if (sval and sunit) else None,
            'unitPrice': (round(price / ({'g': sval / 1000.0, 'kg': sval, 'ml': sval / 1000.0, 'l': sval}.get(sunit, sval)), 2) if (sval and sunit and sval > 0) else None),
            'packCount': pack,
            'srcPage': '%s/p%02d' % (SLUG, page),
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'pageNo': page,
            'srcBox': box,
            'srcWeb': SRC,
            'image': '',
            'alsoAt': [],
            'spec': size,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'productKey': pkey(name, size),
        }
        if note:
            row['sizeNote'] = note
        if pdisc is not None:
            row['printedDiscount'] = pdisc
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        pages = set(PAGES)
        data = [r for r in data if not (str(r.get('id', '')).startswith('oth-rk-') and r.get('pageNo') in pages)]
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('rows %d' % len(rows))
