#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر إيجل — عروض الضربة الأخيرة (٣٢ صفحة، ٢٨–٣١ ديسمبر ٢٠٢٦)."""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'hyper-eagle/year-end-final-offers'
DIR = 'magazines/hyper-eagle/year-end-final-offers'
SRC = 'https://www.wowdeals.me/eg/hyper-eagle/catalogs/year-end-final-offers'
STORE = 'هايبر إيجل'
START = '2026-12-28'
END = '2026-12-31'
DATE_TEXT = 'عروض الضربة الأخيرة — حتى ٣١ ديسمبر ٢٠٢٦ (هايبر إيجل)'

PROMO = {1: 'غلاف: عروض الضربة الأخيرة'}

SINGLE = [1.0, 10.0, 98.0, 85.0]
RT = [5.0, 55.0, 93.0, 13.0]
RB = [5.0, 70.0, 93.0, 13.0]

# (page, suffix, name, size, price, old, packCount, sizeValue, sizeUnit, category, srcBox)
CARDS = [
    (2,  '', 'طحينة خام دزن', 'دزن', 99.99, 120.0, None, None, None, 'بقالة', SINGLE),
    (3,  '', 'توبيدو تونة مفتتة 140 جم', '٤ × ١٤٠ جم', 99.99, 120.0, 4, None, None, 'معلبات وعطارة', SINGLE),
    (4,  '', 'توبيدو تونة قطع 140 جم', '١٤٠ جم', 44.99, 56.0, None, 140.0, 'g', 'معلبات وعطارة', SINGLE),
    (5,  '', 'جولدن فيش سلمون مدخن 250 جم', '٢٥٠ جم', 199.99, 220.0, None, 250.0, 'g', 'لحوم ودواجن وأسماك', SINGLE),
    (6,  '', 'سمك باسا أبيض أعالي البحار', '', 129.99, 145.0, None, None, None, 'لحوم ودواجن وأسماك', SINGLE),
    (7,  '', 'سمك باسا أحمر أعالي البحار', '', 114.99, 125.0, None, None, None, 'لحوم ودواجن وأسماك', SINGLE),
    (8,  'a', 'شوربة سي فود 400 جم', '٤٠٠ جم', 54.99, 70.0, None, 400.0, 'g', 'لحوم ودواجن وأسماك', RT),
    (8,  'b', 'شوربة سي فود 800 جم', '٨٠٠ جم', 109.99, 135.0, None, 800.0, 'g', 'لحوم ودواجن وأسماك', RB),
    (9,  '', 'فيليه قشر بياض 400 جم', '٤٠٠ جم', 129.99, 145.0, None, 400.0, 'g', 'لحوم ودواجن وأسماك', SINGLE),
    (10, '', 'كاليماري أقماع سمكة الدقي للبحر', '', 164.99, None, None, None, None, 'لحوم ودواجن وأسماك', SINGLE),
    (11, '', 'باكيت صوابع كابوريا 250 جم', '٢٥٠ جم', 31.99, 35.0, None, 250.0, 'g', 'لحوم ودواجن وأسماك', SINGLE),
    (12, '', 'جمبري مقشر وسط 1 كيلو 60/70 أمارتي', '١ كيلو - ٦٠/٧٠', 519.99, 600.0, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE),
    (13, '', 'جمبري مقشر وسط 1 كيلو أمارتي', '١ كيلو - ١٠٠٠ جم', 599.99, 650.0, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE),
    (14, '', 'جمبري أمارتي 400 جم 60/80', '٤٠٠ جم - ٦٠/٨٠', 219.99, None, None, 400.0, 'g', 'لحوم ودواجن وأسماك', SINGLE),
    (15, '', 'جمبري أمارتي 400 جم 80/120', '٤٠٠ جم - ٨٠/١٢٠', 199.99, None, None, 400.0, 'g', 'لحوم ودواجن وأسماك', SINGLE),
    (16, '', 'فيليتو متبل مجمد بهية تندوري', '', 149.99, 170.0, None, None, None, 'لحوم ودواجن وأسماك', SINGLE),
    (17, '', 'فيليه متبل مجمد 1 كيلو بهية', '١ كيلو', 174.99, 195.0, None, 1.0, 'kg', 'لحوم ودواجن وأسماك', SINGLE),
    (18, '', 'شيش طاووق بهية', '', 149.99, 170.0, None, None, None, 'لحوم ودواجن وأسماك', SINGLE),
    (19, '', 'أجنحة بهية متبلة', '', 60.0, None, None, None, None, 'لحوم ودواجن وأسماك', SINGLE),
    (20, '', 'ذرة فشار وزن', 'وزن', 49.99, None, None, None, None, 'بقالة', SINGLE),
    (21, '', 'ترمس وزن', 'وزن', 69.99, None, None, None, None, 'بقالة', SINGLE),
    (22, '', 'ميكس مكسرات 250 جم', '٢٥٠ جم - لوز وفستق وكاجو وعين جمل', 174.99, None, None, 250.0, 'g', 'بقالة', SINGLE),
    (23, '', 'ميكس كاندي 250 جم', '٢٥٠ جم', 44.99, 60.0, None, 250.0, 'g', 'سكر وحلويات', SINGLE),
    (24, '', 'فارمسية ألوان / شيكولاتة 250 جم', '٢٥٠ جم', 109.99, None, None, 250.0, 'g', 'سكر وحلويات', SINGLE),
    (25, '', 'ميكس شيكولاتة 250 جم', '٢٥٠ جم - تاو تاو ولارش وكمار', 69.99, None, None, 250.0, 'g', 'سكر وحلويات', SINGLE),
    (26, '', 'ميكس حلويات العيد 250 جم', '٢٥٠ جم - مليس وطوف وبسكوت شيكولاتة', 54.99, None, None, 250.0, 'g', 'سكر وحلويات', SINGLE),
    (27, '', 'ماكستيلا شيكولاتة خام', '', 24.99, 40.0, None, None, None, 'سكر وحلويات', SINGLE),
    (28, '', 'مشروب يودو بنكهة الفواكه الاستوائية', '١٢ ق', 35.0, 120.0, 12, None, None, 'مشروبات', SINGLE),
    (29, '', 'إكس ماكس مقرمشات سوبر طرابيشو', '', 14.99, None, None, None, None, 'بقالة', SINGLE),
    (30, '', 'اندومي كوري بولداك جبنة', '٥ × ١٤٠ جم', 60.0, None, 5, None, None, 'بقالة', SINGLE),
    (31, '', 'مورو كادبوري فول سوداني', '', 9.99, None, None, None, None, 'سكر وحلويات', SINGLE),
    (32, '', 'مندولين ويفر ١٢ ق', '١٢ ق - كريمة الكاكاو', 54.99, None, 12, None, None, 'سكر وحلويات', SINGLE),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, suf, name, size, price, old, pack, sval, sunit, cat, box in CARDS:
        row = {
            'id': 'he-yef-p%02d%s' % (page, suf),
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
        data = [r for r in data if not str(r.get('id', '')).startswith('he-yef-')]
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        idx_path = os.path.join(HERE, 'magazines/index.json')
        idx = json.load(open(idx_path, encoding='utf-8'), object_pairs_hook=dict)
        idx[SLUG] = {'dir': DIR, 'pages': 32, 'start': START, 'end': END, 'srcWeb': SRC, 'store': STORE,
                     'title': 'عروض الضربة الأخيرة — حتى ٣١ ديسمبر ٢٠٢٦'}
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('rows %d' % len(rows))
