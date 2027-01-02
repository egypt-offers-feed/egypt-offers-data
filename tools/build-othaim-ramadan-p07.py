#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""العثيم — رمضان كريم (٢٧ صفحة، ٣ يناير – ١٣ يناير ٢٠٢٧).
الدفعة ٥: ص٧ — أجبان (فلمنك وشيدر وفيتا وقريش وكيري). التسميات فوق كل كارت، والعمود الأول تحت الكارت.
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

P7C1A = [1.0, 8.0, 30.0, 32.0]
P7C1B = [1.0, 42.0, 30.0, 30.0]
P7C1C = [1.0, 73.0, 30.0, 25.0]
P7C2A = [32.0, 12.0, 32.0, 15.0]
P7C2B = [32.0, 30.0, 32.0, 15.0]
P7C2C = [32.0, 48.0, 32.0, 15.0]
P7C2D = [32.0, 66.0, 32.0, 14.0]
P7C2E = [32.0, 82.0, 32.0, 15.0]
P7C3A = [66.0, 12.0, 32.0, 15.0]
P7C3B = [66.0, 30.0, 32.0, 15.0]
P7C3C = [66.0, 48.0, 32.0, 15.0]
P7C3D = [66.0, 66.0, 32.0, 14.0]
P7C3E = [66.0, 82.0, 32.0, 15.0]

DAIRY = 'ألبان وأجبان'
SPLIT = 'الكارت مطبوع بأكتر من نوع بالاسم — صف لكل نوع'

# (page, suffix, name, size, price, old, packCount, sizeValue, sizeUnit, category, srcBox, sizeNote, printedDiscount)
CARDS = [
    (7, 'a', 'فريكو فلمنك ٢٥٠ جم', '٢٥٠ جم', 162.95, 192.95, None, 250.0, 'g', DAIRY, P7C1A, '', None),
    (7, 'b', 'تشيزا جبن فلمنك ٢٥٠ جم', '٢٥٠ جم', 115.95, 129.95, None, 250.0, 'g', DAIRY, P7C1B, '', None),
    (7, 'c', 'ماينز جبن جودة سادة ٢٥٠ جم', '٢٥٠ جم', 118.95, 140.95, None, 250.0, 'g', DAIRY, P7C1C, '', None),
    (7, 'd', 'جبنة ريكفور جوربيت مستورد ٢٥٠ جم', '٢٥٠ جم', 139.95, 175.00, None, 250.0, 'g', DAIRY, P7C2A, '', None),
    (7, 'e', 'زبدة نيوزلاندي مستورد ٢٥٠ جم', '٢٥٠ جم', 142.95, 175.00, None, 250.0, 'g', DAIRY, P7C2B, '', None),
    (7, 'f', 'شرايبة جبن براميلى سادة ٢٥٠ جم', '٢٥٠ جم', 42.95, 50.95, None, 250.0, 'g', DAIRY, P7C2C, SPLIT, None),
    (7, 'g', 'شرايبة جبن براميلى فلفل ٢٥٠ جم', '٢٥٠ جم', 42.95, 50.95, None, 250.0, 'g', DAIRY, P7C2C, SPLIT, None),
    (7, 'h', 'هالي جبنة فيتا ٢٥٠ جم', '٢٥٠ جم', 22.95, 26.95, None, 250.0, 'g', DAIRY, P7C2D, SPLIT, None),
    (7, 'i', 'هالي جبنة براميلى ٢٥٠ جم', '٢٥٠ جم', 22.95, 26.95, None, 250.0, 'g', DAIRY, P7C2D, SPLIT, None),
    (7, 'j', 'هالي جبنة اسطنبولي ٢٥٠ جم', '٢٥٠ جم', 22.95, 26.95, None, 250.0, 'g', DAIRY, P7C2D, SPLIT, None),
    (7, 'k', 'جبن كيري سادة ٢٥٠ جم', '٢٥٠ جم', 33.95, 39.95, None, 250.0, 'g', DAIRY, P7C2E, SPLIT, None),
    (7, 'l', 'جبن كيري بسطرمة ٢٥٠ جم', '٢٥٠ جم', 33.95, 39.95, None, 250.0, 'g', DAIRY, P7C2E, SPLIT, None),
    (7, 'm', 'جبن كيري شيدر ٢٥٠ جم', '٢٥٠ جم', 33.95, 39.95, None, 250.0, 'g', DAIRY, P7C2E, SPLIT, None),
    (7, 'n', 'جبن كيري رومى ٢٥٠ جم', '٢٥٠ جم', 33.95, 39.95, None, 250.0, 'g', DAIRY, P7C2E, SPLIT, None),
    (7, 'o', 'تشيزا جبن شيدر انواع ٢٥٠ جم', '٢٥٠ جم', 71.95, 84.95, None, 250.0, 'g', DAIRY, P7C3A, '', None),
    (7, 'p', 'جبن شيدر اصفر مستورد ٢٥٠ جم', '٢٥٠ جم', 104.95, 125.00, None, 250.0, 'g', DAIRY, P7C3B, '', None),
    (7, 'q', 'البركة جبن قريش ٢٥٠ جم', '٢٥٠ جم', 31.95, 37.95, None, 250.0, 'g', DAIRY, P7C3C, '', None),
    (7, 'r', 'هالي مش ٢٥٠ جم', '٢٥٠ جم', 14.95, 18.95, None, 250.0, 'g', DAIRY, P7C3D, '', None),
    (7, 's', 'هالي جبن قريش تحايش ٢٥٠ جم', '٢٥٠ جم', 19.95, 23.95, None, 250.0, 'g', DAIRY, P7C3E, '', None),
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
