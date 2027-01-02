#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""العثيم — رمضان كريم (٢٧ صفحة، ٣ يناير – ١٣ يناير ٢٠٢٧).
الدفعة ٢: ص٣ + ص٤ — ياميش رمضان (تمر وبلح ومكسرات). التسميات في ص٣/ص٤ مطبوعة فوق كل كارت (ما عدا العمود الأول في ص٣/ص٤ فتحت الكارت).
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
P3C1A = [1.0, 14.0, 30.0, 30.0]
P3C1B = [1.0, 46.0, 30.0, 22.0]
P3C1C = [1.0, 70.0, 30.0, 22.0]
P3C2A = [32.0, 14.0, 32.0, 16.0]
P3C2B = [32.0, 31.0, 32.0, 16.0]
P3C2C = [32.0, 48.0, 32.0, 16.0]
P3C2D = [32.0, 65.0, 32.0, 28.0]
P3C3A = [66.0, 14.0, 32.0, 16.0]
P3C3B = [66.0, 31.0, 32.0, 16.0]
P3C3C = [66.0, 48.0, 32.0, 16.0]
P3C3D = [66.0, 65.0, 32.0, 28.0]
P4C1A = [1.0, 14.0, 30.0, 22.0]
P4C1B = [1.0, 38.0, 30.0, 22.0]
P4C1C = [1.0, 62.0, 30.0, 22.0]
P4C2A = [32.0, 14.0, 32.0, 16.0]
P4C2B = [32.0, 31.0, 32.0, 16.0]
P4C2C = [32.0, 48.0, 32.0, 16.0]
P4C2D = [32.0, 65.0, 32.0, 16.0]
P4C2E = [32.0, 82.0, 32.0, 14.0]
P4C3A = [66.0, 14.0, 32.0, 16.0]
P4C3B = [66.0, 31.0, 32.0, 16.0]
P4C3C = [66.0, 48.0, 32.0, 16.0]
P4C3D = [66.0, 65.0, 32.0, 16.0]
P4C3E = [66.0, 82.0, 32.0, 14.0]

CAT = 'ياميش ومكسرات'

# (page, suffix, name, size, price, old, packCount, sizeValue, sizeUnit, category, srcBox, sizeNote, printedDiscount)
CARDS = [
    (3, 'a', 'الطحان تمر سادة ٧٠٠ جم + ١', '١٫٤ كجم', 129.95, None, None, 1400.0, 'g', CAT, P3C1A, 'الكارت مطبوع ٧٠٠ جرام وعليه عبوة زيادة ٧٠٠ جرام — العبوة الزيادة داخلة في المقاس', None),
    (3, 'b', 'الطحان تمر سادة ٧٠٠ جرام', '٧٠٠ جم', 94.95, None, None, 700.0, 'g', CAT, P3C2A, '', None),
    (3, 'c', 'توليدو تمر ٦٥٠ جم', '٦٥٠ جم', 54.95, None, None, 650.0, 'g', CAT, P3C3A, '', None),
    (3, 'd', 'تمر سكري رطب سعودي ٢٥٠ جم', '٢٥٠ جم', 39.95, None, None, 250.0, 'g', CAT, P3C2B, '', None),
    (3, 'e', 'بلح ٧٠٠ جرام', '٧٠٠ جم', 19.95, None, None, 700.0, 'g', CAT, P3C3B, '', None),
    (3, 'f', 'المهران تمر ٧٠٠ جرام', '٧٠٠ جم', 49.95, None, None, 700.0, 'g', CAT, P3C1B, '', None),
    (3, 'g', 'بلح سكوتي فاخر اكيلو', '١ كجم', 49.95, None, None, 1.0, 'kg', CAT, P3C2C, '', None),
    (3, 'h', 'بلح عينات فاخر اسواني وزن', 'وزن', 44.95, None, None, None, None, CAT, P3C2D, '', None),
    (3, 'i', 'المهران شامية معبا ١ كجم', '١ كجم', 28.45, None, None, 1.0, 'kg', CAT, P3C3C, '', None),
    (3, 'j', 'توليدو كركديه ٢٥٠ جرام', '٢٥٠ جم', 99.95, None, None, 250.0, 'g', CAT, P3C3D, '', None),
    (3, 'k', 'توليدو تمر هندي ٣٠٠ جم', '٣٠٠ جم', 51.95, None, None, 300.0, 'g', CAT, P3C1C, '', None),
    (4, 'a', 'قراصيا ١٠٠ جرام', '١٠٠ جم', 51.95, None, None, 100.0, 'g', CAT, P4C1A, '', None),
    (4, 'b', 'مشمشية ١٠٠ جرام', '١٠٠ جم', 84.95, None, None, 100.0, 'g', CAT, P4C1B, '', None),
    (4, 'c', 'جوز هند كامل الدسم ٢٥٠ جرام', '٢٥٠ جم', 49.95, None, None, 250.0, 'g', CAT, P4C1C, '', None),
    (4, 'd', 'عين جمل مقشر انصاف ١٠٠ جرام', '١٠٠ جم', 64.95, None, None, 100.0, 'g', CAT, P4C2A, '', None),
    (4, 'e', 'فستق محمص ١٠٠ جرام', '١٠٠ جم', 134.95, None, None, 100.0, 'g', CAT, P4C2B, '', None),
    (4, 'f', 'فول سوداني مقشر ٢٥٠ جرام', '٢٥٠ جم', 34.95, None, None, 250.0, 'g', CAT, P4C2C, '', None),
    (4, 'g', 'زيب السبيرو ٢٥٠ جرام', '٢٥٠ جم', 47.95, None, None, 250.0, 'g', CAT, P4C2D, '', None),
    (4, 'h', 'قمر الدين مصري ٤٠٠ جرام', '٤٠٠ جم', 24.95, None, None, 400.0, 'g', CAT, P4C2E, '', None),
    (4, 'i', 'بندق مقشر ١٠٠ جرام', '١٠٠ جم', 79.95, None, None, 100.0, 'g', CAT, P4C3A, '', None),
    (4, 'j', 'كاجو محمص ١٠٠ جرام (٢٤٠-٣٠٠)', '١٠٠ جم', 88.95, None, None, 100.0, 'g', CAT, P4C3B, 'الكارت مطبوع عليه مقاس الحبة ٢٤٠-٣٠٠ والوزن ١٠٠ جرام', None),
    (4, 'k', 'لوز قلب نيّء ١٠٠ جرام (٢٧/٣٠)', '١٠٠ جم', 71.95, None, None, 100.0, 'g', CAT, P4C3C, 'الكارت مطبوع عليه ٢٧/٣٠ (مقاس الحبة) والوزن ١٠٠ جرام', None),
    (4, 'l', 'تين مجفف ٢٥٠ جرام', '٢٥٠ جم', 144.95, None, None, 250.0, 'g', CAT, P4C3D, '', None),
    (4, 'm', 'زيب ذهبي ٢٥٠ جرام', '٢٥٠ جم', 61.95, None, None, 250.0, 'g', CAT, P4C3E, '', None),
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
