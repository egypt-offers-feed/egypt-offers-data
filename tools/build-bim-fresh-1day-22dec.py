#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: «one-day-fresh-produce-offers» — عرض يوم واحد الثلاثاء ٢٢ ديسمبر ٢٠٢٦، ٤ صفحات.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/one-day-fresh-produce-offers

كل صفحة كارت واحد كبير بمنتج طازج، ومكتوب تحت الاسم «اكجم» (١ كجم) وشارة kg مطبوعة،
فالسعر للكيلو. الفوتر على كل صفحة: «عرض لمدة يوم واحد — الثلاثاء ٢٢ ديسمبر».
الشارات المطبوعة: نسبة خصم + «وفر N جنيه».
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيم'
SLUG = 'bim-egypt/one-day-fresh-produce-offers'
DIR = 'magazines/' + SLUG
START = END = '2026-12-22'
DATE_TEXT = 'عرض لمدة يوم واحد — الثلاثاء ٢٢ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/one-day-fresh-produce-offers'
BOX = [3.0, 6.0, 94.0, 88.0]

# page, name, price, old, printed percent, printed savings
CARDS = [
    (1, 'تفاح اصفر ايطالي', 69.95, 84.95, 17, 10),
    (2, 'تفاح احمر ايطالي', 72.95, 89.95, 19, 17),
    (3, 'موز بلدي', 32.95, 37.95, 13, 5),
    (4, 'فلفل الوان', 39.95, 46.95, 15, 7),
]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, base, price, old, pct, save in CARDS:
        size = '١ كجم'
        name = '%s %s' % (base, size)
        r = {
            'id': 'bim-fp1d-p%02d-01' % page,
            'store': STORE,
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': 'خضار وفاكهة',
            'image': '',
            'size': size,
            'sizeValue': 1000.0,
            'sizeUnit': 'g',
            'unitBasis': 'كجم',
            'unitType': 'وزن',
            'unitPrice': price,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': list(BOX),
            'srcWeb': SRC_WEB,
            'printedDiscount': pct,
            'printedSavings': save,
            'discountCalc': round((old - price) * 100.0 / old, 1),
            'productKey': pkey(name, size),
        }
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('REFUSED ids exist: %s' % clash, file=sys.stderr)
            sys.exit(1)
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('builder: %d rows, total %d' % (len(rows), len(data)), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
