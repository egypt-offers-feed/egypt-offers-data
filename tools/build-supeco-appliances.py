#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""سوپيكو — مهرجان الأجهزة (١←١٢ يناير ٢٠٢٧): تليفزيونات وأجهزة.
شبكة ٢ كارت/صف. البناء إضافي فقط (لا full replacement).
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'سوپيكو'
DIR = 'magazines/supeco-egypt/appliances-festival-january-offers'
URL = 'https://www.wowdeals.me/eg/supeco-egypt/catalogs/appliances-festival-january-offers'
START, END = '2027-01-01', '2027-01-12'
DATE_TEXT = 'من ١ يناير – ١٢ يناير ٢٠٢٧'
FLYER = 'مهرجان الأجهزة — يناير'
APP = 'منزل وأجهزة'
ELEC = 'إلكترونيات'

W, H = 1080.0, 1527.0
ROW_TOP = {1: [625, 913, 1201], 2: [96, 456, 816, 1176]}
ROW_H = {1: [337, 337, 326], 2: [360, 360, 360, 351]}
COL_X = {1: (1.0, 46.0), 2: (47.5, 47.0)}

# (pageNo, col, rowIdx, name, price, oldPrice, size, category, printedDiscount, note)
ROWS = [
    (1, 1, 0, 'تليفزيون إل إي دي فريش ٤٠ بوصة سمارت', 9799.0, 11499.0, '٤٠ بوصة', ELEC, 14,
     'الطباعة: تليفزيون إل إي دي فريش ٤٠ بوصة — سمارت · FHD · HDMI 3 · USB · Google · ضمان عامين'),
    (1, 2, 0, 'تليفزيون إل إي دي ATA ٣٢ بوصة', 4399.0, 5299.0, '٣٢ بوصة', ELEC, None,
     'الطباعة: تليفزيون إل إي دي ATA ٣٢ بوصة — HD · HDMI 2 · USB · ضمان عامين. البادج المطبوع ١٨٪ مش مطابق لفرق السعر (١٧٪) فاتشال'),
    (1, 1, 1, 'تليفزيون سامسونج ٥٥ بوصة ميني ليد سمارت', 20999.0, 29999.0, '٥٥ بوصة', ELEC, 30,
     'الطباعة: تليفزيون سامسونج ٥٥ بوصة — ميني ليد · سمارت · RGB · 4K UHD · 3HDMI · 2USB · Built in Receiver · ضمان عامين'),
    (1, 2, 1, 'تليفزيون إل إي دي JAC ٥٠ بوصة سمارت', 13899.0, 16999.0, '٥٠ بوصة', ELEC, 18,
     'الطباعة: تليفزيون إل إي دي JAC ٥٠ بوصة — سمارت · 4K UHD · HDMI 3 · USB 2 · WIFI · Built in Receiver'),
    (1, 1, 2, 'ثلاجة توشيبا ٤١١ لتر', 20499.0, 22999.0, '٤١١ لتر', APP, 10,
     'الطباعة: ثلاجة توشيبا ٤١١ لتر — تحكم في درجات الحرارة · إنفرتر · ضمان ١٠ سنوات'),
    (1, 2, 2, 'غسالة ملابس زانوسي أوتوماتيك ٨ كيلو', 14999.0, 17899.0, '٨ كيلو', APP, 16,
     'الطباعة: غسالة ملابس أوتوماتيك زانوسي ٨ ك — تحميل أمامي · ١٢٠٠ لفة'),

    (2, 1, 0, 'تليفزيون إل إي دي الترا ٣٢ بوصة بدون فريم', 4999.0, 5899.0, '٣٢ بوصة', ELEC, 15,
     'الطباعة: تليفزيون إل إي دي الترا ٣٢ بوصة — بدون فريم · HD · HDMI 3 · 2USB · ضمان عامين (متوفر أيضًا ٣٢ بوصة سمارت ٦٤٩٩ جنيه)'),
    (2, 2, 0, 'تليفزيون إل إي دي جاك ٣٢ بوصة بدون فريم', 4399.0, 5999.0, '٣٢ بوصة', ELEC, 26,
     'الطباعة: تليفزيون إل إي دي جاك ٣٢ بوصة — بدون فريم · HD · HDMI 2 · USB · ضمان عامين'),
    (2, 1, 1, 'تليفزيون إل إي دي ATA ٤٣ بوصة سمارت', 8999.0, 10499.0, '٤٣ بوصة', ELEC, 14,
     'الطباعة: تليفزيون إل إي دي ATA ٤٣ بوصة — سمارت · FHD · 2HDMI · USB · WIFI'),
    (2, 2, 1, 'تليفزيون إل إي دي فريش ٣٢ بوصة بدون فريم', 5555.0, 7999.0, '٣٢ بوصة', ELEC, None,
     'الطباعة: تليفزيون إل إي دي فريش ٣٢ بوصة — بدون فريم · HD · HDMI 2 · USB · ضمان عامين. البادج المطبوع ٣٣٪ مش مطابق لفرق السعر (٣٠٫٦٪) فاتشال'),
    (2, 1, 2, 'تليفزيون إل إي دي جاك ٤٣ بوصة سمارت', 10499.0, 12999.0, '٤٣ بوصة', ELEC, 19,
     'الطباعة: تليفزيون إل إي دي جاك ٤٣ بوصة — سمارت · 4K · 3HDMI · USB · WIFI'),
    (2, 2, 2, 'تليفزيون إل إي دي الترا ٤٣ بوصة سمارت', 9999.0, 12999.0, '٤٣ بوصة', ELEC, 23,
     'الطباعة: تليفزيون إل إي دي الترا ٤٣ بوصة — سمارت · FHD · 2HDMI · 2USB · WIFI · YouTube · Netflix · Prime Video · Google Play'),
    (2, 1, 3, 'تليفزيون سامسونج ٤٣ بوصة ميني ليد سمارت', 10999.0, 22999.0, '٤٣ بوصة', ELEC, None,
     'الطباعة: تليفزيون سامسونج ٤٣ بوصة — ميني ليد · سمارت. البادج المطبوع ٣٣٪ مش مطابق لفرق السعر (٥٢٫٢٪) فاتشال'),
    (2, 2, 3, 'تليفزيون إل إي دي فريش ٤٣ بوصة سمارت', 11499.0, 12999.0, '٤٣ بوصة', ELEC, 11,
     'الطباعة: تليفزيون إل إي دي فريش ٤٣ بوصة — سمارت · FHD · 2HDMI · 2USB · WIFI'),
]


