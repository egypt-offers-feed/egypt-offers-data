#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: winter-offers-15-december — صفحات ١١-١٥.

ص١١: ٢×٢ (حلويات · طحينه · بهارات · زبده فول سوداني) — كلها بادج «٢٥٠ جم»،
     وطحينه سايه + بي جي زبده فول سوداني عليهم «فروع القاهرة وشبين فقط».
ص١٢: ٣ كروت (بريكا استربس · هوت دوج · بانيه) — من غير مقاس مطبوع.
ص١٣-١٥: ٢+٢+١ — مجمدات (كفته · كوكي · بريكه · برجر · ناجتس · شيكيتتا · اطياب · بدوي · سمك).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيت الجملة'
SLUG = 'beit-elgomla/winter-offers-15-december'
DIR = 'magazines/' + SLUG
START, END = '2026-12-15', '2026-12-26'
SRC = 'https://www.wowdeals.me/eg/beit-elgomla/catalogs/winter-offers-15-december'
DT = 'من ١٥ إلى ٢٦ ديسمبر ٢٠٢٦'
GROC, FROZ, MEAT = 'بقالة', 'مجمدات', 'لحوم ودواجن وأسماك'
CAIRO_ONLY = 'فروع القاهرة وشبين فقط'

# (page, slot, name, price, old, category, size, sizeValue, sizeUnit, sizeNote)
G, KG, PC = 'g', 'g', 'pcs'
CARDS = [
    # ص١١ — ٢×٢، كلها ٢٥٠ جم
    (11, 1, 'حلوى كاندي أنواع', 62.50, 70.00, GROC, '٢٥٠ جم', 250.0, G, ''),
    (11, 2, 'طحينه سايه', 47.50, 52.50, GROC, '٢٥٠ جم', 250.0, G, CAIRO_ONLY),
    (11, 3, 'بهارات كبسه', 62.50, 70.00, GROC, '٢٥٠ جم', 250.0, G, ''),
    (11, 4, 'بي جي زبده فول سوداني', 47.50, 55.00, GROC, '٢٥٠ جم', 250.0, G, CAIRO_ONLY),
    # ص١٢ — من غير مقاس
    (12, 1, 'بريكا استربس دجاج بارد - حار', 199.95, 260.00, FROZ, '', None, None, ''),
    (12, 2, 'هوت دوج توابل شرقي', 159.95, 215.00, FROZ, '', None, None, ''),
    (12, 3, 'بانيه دجاج توابل شرقي بارد - حار', 144.95, 199.00, FROZ, '', None, None, ''),
    # ص١٣
    (13, 1, 'كفته التوابل الشرقيه', 109.95, 118.00, FROZ, '٩٠٠ جم', 900.0, G, ''),
    (13, 2, 'كوكي وجبه دجاج بارد - حار كرانشي', 255.00, 329.00, FROZ, '١٢ ق', 12.0, PC, '+ بطاطس مجانا'),
    (13, 3, 'بريكه استربس بارد - حار', 250.00, 385.00, FROZ, '١ ك', 1000.0, KG, ''),
    (13, 4, 'التوابل الشرقيه برجر بقري', 129.95, 199.00, FROZ, '٣٠ ق', 30.0, PC, ''),
    (13, 5, 'بريكه ناجتس', 120.00, 269.00, FROZ, '١ ك', 1000.0, KG, ''),
    # ص١٤
    (14, 1, 'شيكيتتا ستربس بارد - حار علبه', 245.00, 280.00, FROZ, '١ ك', 1000.0, KG, ''),
    (14, 2, 'اطياب بانيه بارد - حار', 285.00, 335.00, FROZ, '١ ك', 1000.0, KG, ''),
    (14, 3, 'اطياب بيف برجر فاخر', 280.00, 315.00, FROZ, '٢٠ ق ١ ك', 1000.0, KG, ''),
    (14, 4, 'شيكيتتا برجر بقري', 155.00, 185.00, FROZ, '١ ك', 1000.0, KG, ''),
    (14, 5, 'شهر زاد ملوخيه', 16.50, 19.50, GROC, '٤٠٠ جم', 400.0, G, ''),
    # ص١٥
    (15, 1, 'شهرزاد خضار مشكل', 20.00, 25.00, FROZ, '٤٠٠ جم', 400.0, G, ''),
    (15, 2, 'بدوي جلاش', 14.50, 16.50, FROZ, '٣٥٠ جم', 350.0, G, ''),
    (15, 3, 'الجزيره سمك فيليه باسا ابيض', 174.95, 210.00, MEAT, '١ ك', 1000.0, KG, ''),
    (15, 4, 'بدوي سمبوسك', 23.50, 27.00, FROZ, '٣٥٠ جم', 350.0, G, ''),
]

BOX = {
    # ص١١: ٢×٢
    (11, 1): [5.6, 22.8, 41.5, 31.2],
    (11, 2): [51.7, 22.8, 41.5, 31.2],
    (11, 3): [5.6, 57.1, 41.5, 31.2],
    (11, 4): [51.7, 57.1, 41.5, 31.2],
    # ص١٢: ٢ فوق + كارت عريض
    (12, 1): [5.6, 22.1, 41.5, 31.9],
    (12, 2): [51.7, 22.1, 41.5, 31.9],
    (12, 3): [12.5, 57.1, 74.4, 31.6],
}
for pg in (13, 14):
    BOX[(pg, 1)] = [5.6, 22.1, 41.5, 21.5]
    BOX[(pg, 2)] = [51.7, 22.1, 41.5, 21.5]
    BOX[(pg, 3)] = [5.6, 44.6, 41.5, 21.5]
    BOX[(pg, 4)] = [51.7, 44.6, 41.5, 21.5]
    BOX[(pg, 5)] = [14.3, 67.5, 70.9, 21.2]
# ص١٥: ٢×٢ (مش ٢+٢+١)
BOX[(15, 1)] = [5.6, 22.1, 41.5, 31.9]
BOX[(15, 2)] = [51.7, 22.1, 41.5, 31.9]
BOX[(15, 3)] = [5.6, 57.1, 41.5, 31.3]
BOX[(15, 4)] = [51.7, 57.1, 41.5, 31.3]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, slot, name, price, old, cat, size, sv, su, note in CARDS:
        ub = ut = up = None
        if sv is not None:
            if su == PC:
                ub, ut = 'قطعة', 'عدد'
                up = round(price / sv, 2)
            else:
                ub, ut = 'كجم', 'وزن'
                up = round(price * 1000.0 / sv, 2)
        note_out = 'حتى نفاد الكمية'
        if note and not note.startswith('+'):
            note_out = note + ' · حتى نفاد الكمية'
        out.append({
            'id': 'beitelgomla-w15-p%02d-%02d' % (page, slot),
            'store': STORE, 'name': name, 'price': float(price), 'oldPrice': float(old),
            'startDate': START, 'endDate': END, 'dateText': DT, 'endType': 'date',
            'category': cat, 'image': '', 'size': size,
            'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut,
            'unitPrice': up, 'packCount': None, 'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page), 'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page), 'srcBox': BOX[(page, slot)],
            'srcWeb': SRC, 'printedDiscount': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': note_out, 'productKey': pkey(name, size),
        })
        if note.startswith('+'):
            out[-1]['sizeNote'] = note
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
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
                  '|', r['unitPrice'], r['unitBasis'] or '-', '|', r['availabilityNote'],
                  '|', r.get('sizeNote', ''))
