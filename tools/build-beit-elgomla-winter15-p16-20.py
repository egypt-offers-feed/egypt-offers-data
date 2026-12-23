#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-15-december — صفحات ١٦-٢٠.

ص١٦: مجمدات (عشرة على عشرة جمبري/سبيط/كاليماري + بط ابو مسلم).
ص١٧: بقالة (زيوت + سمن) — كارت فيرن فيه بادج ٢٥٠ جم بسعر تاني → صف لوحده.
ص١٨: بقالة (مايونيز · رانش · تونه · فول مدمس).
ص١٩: مكرونه وصلصه وخل وكاتشب — ٣ كروت فيها بادج مقاس أصغر بسعره → صفوف لوحدها.
ص٢٠: مشروبات (راني · بيتي · فيز · كوكاكولا · بريكان).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيت الجملة'
SLUG = 'beit-elgomla/winter-offers-15-december'
DIR = 'magazines/' + SLUG
START, END = '2026-12-15', '2026-12-26'
SRC = 'https://www.wowdeals.me/eg/beit-elgomla/catalogs/winter-offers-15-december'
DT = 'من ١٥ إلى ٢٦ ديسمبر ٢٠٢٦'
FROZ, GROC, PASTA, DRINK = 'مجمدات', 'بقالة', 'مكرونة وأرز ودقيق', 'مشروبات'

G, KG, ML, PC = 'g', 'kg', 'ml', 'pcs'

