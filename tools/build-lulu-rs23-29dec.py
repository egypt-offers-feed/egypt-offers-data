#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""لولو: «رمضان أهلها — إحتفال الشهر الكريم» (ramadan-savers-2) — ٧٦ صفحة.

المصدر: https://www.wowdeals.me/eg/lulu/catalogs/ramadan-savers-2
ص١ غلاف. الكارت المطبوع هو مصدر الحقيقة: الاسم والسعر والمقاس من الكارت.
لولو بيطبع سعر واحد (مفيش سعر مشطوب) → oldPrice فاضي وdiscountCalc فاضي.
بنية الصفوف زي باقي صفوف لولو (anniversary-offers-2).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'لولو'
DIR = 'magazines/lulu/ramadan-savers-2'
START = '2026-12-23'
END = '2026-12-29'
DATE_TEXT = 'من ٢٣ ديسمبر إلى ٢٩ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/lulu/catalogs/ramadan-savers-2'

# (box, name, price, size, sizeValue, sizeUnit, unitBasis, unitType, unitPrice, category, packCount)
PAGES = {
    2: [
        ([34.3, 9, 31, 31], 'لولو سكر أبيض 1 كيلو', 39.95, '1 كيلو', 1000, 'g', 'كجم', 'وزن', 39.95, 'سكر وحلويات', None),
        ([67.5, 9, 31, 31], 'لولو عدس أحمر مجروش 500 جرام', 39.95, '500 جرام', 500, 'g', 'كجم', 'وزن', 79.9, 'بقالة', None),
        ([1.5, 40, 31, 27.5], 'لولو خل أبيض 1 لتر', 17.95, '1 لتر', 1000, 'ml', 'لتر', 'حجم', 17.95, 'بقالة', None),
        ([34.3, 40, 31, 27.5], 'لولو زيت زيتون بكر ممتاز 1 لتر', 575.0, '1 لتر', 1000, 'ml', 'لتر', 'حجم', 575.0, 'زيوت وسمن', None),
        ([67.5, 40, 31, 27.5], 'لولو مربى مشكل 450 جرام 3 قطع', 99.95, '450 جرام × 3 قطع', 1350, 'g', 'كجم', 'وزن', 74.04, 'بقالة', 3),
        ([1.5, 67.8, 31, 28.2], 'لولو ملوخية مقطعة 400 جرام 2 قطعة', 31.95, '400 جرام × 2 قطعة', 800, 'g', 'كجم', 'وزن', 39.94, 'مجمدات', 2),
        ([34.3, 67.8, 31, 28.2], 'لولو خضار مشكل مع ذرة 400 جرام 2 قطعة', 56.95, '400 جرام × 2 قطعة', 800, 'g', 'كجم', 'وزن', 71.19, 'مجمدات', 2),
        ([67.5, 67.8, 31, 28.2], 'لولو فراولة مجمدة 400 جرام', 28.95, '400 جرام', 400, 'g', 'كجم', 'وزن', 72.38, 'مجمدات', None),
    ],
    3: [
        ([1.5, 9.2, 31.5, 28.4], 'شوكولاتة Choco Lake بحشو الكنافة والفستق 250 جرام', 144.95, '250 جرام', 250, 'g', 'كجم', 'وزن', 579.8, 'سكر وحلويات', None, 185.95, 22),
        ([34.3, 9.2, 31.5, 28.4], 'شوكولاتة Choco Lake متنوعة بنكهات الفواكه 450 جرام', 399.95, '450 جرام', 450, 'g', 'كجم', 'وزن', 888.78, 'سكر وحلويات', None, 525.0, 24),
        ([67.5, 9.2, 31.5, 28.4], 'رقائق شوكولاتة Choco Lake بالشوكولاتة والحليب 175 جرام', 194.95, '175 جرام', 175, 'g', 'كجم', 'وزن', 1114.0, 'سكر وحلويات', None, 248.5, 22),
        ([1.5, 37.6, 31.5, 29.9], 'سبريد كريمة البسكويت Choco Lake 300 جرام', 139.95, '300 جرام', 300, 'g', 'كجم', 'وزن', 466.5, 'سكر وحلويات', None, 205.0, None),
        ([34.3, 37.6, 31.5, 29.9], 'سبريد فستق حلي Choco Lake 300 جرام', 279.95, '300 جرام', 300, 'g', 'كجم', 'وزن', 933.17, 'سكر وحلويات', None, 368.95, 24),
        ([67.5, 37.6, 31.5, 29.9], 'سبريد شوكولاتة بالبندق Choco Lake 300 جرام', 114.95, '300 جرام', 300, 'g', 'كجم', 'وزن', 383.17, 'سكر وحلويات', None, 166.5, 31),
        ([1.5, 67.6, 31.5, 29.6], 'شوكولاتة بالحليب كرات تويست Choco Lake 450 جرام', 234.95, '450 جرام', 450, 'g', 'كجم', 'وزن', 522.11, 'سكر وحلويات', None, 325.0, 27),
        ([34.3, 67.6, 31.5, 29.6], 'شوكولاتة بالحليب محشوة فستق حلي مع كنافة Choco Lake 450 جرام', 269.95, '450 جرام', 450, 'g', 'كجم', 'وزن', 599.89, 'سكر وحلويات', None, 314.95, 14),
        ([67.5, 67.6, 31.5, 29.6], 'شوكولاتة بالحليب متنوعة حشوات Choco Lake 450 جرام', 242.95, '450 جرام', 450, 'g', 'كجم', 'وزن', 539.89, 'سكر وحلويات', None, 342.5, 29),
    ],
}


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build(pages):
    out = []
    for p in pages:
        for n, r in enumerate(PAGES[p], 1):
            (box, name, price, size, sv, su, ub, ut, up, cat, pack) = r[:11]
            old = r[11] if len(r) > 11 else None
            pdisc = r[12] if len(r) > 12 else None
            out.append({
                'id': 'lulu-rs23-p%02d-%02d' % (p, n),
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
                'srcPage': '%s/p%02d' % (DIR, p),
                'pageNo': p,
                'flyerFile': '%s/p%02d.jpg' % (DIR, p),
                'srcBox': box,
                'srcWeb': SRC_WEB,
                'qtyText': '',
                'qtyBasis': 'name',
                'pricePerPiece': None if pack else price,
                'productKey': pkey(name),
                'availabilityNote': '',
                'branchNote': '',
                'packCount': pack,
                'printedDiscount': pdisc,
                'printedSavings': None,
                'discountCalc': (round((old - price) / old * 100, 1) if old else None),
            })
    return out


if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == '--apply':
        pages = [int(x) for x in args[1:]]
        rows = build(pages)
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        print('already on main:', len(rows) - len(new), 'new:', len(new))
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('written, rows now %d' % len(data))
        for r in new:
            print('  %-18s %-52s %9s' % (r['id'], r['name'][:50], r['price']))
    else:
        rows = build(sorted(PAGES))
        print('dry run: %d rows' % len(rows))
