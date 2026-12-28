#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الراية ماركت: «crazy-hour-2» — عرض الساعة، الثلاثاء ٢٩ ديسمبر ٢٠٢٦، ١٣ صفحة.

المصدر: https://www.wowdeals.me/eg/alrayah-market/catalogs/crazy-hour-2
صفحة الكتالوج: "Crazy Hour offers on Tuesday 29 December 2026 in all AlRayah Market
branches, in two windows only: 3–4 PM on sahlab, Bedawy sambousek, Basma molokhia,
Al Doha flour and Nivea roll-on, and 8–9 PM on imported liver, Friko Edam cheese,
Almarai yoghurt, Wadi Food olive oil, shower gel and a coffee pot."
التواريخ: Start 29 Dec 2026 — End 29 Dec 2026 (٢٥ فرع).

ص١ غلاف «عروض الساعة من ٣ إلى ٤ مساءً» وص٧ فاصل «من ٨ إلى ٩ مساءً» → مفيش صفوف.
كل صفحة منتج واحد بسعره القديم مشطوب، مفيش بادج نسبة مطبوع.

ص١٠ «المراعي زبادي طبيعي / لايت — ١٠٥ جم ١+٥»: الرقم المطبوع بعد المقاس مش عدد قطع
بكلمة «قطعة» ولا «ق»، فالمقاس اتساب زي ما هو من غير sizeValue/unitPrice/packCount
(نفس معاملة «٢ طبقة» و«2X1»: علامة عرض على العلبة مش عدد قطع مطبوع في الاسم).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'الراية ماركت'
SLUG = 'alrayah-market/crazy-hour-2'
DIR = 'magazines/' + SLUG
START = END = '2026-12-29'
SRC_WEB = 'https://www.wowdeals.me/eg/alrayah-market/catalogs/crazy-hour-2'
DT = {'s1': 'عرض الساعة ٣ - ٤ مساءً — الثلاثاء ٢٩ ديسمبر ٢٠٢٦',
      's2': 'عرض الساعة ٨ - ٩ مساءً — الثلاثاء ٢٩ ديسمبر ٢٠٢٦'}
BOX = [2.0, 8.0, 96.0, 99.0]

# page, name, size, price, old, category, section, (sizeValue, sizeUnit, unitBasis, unitType, packCount)
CARDS = [
    (2, 'سحلب سادة', '٢٠٠ جم', 11.99, 19.25, 'مشروبات', 's1', (200.0, 'g', 'كجم', 'وزن', None)),
    (3, 'بدوي سمبوسك', '٣٠٠ جم', 23.95, 30.75, 'مجمدات', 's1', (300.0, 'g', 'كجم', 'وزن', None)),
    (4, 'بسمة ملوخية', '٤٠٠ جم', 18.95, 23.95, 'مجمدات', 's1', (400.0, 'g', 'كجم', 'وزن', None)),
    (5, 'الضحى دقيق فاخر', '١ كجم', 36.95, 41.95, 'مكرونة وأرز ودقيق', 's1', (1000.0, 'g', 'كجم', 'وزن', None)),
    (6, 'نيفيا رول اون رجالي / حريمي', '٥٠ مل', 74.95, 81.95, 'العناية الشخصية', 's1', (50.0, 'ml', 'لتر', 'حجم', None, False)),
    (8, 'كبدة مستوردة', '١ كجم', 174.95, 222.25, 'لحوم ودواجن وأسماك', 's2', (1000.0, 'g', 'كجم', 'وزن', None)),
    (9, 'فريكو جبنة فلمنك', '١٠٠٠ جم', 129.95, 156.55, 'ألبان وأجبان', 's2', (1000.0, 'g', 'كجم', 'وزن', None)),
    (10, 'المراعي زبادي طبيعي / لايت', '١٠٥ جم ١+٥', 54.95, 66.95, 'ألبان وأجبان', 's2', None),
    (11, 'وادي فود زيت زيتون بكر', '٥٠٠ مل', 339.95, 422.25, 'زيوت وسمن', 's2', (500.0, 'ml', 'لتر', 'حجم', None)),
    (12, 'دوش شاور جل', '١ لتر', 69.95, 120.25, 'العناية الشخصية', 's2', (1000.0, 'ml', 'لتر', 'حجم', None)),
    (13, 'غلاية قهوة', '١/٢ لتر', 195.00, 218.50, 'منزل وأجهزة', 's2', (500.0, 'ml', 'لتر', 'حجم', None, False)),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, name, size, price, old, cat, sec, u in CARDS:
        row = {
            'id': 'alrayah-crazy2-p%02d' % page,
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old),
            'startDate': START,
            'endDate': END,
            'dateText': DT[sec],
            'endType': 'date',
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': u[0] if u else None,
            'sizeUnit': u[1] if u else '',
            'unitBasis': u[2] if u else '',
            'unitType': u[3] if u else '',
            # u[5] = False يعنى الصف من غير سعر وحدة عن قصد (غير غذائي: رول اون ٥٠ مل، غلاية)
            'unitPrice': (round(price * 1000.0 / u[0], 2) if u and u[1] in ('g', 'ml') and (len(u) < 6 or u[5] is not False)
                          else (round(price / u[0], 2) if u and (len(u) < 6 or u[5] is not False) else None)),
            'packCount': u[4] if u else None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': list(BOX),
            'srcWeb': SRC_WEB,
            'printedDiscount': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'branchNote': 'جميع الفروع',
            'productKey': pkey(name, size),
        }
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('CLASH', clash)
            sys.exit(1)
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['name'], r['size'], r['price'], r['oldPrice'], r['unitPrice'], r['packCount'])