# (page, slot, name, price, old, category, size, sizeValue, sizeUnit, box)
CARDS = [
    # ---- ص١٦ مجمدات: ٢+٢+١
    (16, 1, 'عشره على عشره جمبري بيبي', 257.00, 424.00, FROZ, '٤٠٠ جم', 400.0, G, [6.8, 22.2, 40.7, 22.5]),
    (16, 2, 'عشره على عشره سبيط', 118.00, 155.00, FROZ, '٤٠٠ جم', 400.0, G, [51.5, 22.2, 41.0, 22.5]),
    (16, 3, 'عشره على عشره جمبري سكاي', 230.00, 365.00, FROZ, '٤٠٠ جم', 400.0, G, [6.8, 45.1, 40.7, 22.1]),
    (16, 4, 'عشره على عشره كاليماري', 118.00, 155.00, FROZ, '٤٠٠ جم', 400.0, G, [51.5, 45.1, 41.0, 22.1]),
    (16, 5, 'ابو مسلم بط مجمد', 119.95, 129.00, FROZ, '', None, None, [15.1, 68.0, 73.5, 21.7]),
    # ---- ص١٧ بقالة: ٢×٢ + بادج فيرن ٢٥٠ جم
    (17, 1, 'عافيه زيت ذره', 319.00, 331.00, GROC, '٢٫٥ لتر', 2500.0, ML, [6.8, 22.2, 40.7, 31.9]),
    (17, 2, 'حياه زيت خليط', 73.00, 76.00, GROC, '٧٠٠ مل', 700.0, ML, [51.5, 22.2, 41.0, 31.9]),
    (17, 3, 'سمن بطعم وريحه الزبده', 145.00, 162.00, GROC, '٤٠٠ جم', 400.0, G, [6.8, 57.2, 40.7, 31.9]),
    (17, 4, 'فيرن سمن طبيعي', 999.00, 1007.00, GROC, '٨٠٠ جم', 800.0, G, [51.5, 57.2, 41.0, 31.9]),
    (17, 5, 'فيرن سمن طبيعي', 267.00, 279.50, GROC, '٢٥٠ جم', 250.0, G, [52.0, 57.8, 9.0, 7.0]),
    # ---- ص١٨ بقالة: ٢×٣
    (18, 1, 'جاردينو مايونيز عبوه بلاستيك', 53.00, 60.00, GROC, '٣٢٠ جم', 320.0, G, [6.8, 22.4, 40.7, 21.2]),
    (18, 2, 'جاردينو صوص الرانش عبوه بلاستيك', 71.50, 95.00, GROC, '٣٢٠ جم', 320.0, G, [51.5, 22.4, 41.0, 21.2]),
    (18, 3, 'توليدو تونه مفتت حلو', 35.00, 39.50, GROC, '١٤٠ جم', 140.0, G, [6.8, 45.1, 40.7, 21.3]),
    (18, 4, 'توناتو تونه مفتته زيت', 35.00, 45.00, GROC, '١٤٠ جم', 140.0, G, [51.5, 45.1, 41.0, 21.3]),
    (18, 5, 'امريكانا فول مدمس ساده', 21.00, 25.00, GROC, '٤٠٠ جم', 400.0, G, [6.8, 67.9, 40.7, 21.6]),
    (18, 6, 'كاليفورنيا فول مدمس ساده', 23.00, 28.00, GROC, '٤٠٠ جم', 400.0, G, [51.5, 67.9, 41.0, 21.6]),
    # ---- ص١٩ مكرونه وصلصه: ٢×٣ + ٣ بادجات
    (19, 1, 'ريجينا مكرونه انواع', 55.00, 60.00, PASTA, '١ ك', 1000.0, G, [6.8, 22.4, 40.7, 21.4]),
    (19, 2, 'الملكه مكرونه انواع', 35.50, 40.00, PASTA, '١ ك', 1000.0, G, [51.5, 22.4, 41.0, 21.4]),
    (19, 3, 'هارفست صلصه طماطم طفيح', 64.00, 77.00, GROC, '٨٠٠ جم', 800.0, G, [6.8, 45.0, 40.7, 21.6]),
    (19, 4, 'الملكه مكرونه لازانيا', 27.00, 30.00, PASTA, '٤٠٠ جم', 400.0, G, [51.5, 45.0, 41.0, 21.6]),
    (19, 5, 'هارفست خل', 15.00, 18.00, GROC, '١ لتر', 1000.0, ML, [6.8, 68.0, 40.7, 21.7]),
    (19, 6, 'جاردينو كاتشب عادي - حار', 33.00, 44.00, GROC, '٣٢٠ جم', 320.0, G, [51.5, 68.0, 41.0, 21.7]),
    (19, 7, 'ريجينا مكرونه انواع', 26.50, 31.00, PASTA, '٤٠٠ جم', 400.0, G, [7.8, 22.4, 7.2, 8.0]),
    (19, 8, 'الملكه مكرونه انواع', 15.50, 17.00, PASTA, '٣٠٠ جم', 300.0, G, [51.9, 22.4, 7.0, 8.0]),
    (19, 9, 'هارفست صلصه طماطم طفيح', 35.00, 42.00, GROC, '٣٧٠ جم', 370.0, G, [7.8, 45.4, 7.2, 6.8]),
    # ---- ص٢٠ مشروبات: ٢×٣
    (20, 1, 'راني عصير حبيبات أنواع', 17.50, 20.50, DRINK, '٢٣٥ مل', 235.0, ML, [6.8, 22.1, 40.7, 22.6]),
    (20, 2, 'بيتي مشروب برتقال - تفاح - جوافه - كوكتيل', 8.75, 11.75, DRINK, '٢٣٥ مل', 235.0, ML, [51.5, 22.1, 41.0, 22.6]),
    (20, 3, 'فيز مشروب غازى بلاستيك توت - الاناناس - بطيخ - خوخ', 12.00, 15.00, DRINK, '٣٣٠ مل', 330.0, ML, [6.8, 45.1, 40.7, 21.7]),
    (20, 4, 'بيتي مشروب مانجو - الاناناس', 9.50, 11.75, DRINK, '٢٣٥ مل', 235.0, ML, [51.5, 45.1, 41.0, 21.7]),
    (20, 5, 'كوكاكولا - سبرايت - فانتا برتقال', 41.00, 44.50, DRINK, '٢٫٤٥ لتر', 2450.0, ML, [6.8, 68.0, 40.7, 21.7]),
    (20, 6, 'بريكان مشروب شعير زجاج أنواع', 27.00, 30.75, DRINK, '٣٣٠ مل', 330.0, ML, [51.5, 68.0, 41.0, 21.7]),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build(pages=None):
    out = []
    for page, slot, name, price, old, cat, size, sv, su, box in CARDS:
        if pages and page not in pages:
            continue
        ub = ut = up = None
        if sv is not None:
            if su == PC:
                ub, ut = 'قطعة', 'عدد'
                up = round(price / sv, 2)
            elif su == ML:
                ub, ut = 'لتر', 'حجم'
                up = round(price * 1000.0 / sv, 2)
            else:
                ub, ut = 'كجم', 'وزن'
                up = round(price * 1000.0 / sv, 2)
        out.append({
            'id': 'beitelgomla-w15-p%02d-%02d' % (page, slot),
            'store': STORE, 'name': name, 'price': float(price), 'oldPrice': float(old),
            'startDate': START, 'endDate': END, 'dateText': DT, 'endType': 'date',
            'category': cat, 'image': '', 'size': size,
            'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut,
            'unitPrice': up, 'packCount': None, 'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page), 'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page), 'srcBox': box,
            'srcWeb': SRC, 'printedDiscount': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': 'حتى نفاد الكمية', 'productKey': pkey(name, size),
        })
    return out


if __name__ == '__main__':
    pages = None
    if '--pages' in sys.argv:
        pages = {int(x) for x in sys.argv[sys.argv.index('--pages') + 1].split(',')}
    rows = build(pages)
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('CLASH', clash); sys.exit(1)
        data.extend(rows)
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d -> %d' % (len(rows), len(data)))
    else:
        print('dry %d rows' % len(rows))
        for r in rows:
            print(r['id'], '|', r['name'], '|', r['price'], r['oldPrice'], '|', r['size'],
                  '|', r['unitPrice'], r['unitBasis'] or '-', '|', r['srcBox'])
