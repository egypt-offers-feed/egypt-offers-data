#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""فتح الله ماركت — عروض نهاية العام للأجهزة الكهربائية — ٣١ ديسمبر ٢٠٢٦ ← ١٣ يناير ٢٠٢٧ — ٢١ صفحة."""
import json, re, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'فتح الله ماركت'
SLUG = 'fathalla-market/year-end-appliance-offers-1'
DIR = 'magazines/' + SLUG
URL = 'https://www.wowdeals.me/eg/fathalla-market/catalogs/year-end-appliance-offers-1'
START, END = '2026-12-31', '2027-01-13'
DATE_TEXT = 'عروض نهاية العام — من ٣١ ديسمبر ٢٠٢٦ إلى ١٣ يناير ٢٠٢٧'
FLYER = 'year-end-appliance-offers-1'
ELEC = 'إلكترونيات'; HOME = 'منزل وأجهزة'

# (name, price, oldPrice, category, size, printedDiscount)
P = {
 # ص٤ — ٦ شاشات (٢×٣)
 (4,1): ('ال جي تلفزيون سمارت ٧٥ بوصة برسيفر + ماجيك ريموت 75NU830B6LA.AFU', 37499.0, 41499.0, ELEC, '٧٥ بوصة', 4000),
 (4,2): ('سامسونج شاشة ٦٥ بوصة موديل UA65U8000H', 25999.0, 28999.0, ELEC, '٦٥ بوصة', 3000),
 (4,3): ('ال جي تلفزيون سمارت ٦٥ بوصة برسيفر + ماجيك ريموت 65NU830B6LA.AFU', 26499.0, 29699.0, ELEC, '٦٥ بوصة', 3200),
 (4,4): ('توشيبا شاشة ٦٥ بوصة سمارت ريسيفر داخلى 65M450RP', 26999.0, 29999.0, ELEC, '٦٥ بوصة', 3000),
 (4,5): ('توشيبا شاشة ٦٥ بوصة سمارت ريسيفر داخلى 65C350RP', 22499.0, 25999.0, ELEC, '٦٥ بوصة', 3500),
 (4,6): ('توشيبا شاشة ٥٨ بوصة سمارت ريسيفر داخلي 58M450RP', 21299.0, 24499.0, ELEC, '٥٨ بوصة', None),
 (5,1): ('إل جي تلفزيون سمارت ٥٥ بوصة برسيفر + ماجيك ريموت 55QNED70A6A', 24999.0, 28299.0, ELEC, '٥٥ بوصة', 3300),
 (5,2): ('إل جي تلفزيون سمارت ٥٥ بوصة برسيفر + ماجيك ريموت 55NU850B6LA', 21499.0, 25199.0, ELEC, '٥٥ بوصة', 3700),
 (5,3): ('سامسونج شاشة ٥٥ بوصة موديل UA55U8000H', 21999.0, 22999.0, ELEC, '٥٥ بوصة', 1000),
 (5,4): ('توشيبا شاشة ٥٥ بوصة سمارت ريسيفر داخلى 55M450RP', 20999.0, 22999.0, ELEC, '٥٥ بوصة', 2000),
 (5,5): ('إل جي شاشة سمارت ٥٠ بوصة برسيفر + ماجيك ريموت 50NU840B6LA.AFU', 20999.0, 22999.0, ELEC, '٥٠ بوصة', 2000),
 (5,6): ('توشيبا شاشة ٥٥ بوصة سمارت ريسيفر داخلى 55C350RP', 19399.0, 20999.0, ELEC, '٥٥ بوصة', None),
 (5,7): ('شاشة سامسونج ٥٠ بوصة رسيفر وسمارت UA50U8000H', 18499.0, 19999.0, ELEC, '٥٠ بوصة', 1500),
 (5,8): ('توشيبا شاشة ٥٠ بوصة سمارت ريسيفر داخلى 50C350RP', 16999.0, 18499.0, ELEC, '٥٠ بوصة', None),
 (6,1): ('تورنيدو شاشة ٥٨ بوصة 58US4600E 4k', 20869.0, 21729.0, ELEC, '٥٨ بوصة', 860),
 (6,2): ('سكاي لاين شاشة سمارت ٥٥ بوصة دون إطار - ريسيفر 55WOS-SKY', 16799.0, 17499.0, ELEC, '٥٥ بوصة', 700),
 (6,3): ('ال جي تلفزيون سمارت ٥٠ بوصة برسيفر + ماجيك ريموت 50NU830B6LA.AFU', 20499.0, 22599.0, ELEC, '٥٠ بوصة', 2100),
 (6,4): ('تورنيدو شاشة ٥٥ بوصة 55UA3400E', 21199.0, 22629.0, ELEC, '٥٥ بوصة', 1430),
 (6,5): ('تورنيدو شاشة ٥٠ بوصة 50US4600E HD', 18499.0, 20229.0, ELEC, '٥٠ بوصة', 1730),
 (6,6): ('ساري شاشة ٥٠ بوصة بدون فريم سمارت 01-SA-TVL50A5000US', 14199.0, 15299.0, ELEC, '٥٠ بوصة', 1100),
 (7,1): ('ال جي تلفزيون سمارت ٤٣ بوصة + ماجيك ريموت 43LM6370PVA FHD AI', 16299.0, 17299.0, ELEC, '٤٣ بوصة', 1000),
 (7,2): ('ال جي سمارت ٤٣ بوصة برسيفر + ماجيك ريموت 43NU850B6LA', 15699.0, 18999.0, ELEC, '٤٣ بوصة', 3300),
 (7,3): ('سامسونج شاشة سمارت ٤٣ بوصة FHD برسيفر UA43F6000F', 14849.0, 14999.0, ELEC, '٤٣ بوصة', 150),
 (7,4): ('توشيبا شاشة ٤٣ بوصة سمارت ريسيفر داخلى 43V35RP', 13099.0, 13999.0, ELEC, '٤٣ بوصة', 900),
 (7,5): ('تورنيدو شاشة ٤٣ بوصة ريسيفر 43EC3300E', 14199.0, 14629.0, ELEC, '٤٣ بوصة', 430),
 (7,6): ('تي سي ال شاشة ٤٣ بوصة سمارت ريسيفر 43S5K', 14599.0, 15359.0, ELEC, '٤٣ بوصة', 760),
 (7,7): ('سكاي لاين شاشة ٤٣ بوصة 43NF01', 7799.0, 8149.0, ELEC, '٤٣ بوصة', 350),
 (7,8): ('سكاي لاين شاشة سمارت ٤٣ بوصة 43SF01', 8749.0, 9499.0, ELEC, '٤٣ بوصة', 750),
 (7,9): ('ساري شاشة ٤٣ بوصة 0-SA-TVL43A4000FS', 9799.0, 10999.0, ELEC, '٤٣ بوصة', 1200),
}

