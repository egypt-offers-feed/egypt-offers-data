#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""العثيم — رمضان كريم (٢٧ صفحة، ٣ يناير – ١٣ يناير ٢٠٢٧).
الدفعة ١: الغلاف ص١ + صفحة اللحوم ص٢ (كلها «للكيلو»).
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

PROMO = {1: 'غلاف: كرتونة رمضان (باقة) — بدون سعر مفرد مطبوع'}

SINGLE = [1.0, 10.0, 98.0, 85.0]
R1L = [1.0, 48.0, 32.0, 24.0]
R1M = [34.0, 48.0, 32.0, 24.0]
R1R = [67.0, 48.0, 31.0, 24.0]
R2L = [1.0, 73.0, 32.0, 23.0]
R2M = [34.0, 73.0, 32.0, 23.0]
R2R = [67.0, 73.0, 31.0, 23.0]

# (page, suffix, name, size, price, old, packCount, sizeValue, sizeUnit, category, srcBox, sizeNote, printedDiscount)
CARDS = [
    (1, 'a', 'العابد بط مجمد', 'وزن', 119.95, 127.95, None, None, None, 'لحوم ودواجن وأسماك', R1L, 'بطبوع «BEST PRICE» بدون نسبة', None),
    (1, 'b', 'وادي فود دجاج مجمد ١٠٠٠/١١٠٠ جم', '١٠٠٠/١١٠٠ جم', 156.95, 170.95, None, None, None, 'لحوم ودواجن وأسماك', R1M, 'وزنين مطبوعين على الكارت — من غير سعر وحدة', None),
    (1, 'c', 'جهينة حليب كامل الدسم ١ لتر', '١ لتر', 49.95, 57.00, None, 1.0, 'l', 'ألبان وأجبان', R1R, '', 12),
    (1, 'd', 'الساعة أرز ٥ كيلو', '٥ كيلو', 179.95, 200.00, None, 5.0, 'kg', 'بقالة', R2L, '', 10),
    (1, 'e', 'توليدو تونة قطع ١٤٠ جم', '١٤٠ جم', 44.95, 55.00, None, 140.0, 'g', 'معلبات وعطارة', R2M, '', 18),
    (1, 'f', 'حلوة زيت خليط ٤٫٥ لتر', '٤٫٥ لتر', 399.95, 430.00, None, 4.5, 'l', 'بقالة', R2R, 'بطبوع «BEST PRICE» بدون نسبة', None),
    (2, 'a', 'سجق / برجر كندوز فريش', '١ كجم', 419.95, 445.00, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, 'مطبوع «للكيلو»', None),
    (2, 'b', 'مفروم كندوز اقتصادي', '١ كجم', 429.95, 450.00, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, 'مطبوع «للكيلو»', None),
    (2, 'c', 'كفتة كندوز', '١ كجم', 414.95, 445.00, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, 'مطبوع «للكيلو»', None),
    (2, 'd', 'كباب حلة / موزة كندوز', '١ كجم', 509.95, 525.00, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, 'مطبوع «للكيلو»', None),
    (2, 'e', 'شيش طاووق متبل', '١ كجم', 214.95, 255.00, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, 'مطبوع «للكيلو»', None),
    (2, 'f', 'مكعبات كندوز خضار', '١ كجم', 469.95, 475.00, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, 'مطبوع «للكيلو»', None),
    (2, 'g', 'بط طازج', '١ كجم', 129.95, 145.00, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, 'مطبوع «للكيلو»', None),
    (2, 'h', 'وراك دجاج طازج', '١ كجم', 104.95, 120.00, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, 'مطبوع «للكيلو»', None),
    (2, 'i', 'وراك رومي طازج', '١ كجم', 159.95, 175.00, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE, 'مطبوع «للكيلو»', None),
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
