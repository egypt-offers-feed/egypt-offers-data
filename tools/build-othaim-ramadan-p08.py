#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""العثيم — رمضان كريم (٢٧ صفحة، ٣ يناير – ١٣ يناير ٢٠٢٧).
الدفعة ٦: ص٨ — منتجات ألبان (حليب وزبادي وجبنة كريمي). التسمية تحت الكارت في العمود الأول وفوقه في العمودين ٢ و٣.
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

P8C1A = [1.0, 8.0, 30.0, 32.0]
P8C1B = [1.0, 42.0, 30.0, 30.0]
P8C1C = [1.0, 73.0, 30.0, 25.0]
P8C2A = [32.0, 12.0, 32.0, 16.0]
P8C2B = [32.0, 30.0, 32.0, 15.0]
P8C2C = [32.0, 47.0, 32.0, 15.0]
P8C2D = [32.0, 64.0, 32.0, 15.0]
P8C2E = [32.0, 81.0, 32.0, 16.0]
P8C3A = [66.0, 12.0, 32.0, 16.0]
P8C3B = [66.0, 30.0, 32.0, 15.0]
P8C3C = [66.0, 47.0, 32.0, 15.0]
P8C3D = [66.0, 64.0, 32.0, 15.0]
P8C3E = [66.0, 81.0, 32.0, 16.0]

DAIRY = 'ألبان وأجبان'
BUNDLE = 'بادج عدد العبوات على نفس المنتج بنكهات — باقة واحدة والمقاس مجموع'
SPLIT = 'الكارت مطبوع بأكتر من نكهة بالاسم — صف لكل نكهة'

# (page, suffix, name, size, price, old, packCount, sizeValue, sizeUnit, category, srcBox, sizeNote, printedDiscount)
CARDS = [
    (8, 'a', 'لبنيتا حليب كامل الدسم كيس ٤٥٠ مللي', '٤٥٠ مل', 23.95, 26.00, None, 450.0, 'ml', DAIRY, P8C1A, '', None),
    (8, 'b', 'المراعي زيادي طبيعي / ليت ٥٠٠ جم ٩+٣ هدية', '٥٠٠ جم ٩+٣ هدية', 90.95, 127.00, None, None, None, DAIRY, P8C1B, 'الكارت مطبوع «٩+٣ هدية» — عدد الأكواب الكلي مش واضح فمفيش سعر وحدة', None),
    (8, 'c', 'المراعي جبنة كريمي مطبوخ برطمان ٢٥٠ جرام', '٢٥٠ جم', 86.95, 111.00, None, 250.0, 'g', DAIRY, P8C1C, '', None),
    (8, 'd', 'عبور لاند فانزو حليب شيكولاتة / فراولة / موز ٢٠٠ مل × ٣', '٦٠٠ مل', 34.95, 41.00, 3, 600.0, 'ml', DAIRY, P8C2A, BUNDLE + ' (٣ عبوات × ٢٠٠ مل)', None),
    (8, 'e', 'دانون هاي برو مشروب انواع ٢٦٠ جم', '٢٦٠ جم', 65.95, 70.00, None, 260.0, 'g', DAIRY, P8C2B, '', None),
    (8, 'f', 'دانون زبادي طبيعي ٨٥ جم ١٢ كوب', '١٢ × ٨٥ جم', 86.95, 97.95, 12, 1020.0, 'g', DAIRY, P8C2C, '', None),
    (8, 'g', 'دانون هاي برو زبادي جريك انواع ١٠٠ جم', '١٠٠ جم', 47.95, 50.00, None, 100.0, 'g', DAIRY, P8C2D, '', None),
    (8, 'h', 'لمار حليب كامل الدسم ٢٠٠ مل × ٢', '٤٠٠ مل', 22.95, 28.00, 2, 400.0, 'ml', DAIRY, P8C3A, 'بادج عدد العبوات — المقاس مجموع (٢ عبوات × ٢٠٠ مل)', None),
    (8, 'i', 'المراعي حليب بالشيكولاتة / موز / فراولة ٢٠٠ مل × ٣', '٦٠٠ مل', 35.95, 48.00, 3, 600.0, 'ml', DAIRY, P8C3B, BUNDLE + ' (٣ عبوات × ٢٠٠ مل)', None),
    (8, 'j', 'يوجو مشروب زبادي انواع ٢٢٠ مل', '٢٢٠ مل', 29.95, 37.00, None, 220.0, 'ml', DAIRY, P8C3C, '', None),
    (8, 'k', 'لبنيتا زيادي طبيعي / فراولة ١٠٠ جم ٦ قطع', '٦ × ١٠٠ جم', 43.95, 56.00, 6, 600.0, 'g', DAIRY, P8C3D, BUNDLE, None),
    (8, 'l', 'المراعي زيادي يوناني فراولة ١٧٠ جم', '١٧٠ جم', 39.95, 50.00, None, 170.0, 'g', DAIRY, P8C3E, SPLIT, None),
    (8, 'm', 'المراعي زيادي يوناني توت ١٧٠ جم', '١٧٠ جم', 39.95, 50.00, None, 170.0, 'g', DAIRY, P8C3E, SPLIT, None),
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