# [x, w, y, h] بنسبة مئوية
BOXES = {
 (4,1): [0.008, 0.484, 0.075, 0.322], (4,2): [0.505, 0.487, 0.075, 0.322],
 (4,3): [0.008, 0.484, 0.402, 0.330], (4,4): [0.505, 0.487, 0.402, 0.330],
 (4,5): [0.008, 0.484, 0.735, 0.245], (4,6): [0.505, 0.487, 0.735, 0.245],
}
GRID = ([0.008, 0.505], [0.484, 0.487], [0.075, 0.402, 0.735], [0.322, 0.330, 0.245])
PAGE_GRID = {
    5: ([0.008, 0.505], [0.484, 0.487], [0.045, 0.358, 0.558, 0.754], [0.315, 0.202, 0.198, 0.215]),
    6: ([0.008, 0.505], [0.484, 0.487], [0.070, 0.417, 0.712], [0.345, 0.293, 0.273]),
    7: ([0.030, 0.355, 0.670], [0.308, 0.308, 0.308], [0.070, 0.412, 0.665], [0.342, 0.253, 0.320]),
}


def box(idx, page):
    if (page, idx) in BOXES:
        b = BOXES[(page, idx)]
        return [round(b[0]*100, 1), round(b[2]*100, 1), round(b[1]*100, 1), round(b[3]*100, 1)]
    xs, ws, ys, hs = PAGE_GRID.get(page, GRID)
    r, c = divmod(idx - 1, len(xs))
    return [round(xs[c]*100, 1), round(ys[r]*100, 1), round(ws[c]*100, 1), round(hs[r]*100, 1)]


def build():
    out = []
    for (page, idx) in sorted(P):
        name, price, old, cat, size, badge = P[(page, idx)]
        r = OrderedDict()
        r['store'] = STORE
        r['name'] = name
        r['price'] = float(price)
        r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'
        r['category'] = cat
        r['image'] = ''
        r['size'] = size
        r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page)
        r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = box(idx, page)
        r['pageNo'] = page
        r['srcWeb'] = URL
        r['id'] = 'fathalla-ya-p%02d-%02d' % (page, idx)
        r['flyer'] = FLYER
        r['printedDiscount'] = None
        r['printedSavings'] = float(badge) if badge else None
        r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('fathalla-ya-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1)[:2000])
        print('rows', len(rows))
