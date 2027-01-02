#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر بنده «محطة توفير الأحد – المخبوزات» (٦ص، ٣ يناير) + كازيون «عروض اليوم الواحد – حليب وتونة وأوكسي» (٣ص، ٣ يناير).
كل صفحة فيها كارت واحد بسعر مطبوع. صور الكتالوجين اتقرأت بالكامل قبل بناء الصفوف.
"""
import json, os, sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HP = 'hyper-panda/sunday-savings-station-bakery'
KZ = 'kazyon/one-day-offers-milk-tuna-oxi'
HP_WEB = 'https://www.wowdeals.me/eg/hyper-panda/catalogs/sunday-savings-station-bakery'
KZ_WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/one-day-offers-milk-tuna-oxi'

START = '2027-01-03'
END = '2027-01-03'
HP_DATE = '٣ يناير ٢٠٢٧'
KZ_DATE = '٣ يناير ٢٠٢٧ فقط'


def pkey(name):
    t = name
    for ch in (' ', '\u060c', ',', '.', '\u0640', '-', '/', '\u061b', ':'):
        t = t.replace(ch, '')
    return t


def row(rid, store, name, price, old, size, sv, su, ub, ut, up, cat, n, src, web,
        dateText, box, flyer, printedDiscount=None, printedSavings=None):
    r = OrderedDict()
    r['id'] = rid
    r['store'] = store
    r['name'] = name
    r['price'] = price
    r['oldPrice'] = old
    r['startDate'] = START
    r['endDate'] = END
    r['dateText'] = dateText
    r['endType'] = 'date'
    r['category'] = cat
    r['image'] = ''
    r['size'] = size
    r['sizeValue'] = sv
    r['sizeUnit'] = su
    r['unitBasis'] = ub
    r['unitType'] = ut
    r['unitPrice'] = up
    r['alsoAt'] = []
    r['srcPage'] = '%s/p%02d' % (src, n)
    r['pageNo'] = n
    r['flyerFile'] = '%s/p%02d.jpg' % (src, n)
    r['srcBox'] = box
    r['srcWeb'] = web
    r['qtyText'] = ''
    r['qtyBasis'] = 'name'
    r['pricePerPiece'] = price
    r['productKey'] = pkey(name)
    r['availabilityNote'] = ''
    r['branchNote'] = ''
    r['packCount'] = None
    r['printedDiscount'] = printedDiscount
    r['printedSavings'] = printedSavings
    if old and old > price:
        r['discountCalc'] = round((old - price) * 100.0 / old, 1)
    else:
        r['discountCalc'] = None
    return r


ROWS = [
    # هايبر بنده — المخبوزات
    row('hp-ssb-p03-1', 'هايبر بنده', 'حلويات شرقية مشكل ١ كجم', 159.95, None,
        '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 159.95, 'حلويات', 3, HP, HP_WEB, HP_DATE, [10, 22, 80, 58], 'hyper-panda-sunday-savings-station-bakery'),
    row('hp-ssb-p04-1', 'هايبر بنده', 'تورته فور سيزون', 299.95, None,
        '', None, '', '', '', None, 'حلويات', 4, HP, HP_WEB, HP_DATE, [12, 25, 76, 50], 'hyper-panda-sunday-savings-station-bakery'),
    row('hp-ssb-p05-1', 'هايبر بنده', 'تورته بيبي', 124.95, None,
        '', None, '', '', '', None, 'حلويات', 5, HP, HP_WEB, HP_DATE, [12, 25, 76, 50], 'hyper-panda-sunday-savings-station-bakery'),
    row('hp-ssb-p06-1', 'هايبر بنده', 'تورته شيكولاته وسط ٢٢ سم', 249.95, None,
        'وسط ٢٢ سم', None, '', '', '', None, 'حلويات', 6, HP, HP_WEB, HP_DATE, [12, 25, 76, 50], 'hyper-panda-sunday-savings-station-bakery'),
    # كازيون — عروض اليوم الواحد
    row('kazyon-od-p01-01', 'كازيون', 'المراعي حليب كامل الدسم ١,٥ لتر', 71.95, 79.95,
        '١,٥ لتر', 1500.0, 'ml', 'لتر', 'حجم', 47.97, 'ألبان وأجبان', 1, KZ, KZ_WEB, KZ_DATE, [2, 8, 60, 80], 'kazyon-one-day-offers-milk-tuna-oxi',
        printedDiscount=10, printedSavings=8.0),
    row('kazyon-od-p02-01', 'كازيون', 'توليدو تونة قطع ١٤٠ جم', 47.95, 58.95,
        '١٤٠ جم', 140.0, 'g', 'كجم', 'وزن', 342.5, 'معلبات وعطارة', 2, KZ, KZ_WEB, KZ_DATE, [2, 8, 60, 80], 'kazyon-one-day-offers-milk-tuna-oxi',
        printedDiscount=19, printedSavings=11.0),
    row('kazyon-od-p03-01', 'كازيون', 'أوكسي جل أنواع مختلفة ٤ لتر', 284.95, 319.95,
        '٤ لتر', 4000.0, 'ml', 'لتر', 'حجم', 71.24, 'منظفات', 3, KZ, KZ_WEB, KZ_DATE, [2, 8, 60, 80], 'kazyon-one-day-offers-milk-tuna-oxi',
        printedDiscount=11, printedSavings=35.0),
]

INDEX = {
    HP: OrderedDict([
        ('cover', 'p01.jpg'),
        ('dir', 'magazines/' + HP),
        ('end', END), ('endDate', END), ('pages', 6),
        ('srcWeb', HP_WEB), ('start', START), ('startDate', START),
        ('store', 'هايبر بنده'), ('title', 'محطة توفير الأحد – المخبوزات'),
        ('dateText', HP_DATE),
    ]),
    KZ: OrderedDict([
        ('cover', 'p01.jpg'),
        ('dir', 'magazines/' + KZ),
        ('end', END), ('endDate', END), ('pages', 3),
        ('srcWeb', KZ_WEB), ('start', START), ('startDate', START),
        ('store', 'كازيون'), ('title', 'عروض اليوم الواحد – حليب وتونة وأوكسي'),
        ('dateText', KZ_DATE),
    ]),
}

if __name__ == '__main__':
    if '--apply' in sys.argv:
        p = os.path.join(ROOT, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {o.get('id') for o in data}
        added = 0
        for r in ROWS:
            if r['id'] in have:
                continue
            data.append(r)
            added += 1
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        ip = os.path.join(ROOT, 'magazines', 'index.json')
        idx = json.load(open(ip, encoding='utf-8'))
        for k, v in INDEX.items():
            idx[k] = v
        open(ip, 'w', encoding='utf-8').write(json.dumps(idx, ensure_ascii=False, indent=1, sort_keys=True))
        print('added', added, 'total', len(data), 'index keys', len(idx))
    else:
        for r in ROWS:
            print(json.dumps(r, ensure_ascii=False))
