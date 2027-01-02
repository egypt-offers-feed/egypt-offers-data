#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""العثيم — رمضان كريم (٢٧ صفحة، ٣ يناير – ١٣ يناير ٢٠٢٧).
الدفعة ٣: ص٥ — عطارة وبقوليات (أرز ومكرونة وعدس وتوابل). التسميات مطبوعة فوق كل كارت، والعمود الأول تسميته تحت الكارت.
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

SINGLE = [1.0, 10.0, 98.0, 85.0]
P5C1A = [1.0, 8.0, 30.0, 29.0]
P5C1B = [1.0, 38.0, 30.0, 28.0]
P5C1C = [1.0, 67.0, 30.0, 28.0]
P5C2A = [32.0, 12.0, 32.0, 21.0]
P5C2B = [32.0, 34.0, 32.0, 21.0]
P5C2C = [32.0, 56.0, 32.0, 21.0]
P5C2D = [32.0, 78.0, 32.0, 19.0]
P5C3A = [66.0, 12.0, 32.0, 21.0]
P5C3B = [66.0, 34.0, 32.0, 21.0]
P5C3C = [66.0, 56.0, 32.0, 21.0]
P5C3D = [66.0, 78.0, 32.0, 19.0]

CAT = 'بقالة'
SPICE = 'معلبات وعطارة'
SPLIT2 = 'الكارت مطبوع بتسمية واحدة لصنفين — صف لكل واحد منهم'

# (page, suffix, name, size, price, old, packCount, sizeValue, sizeUnit, category, srcBox, sizeNote, printedDiscount)
CARDS = [
    (5, 'a', 'أرز بلدي عريض ١ كجم', '١ كجم', 28.95, None, None, 1.0, 'kg', CAT, P5C1A, '', None),
    (5, 'b', 'أرز بسمتي ذهبي ١ كجم', '١ كجم', 56.95, None, None, 1.0, 'kg', CAT, P5C1B, '', None),
    (5, 'c', 'مكرونة فاخر انواع ١ كجم', '١ كجم', 27.95, None, None, 1.0, 'kg', CAT, P5C1C, '', None),
    (5, 'd', 'عدس بجبة ٥٠٠ جم', '٥٠٠ جم', 22.95, None, None, 500.0, 'g', CAT, P5C2A, '', None),
    (5, 'e', 'لوبيا مستوردة ٥٠٠ جرام', '٥٠٠ جم', 31.95, None, None, 500.0, 'g', CAT, P5C2B, '', None),
    (5, 'f', 'شطة ناعمة ١٠٠ جرام', '١٠٠ جم', 9.95, None, None, 100.0, 'g', SPICE, P5C2C, '', None),
    (5, 'g', 'بصل بودر عالي الجودة ١٠٠ جرام', '١٠٠ جم', 9.95, None, None, 100.0, 'g', SPICE, P5C2D, SPLIT2, None),
    (5, 'h', 'توم بودر عالي الجودة ١٠٠ جرام', '١٠٠ جم', 9.95, None, None, 100.0, 'g', SPICE, P5C2D, SPLIT2, None),
    (5, 'i', 'عدس اصفر ٥٠٠ جم', '٥٠٠ جم', 25.95, None, None, 500.0, 'g', CAT, P5C3A, '', None),
    (5, 'j', 'ذرة فيشار ٢٥٠ جرام', '٢٥٠ جم', 12.95, None, None, 250.0, 'g', CAT, P5C3B, '', None),
    (5, 'k', 'فلفل اسود ناعم ١٠٠ جرام', '١٠٠ جم', 46.95, None, None, 100.0, 'g', SPICE, P5C3C, SPLIT2, None),
    (5, 'l', 'فلفل اسود حصى برازيلي ١٠٠ جرام', '١٠٠ جم', 46.95, None, None, 100.0, 'g', SPICE, P5C3C, SPLIT2, None),
    (5, 'm', 'خلطة فيجيتار عادي ٢٥٠ جرام', '٢٥٠ جم', 7.95, None, None, 250.0, 'g', SPICE, P5C3D, SPLIT2, None),
    (5, 'n', 'خلطة فيجيتار حار ٢٥٠ جرام', '٢٥٠ جم', 7.95, None, None, 250.0, 'g', SPICE, P5C3D, SPLIT2, None),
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
