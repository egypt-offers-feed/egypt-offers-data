#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر وان — عروض رأس السنة (تلفزيونات) ١ – ١٠ يناير ٢٠٢٧ · الصفحات ٦–١٢ (صفحات أسعار)."""
import json, os, sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'هايبر وان'
SLUG = 'hyper-one/new-year-tv-offers'
DIR = 'magazines/hyper-one/new-year-tv-offers'
START, END = '2027-01-01', '2027-01-10'
DATETEXT = '١ يناير – ١٠ يناير ٢٠٢٧'
SRCWEB = 'https://www.wowdeals.me/eg/hyper-one/catalogs/new-year-tv-offers'
FLYER = 'new-year-tv-offers'
CAT = 'إلكترونيات'

BOX = {
    6: [[3.0, 9.0, 45.0, 33.0], [50.0, 9.0, 45.0, 33.0], [3.0, 47.0, 45.0, 34.0], [50.0, 47.0, 45.0, 34.0]],
    7: [[3.0, 7.0, 94.0, 19.0], [3.0, 30.0, 45.0, 26.0], [50.0, 30.0, 45.0, 26.0], [3.0, 59.0, 45.0, 29.0], [50.0, 59.0, 45.0, 29.0]],
    8: [[3.0, 7.0, 94.0, 20.0], [3.0, 31.0, 45.0, 26.0], [50.0, 31.0, 45.0, 26.0], [3.0, 60.0, 45.0, 29.0], [50.0, 60.0, 45.0, 29.0]],
    9: [[3.0, 10.0, 45.0, 33.0], [50.0, 10.0, 45.0, 33.0], [3.0, 50.0, 45.0, 33.0], [50.0, 50.0, 45.0, 33.0]],
    10: [[3.0, 7.0, 94.0, 20.0], [3.0, 31.0, 45.0, 26.0], [50.0, 31.0, 45.0, 26.0], [3.0, 60.0, 45.0, 29.0], [50.0, 60.0, 45.0, 29.0]],
    11: [[3.0, 9.0, 45.0, 33.0], [50.0, 9.0, 45.0, 33.0], [3.0, 47.0, 45.0, 34.0], [50.0, 47.0, 45.0, 34.0]],
    12: [[3.0, 9.0, 45.0, 33.0], [50.0, 9.0, 45.0, 33.0], [3.0, 47.0, 45.0, 34.0], [50.0, 47.0, 45.0, 34.0]],
}

AR = {32: '٣٢', 40: '٤٠', 43: '٤٣', 50: '٥٠', 55: '٥٥', 58: '٥٨', 65: '٦٥', 75: '٧٥', 85: '٨٥', 98: '٩٨'}

# (page, idx, model as printed, inch, price, oldPrice)
CARDS = [
    (6, 1, 'HAIER TV QLED H65S80GUX', 65, 26999, 29999),
    (6, 2, 'HAIER TV QLED H55S90GUX', 55, 24999, 28999),
    (6, 3, 'HAIER TV QLED H75S80GUX', 75, 36999, 39999),
    (6, 4, 'HAIER TV QLED H85S80GUX', 85, 56999, 61999),
    (7, 1, 'TOSHIBA TV 75M450RP', 75, 39999, 43499),
    (7, 2, 'TOSHIBA TV MiniLed 75Z670SP', 75, 52999, 79999),
    (7, 3, 'TOSHIBA TV MiniLed 75Z570SP', 75, 46999, 54999),
    (7, 4, 'TOSHIBA TV LED 85M450RP SMART UHD', 85, 52999, 57999),
    (7, 5, 'TOSHIBA TV LED 85C350RP SMART UHD', 85, 47999, 51999),
    (8, 1, 'TOSHIBA TV LED 50V37SP', 50, 16499, 17999),
    (8, 2, 'TOSHIBA TV LED 50C350RP SMART UHD', 50, 16999, 18699),
    (8, 3, 'TOSHIBA TV LED 55C350RP SMART UHD', 55, 17999, 21300),
    (8, 4, 'TOSHIBA TV LED 65C350RP SMART UHD', 65, 22999, 25999),
    (8, 5, 'TOSHIBA TV LED 65M450RP SMART UHD', 65, 25999, 30299),
    (9, 1, 'FRESH TV LED 32LH2230', 32, 5555, 6499),
    (9, 2, 'FRESH TV LED 40MF435G SM', 40, 9799, 11099),
    (9, 3, 'FRESH TV LED 43MF423C FHD SM', 43, 11499, 12199),
    (9, 4, 'FRESH TV QLED 50MFQ435G UHD SM', 50, 15999, 17999),
    (10, 1, 'SAMSUNG TV LED UA58U8000H UHD', 58, 20999, 26999),
    (10, 2, 'SAMSUNG TV LED UA32H5000F', 32, 8999, 9799),
    (10, 3, 'SAMSUNG TV LED UA43F6000F', 43, 14999, 15800),
    (10, 4, 'SAMSUNG TV Crystal 50U8000H UHD', 50, 18499, 19999),
    (10, 5, 'SAMSUNG TV Crystal 65U8000H UHD', 65, 25999, 28999),
    (11, 1, 'SAMSUNG TV Crystal 75U8000H UHD', 75, 35999, 42999),
    (11, 2, 'SAMSUNG TV QLED 75QN70H', 75, 67999, 69999),
    (11, 3, 'SAMSUNG TV Crystal 85U8000H UHD', 85, 54999, 64999),
    (11, 4, 'SAMSUNG TV Crystal UA98U9000H UHD', 98, 94999, 109999),
    (12, 1, 'SAMSUNG TV OLED 55S85H', 55, 52999, 56499),
    (12, 2, 'SAMSUNG TV QLED QA65LS03H THE FRAME', 65, 61999, 64999),
    (12, 3, 'SAMSUNG TV QLED QA75LS03H THE FRAME', 75, 78999, 82999),
    (12, 4, 'SAMSUNG TV QLED QA65LS03H THE FRAME', 65, 59999, 65999),
]


def build():
    out = []
    for (page, idx, model, inch, price, old) in CARDS:
        r = OrderedDict()
        sz = '%s بوصة' % AR[inch]
        r['store'] = STORE
        r['name'] = '%s %s' % (model, sz)
        r['price'] = float(price)
        r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATETEXT
        r['endType'] = 'date'; r['category'] = CAT; r['image'] = ''
        r['size'] = sz; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page)
        r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = BOX[page][idx - 1]
        r['pageNo'] = page; r['srcWeb'] = SRCWEB
        r['id'] = 'hyper1-tv-p%02d-%02d' % (page, idx)
        r['flyer'] = FLYER; r['namePrinted'] = ''
        r['printedDiscount'] = None; r['printedSavings'] = None
        r['sizeNote'] = None; r['packCount'] = None
        r['sizeValue'] = None; r['sizeUnit'] = None; r['unitBasis'] = None
        r['unitType'] = None; r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(ROOT, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = set(str(o.get('id', '')) for o in data)
        add = [r for r in rows if r['id'] not in have]
        data.extend(add)
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('added', len(add), 'total', len(data))
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['srcBox'])
