#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر إيجل — عروض رأس السنة (٤٧ صفحة، ٣١ ديسمبر ٢٠٢٦ – ٧ يناير ٢٠٢٧). كارت واحد لكل صفحة.
الدفعة ١: ص٢–ص١٧. سعر قديم مطبوع بـ«بدل». الصفحات اللي مطبوع فيها «وزن» بدون رقم = مقاس «وزن» بدون سعر وحدة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'hyper-eagle/new-year-savings'
DIR = 'magazines/hyper-eagle/new-year-savings'
SRC = 'https://www.wowdeals.me/eg/hyper-eagle/catalogs/new-year-savings'
STORE = 'هايبر إيجل'
START = '2026-12-31'
END = '2027-01-07'
DATE_TEXT = 'عروض رأس السنة — ٣١ ديسمبر ٢٠٢٦ حتى ٧ يناير ٢٠٢٧ (هايبر إيجل)'

PROMO = {1: 'غلاف: خصومات ٢٠٢٧٪'}

SINGLE = [1.0, 10.0, 98.0, 85.0]

# (page, suffix, name, size, price, old, packCount, sizeValue, sizeUnit, category, srcBox)
CARDS = [
    (2,  '', 'رومي وسط ٢٥٠ جم', '٢٥٠ جم', 82.50, 87.50, None, 250.0, 'g', 'أجبان', SINGLE),
    (3,  '', 'رومي بطارخ ٢٥٠ جم', '٢٥٠ جم', 94.99, 100.00, None, 250.0, 'g', 'أجبان', SINGLE),
    (4,  '', 'بسطرمة بلدي بالثوم ٢٥٠ جم', '٢٥٠ جم', 99.99, 110.00, None, 250.0, 'g', 'لحوم ودواجن وأسماك', SINGLE),
    (5,  '', 'لانشون حلواني', 'وزن', 319.99, 330.00, None, None, None, 'لحوم ودواجن وأسماك', SINGLE),
    (6,  '', 'لانشون أطياب', 'وزن', 274.99, 295.00, None, None, None, 'لحوم ودواجن وأسماك', SINGLE),
    (7,  '', 'الأصدقاء جبنة نباتي ملح خفيف', 'وزن', 99.99, 125.00, None, None, None, 'أجبان', SINGLE),
    (8,  '', 'الأصدقاء جبنة طبيعي ملح خفيف', 'وزن', 164.99, 185.00, None, None, None, 'أجبان', SINGLE),
    (9,  '', 'جبنة براميلي', 'وزن', 169.99, 180.00, None, None, None, 'أجبان', SINGLE),
    (10, '', 'ريانه جبنة فيتا بالقشطة ١ كجم', '١ كجم', 129.99, 140.00, None, 1.0, 'kg', 'أجبان', SINGLE),
    (11, '', 'زبدة اوكراني', 'وزن', 99.99, 110.00, None, None, None, 'أجبان', SINGLE),
    (12, '', 'طحينة خام', 'وزن', 99.99, None, None, None, None, 'بقالة', SINGLE),
    (13, '', 'ميكس مكسرات ٢٥٠ جم', '٢٥٠ جم - لوز وفستق وكاجو وعين جمل', 174.99, None, None, 250.0, 'g', 'بقالة', SINGLE),
    (14, '', 'شيكولاتة تيبيس', 'وزن', 164.99, 180.00, None, None, None, 'سكر وحلويات', SINGLE),
    (15, '', 'فارمسية ألوان / شيكولاتة', 'وزن', 109.99, 120.00, None, None, None, 'سكر وحلويات', SINGLE),
    (16, '', 'ذرة فشار', 'وزن', 49.99, None, None, None, None, 'بقالة', SINGLE),
    (17, '', 'ترمس', 'وزن', 69.99, 80.00, None, None, None, 'بقالة', SINGLE),
]

PAGES = {c[0] for c in CARDS}


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, suf, name, size, price, old, pack, sval, sunit, cat, box in CARDS:
        row = {
            'id': 'he-nys-p%02d%s' % (page, suf),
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
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        pages = set(PAGES)
        data = [r for r in data if not (str(r.get('id', '')).startswith('he-nys-') and r.get('pageNo') in pages)]
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('rows %d' % len(rows))
