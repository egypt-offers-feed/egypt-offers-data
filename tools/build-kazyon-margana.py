# -*- coding: utf-8 -*-
"""كازيون: margana-blended-oil-offer — صفحة واحدة، عرض رأس السنة ٢–٧ يناير ٢٠٢٧.

منتج واحد: مرجانة زيت خليط ١٠٠٠ مل — ٥٤٫٩٥ ← ٤٩٫٩٥، والطباعة بتقول «وفرت 5.00»
(مبلغ مش نسبة، فبيتسجل في printedSavings).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'كازيون'
SLUG = 'kazyon/margana-blended-oil-offer'
DIR = 'magazines/' + SLUG
START, END = '2027-01-02', '2027-01-07'
SRC_WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/margana-blended-oil-offer'
DATETEXT = '٢ يناير ٢٠٢٧ — ٧ يناير ٢٠٢٧'


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%"]', '', name) + '|'


def rows():
    name = 'مرجانة زيت خليط ١٠٠٠ مل'
    price, old = 49.95, 54.95
    return [{
        'id': 'kazyon-mbo-p01-01',
        'store': STORE, 'name': name,
        'price': price, 'oldPrice': old,
        'startDate': START, 'endDate': END, 'dateText': DATETEXT,
        'endType': 'date', 'category': 'زيوت وسمن', 'image': '',
        'size': '١٠٠٠ مل', 'sizeValue': 1000, 'sizeUnit': 'ml',
        'unitBasis': 'لتر', 'unitType': 'حجم', 'unitPrice': price,
        'packCount': None, 'alsoAt': [],
        'srcPage': '%s/p01' % DIR, 'pageNo': 1,
        'flyerFile': '%s/p01.jpg' % DIR,
        'srcBox': [5.0, 32.0, 62.0, 52.5],
        'srcWeb': SRC_WEB,
        'printedDiscount': None, 'printedSavings': 5.0,
        'discountCalc': round((1 - price / old) * 100, 1),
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
