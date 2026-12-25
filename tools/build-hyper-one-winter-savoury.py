#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر وان: «Winter Deals – Savoury Grocery» (winter-deals-savoury-grocery-offers) — ٦ صفحات.

المصدر: https://www.wowdeals.me/eg/hyper-one/catalogs/winter-deals-savoury-grocery-offers
ميتاداتا wowdeals: published 2026-12-25T20:26:40+04:00، expiration
2026-12-31T20:26:40+04:00 (عنوان الصفحة: until 31st December).

ص١ غلاف (Winter Deals)، وص٢–ص٦ كارت واحد في كل صفحة. **ص٢ وص٣ وص٥ ساقطة عن قصد**: نفس المنتج بنفس السعر ونفس المقاس موجود حي في كتالوج هايبر وان winter-deals (زيت صني طبخ ٤٤٠٠ مل ٤٦٤٫٥٠، طحينة طوالي ٤٧٥ جم ١٠٨٫٠٠، أرز زمزم ١ كجم ٣٣٫٩٥) — مش هنكرر صف موجود. الصفين هنا هما الجديد فعلاً: السعر بعد/قبل على بادج
شمال الصفحة والاسم في شريط أسفل الكارت. كل الأسعار مقروءة من الطبعة على ١٨٠٠×١٨٠٠
وعليها zoom pass. مفيش نسب خصم مطبوعة → printedDiscount فاضي.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'هايبر وان'
DIR = 'magazines/hyper-one/winter-deals-savoury-grocery-offers'
SRC_WEB = 'https://www.wowdeals.me/eg/hyper-one/catalogs/winter-deals-savoury-grocery-offers'
START = '2026-12-25'
END = '2026-12-31'
DATE_TEXT = 'عروض الشتاء — من ٢٥ إلى ٣١ ديسمبر ٢٠٢٦'
BOX = [1.0, 48.0, 98.0, 34.0]

# (صفحة, مفتاح الصفحة, الاسم المطبوع, المقاس المطبوع, السعر, السعر القديم, الفئة, sizeValue, sizeUnit, unitBasis, unitType, سعر الوحدة)
CARDS = [
    (4, 1, 'أرز بسمتي كريم ١ كجم (أبيض وذهبي)', '١ كجم', 70.0, 97.5, 'مكرونة وأرز ودقيق', 1.0, 'kg', 'كجم', 'وزن', 70.0),
    (6, 1, 'مكرونة لمتنا ١ كجم أنواع', '١ كجم', 29.95, 33.0, 'مكرونة وأرز ودقيق', 1.0, 'kg', 'كجم', 'وزن', 29.95),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×&]', '', name)


def build():
    out = []
    for page, seq, name, size, price, old, cat, sv, su, ub, ut, up in CARDS:
        out.append({
            'id': 'hyperone-wds-p%02d-%02d' % (page, seq),
            'store': STORE,
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': sv,
            'sizeUnit': su,
            'unitBasis': ub,
            'unitType': ut,
            'unitPrice': up,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': list(BOX),
            'srcWeb': SRC_WEB,
            'qtyText': None,
            'qtyBasis': None,
            'pricePerPiece': None,
            'packCount': None,
            'productKey': pkey(name),
            'availabilityNote': None,
            'branchNote': None,
            'printedDiscount': None,
            'printedSavings': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
        })
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        print('already on main:', len(rows) - len(new), 'new:', len(new))
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(new), len(data)))
    else:
        for r in rows:
            print('%-18s p%-3s %-40s %8.2f %8s %s' % (r['id'], r['pageNo'], r['name'][:38], r['price'], r['oldPrice'], r['packCount'] or ''))
        print('rows:', len(rows))
