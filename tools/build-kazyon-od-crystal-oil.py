# -*- coding: utf-8 -*-
"""كازيون: one-day-offer-crystal-sunflower-oil — صفحة واحدة، عرض يوم الجمعة ٢٥ ديسمبر ٢٠٢٦.

منتج واحد: كريستال زيت عباد الشمس ١٫٦ لتر — ١٩٤٫٩٥ ← ١٧٩٫٩٥، والطباعة بتقول «وفرت ١٥٫٠٠»
(مبلغ مش نسبة، فبيتسجل في printedSavings).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'كازيون'
SLUG = 'kazyon/one-day-offer-crystal-sunflower-oil'
DIR = 'magazines/' + SLUG
DAY = '2026-12-25'
SRC_WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/one-day-offer-crystal-sunflower-oil'
DATETEXT = 'العرض ساري يوم الجمعة ٢٥ ديسمبر ٢٠٢٦ فقط'


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%"]', '', name) + '|'


def rows():
    name = 'كريستال زيت عباد الشمس ١٫٦ لتر'
    price, old = 179.95, 194.95
    return [{
        'id': 'kazyon-od-crystal-oil-p01-01',
        'store': STORE, 'name': name,
        'price': price, 'oldPrice': old,
        'startDate': DAY, 'endDate': DAY, 'dateText': DATETEXT,
        'endType': 'date', 'category': 'زيوت وسمن', 'image': '',
        'size': '١٫٦ لتر', 'sizeValue': 1.6, 'sizeUnit': 'l',
        'unitBasis': 'لتر', 'unitType': 'حجم', 'unitPrice': round(price / 1.6, 2),
        'packCount': None, 'alsoAt': [],
        'srcPage': '%s/p01' % DIR, 'pageNo': 1,
        'flyerFile': '%s/p01.jpg' % DIR,
        'srcBox': [5.0, 25.0, 90.0, 60.0],
        'srcWeb': SRC_WEB,
        'printedDiscount': None, 'printedSavings': 15.0,
        'discountCalc': round((1 - price / old) * 100, 1),
        'availabilityNote': 'حتى نفاد الكمية',
        'productKey': pkey(name),
    }]


if __name__ == '__main__':
    rs = rows()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        byid = {r['id']: r for r in rs}
        add = [r for r in rs if r['id'] not in {x['id'] for x in data}]
        data = [byid.get(x['id'], x) for x in data] + add
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(add), len(data)))
    else:
        print('dry run: %d rows' % len(rs))
        for r in rs:
            print(r['id'], r['name'], r['oldPrice'], '->', r['price'], r['unitPrice'])