def norm(t):
    return ''.join(str(t or '').split())


def build():
    out = []
    for (pg, col, ri, nm, pr, old, sz, cat, pd, note) in ROWS:
        x, w = COL_X[col]
        y = ROW_TOP[pg][ri]
        r = OrderedDict()
        r['store'] = STORE
        r['name'] = nm
        r['price'] = float(pr)
        r['oldPrice'] = float(old) if old else None
        r['startDate'] = START
        r['endDate'] = END
        r['dateText'] = DATE_TEXT
        r['endType'] = 'date'
        r['category'] = cat
        r['image'] = ''
        r['size'] = sz
        r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, pg)
        r['flyerFile'] = '%s/p%02d.jpg' % (DIR, pg)
        r['srcBox'] = [round(x, 1), round(y / H * 100, 1), round(w, 1), round(ROW_H[pg][ri] / H * 100, 1)]
        r['pageNo'] = pg
        r['srcWeb'] = URL
        r['id'] = 'supeco-app-p%02d-%02d' % (pg, col + (ri * 2))
        r['flyer'] = FLYER
        r['printedDiscount'] = pd
        r['unitPrice'] = None
        r['discountCalc'] = round((old - pr) / old * 100, 1) if old else None
        r['sizeNote'] = note
        r['packCount'] = None
        r['productKey'] = norm(nm) + '|' + norm(sz)
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    p = os.path.join(HERE, 'offers.json')
    if '--apply' in sys.argv:
        data = json.load(open(p, encoding='utf-8'))
        offers = data['offers'] if isinstance(data, dict) else data
        have = {str(o.get('id', '')) for o in offers}
        fresh = [r for r in rows if r['id'] not in have]
        print('skipped', len(rows) - len(fresh), 'already present')
        offers.extend(fresh)
        if isinstance(data, dict):
            data['offers'] = offers
            payload = data
        else:
            payload = offers
        open(p, 'w', encoding='utf-8').write(json.dumps(payload, ensure_ascii=False, separators=(',', ':')))
        print('appended', len(fresh), 'total', len(offers))
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['size'], r['printedDiscount'], r['srcBox'])
